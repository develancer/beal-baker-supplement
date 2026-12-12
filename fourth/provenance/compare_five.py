"""Compare the five disc partitions, the ten tangent tests and both auxiliary sieves."""

import ast
from fractions import Fraction
import json
from pathlib import Path
import re
import sys


LABELS = {"54a1": "54a1", "96a1": "96a1", "864a1": "864a1b", "864b1": "864b1", "864c1": "864c1b"}
KNOWN = {
    "54a1": ["9261/8", "-132651/2", "-1167051/512"],
    "96a1": ["21952/9", "7301384/3", "97336/81", "140608/3"],
    "864a1": ["-216"], "864b1": ["-13824"], "864c1": ["1536"],
}


def log(folder, job):
    path = folder / job
    assert json.loads((path / "process.json").read_text())["exit_code"] == 0
    assert (path / "stderr").stat().st_size == 0
    return (path / "stdout").read_text()


def normalize(label):
    match = re.search(r"eps\s*=\s*(\d+),?\s+r\s*=\s*(\d+)", label)
    if match:
        return f"B/{match[1]}/{match[2]}"
    return "A/" + re.search(r"j\s*=\s*(\d+)", label)[1]


def pari_rows(output):
    result = {}
    for line in output.splitlines():
        if line.strip().startswith('["'):
            label, admissible, in_mu, _in_five = ast.literal_eval(line.strip())
            key = normalize(label)
            assert key not in result
            result[key] = [admissible, in_mu]
    return result


def flint_rows(output):
    result = {}
    for line in output.splitlines():
        if line.startswith("  disc "):
            match = re.search(r"admissible tuples (\d+), in image: (\d+)$", line)
            key = normalize(line)
            assert key not in result
            result[key] = [int(match[1]), int(match[2])]
    return result


def sections(output):
    return dict(re.findall(r"^== (\w+) ==(.*?)(?=^== |\Z)", output, flags=re.DOTALL | re.MULTILINE))


def main(folder):
    disc = sections(log(folder, "disc-python"))
    gp_points = log(folder, "points-gp")
    py_points = log(folder, "points-python")
    exported = log(folder, "known-data")
    units = log(folder, "global")
    assert gp_points.count("lemma applies: 1") == 10
    assert gp_points.count("Sel^psi(A/K) = 0: 1") == 5
    assert exported.count("dlog/dj agrees with chain rule 1") == 10
    assert exported.count("(valuation 0 at every prime not above 11): 1") == 5
    assert units.count("S-unit check: 1") == 5
    fibre = re.findall(r"(\d+) K_v-points over j0 .*?other points with the same class: (\d+)",py_points)
    assert len(fibre) == 22 and sum(int(n)-1 for n,_ in fibre) == 189 and all(k == "0" for _,k in fibre)
    assert set(disc) == set(LABELS)
    table = {}
    for label, suffix in LABELS.items():
        first = pari_rows(log(folder, "disc-gp-" + suffix))
        second = flint_rows(disc[label])
        residues = {"54a1": 2, "864a1": 4}.get(label, 1)
        keys = {f"A/{j}" for j in range(residues, 25, 5)}
        if residues == 1:
            keys |= {f"B/{w}/{s}" for w in (1, 2) for s in (1, 2, 5)}
        assert set(first) == keys and first == second
        survivors = [line for line in disc[label].splitlines() if "survivor in" in line]
        known = []
        extra = []
        for line in survivors:
            matches = re.findall(r"Fraction\((-?\d+), (\d+)\), True", line)
            if matches:
                assert len(matches) == 1
                known.append(str(Fraction(*map(int, matches[0]))))
            else:
                assert "same class vector): []" in line
                extra.append(normalize(line))
        assert sorted(known) == sorted(KNOWN[label])
        assert extra == {"96a1": ["A/11"], "864a1": ["A/14"]}.get(label, [])
        table[label] = {"discs": first, "classes_known": known, "classes_extra": extra}
        for j in known:
            pat = rf"\('{label}', '{j}', '(I\.a|II)', True, True, True, True\)"
            assert re.search(pat, py_points)
    totals = [tuple(map(sum, zip(*row["discs"].values()))) for row in table.values()]
    assert totals == [(55, 3), (576, 5), (500, 2), (576, 1), (576, 1)]
    sieves = {}
    for label, primes in (("864a1", (31, 71)), ("96a1", (191, 311))):
        first, second = (log(folder, "sieve-" + lang + "-" + label) for lang in ("gp", "python"))
        for q in primes:
            g, s = (next(row for row in source.splitlines() if row.startswith(f"l = {q} ")) for source in (first, second))
            assert ("allowed for sigma: 0 []" if label == "864a1" else "tuple [12, 6] -> 0 allowed []") in g
            assert "allowed: 1" in g and "allowed: 0" not in g
            assert "allowed for sigma: 0 []" in s and "method B agrees on squarefree jbar: True" in s
            assert s.count("allowed: True") == len(KNOWN[label]) and "False" not in s
            # The discriminant character counts both y coordinates of each fibre over F_q.
            square = {x*x % q for x in range(1, q)}
            poly = (lambda x: x**3 - 3*x + 6) if label == "864a1" else (lambda x: x**3 + x*x - 2*x)
            trace = -sum((a in square) - (a != 0 and a not in square) for a in (poly(x) % q for x in range(q)))
            assert trace % 11 not in {(q + 1) % 11, (-q - 1) % 11}
            sieves[str(q)] = {"curve": label, "finite_j": [], "trace": trace, "known_controls": len(KNOWN[label])}
    ranks=[int(v) for v in re.findall(r"rank of 5th-power characters: (\d+)",units)]
    assert ranks==[9,8,8,8,8]
    quartic={}
    all_known=[]
    for label,row in table.items():
        four={key:counts for key,counts in row["discs"].items()
              if key.startswith("A/") or key.endswith("/5")}
        known=[name for name in row["classes_known"]
               if Fraction(name).numerator*pow(Fraction(name).denominator,-1,5)%5!=3]
        all_known.extend(known)
        ncases,nsurv=map(sum,zip(*four.values()))
        assert nsurv==len(known)+len(row["classes_extra"])
        quartic[label]=[len(four),ncases,len(known),len(row["classes_extra"])]
    assert list(quartic.values())==[[5,55,3,0],[7,432,2,1],[5,500,1,1],[7,432,1,0],[7,432,1,0]]
    def valuation(n,p):
        exponent=0
        while n%p==0:
            n//=p
            exponent+=1
        return exponent
    possible=[]
    for name in all_known:
        a=Fraction(name)/1728
        if all(valuation(a.denominator,p)%11==0 for p in (2,3)):
            possible.append(a)
    assert possible==[-8]
    local_five = []
    for y,z,target in ((1,23,14),(2,9,11)):
        j = 1728*pow(y,3,25)*pow(z,-11,25) % 25
        assert (1+y**3-z**11) % 25 == 0 and j == target
        local_five.append({"u":1,"y":y,"z":z,"j_mod_25":j})
    assert pow(pow(11,-1,25),4,25) == 11
    print(json.dumps({"disc_table": table,"fourth_power_rows":quartic, "quartic_controls_mod_25":local_five, "admissible": sum(t[0] for t in totals),
                      "survivors_at_five": sum(t[1] for t in totals), "auxiliary": sieves}, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this checker with Python assertions enabled.")
    main(Path(sys.argv[1]))
