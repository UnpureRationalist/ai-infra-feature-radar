"""Daily key-update report and full-audit rendering."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional

from jinja2 import Environment, FileSystemLoader, select_autoescape

from .config import Config
from .key_updates import KeyUpdate, KIND_LABELS_ZH
from .timeutil import short_time
from .utils import ensure_dir, log, report_dir_for, write_json, write_text

TEMPLATE_DIR = Path(__file__).resolve().parent / "templates"


def update_payload(update: KeyUpdate) -> Dict[str, Any]:
    primary = update.primary
    return {
        "id": update.id,
        "rank": int(update.rank or 0),
        "title": update.title,
        "kind": update.kind,
        "kind_label": update.kind_label,
        "event": update.event,
        "event_label": update.event_label,
        "status": update.status,
        "status_label": "已落地" if update.is_landed else "在途",
        "repo": update.repo,
        "repo_label": update.repo_label,
        "track": update.track,
        "context": update.context,
        "member_count": update.member_count,
        "summary_zh": update.summary_zh,
        "why_zh": update.why_zh,
        "summary_source": update.summary_source or "extractive",
        "major": bool(update.major),
        "importance": update.importance,
        "heuristic": round(float(update.heuristic or 0.0), 3),
        "final": round(float(update.final or 0.0), 3),
        "topics": list(update.topics or []),
        "evidence": update.evidence(),
        "url": primary.url,
        "created_short": short_time(primary.created_at),
        "merged_short": short_time(primary.merged_at),
        "published_short": short_time(primary.published_at),
        "cluster_rule": update.cluster_rule,
    }


def update_index_payload(update: KeyUpdate) -> Dict[str, Any]:
    """Compact per-update record used by the rolling weekly trend view."""
    primary = update.primary
    return {
        "id": update.id,
        "rank": int(update.rank or 0),
        "title": update.title,
        "kind": update.kind,
        "kind_label": update.kind_label,
        "status": update.status,
        "status_label": "已落地" if update.is_landed else "在途",
        "repo_label": update.repo_label,
        "track": update.track,
        "context": update.context,
        "summary_zh": update.summary_zh,
        "why_zh": update.why_zh,
        "major": bool(update.major),
        "final": round(float(update.final or 0.0), 3),
        "topics": list(update.topics or []),
        "url": primary.url,
        "member_count": update.member_count,
    }


def _track_payloads(tracks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    out = []
    for track in tracks:
        updates = track.get("updates") or []
        out.append(
            {
                "label": track.get("label", ""),
                "counts": track.get("counts", {}),
                "updates": [update_payload(u) for u in updates],
            }
        )
    return out


def build_brief(
    day: str,
    cfg: Config,
    window: Dict[str, Any],
    daily: Dict[str, Any],
    repo_stats: Dict[str, Dict[str, Any]],
    meta: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    meta = meta or {}
    ranked: List[KeyUpdate] = list(daily.get("ranked") or [])
    must: List[KeyUpdate] = list(daily.get("must") or [])
    scan: List[KeyUpdate] = list(daily.get("scan") or [])
    landed: List[KeyUpdate] = list(daily.get("landed") or [])
    in_progress: List[KeyUpdate] = list(daily.get("in_progress") or [])
    tracks = _track_payloads(list(daily.get("tracks") or []))
    stats = {
        "candidates": int(meta.get("candidates") or 0),
        "feature_candidates": int(meta.get("feature_candidates") or 0),
        "updates": len(ranked),
        "must": len(must),
        "scan": len(scan),
        "landed": len(landed),
        "in_progress": len(in_progress),
        "major": len([u for u in ranked if u.major]),
        "deepseek": int(meta.get("deepseek") or 0),
        "merged": int(meta.get("merged") or 0),
        "released": int(meta.get("released") or 0),
        "opened": int(meta.get("opened") or 0),
        "new_repos": int(meta.get("new_repos") or 0),
        "papers": int(meta.get("papers") or 0),
        "prs_in_window": int(meta.get("prs_in_window") or 0),
        "releases_in_window": int(meta.get("releases_in_window") or 0),
        "new_repos_in_window": int(meta.get("new_repos_in_window") or 0),
        "papers_in_window": int(meta.get("papers_in_window") or 0),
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
        "must": [update_payload(u) for u in must],
        "scan": [update_payload(u) for u in scan],
        "tracks": tracks,
        "all_count": len(ranked),
        "all_url": "all.html",
        "all_updates": [update_payload(u) for u in ranked],
        "update_index": [update_index_payload(u) for u in ranked],
        "repos": repos,
    }


def compact_meta(day: str, brief: Dict[str, Any]) -> Dict[str, Any]:
    stats = brief["stats"]
    top = []
    for item in brief.get("must", [])[:3]:
        top.append(
            {
                "rank": item.get("rank"),
                "repo": item.get("repo_label"),
                "kind": item.get("kind_label"),
                "title": item.get("title"),
                "url": item.get("url"),
            }
        )
    return {
        "day": day,
        "window_label": brief["window"]["label"],
        "generated_at": stats.get("generated_at", ""),
        "candidates": stats.get("candidates", 0),
        "feature_candidates": stats.get("feature_candidates", 0),
        "update_count": stats.get("updates", 0),
        "must_count": stats.get("must", 0),
        "scan_count": stats.get("scan", 0),
        "landed_count": stats.get("landed", 0),
        "in_progress_count": stats.get("in_progress", 0),
        "major_count": stats.get("major", 0),
        "papers_count": stats.get("papers", 0),
        "new_repos_count": stats.get("new_repos", 0),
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
        "# %s · %s · 今日关键动态" % (brief["day"], brief["product"]),
        "",
        "> 追踪窗口：%s" % brief["window"]["label"],
        "> 关键动态 %s 条（已落地 %s / 在途 %s）· 今日必看 %s 条 · 值得扫一眼 %s 条"
        % (
            stats.get("updates", 0),
            stats.get("landed", 0),
            stats.get("in_progress", 0),
            stats.get("must", 0),
            stats.get("scan", 0),
        ),
        "",
        "## 今日必看",
        "",
    ]
    if not brief["must"]:
        lines += ["本窗口没有已落地的关键动态。", ""]
    for item in brief["must"]:
        lines.append("### %s. [%s](%s)" % (item["rank"], item["title"], item["url"]))
        meta_bits = ["`%s`" % item["repo_label"], item["kind_label"], item["status_label"]]
        if item.get("context"):
            meta_bits.append(item["context"])
        lines.append(" · ".join(meta_bits))
        lines.append("")
        if item.get("summary_zh"):
            lines.append(item["summary_zh"])
            lines.append("")
        if item.get("why_zh"):
            lines.append("> " + item["why_zh"])
            lines.append("")
        if item.get("evidence"):
            lines.append("证据：" + "；".join(
                "[%s](%s)" % (e.get("title", ""), e.get("url", "")) for e in item["evidence"][:6]
            ))
            lines.append("")
    if brief["scan"]:
        lines += ["## 值得扫一眼", ""]
        for item in brief["scan"]:
            lines.append(
                "- **%s** · %s — %s"
                % (item["repo_label"], item["kind_label"], item["title"])
            )
        lines.append("")
    if brief["tracks"]:
        for track in brief["tracks"]:
            if not track["updates"]:
                continue
            lines += ["## %s 动态" % track["label"], ""]
            for item in track["updates"]:
                context = f"[{item['context']}] " if item.get("context") else ""
                lines.append(
                    "- %s%s · %s — %s"
                    % (
                        context,
                        item["kind_label"],
                        item["title"],
                        item.get("summary_zh", ""),
                    )
                )
            lines.append("")
    lines += [
        "完整关键动态（含在途）：[%s](%s)" % (brief["all_count"], brief["all_url"]),
        "",
        "---",
        "",
        "本页只展示今日阅读重点；全部证据与在途动态在完整页面。",
        "",
        "本次 LLM 用量：%s 次调用 · 输入 %s tokens · 输出 %s tokens · 缓存命中 %s 次。"
        % (
            stats.get("llm_calls", 0),
            stats.get("llm_prompt_tokens", 0),
            stats.get("llm_completion_tokens", 0),
            stats.get("llm_cache_hits", 0),
        ),
        "",
    ]
    return "\n".join(lines)


def _environment() -> Environment:
    return Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        autoescape=select_autoescape(["html", "xml"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )


def render_html(brief: Dict[str, Any]) -> str:
    return _environment().get_template("brief.html.j2").render(**brief)


def render_all_html(brief: Dict[str, Any]) -> str:
    return _environment().get_template("all.html.j2").render(**brief)


def write_report(day: str, cfg: Config, brief: Dict[str, Any]) -> Dict[str, Path]:
    out_dir = ensure_dir(report_dir_for(cfg.reports_dir, day))
    paths = {
        "html": out_dir / "brief.html",
        "all": out_dir / "all.html",
        "md": out_dir / "brief.md",
        "json": out_dir / "brief.json",
        "updates": out_dir / "updates.json",
        "meta": out_dir / "meta.json",
    }
    write_text(paths["md"], render_markdown(brief))
    write_text(paths["html"], render_html(brief))
    write_text(paths["all"], render_all_html(brief))
    write_json(paths["json"], brief)
    write_json(paths["updates"], {"day": day, "updates": brief.get("update_index", [])})
    write_json(paths["meta"], compact_meta(day, brief))
    log("报告：%s" % paths["html"])
    log("全部关键动态：%s" % paths["all"])
    return paths
