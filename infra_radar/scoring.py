"""Explainable rule scoring + optional LLM importance blending."""
from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple

from .config import Config
from .models import Change, DIM_LABELS_ZH, DIMS


def _clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


def stage_score(change: Change) -> float:
    if change.event in ("merged", "new_repo"):
        return 1.0
    if change.event == "released":
        return 0.82 if change.prerelease else 1.0
    if change.event == "paper":
        return 0.95
    if change.event == "opened":
        return 0.44 if change.draft else 0.72
    return 0.10


def engagement_score(change: Change) -> float:
    comments = max(0, int(change.comments or 0))
    reactions = max(0, int(change.reactions or 0))
    # Saturates around 20 comments / 30 reactions; a 0/0 item gets 0.
    raw = (math.log1p(comments) + 1.25 * math.log1p(reactions)) / math.log1p(30)
    bonus = 0.06 if str(change.author_association).upper() in ("MEMBER", "COLLABORATOR", "OWNER") else 0.0
    return _clamp(raw + bonus)


def scope_score(change: Change) -> float:
    if change.kind == "release":
        return 0.42 if change.prerelease else 0.68
    if change.kind == "repo":
        return 0.75
    if change.kind == "paper":
        return 0.55
    if not change.details_loaded:
        return 0.35
    files = math.log1p(max(0, int(change.changed_files or 0))) / math.log1p(60)
    lines = math.log1p(max(0, int(change.additions or 0) + int(change.deletions or 0))) / math.log1p(3000)
    return _clamp(0.55 * files + 0.45 * lines, 0.05, 1.0)


def heuristic_score(change: Change, cfg: Config) -> float:
    dims = {
        "feature": _clamp(change.feature_signal),
        "stage": stage_score(change),
        "engagement": engagement_score(change),
        "priority": _clamp(change.priority or 0.8),
        "scope": scope_score(change),
    }
    change.dims = {k: round(float(v), 4) for k, v in dims.items()}
    weights = cfg.weights
    value = sum(float(weights.get(k, 0.0)) * dims[k] for k in DIMS)
    change.heuristic = round(_clamp(value), 4)
    change.reasons = _reasons(change, cfg)
    return change.heuristic


def _reasons(change: Change, cfg: Config) -> List[str]:
    reasons: List[str] = []
    reasons.extend(change.feature_reasons or [])
    if change.event == "merged":
        reasons.append("已合入")
    elif change.event == "released":
        reasons.append("预发布" if change.prerelease else "新版本发布")
    elif change.event == "new_repo":
        reasons.append("新开源项目")
    elif change.event == "paper":
        reasons.append("新论文")
    elif change.event == "opened":
        reasons.append("Draft PR" if change.draft else "新 PR")
    if change.topics:
        reasons.append("方向：" + " / ".join(change.topics[:2]))
    if change.comments or change.reactions:
        reasons.append("%d 评论 / %d reaction" % (int(change.comments or 0), int(change.reactions or 0)))
    if change.details_loaded and (change.changed_files or change.additions or change.deletions):
        reasons.append("改动：%d files, +%d/-%d" % (change.changed_files, change.additions, change.deletions))
    if change.priority:
        reasons.append("项目优先级 %.2f" % change.priority)
    # Keep the card readable and deterministic.
    seen = set()
    out = []
    for reason in reasons:
        if reason and reason not in seen:
            seen.add(reason)
            out.append(reason)
    return out[:6]


def apply_llm_importance(change: Change, importance: Optional[float]) -> None:
    if importance is None:
        change.importance = None
        change.llm_score = None
        return
    try:
        value = float(importance)
    except (TypeError, ValueError):
        return
    value = max(1.0, min(5.0, value))
    change.importance = round(value, 2)
    change.llm_score = round(value / 5.0, 4)


def finalize_score(change: Change, cfg: Config) -> float:
    alpha = float(cfg.p("scoring.llm_blend_alpha", 0.35) or 0.35)
    alpha = max(0.0, min(1.0, alpha))
    if change.llm_score is None:
        change.final = change.heuristic
    else:
        change.final = round((1.0 - alpha) * change.heuristic + alpha * change.llm_score, 4)
    return change.final


def rank_items(items: List[Change]) -> List[Change]:
    items.sort(
        key=lambda c: (
            -float(c.final or 0.0),
            -float(c.heuristic or 0.0),
            -int(c.comments or 0),
            -int(c.reactions or 0),
            c.id,
        )
    )
    for idx, item in enumerate(items, 1):
        item.rank = idx
    return items


def score_payload(change: Change) -> Dict[str, Any]:
    dims = []
    for key in DIMS:
        value = float(change.dims.get(key, 0.0) or 0.0)
        dims.append(
            {
                "key": key,
                "label": DIM_LABELS_ZH.get(key, key),
                "value": round(value, 3),
                "pct": int(round(max(0.0, min(1.0, value)) * 100)),
            }
        )
    return {
        "final": round(float(change.final or 0.0), 3),
        "heuristic": round(float(change.heuristic or 0.0), 3),
        "llm": round(float(change.llm_score), 3) if change.llm_score is not None else None,
        "importance": change.importance,
        "source": change.summary_source or "extractive",
        "dims": dims,
        "reasons": list(change.reasons or []),
    }


def choose_llm_candidates(items: List[Change], cfg: Config) -> List[Change]:
    """Pick top landed + top proposed by the cheap rule score.

    This keeps the LLM budget bounded while making sure both "already merged"
    and "new proposal" sections get useful summaries.
    """
    landed_n = int(cfg.p("scoring.llm_prefilter_landed", 12) or 12)
    proposed_n = int(cfg.p("scoring.llm_prefilter_proposed", 8) or 8)
    track_n = int(cfg.p("scoring.llm_prefilter_track", 3) or 3)
    max_n = int(cfg.p("scoring.llm_max_items", 24) or 24)

    landed = sorted(
        [c for c in items if c.is_landed],
        key=lambda c: (-c.heuristic, -c.comments, -c.reactions, c.id),
    )
    proposed = sorted(
        [c for c in items if c.is_proposed],
        key=lambda c: (-c.heuristic, -c.comments, -c.reactions, c.id),
    )
    picked: List[Change] = []
    seen = set()
    for group, limit in ((landed, landed_n), (proposed, proposed_n)):
        for item in group[:limit]:
            if item.id in seen:
                continue
            seen.add(item.id)
            picked.append(item)
    # Give each organization track a small guaranteed LLM allocation so its
    # new repos / papers don't disappear entirely behind high-engagement repos.
    for track in sorted({c.track for c in items if c.track}):
        group = sorted(
            [c for c in items if c.track == track],
            key=lambda c: (-c.heuristic, -c.comments, -c.reactions, c.id),
        )
        for item in group[:track_n]:
            if item.id in seen:
                continue
            seen.add(item.id)
            picked.append(item)
    picked.sort(key=lambda c: (-c.heuristic, -c.comments, -c.reactions, c.id))
    return picked[:max_n]


def assign_sections(
    items: List[Change], cfg: Config
) -> Tuple[List[Change], List[Change], List[Change], List[Change]]:
    """Return (focus landed, proposed open, table, globally ranked items)."""
    ranked = rank_items(items)
    focus_count = int(cfg.p("scoring.focus_count", 5) or 5)
    proposed_count = int(cfg.p("scoring.proposed_count", 8) or 8)
    table_rows = int(cfg.p("scoring.top_table_rows", 100) or 100)
    landed = [c for c in ranked if c.is_landed]
    proposed = [c for c in ranked if c.is_proposed]
    return landed[:focus_count], proposed[:proposed_count], ranked[:table_rows], ranked
