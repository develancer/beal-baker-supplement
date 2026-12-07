"""Regression controls for the eleven high coprime domains."""

from dataclasses import replace
import unittest
from unittest.mock import patch

import high_coprime as replay


class CoverageTest(unittest.TestCase):
    def test_minimum_base_cap_omits_certified_placements(self):
        bounds = replay.certified_bounds(1, 25)
        self.assertEqual([row.b_cap for row in bounds], [542741, 503073, 555185])
        selected = replay.parameters(1, 25)
        self.assertEqual(selected.b_cap, 555185)
        shortened = replace(selected, b_cap=min(row.b_cap for row in bounds))
        with self.assertRaisesRegex(ValueError, "1-25 fifth base cap 503073 is below 542741"):
            replay.check_applied_bounds(shortened)

    def test_shorter_height_and_radical_caps_fail(self):
        row = replay.parameters(2, 25)
        replay.check_applied_bounds(row)
        for shortened, error in (
            (replace(row, height_bits=row.height_bits-1), "height cap omits"),
            (replace(row, radical_cap=row.radical_cap-1), "radical cap omits"),
        ):
            with self.subTest(error=error), self.assertRaisesRegex(ValueError, error):
                replay.check_applied_bounds(shortened)

    def test_reference_requires_eleven_rows_and_full_count(self):
        rows = replay.comparison()
        del rows["2-29"]
        with patch.object(replay, "read", return_value=rows):
            with self.assertRaisesRegex(ValueError, "expected all eleven"):
                replay.comparison()
        rows = replay.comparison()
        rows["1-25"]["domain"]["carrier_labels"] -= 1
        with patch.object(replay, "read", return_value=rows):
            with self.assertRaisesRegex(ValueError, "incorrect total"):
                replay.comparison()


if __name__ == "__main__":
    unittest.main()
