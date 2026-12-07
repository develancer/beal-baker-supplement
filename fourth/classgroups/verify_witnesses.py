"""Verify the archived ideal generators, the table-15 bounds, and global fifth roots offline."""
from collections import Counter
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Run this checker with Python assertions enabled.")

from flint import arb, ctx, fmpq, fmpq_mat, fmpq_poly, fmpz_poly, nmod_poly

LABELS = ("54a1", "96a1", "864a1", "864b1", "864c1")
TABLE15 = dict(zip(LABELS, (13085492, 6254350, 5688776, 886518, 2527361)))
ROOT = Path(__file__).resolve().parent


def iter_list(block):
    for row in block.splitlines():
        p, f, e, tag, phi = row.split(" ", 4)
        yield int(p), int(f), int(e), tag, tuple(json.loads(phi))


def rational_polynomial(coeffs):
    return fmpq_poly([fmpq(v) for v in coeffs])


def poly_eval_mod(f, a, modulus):
    value = fmpq_poly([])
    for c in reversed(f.coeffs()):
        value = (value * a + c) % modulus
    return value


def globals_check(label, F, aux):
    mats = json.loads(Path(f"units-r2-{label}/stdout").read_text())
    gens = []
    for row in Path(f"source/sunits_{label}.txt").read_text().splitlines():
        _, den, nums = row.split(" ", 2)
        gens.append(fmpq_poly(json.loads(nums), int(den)))
    C = mats["primary_to_secondary_columns"]
    image = rational_polynomial(mats["secondary_field_generator_in_primary_power_basis"])
    roots = list(map(rational_polynomial, aux["fifth_roots_secondary_over_primary_power_basis"]))
    with ZipFile("source/bases.zip") as z:
        alt = z.read(f"p11/second-compute/global_{label}.txt").decode().splitlines()
    G = rational_polynomial(next(s[6:-1].split(", ") for s in alt if s.startswith("fpol [")))
    assert poly_eval_mod(G, image, F) == 0
    col = 0
    for s in alt:
        if not s.startswith("gen ["):
            continue
        a = poly_eval_mod(rational_polynomial(s[5:-1].split(", ")), image, F)
        b = roots[col] ** 5 % F
        for row, u in enumerate(gens):
            e = C[row][col]
            assert 0 <= e < 5
            b = (b * u ** e) % F
        assert b == a
        col += 1
    assert len(roots) == col == len(gens)
    return col


def prove_R(label, norms, field_discriminant):
    ctx.prec = 192
    X = 100000
    c = arb(X).log()
    # Evaluate the triangular kernel exactly except for the positive odd-series
    # tail T=2 sum_(m odd) (c/m+1/m^2)/X^m, keeping only m=1 for a lower bound.
    real = 4 * (arb(2).log() - (1 + arb(1) / X).log()) / c
    complex_part = (arb.pi() ** 2 / 4 - 2 * (c + 1) / X) / c - (arb(X - 1) / (X + 1)).log()
    R = 2 + 12 * (arb.const_euler() + (4 * arb.pi()).log()) - arb(abs(field_discriminant)).log()
    R -= real + 12 * complex_part
    nterms = 0
    for delta, multiplicity in Counter(norms).items():
        l = arb(delta).log()
        t, m = delta, 1
        while t < X:
            nterms += multiplicity
            R += multiplicity * 4 * l * (1 - m * l / c) / (t + 1)
            t *= delta
            m += 1
    assert R > arb(TABLE15[label]) / 1000000 > 0
    return nterms, str(R)


def basis_change(F, theta, B):
    C = []
    elt = fmpq_poly([1])
    for _ in range(12):
        C.append([elt[j] for j in range(12)])
        elt = elt * theta % F
    return fmpq_mat(C).transpose().inv() * B


def residue(coords, prime, phi, modulus=None):
    p = prime if modulus is None else modulus
    values = [int(v.p) * pow(int(v.q), -1, p) % p for v in coords]
    if len(phi) == 2:
        t = -phi[0] % p
        total = 0
        for u in reversed(values):
            total = (total * t + u) % p
        return total
    assert modulus is None
    return nmod_poly(values, p) % nmod_poly(list(phi), p)


def check_field(label, z, work, summary, aux):
    fields = dict(s.split(" ", 1) for s in Path("source/coeffs.txt").read_text().splitlines())
    F = fmpq_poly(json.loads(fields[label]))
    fint = fmpz_poly(json.loads(fields[label]))
    fielddisc = int(fint.resultant(fint.derivative()))
    bases = []
    for row in Path("source/zk.txt").read_text().splitlines():
        name, den, nums = row.split(" ", 2)
        if name == label:
            bases.append(fmpq_poly(json.loads(nums), int(den)))
    B = fmpq_mat([[b[i] for b in bases] for i in range(12)])
    fielddisc *= B.det() ** 2
    d = summary[label]
    disc_target = d["sign"]
    for p, e in d["dK"].items():
        disc_target *= int(p) ** int(e)
    assert fielddisc == disc_target and d["r1"] == 2
    primes = list(iter_list(z.read(f"primes_{label}.txt").decode()))
    fresh = list(iter_list((work / f"primes_indep_{label}.txt").read_text()))
    assert sorted(primes) == sorted(fresh) and len(set(primes)) == len(primes) == d["count"]
    transforms = {int(p): basis_change(F, fmpq_poly(nn, den), B) for p, (den, nn) in d["thetas"].items()}
    lines = z.read(f"relations_{label}.txt").decode().splitlines()
    q_idx, q = None, None
    if lines[0].startswith("Q0 "):
        q_idx = int(lines.pop(0)[3:])
        q, f, e, tag, phi0 = primes[q_idx - 1]
        assert tag == "f" and (f, e) == (1, 1) and len(phi0) == 2 and phi0[1] == 1
        r = -phi0[0] % q
        assert int(fint(r)) % q == 0 and int(fint.derivative()(r)) % q != 0
        r_lift = (r - int(fint(r)) * pow(int(fint.derivative()(r)), -1, q ** 2)) % q ** 2
        assert int(fint(r_lift)) % q ** 2 == 0
    assert len(lines) == len(primes)
    counts = [0, 0, 0]
    norms = []
    for index, (prime, line) in enumerate(zip(primes, lines), start=1):
        ordinal, choice, *coeff = map(int, line.split())
        p, f, _, tag, phi = prime
        assert ordinal == index and choice in (0, 1, 2) and len(coeff) == 12
        assert choice == 0 or q is not None
        assert (choice == 2) == (index == q_idx)
        vec = fmpq_mat(12, 1, coeff)
        standard = B * vec
        alpha = fmpq_poly([standard[j, 0] for j in range(12)])
        norm = abs(F.resultant(alpha))
        target = p ** f * (q if choice != 0 else 1)
        assert norm == target
        basis_at_p = standard if tag == "f" else transforms[p] * vec
        assert not residue([basis_at_p[j, 0] for j in range(12)], p, phi)
        if choice == 1:
            assert index != q_idx and not residue(alpha.coeffs(), q, phi0)
        if choice == 2:
            assert not residue(alpha.coeffs(), q, (-r_lift, 1), q ** 2)
        counts[choice] += 1
        norms.append(p ** f)
    nterms, margin = prove_R(label, norms, int(fielddisc.p))
    nroots = globals_check(label, F, aux)
    print(label, "HNF-free ideal certificates", counts, "prime-power terms", nterms,
          "certified lower estimate", margin, "fifth root identities", nroots, flush=True)


def main():
    aux = {rec["field"]: rec for rec in map(json.loads, Path("auxiliary-global/stdout").read_text().splitlines())}
    with ZipFile("class-witnesses.zip") as z, tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        (work / "primes_indep.py").write_bytes(z.read("primes_indep.py"))
        for fname in ("zk.txt", "coeffs.txt"):
            shutil.copy(ROOT / "source" / fname, work)
        subprocess.run([sys.executable, "-I", "-B", "primes_indep.py", "100000"],
                       cwd=work, stdout=subprocess.DEVNULL, check=True)
        summary = json.loads((work / "dK_summary.json").read_text())
        assert summary == json.loads(z.read("dK_summary.json"))
        for label in LABELS:
            check_field(label, z, work, summary, aux[label])
    print("OFFLINE WITNESS CHECK PASSED", flush=True)


if __name__ == "__main__":
    main()
