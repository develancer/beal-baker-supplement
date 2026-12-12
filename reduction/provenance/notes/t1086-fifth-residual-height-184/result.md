# From the two signed fifth-power censuses to the original height

For positive integers \(A,B,C\) and integer exponents
\(x,y,z\ge3\) with \(A^x+B^y=C^z=H\) and
\(\gcd(A,B,C)=1\), the conclusion is \(H>2^{184}\).
The argument combines C7203 through \(2^{176}\), the exact
source-qualified reduction C7212, and the complete two-method
census in the strict band. [The previous cap](../t1084-primitive-height-176/result.md) ·
[The source-qualified reduction](../t1085-seventh-distinct-height-184/residual.md) ·
[Complete exact comparison](comparison.json)

Suppose \(H\le2^{184}\). C7203 gives \(H>2^{176}\).
By C7212, mark the three original powered values on different
positions with \(s,5,q\), keeping their values as
\(Z=c^s,X=a^5,Y=b^q\). In both families \(a,b\ge2,c\ge1\).
For \(s=3\), \(q\) is prime, \(11\le q\le61\), and
\(\gcd(b,30)=1\). For \(s=4\), \(q\) is prime,
\(11\le q\le113\), and both high bases are different
from powers of two. All three admissible placements
are exactly
\[
 X+Y=Z,\qquad X-Y=Z,\qquad Y-X=Z
\]
with positive \(X,Y,Z\). The maximum equals the original
\(H\) in each chart. A common prime of two powered terms
would divide the third by their equality, so \(\gcd(a,b)=1\).
These are precisely hypotheses of the checked finite census.
Both methods return the empty list in each of the 76 labels,
including the explicit empty source tails past 61 and 113.

The forward branch enumerates exact signed residues with
shifted progressions. The independent branch uses direct
residue buckets, quotient masks and its own exact signed
and dyadic geometry. Both certify exact arithmetic of their
root brackets and cross-check each complete labelled extent
against the separately counted scope. The all-gcd comparisons
at and above the 37-bit boundary are positive controls for
the native arithmetic. The exact primitive and source
predicates discard each flagged imprimitive equality.
[Progression method and replay](forward/method.md) ·
[Quotient-mask method and replay](independent/method.md) ·
[Independent signed extent](scope/proof.md)

The Lean term instantiates neither the source theorems nor
the numerical census. It checks the conditional transfer
from the previous cap, the residual projection and the exact
two signed native premises. The term is a separately recorded
candidate with its assumptions explicit.
[Conditional Lean statement](formal/SourceQualifiedHeight184.lean)
