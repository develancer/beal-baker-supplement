# A universal height exclusion through \(2^{152}\)

For positive integers \(A,B,C\) and integer exponents
\(a,b,c\ge3\), suppose \(A^a+B^b=C^c=H\) and
\(\gcd(A,B,C)=1\). Then \(H>2^{152}\), with the
source dependencies of C7156 and C7177 retained.
The exact finite calculation is independent of the
external premises of those two reductions.

## Both complete finite catalogues

The searches cover marks \((s,5,q)\), with \(s=3,4\)
and every prime \(11\le q\le152\), in
\(2^{120}<H\le2^{152}\). Both high bases are nonunit.
The low base ranges over all positive integers, so
difference 1 is included. Each chart concerns a positive
sum of two powered terms with all gcds admitted.

| Target \(s\) | Raw pairs | Labelled hits | Value triples | Primitive triples |
|---:|---:|---:|---:|---:|
| 3 | 26,553,868,557,118 | 20 | 20 | 0 |
| 4 | 26,553,868,557,118 | 8 | 8 | 0 |

The only overlap between the two value lists is
\(2^{120}+2^{120}=2^{121}\). Their union has 27
distinct value triples and 859 distinct ordered
presentations with original exponents at least 3.
Both methods return the same marked witness on every
label. Signed chart counts per target are
25,888,918,509,894 for sums, 18,536,495,313,846 for
the first difference and 7,969,709,175,450 for the
second difference. At \(H=2^{152}\) both lists are empty.
All fourteen real-cap pilot projections, including the
case with an earlier lower cut, agree.
[Complete counts and marked original catalogue](comparison.json)

The two engines use different modular enumeration.
The forward branch walks shifted exact residue
progressions in every signed height interval.
The independent branch looks up power-image buckets
and uses quotient masks translated for each segment.
Both test every survivor by exact integer roots.
The forward run used ten workers and took 97.34 seconds
for 436 slices. The independent run took 18.99 seconds
on nine workers for 446 slices. Checkpoint replay
revalidates every successful mathematical receipt.
[Forward archive and method](forward/result.md) ·
[Independent archive and method](independent/method.md)

The exact dyadic equal-summand heights are \(2^k\)
at \(k=121,130,136,151\) with target 3 and
\(k=121,125,141\) with target 4. The independent
least-scale calculation matches 22 labelled lifts of
the selected reduced ratios for target 3 and ten
for target 4. For fixed marks the maximal common-prime
support has size two in each target.
[Dyadic and reduced-ratio projections](comparison.json)

## Lifting a square total

Let \(r,t,u\) be positive integers with \(\gcd(r,t)=1\)
and \(r^3+t^5=u^2\). For each prime \(q\ge17\) with
\(q\equiv2\pmod{15}\), take \(D=u^{q-2}\). Then
\[
\left(r u^{(q-2)/3}\right)^3+
\left(t u^{(q-2)/5}\right)^5=u^q.
\]
The two exponents in the bases are positive integers.
The base gcd is \(u\) and the powered value gcd is
\(D\), since the reduced summands \(r^3,t^5\) are
coprime. This provides a direct transfer from the
square-total family to marked nonprimitive examples at
all such \(q\).

At \(2^{152}\) the possible prime labels are
17, 47, 107 and 137. Their exact bounds on \(u\)
are 491, 9, 2 and 2. Two independent exact searches
agree on the positive square-total seeds in these
boxes. The only lift in the new strict band starts
from \(41^3+10^5=411^2\) and has \(q=17\).
It has gcd 411 and height \(411^{17}\), strictly
between \(2^{147}\) and \(2^{148}\). Its
reduced ratio is \((68921,100000,168921)\).
The independent check compares this lift to both
complete powered-value catalogues.
[Exact seeds and lift](square-lifts.json) ·
[Two enumerations and catalogue projection](square-lifts.py)

## Universal composition

C7156 excludes the inclusive old range
\(H\le2^{120}\). For a hypothetical primitive
equality in the remaining band, C7177 applies
because \(2^{152}\le2^{176}\). Extract its
marks \((s,5,q)\) with \(s=3,4\) and prime
\(q\ge11\) on separate positions. It retains all
powered values and preserves the common prime support.
C7177 handles units, so the \(q\)-marked power is
at least \(2^q\) and hence \(q\le152\).
The marked equality would then belong to one of the
two empty primitive lists. Lean checks the exact
composition with the old cap, residual projection
and both finite exclusions as explicit hypotheses.
[C7156](../t1074-distinct-single-cube/result.md) ·
[C7177](../t1078-two-high-staircase/residual.md) ·
[Lean statement and proof](formal/ResidualHeight152.lean) ·
[Lean replay](formal/check.json)

The local projection for future primitive searches
gives exact necessary restrictions modulo 31 for the
cubic target and modulo 11 and 41 for the fourth target.
The primitive pivot-sign rosters use these restrictions
separately from the all-gcd census.
[Exact local images and counts](pivot-images.md)
