"""Turn GitHub API payloads into normalized ``Change`` objects."""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Tuple

from .classify import detect_feature, detect_topics
from .config import Config
from .github import GitHubClient, GitHubError
from .models import Change
from .scoring import heuristic_score
from .timeutil import in_window, report_window
from .utils import log


def _repo_map(cfg: Config) -> Dict[str, Dict[str, Any]]:
    out: Dict[str, Dict[str, Any]] = {}
    for repo in cfg.repos:
        full = str(repo.get("full_name") or "").strip()
        if not full:
            continue
        out[full] = {
            "full_name": full,
            "label": str(repo.get("label") or full.split("/")[-1]),
            "priority": float(repo.get("priority", 0.8) or 0.8),
        }
    return out


def _search_window(cfg: Config, day: str) -> Dict[str, Any]:
    return report_window(day, str(cfg.p("sources.github.window_timezone", "Asia/Shanghai") or "Asia/Shanghai"))


def _normalize_pr(
    item: Dict[str, Any],
    repo_meta: Dict[str, Any],
    window: Dict[str, Any],
    created_in_window: bool,
    merged_in_window: bool,
) -> Optional[Change]:
    repo = repo_meta["full_name"]
    pull = item.get("pull_request") or {}
    merged_at = str(pull.get("merged_at") or "")
    state = str(item.get("state") or "")
    created_at = str(item.get("created_at") or "")
    number = int(item.get("number") or 0)
    if not number:
        return None
    if not merged_at and state == "closed":
        # Closed-without-merge is usually rejected work, not a feature to track.
        return None
    if not (created_in_window or merged_in_window):
        return None
    event = "merged" if merged_in_window else "opened"
    url = str(item.get("html_url") or "https://github.com/%s/pull/%s" % (repo, number))
    labels = [str(label.get("name") or "") for label in (item.get("labels") or []) if isinstance(label, dict)]
    reactions = item.get("reactions") or {}
    return Change(
        id="pr:%s#%s" % (repo, number),
        repo=repo,
        repo_label=repo_meta["label"],
        kind="pr",
        number=number,
        title=str(item.get("title") or "").strip(),
        url=url,
        author=str((item.get("user") or {}).get("login") or ""),
        body=str(item.get("body") or ""),
        labels=labels,
        state="merged" if merged_at else state,
        draft=bool(item.get("draft")),
        created_at=created_at,
        updated_at=str(item.get("updated_at") or ""),
        merged_at=merged_at,
        event=event,
        created_in_window=bool(created_in_window),
        merged_in_window=bool(merged_in_window),
        comments=int(item.get("comments") or 0),
        reactions=int(reactions.get("total_count") or 0),
        author_association=str(item.get("author_association") or ""),
        priority=float(repo_meta["priority"]),
    )


def _normalize_release(
    item: Dict[str, Any],
    repo_meta: Dict[str, Any],
    window: Dict[str, Any],
) -> Optional[Change]:
    if item.get("draft"):
        return None
    published = str(item.get("published_at") or item.get("created_at") or "")
    if not in_window(published, window["start_utc"], window["end_utc"]):
        return None
    if item.get("prerelease") and not bool(repo_meta.get("include_prereleases", True)):
        return None
    repo = repo_meta["full_name"]
    tag = str(item.get("tag_name") or "")
    title = str(item.get("name") or tag or "Release").strip()
    prerelease = bool(item.get("prerelease"))
    url = str(item.get("html_url") or ("https://github.com/%s/releases/tag/%s" % (repo, tag)))
    author = str((item.get("author") or {}).get("login") or "")
    return Change(
        id="release:%s@%s" % (repo, tag or item.get("id") or item.get("name") or "release"),
        repo=repo,
        repo_label=repo_meta["label"],
        kind="release",
        title=title,
        url=url,
        author=author,
        body=str(item.get("body") or ""),
        labels=[],
        state="released",
        created_at=str(item.get("created_at") or ""),
        published_at=published,
        event="released",
        tag_name=tag,
        prerelease=prerelease,
        priority=float(repo_meta["priority"]),
    )


def fetch_candidates(
    cfg: Config,
    day: str,
    offline: bool = False,
    force: bool = False,
    client: Optional[GitHubClient] = None,
) -> Dict[str, Any]:
    """Fetch all PR/release events in the report window."""
    window = _search_window(cfg, day)
    repos = _repo_map(cfg)
    gh = client or GitHubClient(cfg, offline=offline, force=force)
    raw_prs: Dict[Tuple[str, int], Dict[str, Any]] = {}
    changes: List[Change] = []
    repo_stats: Dict[str, Dict[str, Any]] = {
        full: {
            "full_name": full,
            "label": meta["label"],
            "priority": meta["priority"],
            "created_seen": 0,
            "merged_seen": 0,
            "releases_seen": 0,
            "prs_in_window": 0,
            "releases_in_window": 0,
            "feature_candidates": 0,
            "landed": 0,
            "proposed": 0,
            "errors": [],
        }
        for full, meta in repos.items()
    }
    include_created = bool(cfg.p("sources.github.include_created", True))
    include_merged = bool(cfg.p("sources.github.include_merged", True))
    include_releases = bool(cfg.p("sources.github.include_releases", True))
    start_date = window["search_start"]
    end_date = window["search_end"]
    start_utc = window["start_utc"]
    end_utc = window["end_utc"]

    for full, meta in repos.items():
        stats = repo_stats[full]
        repo = dict(meta)
        repo["include_prereleases"] = bool(cfg.p("sources.github.include_prereleases", True))
        log("扫描 %s" % full)
        if include_created:
            result = gh.search_prs(full, "created", start_date, end_date, sort="created")
            stats["created_seen"] = int(result.get("total_count") or 0)
            for item in result.get("items") or []:
                was_created = in_window(item.get("created_at"), start_utc, end_utc)
                was_merged = in_window((item.get("pull_request") or {}).get("merged_at"), start_utc, end_utc)
                if not (was_created or was_merged):
                    continue
                number = int(item.get("number") or 0)
                if not number:
                    continue
                key = (full, number)
                entry = raw_prs.setdefault(key, {"item": item, "created": False, "merged": False})
                entry["item"] = item
                entry["created"] = entry["created"] or was_created
                entry["merged"] = entry["merged"] or was_merged
        if include_merged:
            result = gh.search_prs(full, "merged", start_date, end_date, sort="updated")
            stats["merged_seen"] = int(result.get("total_count") or 0)
            for item in result.get("items") or []:
                was_created = in_window(item.get("created_at"), start_utc, end_utc)
                was_merged = in_window((item.get("pull_request") or {}).get("merged_at"), start_utc, end_utc)
                if not (was_created or was_merged):
                    continue
                number = int(item.get("number") or 0)
                if not number:
                    continue
                key = (full, number)
                entry = raw_prs.setdefault(key, {"item": item, "created": False, "merged": False})
                entry["item"] = item
                entry["created"] = entry["created"] or was_created
                entry["merged"] = entry["merged"] or was_merged
        if include_releases:
            result = gh.fetch_releases(full)
            stats["releases_seen"] = len(result.get("items") or [])
            prerelease_patterns = cfg.p("filters.prerelease_title_patterns", []) or []
            for item in result.get("items") or []:
                title_text = str(item.get("name") or item.get("tag_name") or "")
                title_prerelease = any(
                    re.search(str(pattern), title_text, flags=re.I) for pattern in prerelease_patterns
                )
                if title_prerelease and bool(cfg.p("filters.skip_nightly_releases", True)):
                    continue
                if not item.get("prerelease") and title_prerelease:
                    item = dict(item)
                    item["prerelease"] = True
                change = _normalize_release(item, repo, window)
                if change is not None:
                    changes.append(change)
                    stats["releases_in_window"] += 1

    for (full, _number), entry in raw_prs.items():
        repo = dict(repos[full])
        repo["include_prereleases"] = bool(cfg.p("sources.github.include_prereleases", True))
        change = _normalize_pr(
            entry["item"],
            repo,
            window,
            bool(entry["created"]),
            bool(entry["merged"]),
        )
        if change is not None:
            changes.append(change)
            repo_stats[full]["prs_in_window"] += 1

    return {
        "window": window,
        "changes": changes,
        "repo_stats": repo_stats,
        "client": gh,
    }


def apply_feature_filter(changes: List[Change], cfg: Config) -> List[Change]:
    minimum = float(cfg.p("filters.min_feature_signal", 0.55) or 0.55)
    out: List[Change] = []
    for change in changes:
        signal, reasons = detect_feature(change, cfg)
        if signal < minimum:
            continue
        change.feature_signal = signal
        change.feature_reasons = reasons
        change.topics = detect_topics(change, cfg)
        out.append(change)
    return out


def score_initial(changes: List[Change], cfg: Config) -> None:
    for change in changes:
        heuristic_score(change, cfg)


def enrich_details(changes: List[Change], cfg: Config, client: GitHubClient, limit: Optional[int] = None) -> int:
    """Fetch additions/deletions/changed_files for top PR candidates."""
    if limit is None:
        limit = int(cfg.p("sources.github.detail_top_n", 30) or 30)
    candidates = sorted(
        [c for c in changes if c.kind == "pr" and not c.details_loaded],
        key=lambda c: (-c.heuristic, -c.comments, -c.reactions, c.id),
    )[: max(0, int(limit))]
    count = 0
    for change in candidates:
        try:
            detail = client.fetch_pr_detail(change.repo, int(change.number or 0))
        except GitHubError as exc:
            log("获取 PR 详情失败（%s）：%s" % (change.id, exc))
            continue
        change.additions = int(detail.get("additions") or 0)
        change.deletions = int(detail.get("deletions") or 0)
        change.changed_files = int(detail.get("changed_files") or 0)
        change.details_loaded = True
        count += 1
    return count


def refresh_repo_stats(repo_stats: Dict[str, Dict[str, Any]], changes: List[Change]) -> None:
    by_repo: Dict[str, List[Change]] = {}
    for change in changes:
        by_repo.setdefault(change.repo, []).append(change)
    for full, stats in repo_stats.items():
        group = by_repo.get(full) or []
        stats["feature_candidates"] = len(group)
        stats["landed"] = len([c for c in group if c.is_landed])
        stats["proposed"] = len([c for c in group if c.is_proposed])


def update_summary(existing: str, body: str, event: str) -> str:
    """Reserved hook for future per-repo summary rules."""
    return existing or clean_body(body, 220) or event
