"""Rebuild the FNS row masks and independently enumerate the signed intervals."""

import argparse
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
FNS = run_path(str(HERE.parent / "fourth-cube-cartans" / "audit.py"))
MARKS = (11, 13)
CM = {"27a1", "288a1"}
PILOT_BOUND = 4096
ELEVEN_BOUND = 2**35


def key(label):
    return ":".join(map(str, label))


def signed_mask(mark, label, twist, prime, bank):
    character, classes, good_traces, target_traces, node = bank
    target = target_traces[label] * character[twist % prime] % mark
    assert not good_traces[0]
    permitted = {
        value_class for value_class, traces in enumerate(good_traces) if value_class
        and any(trace % mark == target for trace in traces)
    }
    if node * (prime + 1) % mark == target:
        permitted.add(0)
    return {base for base in range(prime) if classes[pow(base, mark, prime)] in permitted}


def support_caps(path, triples):
    inputs = json.loads(path.read_bytes())["rows"]
    assert set(inputs) == {key(triple) for triple in triples}, "P7337 model and twist inventory"
    caps = {}
    for mark, label, twist in triples:
        charts = inputs[key((mark, label, twist))]["charts"]
        summands = [(row[0], row[1]) for row in charts]
        assert summands == [(3, 4), (3, mark), (4, mark)]
        for _, _, height, cap, _ in charts:
            assert 0 < height <= 1024 and cap > 0
            assert cap**mark < 2**height <= (cap + 1)**mark
        caps[mark, label, twist] = ELEVEN_BOUND if mark == 11 else max(row[3] for row in charts)
    return caps


def arithmetic_controls(search):
    FNS["crt_controls"]()
    for endpoint in (-ELEVEN_BOUND, ELEVEN_BOUND):
        rules = {q: {endpoint % q} for q in (1009, 1013, 1019, 1021)}
        assert search(ELEVEN_BOUND, rules) == [endpoint]
        assert search(ELEVEN_BOUND - 1, rules) == []


def verify(caps_path, through):
    search = FNS["merge_and_search"]
    arithmetic_controls(search)
    initial = FNS["fns_rows"](MARKS)
    rows = {row: values for row, values in initial.items() if row[1] not in CM}
    cm_excluded = sorted(key(row) for row in initial.keys() - rows.keys())
    settings = {row[:3] for row in rows}
    masks = {triple: {} for triple in settings}
    for q in FNS["primes_through"](through):
        if q < 5:
            continue
        bank = FNS["trace_bank"](q)
        for triple in settings:
            if q != triple[0]:
                masks[triple][q] = signed_mask(*triple, q, bank)

    # At seven the same raw node trace 8 matches for 864b1, twist 2, at 11,
    # and fails for 864b1, twist -6, at 13. Zero belongs only to a nodal mask.
    assert 0 in masks[11, "864b1", 2][7]
    assert 0 not in masks[13, "864b1", -6][7]
    obstruction = {
        triple: next((q for q, allowed in rules.items() if q <= 97 and not allowed), None)
        for triple, rules in masks.items()
    }
    kept = {triple for triple, q in obstruction.items() if q is None}
    caps = support_caps(caps_path, kept)
    pilot = through == 97
    result = {}
    details = {"cm_excluded": cm_excluded, "small_prime_obstructions": {}, "masks": {}}
    for row, values in sorted(rows.items()):
        triple = row[:3]
        if triple not in kept:
            details["small_prime_obstructions"][key(row)] = obstruction[triple]
            continue
        cap = PILOT_BOUND if pilot else caps[triple]
        mark = row[0]
        rules = {72: {c for c in range(72) if pow(c, mark, 72) in values}, **masks[triple]}
        hits = search(cap, rules)
        assert hits == sorted(set(hits)) and all(2 <= abs(c) <= cap for c in hits)
        if pilot:
            direct = [c for c in range(-cap, cap + 1) if abs(c) >= 2
                      and all(c % q in allowed for q, allowed in rules.items())]
            assert hits == direct, row
        result[key(row)] = {"cap": cap, "witnesses": hits}
        details["masks"][key(row)] = {"W_mod72": sorted(values),
                                      "allowed_base_residues": {q: sorted(v) for q, v in rules.items()}}
    return {"through": through, "phase": "pilot" if pilot else "full", "rows": result,
            "checked_labels": sum(2 * (row["cap"] - 1) for row in result.values())}, details


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps", type=Path, help="P7337 exact height and base cap result")
    parser.add_argument("--through", type=int, choices=(97, 1009), default=1009)
    parser.add_argument("--details", type=Path, help="new file for the independently recovered residue masks")
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run with arithmetic assertions enabled")
    result, details = verify(args.caps, args.through)
    if args.details:
        with args.details.open("x") as output:
            json.dump(details, output, sort_keys=True, separators=(",", ":"))
            output.write("\n")
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
