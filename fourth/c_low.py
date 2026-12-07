"""Complete the 864c1 lower interval by fixed-base applications of Baker."""
from fractions import Fraction
from math import factorial,prod
from pathlib import Path
from runpy import run_path
import json

HERE=Path(__file__).resolve().parent
HEIGHT=run_path(str(HERE/"height.py"))
SEARCH=run_path(str(HERE/"a_sweep.py"))
LOG=HEIGHT["LOG"]


def fixed_score(c, factors, uv_pool):
    sigma=Fraction(7,12)
    slope=1/sigma-1
    D=prod(factors)
    m=LOG(D)
    tau=11*LOG(abs(c))[0]
    eligible=[q for q in uv_pool if q not in factors]
    upper=[]
    r=len(factors)
    for k in range(r+2,58):
        L=LOG(D*prod(eligible[:k-r]))
        cross=(m[0]+sigma*tau,m[1]+sigma*tau)
        t0=max(L[0],cross[0],k/slope)
        t1=max(L[1],cross[1],k/slope)
        val=LOG(Fraction(6,5*factorial(k)))[1]+m[1]/sigma-slope*t0+k*LOG(t1)[1]
        upper.append(val)
    return max(upper)


def main():
    # i2=5 gives v_2(v)=1 and u odd. The equation gives c=9 (mod 16).
    # At 3, 3|v and 3 does not divide u, hence c=1,4,7 (mod 9).
    choices=SEARCH["search"]("864c1",2**42,{t for t in range(144)
                                if t%16==9 and t%9 in (1,4,7)},3,"[24,-16]")
    assert len(choices)==27
    data=HEIGHT["TABLES"]["regenerate"]()
    cells,_=HEIGHT["patched_masks"](data[0]["11:864c1:2"],2,3,"864c1",data[1],data[2])
    uv_pool=[q for q,mask in cells if mask&3]
    assert len(uv_pool)>=57
    checks=SEARCH["node_checks"](choices,"[24,-16]")
    scores=[]
    for c,factors,bad in checks:
        assert not bad
        score=fixed_score(c,factors,uv_pool)
        scores.append((c,(10**6*score).__ceil__()))
    assert [c for c, _ in scores] == choices, "Expected one score for every signed nodal survivor."
    assert all(value<0 for c,value in scores)
    print(json.dumps({"fixed_base_upper_scores_millionths":scores}),flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run this checker with Python assertions enabled.")
    main()
