# Complete single-cube census at \(2^{120}\)

For positive integer bases \(A,B,C\) and integer exponents \(a,b,c\ge3\),
set \(U=A^a\), \(V=B^b\), and \(H=C^c=U+V\). The complete
lists for \(H\le2^{120}\) in the two families
\[
 \{3,p,q\},\quad 5\le p<q\text{ odd primes};\qquad
 \{3,4,q\},\quad q\ge11\text{ an odd prime}
\]
agree between the forward and independent enumerations. Each mark
must divide the exponent on its assigned term. The search covers
every placement, equal summands, unit bases and every gcd.

| Assigned marks | Higher-label pairs | Labelled witnesses | Sorted value triples | Ordered original presentations | Primitive triples |
|---|---:|---:|---:|---:|---:|
| \(3,p,q\) | 378 | 68 | 61 | 1,744 | 0 |
| \(3,4,q\) | 26 | 98 | 98 | 1,152 | 0 |
| Union | 404 | 166 | 149 | 2,695 | 0 |

The family intersection contains 10 value triples and 201 original
presentations. There are 332 ordered atomic presentations, or
3,520 ordered original presentations when tagged by every eligible
mark assignment. No term in the completed lists is 1. The 149
triples occur at 149 different heights.
[Exact comparison and complete lists](comparison.json)

## Coverage and independence

For each higher-marked pair \(X=a_0^p,Y=b_0^q\) with \(a_0,b_0\ge2\),
the other value can be the cube \(X+Y\) or \(|X-Y|>0\). Their
respective heights are \(X+Y\) and \(\max(X,Y)\). Cubic residues
are preserved by negation, so testing \(X-Y\) modulo the filters
also covers the case \(X<Y\). The exact sign and height are imposed
on the integer terms. The difference case includes a cubic-marked
unit exactly at \(|X-Y|=1\).

A higher-marked unit is a separate pivot 1, with the other higher
term running over every eligible nonunit power. A fixed fourth
mark allows any unit prime mark at least 11. A fixed odd mark
allows any different odd unit prime at least 5, and also the unit
mark 4 if the fixed prime is at least 11. These choices do not
bound a unit prime by 113. Any nonunit with prime mark \(q>120\)
exceeds the height cap. Two unit summands would give \(H=2\),
outside all eligible powers. [Exact domain and tail](preflight.md)

The forward enumeration constructs the full set of shifted base
preimages at its local moduli, recursively combines them by CRT
and visits each resulting progression over its signed interval.
The exact cube test uses integer Newton iteration on unsigned
128-bit values. The iteration starts above the cube root and
stays at or above its floor by the arithmetic-geometric mean
inequality. It decreases for every integer iterate above the
floor. The final cube equality, the cap and all base ranges are
exact.

The independent enumeration directly raises the base residues
of one period, groups them by their powered residues and visits
matched buckets. A candidate has the form \(\alpha+kM\). Packed
tables of allowed \(k\)'s cut the interval at additional moduli
before the GMP cube test. The loop organization, arithmetic
and residue tables are independently implemented. The literal
controls, six full-height dominant paired slices, three full
paired unit banks and the boundary controls pass. The complete
runs take 42.613 and 11.947 seconds, respectively.
[Forward source](progressions.cpp) · [Independent source and replay](independent/method.md)

Each route covers exactly 2,475,975,090,212 odd-prime pairs of
nonunit values, 3,050,500,519,143 fourth-family pairs and
1,090,666,593 nonunit values next to a higher-marked unit on
each sign. The comparison tests every labelled witness, including
its cube root and sign. It then recovers each ordering and each
original exponent by exact roots, with admissible marks checked
for divisibility. Equal summand values still permit both distinct
ordered mark assignments. The \(\gcd\) of the terms and the \(\gcd\)
of the three bases have the same prime support.

## Boundary and prior overlap

Through \(10^{27}\) the labelled overlap with C587, C589 and C595
is exact. At this cap these archives supply, respectively, 16, 22
and 37 labelled witnesses, or 32, 44 and 74 ordered atomic
presentations. Their union has 67 value triples. In particular
\(2^{84}+2^{84}=2^{85}\) occurs in all three overlaps with
distinct mark sets \(\{3,5,7\}\), \(\{3,7,17\}\) and
\(\{3,4,17\}\). The checks reconstruct the original signed
powers, their height and base gcd before comparing the positive
normalizations. [Historical labelled comparison](comparison.json)

At \(H=2^{120}\) the unique sorted value triple is
\(2^{119}+2^{119}=2^{120}\). The two higher marks are 7 and 17.
The 56 ordered original presentations have 64 eligible mark
tags. The upper-face check fixes the total and walks one higher
prime bank, using exact roots of \(2^{120}-b^q\). If a higher
mark labels the total it is 4 or 5, and is the smaller higher
mark. This uses a distinct calculation from the range sweeps
and includes the special unit checks. No fourth-family value
triple attains this endpoint.

The first odd-family triple is \(2^{21}+2^{21}=2^{22}\). The
first fourth-family triple is \(2^{12}+2^{12}=2^{13}\).
The independent calculation also determines the nonprimitive
minima from the repeated minimum valuation at any common prime.
On the equal-summand branch every odd prime valuation of the
common summand would be divisible by the product of the three
marks. That product would already give a value exceeding
\(2^{120}\). The diagonal branch therefore consists of powers
of 2 and yields exactly 29 odd-family and 17 fourth-family
values. [Direct minima and diagonal checks](independent/method.md#independent-checks-on-period-counts-and-shapes)

## Original-exponent bound

For all positive integers \(A,B,C\) and integers \(a,b,c\ge3\),
\[
 A^a+B^b=C^c\ \ \text{and}\ \ C^c\le2^{120}
 \quad\Longrightarrow\quad \gcd(A,B,C)>1 .
\]
Indeed, for a primitive triple C7153 leaves only the two families
above. It obtains atomic marks by extracting positive powers
and preserves each powered value and the common prime support.
The E3 primitive lists in both families are empty.
[C7153 reduction and source interfaces](../t1073-repeated-primes-factor-lines/result.md#residual-original-exponent-signatures)

The E1 composition uses C7153 and the new bounded comparison.
C7153 uses C7151, C7152, C7148, C557, C559, C561, C573 and C575.
The operative source statements are the retained signed
Darmon–Merel, Fermat and Bruin results, the quartic source filter,
and the two finite-signature classifications used by C573 and
C575. Their mathematical statements carry the qualifications
recorded in those claims. The GRH clauses in the older C596
dependency path belong to that earlier composition. The new
direct dependency path uses the source-qualified C7153 reduction.
[Earlier height composition](../../../reports/2026-10-15-t427-complete-height27-quartic-prime-census.md)

The Gaussian-integer argument for a fourth power next to a unit
gives an elementary all-height check of that branch. The finite
algorithms both traverse the unit banks explicitly.
[Fourth-power unit check](unit-proof.md)
