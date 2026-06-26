"""DIY 一鍵：在本機依序跑三個工具，再合成 AI 準備度總覽。

對有提供輸入的支柱，以 subprocess 呼叫對應工具產出 report.json（各工具仍本機執行、
零外送），再交給 combine 合成。工具未安裝則略過該支柱（總覽會標「未評估」）。

維持「原始資料留客戶端」：本模組只在本機叫各工具跑，不上傳任何東西。
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

# 支柱 -> 對應工具的可匯入模組名
TOOL_MODULE = {
    "dataready": "peakstar_dataready",
    "trustlens": "peakstar_trustlens",
    "mcpguard": "peakstar_mcpguard",
}


def available(pillar: str) -> bool:
    mod = TOOL_MODULE.get(pillar)
    return bool(mod) and importlib.util.find_spec(mod) is not None


def _job(pillar, docs, qa, qa_config, mcp, out_dir, lang):
    exe = sys.executable
    sub = str(out_dir / pillar)
    if pillar == "dataready":
        return [exe, "-m", "peakstar_dataready", "scan", str(docs),
                "--out", sub, "--format", "json", "--lang", lang]
    if pillar == "trustlens":
        cmd = [exe, "-m", "peakstar_trustlens", "eval", "--data", str(qa),
               "--out", sub, "--format", "json", "--lang", lang]
        if qa_config:
            cmd += ["--config", str(qa_config)]
        return cmd
    if pillar == "mcpguard":
        return [exe, "-m", "peakstar_mcpguard", "scan", str(mcp),
                "--out", sub, "--format", "json", "--lang", lang]
    return None


def run_tools(out_dir: Path, lang: str, docs=None, qa=None, qa_config=None,
              mcp=None) -> tuple[list[Path], list[str]]:
    """跑有輸入的支柱，回 (產出的 report.json 路徑清單, 提示訊息清單)。"""
    requested = []
    if docs:
        requested.append("dataready")
    if qa:
        requested.append("trustlens")
    if mcp:
        requested.append("mcpguard")

    produced: list[Path] = []
    notes: list[str] = []
    for pillar in requested:
        if not available(pillar):
            notes.append(f"{pillar}: 未安裝，略過（pip install peakstar-{pillar}）")
            continue
        cmd = _job(pillar, docs, qa, qa_config, mcp, out_dir, lang)
        rc = subprocess.run(cmd).returncode
        report_json = out_dir / pillar / "report.json"
        if rc == 0 and report_json.is_file():
            produced.append(report_json)
        else:
            notes.append(f"{pillar}: 執行失敗（returncode {rc}）")
    return produced, notes
