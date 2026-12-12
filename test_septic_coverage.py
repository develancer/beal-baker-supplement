"""Exercise septic stage coverage and byte restoration from the compact bank."""

import gzip
import hashlib
import json
from pathlib import Path
import runpy
import tarfile
import tempfile
import unittest
from unittest.mock import patch


SEPTIC = Path(__file__).resolve().parent / 'septic/full'


class SepticCoverage(unittest.TestCase):
    def test_compact_bank_restores_exact_gzip_bytes_and_aliases(self):
        reader = runpy.run_path(str(SEPTIC / 'pure/replay.py'))
        original = gzip.compress(b'certificate', mtime=0)
        size = reader['GZIP_HEADER_SIZE']
        header = original[:4] + (1).to_bytes(4, 'little') + original[8:size]
        alternate = header + original[size:]
        paths = ['pilot/certificate.json.gz', 'pilot-checker/certificate.json.gz']
        files = {'source.gz': original, **dict.fromkeys(paths, alternate)}
        members = {name: (len(data), hashlib.sha256(data).hexdigest()) for name, data in files.items()}
        with tempfile.TemporaryDirectory() as work:
            bank = Path(work).resolve()
            (bank/'source.gz').write_bytes(original)
            (bank/'gzip-headers.json').write_text(json.dumps([['source.gz', header.hex(), paths]]))
            reader['restore_gzip_members'](bank, members)
            self.assertEqual((bank/'source.gz').read_bytes(), original)
            self.assertTrue((bank/paths[0]).samefile(bank/paths[1]))
            self.assertEqual((bank/paths[0]).read_bytes(), alternate)
            self.assertFalse((bank/'gzip-headers.json').exists())

    def test_compact_bank_rejects_bad_header_or_destination(self):
        reader = runpy.run_path(str(SEPTIC / 'pure/replay.py'))
        original = gzip.compress(b'certificate', mtime=0)
        header = original[:reader['GZIP_HEADER_SIZE']].hex()
        members = dict.fromkeys(('source.gz', 'target.gz'), (len(original), 'unused'))
        for selected, paths, error in (
            ('00', ['target.gz'], 'invalid gzip header'),
            (header, ['target.gz', 'target.gz'], 'duplicate gzip destination'),
            (header, ['../extra.gz'], 'invalid gzip destination'),
            (header, ['source.gz'], 'invalid gzip source'),
        ):
            with self.subTest(paths=paths, error=error), tempfile.TemporaryDirectory() as work:
                bank = Path(work).resolve()
                (bank/'source.gz').write_bytes(original)
                (bank/'gzip-headers.json').write_text(json.dumps([['source.gz', selected, paths]]))
                with self.assertRaisesRegex(ValueError, error):
                    reader['restore_gzip_members'](bank, members)
                self.assertEqual((bank/'source.gz').read_bytes(), original)
                self.assertFalse((bank/'target.gz').exists())

    def test_irreducibility_stage_with_the_wrong_arithmetic(self):
        root = SEPTIC / 'irreducibility'
        reader = runpy.run_path(str(root / 'check.py'))
        with tarfile.open(root / 'certificates.tar.xz', 'r:xz') as bank:
            with bank.extractfile('stages.json') as archive_plan:
                stages = json.load(archive_plan)
        required = reader['required_readers']()
        by_name = {stage['name']: stage for stage in stages}
        with tempfile.TemporaryDirectory() as work:
            plan = Path(work) / 'stages.json'
            plan.write_text(json.dumps(stages))
            self.assertEqual(len(reader['checked_stages'](plan, required)), 106)
            substituted = {**by_name['215-check'], 'name': '216-check'}
            plan.write_text(json.dumps([substituted if s['name'] == '216-check' else s for s in stages]))
            with self.assertRaisesRegex(RuntimeError, '216-check.*different command or arithmetic'):
                reader['checked_stages'](plan, required)

    def test_pure_field_upstream_missing_required_calculation(self):
        root = SEPTIC / 'pure'
        reader = runpy.run_path(str(root / 'replay.py'))
        accepted = reader['bound_json']('validation.json', reader['VALIDATION_SHA256'])['upstream_stages']
        check = reader['upstream_contract']
        original, terminal = check(accepted)
        self.assertEqual(len(terminal), 61)
        self.assertIn('276/full-checker', terminal)
        with tempfile.TemporaryDirectory() as work, patch.dict(check.__globals__, {'HERE': Path(work)}):
            plan = Path(work) / 'upstream-plan.json'
            plan.write_text(json.dumps({**original, '276': []}))
            with self.assertRaisesRegex(ValueError, 'missing: 276/full-checker'):
                check(accepted)
            replacement = {**original['276'][0], 'argv': original['275'][0]['argv']}
            plan.write_text(json.dumps({**original, '276': [replacement]}))
            with self.assertRaisesRegex(ValueError, 'command or result binding'):
                check(accepted)


if __name__ == '__main__':
    unittest.main()
