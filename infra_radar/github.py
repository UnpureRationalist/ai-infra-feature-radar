"""Minimal GitHub REST client with disk caching and rate-limit handling.

Only three endpoints are used:
* ``GET /search/issues`` for PRs created / merged in the window;
* ``GET /repos/{repo}/releases`` for releases;
* ``GET /repos/{repo}/pulls/{number}`` for diff metadata of top candidates.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

from .config import Config
from .utils import ensure_dir, log, now_iso, read_json, write_json

USER_AGENT = "ai-infra-feature-radar/0.1"


class GitHubError(RuntimeError):
    def __init__(self, message: str, status: int = 0):
        super().__init__(message)
        self.status = status


class GitHubClient:
    def __init__(
        self,
        cfg: Config,
        offline: bool = False,
        force: bool = False,
        api_base: Optional[str] = None,
    ):
        self.cfg = cfg
        self.offline = bool(offline)
        self.force = bool(force)
        self.base = (api_base or str(cfg.p("sources.github.api_base", "https://api.github.com"))).rstrip("/")
        token_env = str(cfg.p("sources.github.token_env", "GITHUB_TOKEN") or "GITHUB_TOKEN")
        self.token = (os.environ.get(token_env) or os.environ.get("GH_TOKEN") or "").strip()
        if not self.token and not self.offline:
            log("未设置 GITHUB_TOKEN，使用匿名 GitHub API（Search 10 次/分钟，容易限流）")
        self.timeout = int(cfg.p("sources.github.request_timeout_sec", 30) or 30)
        self.max_retry_wait = int(cfg.p("sources.github.max_retry_wait_sec", 180) or 180)
        self.search_interval = float(
            cfg.p("sources.github.search_interval_sec", 2.2) if self.token
            else cfg.p("sources.github.unauth_search_interval_sec", 6.3)
        )
        self.core_interval = float(cfg.p("sources.github.core_interval_sec", 0.35) or 0.35)
        self.cache_enabled = bool(cfg.p("sources.github.cache_enabled", True))
        self.cache_dir: Optional[Path] = ensure_dir(cfg.cache_dir / "github") if self.cache_enabled else None
        self._last_search = 0.0
        self._last_core = 0.0
        self.request_count = 0
        self.cache_hits = 0

    # ------------------------------------------------------------------
    # transport / cache
    # ------------------------------------------------------------------
    def _cache_path(self, url: str) -> Path:
        assert self.cache_dir is not None
        key = hashlib.sha1(url.encode("utf-8")).hexdigest()
        return self.cache_dir / key[:2] / (key + ".json")

    def _read_cache(self, url: str) -> Any:
        if not self.cache_enabled:
            return None
        value = read_json(self._cache_path(url), None)
        if isinstance(value, dict) and "url" in value and "data" in value:
            if value.get("url") == url:
                self.cache_hits += 1
                return value.get("data")
        return None

    def _write_cache(self, url: str, data: Any) -> None:
        if not self.cache_enabled:
            return
        write_json(self._cache_path(url), {"url": url, "fetched_at": now_iso(), "data": data})

    def _throttle(self, search: bool) -> None:
        now = time.monotonic()
        last = self._last_search if search else self._last_core
        interval = self.search_interval if search else self.core_interval
        wait = interval - (now - last)
        if wait > 0:
            time.sleep(wait)
        if search:
            self._last_search = time.monotonic()
        else:
            self._last_core = time.monotonic()

    def _headers(self) -> Dict[str, str]:
        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": USER_AGENT,
        }
        if self.token:
            headers["Authorization"] = "Bearer " + self.token
        return headers

    @staticmethod
    def _reset_wait(headers: Any, fallback: float) -> float:
        retry_after = headers.get("Retry-After") if headers else None
        if retry_after:
            try:
                return max(0.0, float(retry_after))
            except (TypeError, ValueError):
                pass
        reset = headers.get("X-RateLimit-Reset") if headers else None
        if reset:
            try:
                return max(0.0, float(reset) - time.time())
            except (TypeError, ValueError):
                pass
        return fallback

    def _request(self, url: str, search: bool = False, refreshable: bool = False) -> Any:
        # Date-window search queries and PR detail payloads are stable enough
        # to cache. Release lists and org repo lists are live and must always
        # be refreshed online; their cache is only for --offline.
        if (not self.force and (not refreshable or self.offline)) or self.offline:
            cached = self._read_cache(url)
            if cached is not None:
                return cached
        if self.offline:
            raise GitHubError(
                "offline 模式下找不到 GitHub 缓存：%s（先联网运行一次，或不要加 --offline）" % url
            )

        last_error: Optional[Exception] = None
        for attempt in range(1, 6):
            self._throttle(search)
            req = urllib.request.Request(url, headers=self._headers(), method="GET")
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    raw = resp.read().decode("utf-8", errors="replace")
                self.request_count += 1
                data = json.loads(raw)
                self._write_cache(url, data)
                return data
            except urllib.error.HTTPError as exc:
                status = int(exc.code)
                body = ""
                try:
                    body = exc.read().decode("utf-8", errors="replace")
                except Exception:  # noqa: BLE001
                    pass
                if status in (403, 429):
                    wait = self._reset_wait(exc.headers, 20.0 * attempt)
                    if wait > self.max_retry_wait:
                        raise GitHubError(
                            "GitHub API 限流（%s），需等待约 %ds；当前上限 %ds。"
                            "请设置 GITHUB_TOKEN 或稍后重试。%s"
                            % (status, int(wait), self.max_retry_wait, body[:160]),
                            status,
                        )
                    log("GitHub API 限流（%s），等待 %.0fs 后重试 %s/5" % (status, wait + 1, attempt))
                    time.sleep(wait + 1)
                    last_error = GitHubError(body[:300], status)
                    continue
                if 500 <= status < 600 and attempt < 5:
                    wait = 2 ** (attempt - 1)
                    log("GitHub API %s，%ss 后重试 %s/5" % (status, wait, attempt))
                    time.sleep(wait)
                    last_error = GitHubError(body[:300], status)
                    continue
                raise GitHubError(
                    "GitHub API %s：%s" % (status, body[:300] or str(exc)), status
                )
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                last_error = exc
                if attempt < 5:
                    wait = min(8, 2 ** (attempt - 1))
                    log("GitHub API 网络错误（%s），%ss 后重试 %s/5" % (exc, wait, attempt))
                    time.sleep(wait)
                    continue
        raise GitHubError("GitHub API 请求失败：%s" % last_error)

    # ------------------------------------------------------------------
    # endpoints
    # ------------------------------------------------------------------
    def _search_issues(
        self,
        query: str,
        start_date: str,
        end_date: str,
        sort: str = "created",
        label: str = "",
    ) -> Dict[str, Any]:
        per_page = max(1, min(100, int(self.cfg.p("sources.github.search_per_page", 100) or 100)))
        max_pages = max(1, int(self.cfg.p("sources.github.max_search_pages", 10) or 10))
        items: List[Dict[str, Any]] = []
        total = 0
        pages = 0
        incomplete = False
        for page in range(1, max_pages + 1):
            params = urllib.parse.urlencode(
                {
                    "q": query,
                    "sort": sort,
                    "order": "desc",
                    "per_page": per_page,
                    "page": page,
                }
            )
            data = self._request(self.base + "/search/issues?" + params, search=True)
            if not isinstance(data, dict):
                raise GitHubError("unexpected search response")
            total = int(data.get("total_count") or 0)
            batch = data.get("items") or []
            pages = page
            incomplete = incomplete or bool(data.get("incomplete_results"))
            for item in batch:
                items.append(item)
            if len(batch) < per_page or len(items) >= total or len(items) >= 1000:
                break
        truncated = total > len(items)
        if truncated:
            log(
                "%s 共 %s 条，抓取 %s 条（GitHub Search 最多 1000 条）"
                % (label or query, total, len(items))
            )
        return {
            "items": items,
            "total_count": total,
            "pages": pages,
            "truncated": truncated,
            "incomplete_results": incomplete,
        }

    def search_prs(
        self,
        repo: str,
        qualifier: str,
        start_date: str,
        end_date: str,
        sort: str = "created",
    ) -> Dict[str, Any]:
        query = "repo:%s is:pr %s:%s..%s" % (repo, qualifier, start_date, end_date)
        return self._search_issues(
            query,
            start_date,
            end_date,
            sort=sort,
            label="%s %s" % (repo, qualifier),
        )

    def search_org_prs(
        self,
        org: str,
        qualifier: str,
        start_date: str,
        end_date: str,
        sort: str = "created",
    ) -> Dict[str, Any]:
        query = "org:%s is:pr %s:%s..%s" % (org, qualifier, start_date, end_date)
        return self._search_issues(
            query,
            start_date,
            end_date,
            sort=sort,
            label="%s %s" % (org, qualifier),
        )

    def fetch_releases(self, repo: str) -> Dict[str, Any]:
        per_page = max(1, min(100, int(self.cfg.p("sources.github.releases_per_repo", 10) or 10)))
        max_pages = max(1, int(self.cfg.p("sources.github.max_release_pages", 2) or 2))
        items: List[Dict[str, Any]] = []
        pages = 0
        for page in range(1, max_pages + 1):
            params = urllib.parse.urlencode({"per_page": per_page, "page": page})
            data = self._request(
                self.base + "/repos/%s/releases?%s" % (repo, params),
                refreshable=True,
            )
            if not isinstance(data, list):
                raise GitHubError("unexpected releases response for %s" % repo)
            pages = page
            items.extend(data)
            if len(data) < per_page:
                break
        return {"items": items, "pages": pages}

    def fetch_org_repos(self, org: str, max_pages: int = 5) -> Dict[str, Any]:
        per_page = 100
        max_pages = max(1, int(max_pages or 1))
        items: List[Dict[str, Any]] = []
        pages = 0
        for page in range(1, max_pages + 1):
            params = urllib.parse.urlencode(
                {"per_page": per_page, "page": page, "sort": "created", "direction": "desc"}
            )
            data = self._request(
                self.base + "/orgs/%s/repos?%s" % (org, params),
                refreshable=True,
            )
            if not isinstance(data, list):
                raise GitHubError("unexpected org repos response for %s" % org)
            pages = page
            items.extend(data)
            if len(data) < per_page:
                break
        return {"items": items, "pages": pages}

    def fetch_pr_detail(self, repo: str, number: int) -> Dict[str, Any]:
        data = self._request(self.base + "/repos/%s/pulls/%s" % (repo, number))
        if not isinstance(data, dict):
            raise GitHubError("unexpected pull response for %s#%s" % (repo, number))
        return data
