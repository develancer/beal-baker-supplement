"""Replay the fixed-field descent and the outer conductor-864 searches."""
import argparse
from ast import literal_eval
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import re
from runpy import run_path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
FIXED = run_path(str(ROOT / "fixed_rows_reference.py"))
TRACE_PRIMES = run_path(str(ROOT / "c_sweep.py"))["trace_primes"]()
LEAN_PROOF = ROOT.parent / "formal/BakerBeal.lean"
INTEGER_LIST = r"\[\s*-?[0-9]+(?:\s*,\s*-?[0-9]+)*\s*\]"
VECTOR = "!" + INTEGER_LIST
VECTOR_LIST = rf"!\[\s*{VECTOR}(?:\s*,\s*{VECTOR})*\s*\]"


def lean_list(source, name, literal, *, prefix=""):
    """Read one integer list or vector literal from a named Lean declaration."""
    declaration = (rf"^(?:private )?def {re.escape(name)}(?: : [^\n]+?)? :="
                   rf"[ \t]*{re.escape(prefix)}({literal})[ \t]*$")
    matches = re.findall(declaration, source, re.MULTILINE)
    if len(matches) != 1:
        raise ValueError(f"Expected one literal Lean declaration for {name}.")
    return json.loads(matches[0].replace("!", ""))


def check_characteristic_five(output):
    report = json.loads(output)
    expected = {"-6": [[0, 2, 3], *[[u, 2, 1] for u in range(1, 5)]], "2": [[0, 3, 3]]}
    assert report == {"good_pairs_by_twist": expected, "nodal_residues": [5, 6], "target_trace": 2}, (
        "Incomplete characteristic-five assignments.")


def check_isogenies(output):
    observations = ["864b1 trace at 5=2, j=-13824",
                    "isogeny target=[0, -1, 1, -7820, -263580]; split I5,I1 at 11 with Tamagawa numbers 5,1",
                    "#J(F5)=5; #J(F5^6)=15680",
                    "norm f_T=-(x-5)^5, f_T(-T)=-11, -t^5 f_T=1+4t (mod t^2)",
                    "formal multiplication and translation coefficients passed"]
    assert output.splitlines() == observations, "Incomplete elliptic 5-isogeny certificate."


def check_b_class(output):
    units, five, eleven, certify = output.splitlines()
    assert units.startswith("S-unit integrality checked=")
    assert json.loads(units.split("=", 1)[1]) == [[i, j] for i in range(1, 9) for j in (1, 2)], (
        "Incomplete 864b1 S-unit integrality checks.")
    assert five.startswith("p=5; ef=") and json.loads(five.rsplit("=", 1)[1]) == [[1, 6], [1, 6]]
    assert eleven.startswith("p=11; ef=") and sorted(json.loads(eleven.rsplit("=", 1)[1])) == [[1, 1], [11, 1]]
    assert certify == "unconditional_class_quotient=1"


def check_b_input(source, supplied):
    """Match the exact integer polynomials and rational S-unit coefficients."""
    assert supplied["field_polynomial"] == lean_list(source, "knownTerms", INTEGER_LIST) + [1], (
        "Line field polynomial disagrees with Lean.")
    polynomials = {"F0": "f0", "F1": "f1", "F2": "f2", "H6": "centerTerms",
                   "a": "numeratorA", "b": "numeratorB", "g3": "curveTerms"}
    assert supplied["polynomials"] == {
        key: lean_list(source, name, INTEGER_LIST) for key, name in polynomials.items()
    }, "Fibre and j-map polynomials disagree with Lean."
    table, = re.findall(r"^def sUnitPolynomials : [^\n]+ := !\[\n(.*?)⟩\]$", source,
                        re.MULTILINE | re.DOTALL)
    rows = re.findall(rf"⟨(\d+), ({INTEGER_LIST})(?:⟩,|$)", table)
    coefficients = [[Fraction(n, int(den)) for n in json.loads(ns)] for den, ns in rows]
    assert coefficients == [[Fraction(coefficient) for coefficient in row]
                            for row in supplied["generators"]], "S-unit polynomials disagree with Lean."


def check_b_fibres(source, orbit_records):
    """Match each verified fibre character to its root and ordered place."""
    block, = re.findall(r"^private def localRoots : [^\n]+\n((?:  \| [^\n]+\n)+)",
                        source, re.MULTILINE)
    root_pattern = rf"^  \| (false|true), ([0-3]) => (\[{INTEGER_LIST}(?:, {INTEGER_LIST})*\])$"
    roots = {(ramified == "true", int(slot)): json.loads(values)
             for ramified, slot, values in re.findall(root_pattern, block, re.MULTILINE)}
    assert len(roots) == 8, "Incomplete 864b1 root rosters in Lean."
    table, = re.findall(r"^private def fibreTable : [^\n]+ := \[\n(.*?)\]$", source,
                        re.MULTILINE | re.DOTALL)
    columns = {disc: [json.loads(v[1:]) for v in re.findall(VECTOR, entry)]
               for disc, entry in re.findall(r"^  \((\d+), ⟨(.*?)⟩\)", table,
                                             re.MULTILINE | re.DOTALL)}
    assert set(orbit_records) == set(columns) == {"1", "6", "11", "16", "21", "1728"}
    factors = {
        False: [lean_list(source, name, INTEGER_LIST) + [1] for name in ("knownLeft", "knownRight")],
        True: [lean_list(source, name, INTEGER_LIST) + [1] for name in ("ramifiedLeft", "ramifiedRight")],
    }
    for disc, places in orbit_records.items():
        ramified = disc == "1728"
        size = 3 if ramified else 6
        assert len(columns[disc]) == 4*size and len(places) == 2 and all(len(p) == 2 for p in places)
        for slot, orbit in enumerate(orbit for place in places for orbit in place):
            characters = columns[disc][slot*size:(slot+1)*size]
            assert orbit["factor"] == factors[ramified][slot % 2], (
                f"864b1 factor order disagrees with Lean at disc {disc}, slot {slot}.")
            assert len(roots[ramified, slot]) == size
            expected = sorted(zip(roots[ramified, slot], characters, strict=True))
            actual = sorted(zip(orbit["roots"], orbit["classes"], strict=True))
            assert actual == expected, f"864b1 root and character pairs disagree at disc {disc}, slot {slot}."


def check_kummer_coordinates(source, report):
    generators, torsion = report["local_generator_rows"], report["local_torsion_rows"]
    assert len(generators) == 8 and len(torsion) == 2
    known, tangent, annihilator = (report[key] for key in ("known_point_class", "tangent", "tangent_annihilator"))
    assert all(len(vector) == 12 and all(type(x) is int and 0 <= x < 5 for x in vector)
               for vector in [*generators, *torsion, known, tangent, annihilator])
    assert all(sum(a*x for a, x in zip(annihilator, vector, strict=True)) % 5 == 0
               for vector in generators + torsion)
    assert sum(a*x for a, x in zip(annihilator, tangent, strict=True)) % 5 == report["tangent_pairing"] == 2
    assert generators == lean_list(source, "generators", VECTOR_LIST), "Kummer generator rows disagree with Lean."
    assert torsion == [lean_list(source, name, VECTOR) for name in ("torsion₁", "torsion₂")], (
        "Local torsion vectors disagree with Lean.")
    assert tangent == lean_list(source, "tangent", VECTOR), "Tangent vector disagrees with Lean."
    assert annihilator == lean_list(source, "tangentSeparator", VECTOR, prefix="evaluate "), (
        "Tangent annihilator disagrees with Lean.")


def check_b_local(output):
    report = json.loads(output)
    input_bytes = (ROOT / "b_input.json").read_bytes()
    assert report["input_sha256"] == hashlib.sha256(input_bytes).hexdigest()
    assert report["irreducible_reduction_prime"] == 17 and report["trace_2_j_residues_mod_5"] == [1, 3]
    assert report["ramified_w1_frobenius_degrees"] == [6, 6]
    assert report["ramified_w2_frobenius_degrees"] == [3, 3, 3, 3]
    assert report["dim_sigma_theta_sum"] == [8, 2, 9]
    source = LEAN_PROOF.read_text(encoding="utf-8")
    check_b_input(source, json.loads(input_bytes))
    check_kummer_coordinates(source, report)
    known = report["known_point_class"]
    assert known == [x for name in ("knownLeftClass", "knownRightClass")
                     for x in lean_list(source, name, VECTOR)], "Known 864b1 character disagrees with Lean."
    check_b_fibres(source, report["orbit_records"])
    discs = report["discs"]
    assert set(discs) == {"1", "6", "11", "16", "21", "1728"}, "Incomplete set of 864b1 residue discs."
    for j, entry in discs.items():
        assert entry == {"comparisons": 18 if j == "1728" else 72, "admissible_pairs": 72,
                         "survivors": [known] if j == "1" else []}, f"Incomplete pair check in disc {j}."


def executable(name):
    selected = shutil.which(name)
    if selected is None:
        raise ValueError(f"Cannot find {name}")
    # Preserve a virtual environment's interpreter symlink.
    return str(Path(selected).absolute())


def check_c_lower_range(output):
    search, scoring = map(json.loads, output.splitlines())
    endpoints = search["lower_exclusive"], search["cap"]
    assert endpoints == (1, 2**42), f"Incorrect lower 864c1 endpoints: {endpoints}"
    expected_wheel = {"period": 12_252_240, "residue_classes_per_sign": 720,
                      "visits": {"positive": 258_450_169, "negative": 258_450_168}}
    assert search["wheel"] == expected_wheel, "Incorrect signed wheel coverage for the lower 864c1 interval."
    assert search["filter_moduli"] == sorted(TRACE_PRIMES | {144, 577})
    node_data = search["node_data"]
    preliminary = [c for c, _, _ in node_data]
    assert search["preliminary_candidates"] == len(preliminary) == 670
    assert preliminary == sorted(set(preliminary))
    assert all(type(c) is int and 1 < abs(c) <= 2**42 for c in preliminary)
    survivors = [c for c, _, bad in node_data if not bad]
    assert search["after_node"] == survivors and len(survivors) == 27, (
        "Incorrect signed survivor list after the nodal test.")
    scores = scoring["fixed_base_upper_scores_millionths"]
    assert [c for c, _ in scores] == survivors, "Expected one score for every signed nodal survivor."
    assert all(type(score) is int and score < 0 for _, score in scores), (
        "Expected a negative score for every signed nodal survivor.")
    assert max(score for _, score in scores) == -1_836_735
    source = LEAN_PROOF.read_text(encoding="utf-8")
    assert survivors == lean_list(source, "cLowShortlist", INTEGER_LIST), (
        "Lower 864c1 signed pivot roster disagrees with Lean.")


def check_lean_support(source, results):
    """Compare the two Lean prime masks with the ordinary trace replay."""
    caps, = re.findall(r"^def OuterRow\.cap : [^\n]+\n((?:  \| \.[ac] => \d+\n)+)", source, re.MULTILINE)
    tables, = re.findall(r"^def OuterRow\.rawTable : [^\n]+\n((?:  \| \.[ac] => \[[^\]]*\]\n)+)",
                         source, re.MULTILINE)
    caps = dict(re.findall(r"\.([ac]) => (\d+)", caps))
    tables = dict(re.findall(r"\.([ac]) => (\[[^\]]*\])", tables))
    for row, label in (("a", "11:864a1:2"), ("c", "11:864c1:2")):
        expected = [(q, mask) for q, mask in results[label]["ordinary_support"] if q <= int(caps[row])]
        assert literal_eval(tables[row]) == expected, f"{label} ordinary prime masks disagree with Lean."


def check_heights(output):
    results = json.loads(output)
    caps = json.loads((ROOT / "verified.json").read_text())["baker_height_exponents"]
    assert results.keys() == caps.keys()
    cutoffs = {"11:864a1:2": (46, 400), "11:864b1:-6": (81, 462), "11:864c1:2": (58, 462)}
    for label, row in results.items():
        cutoff, floor = cutoffs[label]
        assert row["first_excluded_k"] == cutoff
        places = row["placements"]
        assert [place["summands"] for place in places] == [[3, 4], [3, 11], [4, 11]]
        assert [place["strict_height_cap_exponent"] for place in places] == caps[label]
        assert all(place["height_floor_exponent"] == floor and
                   place["checked_counts"] == ((cutoff - 3) * (cutoff - 2)) // 2 for place in places)
    check_lean_support(LEAN_PROOF.read_text(encoding="utf-8"), results)
    return results


def check_a_range(output):
    report = json.loads(output)
    assert (report["lower_exclusive"], report["cap"]) == (1, 12536838646)
    assert report["wheel"] == {"period": 12_252_240, "residue_classes_per_sign": 2160,
                               "visits": {"positive": 2_210_175, "negative": 2_210_174}}
    assert report["filter_moduli"] == sorted(TRACE_PRIMES | {144})
    assert report["preliminary_candidates"] == 1 and report["after_node"] == []
    assert report["node_data"] == [[-11793830797,[7,1684832971],[1684832971]]]
    assert report["last_target_trace"] == 57804


def check_c_upper_range(output):
    report = json.loads(output)
    assert report["scope"] == {"height_floor_exponent": 462, "height_cap_exponent": 537,
                               "strict_loss_cap": 7, "k_range": [40, 46], "support_sizes": [5, 6]}
    filters = report["filter_primes"]
    expected = TRACE_PRIMES - {13} | {577}
    assert len(filters) == len(expected) and set(filters) == expected, "Incomplete upper 864c1 prime filter roster."
    counts = ((709_977, 505_547_781, 5_266_781, 5_265_862), (508, 12_537, 131, 137))
    survivors = []
    for entry, (prefixes, magnitudes, positive, negative) in zip(report["product_search"], counts, strict=True):
        assert (entry["prefixes"], entry["magnitudes"], entry["merged_by_sign"]) == (
            prefixes, magnitudes, {"positive": positive, "negative": negative})
        merged, tested, passed = entry["merged"], entry["tested"], entry["passes"]
        assert merged == positive + negative and len(tested) == len(passed) == len(filters)
        assert tested == [merged, *passed[:-1]] and passed[-1] == len(entry["survivors"])
        assert all(0 <= after <= before for before, after in zip(tested, passed, strict=True))
        survivors.extend(entry["survivors"])
    assert survivors == [[490039210732009, [37, 67, 3067, 6761, 9533]]], (
        "Expected the sole upper 864c1 survivor with its checked prime support.")
    assert report["nodal_rejections"] == [[490039210732009,3067,3,-3068]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    sage_group = parser.add_mutually_exclusive_group()
    sage_group.add_argument("--sage")
    sage_group.add_argument("--sage-python")
    parser.add_argument("--output", type=Path,
                        help="new directory for the machine-readable output (default: temporary)")
    args = parser.parse_args()
    gp = executable(args.gp)
    sage = [executable(args.sage_python or str(ROOT.parent / "sage-python.sh"))]
    if args.sage:
        sage.extend(["--sage", executable(args.sage)])
    python = [sys.executable, "-I", "-B"]
    env = dict(os.environ, GP=gp, PYTHONDONTWRITEBYTECODE="1")
    if args.output:
        work = args.output.resolve()
        work.mkdir(parents=True, exist_ok=False)
        temporary = None
    else:
        temporary = tempfile.TemporaryDirectory()
        work = Path(temporary.name)

    completed = []

    def check(tag, arguments, cwd=ROOT, validate=None):
        proc = subprocess.run(arguments, text=True, cwd=cwd, env=env, capture_output=True)
        (work / f"{tag}.stdout").write_text(proc.stdout)
        (work / f"{tag}.stderr").write_text(proc.stderr)
        if proc.returncode or proc.stderr.strip():
            raise RuntimeError(f"{tag} failed (status {proc.returncode}).\n{proc.stderr}")
        if not proc.stdout.strip():
            raise RuntimeError(f"{tag} returned no arithmetic result.")
        if validate is not None:
            validate(proc.stdout)
        completed.append(tag)
        print(tag, "passed", flush=True)
        return proc.stdout

    choices = json.loads((ROOT / "b_input.json").read_text())
    literal = ("genvectors=[" + ",".join("["+",".join(row)+"]"
                                        for row in choices["generators"])+"];")
    field_gp = (ROOT / "b_class.gp").read_text()
    assert literal in field_gp
    assert "f=Polrev("+str(choices["field_polynomial"])+");" in field_gp
    check("fixed-rows", python+[str(ROOT/"fixed_rows.py")], validate=FIXED["check_fixed_rows"])
    check("characteristic-five", python+[str(ROOT/"b_characteristic5.py")], validate=check_characteristic_five)
    check("isogenies", [gp,"-q","-f",str(ROOT/"b_isogeny.gp")], validate=check_isogenies)
    check("b-class", [gp,"-q","-f","-s","1G",str(ROOT/"b_class.gp")], validate=check_b_class)
    check("b-local", sage+["-I","-B",str(ROOT/"b_check.py"),str(ROOT/"b_input.json")], validate=check_b_local)
    check("heights", python+[str(ROOT/"height.py")], validate=check_heights)
    check("a-range", python+[str(ROOT/"a_sweep.py")], validate=check_a_range)
    check("c-lower-range", python+[str(ROOT/"c_low.py")], validate=check_c_lower_range)
    check("c-upper-range", python+[str(ROOT/"c_sweep.py"), "--heights", str(work/"heights.stdout")],
          validate=check_c_upper_range)
    expected = json.loads((ROOT / "verified.json").read_text())["checked_stages"]
    assert completed == expected, "Incomplete fourth-power replay."
    print("All fourth-power certificate checks passed.",flush=True)
    if temporary is not None:
        temporary.cleanup()


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run this checker with assertions enabled.")
    main()
