"""Regenerate the entire Hunter square-discriminant roster, with resumable norm blocks."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import gzip
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import queue
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Lock
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from native_cache import compile_executable, cache_stage, data_digest, file_sha256, write_atomic

PARAMETERS = HERE / "parameters.json.gz"
SIEVE_PRIMES = (11, 13, 17, 19, 23)
BLOCK_SIZE = 96
CONTEXT_COUNT = 30
EXPECTED_TOTALS = {"pilot": (60, 879_220, 3), "full": (346_350, 630_020_061_913, 52_966)}
# The two independently run kernels agreed on all rows, in the order
# context, first norm, last norm, candidate pairs, square discriminants.
REFERENCE_BLOCK_COUNTS = {
    "pilot": "499ab82a4191205c2de4e33fd44ab1c5df0d9cfdf54d3d2717ef6927957c957c",
    "full": "92d754e372dbe0561ba3ae35a956f70e309309fb44eb4508cb4e3c4d4693b46a",
}
REFERENCE_ROSTERS = {
    "pilot": "6262dab61161db34e2e2c82108242dc5afdc1893067e423a50fc0cca3ef583bc",
    "full": "e149d83a71531b3369f6cb62dbdac0681dc54369c62887a613877f623631e6df",
}
# Portable byte tables, independently checked by the Frobenius reconstruction.
REFERENCE_SIEVE_BANKS = "d8b3d319da7172dc9053a8f98f3d222378a15ab0beb47d32ecf9e794e826591c"


def compile_binaries(work, prefix):
    binaries = {}
    for stem in ('sieve11_13', 'sieve17_19_23', 'hunter'):
        sources = [HERE/(stem+'.cpp')]
        libraries = []
        if stem == 'hunter':
            sources.append(HERE/'square.hpp')
            libraries = ['-lflint', '-lgmpxx', '-lgmp']
        binaries[stem] = compile_executable(work, stem, sources, prefix,
                                            ['-std=c++17', '-O3', '-fopenmp'], libraries)
    return binaries


def sieve_banks(work, jobs, binaries):
    # Both native bank generators support at most six workers.
    sieve_workers = min(jobs, 6)
    programs = {p: binaries['sieve11_13' if p < 17 else 'sieve17_19_23'] for p in SIEVE_PRIMES}
    sizes = {}
    for prime in SIEVE_PRIMES:
        kind = 'depressed' if prime < 17 else 'normalized'
        sizes[f'prime-{prime}-{kind}.bin'] = prime**6 if prime < 17 else 2 * prime**5
        sizes[f'prime-{prime}-masks.bin'] = (16 if prime < 17 else 32) * prime**5
    binding = {"primes": list(SIEVE_PRIMES),
               "generators": {str(path): file_sha256(path) for path in set(programs.values())}}

    def generate(directory):
        for p, program in programs.items():
            subprocess.run([str(program), '--prime', str(p), '--out-dir', str(directory),
                            '--workers', str(sieve_workers)], check=True)
        for name, size in sizes.items():
            if (directory / name).stat().st_size != size:
                raise ValueError(f'wrong sieve-bank size for {name}')

    banks = cache_stage(work, "sieve-banks", binding, list(sizes), generate)
    record = json.loads((banks / "binding.json").read_bytes())
    if data_digest(record["files"]) != REFERENCE_SIEVE_BANKS:
        raise ValueError("sieve-bank content differs from the independent Frobenius reconstruction")
    return banks


def write_config(work, banks, data):
    groups = {item['id']: i for i, item in enumerate(data['local_tables'])}
    jobs = {item['id']: i for i, item in enumerate(data['jobs'])}
    path = work / '.native' / ('primary-config-' + data_digest([str(banks), file_sha256(PARAMETERS)]))
    stream = StringIO()

    def line(*values):
        print(*values, file=stream)

    def bank(p):
        return json.dumps(str(banks / f'prime-{p}-masks.bin'), ensure_ascii=False)

    line('T360', 1)
    line(bank(11), bank(13))
    line(0, bank(17), bank(19), bank(23))
    line(len(groups))
    for group in data['local_tables']:
        line(group['id'], group['modulus'], len(group['rows']))
        for row in group['rows']:
            line(*row)
    line(len(jobs))
    for job in data['jobs']:
        line(job['id'], *job['divisors'], len(job['groups']), *(groups[g] for g in job['groups']),
             len(job['trace_coefficient_values']), *job['trace_coefficient_values'])
    line(len(data['contexts']))
    for context in data['contexts']:
        line(context['id'], jobs[context['job_id']], context['tau'], *context['Q'], context['Nmax'],
             *context['evaluation_bounds'], 0)
        for row in context['bounds']:
            line(*row)
    write_atomic(path, stream.getvalue().encode())
    return path


def norm_blocks(data, mode, size):
    span = min(size, BLOCK_SIZE)
    for i,c in enumerate(data['contexts']):
        if mode=='pilot':
            yield i,1,1
            continue
        for start in range(1, c['Nmax'] + 1, BLOCK_SIZE):
            end = min(start + BLOCK_SIZE - 1, c['Nmax'])
            for first in range(start, end + 1, span):
                yield i, first, min(first + span - 1, end)


def check_contexts(data):
    jobs = data["jobs"]
    contexts = data["contexts"]
    pairs = {(job["id"], tau) for job in jobs for tau in job["trace_coefficient_values"]}
    if len(jobs) != len({job["id"] for job in jobs}):
        raise ValueError("duplicate Hunter job")
    if len(contexts) != CONTEXT_COUNT or len(pairs) != CONTEXT_COUNT or pairs != {
            (context["job_id"], context["tau"]) for context in contexts}:
        raise ValueError("missing or duplicate Hunter context")
    if any(c["Nmax"] < 1 or c["Nmax"] != len(c["bounds"]) for c in contexts):
        raise ValueError("Hunter norm bounds do not match the stored contexts")


def check_partition(contexts, mode, blocks):
    """Check a tiling directly, independently of the scheduler's block size."""
    ranges = [[] for _ in contexts]
    for context, first, last in blocks:
        if not (0 <= context < len(ranges) and 1 <= first <= last):
            raise ValueError(f"invalid norm block {(context, first, last)}")
        ranges[context].append((first, last))
    units = 0
    for context, (entry, intervals) in enumerate(zip(contexts, ranges, strict=True)):
        end = 1 if mode == "pilot" else entry["Nmax"]
        following = 1
        for first, last in sorted(intervals):
            if first != following or last > end:
                raise ValueError(f"context {context:02d}: norm coverage is not an exact partition of 1..{end}")
            units += 2 * (last - first + 1)
            following = last + 1
        if following != end + 1:
            raise ValueError(f"context {context:02d}: norm coverage stops at {following - 1}, expected {end}")
    return units


def encoded_counts(rows):
    return "".join(" ".join(map(str, row)) + "\n" for row in rows).encode("ascii")


def canonical_counts(contexts, mode, counts):
    """Sum smaller norm blocks onto the independent comparison's fixed grid."""
    if mode == "pilot":
        return counts
    totals = {}
    for context, first, last, pairs, hits in counts:
        start = 1 + BLOCK_SIZE * ((first - 1) // BLOCK_SIZE)
        end = min(start + BLOCK_SIZE - 1, contexts[context]['Nmax'])
        if last > end:
            raise ValueError(f"context {context:02d}: norm block crosses the comparison boundary at {end}")
        key = context, start, end
        old_pairs, old_hits = totals.get(key, (0, 0))
        totals[key] = old_pairs + pairs, old_hits + hits
    return [(*key, *total) for key, total in sorted(totals.items())]


def checked_counts(contexts, mode, complete):
    units = check_partition(contexts, mode, complete)
    counts = [(context, first, last, pairs, len(records))
              for (context, first, last), (pairs, records) in sorted(complete.items())]
    totals = units, sum(row[3] for row in counts), sum(row[4] for row in counts)
    if totals != EXPECTED_TOTALS[mode]:
        raise ValueError(f"wrong {mode} totals for signed norm units, candidate pairs and square discriminants: {totals}")
    comparison = encoded_counts(canonical_counts(contexts, mode, counts))
    if sha256(comparison).hexdigest() != REFERENCE_BLOCK_COUNTS[mode]:
        raise ValueError(f"{mode} candidate or hit counts by block differ from the independent comparison")
    return encoded_counts(counts), totals


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=('pilot','full'))
    parser.add_argument('work',type=Path)
    parser.add_argument('--jobs',type=int,default=4)
    parser.add_argument('--prefix',type=Path,help='Optional install prefix for FLINT and GMP')
    parser.add_argument('--block-size',type=int,default=BLOCK_SIZE)
    args=parser.parse_args(); assert __debug__ and args.jobs>0 and args.block_size>0
    work=args.work.resolve(); work.mkdir(exist_ok=True,parents=True)
    with gzip.open(PARAMETERS,'rt') as stream: data=json.load(stream)
    check_contexts(data)
    binaries = compile_binaries(work, args.prefix)
    banks = sieve_banks(work, args.jobs, binaries)
    config = write_config(work, banks, data)
    traverse(data, args.mode, args.block_size, args.jobs, work, binaries['hunter'], config,
             algorithm="primary", banks=banks)


def checkpoint_binding(algorithm, work, binary, config):
    return {
        "version": 1,
        "algorithm": algorithm,
        "executable_sha256": file_sha256(binary),
        "config_sha256": file_sha256(config),
        "parameters_sha256": file_sha256(PARAMETERS),
        "sieve_sha256": {str(p): file_sha256(work / f"prime-{p}-masks.bin") for p in SIEVE_PRIMES},
    }


def checkpoint_header(binding, key, payload):
    return (json.dumps({
        **binding,
        "block": key,
        "output_sha256": sha256(payload).hexdigest(),
    }, sort_keys=True) + "\n").encode("ascii")


def read_native_block(payload, key, context):
    lines = payload.decode("ascii").splitlines()
    footer = lines.pop().split() if lines else []
    if len(footer) != 6 or footer[0] != "#" or tuple(map(int, footer[1:4])) != key:
        raise ValueError(f"{key}: missing or mismatched native block footer")
    pairs, hits = map(int, footer[4:])
    if not 0 <= hits == len(lines) <= pairs:
        raise ValueError(f"{key}: inconsistent native block counts")
    seen = set()
    for record in lines:
        fields = record.split()
        if (len(fields) != 8 or fields[0] != context["job_id"]
                or int(fields[1]) != context["tau"]
                or not key[1] <= abs(int(fields[-1])) <= key[2]):
            raise ValueError(f"{key}: square-discriminant record outside the block")
        row = tuple(map(int, fields))
        if row in seen:
            raise ValueError(f"{key}: duplicate square-discriminant record")
        seen.add(row)
    return pairs, lines


def read_checkpoint(path, binding, key, context):
    with path.open("rb") as stream:
        header, payload = stream.readline(), stream.read()
    if header != checkpoint_header(binding, key, payload):
        raise ValueError(
            f"{path}: unbound or incompatible checkpoint for {binding['algorithm']} "
            "with the current executable and inputs. Use a fresh work directory."
        )
    return read_native_block(payload, key, context)


def previous_config_binding(work, banks, config, binding):
    """Allow the earlier checkpoint layout when only the mask paths moved."""
    name = 'config' if binding['algorithm'] == 'primary' else 'audit-config'
    old = work / name
    if not old.is_file():
        return None
    previous = old.read_bytes()
    old_layout = config.read_bytes()
    for prime in SIEVE_PRIMES:
        mask = f'prime-{prime}-masks.bin'
        current = json.dumps(str(banks / mask), ensure_ascii=False).encode()
        legacy = json.dumps(str(work / mask), ensure_ascii=False).encode()
        old_layout = old_layout.replace(current, legacy)
    if old_layout == previous:
        return {**binding, 'config_sha256': sha256(previous).hexdigest()}
    return None


def traverse(data, mode, block_size, jobs, work, binary, config, *, algorithm, banks, directory=None):
    blocks = list(norm_blocks(data, mode, block_size))
    domains = data["contexts"]
    units = check_partition(domains, mode, blocks)
    if units != EXPECTED_TOTALS[mode][0]:
        raise ValueError(f"unexpected number of signed norm units: {units}")
    prefix = "" if algorithm == "primary" else "audit-"
    binding = checkpoint_binding(algorithm, banks, binary, config)
    previous_directory = work / f"{prefix}{mode}-blocks"
    previous_binding = None
    if directory is None:
        span = 1 if mode == "pilot" else min(block_size, BLOCK_SIZE)
        if previous_directory.is_dir():
            previous_binding = previous_config_binding(work, banks, config, binding)
        directory = previous_directory / data_digest([binding, span])
        directory.mkdir(parents=True, exist_ok=True)
    pending = queue.Queue()
    complete = {}

    def filename(key):
        return "%02d-%05d-%05d.txt" % key

    def adopt(key, path, context):
        if previous_binding is None:
            return None
        old = previous_directory / path.name
        if not old.is_file():
            return None
        with old.open("rb") as stream:
            header, payload = stream.readline(), stream.read()
        if header != checkpoint_header(previous_binding, key, payload):
            return None
        result = read_native_block(payload, key, context)
        write_atomic(path, checkpoint_header(binding, key, payload) + payload)
        return result

    unexpected = {p.name for p in directory.glob("*.txt")} - {filename(k) for k in blocks}
    if unexpected:
        raise ValueError(f"unexpected checkpoint outside the norm partition: {min(unexpected)}")
    for key in blocks:
        path = directory / filename(key)
        context = domains[key[0]]
        if path.exists():
            complete[key] = read_checkpoint(path, binding, key, context)
        elif (previous := adopt(key, path, context)) is not None:
            complete[key] = previous
        else:
            pending.put(key)
    reused = len(complete)
    print(f"{algorithm} {mode} checkpoints: {reused} validated, {pending.qsize()} to compute", flush=True)
    start = time.monotonic()
    complete_lock = Lock()

    def worker():
        with subprocess.Popen([str(binary), str(config)], stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE, text=True) as child:
            try:
                assert child.stdout.readline().strip() == "ready"
                while True:
                    try:
                        key = pending.get_nowait()
                    except queue.Empty:
                        break
                    with TemporaryDirectory(prefix=".block-", dir=directory) as tmp:
                        raw = Path(tmp) / "native.txt"
                        request = " ".join(map(str, key)) + " " + json.dumps(str(raw), ensure_ascii=False)
                        child.stdin.write(request + "\n")
                        child.stdin.flush()
                        response = tuple(map(int, child.stdout.readline().split()))
                        assert len(response) == 5 and response[:3] == key, (key, response)
                        payload = raw.read_bytes()
                        pairs, records = read_native_block(payload, key, data["contexts"][key[0]])
                        assert response[3:] == (pairs, len(records)), (key, response)
                        checked = Path(tmp) / "checkpoint.txt"
                        checked.write_bytes(checkpoint_header(binding, key, payload) + payload)
                        checked.replace(directory / filename(key))
                    with complete_lock:
                        complete[key] = pairs, records
                        computed = len(complete) - reused
                        if computed % 100 == 0:
                            print("Blocks computed", computed, "of", len(blocks) - reused,
                                  "elapsed", round(time.monotonic() - start), flush=True)
                child.stdin.close()
                assert child.wait() == 0
            except BaseException:
                child.kill()
                raise

    workers = min(jobs, pending.qsize())
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        list(pool.map(lambda _: worker(), range(workers)))
    count_text, (units, pairs, hits) = checked_counts(domains, mode, complete)
    rows = [line for _, records in complete.values() for line in records]
    rows.sort(key=lambda row: tuple(map(int, row.split())))
    roster = "".join(row + "\n" for row in rows).encode("ascii")
    if sha256(roster).hexdigest() != REFERENCE_ROSTERS[mode]:
        raise ValueError(f"{mode} coefficient roster differs from the independent comparison")
    write_atomic(work / f"{prefix}{mode}-roster.txt", roster)
    write_atomic(work / f"{prefix}{mode}-block-counts.txt", count_text)
    print(f"{algorithm} {mode} checkpoints: {len(complete) - reused} computed, {reused} reused")
    print("context/norm/sign units", units, "candidate pairs", pairs, "square discriminants", hits)

if __name__=='__main__': main()
