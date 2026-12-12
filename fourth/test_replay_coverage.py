"""Regression checks for missing assignments and mismatched Lean data."""

from hashlib import sha256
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

    def test_ordinary_support_position_change_fails_with_same_primes(self):
        source = """def OuterRow.cap : OuterRow → ℕ
  | .a => 7
  | .c => 5

def OuterRow.rawTable : OuterRow → List (ℕ × ℕ)
  | .a => [(7, 4)]
  | .c => [(5, 1)]
"""
        reports = {
            "11:864a1:2": {"ordinary_support": [[7, 4], [17, 4]]},
            "11:864c1:2": {"ordinary_support": [[5, 1], [7, 2]]},
        }
        VERIFY["check_lean_support"](source, reports)
        with self.assertRaisesRegex(AssertionError, "ordinary prime masks disagree with Lean"):
            VERIFY["check_lean_support"](source.replace("(7, 4)", "(7, 2)"), reports)

    def test_kummer_generator_change_fails_with_same_annihilator(self):
        source = VERIFY["LEAN_PROOF"].read_text(encoding="utf-8")
        vector = VERIFY["VECTOR"]
        read = VERIFY["lean_list"]
        rows = read(source, "generators", VERIFY["VECTOR_LIST"])
        known = [0] * 12
        report = {
            "input_sha256": sha256((ROOT / "b_input.json").read_bytes()).hexdigest(),
            "irreducible_reduction_prime": 17,
            "trace_2_j_residues_mod_5": [1, 3],
            "ramified_w1_frobenius_degrees": [6, 6],
            "ramified_w2_frobenius_degrees": [3, 3, 3, 3],
            "dim_sigma_theta_sum": [8, 2, 9],
            "local_generator_rows": rows,
            "local_torsion_rows": [read(source, name, vector) for name in ("torsion₁", "torsion₂")],
            "known_point_class": known,
            "tangent": read(source, "tangent", vector),
            "tangent_annihilator": read(source, "tangentSeparator", vector, prefix="evaluate "),
            "tangent_pairing": 2,
            "discs": {j: {"comparisons": 18 if j == "1728" else 72, "admissible_pairs": 72,
                          "survivors": [known] if j == "1" else []}
                      for j in ("1", "6", "11", "16", "21", "1728")},
        }
        VERIFY["check_kummer_coordinates"](source, report)
        column = report["tangent_annihilator"].index(0)
        rows[0][column] = (rows[0][column] + 1) % 5
        with self.assertRaisesRegex(AssertionError, "Kummer generator rows disagree with Lean"):
            VERIFY["check_kummer_coordinates"](source, report)

    def test_low_pivot_change_fails_with_same_counts_and_scores(self):
        source = VERIFY["LEAN_PROOF"].read_text(encoding="utf-8")
        pivots = VERIFY["lean_list"](source, "cLowShortlist", VERIFY["INTEGER_LIST"])
        search = {
            "lower_exclusive": 1, "cap": 2**42,
            "wheel": {"period": 12_252_240, "residue_classes_per_sign": 720,
                      "visits": {"positive": 258_450_169, "negative": 258_450_168}},
            "filter_moduli": sorted(VERIFY["TRACE_PRIMES"] | {144, 577}),
            "preliminary_candidates": 670,
            "after_node": pivots,
        }

        def replay():
            rejected = range(2, 2 + 670 - len(pivots))
            search["node_data"] = sorted([[c, [2], [2]] for c in rejected] + [[c, [], []] for c in pivots])
            scores = {"fixed_base_upper_scores_millionths": [[c, -1_836_735] for c in pivots]}
            VERIFY["check_c_lower_range"](json.dumps(search) + "\n" + json.dumps(scores))

        replay()
        pivots[-1] += 144
        with self.assertRaisesRegex(AssertionError, "signed pivot roster disagrees with Lean"):
            replay()

    def test_missing_upper_prime_fails_before_accepting_arithmetic(self):
        report = {"scope": {"height_floor_exponent": 462, "height_cap_exponent": 537,
                            "strict_loss_cap": 7, "k_range": [40, 46], "support_sizes": [5, 6]},
                  "filter_primes": sorted(VERIFY["TRACE_PRIMES"] - {13, 227} | {577})}
        with self.assertRaisesRegex(AssertionError, "upper 864c1 prime filter roster"):
            VERIFY["check_c_upper_range"](json.dumps(report))

    def test_upper_survivor_matches_the_checked_nodal_rejection(self):
        filters = sorted(VERIFY["TRACE_PRIMES"] - {13} | {577})
        survivor = [490039210732009, [37, 67, 3067, 6761, 9533]]

        def result(prefixes, magnitudes, positive, negative, survivors):
            merged = positive + negative
            passes = [merged] * (len(filters) - 1) + [len(survivors)]
            return dict(prefixes=prefixes, magnitudes=magnitudes,
                        merged_by_sign={"positive": positive, "negative": negative},
                        merged=merged, tested=[merged, *passes[:-1]], passes=passes,
                        survivors=survivors)

        report = {"scope": {"height_floor_exponent": 462, "height_cap_exponent": 537,
                            "strict_loss_cap": 7, "k_range": [40, 46], "support_sizes": [5, 6]},
                  "filter_primes": filters,
                  "product_search": [
                      result(709_977, 505_547_781, 5_266_781, 5_265_862, [survivor]),
                      result(508, 12_537, 131, 137, [])],
                  "nodal_rejections": [[490039210732009, 3067, 3, -3068]]}
        VERIFY["check_c_upper_range"](json.dumps(report))
        for entries in ([], [[12345, [3, 5, 823]]], [survivor, survivor]):
            report["product_search"][0] = result(709_977, 505_547_781, 5_266_781, 5_265_862, entries)
            with self.subTest(entries=entries), self.assertRaisesRegex(AssertionError, "sole upper 864c1 survivor"):
                VERIFY["check_c_upper_range"](json.dumps(report))


if __name__ == "__main__":
    unittest.main()
