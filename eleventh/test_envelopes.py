"""Test that the search scopes match the checked bounds and carrier domains."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from domain import inputs
import bounds
from carrier_domains import check_carrier_domains
import older


SOURCE = Path(__file__).resolve().parents[1] / "formal/BakerBeal.lean"


class SquarefreeEnvelopeTest(unittest.TestCase):
    def test_lean_endpoint_table_and_narrowed_pivot(self):
        rows, radicals = bounds.source_data(SOURCE)
        bounds.check_rows(rows, radicals)
        height, _, radical = rows[1, 25]
        rows[1, 25] = height, 2, radical
        with self.assertRaisesRegex(AssertionError, "pivot"):
            bounds.check_rows(rows, radicals)

    def test_prime_cutoffs_must_match_the_independent_derivation(self):
        bounds.check_prime_cutoffs(SOURCE)
        changed = SOURCE.read_text().replace("(304223, 304253)", "(304223, 304257)")
        with patch.object(Path, "read_text", return_value=changed):
            with self.assertRaisesRegex(ValueError, "prime cutoff pairs differ"):
                bounds.check_prime_cutoffs(SOURCE)

    def test_search_scope_must_match_the_lean_radical_cap(self):
        rows, radicals = bounds.source_data(SOURCE)
        bounds.check_search_scopes(rows, radicals, SOURCE)
        bits, pivot, radical = rows[1, 28]
        rows[1, 28] = bits, pivot, radical - 1
        with self.assertRaisesRegex(AssertionError, "1-28"):
            bounds.check_search_scopes(rows, radicals, SOURCE)

    def test_coprime_carrier_bank_must_match_the_native_prime_interval(self):
        rows, radicals = bounds.source_data(SOURCE)
        changed = SOURCE.read_text().replace("Finset.Icc 7 89).filter Nat.Prime",
                                             "Finset.Icc 7 88).filter Nat.Prime")
        with patch.object(Path, "read_text", return_value=changed):
            with self.assertRaisesRegex(ValueError, "coprime carrier prime interval differs"):
                bounds.check_search_scopes(rows, radicals, SOURCE)

    def test_lower_carrier_bank_must_match_the_native_prime_interval(self):
        rows, _ = bounds.source_data(SOURCE)
        changed = SOURCE.read_text().replace("Finset.Icc 7 113).filter Nat.Prime",
                                             "Finset.Icc 7 109).filter Nat.Prime")
        with patch.object(Path, "read_text", return_value=changed):
            scope = bounds.lower_carrier_scope(SOURCE)
        with self.assertRaisesRegex(ValueError, "Lean lower scope"):
            check_carrier_domains(rows, 89, *scope)

    def test_altered_native_base_caps_are_rejected(self):
        self.assertEqual(inputs.parameters("1-25").b_cap, 555_185)
        table = json.loads(inputs.SQUAREFREE.read_bytes())
        rows = [row for row in table["rows"] if row["k"] == 25]
        self.assertEqual(len(rows), 3)
        for row in rows:
            row["b_cap"] = 17

        with TemporaryDirectory() as work:
            altered = Path(work) / "envelopes.json"
            altered.write_text(json.dumps(table, indent=2) + "\n", encoding="utf-8")
            with patch.object(inputs, "SQUAREFREE", altered):
                error = "squarefree envelope table differs from the checked input"
                with self.assertRaisesRegex(ValueError, error):
                    older.bounds()
                with self.assertRaisesRegex(ValueError, error):
                    inputs.parameters("1-25")


if __name__ == "__main__":
    unittest.main()
