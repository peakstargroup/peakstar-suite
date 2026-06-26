"""peakstar-suite 合併引擎測試（stdlib unittest，零相依）。"""

import json
import tempfile
import unittest
from pathlib import Path

from peakstar_suite import combine
from peakstar_suite._vendor.peakstar_oss_common import render as common_render

ROOT = Path(__file__).resolve().parents[1]
INPUTS = ROOT / "examples" / "inputs"


def _rep(tool, score, light, findings=None):
    return {"tool": tool, "total_score": score, "light": light,
            "findings": findings or [{"severity": "high", "text": f"{tool} issue"}]}


class TestCombine(unittest.TestCase):
    def test_overall_is_mean_of_present(self):
        doc = combine.build_overview(
            [_rep("dataready", 80, "green"), _rep("mcpguard", 20, "red")], "zh")
        self.assertEqual(doc.total_score, 50.0)
        self.assertEqual(len(doc.dimensions), 2)

    def test_missing_pillars_flagged(self):
        doc = combine.build_overview([_rep("dataready", 90, "green")], "zh")
        texts = " ".join(f.text for f in doc.findings)
        self.assertIn("可信賴度", texts)   # trustlens 未評估
        self.assertIn("Agent", texts)      # mcpguard 未評估
        self.assertEqual(len(doc.dimensions), 1)

    def test_only_known_tools_count(self):
        doc = combine.build_overview(
            [_rep("dataready", 60, "yellow"), _rep("unknown", 10, "red")], "zh")
        self.assertEqual(len(doc.dimensions), 1)
        self.assertEqual(doc.total_score, 60.0)

    def test_red_count(self):
        doc = combine.build_overview(
            [_rep("dataready", 40, "red"), _rep("mcpguard", 30, "red"),
             _rep("trustlens", 90, "green")], "zh")
        self.assertEqual(doc.means_stat.value, "2")


class TestRenderOutputs(unittest.TestCase):
    def _doc(self):
        return combine.build_overview(
            [_rep("dataready", 72, "yellow"), _rep("trustlens", 44, "red"),
             _rep("mcpguard", 17, "red")], "zh")

    def test_html_json(self):
        with tempfile.TemporaryDirectory() as d:
            written = common_render.write_reports(self._doc(), Path(d), ["html", "json"])
            self.assertEqual(len(written), 2)
            html_txt = (Path(d) / "report.html").read_text(encoding="utf-8")
            data = json.loads((Path(d) / "report.json").read_text(encoding="utf-8"))
            self.assertNotIn("—", html_txt)
            self.assertIn("peakstargroup.com/?ref=suite", html_txt)
            self.assertEqual(data["tool"], "suite")
            self.assertEqual(data["consult_url"], "https://www.peakstargroup.com/?ref=suite")

    def test_english(self):
        doc = combine.build_overview([_rep("dataready", 80, "green")], "en")
        html_txt = common_render.to_html(doc)
        self.assertIn("AI Readiness Overview", html_txt)
        self.assertNotIn("—", html_txt)


class TestExampleInputs(unittest.TestCase):
    def test_loads_bundled_inputs(self):
        reports = [combine.load_report(p) for p in sorted(INPUTS.glob("*.json"))]
        doc = combine.build_overview(reports, "zh")
        self.assertEqual(len(doc.dimensions), 3)
        self.assertTrue(0 <= doc.total_score <= 100)


if __name__ == "__main__":
    unittest.main()
