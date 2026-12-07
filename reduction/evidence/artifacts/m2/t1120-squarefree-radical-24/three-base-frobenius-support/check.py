"""Verify the three base assignments using exact finite-field point counts."""

import argparse
import json
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
TABLES = run_path(str(HERE.parent/"fourth-cube-cartans/audit.py"))
PRIOR = HERE.parent/"arbitrary-common-prime-marks/run-v1/full-check.stdout"
MARKS = (11,13)
CM = {"27a1","288a1"}


def primes_through(limit):
    return [q for q in range(2,limit+1) if all(q % d for d in range(2,isqrt(q)+1))]


class Field:
    def __init__(self, q):
        self.q = q
        self.y_solutions = [0]*q
        for y in range(q):
            self.y_solutions[y*y % q] += 1
        self.x_cubes = [pow(x,3,q) for x in range(q)]
        self.squares = {a for a in range(1,q) if self.y_solutions[a] == 2}

    def trace(self, a, b):
        q = self.q
        counts = self.y_solutions
        # The point at infinity contributes one in every chart.
        return q-sum(counts[(cube+a*x+b) % q] for x,cube in enumerate(self.x_cubes))

    def target(self, label):
        q = self.q
        counts = self.y_solutions
        a1,a2,a3,a4,a6 = TABLES["MODELS"][label]
        # For each x the map y ↦ 2y+a1*x+a3 is a bijection.
        return q-sum(counts[((a1*x+a3)**2+4*(cube+a2*x*x+a4*x+a6)) % q]
                     for x,cube in enumerate(self.x_cubes))

    def tangent(self):
        # u=1,v=-1 gives (x+1)^2(x-2); finite points plus infinity
        # give the tangent sign as q+1 minus this singular point count.
        split = self.trace(-3,-2)
        assert split == self.y_solutions[-3 % self.q]-1
        return (self.q+1)*split


def full_spectrum(field):
    q = field.q
    traces = set()
    nodes = set()
    u_squares = (0,*field.squares)
    for v in range(q):
        for a in u_squares:
            if a == v == 0:
                continue
            powered = (a*a+v**3) % q
            ap = field.trace(3*v,-2*a)
            if powered:
                traces.add((powered,ap))
            else:
                nodes.add(ap)
    assert nodes == {field.tangent()//(q+1)}
    return traces


def recover_rows():
    rows = {(p,label,d) for p,label,d,_ in TABLES["fns_rows"](MARKS)}
    for q in primes_through(97):
        if q < 5:
            continue
        field = Field(q)
        spectrum = full_spectrum(field)
        node = field.tangent()
        targets = {label:field.target(label) for label in TABLES["MODELS"]}
        unrestricted = {trace for _,trace in spectrum}
        for p in MARKS:
            if q == p:
                continue
            units = {pow(w,p,q) for w in range(1,q)}
            traces = {trace for value,trace in spectrum if value in units}
            # Scaling (u,v) by (z³,z⁴) multiplies the nonzero term by z¹².
            # Since gcd(p,12)=1, scaling reaches the pth-power image.
            assert traces == unrestricted
            residual_traces = {trace % p for trace in traces | {node}}
            rows = {(mark,label,d) for mark,label,d in rows if mark != p or
                    (field.y_solutions[d % q]-1)*targets[label] % p in residual_traces}
    earlier = json.loads(PRIOR.read_bytes())["single"]
    control = {(p,label,d) for p in MARKS for label,_,_,d,_,_ in earlier[str(p)]}
    assert rows == control
    # FNS §7.1 excludes both CM models at 11. Lemma 8.2 excludes
    # the split cases at 13, where both CM fields split.
    return sorted(row for row in rows if row[1] not in CM)


def representatives(q, allowed, exponent):
    subgroup = {pow(t,exponent,q) for t in range(1,q)}
    unvisited = set(allowed)
    distinct = []
    while unvisited:
        first = min(unvisited)
        orbit = {first*value % q for value in subgroup}
        assert orbit <= unvisited
        unvisited.difference_update(orbit)
        distinct.append(first)
    assert len(distinct)*len(subgroup) == len(allowed)
    return distinct


def axis_traces(field):
    q = field.q
    # A short change of variables scales A by a fourth power,
    # or B by a sixth power. The second allowed set is one square coset.
    first = representatives(q,set(range(1,q)),4)
    second = representatives(q,{-2*u_square % q for u_square in field.squares},6)
    assert len(first) == gcd(4,q-1) and len(second) == gcd(6,q-1)//2
    return {field.trace(a,0) for a in first}, {field.trace(0,b) for b in second}


def assigned_mask(field, row, u_traces, v_traces, node, targets):
    p,label,d = row
    q = field.q
    turn = field.y_solutions[d % q]-1
    assert turn in (-1,1)
    target = targets[label]*turn % p
    return (int(any(a % p == target for a in u_traces)) +
            2*int(any(a % p == target for a in v_traces)) +
            4*int(node % p == target))


def controls(through, table):
    for q in (5,7,13,19,31):
        field = Field(q)

        def direct_count(a, b):
            return q-sum((y*y-x**3-a*x-b) % q == 0 for x in range(q) for y in range(q))

        u_axis = {direct_count(3*v,0) for v in range(1,q)}
        v_axis = {direct_count(0,-2*u*u) for u in range(1,q)}
        assert (u_axis,v_axis) == axis_traces(field)
        assert direct_count(-3,-2)*(q+1) == field.tangent()
    field = Field(19)
    assert axis_traces(field)[1] == {-7,-1,8}
    assert field.trace(0,8) == -8 and 15 not in field.squares and (-2*15) % 19 == 8
    # A full sextic class would wrongly admit v=0 here.
    expected = field.target("864c1")*(field.y_solutions[2]-1) % 13
    assert expected == -8 % 13
    assert not (table["13:864c1:2"][19] & 2)

    assert table["11:864a1:2"][5] == 0
    assert table["11:864b1:-6"][5] == 1
    assert table["11:864b1:-6"][31] == 3
    assert table["11:864c1:2"][7] == 2
    assert table["11:864a1:2"][7] == 4
    assert table["13:864c1:-6"][61] == 5
    # A variable twist would let both 29 and 59 divide the power base.
    assert (table["11:864b1:-6"][29],table["11:864b1:-6"][59]) == (4,0)
    assert (table["11:864b1:2"][29],table["11:864b1:2"][59]) == (0,4)
    if through >= 181:
        assert table["13:864a1:2"][181] == 6 and table["11:864b1:-6"][131] == 7


def table(through):
    rows = recover_rows()
    assert len(rows) == 8
    by_row = {f"{p}:{label}:{d}": {} for p,label,d in rows}
    active_labels = {label for _,label,_ in rows}
    for q in primes_through(through):
        if q in (2,3):
            for entries in by_row.values():
                entries[q] = 7
            continue
        field = Field(q)
        u_traces,v_traces = axis_traces(field)
        node = field.tangent()
        targets = {label:field.target(label) for label in active_labels}
        assert all(abs(trace) <= isqrt(4*q) for trace in u_traces | v_traces | set(targets.values()))
        for p,label,d in rows:
            by_row[f"{p}:{label}:{d}"][q] = (7 if q == p else
                assigned_mask(field,(p,label,d),u_traces,v_traces,node,targets))
    controls(through,by_row)
    return {"through":through,"rows":{label:[list(pair) for pair in entries.items()]
                                     for label,entries in by_row.items()}}


def unique_fields(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Repeated JSON key")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through",type=int,choices=(97,2003),default=2003)
    parser.add_argument("survey",type=Path,nargs="?")
    args = parser.parse_args()
    assert __debug__
    result = table(args.through)
    dumped = json.dumps(result,sort_keys=True,separators=(",",":"))
    if args.survey:
        claimed = json.loads(args.survey.read_bytes(),object_pairs_hook=unique_fields)
        assert dumped == json.dumps(claimed,sort_keys=True,separators=(",",":")), "Assignment table mismatch"
    print(dumped)


if __name__ == "__main__":
    main()
