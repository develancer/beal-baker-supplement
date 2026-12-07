"""Verify that the repeated-prime full result includes the detected equalities."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import powers


class RepeatedPrimeTotalsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.labels = {tuple(args[:3]) for family, args in powers.jobs(False, "low")
                      if family == "repeated"}
        cls.counts = {
            "lines": 1541,
            "inverse_targets": 256410126,
            "exact_equalities": 798,
            "zero_rejections": 796,
            "imprimitive_rejections": 2,
        }

    def test_complete_comparison(self):
        powers.compare_repeated_full(self.labels, self.counts)

    def test_skipped_equalities_fail_despite_complete_coverage(self):
        counts = dict(self.counts, exact_equalities=0, zero_rejections=0, imprimitive_rejections=0)
        with self.assertRaisesRegex(ArithmeticError, "equality counts differ"):
            powers.compare_repeated_full(self.labels, counts)

    def test_missing_pair_fails_despite_correct_counters(self):
        with self.assertRaisesRegex(ArithmeticError, "primitive_lists"):
            powers.compare_repeated_full(self.labels - {(120, 7, 5)}, self.counts)

    def test_missing_middle_interval_fails_before_native_execution(self):
        plan = list(powers.jobs(False,"repeated"))
        plan.remove(("repeated",[120,5,7,16,32]))
        options = SimpleNamespace(part="repeated",pilot=False,jobs=1,
                                  check_literal_reference=False,check_cube_reference=False)
        with TemporaryDirectory() as work, patch.object(powers,"jobs",return_value=iter(plan)):
            with patch.object(powers,"build",side_effect=AssertionError("incomplete plan reached build")):
                with self.assertRaisesRegex(ArithmeticError,"gap, overlap or invalid endpoint"):
                    powers.main(Path(work),options)

    def test_missing_targets_fail_despite_unchanged_equality_list(self):
        shortened = dict(self.counts, lines=1525, inverse_targets=256410126-88885)
        with self.assertRaisesRegex(ArithmeticError,"repeated-prime work counts differ"):
            powers.compare_repeated_full(self.labels,shortened)


if __name__ == "__main__":
    unittest.main()
