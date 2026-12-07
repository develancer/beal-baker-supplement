"""Finite-field trace tests for the three displayed fixed curves."""
from math import gcd,isqrt
from pathlib import Path
import json
import os
import shutil
import subprocess

HERE=Path(__file__).resolve().parent
ROWS=((11,"864a1",2),(11,"864b1",-6),(11,"864c1",2))

def primes_through(limit):
    return [q for q in range(2,limit+1) if all(q % d for d in range(2,isqrt(q)+1))]


MODELS={'864a1': (0,0,0,-3,6), '864b1': (0,0,0,-24,48), '864c1': (0,0,0,24,-16)}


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
        a1,a2,a3,a4,a6 = MODELS[label]
        # For each x the map y ↦ 2y+a1*x+a3 is a bijection.
        return q-sum(counts[((a1*x+a3)**2+4*(cube+a2*x*x+a4*x+a6)) % q]
                     for x,cube in enumerate(self.x_cubes))

    def tangent(self):
        # u=1,v=-1 gives (x+1)^2(x-2); finite points plus infinity
        # give the tangent sign as q+1 minus this singular point count.
        split = self.trace(-3,-2)
        assert split == self.y_solutions[-3 % self.q]-1
        return (self.q+1)*split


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



def check_c_row_at_577(traces, scalars):
    """Verify the scalar-Frobenius input to both signed 864c1 sieves."""
    q = 577
    # In scalar_scan the 864c1 target is curve 2 and its twist-2 row is row 3.
    if Field(q).target("864c1") != 3 or traces.get((2, q)) != (3, 60):
        raise RuntimeError("Unexpected 864c1 trace or fixed degree at 577")
    # The first entry rules out the node. The fibre list gives j, twist tag,
    # trace and c-power mark, in that order.
    if q % 11 != 5 or scalars.get((3, q)) != (0, [[382, 1, 3, 1]]):
        raise RuntimeError("Unexpected scalar fibres for 864c1 at 577")
    v_factor = 382 * pow(1728, -1, q) % q
    u_factor = (1 - v_factor) % q
    if ((v_factor, u_factor) != (65, 513)
            or pow(v_factor, (q - 1) // 3, q) != 1
            or pow(u_factor, (q - 1) // 4, q) != 1
            or gcd(11, q - 1) != 1):
        raise RuntimeError("Could not derive the 864c1 power restriction at 577")


def check_scalar_records(stdout):
    traces, scalar = {}, {}
    for tag, row, q, first, second in map(json.loads, stdout.splitlines()):
        table = traces if tag == 0 else scalar
        assert tag in (0, 1) and (row, q) not in table, "Duplicate or unknown scalar-Frobenius record."
        table[row, q] = (first, second)
    labels = ("864a1", "864b1", "864c1")
    primes = primes_through(2003)
    expected = {(curve, q) for curve in range(len(labels)) for q in primes if q >= 5 and q != 11}
    assert traces.keys() == expected, "Incomplete auxiliary-prime trace roster."
    degrees = {(0, 1013): 5, (0, 1213): 5, (1, 509): 5, (1, 757): 5,
               (1, 1423): 5, (1, 1907): 5, (2, 181): 5, (2, 577): 60, (2, 1907): 5}
    assert {key: degree for key, (_, degree) in traces.items() if degree} == degrees, (
        "Incomplete fixed-abscissa degree tests.")
    for (curve, q), (trace, degree) in traces.items():
        assert trace == Field(q).target(labels[curve])
        assert (degree != 0) == ((trace**2 - 4*q) % 121 == 0)
    assert scalar.keys() == {(3, 577)}, "Incomplete scalar-twist class roster."
    check_c_row_at_577(traces, scalar)
    return traces, scalar


def regenerate():
    gp=os.environ.get("GP") or shutil.which("gp")
    if not gp:
        raise RuntimeError("Set GP to a PARI/GP executable.")
    script=(HERE/"scalar.gp").read_text()+"\nscalar_scan(2003);\nquit(0);\n"
    process=subprocess.run([gp,"-q","-f","-s","256M"],input=script,
                           text=True,capture_output=True,check=True)
    if process.stderr.strip():
        raise RuntimeError(process.stderr)
    traces, scalar = check_scalar_records(process.stdout)
    masks={f"{p}:{name}:{d}":[] for p,name,d in ROWS}
    for q in primes_through(2003):
        if q in (2,3,11):
            for entries in masks.values():
                entries.append((q,7))
            continue
        field=Field(q)
        u_axis,v_axis=axis_traces(field)
        node=field.tangent()
        targets={label:field.target(label) for _,label,_ in ROWS}
        for p,label,d in ROWS:
            masks[f"{p}:{label}:{d}"].append(
                (q,assigned_mask(field,(p,label,d),u_axis,v_axis,node,targets)))
    return masks,traces,scalar
