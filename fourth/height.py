"""Reproduce the exact fourth-cubic-eleventh conditional support bounds."""

from fractions import Fraction
from itertools import accumulate, product
from json import dumps, loads
from math import factorial, isqrt, prod
from pathlib import Path
from runpy import run_path


HERE=Path(__file__).resolve().parent
LOG=run_path(str(HERE/"log_interval.py"))["logs"]
TABLES=run_path(str(HERE/"prime_tables.py"))
FIELD=TABLES["Field"]
SHIFTS=((3,4),(3,11),(4,11))
SIGMA=Fraction(89,132)
LAMBDA=1/SIGMA-1


def prime(value):
    return value >= 2 and all(value % div for div in range(2, isqrt(value) + 1))


def patched_masks(cells, curve, row, name, traces, scalar):
    # C7757 excludes 11 in all three bases. FNS dyadic and ternary rows
    # give the exact positions of 2 and 3. Mask bits 1, 2, 4 label u, v, c.
    patch = {2: 1, 3: 0, 11: 0} if curve == 0 else {2: 2, 3: 2, 11: 0}
    assert [q for q, _ in cells] == [q for q in range(2, 2004) if prime(q)]
    for q, old in cells:
        if q in patch:
            continue
        trace, degree = traces[curve, q]
        assert trace == FIELD(q).target(name)
        discriminant = trace * trace - 4 * q
        if discriminant % 11:
            continue
        if degree == 60:
            zero_allowed, classes = scalar[row, q]
            invariants = {entry[0] for entry in classes}
            new = 4 * zero_allowed + int(1728 % q in invariants) + 2 * int(0 in invariants)
        else:
            # At either good CM axis a repeated eigenvalue is scalar on 11-torsion.
            assert degree == 5 or (degree == 0 and discriminant % 121)
            new = old & 4
        assert new & old == new
        if old != new:
            patch[q] = new
    return [(q, patch.get(q, mask)) for q, mask in cells], patch


def prefixes(cells, maximum_count):
    pools = {bit: [q for q, mask in cells if mask & bit] for bit in (3, 4, 7)}
    prime_test = 2003
    while min(map(len, pools.values())) < maximum_count:
        prime_test += 1
        if prime(prime_test):
            for pool in pools.values():
                pool.append(prime_test)
    products = {bit: [1, *accumulate(pool[:maximum_count], lambda x, y: x * y)]
                for bit, pool in pools.items()}
    return products, prime_test


def comparison(products, excluded_count, summands, height_floor, loss_cap):
    i, j = summands
    bias = tuple(a / i + b / j for a, b in zip(LOG(Fraction(j, i + j)),
                                               LOG(Fraction(i, i + j)), strict=True))
    height_log = tuple(height_floor * x for x in LOG(2))
    for k in range(3, excluded_count):
        gamma = LOG(Fraction(6, 5 * factorial(k)))
        stationary = k / LAMBDA
        for r in range(1, k - 1):
            c_product, uv_product = products[4][r], products[3][k - r]
            radical_log = LOG(max(products[7][k], c_product * uv_product))
            c_log, uv_log = LOG(c_product), LOG(uv_product)
            crossing = [bias[z] + SIGMA * max(height_log[z], 11 * c_log[z],
                                             Fraction(12, 7) * uv_log[z]) for z in range(2)]
            lo, hi = [max(radical_log[z], crossing[z], stationary) for z in range(2)]
            lower = gamma[0] + bias[0] / SIGMA - LAMBDA * hi + k * LOG(lo)[0]
            upper = gamma[1] + bias[1] / SIGMA - LAMBDA * lo + k * LOG(hi)[1]
            loss_upper = None
            if lower > 0 and loss_cap is not None:
                # The upper ratio N/R maximizes the unrestricted score on t >= L.
                lo, hi = [max(bound, stationary) for bound in radical_log]
                loss_upper = SIGMA * (gamma[1] - LAMBDA * lo + k * LOG(hi)[1]) + bias[1]
            yield lower, upper, k, r, loss_upper


def full_comparison(products, excluded_count, summands, height_floor, loss_cap):
    results = list(comparison(products, excluded_count, summands, height_floor, loss_cap))
    expected = [(k, r) for k, r in product(range(3, excluded_count), range(1, excluded_count))
                if r + 2 <= k]
    assert [(k, r) for _, _, k, r, _ in results] == expected, (
        f"Incomplete height comparison for {summands} at 2^{height_floor}.")
    return results


def tail(cells, cutoff):
    allowed=[q for q,mask in cells if mask]
    k=cutoff
    log_product=LOG(prod(allowed[:k]))
    q=allowed[k]
    # The least restrictive placement is (4,11).
    m=LOG(Fraction(11,15))[1]/4+LOG(Fraction(4,15))[1]/11
    gamma=LOG(Fraction(6,5*factorial(k)))[1]
    a=LAMBDA-k/log_product[0]
    assert a>0
    assert gamma+m/SIGMA-LAMBDA*log_product[0]+k*LOG(log_product[1])[1]<0
    log_q=LOG(q)
    assert a*log_q[0]>1 and LOG(log_q[1])[1]<a*log_q[0]


def main():
    masks, traces, scalar = TABLES["regenerate"]()
    assert 235791341843 ** 11 > 2 ** 400
    assert Fraction(6, 5) * 448 ** 4 < 2 ** 70
    assert 448 ** 2 < 2 ** 42
    rows = (
        (0, 0, '11:864a1:2', (355, 368, 369), 400, None),
        (1, 1, '11:864b1:-6', (788, 802, 802), 462, 448),
        (2, 3, '11:864c1:2', (535, 537, 537), 462, 7),
    )
    results = {}
    for curve, row, label, caps, floor, loss_cap in rows:
        excluded_count = (46,81,58)[curve]
        tail(masks[label],excluded_count)
        cells, patches = patched_masks(masks[label], curve, row, label.split(':')[1], traces, scalar)
        products, last_prime = prefixes(cells, excluded_count - 1)
        placements = []
        for summands, cap in zip(SHIFTS, caps, strict=True):
            assert all(upper < 0 for _, upper, _, _, _ in
                       full_comparison(products, excluded_count, summands, cap, None))
            assert any(lower > 0 for lower, _, _, _, _ in
                       full_comparison(products, excluded_count, summands, cap - 1, None))
            bounds = full_comparison(products, excluded_count, summands, floor, loss_cap)
            assert all(lower > 0 or upper < 0 for lower, upper, _, _, _ in bounds)
            peak = max(upper for _, upper, _, _, _ in bounds)
            survives = [(k, r, loss) for lower, _, k, r, loss in bounds if lower > 0]
            placement = {'summands': summands, 'strict_height_cap_exponent': cap,
                         'height_floor_exponent': floor, 'checked_counts': len(bounds),
                         'maximum_score_upper_ceiling_millionths': (peak * 10**6).__ceil__(),
                         'surviving_counts': [[k, r] for k, r, _ in survives]}
            if survives:
                loss = max(item[2] for item in survives)
                assert loss < LOG(loss_cap)[0]
                placement['strict_loss_cap'] = loss_cap
                placement['maximum_log_loss_upper_ceiling_millionths'] = (loss * 10**6).__ceil__()
            placements.append(placement)
        results[label] = {'supplemented_through': last_prime, 'removed_masks': patches,
                          'first_excluded_k': excluded_count, 'placements': placements}
        if curve in (0, 2):
            results[label]['ordinary_support'] = [
                (q, mask) for q, mask in masks[label] if q >= 5 and q != 11 and mask
            ]
    print(dumps(results, sort_keys=True, separators=(',', ':')))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run this checker with Python assertions enabled.")
    main()
