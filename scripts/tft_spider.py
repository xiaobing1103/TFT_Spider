#!/usr/bin/env python3
"""Unified root CLI for TFT_Spider season operations.

Usage:
  python3 scripts/tft_spider.py check [--quick]
  python3 scripts/tft_spider.py fetch --season s18 [--skip-images] [--workers 12]
  python3 scripts/tft_spider.py readme --season s18
  python3 scripts/tft_spider.py image --season s18
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEASONS = ROOT / "seasons"


def run_cmd(cmd: list[str], cwd: Path) -> int:
    return subprocess.call(cmd, cwd=str(cwd))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Unified CLI for TFT_Spider")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_check = sub.add_parser("check", help="Validate all archived seasons")
    p_check.add_argument("--quick", action="store_true")

    p_fetch = sub.add_parser("fetch", help="Run a season's data collector")
    p_fetch.add_argument("--season", default="s18")
    p_fetch.add_argument("--workers", type=int, default=12)
    p_fetch.add_argument("--skip-images", action="store_true")

    p_readme = sub.add_parser("readme", help="Regenerate season README(s)")
    p_readme.add_argument("--season", action="append")

    p_img = sub.add_parser("image", help="Regenerate season overview image")
    p_img.add_argument("--season", required=True)

    args = parser.parse_args(argv)
    py = sys.executable

    if args.cmd == "check":
        cmd = [py, str(ROOT / "scripts" / "check_all_seasons.py")]
        if args.quick:
            cmd.append("--quick")
        return run_cmd(cmd, ROOT)

    if args.cmd == "fetch":
        sdir = SEASONS / args.season.lower()
        main_py = sdir / "main.py"
        if not main_py.is_file():
            raise SystemExit(f"找不到赛季爬虫入口：{main_py}")
        cmd = [py, str(main_py)]
        if args.season.lower() in {"s16", "s17", "s18"}:
            cmd += ["--season", args.season.lower()]
        cmd += ["--workers", str(max(1, args.workers))]
        if args.skip_images:
            cmd.append("--skip-images")
        return run_cmd(cmd, sdir)

    if args.cmd == "readme":
        cmd = [py, str(ROOT / "scripts" / "generate_season_readmes.py")]
        for s in args.season or []:
            cmd += ["--season", s]
        return run_cmd(cmd, ROOT)

    if args.cmd == "image":
        sdir = SEASONS / args.season.lower()
        gen = sdir / "scripts" / "generate_readme_images.py"
        if not gen.is_file():
            raise SystemExit(f"找不到概览图生成器：{gen}")
        return run_cmd([py, str(gen), "--season", args.season.lower()], sdir)

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
