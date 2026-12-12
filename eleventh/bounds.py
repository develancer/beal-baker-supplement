"""Check the (5,11,3) endpoints and match the Lean and native carrier domains.

For both score functions use the rational value of M**165 for the
two summand exponents. The paper derives the score and its slope.
"""
from ast import literal_eval
from functools import lru_cache
from fractions import Fraction as Q
from itertools import combinations
import json
from math import ceil, factorial, floor, isqrt, prod
from pathlib import Path
import re
from runpy import run_path

S = Q(103, 165)
GRID = 2**96
PLACEMENTS = ((3, 11), (3, 5), (5, 11))
PRIMES = tuple(p for p in range(2, 152) if all(p % q for q in range(2, isqrt(p) + 1)))
P = [prod(PRIMES[:k]) for k in range(len(PRIMES) + 1)]


def log_between_one_and_two(x):
    v = (x - 1) / (x + 1)
    square = v * v
    power = v
    partial = Q(0)
    for j in range(40):
        partial += power / (2*j + 1)
        power *= square
    return 2*partial, 2*(partial + power / (81 * (1-square)))


LOG2 = log_between_one_and_two(Q(2))


@lru_cache(maxsize=None)
def logs(x):
    """Enclose log(x) via range reduction and the atanh series."""
    x = Q(x)
    assert x > 0
    if x < 1:
        lower, upper = logs(1/x)
        return -upper, -lower
    n = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 2**n:
        n -= 1
    lower, upper = log_between_one_and_two(x / 2**n)
    lower = lower + n*LOG2[0]
    upper = upper + n*LOG2[1]
    return Q(floor(lower * GRID), GRID), Q(ceil(upper * GRID), GRID)


def coefficient(pair):
    i, j = pair
    return Q(j, i+j)**(165//i) * Q(i, i+j)**(165//j)


def height_fails(k, d, h, coef):
    """Evaluate the decreasing height score at h with an upper enclosure."""
    lo, hi = logs(h)
    mlo, mhi = (v/165 for v in logs(coef / d**165))
    ylo, yhi = S*lo+mlo, S*hi+mhi
    if (1-S)*ylo <= k*S:
        return False
    return logs(Q(6,5*factorial(k)))[1] + mhi - (1-S)*lo + k*logs(yhi)[1] < 0


def radical_fails(k, d, r, coef):
    """Evaluate the decreasing radical score at r >= P[k]."""
    lo, hi = logs(r)
    assert r >= P[k] and 62*lo > 103*k
    return (103*logs(Q(6,5*factorial(k)))[1] + logs(coef)[1]
            + 103*k*logs(hi)[1] - 62*lo - 165*logs(d)[0]) < 0


def check_rows(rows, last_radicals):
    coefs = [coefficient(pair) for pair in PLACEMENTS]
    max_loss = {25:3, 26:3, 27:2, 28:2, 29:2, 30:1, 31:1, 32:1, 33:1}
    expected = {(d, k) for k, top in max_loss.items() for d in range(1, top+1)}
    assert rows.keys() == expected
    # Each endpoint controls all smaller support sizes since y^k/k!
    # increases in k up to K when the log-radical bound y is at least K.
    for bits, limit in ((176, 21), (184, 22)):
        assert S * bits * LOG2[0] - 30 * LOG2[1] / 165 >= limit
        assert height_fails(limit, 1, 2**bits, Q(1, 2**30))
    for k in (23, 24):
        assert all(height_fails(k, 1, 2**201, c) for c in coefs)
    for k, top in max_loss.items():
        assert all(radical_fails(k, top+1, P[k], c) for c in coefs), ("multiplicity", k)
    for (d,k), (bits,b,r) in rows.items():
        for c in coefs:
            if radical_fails(k, d, P[k], c):
                continue
            assert height_fails(k,d,2**bits,c), ("height",d,k,c)
            assert height_fails(k,d,(b+1)**11,c), ("pivot",d,k,c)
            if k != 33:
                assert radical_fails(k,d,r+1,c), ("radical",d,k,c)
    cap = rows[1,33][2]
    # If a prime >=151 occurs, the other 32 cost at least P[32].
    assert all(radical_fails(33,1,P[32]*151,c) for c in coefs)
    assert PRIMES[34:36] == (149, 151)
    radicals = [P[35] // (p*q) for p, q in combinations(PRIMES[:35], 2)]
    possible = {r for r in radicals if r <= cap}
    assert len(possible) == 5 and possible == last_radicals
    next_radical = min(r for r in radicals if r > cap)
    assert all(radical_fails(33,1,next_radical,c) for c in coefs)


def source_data(path):
    source = path.read_text(encoding="utf-8")

    def literal(name, pattern):
        values = re.findall(rf"^(?:private )?def {name} [^\n]+ := {pattern}",
                            source, re.MULTILINE)
        if len(values) != 1:
            raise ValueError(f"Expected one literal definition for {name} in Lean.")
        return values[0]

    cap = literal("lastRadicalCap", r"(\d+)$")
    rows = {}
    for name in ("carrierRows", "productOnlyRows"):
        block = literal(name, r"\[([^\[\]]+)\]").replace("lastRadicalCap", cap)
        for value in re.findall(r"⟨([^⟩]+)⟩", block):
            d, k, height, pivot, radical = map(int, value.split(","))
            assert (d, k) not in rows
            rows[d, k] = height, pivot, radical
        carriers = {(1, k) for k in range(25, 31)} | {(2, k) for k in range(25, 30)}
        if name == "carrierRows":
            assert rows.keys() == carriers
    last = literal("lastRadicals", r"\{([^}]+)\}")
    return rows, {int(r) for r in last.split(",")}


def check_prime_cutoffs(source):
    """Compare Lean's certified pairs with the independent Python derivation."""
    pattern = r"^def primeCutoffs : List \(ℕ × ℕ\) := (\[[^\]]+\])"
    table, = re.findall(pattern, source.read_text(encoding="utf-8"), re.MULTILINE)
    script = source.parents[1] / "reduction/inputs/bounds/cutoffs.py"
    rows = run_path(str(script))["cutoff_rows"]()
    generated = [(r["max_prime"], r["next_prime"]) for r in rows]
    if list(range(23, 33)) != [r["k"] for r in rows] or literal_eval(table) != generated:
        raise ValueError("The Lean prime cutoff pairs differ from the rational Python calculation.")


def check_search_scopes(rows, radicals, source):
    """Match the Lean caps to the search parameters and stored domain descriptions."""
    import high_complements
    import high_coprime
    from domain import forward, inputs

    proof = source.read_text(encoding="utf-8")
    coverage = proof.partition("namespace CarrierCoverage\n")[2]
    coverage = coverage.partition("\nend CarrierCoverage")[0]
    pattern = r"^def bank : Finset ℕ := \(Finset\.Icc (\d+) (\d+)\)\.filter Nat\.Prime$"
    bank = re.findall(pattern, coverage, re.MULTILINE)
    if bank != [("7", str(high_coprime.CUTOFF))]:
        raise ValueError("The Lean coprime carrier prime interval differs from the native bank.")

    def caps(row):
        return row.height_bits, row.b_cap, row.radical_cap

    carrier = set(high_coprime.ROWS)
    noncoprime_carrier = {(d, k) for d, k in carrier if d == 1 or k <= 26}
    assert len(rows) == 16 and len(carrier) == 11 and len(noncoprime_carrier) == 8
    labels = {tuple(map(int, label.split("-"))) for label in inputs.ROWS}
    assert carrier <= rows.keys() and noncoprime_carrier == labels
    assert high_complements.CASES.keys() == rows.keys() - noncoprime_carrier

    saved_coprime = high_coprime.comparison()
    for (d, k), (bits, b, r) in rows.items():
        label = f"{d}-{k}"
        upper = 2**bits
        if (d, k) in carrier:
            assert caps(high_coprime.parameters(d, k)) == (bits, b, r), label
            actual = saved_coprime[label]["domain"]
            keys = ("D", "k", "height_exponent", "b_cap_inclusive", "radical_cap_inclusive",
                    "gcd_b_30", "divisor_prime_cap")
            assert tuple(actual[key] for key in keys) == (d, k, bits, b, r, 1, high_coprime.CUTOFF), label
        if (d, k) in noncoprime_carrier:
            assert caps(inputs.parameters(label)) == (bits, b, r), label
            actual = json.loads((inputs.ELEVENTH / "inputs/carriers" / label / "domain.json").read_bytes())
            expected = {
                "D": d, "k": k, "height_exponent": bits,
                "height_lower_exclusive": 2**201, "height_upper_inclusive": upper,
                "b_inclusive": min(b, forward.root(upper, 11)),
                "radical_inclusive": r,
                "prime_inclusive": r // P[k-1],
                "product_inclusive": min(d*r, forward.root(2**(103*bits-30), 165)),
                "q": forward.root(upper, 15),
            }
            for key, value in expected.items():
                assert actual[key] == value, (label, key)
        if (d, k) in high_complements.CASES:
            case = high_complements.CASES[d, k]
            assert case.selection == ("nonunit" if (d, k) in carrier else "all"), label
            assert (case.loss, case.k, case.b_cap) == (d, k, b), label
            if case.ratio is None:
                supports = high_complements.verify_bounds(case)
                assert {r for _, r in supports} == radicals and max(radicals) == r, label
            else:
                assert floor(case.ratio * P[k]) == r, label
    return int(bank[0][1])


def lower_carrier_scope(source):
    """Read the bounds in Lean's lower carrier predicate and bank."""
    proof = source.read_text(encoding="utf-8")
    (bank,) = re.findall(
        r"^def lowerBank : Finset ℕ := \(Finset\.Icc 7 (\d+)\)\.filter Nat\.Prime$",
        proof, re.MULTILINE,
    )
    (predicate,) = re.findall(r"^def LowerCarrierPivot\b.*?:=([^\n]*\n(?: +[^\n]*\n)+)",
                              proof, re.MULTILINE)
    ((bits, support),) = re.findall(
        r"CarrierPlacementFits\s+(\d+)\s+b\s+\(leastPrimeComplement\s+(\d+)\s+b\)",
        predicate,
    )
    return int(bank), int(bits), int(support)


if __name__ == "__main__":
    from carrier_domains import check_carrier_domains

    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    source = Path(__file__).resolve().parents[1] / "formal/BakerBeal.lean"
    rows, radicals = source_data(source)
    check_rows(rows, radicals)
    check_prime_cutoffs(source)
    high_cutoff = check_search_scopes(rows, radicals, source)
    check_carrier_domains(rows, high_cutoff, *lower_carrier_scope(source))
    print("Checked 10 prime cutoff pairs, 16 high endpoint rows, five final radicals, and 27 high search domains.")
