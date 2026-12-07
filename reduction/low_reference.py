"""Independent job geometry and arithmetic comparison for two low-height families."""

from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from itertools import combinations
import json
from math import isqrt
import subprocess


def root(n, k):
    left, right = 0, 1
    while right**k <= n:
        left, right = right, 2 * right
    while right - left > 1:
        midpoint = (left + right) // 2
        if midpoint**k <= n:
            left = midpoint
        else:
            right = midpoint
    return left


@cache
def limits(height):
    primes = set(range(5, height + 1))
    for divisor in range(2, isqrt(height) + 1):
        primes.difference_update(range(divisor**2, height + 1, divisor))
    return {p: root(2**height, p) for p in sorted(primes)}


@cache
def layout(height, family):
    caps = limits(height)
    if family == "odd":
        groups = defaultdict(list)
        for r, p, q in combinations(caps, 3):
            groups[r].append((p, q, 2, caps[q] + 1))
        return {("least", 5, 0, height, r, cases[0][0]): tuple(cases) for r, cases in groups.items()}
    if family != "fourth":
        raise ValueError(f"unknown low reference family {family}")
    # Split each prime's pivot bank at the global chunk boundaries, then
    # reassemble the fragments by chunk. The scheduler walks the chunks first.
    groups = defaultdict(list)
    for p in caps:
        offset = 0
        for q in caps:
            if q <= p:
                continue
            width = caps[q] - 1
            used = 0
            while used < width:
                chunk, remainder = divmod(offset + used, 2048)
                next_used = min(width, used + 2048 - remainder)
                groups[p, chunk].append((p, q, used + 2, next_used + 2))
                used = next_used
            offset += width
    return {("pairs", 5, 0, height, p, chunk * 2048,
             chunk * 2048 + sum(end - begin for _, _, begin, end in cases)): tuple(cases)
            for (p, chunk), cases in groups.items()}


def compute(executable, height, family, workers):
    geometry = layout(height, family)
    results = {job: ([], set()) for job in geometry}

    def run(item):
        job, p, q, begin, end = item
        mark = job[4] if family == "odd" else 4
        counts, hits = json.loads(subprocess.check_output(
            [executable, *map(str, (height, mark, p, q, begin, end))]))
        return job, [p, q, *counts], hits

    cases = ((job, *case) for job, rows in geometry.items() for case in rows)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for job, row, hits in pool.map(run, cases):
            counts, triples = results[job]
            counts.append(row)
            triples.update(map(tuple, hits))
    return {job: (counts, sorted(map(list, hits))) for job, (counts, hits) in results.items()}
