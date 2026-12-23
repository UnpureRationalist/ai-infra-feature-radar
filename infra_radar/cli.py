"""Command line interface for Infra Feature Radar."""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from .config import Config, write_default_config
from .pipeline import run_backfill, run_digest
from .site import build_site
from .timeutil import resolve_report_day
from .utils import log


def _setup_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except Exception:  # noqa: BLE001
            pass


def _open_path(path: str) -> None:
    try:
        if os.name == "nt":
            os.startfile(path)  # type: ignore[attr-defined]
        else:
            import webbrowser

            webbrowser.open("file://" + str(Path(path).resolve()))
    except Exception as exc:  # noqa: BLE001
        log(f"无法自动打开：{exc}")


def cmd_digest(args: argparse.Namespace, cfg: Config) -> int:
    timezone_name = str(cfg.p("sources.github.window_timezone", "Asia/Shanghai") or "Asia/Shanghai")
    day = resolve_report_day(args.day, args.lag, timezone_name)
    result = run_digest(
        cfg,
        day,
        offline=args.offline,
        use_llm=not args.no_llm,
        force=args.force,
        llm_top=args.top,
    )
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    if result.get("skipped"):
        reason = result.get("reason")
        if reason == "report_exists":
            print()
            print(f"=== {result['day']} 已有日报，跳过生成 ===")
            print(f"已存在：{result['paths']['html']}")
        elif reason == "no_changes":
            print()
            print(f"=== {result['day']} 窗口内没有 PR / Release，跳过 ===")
        elif reason == "no_updates":
            print()
            print(f"=== {result['day']} 没有可聚合的关键动态，跳过 ===")
        else:
            print()
            print(f"=== {result['day']} 跳过：{reason} ===")
        return 0

    meta = result["meta"]
    print()
    print(f"=== {result['day']} · Infra Feature Radar · 今日关键动态 ===")
    print(f"窗口：{result['window']}")
    print(
        f"扫描 PR {meta.get('prs_in_window', 0)} / Release {meta.get('releases_in_window', 0)} / "
        f"新项目 {meta.get('new_repos_in_window', 0)} / 论文 {meta.get('papers_in_window', 0)} · "
        f"关键动态 {meta.get('updates', 0)} · 必看 {meta.get('must', 0)} · 扫一眼 {meta.get('scan', 0)} · "
        f"在途 {meta.get('in_progress_updates', 0)} · 耗时 {meta.get('elapsed_sec', 0)}s · 模型 {meta.get('llm_model')}"
    )
    print()
    if result["must"]:
        print("  今日必看：")
        for item in result["must"]:
            print(f"  {item['rank']:>2}. {item['repo']} · {item['kind']} · {item['title']}")
    if result["scan"]:
        print()
        print("  值得扫一眼：")
        for item in result["scan"]:
            print(f"  {item['rank']:>2}. {item['repo']} · {item['title']}")
    if result["deepseek"]:
        print()
        print("  DeepSeek 动态：")
        for item in result["deepseek"]:
            context = f"[{item['context']}] " if item.get("context") else ""
            print(f"  - {context}{item['kind']} · {item['title']}")
    print()
    print(f"HTML 日报：{result['paths']['html']}")
    print(f"全部关键动态：{result['paths']['all']}")
    print(f"JSON 数据：{result['paths']['json']}")
    if args.open or cfg.p("report.open_after", False):
        _open_path(result["paths"]["html"])
    return 0


def cmd_backfill(args: argparse.Namespace, cfg: Config) -> int:
    result = run_backfill(
        cfg,
        days=args.days,
        end_day=args.end,
        offline=args.offline,
        use_llm=not args.no_llm,
        force=args.force,
        llm_top=args.top,
    )
    if args.publish:
        out = Path(args.publish)
        if not out.is_absolute():
            out = cfg.root / out
        entries = build_site(cfg.reports_dir, out, cfg=cfg)
        result["site"] = str(out)
        result["site_days"] = len(entries)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    print()
    print("回溯完成：新生成 %s 期，已有 %s 期" % (len(result["days"]), len(result.get("existing", []))))
    for day in result["days"]:
        print("  ✓", day)
    if result.get("existing"):
        print("  已有（跳过）：" + ", ".join(result["existing"]))
    if result["skipped"]:
        print("跳过（无新 feature）：" + ", ".join(result["skipped"]))
    if result["failed"]:
        print("失败：" + ", ".join(result["failed"]))
    if args.publish:
        print("站点：%s" % result["site"])
    return 0


def cmd_publish(args: argparse.Namespace, cfg: Config) -> int:
    out = Path(args.out) if args.out else (cfg.root / "site")
    if not out.is_absolute():
        out = cfg.root / out
    entries = build_site(
        cfg.reports_dir,
        out,
        cfg=cfg,
        repo_url=args.repo_url or str(cfg.p("product.repo_url", "") or ""),
        keep_days=args.prune_days or 0,
    )
    print(
        json.dumps(
            {
                "site": str(out),
                "days": len(entries),
                "latest": entries[0]["day"] if entries else "",
                "index": str(out / "index.html"),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


def cmd_init(args: argparse.Namespace, cfg: Config) -> int:
    target = Path(args.dir or ".") / "config.yaml"
    if target.exists() and not args.force:
        print(f"{target} 已存在（加 --force 覆盖）")
        return 1
    write_default_config(target)
    print(f"已写入 {target}。下一步：设置 GITHUB_TOKEN 和 DEEPSEEK_API_KEY，然后运行 `python -m infra_radar digest`")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="infra_radar",
        description="Infra Feature Radar · 追踪 AI Infra 开源项目的新 feature / PR / Release",
    )
    parser.add_argument("--config", help="配置文件路径（默认 ./config.yaml）")
    sub = parser.add_subparsers(dest="command")

    def add_day(p: argparse.ArgumentParser) -> None:
        p.add_argument("-d", "--day", help="报告日期 YYYY-MM-DD（默认今天；覆盖前一天完整自然日）")
        p.add_argument("--lag", type=int, default=0, help="往前推几天")

    d = sub.add_parser("digest", help="抓取 + 筛选 + 摘要 + 生成日报")
    add_day(d)
    d.add_argument("--offline", action="store_true", help="只用本地 GitHub 缓存")
    d.add_argument("--force", action="store_true", help="忽略已有日报并重新抓取 GitHub")
    d.add_argument("--no-llm", action="store_true", help="只用规则排序与描述摘录")
    d.add_argument("--top", type=int, help="送给 LLM 精评的关键动态数上限")
    d.add_argument("--json", action="store_true", help="输出 JSON（给 agent 用）")
    d.add_argument("--open", action="store_true", help="生成后打开 HTML")

    b = sub.add_parser("backfill", help="回溯最近若干天，逐日生成日报")
    b.add_argument("--days", type=int, default=7, help="生成多少期日报（默认 7）")
    b.add_argument("--end", help="结束日期 YYYY-MM-DD（默认今天）")
    b.add_argument("--offline", action="store_true")
    b.add_argument("--force", action="store_true", help="忽略已有日报，强制重新生成")
    b.add_argument("--no-llm", action="store_true")
    b.add_argument("--top", type=int)
    b.add_argument("--json", action="store_true")
    b.add_argument("--publish", nargs="?", const="site", default=None, help="同时重建静态站点")

    p = sub.add_parser("publish", help="把已生成的日报汇总为静态站点（GitHub Pages）")
    p.add_argument("--out", help="输出目录（默认项目根目录下的 site/）")
    p.add_argument("--prune-days", type=int, default=0, help="只保留最近 N 天的报告（0 = 全保留）")
    p.add_argument("--repo-url", default="", help="站点上展示的仓库地址")

    i = sub.add_parser("init", help="生成默认 config.yaml")
    i.add_argument("--dir", default=".")
    i.add_argument("--force", action="store_true")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    _setup_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)
    cfg = Config.load(args.config)

    if not args.command:
        parser.print_help()
        return 0
    handlers = {
        "digest": cmd_digest,
        "backfill": cmd_backfill,
        "publish": cmd_publish,
        "init": cmd_init,
    }
    try:
        return handlers[args.command](args, cfg)
    except KeyboardInterrupt:
        print("\n已中断", file=sys.stderr)
        return 130
    except Exception as exc:  # noqa: BLE001
        log(f"失败：{exc}")
        if os.environ.get("INFRA_RADAR_DEBUG"):
            raise
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
