"""End-to-end daily pipeline: fetch -> filter -> enrich -> score -> report."""
from __future__ import annotations

import time
from typing import Any, Dict, List, Optional

from .config import Config
from .fetch_arxiv import fetch_candidates as fetch_arxiv_candidates
from .fetch_github import (
    apply_feature_filter,
    enrich_details,
    ensure_track_stats,
    fetch_candidates,
    refresh_repo_stats,
    score_initial,
)
from .key_updates import (
    build_updates,
    choose_updates_for_llm,
    finalize_score,
    select_daily,
)
from .llm import build_client
from .scoring import heuristic_score
from .timeutil import now_local, report_window, resolve_report_day
from .update_summarize import summarize_updates_with_llm
from .utils import log, read_json, report_dir_for, shift_day
from .report import build_brief, write_report


def report_paths(cfg: Config, day: str) -> Dict[str, str]:
    report_dir = report_dir_for(cfg.reports_dir, day)
    return {
        "html": str(report_dir / "brief.html"),
        "all": str(report_dir / "all.html"),
        "md": str(report_dir / "brief.md"),
        "json": str(report_dir / "brief.json"),
        "updates": str(report_dir / "updates.json"),
        "meta": str(report_dir / "meta.json"),
    }


def existing_report_meta(
    cfg: Config,
    day: str,
    llm_available: bool,
    force: bool = False,
) -> Optional[Dict[str, Any]]:
    """Return existing report meta when this day is already summarized.

    A heuristic report is upgraded when an LLM is available now. A report that
    already used an LLM is not regenerated unless ``force`` is passed.
    """
    if force:
        return None
    report_dir = report_dir_for(cfg.reports_dir, day)
    if not (report_dir / "brief.html").is_file():
        return None
    meta = read_json(report_dir / "meta.json", {})
    if not isinstance(meta, dict):
        meta = {}
    model = str(meta.get("llm_model") or "")
    if llm_available and model in ("", "heuristic"):
        return None
    return meta


def _skip_result(day: str, reason: str, cfg: Config, meta: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "day": day,
        "skipped": True,
        "reason": reason,
        "paths": report_paths(cfg, day),
        "meta": meta,
        "must": [],
        "scan": [],
        "deepseek": [],
    }


def run_digest(
    cfg: Config,
    day: str,
    offline: bool = False,
    use_llm: bool = True,
    force: bool = False,
    llm_top: Optional[int] = None,
) -> Dict[str, Any]:
    started = time.time()
    timezone_name = str(cfg.p("sources.github.window_timezone", "Asia/Shanghai") or "Asia/Shanghai")
    window = report_window(day, timezone_name)
    meta: Dict[str, Any] = {
        "day": day,
        "requested_day": day,
        "window_start": window["start_utc"].isoformat(),
        "window_end": window["end_utc"].isoformat(),
        "window_label": window["label"],
        "generated_at": now_local(timezone_name).strftime("%Y-%m-%d %H:%M"),
    }

    llm = build_client(cfg) if use_llm else None
    llm_available = bool(llm and llm.available)
    existing = existing_report_meta(cfg, day, llm_available, force)
    if existing is not None:
        log("%s 已有日报，跳过生成（窗口已总结）" % day)
        meta["skipped"] = True
        meta["reason"] = "report_exists"
        meta["existing_llm_model"] = str(existing.get("llm_model") or "")
        return _skip_result(day, "report_exists", cfg, meta)

    if llm is not None and not llm.available:
        log("LLM 未启用：%s（本次只用规则排序 + 描述摘录）" % llm.reason_unavailable())

    fetched = fetch_candidates(cfg, day, offline=offline, force=force)
    raw_changes = fetched["changes"]
    repo_stats = fetched["repo_stats"]
    client = fetched["client"]
    arxiv_result = fetch_arxiv_candidates(cfg, day, offline=offline, force=force)
    arxiv_changes = arxiv_result.get("changes") or []
    for change in arxiv_changes:
        if change.track:
            ensure_track_stats(repo_stats, change.track, float(change.priority or 0.85))
    raw_changes.extend(arxiv_changes)
    if not raw_changes:
        meta["staged"] = "no_pr_or_release"
        log("%s 窗口内没有抓到 PR / Release / 论文 / 新项目，跳过" % day)
        return _skip_result(day, "no_changes", cfg, meta)

    feature_changes = apply_feature_filter(raw_changes, cfg)
    meta["candidates"] = len(raw_changes)
    meta["prs_in_window"] = len([c for c in raw_changes if c.kind == "pr"])
    meta["releases_in_window"] = len([c for c in raw_changes if c.kind == "release"])
    meta["new_repos_in_window"] = len([c for c in raw_changes if c.kind == "repo"])
    meta["papers_in_window"] = len([c for c in raw_changes if c.kind == "paper"])
    meta["created_seen"] = sum(int(s.get("created_seen") or 0) for s in repo_stats.values())
    meta["merged_seen"] = sum(int(s.get("merged_seen") or 0) for s in repo_stats.values())
    meta["releases_seen"] = sum(int(s.get("releases_seen") or 0) for s in repo_stats.values())
    meta["arxiv_queries"] = arxiv_result.get("queries") or []
    if not feature_changes:
        meta["staged"] = "no_feature_candidates"
        log("%s 窗口内没有可追踪候选，跳过" % day)
        return _skip_result(day, "no_features", cfg, meta)

    score_initial(feature_changes, cfg)
    enriched = enrich_details(feature_changes, cfg, client)
    if enriched:
        for change in feature_changes:
            heuristic_score(change, cfg)

    updates = build_updates(feature_changes)
    if not updates:
        meta["staged"] = "no_key_updates"
        log("%s 窗口内没有可聚合的关键动态，跳过" % day)
        return _skip_result(day, "no_updates", cfg, meta)

    llm_summary = {"llm_items": 0, "cache_hits": 0, "failed": 0}
    used_llm_model = "heuristic"
    if llm_available:
        candidates = choose_updates_for_llm(updates, cfg)
        if llm_top is not None:
            candidates = candidates[: max(0, int(llm_top))]
        llm_summary = summarize_updates_with_llm(cfg, llm, candidates)
        if llm_summary.get("llm_items"):
            used_llm_model = llm.model_for("summary")

    for update in updates:
        finalize_score(update, cfg)
    daily = select_daily(updates, cfg)
    ranked = daily["ranked"]
    refresh_repo_stats(repo_stats, feature_changes)

    llm_calls = llm.calls if llm else 0
    meta.update(
        {
            "feature_candidates": len(feature_changes),
            "updates": len(ranked),
            "must": len(daily["must"]),
            "scan": len(daily["scan"]),
            "deepseek": int(sum(len(t.get("updates") or []) for t in daily["tracks"])),
            "landed_updates": len(daily["landed"]),
            "in_progress_updates": len(daily["in_progress"]),
            "major_updates": len([u for u in ranked if u.major]),
            "merged": len([c for c in feature_changes if c.event == "merged"]),
            "released": len([c for c in feature_changes if c.event == "released"]),
            "opened": len([c for c in feature_changes if c.event == "opened"]),
            "new_repos": len([c for c in feature_changes if c.event == "new_repo"]),
            "papers": len([c for c in feature_changes if c.event == "paper"]),
            "llm_used": bool(llm_available),
            "llm_model": used_llm_model,
            "llm_calls": llm_calls,
            "llm_prompt_tokens": int(getattr(llm, "prompt_tokens", 0) or 0) if llm else 0,
            "llm_completion_tokens": int(getattr(llm, "completion_tokens", 0) or 0) if llm else 0,
            "llm_cache_hits": int(llm.cache.hits) if llm and hasattr(llm, "cache") else 0,
            "llm_cache_misses": int(llm.cache.misses) if llm and hasattr(llm, "cache") else 0,
            "llm_items": int(llm_summary.get("llm_items") or 0),
            "detail_enriched": enriched,
            "elapsed_sec": round(time.time() - started, 1),
        }
    )
    if llm_available:
        log(
            "LLM：%s 次调用，关键动态 %s 条，输入 %s / 输出 %s tokens，缓存命中 %s"
            % (
                llm_calls,
                llm_summary.get("llm_items", 0),
                meta["llm_prompt_tokens"],
                meta["llm_completion_tokens"],
                meta["llm_cache_hits"],
            )
        )

    brief = build_brief(day, cfg, window, daily, repo_stats, meta)
    paths = write_report(day, cfg, brief)
    log(
        "完成：关键动态 %s 条（必看 %s / 扫一眼 %s / 在途 %s），LLM 摘要 %s 条（%ss）"
        % (
            meta["updates"],
            meta["must"],
            meta["scan"],
            meta["in_progress_updates"],
            meta["llm_items"],
            meta["elapsed_sec"],
        )
    )
    return {
        "day": day,
        "skipped": False,
        "window": window["label"],
        "paths": {k: str(v) for k, v in paths.items()},
        "meta": meta,
        "must": [
            {
                "rank": u.rank,
                "title": u.title,
                "repo": u.repo_label,
                "kind": u.kind_label,
                "score": round(u.final, 3),
            }
            for u in daily["must"]
        ],
        "scan": [
            {
                "rank": u.rank,
                "title": u.title,
                "repo": u.repo_label,
                "kind": u.kind_label,
                "score": round(u.final, 3),
            }
            for u in daily["scan"]
        ],
        "deepseek": [
            {
                "title": u.title,
                "repo": u.repo_label,
                "context": u.context,
                "kind": u.kind_label,
            }
            for t in daily["tracks"]
            if t.get("label") == "DeepSeek"
            for u in t.get("updates") or []
        ],
    }


def run_backfill(
    cfg: Config,
    days: int = 7,
    end_day: Optional[str] = None,
    offline: bool = False,
    use_llm: bool = True,
    force: bool = False,
    max_window: Optional[int] = None,
    llm_top: Optional[int] = None,
) -> Dict[str, Any]:
    timezone_name = str(cfg.p("sources.github.window_timezone", "Asia/Shanghai") or "Asia/Shanghai")
    end = resolve_report_day(end_day, 0, timezone_name)
    target = max(1, int(days))
    window = int(max_window or (target + 14))
    reports: List[Dict[str, Any]] = []
    existing: List[str] = []
    skipped: List[str] = []
    failed: List[str] = []

    for offset in range(window):
        candidate = shift_day(end, -offset)
        for attempt in range(1, 3):
            try:
                result = run_digest(
                    cfg,
                    candidate,
                    offline=offline,
                    use_llm=use_llm,
                    force=force,
                    llm_top=llm_top,
                )
                if result.get("skipped"):
                    if result.get("reason") == "report_exists":
                        existing.append(candidate)
                        log("%s 已有日报，跳过" % candidate)
                    else:
                        skipped.append(candidate)
                        log("%s 无新 feature，跳过" % candidate)
                else:
                    reports.append(result)
                    log(
                        "已生成：%s（覆盖 %s/%s）"
                        % (candidate, len(reports) + len(existing), target)
                    )
                break
            except Exception as exc:  # noqa: BLE001 - keep walking the window
                if attempt == 2:
                    failed.append(candidate)
                    log("%s 失败：%s" % (candidate, exc))
                else:
                    log("%s 失败（%s），20s 后重试" % (candidate, exc))
                    time.sleep(20)
        if len(reports) + len(existing) >= target:
            break

    return {
        "days": [r["day"] for r in reports],
        "existing": existing,
        "reports": reports,
        "skipped": skipped,
        "failed": failed,
    }
