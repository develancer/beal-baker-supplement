"""Run the septic descent with Python 3, SageMath and PARI/GP."""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

def run(argv, input_text=None):
    proc = subprocess.run(argv, cwd=HERE, capture_output=True, text=True, input=input_text)
    if proc.returncode or proc.stderr:
        raise RuntimeError(f"{argv} exited with {proc.returncode}\n{proc.stdout}\n{proc.stderr}")
    return proc.stdout


def check_lean_tables(fixed, finite):
    """Compare the regenerated equations and characters with the literals used in Lean."""
    source = (HERE.parent / "formal/BakerBeal.lean").read_text(encoding="utf-8")

    def table(name, opener):
        declarations = re.findall(rf"^def {name}\b[^\n]*:=\n[ \t]*{opener}\[([\d,;\s]+)\]",
                                  source, re.MULTILINE)
        if len(declarations) != 1:
            raise RuntimeError(f"Expected one literal Lean table {name}.")
        return [[int(value) for value in row.split(",")] for row in declarations[0].split(";")]

    if table("classRows", "!!") != fixed["rows_mod5"] or table("classTarget", "!") != [fixed["target_mod5"]]:
        raise RuntimeError("The fixed-field equations disagree with the Lean input.")
    for prime in (11, 19):
        rows = [list(map(int, row)) for row in finite[f"direct_L{prime}_rows"]]
        if table(f"characterRows{prime}", "!!") != rows:
            raise RuntimeError(f"The ordered characters at {prime} disagree with the Lean input.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sage-python", default=str(HERE.parent / "sage-python.sh"),
                        help="Python executable in a SageMath environment (default: discover installed SageMath)")
    parser.add_argument("--gp", default="gp", help="PARI/GP executable")
    args = parser.parse_args()
    # PARI's command interpreter can continue after an error on one input line.
    # Require clean stderr and the two affirmative result records.
    certified = run([args.gp,"-fq","-s","256M",str(HERE/"class-quotient.gp")])
    if not {"ordinary_class_group=[2, [2]]", "unconditional_quotient_certificate=1"} <= set(certified.splitlines()):
        raise RuntimeError(f"Missing PARI class-quotient certificate\n{certified}")
    print("Cl(E) is a quotient of Z/2.")
    fixed = json.loads(run([args.sage_python, "-B", str(HERE/"field.py")]))
    rows = json.loads((HERE/"global-rows.json").read_text(encoding="utf-8"))
    if rows["rows"] != fixed["rows_mod5"] or rows["target"] != fixed["target_mod5"]:
        raise RuntimeError("The fixed-field equations disagree with the distributed integer certificate.")
    print(run([sys.executable,"-B",str(HERE/"check_linear.py")]).strip())
    print(f"The norm and valuation equations have rank {fixed['rank']} and {fixed['affine_size']} solutions.")
    checked = run([sys.executable,"-B",str(HERE/"check_characteristic.py")],
                  json.dumps(fixed["integral_charpolys"]))
    if checked.strip() != "240":
        raise RuntimeError("The sixteen integral characteristic polynomials failed verification.")
    finite = json.loads(run([sys.executable,"-B",str(HERE/"verify.py")]))
    check_lean_tables(fixed, finite)
    print("The 26 equations and both character tables agree with Lean.")
    print(f"Dyadic residue-degree profiles: {finite['dyadic_degrees']}")
    print(f"Surviving global classes at 11: {finite['passing_11']}; at 19: {finite['passing_19']}; at both: {finite['passing_both']}.")

if __name__ == "__main__":
    main()
