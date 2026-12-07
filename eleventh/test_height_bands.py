"""Exercise the height replay against native positive and negative controls."""

from contextlib import redirect_stdout
from copy import deepcopy
from gzip import compress, decompress
from hashlib import sha256
from io import StringIO
import json
from math import gcd
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import height_bands as bands
import older


class CarrierStreamTest(unittest.TestCase):
    def setUp(self):
        self.divisors = b"4991\t7\t23\t31\n5029\t47\t107\n"
        self.pivots = b"14\n15\n20\n"
        self.rows = [
            f"C {d} {degree} 3 2 6 1 4 0 {sha256(b'').hexdigest()}\n".encode("ascii")
            for d in (4991, 5029) for degree in (3, 5)
        ]
        self.complete = b"".join(self.rows)

    def check_matching(self, raw):
        return bands.check_carrier_stream(raw, raw, self.divisors, self.pivots, "fixture")

    def test_complete_ordered_stream(self):
        self.assertEqual(self.check_matching(self.complete), (4, 12))

    def test_matching_witness_record(self):
        witness = b"W 4991 14 3 0 0 2 3\n"
        with self.assertRaisesRegex(ValueError, "carrier count row coverage"):
            self.check_matching(witness)
        with self.assertRaisesRegex(ValueError, "witness or malformed"):
            self.check_matching(witness + b"".join(self.rows[1:]))

    def test_matching_missing_count_row(self):
        with self.assertRaisesRegex(ValueError, "carrier count row coverage"):
            self.check_matching(self.rows[0] + b"".join(self.rows[2:]))
        with self.assertRaisesRegex(ValueError, "divisor or degree out of order"):
            self.check_matching(self.rows[0] + self.rows[0] + b"".join(self.rows[2:]))

    def test_matching_incorrect_row_fields(self):
        for before, after, diagnostic in (
            (b"C 4991 3 ", b"C 4991 5 ", "divisor or degree out of order"),
            (b"C 4991 3 3 ", b"C 4991 3 2 ", "incorrect pivot count"),
            (b" 1 4 0 ", b" 1 4 1 ", "nonzero witness count"),
        ):
            with self.subTest(diagnostic=diagnostic), self.assertRaisesRegex(ValueError, diagnostic):
                self.check_matching(self.complete.replace(before, after, 1))

    def test_paired_band_schedule_rejects_repeated_engine(self):
        labels = [(name, method) for name in bands.REQUIRED_CARRIER_BANDS
                  for method in ("digit", "newton")]
        self.assertEqual(bands.check_completed(labels, set(labels), "control"), 62)
        shortened = [(name, "digit") for name, _ in labels]
        with self.assertRaisesRegex(ValueError, "incomplete or duplicate completion roster"):
            bands.check_completed(shortened, set(labels), "control")


class StoredHeightEvidenceTest(unittest.TestCase):
    def test_entire_witness_list_must_match(self):
        comparison = older.task(1080) / "comparison.json"
        original = json.loads(comparison.read_bytes())
        older.check_signed_comparison(original, 120, 152)
        target = next(item for item in original["targets"] if item["s"] == 3)
        row = next(item for item in target["rows"] if item["q"] == 11)
        witnesses = row["witnesses"]
        self.assertEqual(len(witnesses), 3)
        for records, error in (([], "complete stored witness list"),
                               (witnesses[:-1], "complete stored witness list"),
                               ([*witnesses, witnesses[0]], "duplicate witness")):
            row["witnesses"] = records
            with self.subTest(records=len(records)), self.assertRaisesRegex(ValueError, error):
                older.check_signed_comparison(original, 120, 152)

    def test_both_empty_lower_streams_fail_even_with_recomputed_digest(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            (root / "input").symlink_to(bands.LOW / "input", target_is_directory=True)
            (root / "full").mkdir()
            for name in ("original.stdout", "alternate.stdout"):
                (root / "full" / name).write_bytes(b"")
            with patch.object(bands, "LOW", root), patch.object(bands, "LOW_STREAM_SHA256", sha256(b"").hexdigest()):
                with self.assertRaisesRegex(ValueError, "carrier count row coverage"):
                    bands.stored_carrier_bands()

    def test_missing_middle_group_fails_even_with_recomputed_digest(self):
        original = bands.MID / "run-v1"
        rows = decompress((original / "counts.tsv.gz").read_bytes()).splitlines(keepends=True)
        shortened = b"".join(line for line in rows if not line.startswith(b"29 "))
        digest = sha256(shortened).hexdigest()
        summary = json.loads((original / "result.json").read_bytes())
        summary["counts_decoded_sha256"] = digest
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            (root / "run-v1").mkdir()
            (root / "run-v1/counts.tsv.gz").write_bytes(compress(shortened, compresslevel=1, mtime=0))
            (root / "run-v1/result.json").write_text(json.dumps(summary))
            with patch.object(bands, "MID", root), patch.object(bands, "MID_STREAM_SHA256", digest):
                with self.assertRaisesRegex(ValueError, "middle archived group coverage"):
                    bands.stored_carrier_bands()


class HeightBandsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build = tempfile.TemporaryDirectory()
        cls.addClassCleanup(build.cleanup)
        cls.work = Path(build.name)
        cls.exe = bands.build_segmented(cls.work)
        cls.full = bands.native_segment(cls.exe, 0, 57, 2, 37, False)

    def test_exact_small_reference(self):
        cap = 2**57
        self.assertLessEqual(36**11, cap)
        self.assertLess(cap, 37**11)
        cubes = {c**3: c for c in range(1, 2**19 + 1)}
        fifth = [(a, a**5) for a in range(2, 2**12) if a**5 <= cap]
        witnesses = []
        for b in range(2, 37):
            y = b**11
            for a, x in fifth:
                for sign, target in enumerate((x + y, x - y, y - x)):
                    if target in cubes:
                        witnesses.append([a, b, cubes[target], sign])
        self.assertEqual(witnesses, [[2187, 27, 354294, 1]])
        self.assertEqual(self.full["witnesses"], witnesses)
        bands.validate_chunk(self.full, 0, 57, 2, 37, False)

    def test_forwarded_lower_endpoint(self):
        native = bands.native_segment
        forwarded = native(self.exe, 56, 57, 2, 37, False)
        self.assertEqual([p["b"] for p in forwarded["pivots"]], list(range(2, 37)))
        self.assertEqual(forwarded["witnesses"], [])
        self.assertIs(forwarded["complete"], True)
        bands.validate_chunk(forwarded, 56, 57, 2, 37, False)

        def incorrect_command(exe, lo, hi, first, last, primitive):
            self.assertEqual(lo, 0)
            return native(exe, 56, hi, first, last, primitive)

        with patch.object(bands, "build_segmented", return_value=self.exe), \
             patch.object(bands, "native_segment", side_effect=incorrect_command), \
             self.assertRaisesRegex(ValueError, "low_bits"):
            bands.low_replay(self.work, 0, 57, 2)

    def test_strict_lower_and_closed_upper_edges(self):
        for lo, hi in ((10, 11), (11, 12)):
            low, cap = 2**lo, 2**hi
            native = bands.native_segment(self.exe, lo, hi, 2, 3, False)
            bands.validate_chunk(native, lo, hi, 2, 3, False)
            counts = [0, 0, 0]
            for a in range(2, 8):
                x, y = a**5, 2**11
                for sign, target in enumerate((x + y, x - y, y - x)):
                    counts[sign] += target > 0 and low < max(x, y, target) <= cap
            self.assertEqual(native["signed_counts"], counts)

    def test_unmatched_scope_and_incomplete_report(self):
        for field, value in (("s", 4), ("q", 13), ("high_bits", 56), ("begin", 3), ("end", 36),
                             ("primitive_only", True), ("upper_minus_one", True), ("complete", False)):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, field):
                bands.validate_chunk(dict(self.full, **{field: value}), 0, 57, 2, 37, False)

    def test_missing_and_wrongly_signed_witnesses(self):
        missing = dict(self.full, witnesses=[], root_equalities=[0, 0, 0])
        with self.assertRaisesRegex(ValueError, "exact witness list"):
            bands.validate_chunk(missing, 0, 57, 2, 37, False)
        wrong = deepcopy(self.full)
        wrong["witnesses"][0][3] = 2
        with self.assertRaisesRegex(ValueError, "signed witness equation"):
            bands.validate_chunk(wrong, 0, 57, 2, 37, False)

    def test_upper_positive_control(self):
        a, b, c = 8 * 3**20, 4 * 3**9, 160 * 3**33
        self.assertEqual(a**5 + c**3, b**11)
        self.assertEqual(gcd(gcd(a, b), c), 78732)
        self.assertTrue(2**176 < b**11 <= 2**184)
        report = bands.native_segment(self.exe, 176, 184, b, b + 1, False)
        self.assertEqual(report["witnesses"], [[a, b, c, 2]])
        bands.validate_chunk(report, 176, 184, b, b + 1, False)
        report = bands.native_segment(self.exe, 176, 184, b, b + 1, True)
        self.assertIs(report["pivots"][0]["source_allowed"], False)
        self.assertEqual(report["witnesses"], [])
        bands.validate_chunk(report, 176, 184, b, b + 1, True)

    def test_primitive_root_stage_cannot_be_skipped(self):
        lo, hi, first, last = 176, 184, 1001, 1002
        genuine = bands.native_segment(self.exe, lo, hi, first, last, True)
        self.assertEqual(genuine["root_brackets"], [4706, 4617, 0])
        bands.validate_chunk(genuine, lo, hi, first, last, True)

        with tempfile.TemporaryDirectory() as work:
            fixture = Path(work)
            source = bands.SEGMENTED.read_text()
            call = "                    exact(a, b, sign, segment);"
            self.assertEqual(source.count(call), 1)
            changed = fixture/"skipped.cpp"
            changed.write_text(source.replace(call, "                    if (!scope.primitive_only) exact(a, b, sign, segment);"))
            with patch.object(bands, "SEGMENTED", changed):
                skipped = bands.build_segmented(fixture)
            output = bands.native_segment(skipped, lo, hi, first, last, True)
            self.assertEqual(output["tail"], genuine["tail"])
            self.assertEqual(output["root_brackets"], [0, 0, 0])
            self.assertEqual(output["witnesses"], [])
            with self.assertRaisesRegex(ValueError, "exact root control"):
                bands.validate_chunk(output, lo, hi, first, last, True)
            with patch.object(bands, "build_segmented", return_value=skipped), \
                 patch.object(bands, "native_segment", wraps=bands.native_segment) as native, \
                 self.assertRaisesRegex(ValueError, "exact root control"):
                bands.low_replay(fixture, lo, hi, 2, primitive=True)
            native.assert_called_once_with(skipped, lo, hi, first, last, True)

    def test_upper_primitive_run_requires_each_bracket_total(self):
        reference = bands.upper_primitive_reference()
        complete = {field: reference[field] for field in
                    ("raw", "raw_pivots", "source_pivots", "signed_counts", "witnesses")}
        complete["root_brackets"] = [582_266_192, 410_284_130, 186_705_456]
        bands.check_upper_primitive_totals(complete, reference)
        for sign in range(3):
            missing = deepcopy(complete)
            missing["root_brackets"][sign] -= 1
            with self.subTest(sign=sign), self.assertRaisesRegex(ValueError, "exact root bracket totals"):
                bands.check_upper_primitive_totals(missing, reference)

    def test_middle_all_gcd_live_root_controls(self):
        controls = ((152, 159, 18001, [1068, 438, 642]),
                    (159, 176, 40013, [12680, 8465, 4278]))
        with tempfile.TemporaryDirectory() as work:
            fixture = Path(work)
            source = bands.SEGMENTED.read_text()
            gate = "if (!allowed) continue;"
            self.assertEqual(source.count(gate), 1)
            changed = fixture/"skipped.cpp"
            changed.write_text(source.replace(gate, "if (!allowed || b == 18001 || b == 40013) continue;"))
            with patch.object(bands, "SEGMENTED", changed):
                skipped = bands.build_segmented(fixture)
            for lo, hi, b, expected in controls:
                with self.subTest(lo=lo, hi=hi):
                    genuine = bands.native_segment(self.exe, lo, hi, b, b + 1, False)
                    self.assertEqual(genuine["root_brackets"], expected)
                    bands.validate_chunk(genuine, lo, hi, b, b + 1, False)
                    output = bands.native_segment(skipped, lo, hi, b, b + 1, False)
                    self.assertEqual(output["signed_counts"], genuine["signed_counts"])
                    self.assertEqual(output["root_brackets"], [0, 0, 0])
                    self.assertEqual(output["witnesses"], [])
                    with patch.object(bands, "build_segmented", return_value=skipped), \
                         patch.object(bands, "native_segment", wraps=bands.native_segment) as native, \
                         self.assertRaisesRegex(ValueError, "exact root control"):
                        bands.low_replay(fixture, lo, hi, 2, checkpoint=fixture/"checkpoints")
                    native.assert_called_once_with(skipped, lo, hi, b, b + 1, False)
            self.assertFalse((fixture/"checkpoints").exists())

    def test_all_gcd_runs_require_each_bracket_total(self):
        for (lo, hi), expected in (
            ((0, 120), [11_257, 7_880, 3_587]),
            ((120, 152), [7_097_567, 5_001_797, 2_272_091]),
            ((152, 159), [22_059_621, 15_540_997, 7_065_333]),
            ((159, 176), [869_487_798, 612_819_767, 278_559_637]),
        ):
            self.assertEqual(bands.ALL_GCD_BRACKET_TOTALS[lo, hi], expected)
            scope = f"all-gcd band ({lo},{hi}]"
            bands.check_bracket_totals({"root_brackets": expected}, expected, scope)
            for sign in range(3):
                missing = expected.copy()
                missing[sign] -= 1
                with self.subTest(lo=lo, hi=hi, sign=sign), \
                     self.assertRaisesRegex(ValueError, "exact root bracket totals"):
                    bands.check_bracket_totals({"root_brackets": missing}, expected, scope)

        # Exercise the aggregate guard with a short complete replay.
        incorrect = self.full["root_brackets"].copy()
        incorrect[0] += 1
        with patch.dict(bands.ALL_GCD_BRACKET_TOTALS, {(0, 57): incorrect}), \
             patch.object(bands, "build_segmented", return_value=self.exe), \
             self.assertRaisesRegex(ValueError, "all-gcd band.*exact root bracket totals"):
            bands.low_replay(self.work, 0, 57, 2)

    def test_pivot_partition_measures_coverage_and_rejects_bad_intervals(self):
        def part(first, last):
            return {"begin": first, "end": last, "pivots": last - first}

        self.assertEqual(bands.check_pivot_partition([part(2, 6), part(6, 11)], 11, "test"), 9)
        for intervals, error in (
            ([part(3, 6), part(6, 11)], "starting at 2"),
            ([part(2, 6), part(7, 11)], "starting at 6"),
            ([part(2, 6), part(5, 11)], "starting at 6"),
            ([part(2, 6), part(6, 6), part(6, 11)], "starting at 6"),
            ([part(2, 6), part(6, 10)], "ends at 10, expected 11"),
            ([part(2, 6), dict(part(6, 11), pivots=4)], "pivot count"),
        ):
            with self.subTest(intervals=intervals), self.assertRaisesRegex(ValueError, error):
                bands.check_pivot_partition(intervals, 11, "test")

    def test_first_two_bands_reject_actual_truncated_schedules(self):
        complete_schedule = bands.pivot_chunks
        for lo, hi, keep, early_end, stop in ((0, 120, 64, 1026, 1923),
                                             (120, 152, 137, 2194, 14444)):
            def short_schedule(stop, size):
                return complete_schedule(stop, size)[:keep]

            output = StringIO()
            with self.subTest(lo=lo, hi=hi), \
                 patch.object(bands, "build_segmented", return_value=self.exe), \
                 patch.object(bands, "pivot_chunks", side_effect=short_schedule), \
                 redirect_stdout(output), \
                 self.assertRaisesRegex(ValueError, f"pivot partition ends at {early_end}, expected {stop}"):
                bands.low_replay(self.work, lo, hi, 2)
            self.assertNotIn("checked pivot labels", output.getvalue())

    def test_resume_rechecks_scope_and_runs_only_missing_ranges(self):
        with tempfile.TemporaryDirectory() as work, patch.object(bands, "build_segmented", return_value=self.exe):
            checkpoint = Path(work)
            cache = checkpoint/"low-0-57-all-gcd"
            with redirect_stdout(StringIO()):
                bands.low_replay(self.work, 0, 57, 2, checkpoint=checkpoint)
            self.assertEqual(len(list(cache.glob("chunk-*.json"))), 3)
            path = cache/"chunk-000018.json"
            path.unlink()
            with patch.object(bands, "native_segment", wraps=bands.native_segment) as native, redirect_stdout(StringIO()):
                bands.low_replay(self.work, 0, 57, 2, checkpoint=checkpoint)
            native.assert_called_once_with(self.exe, 0, 57, 18, 34, False)

            record = json.loads(path.read_bytes())
            record["report"]["low_bits"] = 56
            record["sha256"] = sha256(bands.encoded_json(record["report"])).hexdigest()
            path.write_bytes(bands.encoded_json(record))
            with patch.object(bands, "native_segment") as native, self.assertRaisesRegex(ValueError, "low_bits"):
                bands.low_replay(self.work, 0, 57, 2, checkpoint=checkpoint)
            native.assert_not_called()


if __name__ == "__main__":
    unittest.main()
