#!/usr/bin/env python3
"""Verify the finite group computations for the two oriented Fano quotients."""

from collections import Counter
from itertools import combinations, permutations
from math import factorial


POINTS = tuple(range(7))
IDENTITY = POINTS
SQUARES = {1, 2, 4}
NONSQUARES = set(POINTS) - SQUARES - {0}


def compose(left, right):
    return tuple(left[i] for i in right)


def cycle(entries):
    result = list(POINTS)
    for a, b in zip(entries, entries[1:] + entries[:1], strict=True):
        result[a] = b
    return tuple(result)


def orbit(mapping, point):
    points = {point}
    image = mapping[point]
    while image not in points:
        points.add(image)
        image = mapping[image]
    return points


def even(p):
    return sum(a > b for a, b in combinations(p, 2)) % 2 == 0


def translated_lines(seed):
    return frozenset(frozenset((a + b) % 7 for a in seed) for b in POINTS)


def transport(lines, mapping):
    return frozenset(frozenset(mapping[a] for a in line) for line in lines)


def check():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")

    over_zero = cycle((0, 1, 2, 3, 4))
    over_one = cycle((4, 5, 6))
    over_infinity_inverse = compose(over_zero, over_one)
    assert len(orbit(over_zero, 0)) == 5
    assert len(orbit(over_one, 4)) == 3
    assert len(orbit(over_infinity_inverse, 0)) == 7
    group = {IDENTITY}
    queue = [IDENTITY]
    for p in queue:
        for g in (over_zero, over_one):
            candidate = compose(g, p)
            if candidate not in group:
                group.add(candidate)
                queue.append(candidate)
    assert len(group) == factorial(7) // 2 and all(even(p) for p in group)

    first, second = translated_lines(SQUARES), translated_lines(NONSQUARES)
    assert first != second
    for design in (first, second):
        assert len(design) == 7 and all(len(line) == 3 for line in design)
        assert all(sum(set(pair) <= line for line in design) == 1
                   for pair in combinations(POINTS, 2))
    stabilizer = [p for p in permutations(POINTS) if transport(first, p) == first]
    assert len(stabilizer) == 168 and all(even(p) for p in stabilizer)
    assert len(group) // len(stabilizer) == 15
    orientations = [{transport(design, p) for p in group} for design in (first, second)]
    assert [len(planes) for planes in orientations] == [15, 15]
    assert orientations[0].isdisjoint(orientations[1])
    line_counts = {frozenset(line): 3 for line in combinations(POINTS, 3)}
    for planes, opposite in (orientations, orientations[::-1]):
        assert Counter(line for plane in planes for line in plane) == line_counts
        assert all(sum(plane.isdisjoint(other) for other in opposite) == 8 for plane in planes)

    checked = set()
    for multiplier in SQUARES | NONSQUARES:
        for translation in POINTS:
            affine = tuple((multiplier * x + translation) % 7 for x in POINTS)
            expected = (first, second) if multiplier in SQUARES else (second, first)
            assert (transport(first, affine), transport(second, affine)) == expected
            checked.add(affine)
    assert len(checked) == 42

    # In Q(zeta_7) impose zeta^7 = 1 first. The resulting coefficients
    # give -6 + zeta + ... + zeta^6, which is -7.
    coeff = [0] + [1 if a in SQUARES else -1 for a in POINTS[1:]]
    square = [sum(coeff[a] * coeff[(b - a) % 7] for a in POINTS) for b in POINTS]
    assert square == [-6, 1, 1, 1, 1, 1, 1]

    print("Branch monodromy A7, both plane orbits, all 42 affine maps and delta^2 = -7 checked.")
    print("Each orientation has three incidences per line and eight compatible partners per plane.")


if __name__ == "__main__":
    check()
