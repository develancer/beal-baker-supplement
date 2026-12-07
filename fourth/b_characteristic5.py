"""Verify the 864b1 Frobenius criterion in characteristic 5."""

import json


def trace(a, b):
    return 5 - sum((y*y - x*x*x - a*x - b) % 5 == 0
                   for x in range(5) for y in range(5))


def main():
    target = trace(-24, 48)
    nodal = sorted({6 % 11, -6 % 11})
    assert target == 2 and target % 11 not in nodal
    expected = {-6: [[0, 2, 3], *[[u, 2, 1] for u in range(1, 5)]], 2: [[0, 3, 3]]}
    pairs = {}
    for twist in expected:
        rows = []
        for u in range(5):
            for v in range(5):
                denominator = (u**4 + v**3) % 5
                if denominator and (trace(3*twist**2*v, -2*twist**3*u*u) - target) % 11 == 0:
                    rows.append([u, v, 1728 * v**3 * pow(denominator, -1, 5) % 5])
        assert rows == expected[twist]
        pairs[twist] = rows
    print(json.dumps({"target_trace": target, "good_pairs_by_twist": pairs, "nodal_residues": nodal},
                     sort_keys=True))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this checker with Python assertions enabled.")
    main()
