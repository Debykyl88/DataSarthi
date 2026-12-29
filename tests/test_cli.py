import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from datasarthi import audit, render_html


class ReportTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "sales.csv"

    def cli(self, data, *args):
        self.path.write_text(data, encoding="utf-8")
        return subprocess.run([sys.executable, "-m", "datasarthi", str(self.path),
                               "--fail-on-issues", *args], capture_output=True)

    def test_clean(self):
        self.assertEqual(self.cli("a,b\n0,1").returncode, 0)

    def test_quality_gate(self):
        for data in ["a,A\n1,2", "a,b\n1", "a,\n1,2", "a,b\n,2", "a\n x "]:
            with self.subTest(data=data):
                self.assertEqual(self.cli(data).returncode, 1)

    def test_exclusive_creation(self):
        data = "amount\n123"
        self.assertEqual(self.cli(data, "--html", self.path).returncode, 2)
        self.assertEqual(self.path.read_text(), data)

    def test_html(self):
        out = self.path.with_suffix(".html")
        r = self.cli("<script>,b\nprivate,\nx,y\nz", "--html", out)
        self.assertEqual(json.loads(r.stdout)["valid_records"], 2)
        html = out.read_text(encoding="utf-8")
        self.assertNotIn("<script>", html)
        self.assertNotIn("private", html)
        self.assertIn("50.0%", html)
        self.assertIn("Record 3", html)

    def test_no_denominator(self):
        self.path.write_text("header\n")
        self.assertIn("—", render_html(audit(self.path)))
