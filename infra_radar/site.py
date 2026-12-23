"""Build a static GitHub Pages site (landing page + archive)."""
from __future__ import annotations

import shutil
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List, Optional

from jinja2 import Environment, FileSystemLoader, select_autoescape

from .config import Config
from .utils import ensure_dir, iter_report_days, log, read_json, write_text

TEMPLATE_DIR = Path(__file__).resolve().parent / "templates"
STATIC_DIR = Path(__file__).resolve().parent / "static"
STATIC_FILES = [
    "favicon.ico",
    "favicon.svg",
    "favicon-16x16.png",
    "favicon-32x32.png",
    "favicon-192.png",
    "favicon-512.png",
    "apple-touch-icon.png",
    "backtotop.js",
]
WEEKDAYS_ZH = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
FAVICON_LINKS = (
    '<link rel="icon" type="image/svg+xml" href="../../../../favicon.svg">\n'
    '<link rel="icon" type="image/x-icon" href="../../../../favicon.ico" sizes="any">\n'
    '<link rel="icon" type="image/png" sizes="32x32" href="../../../../favicon-32x32.png">\n'
    '<link rel="icon" type="image/png" sizes="16x16" href="../../../../favicon-16x16.png">\n'
    '<link rel="apple-touch-icon" sizes="180x180" href="../../../../apple-touch-icon.png">\n'
    '<meta name="theme-color" content="#181a1f">\n'
)


def _prepare_report_html(html: str) -> str:
    """Backfill favicon, 'back to home' and back-to-top for older reports."""
    if 'rel="icon"' not in html:
        html = html.replace("</title>", "</title>\n" + FAVICON_LINKS, 1)
    if "返回首页" not in html:
        back = (
            '<div style="margin:0 0 14px">'
            '<a href="../../../../" style="display:inline-block;padding:5px 12px;'
            'border:1px solid #e5e0d5;border-radius:999px;background:#fff;color:#77736a;'
            'font:600 13px/1.4 system-ui,sans-serif;text-decoration:none">← 返回首页</a></div>\n'
        )
        if '<div class="page">' in html:
            html = html.replace('<div class="page">', '<div class="page">\n' + back, 1)
        elif "<body>" in html:
            html = html.replace("<body>", "<body>\n" + back, 1)
    if "backtotop.js" not in html and "</body>" in html:
        html = html.replace(
            "</body>", '<script src="../../../../backtotop.js" defer></script>\n</body>', 1
        )
    return html


def copy_static(out_dir: Path) -> None:
    for name in STATIC_FILES:
        source = STATIC_DIR / name
        if source.is_file():
            shutil.copy2(source, Path(out_dir) / name)


def _fallback_meta_from_brief(brief: Dict[str, Any]) -> Dict[str, Any]:
    stats = brief.get("stats", {})
    must = brief.get("must") or brief.get("items") or []
    return {
        "generated_at": stats.get("generated_at", ""),
        "candidates": stats.get("candidates", 0),
        "feature_candidates": stats.get("feature_candidates", 0),
        "update_count": stats.get("updates", stats.get("feature_candidates", 0)),
        "must_count": stats.get("must", stats.get("focus", 0)),
        "scan_count": stats.get("scan", stats.get("proposed", 0)),
        "landed_count": stats.get("landed", 0),
        "in_progress_count": stats.get("in_progress", stats.get("opened", 0)),
        "major_count": stats.get("major", 0),
        "new_repos_count": stats.get("new_repos", 0),
        "papers_count": stats.get("papers", 0),
        "llm_model": stats.get("llm_model", "heuristic"),
        "top": [
            {
                "rank": item.get("rank"),
                "repo": item.get("repo_label", ""),
                "kind": item.get("kind_label", item.get("short_event_label", "")),
                "title": item.get("title", ""),
                "url": item.get("url", ""),
            }
            for item in must[:3]
        ],
    }


def _load_meta(report_dir: Path, day: str) -> Optional[Dict[str, Any]]:
    meta = read_json(report_dir / "meta.json", None)
    if not meta:
        brief = read_json(report_dir / "brief.json", None)
        if not brief:
            return None
        meta = _fallback_meta_from_brief(brief)
    meta = dict(meta)
    meta["day"] = day
    try:
        weekday = WEEKDAYS_ZH[datetime.strptime(day, "%Y-%m-%d").weekday()]
    except (ValueError, TypeError):
        weekday = ""
    meta["weekday"] = weekday
    meta["month"] = day[:7]
    return meta


def prune_reports(reports_dir: Path, keep_days: int) -> List[str]:
    if not keep_days or keep_days <= 0:
        return []
    today = datetime.now()
    removed: List[str] = []
    for day, report_dir in iter_report_days(reports_dir):
        try:
            report_day = datetime.strptime(day, "%Y-%m-%d")
        except ValueError:
            continue
        if (today - report_day).days > keep_days:
            shutil.rmtree(report_dir, ignore_errors=True)
            removed.append(day)
    root = Path(reports_dir)
    if root.exists():
        for year_dir in root.iterdir():
            if not year_dir.is_dir():
                continue
            for month_dir in list(year_dir.iterdir()):
                if month_dir.is_dir() and not any(month_dir.iterdir()):
                    month_dir.rmdir()
            if not any(year_dir.iterdir()):
                year_dir.rmdir()
    if removed:
        log("清理旧报告：%s" % ", ".join(removed))
    return removed


def _week_start(day: str) -> str:
    value = datetime.strptime(day, "%Y-%m-%d").date()
    return (value - timedelta(days=value.weekday())).isoformat()


def _weekly_issues(
    reports_dir: Path,
    entries: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """Group daily reports into natural weeks (Monday-Sunday, report dates)."""
    groups: Dict[str, List[Dict[str, Any]]] = {}
    for entry in entries:
        day = str(entry.get("day") or "")
        if not day:
            continue
        try:
            week = _week_start(day)
        except ValueError:
            continue
        groups.setdefault(week, []).append(entry)
    if not groups:
        return []
    latest_week = _week_start(str(entries[0].get("day") or ""))
    issues: List[Dict[str, Any]] = []
    for week_start, week_entries in sorted(groups.items(), reverse=True):
        week_entries = sorted(week_entries, key=lambda item: item.get("day", ""), reverse=True)
        week_date = datetime.strptime(week_start, "%Y-%m-%d").date()
        week_end = (week_date + timedelta(days=6)).isoformat()
        items: List[Dict[str, Any]] = []
        for entry in week_entries:
            year, month, day_num = str(entry.get("day", "")).split("-")
            path = Path(reports_dir) / year / month / day_num / "updates.json"
            data = read_json(path, {})
            for item in (data or {}).get("updates") or []:
                row = dict(item)
                row["day"] = entry.get("day", "")
                items.append(row)

        def score(item: Dict[str, Any]) -> float:
            return float(item.get("final") or 0.0)

        topic_groups: Dict[str, List[Dict[str, Any]]] = {}
        for item in items:
            for topic in item.get("topics") or []:
                topic_groups.setdefault(str(topic), []).append(item)
        topics = []
        for label, group in topic_groups.items():
            if len(group) < 2:
                continue
            projects = sorted({str(item.get("repo_label") or "") for item in group if item.get("repo_label")})
            topics.append(
                {
                    "label": label,
                    "count": len(group),
                    "projects": projects,
                    "updates": sorted(group, key=score, reverse=True)[:8],
                }
            )
        topics.sort(key=lambda item: (-item["count"], -len(item["projects"]), item["label"]))
        used_ids: set = set()
        for topic in topics:
            unique = [item for item in topic["updates"] if item.get("id") not in used_ids]
            if not unique:
                unique = topic["updates"]
            topic["updates"] = unique[:3]
            used_ids.update(item.get("id") for item in topic["updates"])
        landed = sorted([item for item in items if item.get("status") == "landed"], key=score, reverse=True)
        progress = sorted([item for item in items if item.get("status") == "in_progress"], key=score, reverse=True)
        issues.append(
            {
                "week_start": week_start,
                "week_end": week_end,
                "days": len(week_entries),
                "is_current": week_start == latest_week,
                "updates": len(items),
                "landed": len(landed),
                "in_progress": len(progress),
                "projects": len({str(item.get("repo_label") or "") for item in items if item.get("repo_label")}),
                "topics": topics[:5],
                "landed_updates": landed[:10],
                "in_progress_updates": progress[:10],
            }
        )
    return issues


def _render_weekly(
    weekly: Dict[str, Any],
    site_name: str,
    tagline: str,
    repo_url: str,
    latest: Optional[Dict[str, Any]] = None,
    page: int = 1,
    total_pages: int = 1,
    prev_url: str = "",
    next_url: str = "",
    root_prefix: str = "../",
) -> str:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        autoescape=select_autoescape(["html", "xml"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    report_url = root_prefix + str(latest.get("url") or "") if latest else ""
    return env.get_template("weekly.html.j2").render(
        weekly=weekly,
        site_name=site_name,
        tagline=tagline,
        repo_url=repo_url,
        report_url=report_url,
        page=page,
        total_pages=total_pages,
        prev_url=prev_url,
        next_url=next_url,
        root_prefix=root_prefix,
    )


def _render_index(
    entries: List[Dict[str, Any]],
    site_name: str,
    tagline: str,
    repo_url: str,
    latest: Optional[Dict[str, Any]] = None,
    page: int = 1,
    total_pages: int = 1,
    root_prefix: str = "",
    repo_labels: Optional[List[str]] = None,
    weekly_url: str = "",
) -> str:
    if latest is None and entries:
        latest = entries[0]

    def page_href(number: int) -> str:
        if number <= 1:
            return root_prefix + "index.html"
        return "%spage/%d/index.html" % (root_prefix, number)

    prev_url = page_href(page - 1) if page > 1 else ""
    next_url = page_href(page + 1) if page < total_pages else ""
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        autoescape=select_autoescape(["html", "xml"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = env.get_template("site_index.html.j2")
    return template.render(
        entries=entries,
        site_name=site_name,
        tagline=tagline,
        repo_url=repo_url,
        latest=latest,
        page=page,
        total_pages=total_pages,
        root_prefix=root_prefix,
        prev_url=prev_url,
        next_url=next_url,
        repo_labels=repo_labels or [],
        weekly_url=weekly_url,
    )


def build_site(
    reports_dir: Path,
    out_dir: Path,
    cfg: Optional[Config] = None,
    repo_url: str = "",
    keep_days: int = 0,
) -> List[Dict[str, Any]]:
    reports_dir = Path(reports_dir)
    out_dir = ensure_dir(out_dir)
    if keep_days:
        prune_reports(reports_dir, keep_days)

    out_reports = out_dir / "reports"
    if out_reports.exists():
        shutil.rmtree(out_reports)
    copy_static(out_dir)

    entries: List[Dict[str, Any]] = []
    for day, report_dir in iter_report_days(reports_dir):
        if not (report_dir / "brief.html").exists():
            continue
        meta = _load_meta(report_dir, day)
        if not meta:
            continue
        year, month, day_num = day.split("-")
        dest = ensure_dir(out_reports / year / month / day_num)
        html = _prepare_report_html((report_dir / "brief.html").read_text(encoding="utf-8"))
        write_text(dest / "brief.html", html)
        all_source = report_dir / "all.html"
        if all_source.is_file():
            all_html = _prepare_report_html(all_source.read_text(encoding="utf-8"))
            write_text(dest / "all.html", all_html)
        meta["url"] = "reports/%s/%s/%s/brief.html" % (year, month, day_num)
        entries.append(meta)

    entries.sort(key=lambda item: item.get("day", ""), reverse=True)

    site_name = cfg.p("product.name", "Infra Feature Radar") if cfg else "Infra Feature Radar"
    tagline = cfg.p("product.tagline", "") if cfg else ""
    if not repo_url and cfg:
        repo_url = str(cfg.p("product.repo_url", "") or "")
    page_size = int(cfg.p("report.archive_page_size", 5) or 5) if cfg else 5
    page_size = max(1, page_size)
    total_pages = max(1, (len(entries) + page_size - 1) // page_size)
    latest = entries[0] if entries else None
    repo_labels = [str(repo.get("label") or repo.get("full_name") or "") for repo in (cfg.repos if cfg else [])]
    if cfg:
        for org in cfg.p("sources.github.orgs", []) or []:
            label = str(org.get("label") or org.get("org") or "")
            if label and label not in repo_labels:
                repo_labels.append(label)
        for query in cfg.p("sources.arxiv.queries", []) or []:
            label = str(query.get("label") or query.get("track") or "")
            if label and label not in repo_labels:
                repo_labels.append(label)

    weekly_issues = _weekly_issues(reports_dir, entries)
    weekly_url = ""
    weekly_dir = out_dir / "weekly"
    if weekly_dir.exists():
        shutil.rmtree(weekly_dir)
    if weekly_issues:
        total_weekly_pages = len(weekly_issues)
        for idx, issue in enumerate(weekly_issues, 1):
            # Page 1 lives at /weekly/index.html (one level below site root).
            # Older issues live at /weekly/page/N/index.html (three levels below).
            root_prefix = "../" if idx == 1 else "../../../"
            if idx <= 1:
                prev_url = ""
            else:
                prev_url = root_prefix + (
                    "weekly/index.html" if idx == 2 else "weekly/page/%d/index.html" % (idx - 1)
                )
            if idx >= total_weekly_pages:
                next_url = ""
            else:
                next_url = root_prefix + "weekly/page/%d/index.html" % (idx + 1)
            html = _render_weekly(
                issue,
                site_name,
                tagline,
                repo_url,
                latest=latest,
                page=idx,
                total_pages=total_weekly_pages,
                prev_url=prev_url,
                next_url=next_url,
                root_prefix=root_prefix,
            )
            if idx == 1:
                write_text(weekly_dir / "index.html", html)
            else:
                write_text(ensure_dir(weekly_dir / "page" / str(idx)) / "index.html", html)
        weekly_url = "weekly/index.html"

    pages_dir = out_dir / "page"
    if pages_dir.exists():
        shutil.rmtree(pages_dir)

    for page_no in range(1, total_pages + 1):
        page_entries = entries[(page_no - 1) * page_size : page_no * page_size]
        root_prefix = "" if page_no == 1 else "../../"
        html = _render_index(
            page_entries,
            site_name,
            tagline,
            repo_url,
            latest=latest,
            page=page_no,
            total_pages=total_pages,
            root_prefix=root_prefix,
            repo_labels=repo_labels,
            weekly_url=weekly_url,
        )
        if page_no == 1:
            write_text(out_dir / "index.html", html)
        else:
            write_text(ensure_dir(pages_dir / str(page_no)) / "index.html", html)

    if latest:
        redirect = (
            "<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'>"
            "<title>最新一期</title>"
            "<link rel='icon' type='image/svg+xml' href='favicon.svg'>"
            "<link rel='icon' type='image/x-icon' href='favicon.ico' sizes='any'>"
            "<meta http-equiv='refresh' content='0; url=%s'>"
            "</head><body><p>正在跳转到 <a href='%s'>最新一期（%s）</a>…</p></body></html>"
            % (latest["url"], latest["url"], latest["day"])
        )
        write_text(out_dir / "latest.html", redirect)
    log("站点：%s（%s 期日报，%s 页）" % (out_dir, len(entries), total_pages))
    return entries
