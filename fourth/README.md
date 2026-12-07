# The fourth power, the cube, and the eleventh power

The manuscript proves the exclusion of \(u^4+v^3=c^{11}\) under the strict Baker inequality on the three absolute powered terms. The published modular reduction and the outer conductor-\(864\) searches leave the two twists attached to \(864\mathrm b1\). These have the same line field. The article derives the local and global conditions in this field, and Lean proves the repeated division and torsion-correction step.

## Running the checks

Use Python 3, PARI/GP with the two-argument `bnfcertify` interface, SageMath and a C++17 compiler. All inputs are supplied. Run from this directory and choose a new output directory.

~~~sh
python3 -I -B verify.py --output /tmp/fourth-replay
~~~

The verifier finds `gp` and `sage` on `PATH`. Use `--gp /path/to/gp` or `--sage /path/to/sage` to select an executable. With Sage available directly in Python, use `--sage-python /path/to/python`. Set `CXX` to select a compiler. Omitting `--output` runs the same checks in a temporary directory. Assertions must be enabled.

The last line is “All fourth-power certificate checks passed.” Each component writes separate stdout and stderr logs under the chosen output directory. The nine-stage run took 2 min 34 s on x86-64 Linux and wrote 76 KiB of logs. The reference environment is Python 3.12.3, PARI/GP 2.19.0, SageMath 10.9 and GCC 13.3.0. These are tested versions. The nine proof stages and four historical diagnostics are listed in [verified.json](verified.json).

## Checks

| Files | Scope |
| --- | --- |
| fixed_rows.py, fixed_rows_reference.py, b_characteristic5.py | Enumerate the 19 necessary non-CM assignments, check all 22 auxiliary prime rows and the four characteristic-eleven survivor rows, then check the characteristic-five conditions on both \(864\mathrm b1\) twists. The good pairs for twist \(2\) have only \((u,v)=(0,3)\) and \(j=3\) modulo \(5\). The proof uses the published exclusion of the CM targets for nonzero primitive solutions. |
| b_class.gp, b_input.json | Construct the degree-\(12\) field, check the \(S\)-units and local degrees, and certify that the class group is a quotient of a group of order two. |
| b_isogeny.gp | Verify the two split multiplicative fibre types, the torsion point, the rational Kummer function and the exact formal series for \(5\)-multiplication and translation. |
| b_check.py | Verify the line-field specialization, the \(378\) representative pairs covering \(432\) local assignments, their Kummer images, the one surviving pair, and the nonzero tangent obstruction. |
| height.py, a_sweep.py, c_low.py, c_sweep.py | Recompute the signed height bounds, the necessary local constraints and both complete outer-row exclusions. The upper \(864\mathrm c1\) sweep consumes the freshly computed height record for all three placements. It checks every surviving \((k,r)\), the strict loss bound and the least eligible prime before using a squarefree \(c\). Both \(864\mathrm c1\) sweeps recompute the scalar trace, fixed-abscissa degree and permitted fibre at \(577\) through `prime_tables.py` and `scalar.gp` before applying \(c^{48}\equiv1\pmod{577}\). |

The `b-class` stage calls `bnfinit` to compute a candidate class group of order two and requires `bnfcertify(K,1)` to return `1`. This certifies the quotient claim unconditionally and suffices to exclude \(5\)-torsion in the class group. The class and local stages check Jaswal's eight \(S\)-unit coefficient vectors, transcribed in `b_input.json`. The manuscript derives the needed specialization. [PARI/GP certification documentation](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#bnfcertify) · [Published modular reduction](https://doi.org/10.1112/S0010437X19007693)

The independent assignment check combines the square cells of the
published Tables 1–3, using the symplectic criteria of Theorem 5.1 and
Lemmas 5.2–5.3 at \(p=11\). It counts the finite-field fibres by
quadratic character sums. The two line-1 assignments of
\(54\mathrm a1\) are required in the initial roster. Across all
19 assignments the first rejecting primes are 5, 7, 13 and 17, with
respective counts 3, 8, 2 and 2. The other four assignments each have
ten good residue pairs in characteristic eleven, all with nonzero
coordinates. Run `python3 -I -B fixed_rows_reference.py` from this
directory for the independent record, or `python3 -I -B
test_replay_coverage.py` for the omission checks. Both commands use
the Python standard library. [FNS Tables 1–3 and §7.1](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf)

The replay checks a result for each of the nine stages. The
\(864\mathrm b1\) local output covers both characteristic-five twists,
the five étale residue discs and the ramified disc, reporting 378
representative pairs for the 432 assignments. For the height bounds
the driver checks the full ordered \((k,r)\) set in each placement and
at each height used in the comparisons. The scalar scan checks 903
target traces and all nine applicable fixed-abscissa degree tests.

The `a_sweep.py` check for \(864\mathrm a1\) verifies the native endpoints
\(1<|c|\le 12536838646\). The wheel admits 2,160 residue classes per sign
modulo \(12252240\). The Python driver counts the representatives of each
class by integer division and compares them with the native visits before
the remaining congruence filters. This gives 2,210,175 positive visits and
2,210,174 negative visits.

For the lower \(864\mathrm c1\) interval, `verify.py` requires
\(1<|c|\le2^{42}\) and 720 classes per sign modulo the same period.
The wheel visits 258,450,169 positive and 258,450,168 negative entries
before the remaining filters. The nodal test leaves 27 of the 670
preliminary candidates. The checker requires exactly one negative
fixed-base score for each of those 27 signed values. The largest upper
score is \(-1.836735\) after rounding upwards.

The upper `c_sweep.py` search checks the number of signed candidates
visited after the two initial congruences, \(c\equiv9\pmod {16}\) and
\(c\equiv3\pmod {13}\). With five prime factors it requires 5,266,781
positive and 5,265,862 negative visits. With six it requires 131 positive
and 137 negative visits. The separate magnitude totals count absolute
values before these two congruences.
For each later prime filter the checker records the number of inputs
and passes and verifies that the inputs are exactly the passes of
the preceding filter.

To reproduce the row at 577 on its own, run

~~~sh
gp -fq -s 256M <<'GP'
read("scalar.gp");
q = 577; d = 2; E = t1121_curve(24, -16, q); tr = ellap(E, q);
print([tr, t1121_fixed_degree(E, q, tr), t1121_zero_allowed(q, d, tr), t1121_classes(q, d, tr)]);
GP
~~~

The output is `[3, 60, 0, [[382, 1, 3, 1]]]`. It gives the target
trace, the fixed-abscissa degree, the nodal flag and the singleton
list of matching good classes for this row.

## Source of the historical code

The directory `jaswal/` contains 45 unmodified files from Manvir Jaswal's *Programs and data for “New exponents for the generalized Fermat equation \(x^2+y^3=z^n\)”*, version 1.0, dated 1 October 2026. They are redistributed under Creative Commons Attribution 4.0 International. [Versioned Zenodo deposit](https://doi.org/10.5281/zenodo.23088537) · [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/legalcode)

`field_models.py` reads `jaswal/output/fields11_data.gp` and `all_five.py` runs selected upstream programs on a work copy for the historical diagnostics. The archive copy also preserves `jaswal/scripts/cl11_grh.gp` for provenance. The proof replay invokes the local checker files listed above, using `b_class.gp` for the class group and `b_input.json` for its coefficient data.

For a byte comparison, obtain `generalized-fermat-2-3-n-data.zip` from the versioned deposit. Its SHA-256 is `7c7c18e4cc8e05d0bff32d420defa9deda1f17548ef671ebd68c4530495c12c6`. From this directory compare the retained files directly with the corresponding ZIP members.

~~~sh
python3 -I -B - /path/to/generalized-fermat-2-3-n-data.zip <<'PY'
from pathlib import Path
from sys import argv
from zipfile import ZipFile

root = Path("jaswal")
prefix = "generalized-fermat-2-3-n-data/exponents-11-17-19/p11/"
files = sorted(path for path in root.rglob("*") if path.is_file())
assert len(files) == 45
with ZipFile(argv[1]) as archive:
    for path in files:
        member = prefix + path.relative_to(root).as_posix()
        assert path.read_bytes() == archive.read(member), member
print("45 archive members match byte for byte.")
PY
~~~
