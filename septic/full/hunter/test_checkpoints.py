"""Regression controls for Hunter coverage, checkpoint and native build bindings."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import census
from fields import load_roster
from independent.audit import check_sieve_report
from native_cache import cache_stage, compile_executable


ALTERNATE = "independent-reverse-order"


class CheckpointTests(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.work = Path(scratch.name)
        self.directory = self.work / "audit-pilot-blocks"
        self.directory.mkdir()
        self.binary = self.work / "audit"
        self.config = self.work / "audit-config"
        self.parameters = self.work / "parameters.json.gz"
        for path in (self.binary, self.config, self.parameters):
            path.write_bytes(path.name.encode())
        self.masks = {p: self.work / f"prime-{p}-masks.bin" for p in (11, 13, 17, 19, 23)}
        for p, path in self.masks.items():
            path.write_bytes(bytes([p]))
        parameters = patch.object(census, "PARAMETERS", self.parameters)
        parameters.start()
        self.addCleanup(parameters.stop)
        self.contexts = [{"job_id": str(245 + ci), "tau": ci, "Nmax": 1} for ci in (0, 1)]
        self.data = {"contexts": self.contexts}
        totals = patch.dict(census.EXPECTED_TOTALS, {"pilot": (4, 14, 2)})
        counts = b"0 1 1 7 1\n1 1 1 7 1\n"
        reference = patch.dict(census.REFERENCE_BLOCK_COUNTS, {"pilot": sha256(counts).hexdigest()})
        roster = b"245 0 -2 1 -2 1 -2 -1\n246 1 -2 1 -2 1 -2 -1\n"
        comparison = patch.dict(census.REFERENCE_ROSTERS, {"pilot": sha256(roster).hexdigest()})
        for item in (totals, reference, comparison):
            item.start()
            self.addCleanup(item.stop)

    def binding(self, algorithm=ALTERNATE):
        return census.checkpoint_binding(algorithm, self.work, self.binary, self.config)

    def write(self, ci, algorithm=ALTERNATE):
        path = self.directory / f"{ci:02d}-00001-00001.txt"
        key = (ci, 1, 1)
        record = f"{245 + ci} {ci} -2 1 -2 1 -2 -1\n".encode()
        payload = record + f"# {ci} 1 1 7 1\n".encode()
        path.write_bytes(census.checkpoint_header(self.binding(algorithm), key, payload) + payload)
        return path

    def run_without_workers(self):
        result = StringIO()
        with patch.object(census.subprocess, "Popen", side_effect=AssertionError("unexpected worker")):
            with redirect_stdout(result):
                census.traverse(self.data, "pilot", 96, 2, self.work, self.binary, self.config,
                                algorithm=ALTERNATE, banks=self.work, directory=self.directory)
        return result.getvalue()

    def test_primary_block_in_cache_with_valid_independent_neighbor(self):
        self.write(0)
        foreign = self.write(1, algorithm="primary")
        # Both algorithms have identical payload/checkpoint input digests here.
        original = foreign.read_bytes()
        with self.assertRaisesRegex(ValueError, "incompatible checkpoint for independent-reverse-order"):
            self.run_without_workers()
        self.assertEqual(foreign.read_bytes(), original)
        self.assertFalse((self.work / "audit-pilot-roster.txt").exists())

    def test_resume_counts_only_verified_blocks(self):
        self.write(0)
        self.write(1)
        result = self.run_without_workers()
        self.assertIn("independent-reverse-order pilot checkpoints: 0 computed, 2 reused", result)
        expected = b"245 0 -2 1 -2 1 -2 -1\n246 1 -2 1 -2 1 -2 -1\n"
        self.assertEqual((self.work / "audit-pilot-roster.txt").read_bytes(), expected)
        self.assertEqual((self.work / "audit-pilot-block-counts.txt").read_bytes(), b"0 1 1 7 1\n1 1 1 7 1\n")

    def test_rejects_compensating_pair_count_changes_in_valid_checkpoints(self):
        for context, altered_count in ((0, 6), (1, 8)):
            path = self.write(context)
            key = (context, 1, 1)
            payload = path.read_bytes().split(b"\n", 1)[1]
            altered = payload.replace(b" 7 1\n", f" {altered_count} 1\n".encode())
            path.write_bytes(census.checkpoint_header(self.binding(), key, altered) + altered)
        with self.assertRaisesRegex(ValueError, "counts by block"):
            self.run_without_workers()
        self.assertFalse((self.work / "audit-pilot-roster.txt").exists())

    def test_rejects_changed_roster_with_same_counts(self):
        omitted = self.write(0)
        self.write(1)
        key = (0, 1, 1)
        payload = omitted.read_bytes().split(b'\n', 1)[1].replace(b' -2 1 -2 1', b' -3 1 -2 1', 1)
        omitted.write_bytes(census.checkpoint_header(self.binding(), key, payload) + payload)
        with self.assertRaisesRegex(ValueError, 'roster differs from the independent comparison'):
            self.run_without_workers()

    def test_rejects_unexpected_current_checkpoint(self):
        self.write(0)
        self.write(1)
        (self.directory / "00-00001-00002.txt").write_bytes(b"")
        with self.assertRaisesRegex(ValueError, "outside the norm partition"):
            self.run_without_workers()

    def test_adopts_old_layout_only_with_equivalent_config_and_header(self):
        old = self.work / 'audit-config'
        old_bytes = b''.join(f'"{self.masks[p]}"\n'.encode() for p in self.masks)
        old.write_bytes(old_bytes)
        previous = [self.write(ci) for ci in range(2)]
        previous_bytes = [path.read_bytes() for path in previous]
        banks = self.work / 'compiled-banks'
        banks.mkdir()
        for mask in self.masks.values():
            (banks / mask.name).write_bytes(mask.read_bytes())
        config = self.work / 'new-audit-config'
        config.write_bytes(old_bytes.replace(str(self.work).encode(), str(banks).encode()))
        binding = census.checkpoint_binding(ALTERNATE, banks, self.binary, config)
        self.assertEqual(census.previous_config_binding(self.work, banks, config, binding), self.binding())
        with patch.object(census.subprocess, "Popen", side_effect=AssertionError("unexpected worker")):
            with redirect_stdout(StringIO()) as result:
                census.traverse(self.data, "pilot", 96, 2, self.work, self.binary, config,
                                algorithm=ALTERNATE, banks=banks)
        self.assertIn("0 computed, 2 reused", result.getvalue())
        self.assertEqual([path.read_bytes() for path in previous], previous_bytes)
        self.assertEqual(len(list(self.directory.glob('*/*.txt'))), 2)
        old.write_bytes(old_bytes + b"changed coefficients")
        self.assertIsNone(census.previous_config_binding(self.work, banks, config, binding))

    def test_changed_implementation_or_mathematical_inputs_invalidate_checkpoint(self):
        path = self.write(0)
        for entry in (self.binary, self.config, self.parameters, *self.masks.values()):
            with self.subTest(entry=entry.name):
                old = entry.read_bytes()
                try:
                    entry.write_bytes(bytes([old[0] ^ 1]) + old[1:])
                    with self.assertRaisesRegex(ValueError, "current executable and inputs"):
                        census.read_checkpoint(path, self.binding(), (0, 1, 1), self.contexts[0])
                finally:
                    entry.write_bytes(old)

    def test_legacy_and_tampered_payloads_are_rejected(self):
        path = self.write(0)
        header, payload = path.read_bytes().split(b"\n", 1)
        examples = (payload, header + b"\n" + payload.replace(b" 7 1\n", b" 8 1\n"))
        for content in examples:
            with self.subTest(content=content):
                path.write_bytes(content)
                with self.assertRaisesRegex(ValueError, "unbound or incompatible"):
                    census.read_checkpoint(path, self.binding(), (0, 1, 1), self.contexts[0])

    def test_a_valid_checkpoint_cannot_be_reused_for_another_interval(self):
        path = self.write(0)
        for key in ((1, 1, 1), (0, 2, 2), (0, 1, 2)):
            with self.subTest(key=key):
                with self.assertRaisesRegex(ValueError, "unbound or incompatible"):
                    census.read_checkpoint(path, self.binding(), key, self.contexts[key[0]])

    def test_valid_header_does_not_replace_native_footer_and_row_validation(self):
        path = self.write(0)
        key = (0, 1, 1)
        payload = path.read_bytes().split(b"\n", 1)[1]
        for altered, reason in (
            (payload.replace(b"# 0 1 1", b"# 0 1 2"), "mismatched native block footer"),
            (payload.replace(b" 7 1\n", b" 0 1\n"), "inconsistent native block counts"),
            (payload.replace(b" -1\n", b" -2\n"), "record outside the block"),
        ):
            with self.subTest(reason=reason):
                path.write_bytes(census.checkpoint_header(self.binding(), key, altered) + altered)
                with self.assertRaisesRegex(ValueError, reason):
                    census.read_checkpoint(path, self.binding(), key, self.contexts[0])

    def test_rejects_duplicate_native_coefficient_row(self):
        path = self.write(0)
        key = (0, 1, 1)
        row, footer = path.read_bytes().split(b'\n')[1:3]
        payload = b'\n'.join([row, row, footer[:-1] + b'2', b''])
        path.write_bytes(census.checkpoint_header(self.binding(), key, payload) + payload)
        with self.assertRaisesRegex(ValueError, 'duplicate square-discriminant record'):
            census.read_checkpoint(path, self.binding(), key, self.contexts[0])


class PartitionTests(unittest.TestCase):
    contexts = [{'Nmax': 96}, {'Nmax': 27}, {'Nmax': 102}]
    blocks = [(0, 1, 96), (1, 1, 27), (2, 1, 96), (2, 97, 102)]

    def test_checks_exact_scope_and_accepts_reordered_partition(self):
        self.assertEqual(census.check_partition(self.contexts, 'full', reversed(self.blocks)), 450)
        self.assertEqual(census.check_partition(self.contexts, 'pilot', [(0, 1, 1), (1, 1, 1), (2, 1, 1)]), 6)

    def test_rejects_zero_count_tail_omission_in_each_scheduler(self):
        with self.assertRaisesRegex(ValueError, r"context 02.*stops at 96, expected 102"):
            census.check_partition(self.contexts, 'full', self.blocks[:-1])

    def test_rejects_overlap_shift_duplicate_or_extra_context(self):
        for bad in ((2, 96, 102), (2, 98, 102), (2, 97, 103), (2, 1, 96), (3, 97, 102)):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    census.check_partition(self.contexts, 'full', [*self.blocks[:-1], bad])

    def test_smaller_blocks_are_checked_on_canonical_grid(self):
        contexts = [{'Nmax': 102}]
        self.assertEqual(list(census.norm_blocks({'contexts': contexts}, 'full', 47)),
                         [(0, 1, 47), (0, 48, 94), (0, 95, 96), (0, 97, 102)])
        reference = census.encoded_counts([(0, 1, 96, 7, 0), (0, 97, 102, 3, 0)])
        complete = {(0, 1, 47): (2, []), (0, 48, 94): (4, []),
                    (0, 95, 96): (1, []), (0, 97, 102): (3, [])}
        with patch.dict(census.EXPECTED_TOTALS, {'full': (204, 10, 0)}):
            with patch.dict(census.REFERENCE_BLOCK_COUNTS, {'full': sha256(reference).hexdigest()}):
                census.checked_counts(contexts, 'full', complete)
                complete[(0, 95, 96)], complete[(0, 97, 102)] = (2, []), (2, [])
                with self.assertRaisesRegex(ValueError, 'counts by block'):
                    census.checked_counts(contexts, 'full', complete)
        with self.assertRaisesRegex(ValueError, 'crosses the comparison boundary'):
            census.canonical_counts(contexts, 'full', [(0, 95, 97, 1, 0)])


class CacheTests(unittest.TestCase):
    def test_actual_compiler_arguments_prefix_and_source_bytes_bind_the_build(self):
        with TemporaryDirectory() as scratch:
            work = Path(scratch)
            source = work / 'value.cpp'
            source.write_text('#include "example.hpp"\nint main() { return VALUE; }\n')
            for number in (1, 2):
                folder = work / str(number) / 'include'
                folder.mkdir(parents=True)
                (folder / 'example.hpp').write_text(f'#ifndef VALUE\n#define VALUE {number}\n#endif\n')

            def compiled(number):
                return compile_executable(work, 'value', [source], work / str(number), ['-std=c++17'])

            def code(path):
                return subprocess.run([str(path)], check=False).returncode

            compiler = os.environ.get('CXX', 'c++')
            with patch.dict(os.environ, {'CXX': compiler}):
                original = compiled(1)
                self.assertEqual(code(original), 1)
                self.assertEqual(original, compiled(1))
                alternate = compiled(2)
                self.assertNotEqual(alternate, original)
                self.assertEqual(code(alternate), 2)
                with patch.dict(os.environ, {'CXX': compiler + ' -DVALUE=3'}):
                    flagged = compiled(1)
                self.assertNotEqual(flagged, original)
                self.assertEqual(code(flagged), 3)
                stamp = source.stat()
                source.write_text('int main() { return 4; }\n')
                os.utime(source, ns=(stamp.st_atime_ns, stamp.st_mtime_ns))
                edited = compiled(1)
                self.assertNotEqual(edited, original)
                self.assertEqual(code(edited), 4)
                self.assertEqual(code(original), 1)

    def test_declared_generator_change_rebuilds_and_stale_bytes_fail(self):
        with TemporaryDirectory() as scratch:
            work = Path(scratch)
            builds = []

            def produce(root):
                builds.append(root)
                (root / 'bank').write_bytes(b'masks')

            def select(generator):
                return cache_stage(work, 'test-banks', {'generator': generator}, ['bank'], produce)

            original = select('source-1')
            self.assertEqual(select('source-1'), original)
            self.assertEqual(len(builds), 1)
            new = select('source-2')
            self.assertNotEqual(new, original)
            self.assertEqual(len(builds), 2)
            (original / 'bank').write_bytes(b'maskz')
            with self.assertRaisesRegex(ValueError, 'cannot verify cached test-banks'):
                select('source-1')
            self.assertEqual((new / 'bank').read_bytes(), b'masks')


class CertificateTests(unittest.TestCase):
    def test_independent_sieve_must_report_every_prime(self):
        rows = [f'{p} Frobenius labels {p**6 if p < 17 else 2*p**5} complete trace-mask rows {4*p**5}'
                for p in (11, 13, 17, 19, 23)]
        check_sieve_report('\n'.join(rows))
        with self.assertRaisesRegex(ValueError, 'incomplete independent Frobenius'):
            check_sieve_report('\n'.join(rows[:3] + rows[4:]))

    def test_field_roster_rejects_missing_discriminant_occurrence(self):
        import gzip

        original = census.HERE / 'reference-roster.txt.gz'
        self.assertEqual(len(load_roster(original)), 42_059)
        row = b'465 2 16 30 30 30 30 15\n'
        roster = gzip.decompress(original.read_bytes())
        self.assertEqual(roster.splitlines(keepends=True).count(row), 1)
        with TemporaryDirectory() as scratch:
            shortened = Path(scratch) / 'shortened.txt'
            shortened.write_bytes(roster.replace(row, b''))
            with self.assertRaisesRegex(ValueError, 'incomplete or changed full Hunter'):
                load_roster(shortened)


if __name__ == "__main__":
    unittest.main()
