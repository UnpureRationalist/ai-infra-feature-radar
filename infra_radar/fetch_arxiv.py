"""Track new DeepSeek papers through the arXiv API.

DeepSeek flagship papers expose the collective author ``DeepSeek-AI``. Some
other official model papers (e.g. OCR) use the same names but not the collective
author, so a second, strict title query covers the ``DeepSeek-*`` model series.
The title query is intentionally narrow; see ``sources.arxiv`` in config.yaml.
"""
from __future__ import annotations

import hashlib
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List, Optional

from .config import Config
from .models import Change
from .timeutil import in_window, report_window
from .utils import ensure_dir, log, write_text

ATOM = "http://www.w3.org/2005/Atom"
ARXIV = "http://arxiv.org/schemas/atom"
NS = {"a": ATOM, "arxiv": ARXIV}
USER_AGENT = "ai-infra-feature-radar/0.1"


def _matches(patterns: List[str], text: str) -> bool:
    for pattern in patterns or []:
        try:
            if re.search(str(pattern), text or "", flags=re.I):
                return True
        except re.error:
            if str(pattern).lower() in (text or "").lower():
                return True
    return False


def _cache_path(cfg: Config, url: str, day: str = "") -> Path:
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()
    day_dir = day or "shared"
    return ensure_dir(cfg.cache_dir / "arxiv" / day_dir / key[:2]) / (key + ".xml")


def _fetch_xml(
    cfg: Config,
    url: str,
    offline: bool = False,
    force: bool = False,
    day: str = "",
) -> Optional[str]:
    cache_enabled = bool(cfg.p("sources.arxiv.cache_enabled", True))
    path = _cache_path(cfg, url, day=day)
    if cache_enabled and (offline or not force) and path.is_file():
        try:
            return path.read_text(encoding="utf-8")
        except OSError:
            pass
    if offline:
        log("offline 模式下缺少 arXiv 缓存，跳过：%s" % url)
        return None

    timeout = int(cfg.p("sources.arxiv.request_timeout_sec", 40) or 40)
    last: Optional[Exception] = None
    for attempt in range(1, 4):
        req = urllib.request.Request(
            url,
            headers={"User-Agent": USER_AGENT, "Accept": "application/atom+xml"},
            method="GET",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
            if cache_enabled:
                write_text(path, raw)
            return raw
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError) as exc:
            last = exc
            if attempt < 3:
                wait = 2 ** attempt
                log("arXiv 请求失败（%s），%ss 后重试 %s/3" % (exc, wait, attempt))
                time.sleep(wait)
    log("arXiv 请求失败，跳过该查询：%s" % last)
    return None


def _text(entry: ET.Element, path: str) -> str:
    node = entry.find(path, NS)
    return (node.text or "").strip() if node is not None else ""


def _parse_entries(xml: str) -> List[Dict[str, Any]]:
    try:
        root = ET.fromstring(xml)
    except ET.ParseError as exc:
        log("arXiv XML 解析失败：%s" % exc)
        return []
    out: List[Dict[str, Any]] = []
    for entry in root.findall("a:entry", NS):
        raw_id = _text(entry, "a:id").rsplit("/abs/", 1)[-1]
        paper_id = re.sub(r"v\d+$", "", raw_id)
        if not paper_id:
            continue
        title = re.sub(r"\s+", " ", _text(entry, "a:title")).strip()
        summary = re.sub(r"\s+", " ", _text(entry, "a:summary")).strip()
        authors = [
            (author.findtext("a:name", default="", namespaces=NS) or "").strip()
            for author in entry.findall("a:author", NS)
        ]
        authors = [author for author in authors if author]
        categories = [
            str(node.get("term") or "")
            for node in entry.findall("a:category", NS)
            if node.get("term")
        ]
        primary_node = entry.find("arxiv:primary_category", NS)
        primary = str(primary_node.get("term") or "") if primary_node is not None else ""
        out.append(
            {
                "id": paper_id,
                "title": title,
                "summary": summary,
                "authors": authors,
                "categories": categories,
                "primary": primary,
                "published": _text(entry, "a:published"),
                "updated": _text(entry, "a:updated"),
                "url": "https://arxiv.org/abs/%s" % paper_id,
            }
        )
    return out


def fetch_candidates(
    cfg: Config,
    day: str,
    offline: bool = False,
    force: bool = False,
) -> Dict[str, Any]:
    if not bool(cfg.p("sources.arxiv.enabled", True)):
        return {"changes": [], "queries": [], "papers_in_window": 0}
    window = report_window(
        day,
        str(cfg.p("sources.github.window_timezone", "Asia/Shanghai") or "Asia/Shanghai"),
    )
    include_patterns = [str(x) for x in (cfg.p("sources.arxiv.title_include_patterns", []) or [])]
    exclude_patterns = [str(x) for x in (cfg.p("sources.arxiv.title_exclude_patterns", []) or [])]
    changes: List[Change] = []
    seen: Dict[str, Change] = {}
    queries = []
    last_request = 0.0
    interval = float(cfg.p("sources.arxiv.request_interval_sec", 3.0) or 3.0)

    for query in cfg.p("sources.arxiv.queries", []) or []:
        if not isinstance(query, dict):
            continue
        search_query = str(query.get("query") or "").strip()
        if not search_query:
            continue
        track = str(query.get("track") or query.get("label") or "Paper")
        label = str(query.get("label") or track)
        source_label = str(query.get("source_label") or track)
        qid = str(query.get("id") or search_query)
        title_filter = bool(query.get("title_filter", False))
        priority = float(query.get("priority", 0.85) or 0.85)
        max_results = max(1, int(query.get("max_results", 100) or 100))
        wait = interval - (time.monotonic() - last_request)
        if last_request and wait > 0:
            time.sleep(wait)
        last_request = time.monotonic()
        params = urllib.parse.urlencode(
            {
                "search_query": search_query,
                "start": 0,
                "max_results": max_results,
                "sortBy": "submittedDate",
                "sortOrder": "descending",
            }
        )
        url = "https://export.arxiv.org/api/query?" + params
        xml = _fetch_xml(cfg, url, offline=offline, force=force, day=day)
        if not xml:
            continue
        entries = _parse_entries(xml)
        count = 0
        for item in entries:
            title = str(item.get("title") or "")
            if title_filter:
                if include_patterns and not _matches(include_patterns, title):
                    continue
                if exclude_patterns and _matches(exclude_patterns, title):
                    continue
            published = str(item.get("published") or "")
            if not in_window(published, window["start_utc"], window["end_utc"]):
                continue
            paper_id = str(item["id"])
            if paper_id in seen:
                continue
            authors = list(item.get("authors") or [])
            author = "DeepSeek-AI" if any("DeepSeek-AI" in a for a in authors) else (authors[0] if authors else "")
            change = Change(
                id="paper:arxiv:%s" % paper_id,
                repo="arxiv",
                repo_label=label,
                kind="paper",
                title=title,
                url=str(item.get("url") or ("https://arxiv.org/abs/%s" % paper_id)),
                author=author,
                body=str(item.get("summary") or ""),
                labels=list(item.get("categories") or [])[:2],
                state="published",
                created_at=published,
                updated_at=str(item.get("updated") or ""),
                published_at=published,
                event="paper",
                track=track,
                context="论文",
                priority=priority,
                feature_signal=0.95 if source_label.endswith("官方论文") else 0.85,
                feature_reasons=[source_label],
            )
            seen[paper_id] = change
            changes.append(change)
            count += 1
        queries.append({"id": qid, "track": track, "seen": len(entries), "papers": count})

    return {
        "changes": changes,
        "queries": queries,
        "papers_in_window": len(changes),
    }
