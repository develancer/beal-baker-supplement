"""Match the direct exponent-26 Lean certificate to the replay's local inputs."""

from argparse import ArgumentParser
from ast import literal_eval
import json
from pathlib import Path
import re
from runpy import run_path


HERE = Path(__file__).resolve().parent
LEAN = HERE.parents[3] / "formal/BakerBeal.lean"
REPLAY = run_path(str(HERE / "verify.py"))
AUDIT = REPLAY["audit"]
TARGETS = {"a864": "864a1", "b864": "864b1", "c864": "864c1"}


def require(condition, detail):
    if not condition:
        raise ValueError(f"Exponent-26 Lean scope mismatch: {detail}")


def source_rows(text):
    section = text.split("namespace BakerBeal.Reduction.EvenFourthCube\n", 1)[1]
    section = section.split("\nend BakerBeal.Reduction.EvenFourthCube", 1)[0]
    cap, = re.findall(r"^def baseCap : ℕ := (\d+)$", section, re.MULTILINE)
    table, = re.findall(r"^def rows : List Row := (\[\n.*?\n\])$", section,
                       re.MULTILINE | re.DOTALL)
    table = re.sub(r"\.(a864|b864|c864)\b", lambda match: repr(TARGETS[match[1]]), table)
    entries = literal_eval(table.replace("⟨", "(").replace("⟩", ")"))
    rows = {(target, twist, line): (totals72, fields)
            for target, twist, line, totals72, fields in entries}
    require(len(rows) == len(entries), "duplicate Frey row")
    return int(cap), rows


def check_field(row, prime, mask, field):
    label, twist, _ = row
    admissible = REPLAY["allowed_total_classes"](field, 26, label, twist, prime)
    expected = sum(1 << residue for residue, cls in enumerate(field[1]) if cls in admissible)
    require(mask >> prime == 0 and mask & expected == expected,
            (row, prime, "powered total mask omits a replay residue or exceeds the modulus"))
    return mask != expected


def find_surviving_base(cap, sign, totals72, tests):
    """Walk every positive original base with this fixed sign and Frey row."""
    for w in range(2, cap + 1):
        if sign * pow(w, 26, 72) % 72 in totals72 and all(
                (mask >> (sign * pow(w, 26, q) % q)) & 1 for q, mask in tests):
            return w
    return None


def verify(source):
    cap, rows = source_rows(source.read_text(encoding="utf-8"))
    expected = {(label, twist, line): totals72
                for (_, label, twist, line), totals72 in AUDIT["fns_rows"]((13,)).items()}
    require(rows.keys() == expected.keys(), "fixed Frey row roster")
    require(cap == AUDIT["root_floor"](2**198 - 1, 26 - 12), "inclusive original-base cap")
    eligible = set(AUDIT["primes_through"](1009)) - {2, 3, 13}
    fields = {}
    count, widened = 0, 0
    for row, (totals72, tests) in rows.items():
        require(totals72 == sorted(expected[row]), (row, "powered totals modulo 72"))
        moduli = {q for q, _ in tests}
        require(len(moduli) == len(tests) and moduli <= eligible, (row, "auxiliary primes"))
        for q, mask in tests:
            if q not in fields:
                fields[q] = AUDIT["trace_bank"](q)
            widened += check_field(row, q, mask, fields[q])
            count += 1
        for sign in (-1, 1):
            witness = find_surviving_base(cap, sign, totals72, tests)
            require(witness is None, (row, sign, "surviving base", witness))
    return {"unsigned_rows": len(rows), "signed_rows": 2*len(rows),
            "base_cap": cap, "row_base_combinations": 2*len(rows)*(cap - 1),
            "trace_masks": count, "widened_masks": widened, "primes": sorted(fields)}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, default=LEAN)
    print(json.dumps(verify(parser.parse_args().source), sort_keys=True))
