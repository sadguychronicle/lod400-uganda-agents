"""Validator regression tests: template passes, placeholder/dupe/arithmetic failures block."""
import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "validate_lod400.py"
PARTS = ROOT / "templates" / "part-register.csv"
BOM = ROOT / "templates" / "bom.csv"
HEADERS = None


def run_validator(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True, text=True, cwd=ROOT,
    )


def read_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


class TestValidatorTemplatesPass(unittest.TestCase):
    def test_templates_pass(self):
        res = run_validator(str(PARTS), "--bom", str(BOM))
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)


class TestValidatorBlocksBadRows(unittest.TestCase):
    def _variant(self, mutate):
        headers, rows = read_rows(PARTS)
        rows = [dict(r) for r in rows]
        mutate(rows[0])
        for r in rows: r.pop(None, None)  # template CSVs may carry trailing-comma None key
        tmp = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, newline="", encoding="utf-8")
        w = csv.DictWriter(tmp, fieldnames=headers, extrasaction="ignore")
        w.writeheader(); w.writerows(rows); tmp.close()
        return tmp.name

    def test_placeholder_part_fails(self):
        def m(row):
            row["PartID"] = "REAL-BEAM-001"
            row["Tolerance_mm"] = "PLACEHOLDER"
        res = run_validator(self._variant(m))
        self.assertEqual(res.returncode, 1)
        self.assertIn("REAL-BEAM-001", res.stdout)

    def test_duplicate_partid_fails(self):
        def m(row):
            row["PartID"] = row["PartID"].replace("EXAMPLE", "REAL")
            row["Tolerance_mm"] = "0.5"  # clear other blockers on first row copy
        headers, rows = read_rows(PARTS)
        rows = [dict(r) for r in rows]
        m(rows[0]); rows.append(dict(rows[0]))
        for r in rows: r.pop(None, None)
        tmp = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, newline="", encoding="utf-8")
        w = csv.DictWriter(tmp, fieldnames=headers, extrasaction="ignore")
        w.writeheader(); w.writerows(rows); tmp.close()
        res = run_validator(tmp.name)
        self.assertEqual(res.returncode, 1)
        self.assertIn("duplicate", res.stdout.lower())

    def test_missing_file_is_config_error(self):
        res = run_validator(str(ROOT / "does-not-exist.csv"))
        self.assertEqual(res.returncode, 2)


if __name__ == "__main__":
    unittest.main()
