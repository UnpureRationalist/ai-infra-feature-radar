"""Daily report assembly and rendering (Markdown + single-file HTML)."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional

from jinja2 import Environment, FileSystemLoader, select_autoescape

from .config import Config
from .models import Change
from .scoring import score_payload
from .timeutil import short_time
from .utils import ensure_dir, log, report_dir_for, write_json, write_text

TEMPLATE_DIR = Path(__file__).resolve().parent / "templates"


def item_payload(change: Change) -> Dict[str, Any]:
    return {
        "id": change.id,
        "repo": change.repo,
        "repo_label": change.repo_label,
        "repo_short": change.repo_short,
        "kind": change.kind,
        "number": change.number,
        "title": change.title,
        "url": change.url,
        "author": change.author,
        "event": change.event,
        "event_label": change.event_label,
        "short_event_label": change.short_event_label,
        "track": change.track,
        "context": change.context,
        "state": change.state,
        "draft": bool(change.draft),
        "prerelease": bool(change.prerelease),
        "tag_name": change.tag_name,
        "labels": list(change.labels or [])[:12],
        "topics": list(change.topics or []),
        "comments": int(change.comments or 0),
        "reactions": int(change.reactions or 0),
        "additions": int(change.additions or 0),
        "deletions": int(change.deletions or 0),
        "changed_files": int(change.changed_files or 0),
        "details_loaded": bool(change.details_loaded),
        "created_at": change.created_at,
        "merged_at": change.merged_at,
        "published_at": change.published_at,
        "created_short": short_time(change.created_at),
        "merged_short": short_time(change.merged_at),
        "published_short": short_time(change.published_at),
        "score": score_payload(change),
        "summary_zh": change.summary_zh,
        "why_zh": change.why_zh,
        "summary_source": change.summary_source,
        "rank": int(change.rank or 0),
    }


def build_brief(
    day: str,
    cfg: Config,
    window: Dict[str, Any],
    focus: List[Change],
    proposed: List[Change],
    ranked: List[Change],
    repo_stats: Dict[str, Dict[str, Any]],
    meta: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    meta = meta or {}
    table_rows = ranked[: int(cfg.p("scoring.top_table_rows", 100) or 100)]
    merged = [c for c in ranked if c.event == "merged"]
    released = [c for c in ranked if c.event == "released"]
    opened = [c for c in ranked if c.event == "opened"]
    landed = [c for c in ranked if c.is_landed]
    stats = {
        "candidates": int(meta.get("candidates") or len(ranked)),
        "feature_candidates": len(ranked),
        "focus": len(focus),
        "proposed": len(proposed),
        "landed": len(landed),
        "merged": len(merged),
        "released": len(released),
        "opened": len(opened),
        "new_repos": len([c for c in ranked if c.event == "new_repo"]),
        "papers": len([c for c in ranked if c.event == "paper"]),
        "prs_in_window": int(meta.get("prs_in_window") or 0),
        "releases_in_window": int(meta.get("releases_in_window") or 0),
        "new_repos_in_window": int(meta.get("new_repos_in_window") or 0),
        "papers_in_window": int(meta.get("papers_in_window") or 0),
        "created_seen": int(meta.get("created_seen") or 0),
        "merged_seen": int(meta.get("merged_seen") or 0),
        "releases_seen": int(meta.get("releases_seen") or 0),
        "llm_model": meta.get("llm_model") or "heuristic",
        "llm_calls": int(meta.get("llm_calls") or 0),
        "llm_prompt_tokens": int(meta.get("llm_prompt_tokens") or 0),
        "llm_completion_tokens": int(meta.get("llm_completion_tokens") or 0),
        "llm_cache_hits": int(meta.get("llm_cache_hits") or 0),
        "generated_at": meta.get("generated_at") or "",
        "elapsed_sec": meta.get("elapsed_sec") or 0,
    }
    repos = []
    for data in sorted(
        (repo_stats or {}).values(),
        key=lambda item: (-float(item.get("priority") or 0), str(item.get("label") or "")),
    ):
        repos.append(
            {
                "full_name": data.get("full_name", ""),
                "label": data.get("label", ""),
                "priority": round(float(data.get("priority") or 0.0), 2),
                "feature_candidates": int(data.get("feature_candidates") or 0),
                "landed": int(data.get("landed") or 0),
                "proposed": int(data.get("proposed") or 0),
                "new_repos": int(data.get("new_repos") or 0),
                "papers": int(data.get("papers") or 0),
                "prs_in_window": int(data.get("prs_in_window") or 0),
                "releases_in_window": int(data.get("releases_in_window") or 0),
            }
        )
    tracks = []
    for label in sorted({c.track for c in ranked if c.track}, key=lambda x: x.lower()):
        group = [c for c in ranked if c.track == label]
        tracks.append(
            {
                "label": label,
                "counts": {
                    "total": len(group),
                    "new_repos": len([c for c in group if c.kind == "repo"]),
                    "papers": len([c for c in group if c.kind == "paper"]),
                    "releases": len([c for c in group if c.kind == "release"]),
                    "prs": len([c for c in group if c.kind == "pr"]),
                    "merged": len([c for c in group if c.event == "merged"]),
                    "opened": len([c for c in group if c.event == "opened"]),
                },
                "new_repos": [item_payload(c) for c in group if c.kind == "repo"],
                "papers": [item_payload(c) for c in group if c.kind == "paper"],
                "releases": [item_payload(c) for c in group if c.kind == "release"][:5],
                "prs": [item_payload(c) for c in group if c.kind == "pr"][:5],
            }
        )
    return {
        "day": day,
        "window": {
            "start": window["start_utc"].isoformat(),
            "end": window["end_utc"].isoformat(),
            "label": window["label"],
            "tz_name": window["tz_name"],
        },
        "product": cfg.p("product.name", "Infra Feature Radar"),
        "tagline": cfg.p("product.tagline", ""),
        "repo_url": cfg.p("product.repo_url", ""),
        "stats": stats,
        "focus": [item_payload(c) for c in focus],
        "proposed": [item_payload(c) for c in proposed],
        "table": [item_payload(c) for c in table_rows],
        "items": [item_payload(c) for c in ranked],
        "repos": repos,
        "tracks": tracks,
        "weights": {k: round(v, 3) for k, v in cfg.weights.items()},
    }


def compact_meta(day: str, brief: Dict[str, Any]) -> Dict[str, Any]:
    stats = brief["stats"]
    top = []
    # The global rank is the closest thing to "what should I read first".
    for item in brief.get("items", [])[:3]:
        top.append(
            {
                "rank": item.get("rank"),
                "repo": item.get("repo_label"),
                "event": item.get("short_event_label"),
                "title": item.get("title"),
                "score": item.get("score", {}).get("final", 0.0),
                "url": item.get("url"),
            }
        )
    return {
        "day": day,
        "window_label": brief["window"]["label"],
        "generated_at": stats.get("generated_at", ""),
        "candidates": stats.get("candidates", 0),
        "feature_candidates": stats.get("feature_candidates", 0),
        "focus_count": stats.get("focus", 0),
        "proposed_count": stats.get("proposed", 0),
        "opened_count": stats.get("opened", 0),
        "merged_count": stats.get("merged", 0),
        "released_count": stats.get("released", 0),
        "new_repos_count": stats.get("new_repos", 0),
        "papers_count": stats.get("papers", 0),
        "llm_model": stats.get("llm_model", "heuristic"),
        "llm_calls": stats.get("llm_calls", 0),
        "llm_prompt_tokens": stats.get("llm_prompt_tokens", 0),
        "llm_completion_tokens": stats.get("llm_completion_tokens", 0),
        "llm_cache_hits": stats.get("llm_cache_hits", 0),
        "top": top,
    }


def render_markdown(brief: Dict[str, Any]) -> str:
    stats = brief["stats"]
    lines = [
        "# %s · %s" % (brief["day"], brief["product"]),
        "",
        "> 追踪窗口：%s" % brief["window"]["label"],
        "> 扫描 PR %s 条 / Release %s 个 · 新项目 %s 个 · 论文 %s 篇 · 筛选出 %s 条追踪候选 · 已落地/发布 %s 条 · 新提案 %s 条"
        % (
            stats.get("prs_in_window", 0),
            stats.get("releases_in_window", 0),
            stats.get("new_repos_in_window", 0),
            stats.get("papers_in_window", 0),
            stats.get("feature_candidates", 0),
            stats.get("landed", 0),
            stats.get("opened", 0),
        ),
        "",
    ]
    for track in brief.get("tracks", []):
        counts = track.get("counts", {})
        lines += [
            "## %s 动态" % track["label"],
            "",
            "新开源项目 %s · 新论文 %s · Release %s · PR %s"
            % (
                counts.get("new_repos", 0),
                counts.get("papers", 0),
                counts.get("releases", 0),
                counts.get("prs", 0),
            ),
            "",
        ]
        if track.get("new_repos"):
            lines += ["### 新开源项目", ""]
            for item in track["new_repos"]:
                lines.append("- **%s** — %s" % (item["title"], item.get("summary_zh", "")))
            lines.append("")
        if track.get("papers"):
            lines += ["### 新论文", ""]
            for item in track["papers"]:
                lines.append(
                    "- **%s** — %s。%s"
                    % (
                        item["title"],
                        item.get("author", ""),
                        item.get("why_zh") or item.get("summary_zh", ""),
                    )
                )
            lines.append("")
        if track.get("releases"):
            lines += ["### 新 Release", ""]
            for item in track["releases"]:
                lines.append("- **%s** — %s" % (item["title"], item.get("summary_zh", "")))
            lines.append("")
        if track.get("prs"):
            lines += ["### 值得看的 PR", ""]
            for item in track["prs"]:
                lines.append(
                    "- **%.2f** [%s](%s) — %s · %s"
                    % (
                        item["score"]["final"],
                        item["title"],
                        item["url"],
                        item.get("context", ""),
                        item.get("summary_zh", ""),
                    )
                )
            lines.append("")
    lines += ["## 已落地 / 新发布", ""]
    if not brief["focus"]:
        lines += ["本窗口没有已合入或新发布的 feature。", ""]
    for item in brief["focus"]:
        score = item["score"]
        lines.append("### %s. [%s](%s)" % (item["rank"], item["title"], item["url"]))
        meta_bits = ["`%s`" % item["repo_label"], item["event_label"]]
        if item.get("author"):
            meta_bits.append(
                item["author"] if item.get("kind") == "paper" else "@" + item["author"]
            )
        if item.get("topics"):
            meta_bits.append("、".join(item["topics"][:3]))
        lines.append(" · ".join(meta_bits))
        lines.append("")
        lines.append(
            "**综合 %.2f**（规则 %.2f%s）"
            % (
                score["final"],
                score["heuristic"],
                " / LLM %.2f" % score["llm"] if score.get("llm") is not None else "",
            )
        )
        lines.append("")
        if item.get("why_zh"):
            lines.append("> " + item["why_zh"])
            lines.append("")
        if item.get("summary_zh"):
            lines.append("**摘要**：" + item["summary_zh"])
            lines.append("")
        if score.get("reasons"):
            lines.append("**入选理由**：" + "；".join(score["reasons"][:6]))
            lines.append("")
        lines.append(
            "[打开 %s](%s)%s"
            % (
                "arXiv" if item["kind"] == "paper" else "GitHub",
                item["url"],
                " · [Files changed](%s/files)" % item["url"] if item["kind"] == "pr" else "",
            )
        )
        lines.append("")

    if brief["proposed"]:
        lines += ["## 新提案 / 进行中", ""]
        for item in brief["proposed"]:
            score = item["score"]
            lines.append(
                "- **%.2f** [%s](%s) — %s · %s%s"
                % (
                    score["final"],
                    item["title"],
                    item["url"],
                    item["repo_label"],
                    "Draft" if item.get("draft") else "新 PR",
                    " — " + item["summary_zh"] if item.get("summary_zh") else "",
                )
            )
        lines.append("")

    lines += [
        "## 全部追踪",
        "",
        "| # | 项目 | 事件 | 标题 | 综合 | LLM | 评论 | 改动 |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for item in brief["table"]:
        score = item["score"]
        title = str(item["title"]).replace("|", "\\|")
        changes = ""
        if item["details_loaded"]:
            changes = "%s files, +%s/-%s" % (
                item["changed_files"],
                item["additions"],
                item["deletions"],
            )
        lines.append(
            "| %s | %s | %s | [%s](%s) | %.2f | %s | %s | %s |"
            % (
                item["rank"],
                item["repo_label"],
                item["event_label"],
                title,
                item["url"],
                score["final"],
                "%.2f" % score["llm"] if score.get("llm") is not None else "—",
                item["comments"],
                changes,
            )
        )
    lines += [
        "",
        "---",
        "",
        "规则分由 Feature 信号、阶段（合入 / Release / 新项目 / 论文 / 新 PR）、社区热度、项目优先级、改动范围合成；"
        "配置了 LLM 时，对规则分靠前的候选生成中文摘要并用 importance 微调排序。"
        "没能用 LLM 的条目自动降级为描述摘录。",
        "",
        "本次生成 LLM 用量：%s 次调用 · 输入 %s tokens · 输出 %s tokens · 缓存命中 %s 次。"
        % (
            stats.get("llm_calls", 0),
            stats.get("llm_prompt_tokens", 0),
            stats.get("llm_completion_tokens", 0),
            stats.get("llm_cache_hits", 0),
        ),
        "",
        "自检：`python -m infra_radar digest --day %s`；强制重算：加 `--force`。" % brief["day"],
        "",
    ]
    return "\n".join(lines)


def render_html(brief: Dict[str, Any]) -> str:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        autoescape=select_autoescape(["html", "xml"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    return env.get_template("brief.html.j2").render(**brief)


def write_report(day: str, cfg: Config, brief: Dict[str, Any]) -> Dict[str, Path]:
    out_dir = ensure_dir(report_dir_for(cfg.reports_dir, day))
    paths = {
        "html": out_dir / "brief.html",
        "md": out_dir / "brief.md",
        "json": out_dir / "brief.json",
        "meta": out_dir / "meta.json",
    }
    write_text(paths["md"], render_markdown(brief))
    write_text(paths["html"], render_html(brief))
    write_json(paths["json"], brief)
    write_json(paths["meta"], compact_meta(day, brief))
    log("报告：%s" % paths["html"])
    return paths
