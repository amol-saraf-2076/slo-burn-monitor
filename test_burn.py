import unittest
import json
from pathlib import Path
from burn import report


class Burn(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads(Path("minutes.json").read_text())

    def test_sustained(self):
        self.assertEqual(report(self.rows)["state"], "page")

    def test_recovered(self):
        for row in self.rows[-5:]:
            row["errors"] = 0
        self.assertEqual(report(self.rows)["state"], "observe")

    def test_gap(self):
        self.rows[2] = self.rows[3]
        with self.assertRaises(ValueError):
            report(self.rows)

    def test_empty(self):
        for row in self.rows:
            row.update(requests=0, errors=0)
        self.assertEqual(report(self.rows)["state"], "no data")
