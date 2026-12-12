"""Enumerate the complete signed eleventh-root range for (864a1,2)."""
from itertools import product
import json
from math import gcd, prod
import os
from pathlib import Path
from runpy import run_path
import shlex
import shutil
import subprocess
import tempfile

HERE=Path(__file__).resolve().parent
MODULE=run_path(str(HERE/"c_sweep.py"))
TABLES=MODULE["TABLES"]
WHEEL_MODULI = (144, 5, 7, 11, 13, 17)
WHEEL_PERIOD = prod(WHEEL_MODULI)


def gp_records(program):
    gp = os.environ.get("GP") or shutil.which("gp")
    proc = subprocess.run([gp, "-q", "-f"], input=program, text=True, capture_output=True, check=True)
    if proc.stderr.strip():
        raise ValueError(proc.stderr)
    return list(map(json.loads, proc.stdout.splitlines()))


def node_checks(values, short):
    numbers="["+",".join(map(str,values))+"]"
    test=("C=ellinit("+short+"); V="+numbers+";\n"
          "{for(i=1,#V, qs=factor(abs(V[i]))[,1]; "
          "if(!vecmin(apply(isprime,qs)),error(\"unproved prime\")); "
          "bad=select(q->(ellap(C,q)-kronecker(-6,q)*(q+1))%11,qs); "
          "print([V[i],Vec(qs),Vec(bad)]))};\nquit(0);\n")
    return gp_records(test)


def upper_a():
    cap=1
    while cap**11<2**369:
        cap*=2
    low=cap//2
    while low+1<cap:
        mid=(low+cap)//2
        if mid**11<2**369:
            low=mid
        else:
            cap=mid
    cap=low
    assert cap**11<2**369<=(cap+1)**11
    return cap


def wheel_coverage(rules, lower, cap):
    assert {q for q in rules if WHEEL_PERIOD % q == 0} == set(WHEEL_MODULI)
    # Each tuple of allowed residues gives one signed residue modulo the period.
    coefficients = []
    for q in WHEEL_MODULI:
        factor = WHEEL_PERIOD // q
        coefficients.append(factor * pow(factor, -1, q))
    residues = [sum(a * e for a, e in zip(row, coefficients)) % WHEEL_PERIOD
                for row in product(*(rules[q] for q in WHEEL_MODULI))]

    def count(sign):
        representatives = [(sign * r) % WHEEL_PERIOD for r in residues]
        return sum((cap - r) // WHEEL_PERIOD - (lower - r) // WHEEL_PERIOD
                   for r in representatives)

    return {"period": WHEEL_PERIOD, "residue_classes_per_sign": len(residues),
            "visits": {"positive": count(1), "negative": count(-1)}}


def search(name,cap,dyadic_ternary,scalar_row,short):
    _,_,scalars=TABLES["regenerate"]()
    rules={144:dyadic_ternary}
    for q in TABLES["primes_through"](229):
        if q>=5:
            rules[q]=MODULE["trace_mask"](q,name,2)
    for (row,q),(can_zero,classes) in scalars.items():
        if row!=scalar_row:
            continue
        exp=(q-1)//gcd(q-1,12)
        marks={entry[3] for entry in classes}
        allowed={n for n in range(1,q) if pow(n,exp,q) in marks}
        if can_zero:
            allowed.add(0)
        rules[q]=allowed&rules.get(q,allowed)
    required = MODULE["trace_primes"]() | {144}
    if name == "864c1":
        required.add(577)
    assert rules.keys() == required, "Incomplete signed wheel filter roster."
    lines=[f"{name} 1 {cap} {len(rules)}"]
    lines.extend(" ".join(map(str,[q,len(classes),*sorted(classes)])) for q,classes in rules.items())
    with tempfile.TemporaryDirectory() as work:
        binary=Path(work)/"signed_wheel"
        compiler = shlex.split(os.environ.get("CXX", "c++"))
        subprocess.run([*compiler,"-O3","-std=c++17",
                        str(HERE/"signed_wheel.cpp"),"-o",str(binary)],check=True)
        proc=subprocess.run([str(binary)],input="\n".join(lines)+"\n",
                            text=True,capture_output=True,check=True)
    label, *fields = proc.stdout.split()
    lower, upper, positive, negative, count, *values = map(int, fields)
    assert (label, lower, upper) == (name, 1, cap), f"Incorrect signed search endpoints: ({lower}, {upper}]"
    coverage = wheel_coverage(rules, 1, cap)
    visits = {"positive": positive, "negative": negative}
    assert visits == coverage["visits"], f"Incorrect signed wheel visits: {visits}; expected {coverage['visits']}"
    assert count == len(values) and values == sorted(set(values))
    checks=node_checks(values,short)
    assert [row[0] for row in checks]==values
    missing=[row[0] for row in checks if not row[2]]
    report = {"lower_exclusive": lower, "cap": upper, "wheel": coverage,
              "filter_moduli": sorted(rules), "preliminary_candidates": len(values),
              "after_node": missing, "node_data": checks}
    if name == "864a1":
        # Independently recompute the trace proved by TerminalTrace.exact_trace in Lean.
        trace = gp_records(f"C=ellinit({short}); print(ellap(C,1684832971));\nquit(0);\n")
        assert trace == [57804]
        report["last_target_trace"] = trace[0]
    print(json.dumps(report), flush=True)
    return missing


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run this checker with Python assertions enabled.")
    # FNS Table 1, line i2=2 gives even u and v=3 mod 4.
    # Table 2, line i3=7 implies 3 does not divide c.
    missing=search("864a1",upper_a(),{n for n in range(144) if n%4==3 and n%3!=0},0,"[-3,6]")
    assert not missing
