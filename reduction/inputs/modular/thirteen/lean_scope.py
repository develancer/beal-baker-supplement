#!/usr/bin/env python3
"""Bind the Lean prime-13 row data to the recomputed Section 2 arithmetic."""

import argparse
import ast
import json
from pathlib import Path
import re


ROWS = {
    '13:864a1:2:2': ('row864a1p2', 'a864_pos2'),
    '13:864b1:-6:6': ('row864b1m6', 'b864_neg6'),
    '13:864c1:-6:5': ('row864c1m6', 'c864_neg6'),
    '13:864c1:2:5': ('row864c1p2', 'c864_pos2'),
}


def require(condition, detail):
    if not condition:
        raise ValueError(f'Prime-13 Lean scope mismatch: {detail}')


def load(path):
    return json.loads(path.read_text())


def check_local_rows(lean, details):
    source = lean.split('def Row.raw72 :', 1)[1].split('\n\n', 1)[0]
    totals = {}
    for cases, values in re.findall(r'^  \| (.+) => (\[[\d, ]+\])$', source, re.M):
        for case in re.findall(r'\.(\w+)', cases):
            require(case not in totals, (case, 'duplicate mod-72 row'))
            totals[case] = ast.literal_eval(values)
    require(totals == {
        row: details['masks'][key]['W_mod72'] for key, (_, row) in ROWS.items()
    }, 'powered totals modulo 72')

    labels = {'a864': '864a1', 'b864': '864b1', 'c864': '864c1'}
    source = lean.split('private def rejectedRows :', 1)[1].split('\n\n', 1)[0]
    rows = re.findall(r'\(\.(\w+),\s*(-?\d+),\s*(\d+)\)', source)
    rejected = {(labels[label], int(twist)): int(q) for label, twist, q in rows}
    expected = {}
    for key, prime in details['small_prime_obstructions'].items():
        exponent, label, twist, _ = key.split(':')
        if exponent == '13':
            expected[label, int(twist)] = prime
    require(len(rejected) == len(rows) and rejected == expected, 'small-prime obstructions')
    return len(rejected)


def check(lean, details, support, bounds, survey):
    start = 'namespace BakerBeal.Reduction.Thirteenth'
    end = 'end BakerBeal.Reduction.Thirteenth'
    row_source = lean.split(start, 1)[1].split(end, 1)[0]
    assignments = dict(re.findall(r'^  \| \.(\w+) => (row\w+)$', row_source, re.M))
    require(assignments == {branch: name for name, branch in ROWS.values()}, 'Lean certificate assignments')
    require(support['through'] == 2003, 'prime support cutoff')
    require(survey['through'] == 1009 and survey['phase'] == 'full', 'signed sieve cutoff')
    require({k for k in survey['rows'] if k.startswith('13:')} == ROWS.keys(), 'four rows')
    sizes = dict.fromkeys(('merge rules', 'filter rules', 'allowed support primes', 'tail parameters'), 0)
    sizes['small-prime obstructions'] = check_local_rows(lean, details)
    certificates = dict(re.findall(r'^def (row\w+) : Certificate := \{\n(.*?)^\}', lean, re.M | re.S))
    require(certificates.keys() == {name for name, _ in ROWS.values()}, 'Lean certificate names')
    support_cases = dict(re.findall(r'^  \| \.(\w+) => \[\n(.*?)\]', row_source, re.M | re.S))
    require(support_cases.keys() == {branch for _, branch in ROWS.values()}, 'Lean support rows')
    chart_cases = dict(re.findall(r'^  \| \.(\w+) => ⟨([0-9, ]+)⟩$', row_source, re.M))
    require(chart_cases.keys() == support_cases.keys(), 'Lean chart rows')
    tail_source = lean.split('def Row.tail :', 1)[1].split('\n\ndef ', 1)[0]
    tail_cases = {
        branch: [int(k), int(q), int(alpha)]
        for branch, k, q, alpha in re.findall(
            r'^  \| \.(\w+) => ⟨(\d+), (\d+), (\d+)/1000⟩$', tail_source, re.M)
    }
    require(tail_cases.keys() == support_cases.keys(), 'Lean tail rows')
    for key, (name, branch) in ROWS.items():
        data = certificates[name]
        short_key = key.rsplit(':', 1)[0]
        cap, = re.findall(r'^  cap := (\d+)$', data, re.M)
        cap = int(cap)
        charts = bounds['rows'][short_key]['charts']
        require(tail_cases[branch] == bounds['rows'][short_key]['tail'], (key, 'tail parameters'))
        sizes['tail parameters'] += 1
        require([(a, b) for a, b, _, _, _ in charts] == [(3, 4), (3, 13), (4, 13)], key)
        require([int(v) for v in chart_cases[branch].split(',')] == [h for _, _, h, _, _ in charts], key)
        require(cap == survey['rows'][key]['cap'] == max(b for _, _, _, b, _ in charts), key)
        require(survey['rows'][key]['witnesses'] == [], key)
        require(ast.literal_eval('['+support_cases[branch]+']') ==
                [(q, bits) for q, bits in support['rows'][short_key] if bits], key)
        sizes['allowed support primes'] += sum(bool(bits) for _, bits in support['rows'][short_key])
        allowed = {int(q): values for q, values in details['masks'][key]['allowed_base_residues'].items()}
        merged = re.findall(r'^    ⟨(\d+), (\d+), (\[[^\]]+\])⟩,?$', data, re.M)
        filters = re.findall(r'^    ⟨(\d+), (\d+)⟩,?$', data, re.M)
        seen = set()
        period = 1
        for q, inv, rows in merged:
            q = int(q)
            require(q not in seen and q in allowed and ast.literal_eval(rows) == allowed[q], (key, q))
            require(period * int(inv) % q == 1, (key, q, 'CRT inverse'))
            period *= q
            seen.add(q)
        for q, encoded in filters:
            q = int(q)
            require(q not in seen and q in allowed and int(encoded) == sum(1 << r for r in allowed[q]), (key, q))
            seen.add(q)
        require(72 in seen, key)
        sizes['merge rules'] += len(merged)
        sizes['filter rules'] += len(filters)
    require(sum(2 * (survey['rows'][key]['cap'] - 1) for key in ROWS) == 9671501932, 'row/base count')
    print(json.dumps(sizes, sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('lean', 'details', 'support', 'bounds', 'survey'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    check(args.lean.read_text(), load(args.details), load(args.support), load(args.bounds), load(args.survey))


if __name__ == '__main__':
    main()
