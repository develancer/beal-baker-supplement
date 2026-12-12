"""Regression checks for the exact even-exponent coverage contract."""

import json
from pathlib import Path
from runpy import run_path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import modular


EVEN = modular.EVEN


def run(program, *arguments):
    return subprocess.run(
        [sys.executable, "-IB", EVEN / program, *arguments],
        capture_output=True,
        text=True,
    )


class EvenExponentCoverageTests(unittest.TestCase):
    def test_all_requires_the_even_exponent_stage(self):
        shortened = tuple((name,action) for name,action in modular.STAGES if name != "even")
        with patch.object(modular,"STAGES",shortened), patch.object(modular,"run") as runner:
            with self.assertRaisesRegex(ArithmeticError,"modular stage roster"):
                modular.run_stages("all")
            runner.assert_not_called()

    def test_cap_one_requires_explicit_pilot(self):
        survey = run("survey.py", "--cap", "1")
        self.assertEqual(survey.returncode, 0, survey.stderr)
        with TemporaryDirectory() as work:
            path = Path(work) / "survey.json"
            path.write_text(survey.stdout)
            full = run("verify.py", path)
            pilot = run("verify.py", "--pilot", path)

        self.assertEqual(full.returncode, 2, full.stderr)
        self.assertIn("full verification requires pilot_cap: null", full.stderr)
        self.assertEqual(full.stdout, "")
        self.assertEqual(pilot.returncode, 0, pilot.stderr)
        result = json.loads(pilot.stdout)
        self.assertEqual(result["base_caps"], {"22": 1, "26": 1})
        self.assertEqual(result["coverage"], {
            "through": 1009,
            "intervals": {"22": {"lower": 2, "upper": 1, "rows": 66},
                          "26": {"lower": 2, "upper": 1, "rows": 32}},
            "row_base_combinations": 0,
        })

    def test_lean_mask_must_contain_every_replay_residue(self):
        scope = run_path(str(EVEN / "lean_scope.py"))
        row = ("864a1", -6, 2)
        field = scope["AUDIT"]["trace_bank"](7)
        check = scope["check_field"]
        self.assertFalse(check(row, 7, 2, field))
        self.assertTrue(check(row, 7, 3, field))
        with self.assertRaisesRegex(ValueError, "omits a replay residue"):
            check(row, 7, 0, field)

    def test_omitting_103_leaves_a_positive_base(self):
        scope = run_path(str(EVEN / "lean_scope.py"))
        cap, rows = scope["source_rows"](modular.LEAN.read_text(encoding="utf-8"))
        totals72, tests = rows["864c1", 2, 5]
        without_103 = [(q, mask) for q, mask in tests if q != 103]
        self.assertEqual(scope["find_surviving_base"](cap, 1, totals72, without_103), 1487)
        self.assertIsNone(scope["find_surviving_base"](cap, 1, totals72, tests))

    def test_wrong_reported_endpoint_fails(self):
        survey = json.loads((EVEN / "reference/full-survey.stdout").read_bytes())
        survey["base_caps"]["22"] -= 1
        with TemporaryDirectory() as work:
            path = Path(work) / "survey.json"
            path.write_text(json.dumps(survey))
            result = run("verify.py", path)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("exact base caps", result.stderr)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
