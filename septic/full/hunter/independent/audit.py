"""Enumerate the two terminal coefficients in the opposite order and use a trace determinant."""
import argparse
import gzip
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import census
from native_cache import compile_executable, data_digest, file_sha256, write_atomic


def check_sieve_report(report):
    rows = report.splitlines()
    expected = [f'{p} Frobenius labels {p**6 if p < 17 else 2*p**5} complete trace-mask rows {4*p**5}'
                for p in census.SIEVE_PRIMES]
    if rows != expected:
        raise ValueError("incomplete independent Frobenius sieve checks")


def write_config(work, banks, data):
    groups = {table['id']: i for i, table in enumerate(data['local_tables'])}
    jobs = {job['id']: i for i, job in enumerate(data['jobs'])}
    lines = ['T360CHECK1', str(len(groups))]

    def line(*values):
        lines.append(' '.join(map(str, values)))

    for table in data['local_tables']:
        line(table['id'], table['modulus'], len(table['rows']))
        for row in table['rows']:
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
    line(len(census.SIEVE_PRIMES))
    for prime in census.SIEVE_PRIMES:
        line(prime, json.dumps(str(banks / f'prime-{prime}-masks.bin'), ensure_ascii=False))
    path = work / '.native' / ('reverse-config-' + data_digest([str(banks), file_sha256(census.PARAMETERS)]))
    write_atomic(path, ('\n'.join(lines) + '\n').encode())
    return path


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('pilot', 'full'))
    parser.add_argument('work', type=Path)
    parser.add_argument('--prefix', type=Path)
    parser.add_argument('--jobs', type=int, default=4)
    args = parser.parse_args()
    assert args.jobs > 0
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    with gzip.open(census.PARAMETERS, 'rt') as stream:
        data = json.load(stream)
    census.check_contexts(data)
    binary = compile_executable(work, 'audit', [HERE / name for name in (
        'audit.cpp', 'check_field.hpp', 'check_square.hpp', 'check_universal.hpp')],
        args.prefix, ['-std=c++20', '-O3'], ['-lgmpxx', '-lgmp'])
    subprocess.run([sys.executable, '-IB', str(HERE / 'symbolic.py')], check=True)
    binaries = census.compile_binaries(work, args.prefix)
    banks = census.sieve_banks(work, args.jobs, binaries)
    sieve = compile_executable(work, 'frobenius-sieve', [HERE / 'sieve.cpp', HERE / 'check_field.hpp'],
                               args.prefix, ['-std=c++17', '-O3', '-fopenmp'])
    report = subprocess.check_output([str(sieve), str(banks), str(args.jobs)], text=True)
    check_sieve_report(report)
    print(report, end='', flush=True)
    config = write_config(work, banks, data)
    census.traverse(data, args.mode, census.BLOCK_SIZE, args.jobs, work, binary, config,
                    algorithm="independent-reverse-order", banks=banks)
    if args.mode == 'full':
        assert (work / 'audit-full-roster.txt').read_bytes() == gzip.decompress(
            (HERE.parent / 'reference-roster.txt.gz').read_bytes())


if __name__ == '__main__':
    main()
