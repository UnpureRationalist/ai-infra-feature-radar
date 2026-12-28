"""Offline tests for Infra Feature Radar."""
import copy
import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from infra_radar.classify import detect_feature
from infra_radar.config import Config, DEFAULTS
from infra_radar.fetch_arxiv import fetch_candidates as fetch_arxiv_candidates
from infra_radar.fetch_github import apply_feature_filter, fetch_candidates, refresh_repo_stats
from infra_radar.key_updates import (
    build_updates,
    finalize_score as finalize_update_score,
    select_daily,
)
from infra_radar.llm_cache import LLMCache
from infra_radar.models import Change
from infra_radar.pipeline import existing_report_meta, run_digest
from infra_radar.report import build_brief, render_html, write_report
from infra_radar.scoring import assign_sections, choose_llm_candidates, finalize_score, heuristic_score
from infra_radar.site import build_site
from infra_radar.summarize import summarize_with_llm
from infra_radar.timeutil import report_window, resolve_report_day
from infra_radar.update_summarize import summarize_updates_with_llm

REPO = {"full_name": "vllm-project/vllm", "label": "vLLM", "priority": 1.0}


def make_config(tmp: str) -> Config:
    cfg = Config(copy.deepcopy(DEFAULTS), Path(tmp) / "config.yaml")
    cfg.set("sources.github.repos", [REPO])
    cfg.set("sources.github.orgs", [])
    cfg.set("sources.arxiv.enabled", False)
    cfg.set("sources.arxiv.request_interval_sec", 0)
    cfg.set("report.dir", str(Path(tmp) / "reports"))
    cfg.set("report.data_dir", str(Path(tmp) / "data"))
    cfg.set("report.archive_page_size", 1)
    cfg.set("llm.enabled", False)
    cfg._prepare_paths()
    return cfg


def make_change(
    number: int,
    title: str,
    event: str,
    labels=None,
    draft: bool = False,
    comments: int = 0,
    reactions: int = 0,
    details: bool = True,
) -> Change:
    change = Change(
        id="pr:vllm-project/vllm#%s" % number,
        repo="vllm-project/vllm",
        repo_label="vLLM",
        kind="pr",
        number=number,
        title=title,
        url="https://github.com/vllm-project/vllm/pull/%s" % number,
        author="alice",
        body="Adds a new serving feature for KV cache and scheduler.",
        labels=list(labels or []),
        state="merged" if event == "merged" else "open",
        draft=draft,
        created_at="2026-12-21T02:00:00Z",
        merged_at="2026-12-21T06:00:00Z" if event == "merged" else "",
        event=event,
        created_in_window=True,
        merged_in_window=event == "merged",
        comments=comments,
        reactions=reactions,
        priority=1.0,
        details_loaded=details,
        changed_files=12,
        additions=320,
        deletions=40,
    )
    change.feature_signal = 1.0 if labels else 0.9
    change.feature_reasons = ["显式 feature 标签"] if labels else ["标题命中新增功能 / 增强模式"]
    change.topics = ["KV Cache/显存", "推理/服务"]
    return change


def make_raw_pr(
    number: int,
    title: str,
    state: str = "open",
    labels=None,
    draft: bool = False,
    created_at: str = "2026-12-21T01:00:00Z",
    merged_at: str = "",
    repo: str = "vllm-project/vllm",
) -> dict:
    return {
        "number": number,
        "title": title,
        "html_url": "https://github.com/%s/pull/%s" % (repo, number),
        "repository_url": "https://api.github.com/repos/%s" % repo,
        "user": {"login": "alice"},
        "labels": [{"name": label} for label in (labels or [])],
        "state": state,
        "draft": draft,
        "created_at": created_at,
        "updated_at": created_at,
        "body": "This PR adds support for a new serving feature.",
        "comments": 3,
        "reactions": {"total_count": 2},
        "author_association": "CONTRIBUTOR",
        "pull_request": {"merged_at": merged_at or None},
    }


class FakeRelease(dict):
    pass


def arxiv_entry(
    paper_id: str,
    title: str,
    authors,
    published: str = "2026-09-17T12:00:00Z",
) -> str:
    author_xml = "".join("<author><name>%s</name></author>" % name for name in authors)
    return (
        "<entry>"
        "<id>http://arxiv.org/abs/%s</id>"
        "<title>%s</title>"
        "<summary>Paper abstract.</summary>"
        "<published>%s</published>"
        "<updated>%s</updated>"
        "%s"
        "<arxiv:primary_category term=\"cs.CL\"/>"
        "<category term=\"cs.CL\"/>"
        "</entry>" % (paper_id, title, published, published, author_xml)
    )


def arxiv_feed(*entries) -> str:
    return (
        "<feed xmlns=\"http://www.w3.org/2005/Atom\" "
        "xmlns:arxiv=\"http://arxiv.org/schemas/atom\">"
        + "".join(entries)
        + "</feed>"
    )


class FakeClient:
    def __init__(
        self,
        created,
        merged,
        releases,
        detail=None,
        org_repos=None,
        org_created=None,
        org_merged=None,
        releases_by_repo=None,
    ):
        self.created = created
        self.merged = merged
        self.releases = releases
        self.detail = detail or {"additions": 300, "deletions": 50, "changed_files": 9}
        self.search_calls = 0
        self.org_repos = org_repos or []
        self.org_created = org_created or []
        self.org_merged = org_merged or []
        self.releases_by_repo = releases_by_repo or {}

    def search_prs(self, repo, qualifier, start_date, end_date, sort="created"):
        self.search_calls += 1
        items = self.created if qualifier == "created" else self.merged
        return {
            "items": items,
            "total_count": len(items),
            "pages": 1,
            "truncated": False,
            "incomplete_results": False,
        }

    def search_org_prs(self, org, qualifier, start_date, end_date, sort="created"):
        self.search_calls += 1
        items = self.org_created if qualifier == "created" else self.org_merged
        return {
            "items": items,
            "total_count": len(items),
            "pages": 1,
            "truncated": False,
            "incomplete_results": False,
        }

    def fetch_org_repos(self, org, max_pages=5):
        return {"items": self.org_repos, "pages": 1}

    def fetch_releases(self, repo):
        items = self.releases_by_repo.get(repo, self.releases)
        return {"items": items, "pages": 1}

    def fetch_pr_detail(self, repo, number):
        return self.detail


class FakeLLM:
    def __init__(self, cache_dir: Path):
        self.available = True
        self.cache = LLMCache(cache_dir)
        self.calls = 0
        self.prompt_tokens = 0
        self.completion_tokens = 0

    def model_for(self, role):
        return "fake-model"

    def chat_json(self, messages, role="summary", max_tokens=None):
        self.calls += 1
        self.prompt_tokens += 120
        self.completion_tokens += 60
        content = messages[-1]["content"]
        if "请处理以下关键动态：\n" in content:
            payload = json.loads(content.split("请处理以下关键动态：\n", 1)[1])
        else:
            payload = json.loads(content.split("请处理以下条目：\n", 1)[1])
        return {
            "results": [
                {
                    "id": item["id"],
                    "summary_zh": "中文摘要：这个 PR 增加了新的能力。",
                    "why_zh": "对 AI Infra 负载有价值。",
                    "importance": 4,
                }
                for item in payload
            ]
        }


class TimeAndFeatureTests(unittest.TestCase):
    def test_report_window_uses_previous_full_beijing_day(self):
        window = report_window("2026-12-22", "Asia/Shanghai")
        self.assertEqual(window["start_utc"].isoformat(), "2026-12-20T16:00:00+00:00")
        self.assertEqual(window["end_utc"].isoformat(), "2026-12-21T16:00:00+00:00")
        self.assertEqual(window["search_start"], "2026-12-20")
        self.assertEqual(window["search_end"], "2026-12-21")

    def test_report_day_uses_digest_timezone_not_runner_clock(self):
        now = datetime(2026, 12, 21, 16, 52, tzinfo=timezone.utc)
        self.assertEqual(
            resolve_report_day(now=now, timezone_name="Asia/Shanghai"),
            "2026-12-22",
        )
        self.assertEqual(
            resolve_report_day(day="2026-12-22", lag=1, timezone_name="Asia/Shanghai"),
            "2026-12-21",
        )

    def test_production_config_includes_strata_track(self):
        cfg = Config.load(str(Path(__file__).resolve().parent.parent / "config.yaml"))
        repo = next(
            (
                item
                for item in cfg.repos
                if str(item.get("full_name") or "").lower() == "niko1221/strata"
            ),
            None,
        )
        self.assertIsNotNone(repo)
        self.assertEqual(repo.get("track"), "Strata")
        self.assertEqual(repo.get("label"), "Strata")

    def test_detect_feature(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            feature = make_change(1, "Add support for FP8 KV cache", "opened", labels=["feature"])
            signal, reasons = detect_feature(feature, cfg)
            self.assertEqual(signal, 1.0)
            self.assertTrue(reasons)

            title_only = make_change(2, "feat: add speculative decoding", "opened")
            signal, _ = detect_feature(title_only, cfg)
            self.assertEqual(signal, 0.9)

            bug = make_change(3, "[Bugfix] Fix crash in scheduler", "merged", labels=["bug"])
            signal, _ = detect_feature(bug, cfg)
            self.assertEqual(signal, 0.0)

            perf = make_change(4, "Optimize CPU MoE kernels", "merged", labels=["performance"])
            signal, _ = detect_feature(perf, cfg)
            self.assertEqual(signal, 0.9)

            perf_bug = make_change(
                5, "[Bugfix][Benchmark] Fix sweep plots", "opened", labels=["bug", "performance"]
            )
            signal, _ = detect_feature(perf_bug, cfg)
            self.assertEqual(signal, 0.0)

            perf_ci = make_change(6, "[Test] Run prefix cache tests", "opened", labels=["performance", "ci/build"])
            signal, _ = detect_feature(perf_ci, cfg)
            self.assertEqual(signal, 0.0)

            perf_run_ci = make_change(
                7, "[Perf] Optimize CPU MoE kernels", "merged", labels=["performance", "run-ci"]
            )
            signal, _ = detect_feature(perf_run_ci, cfg)
            self.assertEqual(signal, 0.9)

            release = Change(
                id="release:vllm-project/vllm@v1",
                repo="vllm-project/vllm",
                repo_label="vLLM",
                kind="release",
                title="v1.0.0",
                url="https://example.invalid/release",
                event="released",
                body="New release.",
            )
            signal, _ = detect_feature(release, cfg)
            self.assertEqual(signal, 0.86)


class FetchTests(unittest.TestCase):
    def test_fetch_candidates_normalizes_and_dedupes(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            open_pr = make_raw_pr(100, "feat: add speculative decoding", labels=["enhancement"])
            merged_pr = make_raw_pr(
                101,
                "[Feature] Support FP8 KV cache",
                state="closed",
                labels=["feature"],
                merged_at="2026-12-21T08:00:00Z",
            )
            closed = make_raw_pr(102, "closed without merge", state="closed")
            release = FakeRelease(
                {
                    "name": "v0.34.0",
                    "tag_name": "v0.34.0",
                    "html_url": "https://github.com/vllm-project/vllm/releases/tag/v0.34.0",
                    "draft": False,
                    "prerelease": False,
                    "published_at": "2026-12-21T03:00:00Z",
                    "created_at": "2026-12-21T03:00:00Z",
                    "body": "Release notes.",
                    "author": {"login": "bob"},
                }
            )
            nightly = FakeRelease(
                {
                    "name": "Nightly 2026-12-21",
                    "tag_name": "nightly-2026-12-21",
                    "html_url": "https://github.com/vllm-project/vllm/releases/tag/nightly-2026-12-21",
                    "draft": False,
                    "prerelease": True,
                    "published_at": "2026-12-21T04:00:00Z",
                    "created_at": "2026-12-21T04:00:00Z",
                    "body": "Nightly build.",
                    "author": {"login": "bob"},
                }
            )
            client = FakeClient([open_pr, merged_pr, closed], [merged_pr], [release, nightly])
            fetched = fetch_candidates(cfg, "2026-12-22", client=client)
            ids = sorted(change.id for change in fetched["changes"])
            self.assertEqual(
                ids,
                [
                    "pr:vllm-project/vllm#100",
                    "pr:vllm-project/vllm#101",
                    "release:vllm-project/vllm@v0.34.0",
                ],
            )
            by_id = {change.id: change for change in fetched["changes"]}
            self.assertEqual(by_id["pr:vllm-project/vllm#100"].event, "opened")
            self.assertEqual(by_id["pr:vllm-project/vllm#101"].event, "merged")
            self.assertEqual(by_id["release:vllm-project/vllm@v0.34.0"].event, "released")
            self.assertEqual(fetched["repo_stats"]["vllm-project/vllm"]["prs_in_window"], 2)
            self.assertEqual(fetched["repo_stats"]["vllm-project/vllm"]["releases_in_window"], 1)

    def test_repo_track_collects_prs_and_releases(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            cfg.set(
                "sources.github.repos",
                [
                    {
                        "full_name": "Niko1221/Strata",
                        "label": "Strata",
                        "priority": 0.90,
                        "track": "Strata",
                    }
                ],
            )
            open_pr = make_raw_pr(
                12057,
                "[Engine] Add opt-in FP16 streaming MoE kernels",
                labels=["feature"],
                created_at="2026-12-27T01:00:00Z",
                repo="Niko1221/Strata",
            )
            release = FakeRelease(
                {
                    "name": "Strata 0.2.44",
                    "tag_name": "v0.2.44",
                    "html_url": "https://github.com/Niko1221/Strata/releases/tag/v0.2.44",
                    "draft": False,
                    "prerelease": False,
                    "published_at": "2026-12-27T03:00:00Z",
                    "created_at": "2026-12-27T03:00:00Z",
                    "body": "Release notes.",
                    "author": {"login": "niko1221"},
                }
            )
            client = FakeClient([open_pr], [], [release])
            fetched = fetch_candidates(cfg, "2026-12-28", client=client)
            by_id = {change.id: change for change in fetched["changes"]}
            self.assertEqual(by_id["pr:Niko1221/Strata#12057"].track, "Strata")
            self.assertEqual(by_id["release:Niko1221/Strata@v0.2.44"].track, "Strata")
            stats = fetched["repo_stats"]["Strata"]
            self.assertEqual(stats["prs_in_window"], 1)
            self.assertEqual(stats["releases_in_window"], 1)

    def test_apply_feature_filter(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            changes = [
                make_change(1, "Add support for new kernel", "opened", labels=["feature"]),
                make_change(2, "Fix crash in scheduler", "merged", labels=["bug"]),
                make_change(3, "feat: add new scheduler", "opened"),
            ]
            filtered = apply_feature_filter(changes, cfg)
            self.assertEqual([c.number for c in filtered], [1, 3])


class DeepSeekTrackingTests(unittest.TestCase):
    def test_org_tracks_repos_prs_releases_and_skips_awesome(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            cfg.set(
                "sources.github.orgs",
                [
                    {
                        "org": "deepseek-ai",
                        "label": "DeepSeek",
                        "priority": 0.95,
                        "include_prs": True,
                        "include_releases": True,
                        "include_new_repos": True,
                        "exclude_repo_patterns": ["awesome-*"],
                        "max_repo_pages": 5,
                    }
                ],
            )
            org_repos = [
                {
                    "full_name": "deepseek-ai/DeepShell",
                    "team": "deepseek",
                    "created_at": "2026-10-16T07:47:23Z",
                    "fork": False,
                    "archived": False,
                    "description": "scheduling runtime",
                    "topics": ["scheduling"],
                    "html_url": "https://github.com/deepseek-ai/DeepShell",
                    "owner": {"login": "deepseek-ai"},
                },
                {
                    "full_name": "deepseek-ai/DeepNew",
                    "created_at": "2026-12-21T04:00:00Z",
                    "fork": False,
                    "archived": False,
                    "description": "brand new project",
                    "topics": ["llm"],
                    "html_url": "https://github.com/deepseek-ai/DeepNew",
                    "owner": {"login": "deepseek-ai"},
                },
                {
                    "full_name": "deepseek-ai/awesome-deepseek-integration",
                    "created_at": "2026-12-21T04:00:00Z",
                    "fork": False,
                    "archived": False,
                    "description": "community list",
                    "topics": [],
                    "html_url": "https://github.com/deepseek-ai/awesome-deepseek-integration",
                    "owner": {"login": "deepseek-ai"},
                },
            ]
            open_pr = make_raw_pr(
                1,
                "feat: add a new scheduler",
                labels=["feature"],
                repo="deepseek-ai/DeepShell",
            )
            merged_pr = make_raw_pr(
                2,
                "Add support for cache",
                state="closed",
                labels=["feature"],
                created_at="2026-12-10T01:00:00Z",
                merged_at="2026-12-21T08:00:00Z",
                repo="deepseek-ai/DeepShell",
            )
            awesome_pr = make_raw_pr(
                3,
                "Add provider",
                labels=["feature"],
                repo="deepseek-ai/awesome-deepseek-integration",
            )
            release = FakeRelease(
                {
                    "name": "v1.0.0",
                    "tag_name": "v1.0.0",
                    "html_url": "https://github.com/deepseek-ai/DeepShell/releases/tag/v1.0.0",
                    "draft": False,
                    "prerelease": False,
                    "published_at": "2026-12-21T03:00:00Z",
                    "created_at": "2026-12-21T03:00:00Z",
                    "body": "Release notes.",
                    "author": {"login": "deepseek-ai"},
                }
            )
            client = FakeClient(
                [],
                [],
                [],
                org_repos=org_repos,
                org_created=[open_pr, awesome_pr],
                org_merged=[merged_pr],
                releases_by_repo={"deepseek-ai/DeepShell": [release]},
            )
            fetched = fetch_candidates(cfg, "2026-12-22", client=client)
            changes = fetched["changes"]
            ids = sorted(change.id for change in changes)
            self.assertEqual(
                ids,
                [
                    "pr:deepseek-ai/DeepShell#1",
                    "pr:deepseek-ai/DeepShell#2",
                    "release:deepseek-ai/DeepShell@v1.0.0",
                    "repo:deepseek-ai/DeepNew",
                ],
            )
            by_id = {change.id: change for change in changes}
            self.assertEqual(by_id["repo:deepseek-ai/DeepNew"].event, "new_repo")
            self.assertEqual(by_id["repo:deepseek-ai/DeepNew"].track, "DeepSeek")
            self.assertEqual(by_id["repo:deepseek-ai/DeepNew"].context, "DeepNew")
            self.assertEqual(by_id["pr:deepseek-ai/DeepShell#2"].event, "merged")
            self.assertEqual(by_id["pr:deepseek-ai/DeepShell#2"].repo_label, "DeepSeek")
            stats = fetched["repo_stats"]["DeepSeek"]
            self.assertEqual(stats["new_repos_in_window"], 1)
            self.assertEqual(stats["prs_in_window"], 2)
            self.assertEqual(stats["releases_in_window"], 1)

            features = apply_feature_filter(changes, cfg)
            refresh_repo_stats(fetched["repo_stats"], features)
            self.assertEqual(len(features), 4)
            self.assertEqual(fetched["repo_stats"]["DeepSeek"]["feature_candidates"], 4)
            self.assertEqual(fetched["repo_stats"]["DeepSeek"]["landed"], 3)
            self.assertEqual(fetched["repo_stats"]["DeepSeek"]["proposed"], 1)

    def test_llm_prefilter_reserves_track_items(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            cfg.set("scoring.llm_prefilter_proposed", 8)
            cfg.set("scoring.llm_prefilter_track", 3)
            cfg.set("scoring.llm_max_items", 24)
            vendored = [make_change(i, "feat: add feature %s" % i, "opened", labels=["feature"]) for i in range(30)]
            deepseek = [
                make_change(1000 + i, "feat: deepseek feature %s" % i, "opened", labels=["feature"])
                for i in range(3)
            ]
            for item in deepseek:
                item.track = "DeepSeek"
                item.repo_label = "DeepSeek"
            for item in vendored + deepseek:
                heuristic_score(item, cfg)
                finalize_score(item, cfg)
            chosen = choose_llm_candidates(vendored + deepseek, cfg)
            self.assertTrue(any(item.track == "DeepSeek" for item in chosen))

    def test_arxiv_official_and_series_deduped(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            cfg.set("sources.arxiv.enabled", True)
            official = arxiv_feed(
                arxiv_entry("2609.10001v1", "DeepSeek-V5 Technical Report", ["DeepSeek-AI", "A. Author"])
            )
            series = arxiv_feed(
                arxiv_entry("2609.10001v1", "DeepSeek-V5 Technical Report", ["DeepSeek-AI"]),
                arxiv_entry("2609.10002v1", "DeepSeek-OCR 9: New method", ["B. Author"]),
                arxiv_entry("2609.10003v1", "DeepSeek-V5 on AMD gfx90a", ["C. Author"]),
            )
            with patch("infra_radar.fetch_arxiv._fetch_xml", side_effect=[official, series]):
                result = fetch_arxiv_candidates(cfg, "2026-09-18", offline=True)
            self.assertEqual(result["papers_in_window"], 2)
            ids = sorted(change.id for change in result["changes"])
            self.assertEqual(ids, ["paper:arxiv:2609.10001", "paper:arxiv:2609.10002"])
            by_id = {change.id: change for change in result["changes"]}
            official_change = by_id["paper:arxiv:2609.10001"]
            self.assertEqual(official_change.track, "DeepSeek")
            self.assertEqual(official_change.context, "论文")
            self.assertAlmostEqual(official_change.feature_signal, 0.95)
            self.assertEqual(official_change.author, "DeepSeek-AI")
            series_change = by_id["paper:arxiv:2609.10002"]
            self.assertAlmostEqual(series_change.feature_signal, 0.85)
            self.assertEqual(series_change.author, "B. Author")


class ScoringTests(unittest.TestCase):
    def test_ranking_and_sections(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            merged = make_change(1, "[Feature] Support FP8 KV cache", "merged", labels=["feature"], comments=10, reactions=5)
            opened = make_change(2, "feat: add speculative decoding", "opened")
            release = Change(
                id="release:vllm-project/vllm@v1",
                repo="vllm-project/vllm",
                repo_label="vLLM",
                kind="release",
                title="v1.0.0",
                url="https://example.invalid/release",
                event="released",
                priority=1.0,
                feature_signal=0.86,
                topics=["推理/服务"],
            )
            items = [opened, merged, release]
            for item in items:
                heuristic_score(item, cfg)
                finalize_score(item, cfg)
            focus, proposed, _table, ranked = assign_sections(items, cfg)
            self.assertEqual(ranked[0].id, merged.id)
            self.assertIn(merged, focus)
            self.assertIn(release, focus)
            self.assertEqual([c.id for c in proposed], [opened.id])
            self.assertGreater(merged.final, opened.final)

    def test_llm_summary_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            changes = [make_change(1, "Add support for new kernel", "opened", labels=["feature"])]
            llm = FakeLLM(Path(tmp) / "llm")
            stats = summarize_with_llm(cfg, llm, changes)
            self.assertEqual(stats["llm_items"], 1)
            self.assertEqual(llm.calls, 1)
            self.assertEqual(changes[0].summary_source, "llm")
            self.assertEqual(changes[0].importance, 4.0)
            self.assertTrue(changes[0].summary_zh.startswith("中文摘要"))

            stats2 = summarize_with_llm(cfg, llm, changes)
            self.assertEqual(stats2["llm_items"], 1)
            self.assertEqual(stats2["cache_hits"], 1)
            self.assertEqual(llm.calls, 1)


class KeyUpdateTests(unittest.TestCase):
    def test_release_groups_linked_prs(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            release = Change(
                id="release:vllm-project/vllm@v1.0.0",
                repo="vllm-project/vllm",
                repo_label="vLLM",
                kind="release",
                title="v1.0.0",
                url="https://github.com/vllm-project/vllm/releases/tag/v1.0.0",
                body="Changelog: https://github.com/vllm-project/vllm/pull/1",
                state="released",
                published_at="2026-12-21T03:00:00Z",
                created_at="2026-12-21T03:00:00Z",
                event="released",
                priority=1.0,
                feature_signal=0.86,
                feature_reasons=["新版本发布"],
            )
            pr1 = make_change(1, "[Feature] Support FP8 KV cache", "merged", labels=["feature"])
            pr2 = make_change(2, "feat: add speculative decoding", "merged", labels=["feature"])
            for item in (release, pr1, pr2):
                heuristic_score(item, cfg)
            updates = build_updates([release, pr1, pr2])
            self.assertEqual(len(updates), 2)
            release_update = [u for u in updates if u.kind == "release"][0]
            self.assertEqual(release_update.member_count, 2)
            self.assertEqual(release_update.cluster_rule, "release")

    def test_issue_series_and_model_clusters(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            issue_a = make_change(10, "feat: add issue part a", "merged", labels=["feature"])
            issue_a.body = "Fixes #42"
            issue_b = make_change(11, "feat: add issue part b", "merged", labels=["feature"])
            issue_b.body = "Part of #42"
            for item in (issue_a, issue_b):
                heuristic_score(item, cfg)
            updates = build_updates([issue_a, issue_b])
            self.assertEqual(len(updates), 1)
            self.assertEqual(updates[0].cluster_rule, "issue")
            self.assertEqual(updates[0].member_count, 2)

            stack_a = make_change(20, "[Feat] [Intel] GLM-5.3-Flash: [4/N] Add mHC CPU kernels", "merged", labels=["feature"])
            stack_b = make_change(21, "[Feat] [Intel] GLM-5.3-Flash: [5/N] Add mHC CPU kernels", "merged", labels=["feature"])
            model_a = make_change(30, "Add Muse Glimmer 1.5 support", "merged", labels=["feature"])
            model_b = make_change(31, "Enable Muse Glimmer 1.5 on CPU", "merged", labels=["feature"])
            for item in (stack_a, stack_b, model_a, model_b):
                heuristic_score(item, cfg)
            stack_updates = build_updates([stack_a, stack_b])
            self.assertEqual(stack_updates[0].cluster_rule, "stack")
            self.assertEqual(stack_updates[0].member_count, 2)
            model_updates = build_updates([model_a, model_b])
            self.assertEqual(model_updates[0].cluster_rule, "model")
            self.assertEqual(model_updates[0].kind, "model_support")

    def test_daily_budget_and_in_progress(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            changes = [
                make_change(i, "feat: add feature %s" % i, "merged", labels=["feature"])
                for i in range(10)
            ]
            changes.append(make_change(99, "feat: add proposed feature", "opened", labels=["feature"]))
            for item in changes:
                heuristic_score(item, cfg)
            updates = build_updates(changes)
            daily = select_daily(updates, cfg)
            self.assertEqual(len(daily["must"]), 3)
            self.assertEqual(len(daily["scan"]), 5)
            self.assertEqual(len(daily["in_progress"]), 1)
            self.assertTrue(all(update.is_landed for update in daily["must"] + daily["scan"]))

    def test_update_llm_summary_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            change = make_change(1, "feat: add a new scheduler", "merged", labels=["feature"])
            heuristic_score(change, cfg)
            updates = build_updates([change])
            llm = FakeLLM(Path(tmp) / "llm")
            stats = summarize_updates_with_llm(cfg, llm, updates)
            self.assertEqual(stats["llm_items"], 1)
            self.assertEqual(llm.calls, 1)
            self.assertEqual(updates[0].summary_source, "llm")
            self.assertTrue(updates[0].summary_zh.startswith("中文摘要"))
            stats2 = summarize_updates_with_llm(cfg, llm, updates)
            self.assertEqual(stats2["cache_hits"], 1)
            self.assertEqual(llm.calls, 1)


class ReportAndSiteTests(unittest.TestCase):
    def _brief(self, cfg: Config, day: str, changes, meta=None):
        window = report_window(day, "Asia/Shanghai")
        for change in changes:
            heuristic_score(change, cfg)
        updates = build_updates(changes)
        for update in updates:
            finalize_update_score(update, cfg)
        daily = select_daily(updates, cfg)
        repo_stats = {
            "vllm-project/vllm": {"full_name": "vllm-project/vllm", "label": "vLLM", "priority": 1.0},
        }
        brief = build_brief(
            day,
            cfg,
            window,
            daily,
            repo_stats,
            meta or {"candidates": len(changes), "feature_candidates": len(changes), "llm_model": "heuristic"},
        )
        return brief, updates, daily

    def test_report_and_site_pagination(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            changes = [
                make_change(1, "[Feature] Support FP8 KV cache", "merged", labels=["feature"]),
                make_change(2, "feat: add speculative decoding", "opened"),
            ]
            for day in ("2026-12-22", "2026-12-14"):
                brief, _updates, _daily = self._brief(cfg, day, changes)
                write_report(day, cfg, brief)
            out = Path(tmp) / "site"
            entries = build_site(cfg.reports_dir, out, cfg=cfg)
            self.assertEqual(len(entries), 2)
            self.assertTrue((out / "index.html").is_file())
            self.assertTrue((out / "page" / "2" / "index.html").is_file())
            self.assertIn("第 1 / 2 页", (out / "index.html").read_text(encoding="utf-8"))
            self.assertIn("本周趋势观察", (out / "index.html").read_text(encoding="utf-8"))
            self.assertTrue((out / "weekly" / "index.html").is_file())
            weekly = (out / "weekly" / "index.html").read_text(encoding="utf-8")
            self.assertIn("本周趋势观察", weekly)
            self.assertTrue((out / "weekly" / "page" / "2" / "index.html").is_file())
            weekly2 = (out / "weekly" / "page" / "2" / "index.html").read_text(encoding="utf-8")
            self.assertIn("周报归档", weekly2)
            self.assertIn("第 2 / 2 页", weekly2)
            self.assertIn('href="../../../weekly/index.html"', weekly2)
            self.assertIn('href="../../../"', weekly2)
            report = (out / "reports" / "2026" / "12" / "22" / "brief.html").read_text(encoding="utf-8")
            self.assertIn("今日", report)
            self.assertIn("关键动态", report)
            self.assertIn("查看全部", report)
            self.assertIn("backtotop.js", report)
            self.assertIn("返回首页", report)
            all_page = (out / "reports" / "2026" / "12" / "22" / "all.html").read_text(encoding="utf-8")
            self.assertIn("全部关键动态", all_page)
            self.assertIn("返回今日关键动态", all_page)
            self.assertTrue((out / "favicon.svg").is_file())
            self.assertTrue((out / "backtotop.js").is_file())

    def test_all_page_keeps_all_updates(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            changes = [make_change(i, "feat: add feature %s" % i, "merged", labels=["feature"]) for i in range(120)]
            brief, updates, daily = self._brief(cfg, "2026-12-22", changes)
            self.assertEqual(len(updates), 120)
            self.assertEqual(len(brief["all_updates"]), 120)
            self.assertEqual(len(brief["must"]), 3)
            self.assertEqual(len(brief["scan"]), 5)
            write_report("2026-12-22", cfg, brief)
            all_page = (cfg.reports_dir / "2026" / "12" / "22" / "all.html").read_text(encoding="utf-8")
            self.assertEqual(all_page.count('<article class="audit-item"'), 120)

    def test_report_has_deepseek_track_section(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            paper = Change(
                id="paper:arxiv:2609.10001",
                repo="arxiv",
                repo_label="DeepSeek",
                kind="paper",
                title="DeepSeek-V5 Technical Report",
                url="https://arxiv.org/abs/2609.10001",
                author="DeepSeek-AI",
                body="We present DeepSeek-V5.",
                labels=["cs.CL"],
                state="published",
                published_at="2026-09-17T12:00:00Z",
                created_at="2026-09-17T12:00:00Z",
                event="paper",
                track="DeepSeek",
                context="论文",
                priority=0.95,
                feature_signal=0.95,
                feature_reasons=["DeepSeek 官方论文"],
                summary_zh="DeepSeek-V5 技术报告。",
                why_zh="值得关注的新一代模型。",
                summary_source="llm",
            )
            brief, _updates, _daily = self._brief(
                cfg,
                "2026-12-22",
                [paper],
                {"candidates": 1, "feature_candidates": 1, "papers": 1, "papers_in_window": 1, "llm_model": "heuristic"},
            )
            self.assertEqual(brief["tracks"][0]["label"], "DeepSeek")
            self.assertEqual(brief["tracks"][0]["counts"]["papers"], 1)
            self.assertEqual(brief["tracks"][0]["updates"][0]["context"], "论文")
            self.assertEqual(brief["stats"]["papers"], 1)
            self.assertEqual(brief["stats"]["landed"], 1)
            html = render_html(brief)
            self.assertIn("DeepSeek 动态", html)
            self.assertIn("DeepSeek-V5 Technical Report", html)

    def test_existing_report_guard(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            day = "2026-12-22"
            report_dir = cfg.reports_dir / "2026" / "12" / "22"
            report_dir.mkdir(parents=True)
            (report_dir / "brief.html").write_text("<html></html>", encoding="utf-8")
            (report_dir / "meta.json").write_text(json.dumps({"llm_model": "deepseek-chat"}), encoding="utf-8")
            self.assertIsNotNone(existing_report_meta(cfg, day, True))
            self.assertIsNone(existing_report_meta(cfg, day, True, force=True))
            (report_dir / "meta.json").write_text(json.dumps({"llm_model": "heuristic"}), encoding="utf-8")
            self.assertIsNone(existing_report_meta(cfg, day, True))
            self.assertIsNotNone(existing_report_meta(cfg, day, False))


class PipelineTests(unittest.TestCase):
    def test_digest_end_to_end_and_skip(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            open_pr = make_raw_pr(100, "feat: add speculative decoding", labels=["enhancement"])
            merged_pr = make_raw_pr(
                101,
                "[Feature] Support FP8 KV cache",
                state="closed",
                labels=["feature"],
                merged_at="2026-12-21T08:00:00Z",
            )
            release = FakeRelease(
                {
                    "name": "v0.34.0",
                    "tag_name": "v0.34.0",
                    "html_url": "https://github.com/vllm-project/vllm/releases/tag/v0.34.0",
                    "draft": False,
                    "prerelease": False,
                    "published_at": "2026-12-21T03:00:00Z",
                    "created_at": "2026-12-21T03:00:00Z",
                    "body": "Release notes.",
                    "author": {"login": "bob"},
                }
            )
            fake_client = FakeClient([open_pr, merged_pr], [merged_pr], [release])
            fake_llm = FakeLLM(Path(tmp) / "llm")
            with patch("infra_radar.fetch_github.GitHubClient", return_value=fake_client), \
                    patch("infra_radar.pipeline.build_client", return_value=fake_llm):
                result = run_digest(cfg, "2026-12-22", use_llm=True)
                self.assertFalse(result["skipped"])
                self.assertTrue(Path(result["paths"]["html"]).is_file())
                self.assertEqual(result["meta"]["llm_model"], "fake-model")
                self.assertGreater(result["meta"]["llm_items"], 0)
                calls = fake_llm.calls
                searches = fake_client.search_calls
                skipped = run_digest(cfg, "2026-12-22", use_llm=True)
                self.assertTrue(skipped["skipped"])
                self.assertEqual(skipped["reason"], "report_exists")
                self.assertEqual(fake_llm.calls, calls)
                self.assertEqual(fake_client.search_calls, searches)

    def test_choose_llm_candidates_caps(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            items = [make_change(i, "feat: add feature %s" % i, "opened") for i in range(20)]
            for item in items:
                heuristic_score(item, cfg)
                finalize_score(item, cfg)
            cfg.set("scoring.llm_prefilter_proposed", 4)
            cfg.set("scoring.llm_max_items", 4)
            chosen = choose_llm_candidates(items, cfg)
            self.assertLessEqual(len(chosen), 4)


if __name__ == "__main__":
    unittest.main()
