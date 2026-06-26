"""把三個工具的 report.json 合成一份「AI 準備度總覽」。

只讀工具產出的報告（不碰原始資料）。各支柱分數沿用各工具自己的總分與燈號；
總分為已評估支柱的平均。維持「原始資料留客戶端、只彙整報告」的原則。
"""

from __future__ import annotations

import json
import time
from pathlib import Path

from . import i18n
from ._vendor.peakstar_oss_common import brand
from ._vendor.peakstar_oss_common.model import Cta, Dimension, Finding, ReportDoc, Stat

GREEN_MIN = 80
YELLOW_MIN = 50


def load_report(path: str | Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _index_by_tool(reports: list[dict]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for r in reports:
        tool = r.get("tool")
        if tool in i18n.PILLAR_ORDER:
            out[tool] = r
    return out


def build_overview(reports: list[dict], lang: str = "zh") -> ReportDoc:
    ui = i18n.UI[lang]
    names = i18n.PILLAR_NAMES[lang]
    descs = i18n.PILLAR_DESC[lang]
    index = _index_by_tool(reports)
    present = [p for p in i18n.PILLAR_ORDER if p in index]

    scores = [float(index[p].get("total_score", 0)) for p in present]
    overall = round(sum(scores) / len(scores), 1) if scores else 0.0
    overall_light = brand.light_for(overall, GREEN_MIN, YELLOW_MIN)

    # 支柱維度：沿用各工具自己的燈號（寫進 desc，確保準確），bar 顏色由分數近似。
    dimensions = []
    for p in present:
        r = index[p]
        lw = i18n.LIGHT_WORD[lang].get(r.get("light", ""), "")
        dimensions.append(Dimension(
            key=p, name=names[p],
            desc=f"{descs[p]} ｜ {lw}",
            score=float(r.get("total_score", 0)),
        ))

    # 跨支柱重點：各支柱取最多 2 條 findings，前綴支柱名。
    findings: list[Finding] = []
    for p in present:
        for f in index[p].get("findings", [])[:2]:
            findings.append(Finding(severity=f.get("severity", "low"),
                                    text=f"[{names[p]}] {f.get('text', '')}"))
    for p in i18n.PILLAR_ORDER:
        if p not in index:
            findings.append(Finding(severity="low",
                                    text=ui["missing_finding"].format(pillar=names[p])))

    order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    findings.sort(key=lambda f: order.get(f.severity, 3))
    findings = findings[:6]

    red_count = sum(1 for p in present if index[p].get("light") == "red")
    means_rows = []
    for p in i18n.PILLAR_ORDER:
        if p in index:
            r = index[p]
            lw = i18n.LIGHT_WORD[lang].get(r.get("light", ""), "")
            means_rows.append((names[p], f"{lw} {float(r.get('total_score', 0)):.0f}/100"))
        else:
            means_rows.append((names[p], ui["not_assessed"]))

    cta = Cta(
        title=ui["cta_title"],
        body=i18n.CTA_BODY[lang][overall_light],
        button=i18n.CTA_BUTTON[lang],
        url=i18n.consult_url(overall_light),
    )

    return ReportDoc(
        tool="suite",
        version=_version(),
        lang=lang,
        title=ui["title"],
        subtitle=ui["subtitle"],
        total_score=overall,
        light_word=i18n.LIGHT_WORD[lang][overall_light],
        score_caption=ui["total"],
        dimensions=dimensions,
        dimensions_heading=ui["dimensions"],
        findings=findings,
        findings_heading=ui["findings"],
        no_findings_text=ui["no_findings"],
        means_heading=ui["means"],
        means_stat=Stat(value=str(red_count), label=ui["red_label"]),
        means_rows=means_rows,
        cta=cta,
        disclaimer=ui["disclaimer"],
        about=ui["about"],
        meta=[(ui["assessed_label"], f"{len(present)}/3"),
              (ui["generated"], time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()))],
        green_min=GREEN_MIN,
        yellow_min=YELLOW_MIN,
        extra={
            "overall_score": overall,
            "overall_light": overall_light,
            "assessed": present,
            "pillars": {p: {"score": index[p].get("total_score"),
                            "light": index[p].get("light")} for p in present},
        },
    )


def _version() -> str:
    from . import __version__
    return __version__
