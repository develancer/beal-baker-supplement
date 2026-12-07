"""Regression checks for the exact even-exponent coverage contract."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import modular


EVEN = (
    Path(__file__).resolve().parent
    / "evidence/artifacts/m2/t1120-squarefree-radical-24/large-even-exponents"
)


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

    def test_wrong_reported_endpoint_fails(self):
        survey = json.loads((EVEN / "run-v1/full-survey.stdout").read_bytes())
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
