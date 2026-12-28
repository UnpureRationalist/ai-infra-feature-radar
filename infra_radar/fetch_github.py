"""Turn GitHub API payloads into normalized ``Change`` objects."""
from __future__ import annotations

import fnmatch
import re
from datetime import timedelta
from typing import Any, Dict, List, Optional, Tuple

from .classify import detect_feature, detect_topics
from .config import Config
from .github import GitHubClient, GitHubError
from .models import Change
from .scoring import heuristic_score
from .timeutil import in_window, parse_iso, report_window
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
            "track": str(repo.get("track") or ""),
            "context": str(repo.get("context") or ""),
        }
    return out


def _search_window(cfg: Config, day: str) -> Dict[str, Any]:
    return report_window(day, str(cfg.p("sources.github.window_timezone", "Asia/Shanghai") or "Asia/Shanghai"))


def _organizations(cfg: Config) -> List[Dict[str, Any]]:
    return [org for org in (cfg.p("sources.github.orgs", []) or []) if isinstance(org, dict) and org.get("org")]


def _repo_excluded(full_name: str, patterns: List[str]) -> bool:
    name = full_name.split("/", 1)[-1]
    return any(fnmatch.fnmatch(name, str(pattern)) for pattern in (patterns or []))


def _repo_from_search_item(item: Dict[str, Any]) -> str:
    api_url = str(item.get("repository_url") or "")
    marker = "/repos/"
    if marker in api_url:
        return api_url.split(marker, 1)[1].strip("/")
    html_url = str(item.get("html_url") or "")
    match = re.match(r"https://github\.com/([^/]+/[^/]+)/", html_url)
    return match.group(1) if match else ""


def _blank_stats(full_name: str, label: str, priority: float) -> Dict[str, Any]:
    return {
        "full_name": full_name,
        "label": label,
        "priority": priority,
        "created_seen": 0,
        "merged_seen": 0,
        "releases_seen": 0,
        "prs_in_window": 0,
        "releases_in_window": 0,
        "new_repos_in_window": 0,
        "papers_in_window": 0,
        "feature_candidates": 0,
        "landed": 0,
        "proposed": 0,
        "errors": [],
    }


def _merge_pr(
    raw_prs: Dict[Tuple[str, int], Dict[str, Any]],
    item: Dict[str, Any],
    repo_meta: Dict[str, Any],
    window: Dict[str, Any],
) -> bool:
    full = str(repo_meta["full_name"])
    was_created = in_window(item.get("created_at"), window["start_utc"], window["end_utc"])
    was_merged = in_window(
        (item.get("pull_request") or {}).get("merged_at"),
        window["start_utc"],
        window["end_utc"],
    )
    if not (was_created or was_merged):
        return False
    number = int(item.get("number") or 0)
    if not number:
        return False
    key = (full, number)
    entry = raw_prs.setdefault(
        key,
        {
            "item": item,
            "created": False,
            "merged": False,
            "meta": dict(repo_meta),
            "stats_key": str(repo_meta.get("track") or full),
        },
    )
    entry["item"] = item
    entry["meta"] = dict(repo_meta)
    entry["created"] = bool(entry["created"] or was_created)
    entry["merged"] = bool(entry["merged"] or was_merged)
    return True


def _prepare_release_item(item: Dict[str, Any], cfg: Config) -> Optional[Dict[str, Any]]:
    prerelease_patterns = cfg.p("filters.prerelease_title_patterns", []) or []
    title_text = str(item.get("name") or item.get("tag_name") or "")
    title_prerelease = any(
        re.search(str(pattern), title_text, flags=re.I) for pattern in prerelease_patterns
    )
    if title_prerelease and bool(cfg.p("filters.skip_nightly_releases", True)):
        return None
    if not item.get("prerelease") and title_prerelease:
        item = dict(item)
        item["prerelease"] = True
    return item


def _new_repo_change(
    item: Dict[str, Any],
    org_meta: Dict[str, Any],
    window: Dict[str, Any],
) -> Optional[Change]:
    if item.get("fork") or item.get("archived"):
        return None
    full = str(item.get("full_name") or "")
    if not full:
        return None
    created = str(item.get("created_at") or "")
    if not in_window(created, window["start_utc"], window["end_utc"]):
        return None
    if _repo_excluded(full, list(org_meta.get("exclude_repo_patterns") or [])):
        return None
    name = full.split("/")[-1]
    topics = [str(topic) for topic in (item.get("topics") or []) if str(topic).strip()]
    description = str(item.get("description") or "").strip()
    body = description
    if topics:
        body = (body + "\n" if body else "") + "Topics: " + ", ".join(topics)
    return Change(
        id="repo:%s" % full,
        repo=full,
        repo_label=str(org_meta.get("label") or org_meta["org"]),
        kind="repo",
        title="新开源项目：%s" % name,
        url=str(item.get("html_url") or ("https://github.com/%s" % full)),
        author=str((item.get("owner") or {}).get("login") or ""),
        body=body,
        labels=topics,
        state="created",
        created_at=created,
        published_at=created,
        event="new_repo",
        track=str(org_meta.get("label") or org_meta["org"]),
        context=name,
        priority=float(org_meta.get("priority") or 0.9),
        feature_signal=1.0,
        feature_reasons=["新开源项目"],
    )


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
        track=str(repo_meta.get("track") or ""),
        context=str(repo_meta.get("context") or ""),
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
        track=str(repo_meta.get("track") or ""),
        context=str(repo_meta.get("context") or ""),
    )


def fetch_candidates(
    cfg: Config,
    day: str,
    offline: bool = False,
    force: bool = False,
    client: Optional[GitHubClient] = None,
) -> Dict[str, Any]:
    """Fetch PR/release/new-repo events in the report window."""
    window = _search_window(cfg, day)
    repos = _repo_map(cfg)
    orgs = _organizations(cfg)
    gh = client or GitHubClient(cfg, offline=offline, force=force)
    raw_prs: Dict[Tuple[str, int], Dict[str, Any]] = {}
    changes: List[Change] = []
    repo_stats: Dict[str, Dict[str, Any]] = {}
    for full, meta in repos.items():
        key = str(meta.get("track") or full)
        if key not in repo_stats:
            repo_stats[key] = _blank_stats(full, meta["label"], meta["priority"])
    for org in orgs:
        label = str(org.get("label") or org.get("org"))
        repo_stats[label] = _blank_stats(
            str(org.get("org")),
            label,
            float(org.get("priority", 0.9) or 0.9),
        )
    include_created = bool(cfg.p("sources.github.include_created", True))
    include_merged = bool(cfg.p("sources.github.include_merged", True))
    include_releases = bool(cfg.p("sources.github.include_releases", True))
    include_prereleases = bool(cfg.p("sources.github.include_prereleases", True))
    start_date = window["search_start"]
    end_date = window["search_end"]

    # Explicitly followed repositories (vLLM, SGLang, ...).
    for full, meta in repos.items():
        stats = repo_stats[str(meta.get("track") or full)]
        repo = dict(meta)
        repo["include_prereleases"] = include_prereleases
        log("扫描 %s" % full)
        if include_created:
            result = gh.search_prs(full, "created", start_date, end_date, sort="created")
            stats["created_seen"] = int(result.get("total_count") or 0)
            for item in result.get("items") or []:
                _merge_pr(raw_prs, item, repo, window)
        if include_merged:
            result = gh.search_prs(full, "merged", start_date, end_date, sort="updated")
            stats["merged_seen"] = int(result.get("total_count") or 0)
            for item in result.get("items") or []:
                _merge_pr(raw_prs, item, repo, window)
        if include_releases:
            result = gh.fetch_releases(full)
            stats["releases_seen"] = len(result.get("items") or [])
            for item in result.get("items") or []:
                prepared = _prepare_release_item(item, cfg)
                if prepared is None:
                    continue
                change = _normalize_release(prepared, repo, window)
                if change is not None:
                    changes.append(change)
                    stats["releases_in_window"] += 1

    # Organization-level tracking (deepseek-ai): PRs/releases across all repos
    # plus newly created repositories.
    for org in orgs:
        org_name = str(org.get("org") or "").strip()
        label = str(org.get("label") or org_name)
        priority = float(org.get("priority", 0.9) or 0.9)
        exclude_patterns = [str(p) for p in (org.get("exclude_repo_patterns") or [])]
        stats = repo_stats[label]
        org_meta = {
            "org": org_name,
            "full_name": org_name,
            "label": label,
            "priority": priority,
            "track": label,
            "include_prereleases": include_prereleases,
            "exclude_repo_patterns": exclude_patterns,
        }
        log("扫描组织 %s" % org_name)
        try:
            repo_result = gh.fetch_org_repos(
                org_name,
                max_pages=int(org.get("max_repo_pages", 5) or 5),
            )
        except GitHubError as exc:
            stats["errors"].append(str(exc))
            log("获取组织仓库失败（%s）：%s" % (org_name, exc))
            continue
        allowed: Dict[str, Dict[str, Any]] = {}
        for repo_item in repo_result.get("items") or []:
            full = str(repo_item.get("full_name") or "")
            if not full or repo_item.get("fork") or repo_item.get("archived"):
                continue
            if _repo_excluded(full, exclude_patterns):
                continue
            allowed[full] = repo_item

        if bool(org.get("include_new_repos", True)):
            for repo_item in repo_result.get("items") or []:
                change = _new_repo_change(repo_item, org_meta, window)
                if change is not None:
                    changes.append(change)
                    stats["new_repos_in_window"] += 1

        if bool(org.get("include_prs", True)):
            for qualifier, sort in (("created", "created"), ("merged", "updated")):
                if qualifier == "created" and not include_created:
                    continue
                if qualifier == "merged" and not include_merged:
                    continue
                result = gh.search_org_prs(org_name, qualifier, start_date, end_date, sort=sort)
                stats["created_seen" if qualifier == "created" else "merged_seen"] = int(
                    result.get("total_count") or 0
                )
                for item in result.get("items") or []:
                    full = _repo_from_search_item(item)
                    if not full or full not in allowed or full in repos:
                        continue
                    repo_meta = {
                        "full_name": full,
                        "label": label,
                        "priority": priority,
                        "track": label,
                        "context": full.split("/")[-1],
                        "include_prereleases": include_prereleases,
                    }
                    _merge_pr(raw_prs, item, repo_meta, window)

        if include_releases and bool(org.get("include_releases", True)):
            lookback = int(org.get("release_repo_lookback_days", 30) or 0)
            cutoff = window["start_utc"] - timedelta(days=lookback) if lookback else None
            for full, repo_item in allowed.items():
                if full in repos:
                    continue
                if cutoff is not None and repo_item.get("pushed_at"):
                    try:
                        if parse_iso(repo_item.get("pushed_at")) < cutoff:
                            continue
                    except (TypeError, ValueError):
                        pass
                try:
                    result = gh.fetch_releases(full)
                except GitHubError as exc:
                    stats["errors"].append("%s: %s" % (full, exc))
                    log("获取 Release 失败（%s）：%s" % (full, exc))
                    continue
                stats["releases_seen"] += len(result.get("items") or [])
                for item in result.get("items") or []:
                    prepared = _prepare_release_item(item, cfg)
                    if prepared is None:
                        continue
                    repo_meta = {
                        "full_name": full,
                        "label": label,
                        "priority": priority,
                        "track": label,
                        "context": full.split("/")[-1],
                        "include_prereleases": include_prereleases,
                    }
                    change = _normalize_release(prepared, repo_meta, window)
                    if change is not None:
                        changes.append(change)
                        stats["releases_in_window"] += 1

    for (_full, _number), entry in raw_prs.items():
        repo = dict(entry["meta"])
        repo["include_prereleases"] = include_prereleases
        change = _normalize_pr(
            entry["item"],
            repo,
            window,
            bool(entry["created"]),
            bool(entry["merged"]),
        )
        if change is not None:
            changes.append(change)
            stats_key = str(entry.get("stats_key") or repo["full_name"])
            if stats_key in repo_stats:
                repo_stats[stats_key]["prs_in_window"] += 1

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
        if change.kind in ("repo", "paper"):
            # New repositories and papers are already strong, explicit signals.
            if change.feature_signal < minimum:
                continue
            change.topics = detect_topics(change, cfg)
            out.append(change)
            continue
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


def ensure_track_stats(
    repo_stats: Dict[str, Dict[str, Any]],
    label: str,
    priority: float,
    full_name: str = "arxiv",
) -> None:
    if label not in repo_stats:
        repo_stats[label] = _blank_stats(full_name, label, priority)


def refresh_repo_stats(repo_stats: Dict[str, Dict[str, Any]], changes: List[Change]) -> None:
    by_group: Dict[str, List[Change]] = {}
    for change in changes:
        key = change.track or change.repo
        by_group.setdefault(key, []).append(change)
    for key, stats in repo_stats.items():
        group = by_group.get(key) or []
        stats["feature_candidates"] = len(group)
        stats["landed"] = len([c for c in group if c.is_landed])
        stats["proposed"] = len([c for c in group if c.is_proposed])
        stats["papers"] = len([c for c in group if c.kind == "paper"])
        stats["new_repos"] = len([c for c in group if c.kind == "repo"])
