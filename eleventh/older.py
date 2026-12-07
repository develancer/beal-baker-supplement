#!/usr/bin/env python3
"""Verify the height and radical endpoints and lower-band records supporting the literal signature."""
import argparse
from fractions import Fraction
import json
from math import gcd
from runpy import run_path
import subprocess
import sys

from domain.inputs import squarefree_rows
from height_bands import (EXPECTED_WITNESSES, bound_bytes, floor_root,
                          stored_carrier_bands, upper_primitive_reference)
from verify import HERE, require

LEGACY=HERE/"legacy"
M2=LEGACY/"artifacts/m2"
INITIAL_COMPARISON_SHA256 = "3f998adf82038ff541000bf9f0972ba76e1a10bd43e10afc2dd6a5df62f995af"
BAND_COMPARISONS = (
    (1080, 120, 152, "fd6d72da71499b415fb990c4eafb74112729161489e4d1ea52b2b851a51e97ff"),
    (1082, 152, 159, "da3987c662dacdfa151a54c92326509620bb010f2a0d689033131bdedef67f29"),
    (1084, 159, 176, "20bc0b1c6f8d45589f56cc24b15121dba42cd39e66427a9b8ad40145abad4dc4"),
)


def task(i):
    choices = list(M2.glob(f"t{i}-*"))
    require(len(choices) == 1, f"T{i}: unique proof directory required")
    return choices[0]

def read(path):
    return json.loads(path.read_bytes())


def bounds():
    squarefree_rows()
    numerical=task(1120)/"literal-baker-closure/replay.py"
    actual=subprocess.check_output([sys.executable,"-B",numerical])
    require(json.loads(actual)==read(HERE/"parameters/literal-replay.stdout"),"literal endpoint replay")
    actual=subprocess.check_output([sys.executable,"-B",task(1174)/"high-bounds/remaining.py"])
    require(json.loads(actual)==read(HERE/"parameters/remaining.stdout"),"row endpoint replay")
    s=Fraction(103,165)
    helpers=run_path(str(M2/"strategy-after-t1102/verify_bounds.py"))
    helpers["height_cutoff"](s,290,33)
    helpers["height_cutoff"](s,176,21,Fraction(2,11))
    helpers["height_cutoff"](s,184,22,Fraction(2,11))
    funcs=run_path(str(numerical))
    for k,h in ((23,192),(24,201)):
        for place in funcs["PLACEMENTS"]:
            funcs["reject_height"](k,1,2,h,place)
    print("Strict height, radical, shape and primorial-tail comparisons reproduced",flush=True)


def check_witnesses(witnesses, lo, hi):
    scope = f"signed band ({lo},{hi}]"
    seen = set()
    for row in witnesses:
        require(len(row) == 4 and all(type(n) is int for n in row), f"{scope}: malformed witness")
        a, b, c, sign = row
        require(a >= 2 and b >= 2 and c >= 1 and 0 <= sign < 3, f"{scope}: witness domain")
        x, y, z = a**5, b**11, c**3
        require((x + y, x - y, y - x)[sign] == z and 2**lo < max(x, y, z) <= 2**hi and
                gcd(a, b, c) > 1, f"{scope}: witness height, equality and gcd")
        require(tuple(row) not in seen, f"{scope}: duplicate witness")
        seen.add(tuple(row))
    require(seen == set(EXPECTED_WITNESSES[lo, hi]), f"{scope}: complete stored witness list")


def check_initial_comparison(data):
    require(data["bits"] == 120 and data["primitive_triples"] == 0 and
            data["value_triples"] == len(data["records"]) == 149, "initial comparison domain")
    witnesses = set()
    for record in data["records"]:
        for entry in record["ordered_original_presentations"]:
            exponents = entry["exponents"]
            if sorted(exponents) == [3, 5, 11]:
                bases = dict(zip(exponents, entry["bases"], strict=True))
                sign = (3, 5, 11).index(exponents[-1])
                witnesses.add((bases[5], bases[11], bases[3], sign))
    check_witnesses(witnesses, 0, 120)


def check_signed_comparison(data, lo, hi):
    scope = f"signed band ({lo},{hi}]"
    targets = [target for target in data["targets"] if target["s"] == 3]
    require(len(targets) == 1 and targets[0]["primitive"] == 0, f"{scope}: cubic target")
    rows = [row for row in targets[0]["rows"] if row["q"] == 11]
    require(len(rows) == 1, f"{scope}: unique eleventh row")
    row = rows[0]
    cap = 2**hi
    last_pivot = floor_root(cap, 11)
    require((row["s"], row["begin"], row["end"], row["low_bits"], row["high_bits"]) ==
            (3, 2, last_pivot + 1, lo, hi), f"{scope}: stored interval")
    require(row["raw"] == (last_pivot - 1) * (floor_root(cap, 5) - 1), f"{scope}: raw rectangle")
    check_witnesses(row["witnesses"], lo, hi)


def low_records():
    path = task(1074) / "comparison.json"
    check_initial_comparison(json.loads(bound_bytes(path, INITIAL_COMPARISON_SHA256)))
    for t, lo, hi, digest in BAND_COMPARISONS:
        path = task(t) / "comparison.json"
        check_signed_comparison(json.loads(bound_bytes(path, digest)), lo, hi)
    row = upper_primitive_reference()
    require((row["raw_pivots"], row["source_pivots"], row["witnesses"]) == (108494, 28931, []),
            "upper primitive comparison domain and witnesses")
    stored_carrier_bands()
    print("The low and middle height endpoint and equality records passed",flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bounds-only", action="store_true", help="check only the exact endpoints")
    args = parser.parse_args()
    require(__debug__, "normal Python required")
    bounds()
    if not args.bounds_only:
        low_records()
