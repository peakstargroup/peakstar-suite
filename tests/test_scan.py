"""DIY 一鍵編排測試（不需安裝三個工具即可跑的部分）。"""

import tempfile
import unittest
from pathlib import Path

from peakstar_suite import scan


class TestScan(unittest.TestCase):
    def test_available_false_when_not_installed(self):
        # 在 suite 自己的環境裡，三個工具未安裝
        self.assertFalse(scan.available("dataready"))
        self.assertFalse(scan.available("nonsense"))

    def test_run_tools_no_inputs(self):
        with tempfile.TemporaryDirectory() as d:
            produced, notes = scan.run_tools(Path(d), "zh")
            self.assertEqual(produced, [])
            self.assertEqual(notes, [])

    def test_missing_tool_is_noted_not_run(self):
        with tempfile.TemporaryDirectory() as d:
            produced, notes = scan.run_tools(Path(d), "zh", docs="./somedocs")
            self.assertEqual(produced, [])
            self.assertTrue(any("dataready" in n for n in notes))


if __name__ == "__main__":
    unittest.main()
