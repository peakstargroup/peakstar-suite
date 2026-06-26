"""peakstar-suite CLI (argparse, stdlib only).

用法：
    py -m peakstar_suite combine <report.json ...> [選項]
    peakstar combine ./reports [選項]      # 給目錄則收其中的 *.json

把 DataReady / TrustLens / MCPGuard 產出的 report.json 合成一份 AI 準備度總覽。
"""

from __future__ import annotations

import argparse
import json
import sys
import webbrowser
from pathlib import Path

from . import __version__, combine, i18n, scan as scan_mod
from ._vendor.peakstar_oss_common import render as common_render


def _ensure_utf8_output() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="peakstar",
        description="Peakstar AI 準備度總覽：把三個健檢工具的報告合成一張總覽。本機執行，只讀報告。",
    )
    p.add_argument("--version", action="version", version=f"peakstar-suite {__version__}")
    sub = p.add_subparsers(dest="command")

    c = sub.add_parser("combine", help="合成 AI 準備度總覽")
    c.add_argument("inputs", nargs="+", help="一個或多個 report.json，或含 *.json 的目錄")
    c.add_argument("--out", default="./peakstar-overview", help="報告輸出目錄")
    c.add_argument("--format", default="html,json", help="輸出格式，逗號分隔：html,json")
    c.add_argument("--lang", default="zh", choices=["zh", "en"], help="報告語言")
    c.add_argument("--open", action="store_true", help="完成後自動開啟報告")

    s = sub.add_parser("scan", help="一鍵：本機跑三個工具再合成總覽（DIY）")
    s.add_argument("--docs", default=None, help="DataReady：要健檢的文件資料夾")
    s.add_argument("--qa", default=None, help="TrustLens：問答對照表 CSV")
    s.add_argument("--qa-config", default=None, help="TrustLens：trustlens.toml（可選）")
    s.add_argument("--mcp", default=None, help="MCPGuard：MCP / Agent 設定檔或目錄")
    s.add_argument("--out", default="./peakstar-overview", help="輸出目錄")
    s.add_argument("--format", default="html,json", help="總覽輸出格式")
    s.add_argument("--lang", default="zh", choices=["zh", "en"], help="報告語言")
    s.add_argument("--open", action="store_true", help="完成後自動開啟總覽")
    return p


def _collect_paths(inputs: list[str]) -> list[Path]:
    paths: list[Path] = []
    for raw in inputs:
        p = Path(raw).expanduser()
        if p.is_dir():
            paths.extend(sorted(p.glob("*.json")))
        elif p.is_file():
            paths.append(p)
    return paths


def _split(value: str | None) -> list[str]:
    return [v.strip() for v in (value or "").split(",") if v.strip()] or ["html", "json"]


def run_combine(args: argparse.Namespace) -> int:
    paths = _collect_paths(args.inputs)
    if not paths:
        print("找不到任何 report.json。請指定工具產出的報告檔或其目錄。", file=sys.stderr)
        return 2

    reports = []
    for p in paths:
        try:
            r = combine.load_report(p)
        except (json.JSONDecodeError, OSError) as e:
            print(f"  (略過) 無法讀取 {p.name}：{e}", file=sys.stderr)
            continue
        if r.get("tool") in i18n.PILLAR_ORDER:
            reports.append(r)
        else:
            print(f"  (略過) {p.name}：非三大支柱工具的報告", file=sys.stderr)

    if not reports:
        print("沒有可彙整的支柱報告（需 DataReady / TrustLens / MCPGuard 的 report.json）。",
              file=sys.stderr)
        return 1

    doc = combine.build_overview(reports, args.lang)
    out_dir = Path(args.out).expanduser()
    written = common_render.write_reports(doc, out_dir, _split(args.format))

    print(common_render.terminal_summary(doc))
    print()
    for p in written:
        print(f"  總覽已產生：{p}")
    print(f"\n  關於 Peakstar：{doc.cta.url}")

    if args.open:
        html_path = out_dir / "report.html"
        if html_path.exists():
            webbrowser.open(html_path.resolve().as_uri())
    return 0


def run_scan(args: argparse.Namespace) -> int:
    if not (args.docs or args.qa or args.mcp):
        print("請至少提供一個輸入：--docs（DataReady）/ --qa（TrustLens）/ --mcp（MCPGuard）。",
              file=sys.stderr)
        return 2

    out_dir = Path(args.out).expanduser()
    produced, notes = scan_mod.run_tools(
        out_dir, args.lang,
        docs=args.docs, qa=args.qa, qa_config=args.qa_config, mcp=args.mcp,
    )
    for n in notes:
        print(f"  {n}", file=sys.stderr)

    if not produced:
        print("沒有任何支柱成功產出報告，無法合成總覽。", file=sys.stderr)
        return 1

    reports = [combine.load_report(p) for p in produced]
    doc = combine.build_overview(reports, args.lang)
    written = common_render.write_reports(doc, out_dir, _split(args.format))

    print(common_render.terminal_summary(doc))
    print()
    for p in written:
        print(f"  總覽已產生：{p}")
    print(f"\n  關於 Peakstar：{doc.cta.url}")

    if args.open:
        html_path = out_dir / "report.html"
        if html_path.exists():
            webbrowser.open(html_path.resolve().as_uri())
    return 0


def main(argv: list[str] | None = None) -> int:
    _ensure_utf8_output()
    parser = _build_parser()
    args = parser.parse_args(argv)
    if args.command == "combine":
        return run_combine(args)
    if args.command == "scan":
        return run_scan(args)
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
