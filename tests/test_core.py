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
from infra_radar.fetch_github import apply_feature_filter, fetch_candidates
from infra_radar.llm_cache import LLMCache
from infra_radar.models import Change
from infra_radar.pipeline import existing_report_meta, run_digest
from infra_radar.report import build_brief, write_report
from infra_radar.scoring import assign_sections, choose_llm_candidates, finalize_score, heuristic_score
from infra_radar.site import build_site
from infra_radar.summarize import fill_fallback_summaries, summarize_with_llm
from infra_radar.timeutil import report_window, resolve_report_day

REPO = {"full_name": "vllm-project/vllm", "label": "vLLM", "priority": 1.0}


def make_config(tmp: str) -> Config:
    cfg = Config(copy.deepcopy(DEFAULTS), Path(tmp) / "config.yaml")
    cfg.set("sources.github.repos", [REPO])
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
) -> dict:
    return {
        "number": number,
        "title": title,
        "html_url": "https://github.com/vllm-project/vllm/pull/%s" % number,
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


class FakeClient:
    def __init__(self, created, merged, releases, detail=None):
        self.created = created
        self.merged = merged
        self.releases = releases
        self.detail = detail or {"additions": 300, "deletions": 50, "changed_files": 9}
        self.search_calls = 0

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

    def fetch_releases(self, repo):
        return {"items": self.releases, "pages": 1}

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


class ReportAndSiteTests(unittest.TestCase):
    def _build(self, cfg: Config, day: str, changes):
        window = report_window(day, "Asia/Shanghai")
        for change in changes:
            if not change.heuristic:
                heuristic_score(change, cfg)
            finalize_score(change, cfg)
        fill_fallback_summaries(changes)
        focus, proposed, table, ranked = assign_sections(changes, cfg)
        repo_stats = {
            "vllm-project/vllm": {
                "full_name": "vllm-project/vllm",
                "label": "vLLM",
                "priority": 1.0,
                "feature_candidates": len(ranked),
                "landed": len([c for c in ranked if c.is_landed]),
                "proposed": len([c for c in ranked if c.is_proposed]),
                "prs_in_window": len([c for c in ranked if c.kind == "pr"]),
                "releases_in_window": len([c for c in ranked if c.kind == "release"]),
            }
        }
        brief = build_brief(
            day,
            cfg,
            window,
            focus,
            proposed,
            ranked,
            repo_stats,
            {"candidates": len(ranked), "llm_model": "heuristic"},
        )
        write_report(day, cfg, brief)
        return brief

    def test_report_and_site_pagination(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            changes = [
                make_change(1, "[Feature] Support FP8 KV cache", "merged", labels=["feature"]),
                make_change(2, "feat: add speculative decoding", "opened"),
            ]
            for day in ("2026-12-22", "2026-12-21"):
                self._build(cfg, day, changes)
            out = Path(tmp) / "site"
            entries = build_site(cfg.reports_dir, out, cfg=cfg)
            self.assertEqual(len(entries), 2)
            self.assertTrue((out / "index.html").is_file())
            self.assertTrue((out / "page" / "2" / "index.html").is_file())
            index = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn("第 1 / 2 页", index)
            report = (out / "reports" / "2026" / "12" / "22" / "brief.html").read_text(encoding="utf-8")
            self.assertIn("backtotop.js", report)
            self.assertIn("返回首页", report)
            self.assertIn("已合入", report)
            self.assertTrue((out / "favicon.svg").is_file())
            self.assertTrue((out / "backtotop.js").is_file())

    def test_brief_keeps_ranked_count_beyond_table_cap(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_config(tmp)
            cfg.set("scoring.top_table_rows", 100)
            changes = [make_change(i, "feat: add feature %s" % i, "opened") for i in range(120)]
            for change in changes:
                heuristic_score(change, cfg)
                finalize_score(change, cfg)
            focus, proposed, _table, ranked = assign_sections(changes, cfg)
            brief = build_brief(
                "2026-12-22",
                cfg,
                report_window("2026-12-22", "Asia/Shanghai"),
                focus,
                proposed,
                ranked,
                {},
                {"candidates": 120, "llm_model": "heuristic"},
            )
            self.assertEqual(brief["stats"]["feature_candidates"], 120)
            self.assertEqual(len(brief["items"]), 120)
            self.assertEqual(len(brief["table"]), 100)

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
