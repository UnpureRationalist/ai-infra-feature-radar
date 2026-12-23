"""Aggregate PR/release/paper evidence into user-readable key updates."""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

from .classify import extractive_summary
from .config import Config
from .models import Change

KIND_LABELS_ZH = {
    "release": "Release",
    "new_repo": "新开源项目",
    "paper": "论文",
    "model_support": "模型/功能支持",
    "feature": "新功能",
    "performance": "性能优化",
    "infrastructure": "基础设施",
    "infra": "基础设施",
}

ISSUE_REF_RE = re.compile(
    r"(?:fix(?:e[sd])?|close[sd]?|resolve[sd]?|part\s+of|follow[-\s]?up\s+to|refs?|related\s+to)"
    r"\s*[:#]?\s*#?(\d+)",
    re.I,
)
STACK_RE = re.compile(r"\[(\d+)\s*/\s*(?:\d+|[Nn])\]")
PULL_LINK_RE = re.compile(r"/pull/(\d+)")
MODEL_PATTERNS = [
    re.compile(r"\bGLM[-\s]?\d+(?:[.\-][A-Za-z0-9]+)*\b", re.I),
    re.compile(r"\bDeepSeek[-\s]?[A-Za-z]*\d+(?:[.\-][A-Za-z0-9]+)*\b", re.I),
    re.compile(r"\bMuse[-\s]?Glimmer(?:[-\s]?\d+(?:[.\-][A-Za-z0-9]+)*)?\b", re.I),
    re.compile(r"\bQwen[-\s]?\d+(?:[.\-][A-Za-z0-9]+)*\b", re.I),
    re.compile(r"\bLlama[-\s]?\d+(?:[.\-][A-Za-z0-9]+)*\b", re.I),
    re.compile(r"\bGemma[-\s]?\d+(?:[.\-][A-Za-z0-9]+)*\b", re.I),
    re.compile(r"\bMixtral(?:[-\s]?\d+[A-Za-z0-9.\-]*)?\b", re.I),
    re.compile(r"\bKimi[-\s]?[A-Za-z0-9.\-]+", re.I),
    re.compile(r"\bMiniMax[-\s]?[A-Za-z0-9.\-]+", re.I),
    re.compile(r"\bStep[-\s]?\d+[A-Za-z0-9.\-]*", re.I),
    re.compile(r"\bPhi[-\s]?\d+[A-Za-z0-9.\-]*", re.I),
]


@dataclass
class KeyUpdate:
    id: str
    title: str
    kind: str
    event: str
    repo: str
    repo_label: str
    track: str
    context: str
    members: List[Change]
    cluster_rule: str = "singleton"
    major: bool = False
    heuristic: float = 0.0
    final: float = 0.0
    importance: Optional[float] = None
    llm_score: Optional[float] = None
    summary_zh: str = ""
    why_zh: str = ""
    summary_source: str = ""
    topics: List[str] = field(default_factory=list)
    rank: int = 0

    @property
    def primary(self) -> Change:
        return self.members[0]

    @property
    def member_count(self) -> int:
        return len(self.members)

    @property
    def is_landed(self) -> bool:
        return any(member.is_landed for member in self.members)

    @property
    def status(self) -> str:
        return "landed" if self.is_landed else "in_progress"

    @property
    def kind_label(self) -> str:
        return KIND_LABELS_ZH.get(self.kind, self.kind)

    @property
    def event_label(self) -> str:
        return self.primary.event_label

    def evidence(self) -> List[Dict[str, Any]]:
        return [
            {
                "id": member.id,
                "kind": member.kind,
                "event": member.event,
                "event_label": member.event_label,
                "title": member.title,
                "url": member.url,
                "context": member.context,
            }
            for member in self.members
        ]


def _norm_model(text: str) -> str:
    return re.sub(r"[\s_]+", "-", text.strip().lower()).strip("-")


def _extract_model(title: str) -> str:
    for pattern in MODEL_PATTERNS:
        match = pattern.search(title or "")
        if match:
            return _norm_model(match.group(0))
    return ""


def _issue_refs(change: Change) -> List[str]:
    refs = []
    for match in ISSUE_REF_RE.finditer(change.body or ""):
        ref = match.group(1)
        if ref and ref not in refs:
            refs.append(ref)
    return refs


def _stack_key(change: Change) -> str:
    match = STACK_RE.search(change.title or "")
    if not match:
        return ""
    prefix = (change.title or "")[: match.start()].strip()
    return prefix if len(prefix) >= 4 else ""


def _is_performance(change: Change) -> bool:
    labels = {str(label).lower() for label in (change.labels or [])}
    title = change.title or ""
    return bool(labels & {"performance", "perf", "optimization", "optimisation"}) or bool(
        re.match(r"^\s*\[(?:perf|performance)\]", title, re.I)
    )


def _is_model_support(change: Change, model: str = "") -> bool:
    if not model:
        return False
    title = change.title or ""
    labels = {str(label).lower() for label in (change.labels or [])}
    return bool(
        re.search(r"\b(?:support|add|enable|implement|introduce|recipe|port)\b", title, re.I)
        or labels & {"model", "model-support", "new-model"}
        or re.search(r"\bModel\b", title)
    )


def _pr_kind(primary: Change, cluster_rule: str, model: str = "") -> str:
    if _is_model_support(primary, model):
        return "model_support"
    if _is_performance(primary):
        return "performance"
    labels = {str(label).lower() for label in (primary.labels or [])}
    if labels & {"feature", "enhancement", "new feature", "feature request"}:
        return "feature"
    if re.search(r"^\s*\[(?:feature|feat)\]|\bfeat\s*[:(]", primary.title or "", re.I):
        return "feature"
    if re.search(r"\b(?:add|support|introduce|implement|enable|allow|new)\b", primary.title or "", re.I):
        return "feature"
    return "infrastructure"


def _select_primary(members: Sequence[Change], force_release: bool = False) -> List[Change]:
    ordered = list(members)
    if force_release:
        ordered.sort(
            key=lambda c: (
                0 if c.kind == "release" else 1,
                -float(c.heuristic or 0.0),
                c.id,
            )
        )
    else:
        ordered.sort(
            key=lambda c: (
                0 if c.is_landed else 1,
                -float(c.heuristic or 0.0),
                -int(c.comments or 0),
                -int(c.reactions or 0),
                c.id,
            )
        )
    return ordered


def _make_update(
    members: Sequence[Change],
    cluster_rule: str,
    force_release: bool = False,
    model: str = "",
) -> KeyUpdate:
    ordered = _select_primary(members, force_release=force_release)
    primary = ordered[0]
    if primary.kind == "release":
        kind = "release"
    elif primary.kind == "repo":
        kind = "new_repo"
    elif primary.kind == "paper":
        kind = "paper"
    elif primary.kind == "pr":
        kind = _pr_kind(primary, cluster_rule, model=model)
    else:
        kind = "infrastructure"
    member_ids = sorted(member.id for member in ordered)
    digest = hashlib.sha1("\x1f".join(member_ids).encode("utf-8")).hexdigest()[:12]
    landed = any(member.is_landed for member in ordered)
    major = kind in ("release", "new_repo", "paper")
    if landed and kind in ("feature", "model_support"):
        major = True
    if landed and len(ordered) >= 2 and kind != "performance":
        major = True
    base = max(float(member.heuristic or 0.0) for member in ordered)
    bonus = 0.02 * min(3, len(ordered) - 1)
    if kind in ("release", "new_repo", "paper"):
        bonus += 0.02
    topics: List[str] = []
    for member in ordered:
        for topic in member.topics or []:
            if topic not in topics:
                topics.append(topic)
    summary = primary.summary_zh or extractive_summary(primary)
    return KeyUpdate(
        id="update:%s" % digest,
        title=primary.title,
        kind=kind,
        event=primary.event,
        repo=primary.repo,
        repo_label=primary.repo_label,
        track=primary.track,
        context=primary.context,
        members=ordered,
        cluster_rule=cluster_rule,
        major=major,
        heuristic=round(min(1.0, base + bonus), 4),
        final=round(min(1.0, base + bonus), 4),
        summary_zh=summary,
        why_zh=primary.why_zh,
        summary_source="extractive",
        topics=topics[:4],
    )


def build_updates(changes: Sequence[Change]) -> List[KeyUpdate]:
    """Deterministically group changes into key updates.

    Grouping priority: release links > linked issue > stacked series > model
    family > singleton. All grouping is scoped to one repository.
    """
    changes = list(changes)
    releases = sorted(
        [change for change in changes if change.kind == "release"],
        key=lambda c: (c.published_at or c.created_at or "", c.id),
        reverse=True,
    )
    prs = [change for change in changes if change.kind == "pr"]
    consumed: Set[str] = set()
    updates: List[KeyUpdate] = []

    # Releases are already user-facing units. Attach PRs linked from the
    # release notes as evidence.
    release_by_pr: Dict[Tuple[str, int], Change] = {}
    for release in releases:
        for match in PULL_LINK_RE.finditer(release.body or ""):
            number = int(match.group(1))
            release_by_pr.setdefault((release.repo, number), release)
    release_members: Dict[str, List[Change]] = {release.id: [release] for release in releases}
    for pr in prs:
        release = release_by_pr.get((pr.repo, int(pr.number or 0)))
        if release is not None:
            release_members[release.id].append(pr)
            consumed.add(pr.id)
    for release in releases:
        members = release_members[release.id]
        updates.append(_make_update(members, "release", force_release=True))
        consumed.update(member.id for member in members)

    # New repositories and papers are naturally standalone updates.
    for change in changes:
        if change.kind in ("repo", "paper"):
            updates.append(_make_update([change], "singleton"))
            consumed.add(change.id)

    remaining = [pr for pr in prs if pr.id not in consumed]

    def take_groups(groups: Dict[Any, List[Change]], rule: str) -> None:
        nonlocal remaining
        used: Set[str] = set()
        for members in groups.values():
            if len(members) < 2:
                continue
            model = _extract_model(members[0].title or "") if rule == "model" else ""
            updates.append(_make_update(members, rule, model=model))
            used.update(member.id for member in members)
        remaining = [pr for pr in remaining if pr.id not in used]
        consumed.update(used)

    # Linked issue / RFC.
    issue_groups: Dict[Tuple[str, str], List[Change]] = {}
    for pr in remaining:
        for ref in _issue_refs(pr)[:1]:
            issue_groups.setdefault((pr.repo, ref), []).append(pr)
    take_groups(issue_groups, "issue")

    # Stacked [N/M] PR series with a shared prefix.
    stack_groups: Dict[Tuple[str, str], List[Change]] = {}
    for pr in remaining:
        key = _stack_key(pr)
        if key:
            stack_groups.setdefault((pr.repo, key), []).append(pr)
    take_groups(stack_groups, "stack")

    # Same model support family within a repository.
    model_groups: Dict[Tuple[str, str], List[Change]] = {}
    for pr in remaining:
        model = _extract_model(pr.title or "")
        if model and _is_model_support(pr, model):
            model_groups.setdefault((pr.repo, model), []).append(pr)
    take_groups(model_groups, "model")

    for pr in remaining:
        updates.append(_make_update([pr], "singleton"))

    return updates


def apply_llm_importance(update: KeyUpdate, importance: Optional[float]) -> None:
    if importance is None:
        update.importance = None
        update.llm_score = None
        return
    try:
        value = float(importance)
    except (TypeError, ValueError):
        return
    value = max(1.0, min(5.0, value))
    update.importance = round(value, 2)
    update.llm_score = round(value / 5.0, 4)
    if value >= 4:
        update.major = True


def finalize_score(update: KeyUpdate, cfg: Config) -> float:
    alpha = float(cfg.p("scoring.llm_blend_alpha", 0.35) or 0.35)
    alpha = max(0.0, min(1.0, alpha))
    if update.llm_score is None:
        update.final = update.heuristic
    else:
        update.final = round((1.0 - alpha) * update.heuristic + alpha * update.llm_score, 4)
    return update.final


def rank_updates(updates: List[KeyUpdate]) -> List[KeyUpdate]:
    updates.sort(
        key=lambda u: (
            -float(u.final or 0.0),
            -float(u.heuristic or 0.0),
            -u.member_count,
            u.id,
        )
    )
    for idx, update in enumerate(updates, 1):
        update.rank = idx
    return updates


def choose_updates_for_llm(updates: Sequence[KeyUpdate], cfg: Config) -> List[KeyUpdate]:
    landed_n = int(cfg.p("scoring.llm_update_landed", 12) or 12)
    progress_n = int(cfg.p("scoring.llm_update_progress", 3) or 3)
    track_n = int(cfg.p("scoring.llm_prefilter_track", 3) or 3)
    max_n = int(cfg.p("scoring.llm_update_max", 18) or 18)
    landed = sorted(
        [u for u in updates if u.is_landed],
        key=lambda u: (-u.heuristic, -u.member_count, u.id),
    )
    progress = sorted(
        [u for u in updates if not u.is_landed],
        key=lambda u: (-u.heuristic, -u.member_count, u.id),
    )
    picked: List[KeyUpdate] = []
    seen: Set[str] = set()
    for group, limit in ((landed, landed_n), (progress, progress_n)):
        for update in group[:limit]:
            if update.id in seen:
                continue
            seen.add(update.id)
            picked.append(update)
    for track in sorted({u.track for u in updates if u.track}):
        group = sorted(
            [u for u in updates if u.track == track],
            key=lambda u: (0 if u.is_landed else 1, -u.heuristic, u.id),
        )
        for update in group[:track_n]:
            if update.id in seen:
                continue
            seen.add(update.id)
            picked.append(update)
    picked.sort(key=lambda u: (-u.heuristic, -u.member_count, u.id))
    return picked[:max_n]


def select_daily(updates: Sequence[KeyUpdate], cfg: Config) -> Dict[str, Any]:
    ranked = rank_updates(list(updates))
    landed = [u for u in ranked if u.is_landed]
    major_landed = [u for u in landed if u.major]
    must_n = int(cfg.p("scoring.must_count", 3) or 3)
    scan_n = int(cfg.p("scoring.scan_count", 5) or 5)
    track_n = int(cfg.p("scoring.track_update_count", 3) or 3)

    must: List[KeyUpdate] = []
    for update in major_landed:
        if len(must) >= must_n:
            break
        must.append(update)
    for update in landed:
        if len(must) >= must_n:
            break
        if update not in must:
            must.append(update)
    must_ids = {u.id for u in must}
    scan = [u for u in landed if u.id not in must_ids][:scan_n]

    tracks = []
    for label in sorted({u.track for u in ranked if u.track}):
        group = sorted(
            [u for u in ranked if u.track == label],
            key=lambda u: (
                0 if u.is_landed else 1,
                0 if u.kind in ("release", "new_repo", "paper") else 1,
                -float(u.final or 0.0),
                u.id,
            ),
        )
        tracks.append(
            {
                "label": label,
                "updates": group[:track_n],
                "counts": {
                    "total": len(group),
                    "landed": len([u for u in group if u.is_landed]),
                    "in_progress": len([u for u in group if not u.is_landed]),
                    "releases": len([u for u in group if u.kind == "release"]),
                    "new_repos": len([u for u in group if u.kind == "new_repo"]),
                    "papers": len([u for u in group if u.kind == "paper"]),
                },
            }
        )
    in_progress = [u for u in ranked if not u.is_landed]
    return {
        "ranked": ranked,
        "landed": landed,
        "must": must,
        "scan": scan,
        "in_progress": in_progress,
        "tracks": tracks,
    }
