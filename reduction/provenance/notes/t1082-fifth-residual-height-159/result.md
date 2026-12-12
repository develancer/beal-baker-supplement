# A universal height exclusion through \(2^{159}\)

For all positive integers \(A,B,C\) and integer exponents
\(x,y,z\ge3\), if
\[
  A^x+B^y=C^z=H,\qquad \gcd(A,B,C)=1,
\]
then \(H>2^{159}\), retaining the source dependencies of C7181
and C7177. The finite signed searches use exact arithmetic
independently of these two premises.

## Complete finite catalogues

The strict band \(2^{152}<H\le2^{159}\) includes all
positive placements of marks \(s,5,q\), for each
\(s=3,4\) and each prime \(11\le q\le159\).
Write \(X=a^5,\ Y=b^q,\ Z=c^s\) with \(a,b\ge2,\ c\ge1\).
The three charts have \(Z=X+Y,\ X-Y,\ Y-X\) and heights
\(X+Y,X,Y\) respectively. The scope includes every gcd.

| Target \(s\) | Raw pairs | Labelled witnesses | Distinct value triples | Primitive |
|---:|---:|---:|---:|---:|
| 3 | 106,673,276,200,410 | 7 | 7 | 0 |
| 4 | 106,673,276,200,410 | 3 | 3 | 0 |

Independently of \(s\), the exact positive chart counts are
78,242,555,521,375 for sums, 55,901,420,864,165 for
\(X-Y\), and 24,217,986,779,125 for \(Y-X\).
These counts include every pair in the corresponding
height interval before testing the target power.
The sole overlap is the equal-summand triple
\(2^{155}+2^{155}=2^{156}\).
The union contains nine distinct value triples and 94
distinct ordered presentations carrying one of the tested
mark assignments, with original exponents at least 3.
The catalogue has zero witnesses at \(H=2^{159}\).
[All rows, marked bases and ordered presentations](comparison.json)

Forward residue progressions covered 634 slices with ten
workers in 258.63 seconds. Independently, the segmented
quotient-mask search covered 652 slices with nine workers
in 57.62 seconds. Both include the exact T1081 pilot
projections and the four signed height-edge checks for
\(Y=2^{152}\) and \(Y=2^{159}\). The archive check recovers
the complete rows from each set of saved native streams.
[Forward](forward/result.md) · [Independent](independent/method.md) ·
[Archive checker](verify.py)

## Exact construction checks

At the equal-summand height, the \(q=31\) fifth base is
\(a=2^{31}\), the other high base is \(b=32\), and
\(c=2^{156/s}\) for each low mark. To recover all possible
equal summands, an odd prime dividing them would have a
valuation divisible by all three marks since it also
divides the total to the same valuation. This would give
\(H\ge 3^{5sq}>2^{159}\). Thus the summands are both
\(2^{k-1}\), and the height is \(2^k\). The two summand
marks divide \(k-1\), the total mark divides \(k\), and
enumerating all mark assignments and \(153\le k\le159\)
gives the single height above for each \(s\).

For coprime positive \(m,w\) and \(q\equiv1\bmod5s\),
take \(b=m^5\pm w^s\ge2\). Multiplying by \(b^{q-1}\)
gives the two positive signed differences with
\(a=mb^{(q-1)/5}\) and \(c=wb^{(q-1)/s}\). With
\(m=2,w=1,s=3,q=31\), both \(b=31\) and \(b=33\) occur
in the finite catalogue. Their powered value gcd is
\(b^{30}\), since \(m^5,w^s\) are coprime.
The independent CRT projection of the selected reduced
ratios gives seven marked assignments for \(s=3\) and
two for \(s=4\), including both label orders of each
equal-summand triple. [All ratios and construction controls](comparison.json)

The quartic catalogue at \(q=11\) with \(Y\) as total
has reduced equality \(3^5+11^4=122^2\).
Multiplication by \(122^{20}\) gives
\[
   (3\cdot122^4)^5+(11\cdot122^5)^4=(122^2)^{11}.
\]
This shares the square-seed construction from T1080.
In general, for \(r^s+t^5=u^2\) with coprime positive
\(r,t\), \(u\ge2\), and prime \(q\ge11\),
choose \(1\le j<q\) solving \(5sj+2\equiv0\bmod q\).
Multiplication by \(u^{5sj}\) gives the marked bases
\(t u^{sj},\,u^{(5sj+2)/q},\,r u^{5j}\).
The new height is \(u^{5sj+2}\), so an exact upper root
of the height cap bounds the seed variable \(u\).
At \(s=3,j=(q-2)/15\) this includes the earlier
canonical case, and the same rule gives \(j=1\)
for \(s=4,q=11\).
[T1080 square-total lift](../t1080-fifth-residual-height/result.md#lifting-a-square-total)

## Universal transfer

C7181 excludes \(H\le2^{152}\). In the remaining band
a hypothetical primitive equality satisfies the cap
of C7177 since \(159\le176\). This yields an assignment
of \(s,5,q\) to three distinct original positions,
preserving the three powered values and common prime
support. Each marked base is greater than 1. In
particular \(2^q\le H\) and \(q\le159\).
With the original summands in either order, the resulting
equality lies in one of the three exact charts and
would produce a primitive witness in the finite
catalogues. The exact ordered cases and the same
parametric implication for any larger cap through
\(2^{176}\) are checked in Lean with the prior height
exclusion, source projection and both band premises
explicit. [Prior height exclusion C7181](../t1080-fifth-residual-height/result.md) ·
[Residual projection C7177](../t1078-two-high-staircase/residual.md) ·
[Lean proof term](formal/ResidualHeightTransfer.lean) · [Lean replay](formal/check.json)

The local companion exhausts the congruence obstructions
at a fixed \(b^q\), separately for each sign. It combines
the small exact tables with a finite-field character
bound, nonsingular lifts and CRT. [Precise local theorem](local/proof.md)
