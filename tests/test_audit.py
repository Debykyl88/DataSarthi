import csv
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from datasarthi import audit


class AuditTests(unittest.TestCase):
    def check(self, data, **options):
        with TemporaryDirectory() as folder:
            p = Path(folder) / "input.csv"
            p.write_bytes(data.encode())
            result = audit(p, **options)
            self.assertEqual(p.read_bytes(), data.encode())
            return result

    def test_bom_duplicate(self):
        cols = self.check("\ufeffCity, city ,\nA,,3")["columns"]
        self.assertEqual([c["duplicate"] for c in cols], [True, True, False])
        self.assertEqual([c["missing"] for c in cols], [0, 1, 0])

    def test_multiline(self):
        r = self.check('a,b\n"Delhi, India","x\ny"\nshort')
        self.assertEqual(r["malformed_examples"], [{"record": 2, "fields": 1}])
        self.assertNotIn("Delhi", str(r))

    def test_markers(self):
        c = self.check("a;b\n NA ;0", delimiter=";", missing=["na"])["columns"]
        self.assertEqual((c[0]["missing"], c[0]["padded"], c[1]["missing"]), (1, 1, 0))

    def test_sample_bound(self):
        r = self.check("a,b\n" + "x\n" * 50)
        self.assertEqual((r["malformed_records"], len(r["malformed_examples"])), (50, 5))

    def test_empty(self):
        with self.assertRaises(ValueError):
            self.check("")

    def test_bad_quote(self):
        with self.assertRaises(csv.Error):
            self.check('a\n"broken')

    def test_header_only(self):
        self.assertEqual(self.check("a,b")["valid_records"], 0)
