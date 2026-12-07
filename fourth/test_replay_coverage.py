"""Regression checks for missing fourth-power assignments and arithmetic rows."""

import json
from pathlib import Path
from runpy import run_path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parent
VERIFY = run_path(str(ROOT / "verify.py"))
FIXED = VERIFY["FIXED"]
HEIGHT = run_path(str(ROOT / "height.py"))


def run_checker(path):
    return subprocess.run([sys.executable, "-I", "-B", str(path)], text=True, capture_output=True)


class CoverageTests(unittest.TestCase):
    def test_fixed_assignments_and_eliminations(self):
        run = run_checker(ROOT / "fixed_rows.py")
        self.assertEqual(run.returncode, 0, run.stderr)
        FIXED["check_fixed_rows"](run.stdout)
        report = json.loads(run.stdout)
        self.assertEqual(len(report["initial_rows"]), 19)
        self.assertEqual([(entry["prime"], len(entry["discarded"])) for entry in report["auxiliary"]
                          if entry["discarded"]], [(5, 3), (7, 8), (13, 2), (17, 2)])
        self.assertEqual([len(entry["good_pairs"]) for entry in report["characteristic_11"]], [10]*4)

    def test_missing_published_assignment_cell_fails(self):
        with tempfile.TemporaryDirectory() as work:
            target = Path(work)
            for name in ("fixed_rows.py", "fixed_rows_reference.py", "prime_tables.py"):
                shutil.copyfile(ROOT / name, target / name)
            path = target / "fixed_rows.py"
            original = path.read_text()
            omitted = "    (1, 7): (1, (1, -3)),\n"
            self.assertEqual(original.count(omitted), 1)
            path.write_text(original.replace(omitted, ""))
            run = run_checker(path)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn("Incomplete initial non-CM assignments", run.stderr)

    def test_missing_auxiliary_row_and_characteristic_eleven_pair_fail(self):
        report = FIXED["reference"]()
        # 97 discards no row, so shortening this report preserves the four survivors.
        self.assertEqual(report["auxiliary"][-1]["discarded"], [])
        report["auxiliary"].pop()
        with self.assertRaisesRegex(AssertionError, "auxiliary"):
            FIXED["check_fixed_rows"](json.dumps(report))
        report = FIXED["reference"]()
        report["characteristic_11"][0]["good_pairs"].pop()
        with self.assertRaisesRegex(AssertionError, "characteristic_11"):
            FIXED["check_fixed_rows"](json.dumps(report))

    def test_missing_characteristic_five_twist_fails(self):
        run = run_checker(ROOT / "b_characteristic5.py")
        self.assertEqual(run.returncode, 0, run.stderr)
        VERIFY["check_characteristic_five"](run.stdout)
        report = json.loads(run.stdout)
        del report["good_pairs_by_twist"]["2"]
        with self.assertRaisesRegex(AssertionError, "characteristic-five"):
            VERIFY["check_characteristic_five"](json.dumps(report))

    def test_missing_height_pair_fails(self):
        check = HEIGHT["full_comparison"]
        scope = (None, 5, (3, 4), 355, None)
        records = [(-2, -1, 3, 1, None), (-2, -1, 4, 1, None), (-2, -1, 4, 2, None)]
        with patch.dict(check.__globals__, {"comparison": lambda *args: iter(records)}):
            self.assertEqual(check(*scope), records)
        with patch.dict(check.__globals__, {"comparison": lambda *args: iter(records[::2])}):
            with self.assertRaisesRegex(AssertionError, "Incomplete height comparison"):
                check(*scope)

    def test_missing_upper_prime_fails_before_accepting_arithmetic(self):
        report = {"scope": {"height_floor_exponent": 462, "height_cap_exponent": 537,
                            "strict_loss_cap": 7, "k_range": [40, 46], "support_sizes": [5, 6]},
                  "filter_primes": sorted(VERIFY["TRACE_PRIMES"] - {13, 227} | {577})}
        with self.assertRaisesRegex(AssertionError, "upper 864c1 prime filter roster"):
            VERIFY["check_c_upper_range"](json.dumps(report))


if __name__ == "__main__":
    unittest.main()
