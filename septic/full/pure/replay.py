#!/usr/bin/env python3
"""Run the pure-field proof calculations from the extracted input bank."""

import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile
import time

ART = 'artifacts/m2/'
MODEL = ART+'t239-genus3-small-model-v1'
RESOLVENT = ART+'t238-fano-resolvent-model-v1/runs/v1/full-producer/certificate.json'
CHAINS = {
    'rank-at-5': ART+'t309-local5-polar-cup-v1',
    'rank-at-7': ART+'t310-local7-new-image-v1',
    'rank-at-2': ART+'t311-single8-fixed-image-v1',
    'class-arithmetic': ART+'t323-prime29-class-arithmetic-v1',
    'logarithms': ART+'t324-prime29-logarithms-v2',
    'paired-discs': ART+'t327-rational-t-paired-cover-v1',
}
ALL = ['resolvent', 'model', 'class-group', *CHAINS]
HERE = Path(__file__).resolve().parent
BANK_SHA256 = 'f2baa15e15941284218ed887311406fa9383ed4d8eaecc8a563c7c9e68686e1e'
BANK_MARKER = '# Pure-field proof archive root\n'
EXTRA_SHA256 = '98e4f94151473f3277d449c3e8a59ac7c08bd82a9c84870cb6859135c5f0f44f'
COMPACT_SHA256 = '7573a9aa1fdf80b5639bbf6de22c89860dda4dd9f075b9a8a2f8879f3c0afa41'
GZIP_MAGIC = b'\x1f\x8b\x08\x00'
GZIP_HEADER_SIZE = 10
MEMBERS_SHA256 = 'e796fc89a7417dc489768c0beb4d6e7dc4e579cef7a85b295c0c9d64282dc595'
UPSTREAM_PLAN_SHA256 = 'bc7f7315b9d8a168be4bcca030a9fe76d3ddd61fb413239c5a03746700ed3429'
VALIDATION_SHA256 = '5679b6775b9e31ac9ad5d10f2084e789a83aa84a89b6d39ac5c3df4b5637064a'
UPSTREAM_RESULTS_SHA256 = 'f937a624b977a587d662e54e1eb1ae24e1bf7bda546bc29ea254166899986244'
ARCHIVE_MARKER = BANK_SHA256+'\n'+EXTRA_SHA256+'\n'
BANK_PAGES = {'archive-sha256.txt', 'AGENTS.md', 'proof.md', 'fano-bridge.md'}

COUNTS = {'excluded_map_mod29': 1591, 'excluded_affine_mod29': 219,
          'excluded_residual': 34, 'known_point': 5,
          'unresolved_rank': 0, 'unresolved_cutoff': 0}


def need(ok, explanation):
    if not ok:
        raise ValueError(explanation)


def read_json(path):
    return json.loads(path.read_bytes())


def bound_json(name, digest):
    raw = (HERE/name).read_bytes()
    need(hashlib.sha256(raw).hexdigest() == digest, f'{name} differs from the distributed record')
    return json.loads(raw)


def json_bytes(data):
    return json.dumps(data, sort_keys=True, separators=(',', ':')).encode()


def byte_hash(file):
    with file.open('rb') as raw:
        return hashlib.file_digest(raw, 'sha256').hexdigest()


def canonical_hash(file):
    opener = gzip.open if file.suffix == '.gz' else open
    with opener(file, 'rb') as raw:
        return hashlib.file_digest(raw, 'sha256').hexdigest()


def same_stages(actual, required, label):
    actual, required = list(actual), set(required)
    missing, unexpected = required-set(actual), set(actual)-required
    need(not (missing or unexpected or len(actual) != len(required)),
         f'{label} stage inventory differs (missing: {", ".join(sorted(missing)) or "none"}, '
         f'unexpected: {", ".join(sorted(unexpected)) or "none"}, entries: {len(actual)}/{len(required)})')


def upstream_contract(accepted):
    plan = read_json(HERE/'upstream-plan.json')
    same_stages(plan, {str(stage['task']) for stage in accepted}, 'upstream task')
    required = {f'{stage["task"]}/{stage["stage"]}': stage for stage in accepted}
    rows = [(f'{task}/{row["name"]}', row) for task, stages in plan.items() for row in stages]
    same_stages((tag for tag, _ in rows), required, 'upstream')
    need(hashlib.sha256(json_bytes(plan)).hexdigest() == UPSTREAM_PLAN_SHA256,
         'upstream command or result binding differs from the distributed plan')
    extras = bound_json('upstream-results.json', UPSTREAM_RESULTS_SHA256)
    same_stages(extras, {tag for tag, row in rows if not row['exact']}, 'additional upstream result')
    terminal = {}
    for tag, row in rows:
        stage = required[tag]
        need(row['source'] == stage['historical_driver'], f'{tag}: wrong historical driver')
        exact = {item['name']: item['canonical_sha256'] for item in stage.get('verified_payloads', [])}
        if 'canonical_sha256' in stage:
            need(not exact and len(row['exact']) == 1, f'{tag}: ambiguous arithmetic certificate')
            exact = {row['exact'][0]: stage['canonical_sha256']}
        need(set(exact) == set(row['exact']), f'{tag}: missing or unexpected arithmetic certificates')
        terminal[tag] = (exact, extras.get(tag))
    return plan, terminal


def check_upstream_result(tag, canonical, output, stdout, result):
    exact, extra = result
    for name, digest in exact.items():
        need(canonical_hash(output/name) == digest and canonical_hash(canonical/name) == digest,
             f'{tag}: arithmetic certificate does not match the recorded result: {name}')
    if extra is None:
        return
    path = stdout if extra['file'] == 'stdout' else output/extra['file']
    if 'sha256' in extra:
        matches = canonical_hash(path) == extra['sha256']
    else:
        values = read_json(path)
        fields = extra['fields']
        matches = (isinstance(values, dict) and fields.keys() <= values.keys()
                   and json_bytes({key: values[key] for key in fields}) == json_bytes(fields))
    need(matches, f'{tag}: terminal arithmetic result differs: {extra["file"]}')


def prepare(source, name):
    child = Path(source).expanduser() if os.sep in source else Path(shutil.which(source) or source)
    if not child.is_file():
        raise FileNotFoundError(f'{name} executable not available: {source}')
    return str(child.absolute())


def bank_inventory():
    compressed = (HERE/'bank-members.json.gz').read_bytes()
    need(hashlib.sha256(compressed).hexdigest() == MEMBERS_SHA256,
         'bank member inventory digest does not match the distributed proof input')
    inventory = json.loads(gzip.decompress(compressed))
    need(inventory['archives'] == {'archive.tar.zst': BANK_SHA256,
                                    'archive-extra.tar.zst': EXTRA_SHA256},
         'bank member inventory is for different archives')
    return inventory


def verify_bank(bank):
    # The original inventory also binds the files restored by the compact archive.
    # Compare complete gzip bytes before passing any paths to Sage or GP.
    inventory = bank_inventory()
    members = inventory['members']
    directories = set(inventory['empty_directories'])
    for member in members:
        directories.update(str(parent) for parent in Path(member).parents)

    def unreadable(error):
        raise error

    need(bank.is_dir() and not bank.is_symlink(), f'bank directory unavailable: {bank}')
    for root, dirs, files in os.walk(bank, onerror=unreadable):
        root = Path(root)
        for dirname in dirs:
            path = root/dirname
            name = path.relative_to(bank).as_posix()
            need(name in directories and not path.is_symlink(),
                 f'unexpected or unsafe bank directory: {name}')
        for filename in files:
            path = root/filename
            name = path.relative_to(bank).as_posix()
            info = path.lstat()
            need(stat.S_ISREG(info.st_mode), f'unsafe bank member: {name}')
            if name in BANK_PAGES:
                continue
            need(name in members, f'unexpected bank member: {name}')
            size, digest = members.pop(name)
            need(info.st_size == size and byte_hash(path) == digest,
                 f'bank member differs from the archives: {name}')
    need(not members, f'missing bank member: {next(iter(members), "")}')
    for name in inventory['empty_directories']:
        need((bank/name).is_dir(), f'missing bank directory: {name}')
    marker = bank/'archive-sha256.txt'
    if marker.is_file():
        need(marker.read_bytes() == ARCHIVE_MARKER.encode(),
             'bank archive marker does not match the distributed proof input')


def bank_pages():
    proof = (HERE/'proof.md').read_bytes()
    for reader_path, archive_path in read_json(HERE/'proof/sources.json').items():
        proof = proof.replace(f']({reader_path}'.encode(), f']({archive_path}'.encode())
    proof = proof.replace(b'](../fano-bridge.md)', b'](fano-bridge.md)')
    return {'archive-sha256.txt': ARCHIVE_MARKER.encode(),
            'AGENTS.md': BANK_MARKER.encode(), 'proof.md': proof,
            'fano-bridge.md': (HERE.parent/'fano-bridge.md').read_bytes()}


def outdated_bank_pages(bank):
    for name, content in bank_pages().items():
        path = bank/name
        if not path.is_file() or path.read_bytes() != content:
            yield name, content


def install_bank_pages(bank):
    with tempfile.TemporaryDirectory(prefix='bank-pages-', dir=bank.parent) as temporary:
        for name, content in outdated_bank_pages(bank):
            # Replace the directory entry even if an old page was a hardlink.
            fresh = Path(temporary)/name
            fresh.write_bytes(content)
            fresh.replace(bank/name)


def print_bank_refresh(bank):
    stale = [name for name, _ in outdated_bank_pages(bank)]
    if not stale:
        return
    command = [sys.executable, '-B', str(HERE/'replay.py'), '--extract-only', '--work', str(bank.parent)]
    if bank.name != 'bank':
        command.extend(['--bank', str(bank)])
    print(f'Extracted reader pages differ from this supplement ({", ".join(stale)}).', flush=True)
    print(f'Refresh them with {shlex.join(command)}', flush=True)


def restore_gzip_members(bank, members):
    recipe = bank/'gzip-headers.json'
    rows = read_json(recipe)
    names_written = [name for _, _, names in rows for name in names]
    destinations = set(names_written)
    need(len(destinations) == len(names_written), 'duplicate gzip destination')
    for source_name, header_hex, names in rows:
        source = bank/source_name
        header = bytes.fromhex(header_hex)
        need(len(header) == GZIP_HEADER_SIZE and header.startswith(GZIP_MAGIC),
             f'invalid gzip header for {names}')
        need(source_name in members and source_name not in destinations and source.resolve() == source
             and stat.S_ISREG(source.lstat().st_mode),
             f'invalid gzip source: {source_name}')
        need(names, f'missing gzip destinations for {source_name}')
        expected_size = members[source_name][0]
        for name in names:
            path = bank/name
            need(name in members and members[name][0] == expected_size
                 and path.resolve() == path and not path.exists(),
                 f'invalid gzip destination: {name}')
        target = bank/names[0]
        with source.open('rb') as raw:
            old_header = raw.read(GZIP_HEADER_SIZE)
            need(len(old_header) == GZIP_HEADER_SIZE and old_header.startswith(GZIP_MAGIC)
                 and source.stat().st_size == expected_size,
                 f'wrong gzip source size or header: {source_name}')
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as out:
                out.write(header)
                shutil.copyfileobj(raw, out)
        for name in names[1:]:
            alias = bank/name
            alias.parent.mkdir(parents=True, exist_ok=True)
            os.link(target, alias)
    recipe.unlink()


def unpack(archives, bank):
    for archive in archives:
        subprocess.run(['tar', '--zstd', '-xf', archive, '-C', bank], check=True, timeout=1800)


def extract_bank(archive, work):
    root = work.resolve()
    root.mkdir(parents=True, exist_ok=True)
    bank = root/'bank'
    if bank.exists() or bank.is_symlink():
        verify_bank(bank)
        install_bank_pages(bank)
        return bank
    archive = archive.resolve()
    digest = byte_hash(archive)
    need(digest in (COMPACT_SHA256, BANK_SHA256),
         'archive digest differs from the distributed bank. Check that the Git LFS data are present.')

    with tempfile.TemporaryDirectory(prefix='bank-partial-', dir=root) as temporary:
        partial = Path(temporary)/'bank'
        partial.mkdir()
        if digest == COMPACT_SHA256:
            unpack((archive,), partial)
            restore_gzip_members(partial, bank_inventory()['members'])
        else:
            extra = archive.with_name('archive-extra.tar.zst')
            need(byte_hash(extra) == EXTRA_SHA256,
                 'additional archive digest does not match the distributed proof input')
            unpack((archive, extra), partial)
            for name, binding in read_json(HERE/'bank-aliases.json').items():
                source = partial/binding['source']
                need(canonical_hash(source) == binding['canonical_sha256'], 'archive candidate alias differs')
                alias = partial/name
                alias.parent.mkdir(parents=True, exist_ok=True)
                os.link(source, alias)
        verify_bank(partial)
        install_bank_pages(partial)
        partial.rename(bank)
    return bank


class Replay:
    def __init__(self, bank, work, sage, gp):
        self.bank = bank.resolve()
        self.work = work.resolve()
        need((self.bank/'AGENTS.md').is_file(), 'Use --archive to prepare the standalone archive root')
        self.work.mkdir(parents=True, exist_ok=True)
        self.sage_path = sage
        self.gp_path = gp
        self.env = os.environ.copy()
        self.env['DOT_SAGE'] = str(self.work/'sage-state')
        self.env['PYTHONDONTWRITEBYTECODE'] = '1'

    @property
    def sage(self):
        return prepare(self.sage_path, 'SageMath Python')

    @property
    def gp(self):
        return prepare(self.gp_path, 'PARI/GP')

    def run(self, name, command, seconds, verify=None):
        if command[1:3] == ['-I', '-B']:
            args = command[3:]
            if Path(args[0]) == HERE/'archived-ledger.py':
                args = ['--ledger', *args]
            command = [*command[:3], HERE/'portable-reader.py', *args]
        logs = self.work/'logs'
        logs.mkdir(exist_ok=True)
        meta = logs/(name+'.json')
        record = {'argv': [str(x) for x in command], 'cwd': str(self.bank),
                  'time_limit_seconds': seconds, 'start_utc_epoch': time.time()}
        with meta.open('x') as out:
            json.dump(record, out, sort_keys=True)
            out.write('\n')
        print(f'{name} started', flush=True)
        start = time.monotonic()
        stdout_path = logs/(name+'.stdout')
        with stdout_path.open('xb') as stdout, (logs/(name+'.stderr')).open('xb') as stderr:
            result = subprocess.run(command, cwd=self.bank, env=self.env, stdout=stdout, stderr=stderr,
                                    stdin=subprocess.DEVNULL, check=False, timeout=seconds)
        record.update(returncode=result.returncode, elapsed_seconds=time.monotonic()-start)
        meta.write_text(json.dumps(record, sort_keys=True)+'\n')
        need(result.returncode == 0, f'{name} failed. Read {logs / (name+".stderr")}')
        if verify is not None:
            verify(stdout_path)
        print(f'{name} passed', flush=True)

    def resolvent(self, accepted):
        def verify(stdout):
            expected = {key: value for key, value in accepted.items() if key not in ('receipt', 'guard_seconds')}
            need(read_json(stdout) == expected, 'Fano resolvent result differs from the recorded verification')

        self.run('resolvent', [self.sage, '-I', '-B', HERE/'verify-resolvent.py', self.bank/RESOLVENT], 600, verify)

    def model(self):
        output = self.work/'model'
        package = self.bank/MODEL
        self.run('model', [self.sage, '-I', '-B', package/'checker-shared-denominator.py', '--input',
                           package/'accepted-inputs.json', '--producer', package/'runs/v6/export-result/certificate.json',
                           '--output', output], 3600)
        original = package/'runs/v8/checker-result/certificate.json'
        need(canonical_hash(output/'certificate.json') == canonical_hash(original), 'model certificate changed')

    def class_group(self):
        self.run('class-group', [self.gp, '-q', '-f', '-s', '1073741824', HERE/'class-group.gp'], 2400)
        output = (self.work/'logs/class-group.stdout').read_text()
        need('class group is trivial (bnfcertify flag 1)' in output, 'missing unconditional class group result')

    def chain(self, name):
        package = self.bank/CHAINS[name]
        baseline = package/'runs'
        if (baseline/'v1').is_dir():
            baseline = baseline/'v1'
        fresh = self.work/name
        full = None
        for stage in ('pilot', 'pilot-checker', 'full', 'full-checker'):
            original = baseline/stage/'output'
            args = read_json(original/'environment.json')['argv']
            command = [sys.executable if 'checker' in stage else self.sage, '-I', '-B']
            for i, s in enumerate(args):
                f = self.bank/s
                if i == 0:
                    need(f.is_file() and f.suffix=='.py', f'bad calculation entry point {s}')
                if f.is_relative_to(baseline):
                    command.append(fresh/f.relative_to(baseline))
                else:
                    command.append(s)
            if name == 'paired-discs' and 'checker' in stage:
                command.insert(3, HERE/'archived-ledger.py')
            self.run(name+'-'+stage, command, 3600)
            certificates = list(original.glob('certificate.json*'))
            need(len(certificates) == 1, f'unknown certificate path: {original}')
            frozen = certificates[0]
            output = fresh/stage/'output'/frozen.name
            need(canonical_hash(output) == canonical_hash(frozen), f'{name}/{stage}: changed mathematical certificate')
            full = output.parent
        if name == 'rank-at-2':
            result = read_json(full/'result.json')
            need(len(result['summaries']) == 2 and result['passed'] and
                 all(r['full_selmer_bounds'] == [4,4] and r['necessary_members'] == [0,1656]
                     for r in result['summaries']), 'an entire Selmer endpoint was not checked')
        if name == 'paired-discs':
            result = read_json(full/'verification.json')
            need(result['complete_FP327'] and result['paired_balls'] == 3698 and result['known_pairs'] == 10,
                 'incomplete paired-disc check')
            need(result['counts'] == [COUNTS, COUNTS], 'an unexpected disc count remains')


    def upstream(self, task, rows, terminal, completed):
        if task == '265':
            rows = sorted(rows, key=lambda row: row['name'] == 'aggregate-checker')
        for row in rows:
            canonical = self.bank/row['output']
            output = self.work/'upstream'/row['output']
            stage = f'{task}/{row["name"]}'
            tag = f't{task}-{row["name"]}'

            def verify(stdout):
                check_upstream_result(tag, canonical, output, stdout, terminal[stage])

            if stage == '265/aggregate-checker':
                self.run(tag, [sys.executable, '-I', '-B', HERE/'aggregate-orders.py',
                               '--fresh', self.work/'upstream'], 300, verify)
                completed.append(stage)
                continue
            # Some old checkers obtain their native pilot relative to the output path.
            if output.name == 'output' and canonical.parent.name == 'full-checker':
                for sibling in ('pilot', 'pilot-checker'):
                    stored = canonical.parent.parent/sibling
                    linked = output.parent.parent/sibling
                    if stored.is_dir() and not linked.exists():
                        linked.parent.mkdir(parents=True, exist_ok=True)
                        linked.symlink_to(stored, target_is_directory=True)
            argv = [str(output) if a == row['output'] else a for a in row['argv']]
            engine = self.sage if row['engine']=='sage' else sys.executable
            if task == '247':
                engine = self.sage
                argv.insert(0,str(HERE/'fast-t247.py'))
            if task in ('298', '299', '301'):
                argv.insert(0,str(HERE/'archived-ledger.py'))
            self.run(tag, [engine, '-I', '-B', *argv], max(120, row['timeout']), verify)
            completed.append(stage)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    source = p.add_mutually_exclusive_group()
    source.add_argument('--archive', type=Path, help='extract and reuse this input bank (default: bank.tar.zst)')
    source.add_argument('--bank', type=Path, help='reuse a bank prepared by --extract-only')
    p.add_argument('--work', type=Path, required=True, help='fresh replay directory for the chosen stages')
    p.add_argument('--sage-python', default=str(HERE.parents[2] / 'sage-python.sh'),
                   help='Python with SageMath and gmpy2 2.3.0 (default: discover installed SageMath)')
    p.add_argument('--gp', default='gp')
    p.add_argument('--stage', choices=ALL, action='append', help='restrict replay to named stages')
    try:
        accepted = bound_json('validation.json', VALIDATION_SHA256)
    except (OSError, ValueError) as exc:
        p.error(str(exc))
    expected_tasks = sorted({str(stage['task']) for stage in accepted['upstream_stages']}, key=int)
    p.add_argument('--upstream', choices=['all', *expected_tasks], action='append',
                   help='run an earlier independent numerical checker by numbered proof package')
    p.add_argument('--complete', action='store_true', help='run all upstream checkers and all main calculations')
    p.add_argument('--extract-only', action='store_true', help='check and extract the archives without running SageMath or GP')
    args = p.parse_args()
    if args.complete and (args.stage or args.upstream):
        p.error('--complete requires no individual stage options')
    if args.extract_only and (args.complete or args.stage or args.upstream):
        p.error('--extract-only only prepares or refreshes the bank')
    tasks = expected_tasks if args.complete or 'all' in (args.upstream or []) else args.upstream or []
    main_stages = ALL if args.complete or not (args.stage or tasks) else args.stage or []
    try:
        if not args.extract_only:
            plan, terminal = upstream_contract(accepted['upstream_stages'])
            required_main = {'resolvent', *(stage['stage'] for stage in accepted['main_stages'])}
            same_stages(ALL, required_main, 'main')
        if args.bank:
            bank = args.bank.resolve()
            verify_bank(bank)
        else:
            bank = extract_bank(args.archive or HERE/'bank.tar.zst', args.work)
        need(not args.work.resolve().is_relative_to(bank), 'place --work outside the input bank')
        if args.bank:
            if args.extract_only:
                install_bank_pages(bank)
            else:
                print_bank_refresh(bank)
    except (OSError, ValueError) as exc:
        p.error(str(exc))
    if args.extract_only:
        print(f'Proof index: {bank / "proof.md"}')
        return
    replay = Replay(bank, args.work, args.sage_python, args.gp)
    base = {'resolvent': lambda: replay.resolvent(accepted['resolvent']),
            'model': replay.model, 'class-group': replay.class_group}
    failures = []
    completed_upstream, completed_main = [], []
    for task in tasks:
        try:
            replay.upstream(task, plan[task], terminal, completed_upstream)
        except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
            failures.append(('upstream '+task, str(exc)))
    for name in main_stages:
        try:
            if name in base:
                base[name]()
            else:
                replay.chain(name)
            completed_main.append(name)
        except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
            failures.append((name, str(exc)))
    if failures:
        for name, message in failures:
            print(f'{name}: {message}', file=sys.stderr)
        raise SystemExit(1)
    same_stages(completed_upstream, {tag for tag in terminal if tag.split('/')[0] in tasks},
                'completed upstream')
    same_stages(completed_main, required_main if args.complete else main_stages, 'completed main')
    if args.complete:
        print(f'All {len(completed_upstream)} upstream checks and {len(completed_main)} main calculations passed.')


if __name__ == '__main__':
    main()
