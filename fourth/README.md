# Section 4 and Appendix A · Signature (3,4,11)

Run from the supplement root.

```sh
make fourth WORK=.replay/fourth
```

The nine arithmetic checks cover the signed equation \(u^4+v^3=c^{11}\) under Baker’s strict upper bound. They check the fixed modular assignments, the line-field descent on the two \(864\mathrm b1\) twists and the signed searches on the outer \(864\mathrm a1\) and \(864\mathrm c1\) rows. The driver reads the literal data in `formal/BakerBeal.lean`. Run `make formal` for the kernel check. The Lean guide maps the arithmetic to its proof inputs. [Lean guide](../formal/README.md#section-4-and-appendix-a) · [Frey assignment and conductor check](../reduction/fns-assignment.md) · [Historical five-field diagnostics](provenance/README.md)

The replay uses Python, PARI/GP with the two-argument `bnfcertify` interface, SageMath and a C++17 compiler. Set `FOURTH_GP` or `GP` for a custom GP executable, `SAGE_PYTHON` for a SageMath interpreter, and `CXX` for a compiler. Keep Python assertions enabled. Logs go to `WORK/fourth-*/logs/` and the command ends with “Completed the fourth verification.”

To invoke the section runner directly, run from the supplement root and choose a new output directory.

```sh
python3 -I -B fourth/verify.py --output /tmp/fourth-replay
```

The direct runner accepts `--gp /path/to/gp` and either `--sage /path/to/sage` or `--sage-python /path/to/python`. Omitting `--output` uses a temporary directory. The reference replay took 2 min 34 s on x86-64 Linux, using Python 3.12.3, PARI/GP 2.19.0, SageMath 10.9 and GCC 13.3.0. [Recorded stage results](verified.json)

## Checks

| Files | Scope |
| --- | --- |
| fixed_rows.py, fixed_rows_reference.py, b_characteristic5.py | Enumerate the 19 necessary non-CM assignments, check all 22 auxiliary prime rows and the four characteristic-eleven survivor rows, then check the characteristic-five conditions on both \(864\mathrm b1\) twists. The good pairs for twist \(2\) have only \((u,v)=(0,3)\) and \(j=3\) modulo \(5\). The proof uses the published exclusion of the CM targets for nonzero primitive solutions. |
| b_class.gp, b_input.json | Construct the degree-\(12\) field, check the \(S\)-units and local degrees, and certify that the class group is a quotient of a group of order two. |
| b_isogeny.gp | Verify the two split multiplicative fibre types, the torsion point, the rational Kummer function and the exact formal series for \(5\)-multiplication and translation. |
| b_check.py | Verify the line-field specialization, the \(378\) representative pairs covering \(432\) local assignments, their Kummer images, the one surviving pair, and the nonzero tangent obstruction. The replay compares the exact field and unit polynomials, each root and character pair, the ordered generator rows, torsion vectors, tangent and annihilator with the literal Lean data. |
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
coordinates. From the supplement root, run `python3 -I -B fourth/fixed_rows_reference.py`
for the independent record or `python3 -I -B fourth/test_replay_coverage.py`
for the coverage and Lean-data checks. Both commands use the Python
standard library. [FNS Tables 1–3 and §7.1](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf)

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
`Fourth.ASieve.signed_search_iff` verifies that the dyadic and ternary
conditions and the 48 trace filters leave exactly \(c=-11793830797\).
Its CRT certificate uses 26 of these primes to exclude all other signed
values. Explicit residue pairs verify the survivor at all 48 primes.
Lean proves the terminal trace 57,804 at the prime 1,684,832,971 in
`Fourth.TerminalTrace.exact_trace`. PARI/GP independently recomputes that
trace during the replay.

For the lower \(864\mathrm c1\) interval, `verify.py` requires
\(1<|c|\le2^{42}\) and 720 classes per sign modulo the same period.
The wheel visits 258,450,169 positive and 258,450,168 negative entries
before the remaining filters. The nodal test leaves 27 of the 670
preliminary candidates. The checker compares their ordered signed values
with `Fourth.cLowShortlist` in Lean and requires one negative fixed-base
score for each. The largest upper score is \(-1.836735\) after rounding upwards.

The upper `c_sweep.py` search checks the number of signed candidates
visited after the two initial congruences, \(c\equiv9\pmod {16}\) and
\(c\equiv3\pmod {13}\). With five prime factors it requires 5,266,781
positive and 5,265,862 negative visits. With six it requires 131 positive
and 137 negative visits. The separate magnitude totals count absolute
values before these two congruences.
For each later prime filter the checker records the number of inputs
and passes and verifies that the inputs are exactly the passes of
the preceding filter.

## The central row in Lean

`Kummer.FibreModel` records the \(X_0(11)\) fibre polynomial and the factor
order at the two places above 5. Lean checks the elimination identity,
irreducibility of the degree-12 fibre modulo 17, the distinct sextic
factors modulo 5 and the two cubic factors of the ramification centre.
The root lists are exhaustive in each degree-six residue field. Lean
checks the 132 lifts modulo 25 and the two quadratic characters at
each of the twelve ramified centres.

`Kummer.known_branches_of_specialization` combines the checked local
characters in both factor orders. Of the 378 representative pairs,
only the pair in the disc \(j\equiv1\pmod{25}\) survives. The two
abscissae are the reductions of the known point. `UnitCharacterArithmetic`
checks the 16 local evaluations of the eight unit representatives,
both torsion coordinates and both tangent coordinates. The checked
rank-eight argument gives injective restriction and determines its image
from the dimension bound and the eight unit classes.

`Fourth.LineFieldInput` uses FNS to identify the actual specialized line
field. It supplies the class space and maps from the global isogeny
descent, the identification of the geometric local points with the
checked lifts, and the formal first-depth argument on the known branches.
`CentralTorsion.checked_model` checks the point of order five, its
reduction at 5, the Vélu coefficients, and the discriminants and node at 11.
`residue_point_count` verifies the 15,680 points on each actual
degree-six residue field. `residue_fifth_torsion` identifies the
subgroup killed by five with the subgroup generated by the reduced point.
The isogeny construction and the passage to the p-adic groups use the
source quotient theorem and the local isogeny formulas. [Vélu, §3](https://aghitza.github.io/publications/translation-velu.pdf#page=3)

`CentralKummerTail` checks the norm, the value at the inverse torsion point
and the normalization in the formal parameter. In the quotient modulo 25,
putting \(t=5z\) gives the unit digit \(z\) modulo 5. `CentralFormalFive`
checks the invariant differential to order two and derives the coefficients
\((5,0,40)\) of the native multiplication jet from the formal-log identity.
The source supplies the analytic formal group and the identification with
the local Kummer class. [Isogeny and local arithmetic replay](b_isogeny.gp) · [Class-group certification](b_class.gp)

SageMath independently evaluates all roots and character pairs in
`b_check.py`. [Written argument, §§4.1–4.4](https://hexagonmath.org/pdf/2612.00637v3#page=21)

## Lean certificates

- `OuterHeight.OuterRow.rawTable` records allowed prime positions for
  \(864\mathrm a1\) through 601 and \(864\mathrm c1\) through 701. The
  mask has one bit each for the fourth base, cubic base and eleventh
  base, in that order. The ordinary trace table covers primes at least
  5 through each cap, with 11 handled separately. Lean derives the
  effective masks using additional local inputs at 3 and 181. All
  positions are available above each cap. The native replay compares
  the raw masks with independently regenerated ordinary traces and
  checks the longer trace and scalar bank through 2003.
- The height proof takes the smallest eligible primes from the union of
  the supports, the two summand supports and the eleventh-base support.
  It checks the rounded logarithms against exact rational bounds.
  `OuterHeight.OuterRow.height_bound` checks the finite comparisons for up to
  45 and 57 distinct factors, respectively. A decreasing padded
  primorial score excludes every larger support. The strict bounds are
  \(H<2^{369}\) and \(H<2^{537}\). The native replay also checks the sharper
  placement-specific bounds and uses its height record to justify the
  restriction to five or six factors. In the large C interval, the Lean
  estimates give five or six prime factors on \(c\) and
  \(|uvc|<7\operatorname{rad}(|uvc|)\). [Independent height replay](height.py)
- The A source input `OuterHeight.AThreeAdicType` lists the two
  ternary lines for the target in FNS Table 2. Because \(a=u^2\), only
  the second line can occur. It gives \(3\nmid uv\). [FNS Tables 2–3](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=9)
- For C, `GoodReductionAt181` specializes the torsion comparison after
  twisting both good models by 2 and taking fifth-Frobenius invariants.
  If \(181\mid v\), the ordinary trace forces the constant coefficient
  of the good Frey model into the sixth-power class of 37. The
  common twist preserves the equivariant comparison. After the twist,
  the Frey coefficient has the form \(115s^6\) and the change
  \((x,y)\mapsto(s^2x,s^3y)\) identifies it with the normalized axis.
  Over \(\mathbb F_{181}[t]/(t^5-2)\), Lean checks the field and the
  point orders and finds 11 points killed by 11 on the target and at
  least 121 on the axis. This gives \(181\nmid v\).
- In the lower C interval, the signed CRT certificate checks the full
  interval and obtains 670 candidates from the trace and 577 filters.
  Point-order witnesses at divisors of the candidates give 643 nodal
  exclusions. Lean verifies the 27 remaining factorizations and
  bounds their fixed-base scores using five intervals of base
  magnitudes. [Independent lower search](c_low.py)
- In the upper C interval, Lean excludes every six-factor product
  in the height range. Its certificate needs only primes through
  4,879, since the product of the five preceding factors is at least
  \(37\cdot67\cdot317\cdot347\cdot373\). For five factors, the checked sieve gives only \(c=490039210732009\). The terminal nodal check at 3067 then eliminates it.
  The five-factor certificate splits into the three divisibility cases
  at 37 and 67. It pulls the checked C residue masks back to the signed
  quotient by 37, 67 or 2,479, then checks the corresponding CRT blocks.
  The fourth prime is at most 25,130. An exact greatest-common-divisor
  test for the first four prime factors leaves 35 signed candidates.
  The final factorizations leave the stated value.
  [Independent upper search](c_sweep.py)
- At 577, `At577.FrobeniusGeometricInputs` supplies the torsion-root
  identification and the good-reduction transfer to the Frey curve.
  Lean checks the division polynomial of the target and derives that
  tenth Frobenius fixes its 11-torsion. The corresponding determinant
  and trace on Frey 121-torsion force the scalar modulo 11 and the
  trace congruence modulo 121. The kernel checks the resulting condition
  \(c^{48}=1\) in the residue field. The PARI/GP replay also verifies the
  finer invariant-382 selection. [Good-reduction specialization, AEC VII.3–4](https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf#page=213)

To reproduce the row at 577 on its own, run from `fourth/`.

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
