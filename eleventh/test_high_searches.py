"""Regression tests for the high-search entry points and coverage."""

from contextlib import redirect_stdout
from dataclasses import replace
from gzip import compress, decompress
from io import StringIO
from itertools import product
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import high_complements as complements
import reference
import verify as carrier


HERE = Path(__file__).resolve().parent


def run_driver(cwd, script, *arguments):
    return subprocess.run([sys.executable, "-B", script, *arguments],
                          cwd=cwd, capture_output=True, text=True,
                          timeout=120)


class FinalCarrierRowsTest(unittest.TestCase):
    def test_domain_and_native_completions_must_match_required_rosters(self):
        row = "2-25"
        domains = list(product((row,), ("digit", "newton")))
        tiles = list(product((row,), [f"tile-{i:03}-000" for i in range(6)], ("digit", "newton")))
        for roster in (domains, tiles):
            expected = set(roster)
            self.assertEqual(carrier.check_completed(roster, expected, "control"), len(roster))
            for altered in (roster[:-1], [*roster, roster[0]], [*roster[:-1], roster[0]]):
                with self.assertRaisesRegex(ValueError, "incomplete or duplicate completion roster"):
                    carrier.check_completed(altered, expected, "control")

    def test_reference_counts_cannot_change_with_unaltered_totals(self):
        row = "2-25"
        expected = json.loads((carrier.TRANSCRIPTS / "expected.json").read_bytes())
        with TemporaryDirectory() as work:
            fixture = Path(work)
            shutil.copytree(carrier.TRANSCRIPTS / row, fixture / row)
            cell = fixture / row / "tile-000-000"
            records = cell / "counts.tsv.gz"
            lines = decompress(records.read_bytes()).splitlines(keepends=True)
            a, b = [line.split() for line in lines[:2]]
            self.assertNotEqual(a[5:8], b[5:8])
            a[5:8], b[5:8] = b[5:8], a[5:8]
            lines[:2] = [b" ".join(fields) + b"\n" for fields in (a, b)]
            wrong = compress(b"".join(lines), mtime=0)
            records.write_bytes(wrong)
            with patch.object(carrier, "TRANSCRIPTS", fixture), patch.object(
                    carrier, "expected_rows", return_value=expected):
                with self.assertRaisesRegex(ValueError, "stored carrier bank and streams digest"):
                    carrier.audit_row(row)

    def test_incomplete_expectations_fail_before_search(self):
        complete = json.loads((carrier.TRANSCRIPTS / "expected.json").read_bytes())
        missing_row = {key: value for key, value in complete.items() if key != "1-30"}
        cases = (
            (missing_row, (), "missing ['1-30']"),
            ({}, ("--domains", "--native", "--jobs", "2"), "missing ['1-25'"),
        )
        with TemporaryDirectory() as work:
            fixture = Path(work)
            shutil.copy2(HERE / "verify.py", fixture)
            shutil.copytree(HERE / "domain", fixture / "domain")
            transcripts = fixture / "transcripts/carriers"
            transcripts.mkdir(parents=True)
            for rows, args, diagnostic in cases:
                with self.subTest(rows=len(rows), args=args):
                    (transcripts / "expected.json").write_text(json.dumps(rows))
                    result = run_driver(fixture, "verify.py", *args)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(result.stdout, "")
                    self.assertIn("row keys differ from the required carrier rows", result.stderr)
                    self.assertIn(diagnostic, result.stderr)

    def test_stored_audit_rejects_truncated_expected_height(self):
        complete = json.loads((carrier.TRANSCRIPTS / "expected.json").read_bytes())
        complete["2-25"]["height_upper_exponent"] = 201
        with patch.object(carrier, "expected_rows", return_value=complete):
            with self.assertRaisesRegex(ValueError, "2-25 expected.json height exponent"):
                carrier.audit_row("2-25")

    def test_stored_audit_rejects_each_inconsistent_domain_height_field(self):
        row = "2-25"
        original = json.loads((carrier.DATA / row / "domain.json").read_bytes())
        expected = json.loads((carrier.TRANSCRIPTS / "expected.json").read_bytes())
        changes = {
            "height_exponent": 201,
            "height_lower_exclusive": 2**204,
            "height_upper_inclusive": 2**201,
        }
        with TemporaryDirectory() as work:
            data = Path(work)
            (data / row).mkdir()
            with patch.object(carrier, "DATA", data), patch.object(carrier, "expected_rows", return_value=expected):
                for field, value in changes.items():
                    with self.subTest(field=field):
                        (data / row / "domain.json").write_text(json.dumps({**original, field: value}))
                        with self.assertRaisesRegex(ValueError, "2-25 domain.json height interval"):
                            carrier.audit_row(row)

    def test_proved_interval_must_be_nonempty(self):
        empty = replace(carrier.parameters("2-25"), height_bits=201)
        with patch.object(carrier, "parameters", return_value=empty):
            with self.assertRaisesRegex(ValueError, "2-25 empty proved height interval"):
                carrier.proved_height_interval("2-25")


class ReferenceCountingTest(unittest.TestCase):
    def test_counts_nonunit_pivots_even_without_an_equality(self):
        visited = []
        hits = list(reference.root_allocations((2, 3, 5), 2, 12, (1, 1, 1),
                                              99, 100, on_pivot=visited.append))
        self.assertEqual(hits, [])
        self.assertEqual(sorted(visited), [3, 4, 5, 12])

    def test_prefix_is_reported_as_restricted(self):
        with redirect_stdout(StringIO()) as output:
            reference.search_row(1, 33, [2, 149])
        self.assertIn("0 radicals and 0 nonunit pivot visits", output.getvalue())
        self.assertIn("restricted to prefix [2, 149]", output.getvalue())


class PrimeProductPilotTest(unittest.TestCase):
    def test_incomplete_or_wrong_schedule_fails_before_compilation(self):
        rows = complements.CASES
        incomplete = {key: value for key, value in rows.items() if key != (2, 27)}
        wrong_selection = {**rows, (2, 27): replace(rows[2, 27], selection="all")}
        for schedule, diagnostic in ((incomplete, "missing [(2, 27)]"),
                                     (wrong_selection, "differs from the required prime-product selection")):
            with self.subTest(diagnostic=diagnostic), patch.object(complements, "CASES", schedule):
                # The public driver exits while checking the roster, before creating work files.
                with patch.object(sys, "argv", ["high_complements.py", "--all", "--work", "unused"]):
                    with patch("sys.stderr", new_callable=StringIO) as errors:
                        with self.assertRaises(SystemExit) as stopped:
                            complements.main()
                    self.assertEqual(stopped.exception.code, 2)
                    self.assertIn(diagnostic, errors.getvalue())

    def test_complete_replay_requires_actual_rows_and_visit_total(self):
        reports = [{"row": [case.loss, case.k], "selection": case.selection,
                    "pairs": case.pairs, "pilot": False} for case in complements.CASES.values()]
        expected = {"complete": True, "rows": 8, "pairs": 127_141_640_439, "pilot": False}
        self.assertEqual(complements.complete_coverage(reports, False), expected)
        with self.assertRaisesRegex(ValueError, "missing completed prime-product rows"):
            complements.complete_coverage(reports[:-1], False)
        with self.assertRaisesRegex(ValueError, "duplicate completed prime-product row"):
            complements.complete_coverage([*reports, reports[0]], False)
        with self.assertRaisesRegex(ValueError, "different selection or replay mode"):
            wrong_selection = {**reports[0], "selection": "nonunit"}
            complements.complete_coverage([wrong_selection, *reports[1:]], False)
        with self.assertRaisesRegex(ValueError, "expected 127,141,640,439"):
            less_work = {**reports[0], "pairs": reports[0]["pairs"] - 1}
            complements.complete_coverage([less_work, *reports[1:]], False)

    def test_pilot_from_sibling_directory(self):
        with TemporaryDirectory() as work:
            root = Path(work)
            (root / "paper").mkdir()
            (root / "supplement").mkdir()
            (root / "supplement/eleventh").symlink_to(HERE, target_is_directory=True)
            result = run_driver(root / "paper", "../supplement/eleventh/high_complements.py",
                                "--row", "1", "33", "--pilot", "--jobs", "2",
                                "--work", str(root / "product-pilot"))
            self.assertEqual(result.returncode, 0, result.stderr)
            checked = json.loads((root / "product-pilot/1-33/pilot/result.json").read_bytes())
            self.assertTrue(checked["pilot"])
            self.assertEqual(checked["row"], [1, 33])
            self.assertEqual(checked["supports"], 5)
            self.assertEqual(checked["pairs"], 1_038_492)
            self.assertEqual(checked["witnesses"], [])


if __name__ == "__main__":
    unittest.main()
