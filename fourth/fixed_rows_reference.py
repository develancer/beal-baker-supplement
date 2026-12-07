"""Independent fixed-assignment and point-count check for p = 11."""

import json
from math import isqrt


def required_rows():
    # FNS Tables 1–3 with (2/11)=-1 and (3/11)=1. Combine the two
    # local cells independently by the Chinese remainder theorem.
    # Table 1 line 1 meets Table 2 line 7, and lines 2 and 6 can meet
    # lines 5 and 7. Line 5 meets lines 1 and 5. The square cells do
    # not meet lines 3 and 4 of Table 2 or line 3 of Table 1.
    # For 54a1 and 96a1, (-2/11)=(-6/11)=1. Lemma 5.2 requires
    # a symplectic choice at 2 in the remaining rows. Section 7.1
    # excludes the CM assignments independently of the trace sieve.
    odd = (-3, -1, 1, 3)
    even = (-6, -2, 2, 6)
    groups = (("54a1", 1, (-3, 1)), ("96a1", 5, (6,)),
              ("864a1", 2, even), ("864b1", 2, odd),
              ("864b1", 6, even), ("864c1", 5, even))
    return sorted([11, label, d, line] for label, line, twists in groups for d in twists)


def character_table(q):
    return [0] + [1 if pow(x, (q - 1) // 2, q) == 1 else -1 for x in range(1, q)]


def target_trace(label, d, q, character):
    # Completing the square gives the first model. A factor of 4
    # in the other Weierstrass models leaves the character unchanged.
    polys = {"54a1": (4, -3, 48, 32), "96a1": (1, 1, -2, 0),
             "864a1": (1, 0, -3, 6), "864b1": (1, 0, -24, 48),
             "864c1": (1, 0, 24, -16)}
    a, b, c, e = polys[label]
    return -sum(character[d * (((a*x + b)*x + c)*x + e) % q] for x in range(q))


def frey_traces(q, character):
    # Use the projective point count expressed as a character sum.
    # Group by u² to count each distinct Frey model once.
    squares = {x*x % q for x in range(q)}
    powers = {pow(x, 11, q) for x in range(1, q)}
    x_cubes = [pow(x, 3, q) for x in range(q)]
    good = set()
    for v, cube in enumerate(x_cubes):
        terms = [(x_cube + 3*v*x) % q for x, x_cube in enumerate(x_cubes)]
        for s in squares:
            if (s*s + cube) % q in powers:
                good.add(-sum(character[(term - 2*s) % q] for term in terms) % 11)
    # The tangent sign of a nonzero nodal fibre is chi(-3).
    return sorted(good | {(q + 1) * character[-3 % q] % 11})


def eleven_checks(rows):
    """Direct point counts on the two good axes and the remaining unit pairs."""
    q = 11
    chi = character_table(q)
    checks = []
    for row in rows:
        _, label, d, _ = row
        trace = target_trace(label, 1, q, chi)
        node_matches = (chi[-3*d % q] * trace - 1) % q == 0
        pairs = []
        for u in range(q):
            for v in range(q):
                c = (u**4 + v**3) % q
                if c:
                    a, b = 3*d*d*v, -2*d**3*u*u
                    frey = -sum(chi[(x**3 + a*x + b) % q] for x in range(q))
                    if (frey - trace) % q == 0:
                        pairs.append([u, v, c])
        assert not node_matches and pairs and all(u and v and c for u, v, c in pairs)
        checks.append({"row": row, "target_trace": trace, "node_matches": node_matches,
                       "good_pairs": pairs})
    return checks


def reference():
    initial = required_rows()
    rows = initial
    auxiliary = []
    for q in range(5, 98):
        if q == 11 or any(q % n == 0 for n in range(2, isqrt(q) + 1)):
            continue
        chi = character_table(q)
        possible = frey_traces(q, chi)
        tested = [target_trace(label, d, q, chi) for _, label, d, _ in rows]
        rejected = [row for row, trace in zip(rows, tested, strict=True) if trace % 11 not in possible]
        auxiliary.append({"prime": q, "frey_traces_mod_11": possible,
                          "target_traces": tested, "discarded": rejected})
        rows = [row for row in rows if row not in rejected]
    return {"initial_rows": initial, "auxiliary": auxiliary, "survivors": rows,
            "characteristic_11": eleven_checks(rows)}


def check_fixed_rows(output):
    actual = json.loads(output)
    expected = reference()
    for key in expected:
        assert actual[key] == expected[key], f"Incomplete or incorrect fixed-assignment data: {key}"


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this checker with Python assertions enabled.")
    print(json.dumps(reference(), sort_keys=True))
