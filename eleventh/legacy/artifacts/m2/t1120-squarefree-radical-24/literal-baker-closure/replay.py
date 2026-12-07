"""Check the numerical containment for the literal 5,11,3 Baker argument."""

from fractions import Fraction as Q
import json
from math import factorial, isqrt, prod
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
ARTIFACTS = HERE.parent.parent
OLD = ARTIFACTS / 't1104-mixed-radicals/thirtytwo/cutoffs.py'
REFERENCE = ARTIFACTS / 't1114-squarefree-radical-30/bounds/reference/check.py'
STRATEGY = ARTIFACTS / 'strategy-after-t1102/verify_bounds.py'
ENVELOPES = ARTIFACTS / 't1114-squarefree-radical-30/bounds/run-v1/envelopes.json'
S = Q(103,165)
PLACEMENTS = {'fifth':(3,11), 'eleventh':(3,5), 'cube':(5,11)}
PRIMES = tuple(p for p in range(2,152) if all(p%d != 0 for d in range(2,isqrt(p)+1)))
P = {k:prod(PRIMES[:k]) for k in range(23,35)}
logs = run_path(str(OLD))['logs']


def coefficient(exponents):
    i,j = exponents
    assert 165 % i == 165 % j == 0
    return Q(j,i+j)**(165//i)*Q(i,i+j)**(165//j)


def reject_radical(k,d,r,placement):
    """Use a rational upper bound on the positive quotient, with the exact exponents."""
    kappa = Q(6,5*factorial(k))
    C = coefficient(PLACEMENTS[placement])
    log_lower, _ = logs(P[k])
    assert 62*log_lower > 103*k
    assert r >= P[k]
    _, log_upper = logs(r)
    ratio = kappa**103*C*log_upper**(103*k) / (d**165*r**62)
    assert ratio < 1, (k,d,r,placement)


def reject_height(k,d,base,power,placement):
    i,j = PLACEMENTS[placement]
    lo, hi = (power*term for term in logs(base))
    clo, chi = tuple(term/165 for term in logs(coefficient((i,j))/d**165))
    low = S*lo+clo
    high = S*hi+chi
    gamma_upper = logs(Q(6,5*factorial(k)))[1]
    assert low > 0 and k*S < (1-S)*low
    assert gamma_upper + chi - (1-S)*lo + k*logs(high)[1] < 0, (k,d,base,power,placement)


def large_multiplicities():
    maxima = {25:3,26:3,27:2,28:2,29:2,30:1,31:1,32:1}
    for k,d in maxima.items():
        for placement in PLACEMENTS:
            reject_radical(k,d+1,P[k],placement)
    for k,cutoff,height in ((25,4,210),(26,2,219)):
        for placement in PLACEMENTS:
            reject_radical(k,3,cutoff*P[k],placement)
            reject_height(k,1,2,height,placement)
        assert height < 220
    return maxima


def doubled_radical():
    cutoffs = {25: (25856,13141,31651), 26: (12664,6456,15489),
               27: (6086,3111,7438), 28: (3441,3441,3441), 29: (1282,1000,1564)}
    b_caps = {25:370952,26:654651,27:1189412,28:2097151,29:3697661}
    for k,cutoff_row in cutoffs.items():
        for label,cutoff in zip(PLACEMENTS,cutoff_row,strict=True):
            reject_radical(k,2,Q(cutoff*P[k],1000),label)
            if k == 29 and label == 'eleventh':
                assert cutoff == 1000
            else:
                reject_height(k,2,b_caps[k]+1,11,label)
    return cutoffs,b_caps


def squarefree():
    table = json.loads(ENVELOPES.read_bytes())
    _, endpoints = run_path(str(REFERENCE))['verify_envelopes'](table)
    for k,ratio,height in ((31,Q(81,10),264),(32,Q(61,20),273)):
        for label in PLACEMENTS:
            reject_radical(k,1,ratio*P[k],label)
            reject_height(k,1,2,height,label)
    return {name:endpoints[name] for name in ('rows_checked','endpoint_signs','slope_signs')}


def main():
    assert __debug__
    strategy = run_path(str(STRATEGY))
    strategy['verify_log_two']()
    strategy['primorial_cutoff'](S,34)
    strategy['height_cutoff'](S,184,22,Q(2,11))
    max_D = large_multiplicities()
    double_caps, double_b = doubled_radical()
    grid = squarefree()
    supports = [r for r,_ in strategy['verify_supports']()]
    assert len(supports) == 5
    assert [r for r in sorted(set(supports)) if r>=P[33]] == sorted(supports)
    print(json.dumps({'low_support_cut':22,'high_support_cut':34,'D_upper':max_D,
                      'D2_radical_thousandths':double_caps,'D2_b_inclusive':double_b,
                      'squarefree_k23_30':grid,'k33_supports':supports},sort_keys=True))


if __name__ == '__main__':
    main()
