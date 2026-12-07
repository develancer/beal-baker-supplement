"""Reproduce the altered squarefree base-cap regression."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from domain import inputs
import older


class SquarefreeEnvelopeTest(unittest.TestCase):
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
                error = "active squarefree envelope table differs from the checked copy"
                with self.assertRaisesRegex(ValueError, error):
                    older.bounds()
                with self.assertRaisesRegex(ValueError, error):
                    inputs.parameters("1-25")


if __name__ == "__main__":
    unittest.main()
