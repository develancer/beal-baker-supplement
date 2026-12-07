# The primitive height bound through \(2^{176}\)

Let \(A,B,C\) be positive integers and let \(x,y,z\ge3\) be integers.
If \(A^x+B^y=C^z=H\) and \(\gcd(A,B,C)=1\), then \(H>2^{176}\).
The E1 composition uses the earlier inclusive bound C7187, the
source-qualified reduction C7177 and the complete finite exclusion
in the new band. It retains the precise mathematical dependencies
of C7187 and C7177. [Scope and sources](scope/scope.md)

## Complete finite band

Write \(X=a^5,\ Y=b^q,\ Z=c^s\), with \(s=3,4\), prime
\(11\le q\le176\), \(a,b\ge2\) and \(c\ge1\). In the three
positive charts \(X+Y=Z,\ X-Y=Z,\ Y-X=Z\), the height
\(H\) is \(X+Y,X,Y\), respectively. The strict lower and
inclusive upper cut are \(2^{159}<H\le2^{176}\).

| Target \(s\) | Rectangular pairs | Signed incidences | All-gcd equalities | Primitive equalities | Ordered presentations |
|---:|---:|---:|---:|---:|---:|
| 3 | 3,149,663,669,186,940 | 6,014,027,663,239,838 | 9 | 0 | 348 |
| 4 | 3,149,663,669,186,940 | 6,014,027,663,239,838 | 10 | 0 | 256 |

The full lists have 19 distinct triples of powered values and 604
distinct ordered presentations carrying a permitted mark assignment.
All 19 are nonprimitive. The upper endpoint has no witnesses.
The all-gcd segmented bank retains 896 full slices and every exact
witness. Its 2,149,025,709 exact integer-root brackets and the
reconstruction of all receipts give the E2 catalogue. Signed shifted
progressions independently check the source-qualified primitive
projection in 1,640 slices. Their empty primitive lists agree in
all 72 label rows and all signs. [Full comparison](comparison.json) ·
[All-gcd method and replay](independent/method.md) · [Primitive progression method](forward/result.md)

For cubes the forward domain uses \(\gcd(b,30)=1\). For fourth
powers it requires both high bases \(a,b\) to differ from powers
of two. For both, \(\gcd(a,b)=1\) is equivalent to
\(\gcd(a,b,c)=1\) on an exact equality. The chart-specific modular
tests use C7189 and preserve every primitive candidate of that
domain. Independently counted before the remaining power-residue
tests, those necessary tests retain 1,423,464,512,878,881 signed
cubic incidences and 2,992,795,243,248,112 quartic ones. The
unrestricted segmented scan checks the full intervals, and each
forward row agrees with the exact source-qualified extent. This
gives E3 for the finite source-qualified exclusion.
[Independent source and filter audit](scope/scope.md) · [Per-label forecast](forecast.json)

## Structural controls

The exact overlaps with all 22 new T1083 slices agree. The all-gcd
bank contains all six predicted dyadic mark assignments, the unique
canonical square-total lift at height \(3^{107}\), and the sharp
maximum powered gcds \(2^{174}\) and \(15^{44}\). The independent
valuation and reduced-ratio calculation agrees on every labelled
ratio with reduced total at most 64. Normalization by common radicals
rules out four common primes for the cube targets and three for the
fourth targets. The attained maxima are three and two, respectively.
[Sharp support witnesses and proof](radical/sharp/result.md) · [Earlier scale and square census](../t1083-fifth-wide-176/structure/proof.md)

## Transfer to the original equality

An assumed primitive solution through \(2^{176}\) has \(H>2^{159}\)
by C7187. Choose a divisor 4 or an odd prime on each original exponent,
and raise its positive base by the complementary factor. C7177
gives marked bases greater than one and the two residual families,
including the audited source conditions in the forward search. The
transformation preserves each powered value, each prime support,
and the position of the original total. According to the mark on
that total, its equality gives exactly one of the three charts in
the band. The complete finite exclusion supplies the contradiction.
[Prior height exclusion C7187](../t1082-fifth-residual-height-159/result.md#universal-transfer) ·
[Residual reduction C7177](../t1078-two-high-staircase/residual.md) ·
[Scope review of every placement](scope/scope.md)

The checked conditional Lean term takes the old height bound, the
residual projection and the two finite marked exclusions as separate
arguments. It derives the correct signed chart using the three
positions and obtains high-base coprimality from primitive bases.
The proof term remains an E0 candidate with those premises explicit.
[Lean term](formal/NativeChartTransfer.lean) · [Checked output](formal/check.json)

## Complementary unit-coefficient \((5,3,11)\) results

For the degree-11 fibre the exact 11-adic factor degrees are
classified, including the unit stratum distinguished by one congruence
modulo 121 and the ramified \(3+8\) branch when \(11\mid c\).
In the globally reducible \(3+8\) branch the cubic field is confined
to eleven classes. With \(\gcd(b,30)=1\) and \(|b|>1\), the
smallest prime divisor of \(b\) is at least 23, 43 or 131 according
to the cubic field. Those consequences depend on the indicated
global factor degrees and the signed primitive equation.
[Local degrees](cover/ramified.md) · [Cubic class and prime bounds](q11-cubic/result.md) ·
[Putz, 2024 thesis, Chapter 5](https://doi.org/10.5463/thesis.832)

The complete archive check is `python3 -I -B artifacts/m2/t1084-primitive-height-176/verify.py`.
It checks the packed computations without rerunning the full native
scans. Their bounded rebuild and resume commands are in the branch
methods. [Manifest](manifest.json)
