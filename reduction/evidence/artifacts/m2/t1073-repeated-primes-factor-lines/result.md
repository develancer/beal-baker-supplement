# Repeated prime marks at height \(2^{120}\)

For every pair of distinct odd primes \(r,q\ge5\), the complete set of
primitive nonzero integer solutions of \(x^r+y^r=z^q\) with
\(\max(|x|^r,|y|^r,|z|^q)\le2^{120}\) is empty. The two complete
implementations agree for all 756 labels \(5\le r,q\le113\), including
nonzero unit cases. When \(r>120\), both repeated bases are signed
units and their nonzero sum has absolute value 2. When \(q>120\), the
singleton base is a signed unit. A sum of two positive powers
is at least 2 and a difference between two distinct positive
\(r\)-th powers is at least \(2^r-1\). These cases exhaust the tails
at this height. [Complete comparison and primitive lists](comparison.json)

The normal form \(x\le y,\ z>0\) follows from oddness of both exponents,
simultaneous negation and summand exchange. When the two occurrences
of \(r\) are the summands in a positive marked equality, both normalized
repeated bases are positive. When one is the total, move the repeated
summand to the other side and negate its base. The singleton is then
positive and the repeated terms have opposite signs. This gives
every positive placement and preserves height and primitivity.
[Exact factor-line scope](preflight.md)

The forward enumeration uses the strong line bank
\(S=u^q\) or \(S=r^{q-1}u^q\). Each line takes the exact \(x\)-interval
\([S-N_r,\lfloor S/2\rfloor]\), \(N_r=\lfloor(2^{120})^{1/r}\rfloor\).
It counts the admissible progressions from the first of three prime
residue filters and tests any surviving value by an exact \(q\)-th
root. The inverse enumeration uses the wider bank \(S=r^j u^q\),
\(r\nmid u\). It scans stride multiples of \(z\) and inverts
\(x\mapsto x^r+(S-x)^r\) by monotone search or merging along the line.
The independently implemented engines share the mathematical sign
normalization and the finite cap. Their line banks, traversal
parameters, modular operations and tests for equality are distinct.
[Forward source](strong.cpp) · [Independent method and replay](independent/method.md)

| Complete phase | Forward | Inverse |
|---|---:|---:|
| Prime pairs | 756 | 756 |
| Factor lines | 808 | 1,541 |
| Raw positions | 750,411,132 | 277,781,758 |
| Exact in-height forward roots or inverse targets | 1,358,069 | 256,410,126 |
| Primitive hits | 0 | 0 |
| Elapsed seconds | 0.956 | 1.015 |

Both validated 36 literal small controls and three complete
full-height pilots. The inverse audit separately reconstructs the
796 equality evaluations with a zero coordinate and the two
imprimitive diagonal witnesses at \((r,q)=(11,5)\).
The prior C593 intersection through \(10^{27}\) matches on all
441 labels after restricting to the primitive lists. All 52 archived
nonzero signed-orbit representatives in that intersection were
checked by exact powers, height and gcd. [C593 report](../../../reports/2026-10-15-t426-complete-height27-repeated-prime-census.md) ·
[Rejected-point certificate](independent/rejections.json)

## Repeated cubes at the same cap

For every odd prime \(q\ge5\), the corresponding primitive nonzero
signed set for \(x^3+y^3=z^q\) at height at most \(2^{120}\) is empty.
The arithmetic check uses \(S=x+y\), \(F=(x^3+y^3)/S\) and the
identity \(4F=S^2+3(y-x)^2\). The cofactor \(v\) in \(F=m v^q\)
lies in \(1\bmod6\) and \(v\ge7\), giving the bounded
unramified and ramified prime ranges \(q\le29\) and \(q\le23\).
We checked 2,327,761 unramified and 1,165,848 ramified discriminants.
The signed boundary and both reconstruction controls passed.
[Proof and completeness bounds](cubics.md) · [Raw charts](cubic-run/stdout.json)

## Residual original exponent signatures

Let \(A,B,C\) be positive integers, let \(a,b,c\ge3\) be integers
and assume \(\gcd(A,B,C)=1\) and \(A^a+B^b=C^c\le2^{120}\).
The atomic marks of an exponent are 4 when it divides the exponent
and every odd prime divisor. At least one such mark is always
available. Extracting a marked power preserves the three term
values and the prime support of each base.

If all three exponents admit a mark in \(\{4\}\cup\{p\text{ prime}:
p\ge5\}\), C7148 at floor 5 forces a repeated odd prime in every
assignment. Distinct repeated and singleton odd primes are covered
by the new census. Three equal marks are excluded by C559.
Consequently at least one original exponent is \(3^j\) or \(2\cdot3^j\)
for an integer \(j\ge1\). If two exponents were divisible by 3, give
them both mark 3. The possible singleton marks are 3, 4 and a prime
at least 5. C559 handles the first two, and the discriminant census
handles the latter. Thus exactly one exponent is divisible by 3,
and it is of the stated form. [C7148 transfer](../t1072-fourth-and-two-primes/result.md#transfer-to-original-exponents) ·
[C559 source scope](../../../reports/2026-10-13-t405-complete-atomic-boundary-exclusions.md)

In the other two positions, equal odd marks would give the
signed repeated-prime equation with singleton 3 excluded by C557.
Two marks 4 are excluded by C561. C573 and C575 exclude the
assignments with marks \(3,4,5\) and \(3,4,7\) in all positions.
Thus each allowed choice of marks, up to placement, is one of
\[
 (3,p,q),\quad 5\le p<q\text{ odd primes},\qquad
 (3,4,q),\quad q\ge11\text{ an odd prime}.
\]
This bounded composition inherits the recorded source domains
of C557, C559, C561, C573, C575 and the premises of C7148.
[C557 and its signed cube condition](../../../reports/2026-10-13-t403-complete-darmon-merel-transfer.md) ·
[C561](../../../reports/2026-10-14-t407-complete-quartic-source-exponent-filter.md) ·
[C573](../../../reports/2026-10-14-t414-complete-siksek-stoll-345-transfer.md) ·
[C575](../../../reports/2026-10-14-t416-complete-pss237-power-transfer.md)

## Local analogue of the fourth-power residue image

For every repeated pair of distinct primes \(r,q\ge5\), the
non-\(r\) prime divisors of \(F\) have exact multiplicative order
\(r\) on \(-x/y\). In the unramified branch \(r\nmid S\), use
\(T=x/S\) and \(P(T)=T^r+(1-T)^r\). The normalized \(q\)-th root
of \(P(T)\) is \(v/u^{r-1}\) and is in \(1+r\mathbb Z_r\). Its exact
local image has two endpoint residue classes with image
\(1+r^2\mathbb Z_r\) and, on each other class \(a\), a translate
of \(r^3(D_a/q)\mathbb Z_r^2\) with the explicit critical centre
and unit coefficient. This describes the local positions available
at every prime-power modulus, as the fourth-power image did at
the preceding task. The finite residue checks and the exact
inverse for opposite signs are recorded with the algebraic proof.
[Local-image proof and controls](lines.md)
