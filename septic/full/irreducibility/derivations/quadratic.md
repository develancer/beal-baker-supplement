# The quadratic factor and the two elliptic curves

The section numbers below identify mathematical derivations and the matching finite certificates. Identifiers beginning with C are cross-references. The index gives their section numbers. Each computation is accompanied by the argument relating its finite output to the stated domain.

<a id="s112"></a>

## 112. Quadratic branch reduction

Statements and finite conclusions

**C83.** For every x,y,z in Z with xyz!=0, gcd(|x|,|y|,|z|)=1 and x^5+y^3=z^7, let eta=x^5/z^7 and K=Q[T]/(15T^7-35T^6+21T^5-eta). If K is a product of number fields E,M of degrees 2,5, then E is isomorphic to Q(sqrt(-35)), Disc(O_E)=-35, signature(M)=(1,2), 7|x, gcd(z,30)=1, exactly one of 9|x or 3|y holds, and Disc(O_M)=3^a*5^(b-1)*7^4 with a in {2,4}, b in {4,6}. E is inert unramified at 2, split at 3, and totally ramified quadratic at 5,7. Complete M profiles (e,f): at 2 (1,1),(1,4); at 3 (5,1) if 9|x, (2,1),(3,1) if 3|y and C81 d3=4, or (1,1),(2,1),(2,1) if 3|y and C81 d3=2; at 5 (5,1), (1,1),(4,1), or (2,1),(3,1) according respectively to C79 full K degrees (2,5),(1,2,4),(2,2,3); at 7 (5,1).

**C84.** Let theta^2=-35, E=Q(theta), phi(T)=15T^7-35T^6+21T^5, and D(Q)={(alpha,beta,gamma) in Q^3: beta^2=alpha^4-4alpha^3+6alpha^2+9 and alpha*(alpha-4)=-35*gamma^2}. For every u in E minus Q with eta=phi(u) in Q minus {0,1}, put v=conjugate(u), A=u+v, B=uv, H_n=(u^n-v^n)/(u-v), N=42H_5-35H_6, Y=N/((u-v)*theta). Then alpha=A^2/B, beta=Y/B^2, gamma=A*(u-v)/(B*theta) are well-defined and belong to D(Q). Define H to mean: every rational triple in D(Q) has alpha in {0,35/9}. IF H holds, every such eta belongs to {2401/25,495535757310206240323260222/432344158742282808792052775}, both of 5-adic valuation -2. Consequently IF H holds, for every x,y,z in Z with xyz!=0, gcd(|x|,|y|,|z|)=1 and x^5+y^3=z^7, Q[T]/(phi(T)-x^5/z^7) is not a product of number fields of degrees 2 and 5.

### Structure proof

#### T112 — the quadratic summand and exact necessary quintic restrictions

2026-09-09. Root working proof, target E1. Accepted inputs are C74
(signature), C75 (p2), C77 (p7), C79 (p5), C81 (p3) and C82 (global
maximal discriminant). Their domains and prior dependencies stay unchanged.
No database completeness, finer local field classification or curve premise.

##### Exact theorem

For EVERY x,y,z in Z with xyz!=0, gcd(|x|,|y|,|z|)=1 and
x^5+y^3=z^7, put phi(T)=15T^7-35T^6+21T^5, eta=x^5/z^7 and
K=Q[T]/(phi(T)-eta). Suppose K is isomorphic to E times M, where E,M
are NUMBER FIELDS of degrees2,5. Then

    E is isomorphic to Q(sqrt(-35)), Disc(O_E)=-35,
    signature(M)=(1,2), 7 divides x, gcd(z,30)=1,
    9 divides x OR 3 divides y,
    Disc(O_M)=3^a*5^(b-1)*7^4>0, a in{2,4}, b in{4,6}.

The disjunction is exclusive by primitivity. The displayed four quintic
discriminants are necessary, not a claim of four fields or realization.
Let U_n be the unramified degree n field over Q2. The complete necessary
local profiles of M are:

| Prime | Complete local algebra/profile restriction on M |
|---|---|
| 2 | U_1 times U_4, pairs(1,1),(1,4) |
| 3 | (5,1) if9|x; (2,1),(3,1) if3|y and C81 gives d3=4; (1,1),(2,1),(2,1) if3|y and d3=2 |
| 5 | (5,1), or(1,1),(4,1), or(2,1),(3,1), according respectively to C79 full K-degrees(2,5),(1,2,4),(2,2,3) |
| 7 | (5,1) |

E is unramified inert at2, split into two rational fields at3, and
totally ramified quadratic at5 and7. Repeated local factors count
separately. This theorem does not exclude the assumed global partition.

##### 1. Regroup local factors, signatures and ramification

K is separable and C74 gives K tensor R=R times C^3. A real quadratic
field would already contribute two real embeddings, impossible here.
Thus E is imaginary, with signature(0,1), and M has signature(1,2).

Scalar extension of E times M preserves this product. Each extended
component is a product of some of the DISTINCT local field factors of K;
its total dimension is its global degree. This follows by the primitive
idempotents of a product of fields: any product decomposition groups those
idempotents. Equal degrees or isomorphic fields do not merge factors.
In particular E must take local factors of total dimension exactly2.

By C77, at7 the full K-degrees are(2,5) if7|x, (3,4) if7|y, and
(7) or(1,6) otherwise, all factors totally ramified. Only(2,5) has a
subset summing to2. Therefore7|x and E_7 is precisely the ramified
quadratic, M_7 the tame quintic; the maximal product exponent is5.

By C75, if z is even the p2 degrees are(1,3,3), with no subset of sum2.
Hence z is odd. At2 the degrees are(1,2,4), all unramified, and E_2
must be its unique degree2 factor. M_2 is therefore U_1 times U_4.

By C79 the p5 profiles compatible with a subset of sum2 are(2,5),
(1,2,4),(2,2,3), all with f=1. In each, the only way to make2 is
ONE ramified quadratic. In the last profile either of the two distinct
quadratic factors can be chosen; its complement has degrees2,3 either
way. There are never two rational factors to choose instead. Thus E is
ramified at5, and the table's p5 quintic profiles follow. The single
septic case5|z is impossible, so5 does not divide z.

##### 2. The maximal quadratic discriminant is forced

Under a field-product isomorphism, integrality is coordinatewise, so
O_K=O_E times O_M. Its trace matrix is block diagonal and

    Disc(O_K)=Disc(O_E)*Disc(O_M).

No polynomial resultant occurs in this MAXIMAL-order equality. Each
field discriminant is a nonzero integer. C82 implies both are unramified
outside3,5,7, including at2: their nonnegative prime exponents cannot
cancel in the product. The discriminant-ramification criterion applies
to maximal orders (Milne3.35), not arbitrary power orders.

Every imaginary quadratic field is Q(sqrt(d)) for a negative squarefree
integer d. Milne Example2.41 gives its maximal discriminant as d when
d=1 modulo4 and4d otherwise, with the corresponding integral bases.
Since the discriminant is odd and supported on3,5,7, d is odd and has
no other prime divisor. Ramification at BOTH5 and7 forces d=-35 or-105.
But -105 is3 modulo4 and has discriminant-420, even. Hence d=-35,
which is1 modulo4, and Disc(O_E)=-35. This proves the identification
without enumerating any quintic field or invoking source Proposition4.2
as an unproved whole statement.

The maximal generator w=(1+sqrt(-35))/2 satisfies q(X)=X^2-X+9.
Modulo2 it is the irreducible X^2+X+1, giving the inert unramified
quadratic already identified: a residue-degree2 root and degree<=2 imply
e=1,f=2. Modulo3 it is X(X-1), with both roots simple. Hensel gives
two distinct rational3-adic roots and CRT gives E_3=Q3 times Q3.
There is no index ambiguity since w is a maximal integral generator.

##### 3. Subtract the two rational factors at3, and the quadratic discriminant

C81's exponent6 rows have degrees(1,6) or(7). Neither can supply E_3's
TWO rational factors (or even a total degree2). Thus those rows are
impossible: all-unit3, v3(x)=1 and3|z are excluded under this partition.
The remaining cases are v3(x)>=2, or3|y. In the former the full profile
is(1,1),(1,1),(5,1); removing E_3 leaves the totally ramified quintic.
In the latter, C81's exact zero-inclusive criterion gives full degrees
(1,1,2,3) or(1,1,1,2,2), all f1. Removing two rational factors leaves
(2,3) or(1,2,2) respectively. It would be wrong to remove a quadratic
here, despite its equal total dimension: the identified E_3 is split.
Consequently3 does not divide z, and the p3 table and9|x OR3|y follow.
Combining with oddness and5 not dividing z gives gcd(z,30)=1.

C82 gives Disc(O_K)=-3^a*5^b*7^c. The p3 rows just retained give
a=4 or2, the p5 rows give b=4 or6, and the p7 branch fixes c=5.
Divide the maximal product identity by Disc(O_E)=-35 to obtain
Disc(O_M)=3^a*5^(b-1)*7^4. Its positivity also agrees with M's two
complex pairs. Unique factorization makes the four displayed numbers
distinct. The p3 and p5 alternatives remain linked to the actual local
criteria; no independent realization of all combinations is asserted.

This proof is independent of the rational-point premise in the separate
curve reduction. It is a verified structural prerequisite to using that
reduction, not an unconditional exclusion of degree2+5.

### Curve reduction

The rational-point premise $H$ in this intermediate transfer is proved
by the common coefficient sieve in [§133](#s133). [§134](#s134) then
applies the transfer to exclude the quadratic factor.

#### T112 — exact conjugate-root transfer and conditional quadratic exclusion

2026-09-09. Root working proof, target E1. This file does NOT prove the
rational-point premise H. Its only accepted lab dependency for the final
integer-solution implication is structure-proof.md. Polynomial identities
are displayed explicitly; symbolic controls and transfer-check.md are audits,
not replacements for the algebra or a second full E3 proof.

##### 1. Precise statements and missing premise

Fix E=Q(theta), theta^2=-35, with conjugation theta maps to -theta.
Write phi(T)=15T^7-35T^6+21T^5. Define the affine rational set

    D(Q)={(alpha,beta,gamma) in Q^3:
       beta^2=alpha^4-4alpha^3+6alpha^2+9,
       alpha*(alpha-4)=-35*gamma^2}.

H is the assertion: FOR EVERY triple in D(Q), alpha belongs to{0,35/9}.
H is an UNPROVED premise of this lab result. The stronger complete point
list asserted by source Lemma5.2 implies H, but its source retrieval,
listed point membership, rank claims and finite samples do not prove H.

TRANSFER: For EVERY u in E minus Q such that eta=phi(u) belongs to Q
and eta!=0,1, the formulas in Section2 give a well-defined point in D(Q).
Under H such eta must belong to the two-element set

    {2401/25,
     495535757310206240323260222/432344158742282808792052775}.

Both values have5-adic valuation-2. The endpoint value2401/25 corrects
the printed2401/5 in the July2024 source; its direct derivation is below.

CONDITIONAL EXCLUSION: IF H holds, then for EVERY signed nonzero
primitive integer solution x^5+y^3=z^7, the associated global algebra
has no decomposition as a product of number fields of degrees2 and5.
This implication is the accepted target, NOT H and NOT an unconditional
no-quadratic theorem. It does not exclude rational roots: u in Q is
outside the transfer's domain, even though Q is a subfield of E.

##### 2. Nonzero denominators, fixed quantities and the two equations

Take any u in the transfer domain and let v be its conjugate. Since
u is nonrational, u!=v; in particular neither u nor v is0 (a rational
element). Thus B=uv!=0 and theta!=0. Set A=u+v in Q and B in Q.
For n>=1 define H_n=(u^n-v^n)/(u-v). These are symmetric and obey
H_1=1,H_2=A,H_n=A*H_(n-1)-B*H_(n-2). In particular

    H5=A^4-3A^2 B+B^2,
    H6=A^5-4A^3 B+3AB^2,
    H7=A^6-5A^4 B+6A^2 B^2-B^3.

Since phi(u)=eta is rational, conjugation gives phi(v)=eta. Therefore

    P=15H7-35H6+21H5=0.

Let N=42H5-35H6 and R=A^8-4A^6 B+6A^4 B^2+9B^4. Expansion of the
three displayed H polynomials gives the exact identity

    N^2+35*(A^2-4B)*R = 84*H5*P.                 (I)

One may check its short derivation from H6^2-H5*H7=B^5 and
H6^2-36B^5=(A^2-4B)*R, obtained from the same recurrence. Identity(I)
does NOT divide by H5, A or P. Because P=0 and (u-v)^2=A^2-4B,
and theta^2=-35, the well-defined element

    Y=N/((u-v)*theta)

satisfies Y^2=R. It belongs to Q: N is fixed by conjugation, while
both u-v and theta change sign, so their product is fixed. The fixed
subfield of E is Q, as is immediate by writing elements as a+b*theta.

Define

    alpha=A^2/B, beta=Y/B^2, gamma=A*(u-v)/(B*theta).

All denominators are now proved nonzero. Gamma is fixed by conjugation
and hence rational too. Dividing Y^2=R by B^4 gives the first equation
for D(Q). Also

    alpha*(alpha-4)=A^2*(A^2-4B)/B^2
                    =A^2*(u-v)^2/B^2=-35*gamma^2.

This proves the transfer for every allowed u. A=0 is permitted throughout;
gamma can then be0. No division by A, converse equivalence of curves,
or assumption that every D point lifts to a conjugate pair was used.

##### 3. Complete endpoint analysis under H

Assume H and apply it to the transferred point.

If alpha=0, then A=0 because B!=0, so v=-u. Substituting A=0 into P
gives P=-3B^2*(5B-7). Since B!=0, B=7/5, so u^2=-7/5 and

    u=theta/5 or -theta/5.

Equivalently P=3u^4*(5u^2+7); the formal root u=0 is not in our domain.
The odd part of phi vanishes because15u^2+21=0. Hence

    phi(u)=-35u^6=-35*(-7/5)^3=2401/25.         (II)

In particular the denominator is25, not the source's printed5.

If alpha=35/9, then A!=0 and B=9A^2/35. The minimal quadratic of u,v
has discriminant A^2-4B=-A^2/35=(A*theta/35)^2. Thus, after choosing
either sign, u=t*(35+theta), v=t*(35-theta), with t=A/70 in Q nonzero;
changing the sign only exchanges u,v. Here A=70t,B=1260t^2. Directly
substituting into P gives the COMPLETE factorization

    P=137200*t^4*(30t-1)*(40310t-1083).        (III)

No nonzero branch has been omitted: t=1/30 or1083/40310. The candidate
u values, with independent conjugate choice in each pair, are therefore

    (35±theta)/30,
    (37905±1083theta)/40310.

For the first pair, 15u^2-35u+21=0, so phi(u)=0, excluded by eta!=0.
For the second pair reduction modulo theta^2+35 gives, for BOTH signs,

    phi(u)=495535757310206240323260222 /
           432344158742282808792052775.       (IV)

Equivalently(IV)=2*3^16*7^4*17*23*19^10/(5^2*29^7*139^7).
This exact factor expression independently makes its5-adic valuation clear.

This last identity can be verified entirely in Q[theta] by multiplication
using theta^2=-35; its reproducible recurrence is: for u=a+b*theta,
start (r0,s0)=(1,0), and set
(r_(n+1),s_(n+1))=(a*r_n-35b*s_n,b*r_n+a*s_n).
Then phi(u)=(15r7-35r6+21r5)+(15s7-35s6+21s5)*theta.
With a=37905/40310,b=±1083/40310, the second coefficient is0 and
the first is(IV). No field recognition, numerical approximation or
finite search for roots is involved. The two endpoint cases prove the
claimed necessary eta set; beta or gamma signs are not discarded to
infer an unjustified bijection.

##### 4. Primitive valuation obstruction and global conclusion

For any signed primitive nonzero integer solution, if v5(eta)<0 then
5|z: otherwise v5(x^5/z^7)=5v5(x)>=0. If5|z, neither x nor y is
divisible by5, since two divisible coordinates would force the third,
contrary to gcd=1. Thus

    v5(eta)=-7*v5(z), a negative multiple of7.

For(II) the numerator2401 is a5-adic unit and the denominator25 has
valuation2. For(IV) the numerator ends222 and is a5-adic unit; the
denominator ends775, is divisible by25 and not125. Therefore BOTH
nonzero endpoint values have v5=-2, not a negative multiple of7.
The zero endpoint already violates x!=0. These contradictions use only
primitive valuations and exact values, not global field enumeration.

Now suppose a primitive integer solution had K=E0 times M of degrees2,5.
The structural theorem identifies E0 with Q(theta). The image of T in
E0 generates E0 over Q because E0 is the quotient by an irreducible
quadratic factor of phi(T)-eta. Transporting it to E gives u not in Q,
with phi(u)=eta in Q and eta!=0,1 (all original coordinates nonzero).
The transfer under H and the valuation obstruction contradict this.
Therefore H implies no such global degree2+5 partition.

The exact missing premise is still H's universal rational-point bound.
No genus computation, rank certificate, Selmer/descent completeness or
Mordell-Weil computation was accepted to establish it in this cycle.

### Transfer check

For the resolution of the rational-point condition used in these
algebra checks, see [§133](#s133) and [§134](#s134).

#### T112: conjugate-root transfer and endpoint algebra check

Author: native subagent `/root/t105_proof_two`. Date: 2026-09-09.
Scope: bounded algebra check for the proposed E1 reduction, not a proof of
rational-point completeness or a second full E3 proof.

Verdict: **GO with a mandatory endpoint correction.**
At \(u=\pm\theta/5\), the value is \(2401/25\), not \(2401/5\).
Both nonzero endpoint values have 5-adic valuation \(-2\). The corrected
values still give the proposed contradiction under the explicit premise
\(\mathcal H\) below.

##### 1. Domain, denominators, and symmetric recurrence

Fix \(\theta^2=-35\), let \(E=\mathbb Q(\theta)\), and let
\(u\in E\setminus\mathbb Q\). Let \(v=\bar u\), where conjugation sends
\(\theta\) to \(-\theta\). Assume
\[
\eta=\phi(u)\in\mathbb Q,\qquad
\phi(T)=15T^7-35T^6+21T^5.
\]
The proposed transfer domain additionally requires \(\eta\ne0,1\).
Those restrictions will be respected when the endpoint candidates are
filtered; the identities themselves require only the assumptions above.

Write \(u=a+b\theta\) with \(a,b\in\mathbb Q\), \(b\ne0\). Then
\[
u-v=2b\theta\ne0,\quad A=u+v=2a,\quad
B=uv=a^2+35b^2\in\mathbb Q_{>0}.
\]
In particular \(u,v,B,\theta\) are nonzero, and
\[
\Delta=(u-v)^2=A^2-4B=-140b^2\ne0.
\]
These facts justify every denominator below. We retain \(A=0\).

Define \(H_n=(u^n-v^n)/(u-v)\) for \(n\geq0\). Since \(u,v\) satisfy
\(X^2-AX+B=0\), we have
\[
H_0=0,\quad H_1=1,\quad H_n=AH_{n-1}-BH_{n-2}\quad(n\geq2).
\]
Thus all \(H_n\) are rational, with
\[
\begin{aligned}
H_4&=A^3-2AB,\\
H_5&=A^4-3A^2B+B^2,\\
H_6&=A^5-4A^3B+3AB^2=A(A^2-B)(A^2-3B),\\
H_7&=A^6-5A^4B+6A^2B^2-B^3.
\end{aligned}
\]
Since \(\phi(u)\) is rational, \(\phi(u)=\phi(v)\). Division by the proved
nonzero \(u-v\) yields
\[
P=15H_7-35H_6+21H_5=0. \tag{1}
\]

##### 2. Complete derivation of the rational equations

Set
\[
N=42H_5-35H_6,\qquad R=A^8-4A^6B+6A^4B^2+9B^4.
\]
Two elementary identities are
\[
H_6^2-H_5H_7=B^5,\qquad
H_6^2-36B^5=(A^2-4B)R. \tag{2}
\]
For the first, the general difference
\((u^n-v^n)^2-(u^{n-1}-v^{n-1})(u^{n+1}-v^{n+1})\)
equals \((uv)^{n-1}(u-v)^2\); divide and take \(n=6\).
For the second, use the displayed factorization of \(H_6\) and expand
\[
A^2(A^2-B)^2(A^2-3B)^2-36B^5
=(A^2-4B)(A^8-4A^6B+6A^4B^2+9B^4).
\]
Consequently,
\[
\begin{aligned}
N^2+35(A^2-4B)R
&=1764H_5^2-2940H_5H_6+1260(H_6^2-B^5)\\
&=84H_5(21H_5-35H_6+15H_7)=84H_5P. \tag{3}
\end{aligned}
\]
No division by \(A\) or \(H_5\) occurs.

Define exactly
\[
Y=\frac{42H_5-35H_6}{(u-v)\theta},\quad
\alpha=\frac{A^2}{B},\quad
\beta=\frac{Y}{B^2},\quad
\gamma=\frac{A(u-v)}{B\theta}. \tag{4}
\]
Both \((u-v)\theta=-70b\) and \((u-v)/\theta=2b\) are rational, so all
four quantities are rational. Equivalently, conjugation changes the
signs of both \(u-v\) and \(\theta\), fixing \(Y,\gamma\).

Since \(((u-v)\theta)^2=-35(A^2-4B)\), equations (1) and (3) give
\(Y^2=R\). Division by \(B^4\ne0\) gives
\[
\beta^2=\alpha^4-4\alpha^3+6\alpha^2+9. \tag{5}
\]
Independently, (4) gives
\[
-35\gamma^2=\frac{A^2(A^2-4B)}{B^2}=\alpha(\alpha-4). \tag{6}
\]
Thus every admissible \(u\) gives a rational triple satisfying both
equations. These squared identities give a necessary map, not an inverse.
Also \(0\leq\alpha<4\) follows from \(B=a^2+35b^2\), \(b\ne0\); we never
divide by \(\alpha\).

##### 3. Explicit unproved premise and the trace-zero endpoint

Let \(\mathcal D(\mathbb Q)\) denote the rational triples satisfying
(5) and (6). The premise used for exclusion is precisely:

> \(\mathcal H\): Every \((\alpha,\beta,\gamma)\in\mathcal D(\mathbb Q)\)
> has \(\alpha\in\{0,35/9\}\).

This file does not prove \(\mathcal H\). No finite check below verifies its
universal quantifier.

If \(\alpha=0\), then \(B\ne0\) gives \(A=0\) and \(v=-u\). Hence
\[
P=15u^6+21u^4=3u^4(5u^2+7).
\]
The cleared polynomial has the zero solution \(u=0\), which is outside
the nonrational domain and makes the original divided difference
undefined. Displaying and then excluding that factor leaves
\[
u^2=-7/5,\qquad u=\sigma\theta/5,\qquad \sigma\in\{1,-1\}.
\]
Equivalently, \(P|_{A=0}=-3B^2(5B-7)\) and \(B=7/5\).
For both signs \(15u^2+21=0\), so direct substitution gives
\[
\eta=\phi(u)=-35u^6
       =-35(-7/5)^3=\frac{2401}{25}. \tag{7}
\]
The mapped point is \((0,-3\sigma,0)\). The originally proposed
\(2401/5\) is not the value of this polynomial at either root.

##### 4. The endpoint alpha = 35/9: both ratios and all candidates

Let \(q=v/u\). Since \(u\ne0\),
\[
\alpha=q+2+q^{-1}.
\]
At \(\alpha=35/9\) this gives
\[
9q^2-17q+9=0,\qquad q=(17\pm\theta)/18. \tag{8}
\]
Parameterizing by the sign of the \(\theta\) coefficient in \(u\), write
\[
u=t(35+\sigma\theta),\quad v=t(35-\sigma\theta),\quad
q=(17-\sigma\theta)/18,\quad
\sigma\in\{1,-1\},\ t\in\mathbb Q^\times. \tag{9}
\]
This loses no conjugate pair satisfying (8):
\((35-\sigma\theta)/(35+\sigma\theta)=(17-\sigma\theta)/18\),
so \(u/(35+\sigma\theta)\) is fixed by conjugation and therefore rational.
The divisor has norm 1260. Both signs occur, and \(t\) has not been
restricted to be positive.

Here \(A=70t\), \(B=1260t^2\). The recurrence gives
\[
H_4=166600t^3,\quad H_5=7075600t^4,\quad
H_6=285376000t^5,\quad H_7=11061064000t^6.
\]
Thus
\[
P=137200t^4(30t-1)(40310t-1083). \tag{10}
\]
Its quadratic after removing \(t^4\) is
\[
165915960000t^2-9988160000t+148587600.
\]
The factor \(t=0\) is a displayed cleared-polynomial boundary, excluded
because \(u\ne0\). The remaining roots are \(t=1/30\) and
\(t=1083/40310\). Therefore all candidates are
\[
u=\frac{35+\sigma\theta}{30}
\quad\hbox{or}\quad
u=\frac{37905+1083\sigma\theta}{40310},
\quad \sigma\in\{1,-1\}. \tag{11}
\]
There is no omitted negative-\(t\) branch: (10) exhausts every nonzero
rational \(t\), including negative ones.

The first pair in (11) satisfies \(15u^2-35u+21=0\), so \(\eta=0\).
These are nonzero nonrational roots, different from the excluded boundary
\(u=0\). They are removed only by the separate hypothesis \(\eta\ne0\).

For a transparent exact evaluation of the second pair, power reduction
modulo \(X^2-AX+B\) gives \(X^n\equiv H_nX-BH_{n-1}\), and hence
\[
\phi(X)\equiv PX+B(35H_5-15H_6-21H_4).
\]
After imposing \(P=0\) and (9), its constant value is
\[
\eta(t)=86436000t^5(30t-1)(51-2080t). \tag{12}
\]
Formula (12) is used at the roots of (10). Away from \(P=0\), the linear
remainder \(PX\) must still be retained; (12) alone is not \(\phi(u)\).
At \(t=1083/40310\), it yields
\[
\begin{aligned}
\eta_*&=\frac{2\cdot3^{16}\cdot7^4\cdot17\cdot23\cdot19^{10}}
                   {5^2\cdot29^7\cdot139^7}\\
&=\frac{495535757310206240323260222}
        {432344158742282808792052775}. \tag{13}
\end{aligned}
\]
Both conjugate signs give this same rational value. To check the
factorization directly, \(1083=3\cdot19^2\), \(40310=10\cdot4031\),
\(4031=29\cdot139\), \(30t-1=-782/4031\), and
\(51-2080t=-19683/4031\).

The complete sign check is:

| Root \(u\), with \(\sigma=\pm1\) | \(v/u\) | \((\alpha,\beta,\gamma)\) | \(\eta\) |
|---|---|---|---|
| \(\sigma\theta/5\) | \(-1\) | \((0,-3\sigma,0)\) | \(2401/25\) |
| \((35+\sigma\theta)/30\) | \((17-\sigma\theta)/18\) | \((35/9,782\sigma/81,\sigma/9)\) | \(0\) |
| \((37905+1083\sigma\theta)/40310\) | \((17-\sigma\theta)/18\) | \((35/9,-782\sigma/81,\sigma/9)\) | \(\eta_*\) |

Every listed root is nonrational. Both conjugates were checked, not only
an unsigned square equation.

##### 5. Valuations and the conditional contradiction

The two nonzero values satisfy
\[
v_5(2401/25)=-2,\qquad v_5(\eta_*)=-2. \tag{14}
\]
For (13), the numerator is prime to 5 and the denominator contains exactly
\(5^2\). Neither nonzero value is 1. The proposed valuation pair \(-1,-2\)
must consequently be corrected to \(-2,-2\).

For a signed nonzero primitive integer solution of \(x^5+y^3=z^7\),
put \(\eta=x^5/z^7\). If \(v_5(\eta)<0\), then \(5\mid z\).
If also \(5\mid x\), the equation forces \(5\mid y\), contradicting
primitivity. Thus
\[
v_5(\eta)=-7v_5(z)\in\{-7,-14,-21,\ldots\}.
\]
Neither value in (14) is compatible with this condition; \(\eta=0\)
is already forbidden by \(x\ne0\).

Accordingly, if the structural proof supplies this quadratic factor and
if \(\mathcal H\) holds, the global degree partition \(2+5\) is impossible.
This is conditional on \(\mathcal H\); it is not rational-point completeness,
an unconditional reducible-case exclusion, or a rational-root exclusion.

##### 6. Negative controls and lost-branch checks

* Quartic alone is insufficient. The rational point \((\alpha,\beta)=(3,6)\)
  satisfies (5), but (6) requires \(\gamma^2=3/35\), which is not a rational
  square because its 5-adic valuation is \(-1\).
* The conic and conjugacy alone are insufficient. For \(u=\theta\),
  \(v=-\theta\), (4) gives \((\alpha,\beta,\gamma)=(0,-3/5,0)\).
  The conic holds, but the quartic would require \(9/25=9\).
  Indeed \(\phi(\theta)=1500625-617400\theta\) and
  \(\phi(-\theta)=1500625+617400\theta\); relation (1) fails.
* Nonrationality matters. For \(u=v=2\), \(\phi(u)=352\) is rational
  and different from 0 and 1, but \(u-v=0\); the formulas are undefined.
  This is outside their stated domain.
* \(A=0\) was handled explicitly. No step divides by \(A\), \(H_5\),
  \(\alpha\), or \(\gamma\).
* The factors \(u^4,t^4\) were displayed before their zero roots were
  excluded by nonrationality/nonzeroness. The genuine nonzero \(\eta=0\)
  pair was retained and then excluded by the different condition
  \(\eta\ne0\).
* Neither (4) nor the table asserts that a point on the quartic alone
  lifts to the original polynomial. Endpoint candidates were obtained
  using the unsquared relation \(P=0\).

##### 7. Exact check record, provenance, and handoff

Two bounded read-only inline checks ran with
`timeout 120s python3 -I -B`, using `fractions.Fraction` and SymPy 1.12.
Each exited 0; together they used less than one second of reported
command wall time. They created no experiment package and provide finite
algebra controls, not universal rational-point evidence.

The checks verified all three identities in (2)–(3), the recurrence
polynomials, both endpoint factorizations, all six nonzero conjugate
candidates, exact values of \(\phi(u)\), all six mapped triples, and both
valuations in (14). Arithmetic in \(E\) used exact rational pairs with
multiplication \((a,b)(c,d)=(ac-35bd,ad+bc)\). The second check verified
(12) and equality of both expressions in (13).

Key stdout transcriptions:

```text
IDENTITIES: PASS
P(A=0) = -3*B**2*(5*B - 7)
P(A=70t,B=1260t^2) = 137200*t**4*(30*t - 1)*(40310*t - 1083)
SymPy 1.12
eta(t) = -86436000*t**5*(30*t - 1)*(2080*t - 51)
large eta factored = 2*3^16*7^4*17*23*19^10/(5^2*29^7*139^7): PASS
P5 boundary: eta=2401/25, valuation=-2; preflight eta=2401/5 is false.
```

Inputs were the delegated statement and
`artifacts/m2/selection/T112-quadratic-branch-preflight.md`. The author
did not read the root's proof text or source-paper proof. During the work
the lead agent also reported the endpoint correction and symmetric and
endpoint factorizations. Those exchanged findings are disclosed inputs;
the exact calculations above recomputed them. This separately authored
bounded check does not assert the independence of a whole second E3 proof.

No further lost algebraic branch or gap was found within this scope.
The unproved premise \(\mathcal H\) remains a substantive dependency.
Only this newly owned file was written; no state or Git mutation was made.
Acceptance, semantic review, and digest binding belong to the lead agent.

### Sources

#### T112 — quadratic branch and rational-point premise: source record

Checked 2026-09-09. Source-side GO for the required elementary bridges
and exact formulation of the remaining rational-point premise. This is
source verification, not authorship or acceptance of T112's proof, a
verification of Lemma 5.2, or an unconditional exclusion of the (2,5)
branch. Only the assigned source record is written in the project.

##### 1. Primary identities, versions, and unchanged archives

Sander R. Dahmen and Samir Siksek, *On the generalized Fermat equation
x^5+y^3=z^7*, July 2024, 28-page author working paper:
<https://few.vu.nl/~sdn249/GFE357.pdf>.
Archive: `artifacts/m2/t103-putz-357-source-v1/GFE357.pdf`.
SHA-256: `8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`.
Printed and one-based PDF pages coincide. No journal publication or
latest-version status is asserted.

J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author course
notes, 166 PDF pages: <https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
Archive: `artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`.
SHA-256: `de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
Printed page p is one-based PDF page p+2.

Both live author URLs were opened and their streamed hashes match the
unchanged archives. No new PDF was saved. Dahmen–Siksek pp.12–16 were
read for the bounded dependency check. The typeset p.14 was additionally
rendered from the pinned PDF and visually inspected for the typo below.

##### 2. Quadratic field: source scope and standard bridge

Dahmen–Siksek's global domain is equation (28), p.11:

    x,y,z in Z, xyz!=0, gcd(x,y,z)=1, x^5+y^3=z^7;
    phi(T)=15T^7-35T^6+21T^5;
    K_x=Q[T]/(phi(T)-x^5/z^7).

Integers may have either sign. Proposition 4.2, p.12, assumes
K_x is isomorphic to L times M with L,M number fields of degrees 2,5.
Its quadratic conclusion is L isomorphic to Q(sqrt(-35)). The quadratic
part of its proof uses Lemma 4.1's signature/ramification support,
Corollary 3.4 at 2, and Proposition 3.5 at 7. Its subsequent quintic
database classification is outside this record and is not transferred.
The new proof may establish the quadratic conclusion from its own
accepted coarse local premises; source attribution alone does not do so.

Milne **Example 2.41**, printed p.39 (PDF p.41), gives the maximal
quadratic formula. For squarefree integer d defining a genuine quadratic
field Q(sqrt(d)) (in T112, d<0):

    d=1 mod4: O=Z[(1+sqrt(d))/2], Disc(O)=d;
    d=2 or3 mod4: O=Z[sqrt(d)], Disc(O)=4d.

The displayed pairs 1,(1+sqrt(d))/2 or 1,sqrt(d) are integral bases.
This is not the polynomial discriminant of every chosen generator:
for d=-35, T^2+35 has discriminant -140, whereas the maximal generator
(1+sqrt(-35))/2 satisfies T^2-T+9 and the field discriminant is -35.

Other exact Milne locators, with applicable hypotheses:

| Printed locator | Standard statement, paraphrased |
|---|---|
| Proposition 7.31, p.120; setup p.119 | A complete DVR A with uniformizer pi; f in A[T], not necessarily monic. Every simple residue root has exactly one root lift in A in its residue class. |
| Theorem 7.38, p.123; Corollary 7.42, p.124 | For a complete discretely valued base and a finite separable extension, the valuation extends uniquely, the extension is complete, and its degree is e*f. Applies to Q2,Q3 and their finite extensions. |
| Proposition 7.50, pp.127–128 | Complete discretely valued K with K and residue field k perfect: finite unramified subextensions in an algebraic overfield correspond to finite residue subextensions. The proof constructs them by monic lifts of separable irreducible residue polynomials. |
| Theorem 1.14, p.20 | For pairwise comaximal ideals I_j of a commutative ring R, R/(product I_j) is the product of R/I_j. Applied over a field to distinct coprime polynomial factors. |
| Proposition 2.29, p.35 | The integral closure of an integrally closed domain A in a finite separable extension of its fraction field is finite if A is noetherian and free of the field degree if A is a PID. In particular, number-field maximal orders are finite free over Z. |
| Theorem 3.35, p.60 | A Dedekind domain A in a number field K, L/K finite, B its integral closure, B finite free over A: a prime of A ramifies iff it divides disc(B/A). The A=Z number-field application satisfies the freeness condition. |
| Lemma 3.37, pp.60–61 | Discriminants multiply for products of commutative A-algebras containing A, each finite free over A, by the block-diagonal trace form. |
| Proposition 8.2 and Corollary 8.4, p.136 | A finite separable field extension completed at an archimedean or discrete nonarchimedean absolute value gives the product of all extended completions; norms and traces become products and sums. |

For the maximal quadratic generator above, reduction modulo 2 is the
irreducible T^2+T+1, and reduction modulo 3 is T(T-1) with simple roots.
The listed standard results support the corresponding inert/unramified
and split assertions, subject to the proof's actual application checks.
For a number-field product, maximal orders are the componentwise product
by integrality; 3.37 concerns this product, not a polynomial product with
an additional resultant factor. Integral completion, if used, must be
justified separately from 8.2's field identity, for example by finite
freeness, CRT and 7.25, p.116/Aside 7.30, p.119 (DVR completion quotients
and inverse limits).

##### 3. Proposition 5.1: conjugate-root transfer and domain cautions

Proposition 5.1, statement p.13 and proof pp.13–14, is stated for every
non-trivial primitive integer solution of (2), with no positivity
assumption. It asserts no root of phi(T)-x^5/z^7 in Q(sqrt(-35)).
Its displayed proof starts with a root u and its conjugate v and then
divides by u-v. Thus that written transfer requires **u not in Q**;
the literal proposition statement includes rational roots but does not
supply that missing case in this step. T112's actual irreducible degree-2
factor supplies nonrationality: the image of T generates that field.
No unconditional all-roots version is accepted here.

Using s^2=-35 to avoid the source's later theta ambiguity, the source
construction in (30)–(38) is:

    phi_j(u,v)=(u^j-v^j)/(u-v),
    15*phi_7-35*phi_6+21*phi_5=0,
    Y=(42*phi_5-35*phi_6)/((u-v)*s),
    A=u+v, B=u*v, alpha=A^2/B, beta=Y/B^2.

Conjugation fixes A,B,Y. A rational gamma satisfying (38) is
A*(u-v)/(s*B). Equations (34)–(38), pp.13–14, give

    beta^2=alpha^4-4*alpha^3+6*alpha^2+9,
    alpha*(alpha-4)=-35*gamma^2.

All displayed denominators require u-v!=0 and B!=0. Here nonzero x,z
give eta=x^5/z^7!=0, hence neither u nor v is zero. A=0 and gamma=0
are allowed and must not be discarded. This is a one-way transfer from
conjugate roots; arbitrary points of this affine curve need not lift to
primitive integer solutions. Each identity remains a T112 proof check.

Two material p.14 corrections/cautions were visually verified:

- For alpha=0 the source prints phi(u)=2401/5 at u=±sqrt(-35)/5.
  Direct substitution requires **2401/25**, with v5=-2: u^2=-7/5
  cancels 15u^7+21u^5, leaving -35u^6=2401/25. This is a correction
  to the printed endpoint, not a change to the point premise below.
- The subsequent endpoint display uses theta without defining it there.
  The nearby quadratic-field context suggests sqrt(-35), but p.15 then
  defines theta as a root of a different quartic. Use an explicit chosen
  s with s^2=-35 and rederive endpoint formulas; do not conflate them.

##### 4. Exact unresolved affine rational-point premise

Lemma 5.2, statement p.14, uses affine coordinates (x,z,w); these map
to (alpha,beta,gamma), not to the original Fermat coordinates. It asserts
unconditionally, with no positivity, integrality, coprimality or other
congruence restrictions, that

    { (alpha,beta,gamma) in Q^3 :
        beta^2=alpha^4-4*alpha^3+6*alpha^2+9 and
        alpha*(alpha-4)=-35*gamma^2 }
      = { (0,3,0), (0,-3,0) }
        union { (35/9, epsilon*782/81, nu/9) :
                  epsilon,nu independently in {-1,1} }.

This full affine statement H_full contains exactly six triples. No
projective point-at-infinity assertion is needed for the transfer.
The sufficient weaker projection premise H is

    For every alpha,beta,gamma in Q,
      [beta^2=alpha^4-4*alpha^3+6*alpha^2+9 and
       alpha*(alpha-4)=-35*gamma^2]
      implies alpha in {0,35/9}.

H_full implies H; H alone is what the proposed endpoint reduction needs.
Neither premise is accepted or discharged by this source audit. In
particular, the quartic equation alone is not this premise: p.14 calls
it an elliptic curve of rank 1 with infinitely many rational points.

##### 5. What the lemma proof depends on; acceptance boundary

The proof of Lemma 5.2 occupies pp.14–16. It passes to the genus-2
quotient (39), reports its Jacobian's 2-Selmer rank and Mordell–Weil
rank 2, and uses 2-cover descent. On p.15 it uses a totally complex
quartic field asserted to have class number 1 and MAGMA's Bruin–Stoll
descent to obtain alternatives (40)–(42). It then uses elliptic curves
over that quartic: rank/basis assertions and elliptic curve Chabauty
on pp.15–16, including MAGMA's Nils Bruin implementation, to restrict
rational first coordinates. The p.15 remark that the quotient C
appears to have four rational points is not a proved complete list of C(Q).

No rank, class number, Selmer-set completeness, Mordell–Weil basis,
Chabauty completeness, or classification computation was reproduced or
accepted here; no associated code or certificate was retrieved. No
conjectural hypothesis is printed in Lemma 5.2's statement, but this
audit does not certify the underlying computational assumptions.

The elementary standard sources are sufficient for source-side GO.
The mathematical gap deliberately retained is H (or H_full). A proof
of the transfer and endpoint exclusions gives a conditional exclusion
under H, not an unconditional elimination of the (2,5) branch. Source
labels, matching hashes and the authors' assertion do not close H.

<a id="s113"></a>

## 113. Quartic class number

Statements and finite conclusions

**C85.** The polynomial h(X)=X^4-4X^3+6X^2+9 is irreducible over Q. For any root rho and F=Q(rho), define a=(-rho^3+4rho^2-3rho)/6. Then a^2=rho, the minimal polynomial of a is g(X)=X^4-2X^3+3, signature(F)=(0,2), O_F=Z[a] with integral basis (1,a,a^2,a^3), Disc(O_F)=3024=2^4*3^3*7, [O_F:Z[rho]]=12 and Disc(h)=435456. Every nonzero fractional ideal of O_F is principal, so the ordinary class number is 1, unconditionally. The complete prime-ideal (e,f) profiles at p=2,3,5,7 are respectively [(4,1)],[(3,1),(1,1)],[(1,1),(1,3)],[(2,1),(1,2)]. The only prime ideals of norm at most9 are (2,a-1),(3,a),(3,a-2),(5,a-3),(7,a-5), generated respectively by a-1,a,a-2,a^2-a-1,1+a-a^3, with respective norms2,3,3,5,7.

### Proof and certificate

#### T113 — explicit maximal order and class number one

2026-09-09. Root working proof, target E1. One fixed number field;
unconditional, with no GRH and no class-group software as a premise.

##### Exact statement

Let h(X)=X^4-4X^3+6X^2+9. It is irreducible over Q. For any root rho,
the field F=Q(rho) has degree 4 and signature (0,2). Define

    a=(-rho^3+4rho^2-3rho)/6.

Then a^2=rho, its minimal polynomial is g(X)=X^4-2X^3+3, and

    O_F = Z[a], basis (1,a,a^2,a^3),
    Disc(O_F)=3024=2^4*3^3*7, [O_F:Z[rho]]=12.

Every nonzero fractional ideal of O_F is principal. Thus the ordinary
ideal class group is trivial and its class number is 1. The complete
small-prime decompositions and principal witnesses needed in this proof
are given below. This establishes the quartic-arithmetic assertion used
in the source argument, not the rational-point premise H of T112.

##### 1. Field identification, irreducibility and signature

Begin with g and a root a in an algebraic closure of Q. The shifted
polynomial

    g(U+1)=U^4+2U^3-2U+2

is Eisenstein at 2: all nonleading coefficients are divisible by 2 and
the constant is not divisible by 4. Hence g is irreducible over Q
(indeed over Q2) and [Q(a):Q]=4. Put rho=a^2. Exact identities give

    h(X^2)=g(X)*g(-X),
    (-rho^3+4rho^2-3rho)/6=a.

For the second identity reduce with a^4=2a^3-3; in particular
a^6=8a^3-3a^2-6a-12. Thus h(rho)=0 and Q(rho)=Q(a) has degree 4.
Since h is monic of degree 4 it is irreducible. All roots rho give
isomorphic fields and the displayed inverse identity transports to
each of them. Both generators are algebraic integers.

For every real t,

    h(t)=t^2*(t-2)^2+2*t^2+9 >= 9 > 0.

Hence h has no real root; the four embeddings form two complex pairs.
No inference of irreducibility from positivity alone was made.

##### 2. Exact trace discriminant

Let R=Z[a], with ordered basis (1,a,a^2,a^3). Multiplication by a has
the following integer matrix, whose columns are images of that basis:

    M = [0 0 0 -3]
        [1 0 0  0]
        [0 1 0  0]
        [0 0 1  2].

The trace matrix T=(Tr(a^(i+j))) for 0<=i,j<=3 is

    T = [4 2 4  8]
        [2 4 8  4]
        [4 8 4  2]
        [8 4 2 -8],        det(T)=3024.

These entries follow from Tr(1)=4 and the power recurrence from g.
An independent short determinant identity is
Disc(g)=N(g'(a))=N(2*a^2*(2a-3))=16*9*21=3024:
N(a)=3 and N(2a-3)=2^4*g(3/2)=21. The sign in the derivative formula
is (-1)^(4*3/2)=+1. This is initially the discriminant of R, not yet
of the maximal order (Milne 2.34).

The maximal order O_F contains R with finite positive index I, and
Disc(R)=I^2*Disc(O_F) (Milne 2.25 and 2.29). Therefore only 2 or 3
can divide I; the exponent of 7 is only one. We next exclude both.

##### 3. Maximality at 2 and 3, without a circular factorization claim

We use the following standard local fact, including its short proof.
If a monic degree n Eisenstein polynomial over Z_p has a root pi,
then Q_p(pi) has degree n, ramification index n, and v_p(pi)=1/n.
For any element sum(c_i*pi^i), 0<=i<n, c_i in Q_p, its nonzero
summands have pairwise distinct valuations modulo Z. Thus the valuation
of their sum is their minimum. The sum is integral if and only if
every v_p(c_i)+i/n>=0, equivalently every c_i belongs to Z_p.
Consequently its full ring of integers is Z_p[pi]. This is the
uniformizer basis fact of Milne 7.55–7.56, with complete DVR hypotheses.

At 2 take pi=a-1. Its polynomial is the Eisenstein shift in Section 1.
Therefore R tensor Z2=Z2[a]=Z2[pi] is the full ring of integers of
F tensor Q2, which is a field. The shift of power bases is integral
and unimodular; no power-order index is hidden.

At 3,

    g(X) mod3 = X^3*(X+1).

The root 2 modulo 3 is simple: g'(2)=8 is a 3-adic unit. Hensel
(Milne 7.31) gives c in Z3 with c=2 modulo3 and g(c)=0. Divide

    g(X)=(X-c)*m(X),      m monic in Z3[X].

Reduction gives m(X) mod3=X^3, and its constant satisfies
(-c)*m(0)=3. As c is a unit, v3(m(0))=1, so m is Eisenstein of
degree 3. For a root b, its full local ring is Z3[b] by the local
fact above. Furthermore m(c)=g'(c) is a unit, hence (X-c) and m
are comaximal even in Z3[X]: divide m by X-c and use the unit
remainder m(c). Integral CRT now gives

    R tensor Z3 = Z3[X]/(g) = Z3 times Z3[b],
    F tensor Q3 = Q3 times Q3(b).

This proves maximality of the local order; it is not an application
of Dedekind's global polynomial factorization before maximality.

For completeness, passage back to global maximality needs no separate
integral-completion theorem. For any beta in O_F write beta=sum(q_i*a^i)
with q_i in Q. Its image in every local field factor at 2 or 3 remains
integral, since beta satisfies a monic polynomial over Z. The two
explicit local maximal-order equalities above imply q_i in Z2 and Z3.
Also I*beta belongs to R, since I is the order of the finite group
O_F/R. Thus denominators of q_i can only involve primes dividing I,
which are 2 and 3. Their local integrality excludes those denominators.
Every q_i is an integer, so O_F=R and Disc(O_F)=3024.

Finally the columns of the power basis of Z[rho] in the a-basis are

    [1  0 -3 -12]
    [0  0  0  -6]
    [0  1  0  -3]
    [0  0  2   8],       determinant -12.

Thus [O_F:Z[rho]]=12 and Disc(h)=12^2*3024=435456. The original
rho power basis is NOT maximal. The displayed a-basis specifies a
maximal integral basis in the original field via its exact inverse map.

##### 4. A complete small-prime range from Minkowski

Milne Theorem 4.3 says every ideal class contains an integral ideal J
with N(J) <= (4!/4^4)*(4/pi)^2*sqrt(3024). Here pi in the formula
is the circle constant, not the local uniformizer used earlier. As
pi>3 and 3024<60^2, this bound is

    (3/(2*pi^2))*sqrt(3024) < 60/6 = 10.

The strict upper bound 10 is exact; no rounded decimal is used to
discard a prime. N(J) is a positive integer, so N(J)<=9. By unique
factorization of nonzero ideals in the Dedekind domain O_F and
multiplicativity of ideal norms (Milne 3.7, 3.29, 4.1–4.2), every
prime factor P of J has N(P)=p^f<=9. It is therefore above one of
2,3,5,7. We must cover ALL prime ideals above those rational primes
whose residue degree permits this bound, not only one per prime.

Now that O_F=Z[a] has been proved, Milne Theorem 3.41 applies to g.
Its complete residue factorizations are:

| p | g modulo p | Complete (e,f) list |
|---|---|---|
| 2 | (X+1)^4 | (4,1) |
| 3 | X^3*(X+1) | (3,1), (1,1) |
| 5 | (X-3)*(X^3+X^2+3X+4) | (1,1), (1,3) |
| 7 | (X-5)^2*(X^2+X+6) | (2,1), (1,2) |

The F5 cubic takes values (4,4,2,4,1) at 0,1,2,3,4. It has no
root, so as a cubic it is irreducible. The F7 quadratic has
discriminant 5, not in the nonzero square set {1,2,4}, and is
irreducible. All displayed distinct factors are coprime. Thus the
only prime ideals of norm <=9 are precisely

    P2=(2,a-1), P30=(3,a), P32=(3,a-2),
    P5=(5,a-3), P7=(7,a-5).

Their norms are 2,3,3,5,7. The other prime above 5 has norm125 and
the other above 7 has norm49, outside the bound. There are no other
primes above 2 or 3 of residue degree 2 or 3 to contribute norms4,8,9.
Composite ideals of those norms are not omitted: they factor into the
listed prime ideals and will be principal once these five are.

##### 5. Exact principal witnesses

Every listed generator is in Z[a] and vanishes at the indicated
residue root, hence belongs to the corresponding prime ideal:

| Ideal | Integral generator w | N_F/Q(w) |
|---|---|---|
| P2 | a-1 | 2 |
| P30 | a | 3 |
| P32 | a-2 | 3 |
| P5 | a^2-a-1 | 5 |
| P7 | 1+a-a^3 | 7 |

For the first three witnesses, the norm is respectively g(1),g(0),g(2).
For the last two, using the matrix M of Section 2, the multiplication
matrices are explicitly

    M^2-M-I = [-1  0 -3 -3]
              [-1 -1  0 -3]
              [ 1 -1 -1  0]
              [ 0  1  1  1],       determinant 5;

    I+M-M^3 = [ 1  3  6  9]
              [ 1  1  3  6]
              [ 0  1  1  3]
              [-1 -2 -3 -5],       determinant 7.

These small integer determinants are finite arithmetic certificates
for the norms; no algebraic-number recognition or software class
number is required. Membership in P5 follows from 3^2-3-1=5;
membership in P7 follows from 1+5-5^3=-119, divisible by 7.
P30 and P32 are distinct: the residues of a are 0 and 2 modulo3.

For each P, w*O_F is contained in P, and
N(w*O_F)=abs(N_F/Q(w))=N(P). Equal finite indices in O_F force
w*O_F=P (Milne 4.1(c), 4.2). Thus every prime ideal in the required
range is principal. Every Minkowski representative J, including O_F
itself, is a product of these principal primes and is principal.
Every class is consequently trivial. Any nonzero fractional ideal has
one of these classes, so it too is principal. This proves class number 1.

##### Scope boundary

The result holds for this one explicitly identified quartic field and
all its nonzero fractional ideals. It is not a finite prime sample
extrapolated to infinitely many ideals: Minkowski proves the complete
representative bound and ideal factorization supplies the deduction.
No claim about all quartic fields, Euclideanity, a full unit group,
Selmer coverage, Mordell-Weil bases, Chabauty or the rational-point
premise H follows automatically. No previous septic claim is a truth
dependency of this self-contained arithmetic argument.

### Maximal order check

#### T113: an explicit maximal integral basis for the auxiliary quartic

Author: native subagent `/root/t105_proof_two`. Date: 2026-09-09.
Scope: irreducibility, signature, integral basis, maximality, discriminant,
and power-order index for this one quartic. Class number and the premise H
are not conclusions of this file.

Verdict: **GO.** For
\[
h(X)=X^4-4X^3+6X^2+9,\qquad F=\mathbb Q[\rho]/(h),
\]
the maximal order is monogenic:
\[
\mathcal O_F=\mathbb Z[a],\quad
a=\frac{-\rho^3+4\rho^2-3\rho}{6},\quad
g(a)=0,\quad g(X)=X^4-2X^3+3.
\]
An explicit maximal basis is
\[
\left(1,\ a,\ a^2,\ a^3\right)
=\left(1,\ \frac{-\rho^3+4\rho^2-3\rho}{6},
             \rho,\ \frac{\rho^2+3}{2}\right). \tag{1}
\]
Its discriminant is \(3024=2^4\,3^3\,7\), and
\[
[\mathcal O_F:\mathbb Z[\rho]]=12,\qquad
\operatorname{disc}(h)=435456=2^8\,3^5\,7.
\]
The field signature is \((0,2)\).

##### 1. Construction of the field and integral generator

The polynomial
\[
g(X+1)=X^4+2X^3-2X+2
\]
is Eisenstein at 2. Hence \(g\) is irreducible over \(\mathbb Q\) and
\(\mathbb Q_2\). Choose a root \(a\), of degree 4 over \(\mathbb Q\), and
put \(\rho=a^2\).

The exact identity
\[
h(X^2)=g(X)g(-X) \tag{2}
\]
gives \(h(\rho)=0\). Also \(a\ne0\), and
\[
a^4-2a^3+3=0
\quad\Longrightarrow\quad
a^3=\frac{\rho^2+3}{2},\qquad
a=\frac{\rho^2+3}{2\rho}\in\mathbb Q(\rho).
\]
Thus \(\mathbb Q(\rho)=\mathbb Q(a)\) has degree 4, proving irreducibility
of the degree-four polynomial \(h\), with no assumption that its quotient
was already a field.

Since \(h(\rho)=0\), we have
\(\rho(-\rho^3+4\rho^2-6\rho)=9\). Substituting this expression for
\(\rho^{-1}\) into the preceding formula for \(a\) proves (1).
In particular \(a^2=\rho\) and \(a^3=(\rho^2+3)/2\) exactly.

The element \(a\) is integral because \(g\) is monic in \(\mathbb Z[X]\).
Its powers in (1) form a rational basis, and multiplication stays in
their integer span by
\[
a^4=2a^3-3.
\]
Therefore \(\mathbb Z[a]\) is an integral order, not merely a proposed
rational lattice.

For every real \(x\),
\[
h(x)=x^2\bigl((x-2)^2+2\bigr)+9>0.
\]
There are no real roots. Irreducibility was proved separately above;
the resulting quartic field consequently has signature \((0,2)\).
The endpoint \(h(0)=9\) is retained.

##### 2. Exact discriminant of the integral order

Multiplication by \(a\), in the ordered basis \((1,a,a^2,a^3)\), has matrix
\[
C=
\begin{pmatrix}
0&0&0&-3\\
1&0&0&0\\
0&1&0&0\\
0&0&1&2
\end{pmatrix},
\qquad \det(XI-C)=g(X).
\]
The matrix of the trace pairing is
\[
T=(\operatorname{Tr}(a^{i+j}))_{0\leq i,j\leq3}
=
\begin{pmatrix}
4&2&4&8\\
2&4&8&4\\
4&8&4&2\\
8&4&2&-8
\end{pmatrix}.
\]
Its determinant is
\[
\det T=3024=2^4\,3^3\,7. \tag{3}
\]
These integer matrices are a direct finite certificate of the order
discriminant.

There is also a short independent algebraic evaluation of this same
determinant. For a monic quartic, the power-basis discriminant is the norm
of the derivative, since \((-1)^{4\cdot3/2}=1\). Here
\[
g'(a)=2a^2(2a-3),\quad
N(a)=3,\quad
N(2a-3)=2^4g(3/2)=21.
\]
Thus \(N(g'(a))=2^4\cdot3^2\cdot21=3024\), agreeing with (3).
This is still the discriminant of the displayed order at this point;
maximality is proved next.

##### 3. Local integral-basis lemma used for maximality

We use the standard facts that a finite extension \(L/\mathbb Q_p\) has
the unique extended valuation normalized by \(v(p)=1\), value group
\((1/e)\mathbb Z\), and \([L:\mathbb Q_p]=ef\). Its integers are exactly
the elements of nonnegative valuation.

For clarity, the needed consequence of Eisenstein is proved here.
Let \(q\in\mathbb Z_p[X]\) be monic Eisenstein of degree \(n\), and let
\(\pi\) be its root. Eisenstein irreducibility gives
\([\,\mathbb Q_p(\pi):\mathbb Q_p\,]=n\).
The root has valuation \(1/n\): nonpositive valuation would make its
leading term the unique minimum in \(q(\pi)=0\); at positive valuation
all the nonconstant terms other than the leading term have valuation
strictly greater than 1, so the constant term of valuation 1 must
balance the leading term. The value-group formula then gives \(e=n,f=1\).

Every element is uniquely \(\sum_{j=0}^{n-1}c_j\pi^j\), \(c_j\in\mathbb Q_p\).
Its nonzero terms have pairwise distinct valuations modulo \(\mathbb Z\),
namely \(v(c_j)+j/n\). The valuation of the sum is their minimum.
Therefore it is nonnegative exactly when every \(c_j\in\mathbb Z_p\):
for \(0\leq j<n\), the inequality \(v(c_j)+j/n\geq0\), with
\(v(c_j)\in\mathbb Z\), is equivalent to \(v(c_j)\geq0\).
It follows that
\[
\mathcal O_{\mathbb Q_p(\pi)}=\mathbb Z_p[\pi]. \tag{4}
\]
The argument applies to wild as well as tame degrees.

##### 4. Maximality at 2

Since \(g(X+1)\) is Eisenstein at 2, \(F\otimes\mathbb Q_2\) is one
degree-four field, and \(\pi=a-1\) is an Eisenstein uniformizer.
By (4),
\[
\mathcal O_{F\otimes\mathbb Q_2}
=\mathbb Z_2[a-1]=\mathbb Z_2[a].
\]
Thus the displayed global order is maximal at 2.

##### 5. Maximality at 3 by an integral CRT decomposition

The reduction is
\[
\bar g(X)=X^3(X+1)\in\mathbb F_3[X].
\]
The residue \(-1\) is a simple root, since
\(\bar g'(-1)=(-1)^3=-1\ne0\).
Simple-root Hensel lifting gives \(b\in\mathbb Z_3^\times\) with
\(b\equiv-1\pmod3\) and \(g(b)=0\).

Divide by the monic factor \(X-b\) over \(\mathbb Z_3\):
\[
g(X)=(X-b)m(X),\qquad m\in\mathbb Z_3[X]\text{ monic of degree }3.
\]
Reduction gives \(\bar m=X^3\), so every nonleading coefficient of \(m\)
is divisible by 3. Evaluation at zero gives
\[
m(0)=-3/b,
\]
whose valuation is exactly 1. Thus \(m\) is Eisenstein at 3.
If \(\pi\) is a root of \(m\), the cubic field \(L=\mathbb Q_3(\pi)\)
has maximal order \(\mathbb Z_3[\pi]\) by (4).

It remains important to prove an integral product decomposition.
Differentiating the factorization and evaluating at \(b\) gives
\[
m(b)=g'(b)\in\mathbb Z_3^\times.
\]
Hence \((X-b)\) and \(m\) are comaximal in \(\mathbb Z_3[X]\):
write \(m(X)=m(b)+(X-b)s(X)\) and divide by the unit \(m(b)\).
The integral Chinese remainder theorem now gives
\[
\mathbb Z_3[a]
\cong\mathbb Z_3[X]/(g)
\cong \mathbb Z_3\times\mathbb Z_3[X]/(m)
\cong \mathbb Z_3\times\mathcal O_L. \tag{5}
\]
This is the product of the maximal integer rings of the two field
factors of \(F\otimes\mathbb Q_3\). It proves 3-maximality; a mere
factorization over \(\mathbb Q_3\) would not suffice for (5).
No Newton polygon or black-box maximal-order result is needed here.

##### 6. Global maximality and index

For an integral order \(R\) in a number field, the maximal order contains
it with finite integer index \(I\), and
\[
\operatorname{disc}(R)=I^2\operatorname{Disc}(\mathcal O_F). \tag{6}
\]
Apply the order and index facts above to \(R=\mathbb Z[a]\).
From (3) and (6), no prime outside \(\{2,3,7\}\) can divide \(I\), and
7 cannot divide it because its exponent in (3) is only 1. Thus only
2 and 3 can divide \(I\).

Take any global algebraic integer \(\beta\in\mathcal O_F\), and express it
uniquely in the rational basis as
\[
\beta=c_0+c_1a+c_2a^2+c_3a^3,\qquad c_j\in\mathbb Q.
\]
The finite abelian group \(\mathcal O_F/R\) has order \(I\), so it is
annihilated by \(I\). Therefore \(I\beta\in R\) and \(Ic_j\in\mathbb Z\)
for each \(j\): only 2 and 3 can occur in the denominators of the \(c_j\).

For \(p=2,3\), the image of \(\beta\) in each explicitly constructed
field factor of \(F\otimes\mathbb Q_p\) is integral over \(\mathbb Z_p\),
because its monic polynomial over \(\mathbb Z\) remains a monic equation
there. It thus belongs to that field's integer ring. Sections 4 and 5
identify the product of those integer rings directly with
\(\mathbb Z_p[a]\). Consequently the image of \(\beta\) lies in
\(\mathbb Z_p[a]\). Since the rational basis remains a basis after scalar
extension to \(\mathbb Q_p\), uniqueness of its coordinates gives
\(c_j\in\mathbb Z_p\) for every \(j\).

Each rational \(c_j\) has denominators supported only at 2 and 3 and is
integral at both primes, so \(c_j\in\mathbb Z\). Hence every
\(\beta\in\mathcal O_F\) lies in \(R\). This proves \(R=\mathcal O_F\)
and \(I=1\), without a general maximal-order completion theorem:
\[
\mathcal O_F=\mathbb Z[a],\qquad
\operatorname{Disc}(\mathcal O_F)=3024.
\]

The original order \(\mathbb Z[\rho]\) is contained in this order because
\(\rho=a^2\). In the maximal basis, the columns for
\((1,\rho,\rho^2,\rho^3)\) form the integer matrix
\[
M=
\begin{pmatrix}
1&0&-3&-12\\
0&0&0&-6\\
0&1&0&-3\\
0&0&2&8
\end{pmatrix},
\qquad\det M=-12.
\]
Indeed \(\rho^2=-3+2a^3\) and
\(\rho^3=-12-6a-3a^2+8a^3\). Hence
\[
[\mathcal O_F:\mathbb Z[\rho]]=12,\qquad
\operatorname{disc}(h)=12^2\cdot3024=435456.
\]
This explicitly separates the maximal discriminant from the defining
polynomial discriminant.

##### 7. Controls, bounded development checks, and limits

The element \(a\) is integral but is not in \(\mathbb Z[\rho]\), as its
unique degree-at-most-three expression in (1) has noninteger coefficients.
It is an explicit witness that the power order is not maximal.

Perturbing the denominator 6 in that expression to 12 gives \(a/2\).
Its field norm is \(3/16\), not an integer. Thus \(a/2\) is not integral;
the perturbed denominator does not give an alternative integral basis.

Bounded development checks used this single polynomial and exact
arithmetic, with a 120-second command limit:

* SymPy 1.14.0 in `.venv` returned discriminant 3024 from `round_two`.
  Its basis lattice was represented with columns
  `[[12,0,6,0],[0,12,0,6],[0,0,6,4],[0,0,0,2]]/12`.
  This was a diagnostic, not the maximality proof.
* A CyPari2 probe in the existing `beal-sage` environment printed the
  explicit basis from `nf_get_zk()`, then exited 1 because the requested
  `nf_get_disc` accessor does not exist. The partial command is not
  represented as a completed arithmetic verification. Earlier import
  checks found no CyPari2 in `.venv` and made no field computation there.
* A final exact SymPy 1.14.0 check exited 0. It verified (2), all
  expressions for \(a,a^2,a^3\), the characteristic polynomial of \(C\),
  the trace matrix \(T\), both discriminants, \(\det M=-12\), and the
  perturbed norm \(3/16\). Its reported command wall time was below one
  second. No package or installed library was modified.

The final arithmetic stdout included:

```text
g(X+1) x**4 + 2*x**3 - 2*x + 2
TRACE_MATRIX [[4, 2, 4, 8], [2, 4, 8, 4], [4, 8, 4, 2], [8, 4, 2, -8]]
DISC 3024 {2: 4, 3: 3, 7: 1}
POWER_ORDER_TRANSITION [[1, 0, -3, -12], [0, 0, 0, -6], [0, 1, 0, -3], [0, 0, 2, 8]] DET -12
PERTURBED_NORM 3/16
MAXIMALITY_REDUCTION_AT_3 x**4 + x**3
ALL_FINITE_IDENTITIES_PASS
```

The preflight and delegated scope were read. During development the
lead agent shared the correct tool environment, numeric diagnostics,
and the proposed simpler generator \(a\). All identities and local
maximality arguments in this certificate were then checked explicitly.
No whole-proof E3 independence is claimed.

This file proves no ideal-class or rational-point theorem. The ordinary
class-number argument is the lead agent's separate responsibility.
Only this new owned file was written; there were no controller, Git,
historical-artifact, or installed-library mutations by this author.

### Sources

#### T113 — quartic maximal order and class number: source record

Checked 2026-09-09. Source-side GO for the standard bridges below.
This record identifies sources and application conditions; it does not
compute or accept the new field proof, its integral basis, discriminant,
ideal generators, or class number. Target E1 only. No acceptance of the
rational-point premise H, no GRH premise, and no operational-state edits.

##### 1. Primary identities and pinned bytes

Sander R. Dahmen and Samir Siksek, *On the generalized Fermat equation
x^5+y^3=z^7*, July 2024, 28-page author working paper:
<https://few.vu.nl/~sdn249/GFE357.pdf>.
Archive: `artifacts/m2/t103-putz-357-source-v1/GFE357.pdf`.
SHA-256: `8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`.
Printed and one-based PDF pages coincide. No journal publication or
latest-version status is asserted.

J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author course
notes, 166 PDF pages: <https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
Archive: `artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`.
SHA-256: `de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
Printed page p is one-based PDF page p+2.

Both live author URLs were opened for T113. Their independently streamed
SHA-256 values match the unchanged archives. No new PDF was saved.
All standard Milne statements used here are unconditional.

##### 2. Exact Dahmen–Siksek assertion and scope

On p.15, inside the proof of Lemma 5.2 (statement p.14, proof pp.14–16),
the authors take a root theta of

    h(X)=X^4-4X^3+6X^2+9

and assert that h is irreducible and Q(theta) is a totally complex
quartic field of class number 1. This is an unnumbered arithmetic
assertion within the lemma proof, not a separately displayed integral-basis
or class-number certificate. T113 calls the quartic root rho to keep it
distinct from earlier quadratic-field notation.

The fixed-field assertion has no positivity, primitivity, congruence or
Fermat-solution hypotheses. Its intended ordinary class-number conclusion
is that every nonzero fractional ideal of the maximal order is principal.
The statement does not concern every order in the field. No conjectural
hypothesis is printed in this passage, but that does not certify the
assumptions of any underlying software calculation.

The same p.15 subsequently uses the field in a MAGMA 2-cover descent to
obtain (40)–(42); pp.15–16 also use rank/basis assertions and elliptic
Chabauty. None is a T113 premise or consequence. No explicit maximal-order
or class-number certificate is displayed in the inspected sentence, and
no associated code/data was retrieved in this bounded check. This is not
a claim that no such code exists. Proving the fixed-field assertion alone
does not prove Lemma 5.2 or H.

##### 3. Milne: orders, local bases and index control

| Printed locator | Exact relevant scope and statement, paraphrased |
|---|---|
| Proposition 2.4, p.26, proof p.27 | For a domain A inside a field L, alpha is integral over A iff a nonzero finitely generated A-submodule M of L satisfies alpha*M contained in M. A monic polynomial in A[X] annihilating alpha is also an immediate integrality certificate by definition, p.25. |
| Proposition 2.11, p.29 | A integrally closed with fraction field K, L/K finite: alpha in L is integral over A iff its monic minimal polynomial over K has coefficients in A. Applies to Z and Z_p. Trace and norm alone are not a general quartic integrality test; Remark 2.12's such criterion is quadratic. |
| Lemma 2.23, p.33; Remark 2.25, p.34 | Changing a basis multiplies its trace discriminant by the square of the change-of-basis determinant. For a full-rank sublattice R of a finite free integral ring B over Z, disc(R)=[B:R]^2*disc(B). In particular use B=O_F only after R is shown integral and full rank. |
| Proposition 2.29 and Corollary 2.30, p.35 | The integral closure of an integrally closed domain A in a finite separable extension of its fraction field is finite if A is noetherian, and free of the field degree if A is a PID. The number-field maximal order is the largest subring finite as a Z-module. Thus a full integral order has finite index in O_F. |
| Proposition 2.34, p.37; norm/trace definitions p.31 | For characteristic-zero K and L=K[alpha] of degree n with monic minimal polynomial f, the power-basis discriminant is (-1)^(n(n-1)/2)*Norm(f'(alpha)). Field norm and trace are the determinant and trace of multiplication. A polynomial discriminant is not automatically the maximal-order discriminant. |
| Proposition 3.53, p.66 | A Dedekind domain A with fraction field K, nonzero prime p, and monic f of degree n with all nonleading coefficients in p and constant coefficient of p-valuation exactly 1: f is irreducible over K and the root field is totally ramified of degree n at p. Applies over Z or Z_p. |
| Proposition 7.31, p.120; setup p.119 | A complete DVR A; f in A[X], not necessarily monic. Each simple root modulo the maximal ideal has a unique root lift in A in that residue class. |
| Theorem 7.33 and Lemma 7.34, p.121; proof continues p.122 | A complete DVR A, monic f in A[X], and a factorization of its reduction into monic coprime factors g0,h0: there are unique monic lifts f=g*h, reducing to g0,h0, and (g,h)=A[X]. Lemma 7.34 gives strict coprimality already over any local ring when one factor is monic and the reductions are coprime. |
| Theorem 7.38, p.123; Corollary 7.42 and following paragraph, p.124 | K complete discretely valued, L/K finite separable: the valuation extends uniquely, L is complete, [L:K]=e*f, and the valuation ring of L is the integral closure of that of K. These hypotheses hold for the proposed Q2 and Q3 fields. |
| Proposition 7.55, pp.129–130; Remark 7.56, p.130 | K complete discretely valued nonarchimedean. An Eisenstein root of degree n generates a totally ramified extension and has base-normalized valuation 1/n. For any finite totally ramified L/K and any uniformizer Pi of L, its valuation ring B equals A[Pi]. Consequently the first n powers give an integral basis. No Galois or tameness hypothesis is imposed. |
| Theorem 1.14, p.20 | For pairwise comaximal ideals I_j of a commutative ring A, A/(product I_j) is the product of A/I_j. This is an integral-ring CRT, not just a field factorization. |
| Proposition 8.2, p.136 | For a finite separable extension L/K and an archimedean or discrete nonarchimedean absolute value, L tensor_K K_hat is the product of the extended completions. This theorem states a field-algebra identity, not an integral-completion identity. |

The local factor route needs the actual monic coefficients, factor degrees,
simple-root/unit assertions, Eisenstein conditions and change of generator
proved in the new argument. In particular, Hensel's coprime-factor statement
does not require each residue factor itself to be separable. Its conclusion
(g,h)=Z_p[X] supplies integral CRT directly; no extra resultant assertion
is needed. An Eisenstein root must be used in the correct translated or
untranslated coordinate before invoking its uniformizer basis.

Elementary application, not a separately numbered source theorem: if
R is a proved full integral order and m=[O_F:R], then m*O_F is contained
in R, while Remark 2.25 restricts prime divisors of m. Under each field
component map F -> F_v, a monic integral annihilator remains such an
annihilator. Hence an element of O_F maps into every component's local
maximal ring. If the proof identifies their product with R tensor Z_p,
that element's coordinates in the chosen R-basis are p-integral. Combining
this for every possible index prime with the denominator restriction gives
maximality. These coordinate and index checks remain proof obligations.
This route neither assumes nor needs the more general identity
O_F tensor Z_p = product O_(F_v), and 8.2 is not misquoted as proving it.

##### 4. Minkowski and exhaustive small-ideal certificates

**Theorem 4.3, printed p.70, proof p.81** (using Proposition 4.27,
pp.80–81): for a degree-n number field K with 2s nonreal embeddings and
maximal-order discriminant Delta_K, every ordinary ideal class has a
nonzero integral ideal representative a with

    N(a) <= (n!/n^n)*(4/pi)^s*sqrt(abs(Delta_K)).

The norm here is the positive integer [O_K:a], not an element norm or
an index in a nonmaximal order. The field degree, signature and maximal
discriminant are application hypotheses to establish. Use the exact
formula and a rigorous bound: p.70's decimal constant table is rounded,
and the informal strict '<' in p.71's discussion must not replace the
theorem's '<=' at an integer endpoint.

The additional finite-ideal bridges are:

- **Theorem 3.29, p.57**, makes O_K Dedekind: A Dedekind, L/Frac(A)
  finite separable, B its integral closure. **Theorem 3.7, pp.49–50**,
  gives unique factorization of every proper nonzero ideal in a
  Dedekind domain into positive powers of distinct nonzero prime ideals.
- **Theorem 3.41, pp.62–63**: A Dedekind, L/K finite separable,
  B its integral closure and B=A[alpha]. Factoring the monic minimal
  polynomial modulo a nonzero prime p as product g_i^e_i, with g_i
  distinct monic irreducible residue polynomials, gives the full
  factorization pB=product (p,g_i(alpha))^e_i and residue degrees deg(g_i).
  **Remark 3.43, p.63**, allows this at a particular prime when the
  discriminant quotient is prime to p; over Z, that is the condition
  p does not divide [O_K:Z[alpha]]. Do not use a nonmaximal power order's
  reduction at an index prime as a maximal-order factorization.
- **Proposition 4.1(c), p.69**, for the same finite separable extension,
  identifies the ideal norm of a nonzero principal integral ideal with
  the ideal generated by its element norm; no Galois hypothesis is needed
  for (c). **Proposition 4.2, pp.69–70**, makes numeric ideal norms
  multiplicative and gives [a:b]=N(a^(-1)*b) for nonzero fractional
  ideals b contained in a. For 0!=gamma in a, equality
  abs(Norm(gamma))=N(a) therefore proves a=(gamma); p.71 explicitly
  describes this test.

Elementary consequence to apply and verify, not a field computation here:
it suffices to prove every prime ideal of norm at most the rigorously
bounded Minkowski value principal. Every factor of a bounded integral
ideal also has bounded positive norm. All primes and all residue degrees
that can contribute must be covered, not merely one ideal above each
rational prime. Membership of each proposed generator and its exact
nonzero norm are necessary certificates.

##### 5. Handoff boundary

No access gap or missing standard source bridge was found for the revised
local maximal-basis route. No field arithmetic, proof review, class-group
software run, or certificate validation was performed by this source task.
The new irreducibility/signature proof, generator identities, local basis
checks, exact discriminant, finite norm range and complete principal-ideal
witnesses still require authorship and independent semantic review. A raw
class-group output, with or without a stated GRH condition, is not accepted
as that argument. Only this assigned new source record was written.

<a id="s114"></a>

## 114. Quartic units

Statements and finite conclusions

**C86.** For ANY root a of X^4-2X^3+3, let F=Q(a) and epsilon=a^2+a+1. EVERY u in O_F^* has a UNIQUE expression u=s*epsilon^n with s in{1,-1} and n in Z. The torsion subgroup is exactly{1,-1}; O_F^*/(O_F^*)^2 has exactly four distinct representatives{1,-1,epsilon,-epsilon}, hence is isomorphic to (Z/2Z)^2.

### Proof and certificate

#### T114 — every unit of the auxiliary quartic

2026-09-09. Root explicit working proof, target E1. Standard bridges are
identified in sources.md; C85/E1 is the prior mathematical dependency.

##### Exact statement

For ANY root a of g(X)=X^4-2X^3+3, let F=Q(a). Then, for EVERY
u in O_F^*, there exist UNIQUE s in {1,-1} and n in Z such that

    u = s epsilon^n,             epsilon = a^2+a+1.

The torsion subgroup is exactly {1,-1}. The unit square-class group has
exactly four distinct representatives {1,-1,epsilon,-epsilon} and is
isomorphic to (Z/2Z)^2. No rational-point, Selmer or Beal conclusion follows.

Input C85: g irreducible, F signature(0,2), O_F=Z[a], Disc(F)=3024;
F tensor Q_3 = Q_3 times L, where [L:Q_3]=3. Class number one is
also known from C85 but not needed for the unit theorem itself.

##### 1. No quadratic subfield; torsion exactly plus/minus one

Suppose E is a degree2 subfield of F. Tensoring the inclusion with Q_3
is injective (a rational vector-space basis proves this directly).
Compose E tensor Q_3 -> F tensor Q_3 with the Q_3 projection.
It is a unital Q_3-algebra homomorphism to Q_3. A quadratic etale
algebra admitting such a homomorphism is Q_3 times Q_3: its separable
quadratic polynomial has a Q_3 root and hence splits into distinct roots.
Since F is a vector space of dimension2 over E, tensoring an E-basis
shows F tensor Q_3 is free of rank2 over E tensor Q_3.
Its two idempotent summands must therefore each have Q_3-dimension2.
But Q_3 times the cubic FIELD L has only the two nontrivial idempotents,
whose summands have dimensions1 and3. Contradiction.

Let zeta in F be a root of unity other than +/-1. It is nonreal in a
complex embedding. Its degree over Q divides4 and is not1; degree2
is excluded above. If its degree is4 then F=Q(zeta). Set
t=zeta+zeta^(-1), a real number. The equation Z^2-tZ+1=0 and
nonreality of zeta show [Q(zeta):Q(t)]=2. Thus Q(t) is a quadratic
subfield, again impossible. This proves mu(F)={+/-1}, without any
decimal root test or assertion about all roots of unity in Q_3.

##### 2. Explicit unit and strict archimedean bound

The exact polynomial identity modulo g is

    (a^2+a+1)(a^3-3a^2+2a+1)=1.

Both factors are integral, so epsilon is a unit. Its characteristic
polynomial, obtained as Res_X(g(X),Y-(X^2+X+1)), is

    q(Y)=Y^4-10Y^3+30Y^2-4Y+1.

In particular Tr(epsilon)=10, N(epsilon)=1. If epsilon had finite
order, all four conjugates would have modulus1 and the triangle
inequality would give |Tr(epsilon)|<=4. Hence it has infinite order.

Here is a rationally certified bound, not a numerical root enclosure.
Since g has no real roots, write its real factorization into conjugate
pairs as (X^2-sX+p)(X^2-tX+q0), with p,q0>0. Comparison gives

    p*q0=3, s+t=2, s*t=-(p+q0), s*q0+t*p=0.

Set y=p+q0. Then y>=2 sqrt(3)>3, and {s,t}={1+sqrt(1+y),
1-sqrt(1+y)}. The last equation above yields
y^2=(p-q0)^2(1+y)=(y^2-12)(1+y), so y^3-12y-12=0.
That polynomial is strictly increasing for y>=3 and is positive at4.
Therefore y<4. Each of p,q0 is less than3: if, say, p>=3, then
p+3/p>=4, contradicting y<4. Every conjugate a_i thus satisfies
|a_i|<sqrt(3), whence

    |epsilon_i| <= |a_i|^2+|a_i|+1 < 4+sqrt(3) < 6.

Define the house R(v)=max_i |v_i|. For units of this totally complex
quartic the absolute values are r,r,r^(-1),r^(-1), where r=R(v)>=1:
complex pairs give N(v)>0, and an integral unit has N(v)=1.
If R(v)=1, all conjugates have modulus1, so the integral v is a root
of unity by Milne Corollary5.6 p.87. Non-torsion units thus have R(v)>1.
We have 1<R(epsilon)<6. The first strict inequality also follows
from trace10 and norm1. Powers obey R(v^k)=R(v)^|k| for integers k.

##### 3. Every possible smaller non-torsion unit lies in a fixed finite box

Suppose v is a non-torsion unit with R(v)<sqrt(6). It is not rational,
as rational algebraic-integer units are +/-1. Its degree divides4;
Section1 excludes degree2. Therefore it generates F and has monic
irreducible minimal polynomial

    f(Y)=Y^4+bY^3+cY^2+dY+1,       b,c,d in Z.

The constant is N(v)=1. Pair the complex roots as r exp(+/-i theta)
and r^(-1) exp(+/-i phi), with 1<=r<sqrt(6). Writing cosines as A,B,

    |b|, |d| <= 2(r+r^(-1)) < 6,
    c = r^2+r^(-2)+4AB.

The first strict bound uses r+r^(-1) increasing for r>=1 and
sqrt(6)+1/sqrt(6)=7/sqrt(6)<3 (49<54).
The second gives -2<=c<37/6+4=61/6, since r^2+r^(-2)>=2
and is strictly less than6+1/6. As coefficients are integral,

    -5 <= b,d <= 5,              -2 <= c <= 10.            (BOX)

There are EXACTLY 11*13*11=1573 triples. This box is a NECESSARY
superset; it is not claimed every polynomial in it has the right roots.
No rounding, ordering of b/d, positivity of trace, or reciprocal/sign
quotient is used to omit entries. Endpoints are all included.

Since v generates F and is integral, the discriminant/index identity is

    Disc(f)=Disc(O_F)*[O_F:Z[v]]^2 = 3024*m^2, m a positive integer.

In particular Disc(f)>0. No converse from this identity is asserted.

##### 4. Exact finite exclusion certificate

The complete (BOX) enumeration has just two triples with a POSITIVE
discriminant divisible by3024:

| b | c | d | Disc(f) | Disc(f)/3024 |
|---:|---:|---:|---:|---:|
| -2 | 9 | -2 | 60480 | 20 |
| 2 | 9 | 2 | 60480 | 20 |

Neither quotient is a square: 4^2<20<5^2. Thus NO polynomial in
(BOX) has positive discriminant3024 times a square. In particular,
no non-torsion unit of F has house less than sqrt(6).

certificate_check.py derives the discriminant symbolically using SymPy,
then evaluates its integer polynomial on every triple. The independent
checker uses a Sylvester resultant determinant, not that polynomial.
Final commands, complete outputs, versions and exit codes are bound by
the verification index. The universal-to-finite reduction is Sections1–3,
not a claim inferred merely from absence in a guessed finite search.

##### 5. Completeness and square classes

By Dirichlet's theorem and signature(0,2), O_F^*/mu(F) is infinite
cyclic. Choose a generator delta of its free part. It is non-torsion,
and epsilon=s delta^k with s in{+/-1}, k a nonzero integer.
If |k|>=2, then

    1<R(delta)=R(epsilon)^(1/|k|)<=sqrt(R(epsilon))<sqrt(6),

contradicting Section4. Hence |k|=1 and epsilon generates the full
free part. Its infinite order and mu(F)={+/-1} prove uniqueness.
Squaring the unique expression s epsilon^n removes s and doubles n;
there are precisely the four stated distinct square classes. In
particular epsilon^2 alone would miss the odd exponent class, and
-1 is NOT a square of a unit.

##### Scope and trust

This is one complete explicit working argument with an independently
checked finite calculation and independent semantic review: E1 only.
The full universal proof is not independently reimplemented or formalized.
The PARI suggested unit/regulator is discovery provenance only; no bnf,
GRH, numerical regulator, field-list or H assumption enters this proof.

### Completeness check

#### T114 — algebra and completeness check

2026-09-09. Author: independent algebra scout. Target: E1 support, subject
to the package's semantic review and captured final finite checks. This
file does not claim acceptance or an independent whole-proof E3 result.

##### 1. Scope, inputs and disclosed collaboration

For
\[
 F=\mathbb Q(a),\qquad a^4-2a^3+3=0,
\]
the input from C85 is that this polynomial is irreducible,
\(\mathcal O_F=\mathbb Z[a]\), the signature is \((0,2)\), the field
discriminant is \(3024\), and
\[
 F\otimes_{\mathbb Q}\mathbb Q_3\simeq\mathbb Q_3\times L,
 \qquad [L:\mathbb Q_3]=3,\quad L\text{ a field}.
\]
Class number one is not needed. The assertion checked here is
\[
 \mathcal O_F^\times=\{\,\pm\varepsilon^n:n\in\mathbb Z\,\},
 \qquad \varepsilon=a^2+a+1,
\]
with unique sign and exponent, hence exactly four unit square classes.
This is not a rational-point completeness statement, the premise H,
a descent-coverage theorem or a theorem about Beal's conjecture.

Root supplied the PARI-suggested epsilon and inverse, its quartic
polynomial, the proposed coefficient box, the two discriminant hits,
and the local \(1+3\) route to no quadratic subfield. I independently
checked the algebraic implications and recomputed all 1573
discriminants by integer Newton sums and trace-Gram determinants,
not a CAS discriminant call. We exchanged findings during authorship.
The main proof and other finite checker were not read for this derivation.
Thus this is a checked companion argument, not a claim of unshared
discovery or a second independent proof of the entire package.

The standard dependencies are the field-degree tower and scalar-extension
rules, integrality of minimal polynomials, the index-discriminant identity,
and Dirichlet's unit theorem. Their precise primary-source statements are
recorded in `sources.md`: Milne, *Algebraic Number Theory* v3.08,
pp.21–24, Proposition 2.11, Proposition 2.29 and Remark 2.25,
Proposition 2.34, and Theorems 5.1 and 5.9. The arguments below require
neither a numerical regulator nor GRH nor a cyclotomic-field enumeration.

##### 2. No quadratic subfield

Suppose a quadratic field \(E\) were contained in \(F\).
Then \(F\) is free of rank two over \(E\), so after scalar extension
\(F\otimes\mathbb Q_3\) is free of rank two over
\(E\otimes\mathbb Q_3\).

If \(E\otimes\mathbb Q_3\) is a quadratic field, compose its inclusion
in \(\mathbb Q_3\times L\) with projection onto \(\mathbb Q_3\).
This is a unital homomorphism of \(\mathbb Q_3\)-algebras from a
degree-two field into \(\mathbb Q_3\), hence injective, which contradicts
the dimensions.

Otherwise \(E\otimes\mathbb Q_3=\mathbb Q_3\times\mathbb Q_3\).
Its two nonzero complementary idempotents must each cut out a
two-dimensional \(\mathbb Q_3\)-summand in the free rank-two module.
But all idempotents of \(\mathbb Q_3\times L\) are coordinatewise
zero or one, and their summand dimensions are only \(0,1,3,4\).
Again this is impossible.

Thus \(F\) has no quadratic subfield. For every nonrational
\(v\in F\), the degree \([\mathbb Q(v):\mathbb Q]\) divides four
and is neither one nor two. Therefore it is four and \(\mathbb Q(v)=F\).

##### 3. An exhaustive small-unit obstruction, including house one

Write \(H(v)=\max_\sigma|\sigma(v)|\), where all four embeddings of
\(F\) are used. For any unit \(v\), its norm is positive, since the
four embeddings form two complex conjugate pairs. Its norm is therefore
\(+1\). Its conjugate moduli can be ordered as
\[
 r,r,r^{-1},r^{-1},\qquad r=H(v)\geq1.
\]

Suppose \(v\) is nonrational and \(r<\sqrt6\). Section 2 makes its
minimal polynomial a monic quartic
\[
 f_v(Y)=Y^4+bY^3+cY^2+dY+1,\qquad b,c,d\in\mathbb Z.
\]
The trace bounds for \(v\) and \(v^{-1}\), respectively, give
\[
 |b|,|d|\leq2(r+r^{-1})
 <2\left(\frac52+\frac25\right)=\frac{29}{5}<6.
\]
Here \(r<\sqrt6<5/2\) and \(r+r^{-1}\) is increasing for \(r\geq1\).
Thus \(-5\leq b,d\leq5\).

If the conjugate pairs are \(v_1,\overline v_1\) and
\(v_2,\overline v_2\), their pairwise-product sum is
\[
 c=r^2+r^{-2}
 +(v_1+\overline v_1)(v_2+\overline v_2).
\]
The last product lies in \([-4,4]\), since \(|v_1v_2|=1\).
Consequently
\[
 -2\leq c
 <\left(\frac{25}{4}+\frac4{25}\right)+4
 =\frac{1041}{100}<11,
\]
so \(-2\leq c\leq10\). This derivation includes \(r=1\);
it does not presume that the tested unit is nontorsion.

Since \(\mathbb Z[v]\) is a full-rank integral order in \(\mathcal O_F\),
\[
 \operatorname{disc}(f_v)
 =3024[\mathcal O_F:\mathbb Z[v]]^2.
\]
This is a positive square multiple of 3024, not merely a positive
multiple. Hence every such nonrational unit would supply a triple in
the following explicitly exhaustive set:
\[
 (b,c,d)\in\{-5,\ldots,5\}\times\{-2,\ldots,10\}
                   \times\{-5,\ldots,5\}.
\]
There are exactly \(11\cdot13\cdot11=1573\) triples.

Here is the complete integer reference calculation used in this scout.
For roots \(v_i\), Newton's identities give \(s_n=\sum_i v_i^n\);
the displayed initialization and recurrence compute \(s_0,\ldots,s_6\).
The determinant of \((s_{i+j})_{0\leq i,j\leq3}\) is the discriminant:
this matrix is \(V^{\mathsf T}V\) for the Vandermonde matrix
\(V=(v_i^j)\). This holds as a polynomial identity even for a reducible
or repeated-root input. Such inputs may be retained in the candidate
superset; no irreducibility test is needed.

```python
from itertools import permutations
from math import prod, isqrt

perms = [
    (p, (-1)**sum(p[i] > p[j]
                 for i in range(4) for j in range(i+1, 4)))
    for p in permutations(range(4))
]
hits = []
count = 0
for b in range(-5, 6):
    for c in range(-2, 11):
        for d in range(-5, 6):
            s = [4, -b, b*b-2*c, -b**3+3*b*c-3*d,
                 b**4-4*b*b*c+4*b*d+2*c*c-4]
            for n in (5, 6):
                s.append(-b*s[n-1]-c*s[n-2]-d*s[n-3]-s[n-4])
            D = sum(sign*prod(s[i+p[i]] for i in range(4))
                    for p, sign in perms)
            count += 1
            if D > 0 and D % 3024 == 0:
                k = D // 3024
                hits.append((b, c, d, D, k, isqrt(k)**2 == k))
print('TRIPLES', count)
print('HITS', hits)
assert count == 1573
assert hits == [
    (-2, 9, -2, 60480, 20, False),
    (2, 9, 2, 60480, 20, False),
]
print('NO_POSITIVE_SQUARE_QUOTIENT: PASS')
```

The observed output was exactly:

```text
TRIPLES 1573
HITS [(-2, 9, -2, 60480, 20, False), (2, 9, 2, 60480, 20, False)]
NO_POSITIVE_SQUARE_QUOTIENT: PASS
```

Both hits have quotient 20, and \(4^2<20<5^2\). Thus no triple
has a positive square quotient. The resulting obstruction is
\[
 \boxed{\text{There is no nonrational unit }v\in\mathcal O_F^\times
                     \text{ with }H(v)<\sqrt6.}
\]
The reduction, not finiteness alone, is what covers all units in that
archimedean interval. In particular, any root of unity in \(F\) has
house one and is therefore rational. The only rational roots of unity
are \(+1,-1\), so \(\mu(F)=\{+1,-1\}\).

##### 4. Exact epsilon identities and a rational house bound

Reduction using \(a^4=2a^3-3\) gives
\[
 (a^2+a+1)(a^3-3a^2+2a+1)=1.
\]
Both factors are integral, so epsilon is a unit. The multiplication
matrix of \(a\) in \(1,a,a^2,a^3\) is
\[
 C=\begin{pmatrix}
 0&0&0&-3\\1&0&0&0\\0&1&0&0\\0&0&1&2
 \end{pmatrix}.
\]
Putting \(M=C^2+C+I\), exact multiplication gives
\[
 \operatorname{tr}(M),\operatorname{tr}(M^2),
 \operatorname{tr}(M^3),\operatorname{tr}(M^4)
 =10,40,112,-44.
\]
Newton's identities then give
\[
 \det(YI-M)=Y^4-10Y^3+30Y^2-4Y+1.                 \tag{1}
\]
This also checks \(\operatorname{N}(\varepsilon)=1\).
The element epsilon is nonrational, since otherwise \(a\) would
satisfy a quadratic polynomial over \(\mathbb Q\). Thus (1) is also
its minimal polynomial by Section 2.

There is a short exact bound avoiding decimal root enclosures. Arrange
the conjugates as \(e_1,\overline e_1,e_2,\overline e_2\), and set
\[
 z=|e_1|^2+|e_2|^2>0.
\]
For any four numbers \(w_1,w_2,w_3,w_4\), their three paired sums
\[
 w_1w_2+w_3w_4,\quad w_1w_3+w_2w_4,\quad
 w_1w_4+w_2w_3
\]
have elementary symmetric functions
\[
 E_2,\quad E_1E_3-4E_4,\quad
 E_1^2E_4+E_3^2-4E_2E_4,
\]
where \(E_j\) are the elementary symmetric functions of the four
\(w_i\). These identities follow by direct expansion. With (1),
\((E_1,E_2,E_3,E_4)=(10,30,4,1)\); since \(z\) is one paired sum,
\[
 z^3-30z^2+36z+4=0.                              \tag{2}
\]
If \(z\geq30\), the left side is
\(z^2(z-30)+36z+4>0\), contradicting (2). Therefore
\[
 H(\varepsilon)^2<z<30<36,\qquad H(\varepsilon)<6.
\]
On the other hand, its trace 10 implies
\(10\leq4H(\varepsilon)\), so \(H(\varepsilon)>1\);
in particular epsilon has infinite order.

##### 5. Complete generation and square classes

Dirichlet's theorem and the signature \((0,2)\) give free rank one.
Together with Section 3 this says
\(\mathcal O_F^\times=\{\,\pm\xi^n:n\in\mathbb Z\,\}\) for some
infinite-order unit \(\xi\). Write \(\varepsilon=\pm\xi^m\).
Its infinite order makes \(m\ne0\); replacing \(\xi\) by its inverse
allows \(m>0\).

If \(m\geq2\), absolute values in every embedding give
\[
 H(\xi)=H(\varepsilon)^{1/m}
 \leq H(\varepsilon)^{1/2}<\sqrt6.
\]
The unit \(\xi\) is nonrational, because a rational algebraic-integer
unit is necessarily \(\pm1\). This contradicts Section 3. Hence \(m=1\).
Every unit is consequently \(\pm\varepsilon^n\).

If two such expressions agree, a power of epsilon is \(\pm1\).
Taking houses, using \(H(\varepsilon)>1\), or raising that equality
to the second power shows that this power is zero. Thus both exponent
and sign are unique. The square subgroup is exactly
\(\{\varepsilon^{2n}:n\in\mathbb Z\}\), so representatives of the
four distinct unit square classes are
\[
 1,\quad -1,\quad \varepsilon,\quad -\varepsilon.
\]

Signs and inverses have not been discarded: the coefficient box
contains both signs of \(b,d\), the inverse has the same house, and
the sign in Dirichlet's decomposition remains explicit. There is no
missed threshold unit: a proper root of epsilon has the strict bound
\(H<\sqrt6\), while the integer box was derived with the larger
rational bound \(r<5/2\). House-one units were included.

##### 6. Controls, development record and handoff scope

The preflight falsifiers relevant here are a missing root of unity,
a proper root of epsilon, an unsupported box or discriminant filter,
and replacing epsilon by its square. The proof excludes the first two
and derives the box and square-index condition explicitly. The last
is a genuine control: epsilon squared is integral and has norm one,
but epsilon is its proper root, so unit status alone cannot certify
generation. No coefficient enumeration for arbitrary unbounded units
is asserted.

Supplementary development checks used the explicit command prefix
`timeout 120s .venv/bin/python -I -B -` with inline standard-library
Python and exact integers or fractions. The finite check reproduced
above returned exit code 0. A separate multiplication-matrix check
verified the inverse, characteristic polynomial and displayed power
traces. Its first invocation returned exit code 1 because I had
mistyped the expected fourth trace as 12 in an additional assertion;
the inverse and characteristic-polynomial assertions had passed.
The corrected assertion used -44 and returned exit code 0, output:

```text
UNIT_INVERSE: PASS
CHARPOLY_COEFFICIENTS [1, -10, 30, -4, 1]
POWER_TRACES [10, 40, 112, -44]
```

These are honest development observations, not sealed experiments or
a reliance on interface transcripts as final evidence. Root owns the
final captured runs and the separate finite checker. This file's
finite reference code specifies the checked integer calculation;
the package's final computational provenance and semantic review
remain separate obligations.

Mathematical verdict: GO for the stated unit-group and square-class
argument, using the C85 inputs, the stated standard theorems and the
exhaustively checked discriminant table. No additional mathematical
gap was found in that reduction. Evidence promotion, task/attempt
status, controller recording and package acceptance belong to root.
Only this new owned file was edited; old artifacts and shared state
were preserved.

### Independent finite check

#### T114 — independent finite discriminant check

Date: 2026-09-09. Independent author; no producer source or symbolic quartic
discriminant formula was read, imported or copied. Only Python's standard
library is used. This report concerns a bounded supporting calculation, not
the complete-unit theorem by itself.

##### Exact statement and result

For every integer triple

    -5 <= b <= 5,  -2 <= c <= 10,  -5 <= d <= 5,

let f(X)=X^4+bX^3+cX^2+dX+1. The complete box has
11*13*11=1573 elements. No member has positive discriminant of the form
3024*m^2 for an integer m.

There are exactly two members with positive discriminant divisible by 3024:

| b | c | d | Disc(f) | Disc(f)/3024 |
|---|---|---|---|---|
| -2 | 9 | -2 | 60480 | 20 |
| 2 | 9 | 2 | 60480 | 20 |

Both quotients are nonsquares: 4^2 < 20 < 5^2. The discriminant sign counts
are 915 positive, 18 zero and 640 negative, totaling 1573.

The genuine outside-box positive control

    X^4-10X^3+30X^2-4X+1

has discriminant 1333584=3024*441=3024*21^2. Both the determinant reference
and Bareiss implementation independently returned this value. Its coefficient
triple (-10,30,-4) is outside the stated box. Thus the square predicate and
discriminant computation do not reject every polynomial vacuously.

##### Independent method and completeness

The checker explicitly builds the 7 by 7 Sylvester matrix from three shifted
coefficient rows of f and four shifted coefficient rows of f'. For a monic
quartic, Disc(f)=(-1)^6 Res(f,f')=det(Sylvester(f,f')). Its critical computation
is fraction-free integer Bareiss elimination with row-pivot sign tracking;
every division is checked to have zero remainder. There is no CAS call or
precomputed expanded quartic discriminant formula.

A separate literal cofactor expansion is the small determinant reference.
The inclusive nested loops cover the three coordinate intervals directly;
the checker additionally verifies 1573 distinct triples and tests all eight
box corners. For each determinant D, positivity and divisibility are exact
integer tests. If D>0 and 3024 divides D, squareness is tested by
isqrt(D//3024)^2 == D//3024. The expected two-row conclusion is asserted only
after the entire independently computed table has been filtered.

The 654 passing controls comprise:

- all 81 two-by-two matrices with entries in {-1,0,1}, and all 512 three-by-three
  matrices with entries in {0,1}, compared with literal cofactor expansion;
- three additional empty, signed and pivot-swap matrix references;
- six known quartics, including X^4+1 (256), X^4-1 (-256), repeated-root
  examples (zero), roots {1,2,3,4} (144), and roots {-2,-1,1,2} (5184);
- 27 further quartic Sylvester comparisons with cofactor expansion;
- seven positive/index-square boundary controls and sixteen coefficient-box
  inclusion/exclusion controls;
- the genuine epsilon-polynomial discriminant/cofactor and index-square tests.

##### Source and development commands

Owned source: `independent_finite_check.py`.
SHA-256:

    f6ac166f22320f861ad07975afe914cd97902919222c855984a9033e2a98685a

Working directory:

    /home/piotr/Projekty/Beal/beal-codex-orchestrator

Interpreter: `/usr/bin/python3`, CPython 3.12.3; standard library only.
The explicit `-I -B` flags isolate Python startup and prevent bytecode writes.
Each invocation was bounded by a 120-second timeout, with TERM followed by
KILL after five seconds if required. Neither reached its timeout.

Reference-only development command:

```text
timeout --signal=TERM --kill-after=5s 120s /usr/bin/python3 -I -B artifacts/m2/t114-quartic-units-v1/independent_finite_check.py --self-test
```

Exit 0, empty stderr; stdout reported 654 passed controls, epsilon discriminant
1333584, quotient 441 and index 21. The child reported start
2026-09-09T06:30:10.317341+00:00, finish
2026-09-09T06:30:10.333171+00:00 and elapsed 15826971 ns.

Full finite development command:

```text
timeout --signal=TERM --kill-after=5s 120s /usr/bin/python3 -I -B artifacts/m2/t114-quartic-units-v1/independent_finite_check.py
```

Exit 0, empty stderr. Complete stdout, transcribed from this development run:

```json
{"algorithm":"explicit Sylvester 7x7 resultant; integer Bareiss with exact-division guards","execution":{"argv":["/usr/bin/python3","-I","-B","artifacts/m2/t114-quartic-units-v1/independent_finite_check.py"],"cwd":"/home/piotr/Projekty/Beal/beal-codex-orchestrator","elapsed_ns":62832784,"finished_utc":"2026-09-09T06:30:26.710859+00:00","python_implementation":"CPython","python_version":"3.12.3","started_utc":"2026-09-09T06:30:26.648025+00:00"},"finite_check":{"conclusion":"No polynomial in the fixed 1573-element box has positive discriminant 3024 times an integer square.","discriminant_sign_counts":{"negative":640,"positive":915,"zero":18},"limitation":"Finite support only; no unit-generation or global completeness inference without the separate proof.","positive_3024_times_square_rows":[],"positive_discriminants_divisible_by_3024":[[-2,9,-2,60480,20,false],[2,9,2,60480,20,false]],"quartics_checked":1573,"scope":{"b":[-5,5],"c":[-2,10],"constant_coefficient":1,"d":[-5,5],"endpoints_inclusive":true,"leading_coefficient":1}},"self_test":{"checks_passed":654,"epsilon_positive_control":{"coefficients":[1,-10,30,-4,1],"discriminant":1333584,"index":21,"inside_coefficient_scope":false,"quotient":441}},"status":"passed"}
```

`git diff --check -- artifacts/m2/t114-quartic-units-v1/independent_finite_check.py`
also exited 0. The final parent-owned combined runner will capture both
independently authored scripts from committed source with raw logs and status;
the terminal observations above are development observations, not that canonical
run. No separate log files were created after the parent selected the combined
runner. The parent binds the final source commit in its T114 package.

##### Status and limits

The bounded checker-author subtask and its development invocation succeeded.
The parent T114 task and P33 acceptance remain parent-controlled. This finite
calculation supports the separate E1 complete-unit proof only if that proof
correctly reduces its quantified statement to this exact coefficient box and
discriminant condition. It does not prove that reduction, unit generation,
the absence of units outside the box, or an E3 statement.

No unresolved checker failure was observed. The full development computation,
including reference controls, took approximately 0.063 seconds of child-reported
wall time. Timing is operational metadata, not a mathematical premise. No state,
producer, proof, installed library or earlier artifact was modified.

### Sources

#### T114 — complete quartic unit group: source record

Checked 2026-09-09. Source-side GO: the required standard statements
are available with the hypotheses below. This is a source audit, not
authorship or acceptance of the new torsion, generator or completeness
proof. Target E1 only; no rational-point premise H is discharged.

##### 1. Primary source and exact local input

J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author
course notes, 166 PDF pages:
<https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
Archive: `artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`.
SHA-256: `de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
Printed page p is one-based PDF page p+2. The live author URL was
opened and its streamed SHA-256 matches the unchanged archive. No new
PDF was saved. These standard statements are unconditional; no claim
about a newer edition or journal publication is made.

The accepted local lab input is C85/E1, not an external assertion that
the new unit group is known. Its precise source bytes are
`artifacts/m2/t113-quartic-class-number-v1/proof-and-certificate.md`,
SHA-256 `3e88ac4291c42ed22b850fe6b1529c8fbc2c50433e4dcf53bca3d3eb8980f3e5`.
Sections 1–3 give

    F=Q(a), g(a)=0, g(X)=X^4-2X^3+3 irreducible,
    O_F=Z[a], signature (0,2), Disc(O_F)=3024,
    F tensor_Q Q3 = Q3 times L, [L:Q3]=3, L a field.

The proof also establishes class number one, but class number one is
not a unit-generation theorem. T114 uses the stated field/order/local
structure as inputs; this record does not re-review C85 or use its
conclusion to infer a fundamental unit. The field has no positivity or
primitive-triple restriction: the target concerns every unit of O_F.

##### 2. Dirichlet, torsion and the exact logarithmic kernel

**Theorem 5.1, p.85**, with its full-rank proof in **Theorem 5.9,
pp.88–89**: for any number field K with r real embeddings and 2s
nonreal embeddings, U=O_K^* is finitely generated of rank r+s-1.
The p.85 discussion identifies its torsion subgroup with the finite
cyclic group mu(K) of all roots of unity in K. A fundamental system
u_1,...,u_(r+s-1) means that every unit has a unique expression
zeta*product u_i^n_i, with zeta in mu(K) and all n_i in Z.
This describes existence and meaning, not a certificate for a proposed
system. U is the unit group of the maximal order, not the group K^*.

The exact convention preceding **Proposition 5.8, p.87**, is to take
one embedding from each complex conjugate pair and set

    L(u)=(log|sigma_1(u)|,...,log|sigma_(r+s)(u)|),
    H={x : x_1+...+x_r+2*x_(r+1)+...+2*x_(r+s)=0}.

Proposition 5.8 says L(U) is a lattice in H and ker(L|_U)=mu(K).
Theorem 5.9 says this lattice is full. Complex coordinates in this
definition are unweighted; the weights 2 occur in H. The regulator
convention on p.94 instead weights the complex coordinates before
dropping one coordinate. These conventions must not be mixed.

**Proposition 5.5, p.87**, states finiteness of the algebraic integers
of bounded degree whose *every* complex conjugate has absolute value
less than a fixed integer bound. **Corollary 5.6, p.87**, says an
algebraic integer whose every conjugate has absolute value 1 is a
root of unity. Integrality is essential, as **Remark 5.7, p.87**,
explicitly warns. The kernel assertion is not an assertion that the
logarithmic kernel on all of K^* consists only of roots of unity.

Application to the C85 signature: U has rank 1; H is the line
x_1+x_2=0. A nonzero logarithm proves infinite order but not generation
of the full lattice. In particular, neither rank 1 plus one unit nor
nonsquareness of that unit alone certifies a fundamental generator.

##### 3. Integrality, norms, embeddings and discriminants

| Printed locator | Relevant statement and complete application conditions |
|---|---|
| Lemma 5.2, p.86 | For alpha in a number field K, alpha is a unit iff alpha belongs to O_K AND Norm_(K/Q)(alpha)=+1 or -1. Norm alone without integrality does not suffice. |
| Proposition 2.11, p.29 | A integrally closed with fraction field K, L/K finite: alpha in L is integral over A iff its monic minimal polynomial over K lies in A[X]. Thus an integral unit's minimal polynomial has integer coefficients. A monic integral annihilator also proves integrality directly by definition, p.25. |
| Norm/trace definitions, p.31; Corollary 2.20, p.32 | Norm and trace are the determinant and trace of multiplication. For a finite separable extension, they equal respectively the product and sum over every base-field embedding into a Galois overfield. Embeddings of a nonprimitive element may repeat its distinct conjugates. |
| Proposition 2.26, p.34 | For a finite separable extension and any field basis, its discriminant is the square of the embedding-matrix determinant and is nonzero. This supports inversion of the actual full embedding matrix, not a guessed coordinate bound. |
| Proposition 4.26, pp.79–80 | For any number field K and nonzero integral ideal a of O_K, the Minkowski image of a is a full lattice in R^r times C^s, with covolume 2^(-s)*N(a)*sqrt(abs(Disc(O_K))). Taking a=O_K is permitted. |
| Proposition 2.29, p.35; Remark 2.25, p.34 | O_K is free over Z of the field degree. For an integral full-rank order R contained in O_K, disc(R)=[O_K:R]^2*Disc(O_K). Applied to R=Z[u], this requires u to generate K; integrality alone does not give full rank. |
| Proposition 2.34, p.37 | In characteristic zero, if K=Q(u) and f is the monic minimal polynomial of degree d, then disc(1,u,...,u^(d-1))=product_(i<j)(u_i-u_j)^2=(-1)^(d(d-1)/2)*Norm(f'(u)). This is the power-order discriminant, not automatically the field discriminant. |

Elementary specialization: in a totally complex quartic, the four
embedding factors pair as conjugates, so for nonzero u

    Norm_(F/Q)(u)=|sigma_1(u)|^2*|sigma_2(u)|^2 > 0.

Consequently integral norm-1 elements are exactly the units here,
and a unit's two moduli are reciprocal. A finite certificate based on
minimal-polynomial coefficients must separately prove the degree of
the tested unit, its exact conjugate bounds and the resulting complete
integer coefficient range. Proposition 5.5 gives finiteness, not the
specific bounds or the completeness of an arbitrary search box.

##### 4. Scalar extension and the proposed no-quadratic/torsion route

The exact primary bridge is the unnumbered **Extension of scalars,
p.23**: if M is free over A with basis e_1,...,e_m and B is any
A-algebra, then B tensor_A M is free over B with basis 1 tensor e_i.
The tensor universal property, compatibility with direct sums and
basis rules are on **p.21**. **Theorem 1.18, p.24**, proved on p.23,
says that for a finite separable field extension E/k and any field
extension Omega/k, E tensor_k Omega is a product of finite separable
fields, obtained by factoring a primitive element's minimal polynomial
over Omega. No Galois or unramifiedness assumption is required.

The following are elementary applications, not separately numbered
Milne theorems or an accepted T114 lemma:

- A finite field tower has multiplicative degrees, by taking products
  of bases. Thus a hypothetical quadratic E contained in F makes F
  free of rank 2 over E. Tensor reassociation identifies F tensor_Q Q3
  with F tensor_E (E tensor_Q Q3), preserving that rank. These identities
  can be written explicitly from the tensor universal property.
- A unital homomorphism between fields is injective. Idempotents in a
  field are 0 and 1; in a finite product they are coordinatewise 0 or 1.
  Together with the preceding rank rule, these facts support the proposed
  comparison of summand dimensions with C85's 1+3 local decomposition.
  The actual contradiction excluding quadratic subfields remains a new
  proof obligation, not a theorem transferred from a source table.
- For a nonreal complex root of unity zeta, set t=zeta+zeta^(-1).
  Complex conjugation sends zeta to zeta^(-1), so t is real, and zeta
  satisfies X^2-t*X+1. As zeta is not in the real field Q(t), the degree
  [Q(zeta):Q(t)] is exactly 2. This elementary observation can combine
  with the field-degree tower and a proved absence of quadratic subfields.
  It does not assume F is Galois or has internal complex conjugation.

For reference, the optional general cyclotomic degree result is
**Theorem 6.4(a), p.99**: a primitive m-th root zeta has
[Q(zeta):Q]=phi(m). The containment consequence phi(m) divides [F:Q]
is explicitly noted on pp.85–86 and p.93. The selected real-part route
does not need this extra cyclotomic classification, a Q3 torsion theorem,
or a list of possible cyclotomic subfields.

##### 5. Completeness and acceptance boundary

The logarithmic lattice theorem and torsion identification leave one
genuine task: prove that the proposed epsilon generates U/mu(F), not
merely a finite-index subgroup. A proved exhaustive bounded argument
may do this, but its range, endpoints, signs, inverses and rejection
conditions are new mathematical content. No such certificate was run
or reviewed in this source task.

Once complete generation and mu(F) are established, the unit square
classes follow by reducing the free exponent modulo 2 and taking
mu(F)/mu(F)^2. In the conditional case mu(F)={+1,-1} and a fundamental
epsilon, representatives are 1,-1,epsilon,-epsilon. This is a group
theoretic consequence to justify, not a claim that either prerequisite
has already been proved here.

Milne's unnumbered regulator discussion, **p.94**, relates subgroup
index to a ratio of regulators; it requires the full unit regulator,
not just a decimal value attached to a candidate unit. The same page
describes a particular class-group/unit algorithm whose correctness
uses GRH. That is not a finding about every modern software routine.
No bnf output, algorithmic completeness, numerical regulator or GRH
hypothesis is imported as evidence by this record. No separate code
or computational data source was retrieved.

There is no missing standard-source bridge for the stated route.
Torsion, the no-quadratic lemma, generator identities, all finite
certificate bounds and full unit generation still require the new
proof and independent review. Only this assigned source record was
written; no prior package, operational state, controller or Git was
changed.

<a id="s115"></a>

## 115. Quartic norm kernel

Statements and finite conclusions

**C87.** For ANY root a of X^4-2X^3+3 let F=Q(a), and let S be ALL five primes of O_F above{2,3,7}. Set W={w in F^*: ord_P(w) is even for EVERY P outsideS}. Then V=W/F^{*2} has F2-dimension7/cardinality128 and its rational norm-square-class image is exactly the8 positive classes generatedby2,3,7. For EVERY w in W, N(w) is a nonzero rational square IFF w=d*v^2 for v in F^* and a UNIQUE d=(-1)^s*2^i*3^j*7^k with s,i,j,k in{0,1}; the kernel therefore has exactly16 distinct rational representative classes.

**C88.** For ANY root a of X^4-2X^3+3 put F=Q(a), rho=a^2 and h=X^4-4X^3+6X^2+9. For EVERY alpha,beta in Q with beta^2=h(alpha), write alpha=m/n with integers gcd(m,n)=1,n>0. Then w=m-n*rho is nonzero integral and (w) is the square of an integral ideal; N(w)=(n^2*beta)^2 with n^2*beta a nonzero integer. There is a UNIQUE d in{1,-1,2,-2} and v in F^* up to sign such that m-n*rho=d*v^2 and alpha-rho=(d/n)*v^2.

### Proof and certificate

#### T115 — exact norm kernel and all-point quartic class coverage

2026-09-09. Root working proof, E1 target. Standard bridges in sources.md.

##### Statements, conventions and prior inputs

For ANY root a of g=X^4-2X^3+3, set F=Q(a), O=O_F, rho=a^2,
h=X^4-4X^3+6X^2+9, epsilon=a^2+a+1. Let S be ALL nonzero prime
ideals of O above the rational primes {2,3,7}. For a prime P, ord_P
is the INTEGER exponent of P in the principal fractional ideal, so
ord_P(p)=e(P/p), not1 in general. Let

    W={w in F^* : ord_P(w) is even for EVERY P outside S},
    V=W/F^{*2},
    D={(-1)^s*2^i*3^j*7^k : s,i,j,k in{0,1}}.

D is the explicit16-element set {+/-1,+/-2,+/-3,+/-6,+/-7,+/-14,
+/-21,+/-42}. All roots, nonzero elements, signs and fractions are included.

(A) V is a7-dimensional F2 vector space (128 classes). Its norm map
to Q^*/Q^{*2} has image the8 positive classes generated by2,3,7.
For EVERY w in W, N(w) belongs to Q^{*2} IFF w=d*v^2 for some
v in F^* and a UNIQUE d in D. Thus the norm kernel has exactly16
classes, all represented by those rational numbers, each exactly once.

(B) For EVERY alpha,beta in Q satisfying beta^2=h(alpha), write
alpha=m/n with integers gcd(m,n)=1 and n>0. Then w=m-n*rho is a
nonzero integral element whose principal ideal is a SQUARE ideal,
N(w)=(n^2*beta)^2, n^2*beta is a nonzero INTEGER, and there is a
UNIQUE d in D0={1,-1,2,-2} with

    m-n*rho=d*v^2,  v in F^*;    alpha-rho=(d/n)*v^2.

For this d the two possible v differ by sign. No claim that each d
occurs on the curve, no converse point construction and no Selmer/H
or rational-point completeness assertion is included.

C85/E1 supplies O=Z[a], signature(0,2), class number1 (ALL fractional
ideals principal), h irreducible, [O:Z[rho]]=12,
Disc(h)=435456=2^8*3^5*7 and the exact prime ideals below.
C86/E1 supplies the COMPLETE units u=(-1)^s epsilon^n, uniquely.
Its consequence O^*/O^{*2} has basis[-1],[epsilon] is needed here;
rank one or a guessed unit alone would not suffice.

##### 1. All five S-primes and exact principal generators

Use C85 notation P2=(2,a-1), P30=(3,a), P32=(3,a-2), P7=(7,a-5).
Let Q7 be the other prime above7, of residue degree2. The complete
factorizations from C85 are

    (2)=P2^4,  (3)=P30^3*P32,  (7)=P7^2*Q7.

S={P2,P30,P32,P7,Q7}; these are distinct and exhaustive, not a sample.
Put b=1+a-a^3 and c=7/b^2. The following are PRINCIPAL-IDEAL equalities:

| P | generator pi_P | residue degree f | N(pi_P) |
|---|---|---:|---:|
| P2 | a-1 | 1 | 2 |
| P30 | a | 1 | 3 |
| P32 | a-2 | 1 | 3 |
| P7 | b | 1 | 7 |
| Q7 | c=7/b^2 | 2 | 49 |

The first four equalities and norms are C85. For the last,
(c)=(7)/(b)^2=Q7, so c is integral, notwithstanding its fractional
expression. Also N(c)=7^4/N(b)^2=49. Nonzero norms guarantee that
all displayed denominators are nonzero. No generator search or unverified
norm49 software suggestion is needed.

##### 2. Complete square-class basis, including fractional square removal

W is a multiplicative group containing F^{*2}. All valuations have
finite support. For w in W, let x_P in{0,1} be ord_P(w) modulo2 for
P in S. Unique factorization of fractional ideals gives

    (w)=product_(P in S) P^{x_P} * J^2,

where J is the fractional ideal whose exponents are half the remaining
even exponents. Negative exponents are permitted and retained. By C85,
J=(z) for z in F^*. Thus w/(z^2 product pi_P^{x_P}) has ideal O and
is a UNIT u in O^*. By C86 write u=(-1)^s epsilon^n, reduce n modulo2,
and absorb its even part into z^2. EVERY class in V is represented by

    (-1)^s epsilon^t (a-1)^x a^y (a-2)^z b^r c^q,
    (s,t,x,y,z,r,q) in F2^7.                         (1)

The reused letter z in (1) is only a bit, not the earlier square factor.
Conversely all such representatives have valuation0 outside S.

These seven coordinates are UNIQUE. Equality modulo F^{*2} first
forces agreement of the five prime parities, since each pi_P has
valuation1 at P and0 at every other prime. The residual equality is
between unit square classes. If v in F^* has v^2 in O^*, then
2 ord_P(v)=0 for every P, so (v)=O and v is itself a unit. Hence
O^*/O^{*2} injects into F^*/F^{*2}; C86 forces agreement of s,t too.
This proves the basis, dimension7 and cardinality128, without counting
an unverified finite list or assuming exactness merely from a rank formula.

Equivalently the parity map gives the proved exact sequence

    0 -> O^*/O^{*2} -> V -> F2^S -> 0.

Surjectivity on the right is witnessed by the five pi_P, and its
kernel is exactly the unit classes by the fractional square removal.

##### 3. Norm parity and an explicit rational kernel

For EVERY nonzero field element, principal-ideal compatibility and
multiplicativity of norms give

    v_p(N(w)) = sum_(P|p) f(P/p)*ord_P(w).           (2)

This extends from integral elements to fractions by clearing a rational
denominator. Because F is totally complex, N(w)>0. Outside237, (2)
is even for w in W. Thus its rational norm square class has only the
three positive prime coordinates2,3,7; there is no sign coordinate.
With columns ordered as in (1), the norm map is the explicit matrix

         s t x y z r q
    2 [ 0 0 1 0 0 0 0 ]
    3 [ 0 0 0 1 1 0 0 ]
    7 [ 0 0 0 0 0 1 0 ].

The x,y,r columns give the identity matrix, proving rank3 and full
image, not just an upper bound. The kernel equations are exactly
x=0, y=z, r=0, with s,t,y,q arbitrary. These are all16 bit choices.
The entries use residue degrees f=(1,1,1,1,2), NOT e=(4,3,1,2,1).

There are simple exact identities converting this kernel to rationals:

    epsilon=-2*((a-1)^(-2))^2,
    a(a-2)=-3*(a^(-1))^2,
    c=7*(b^(-1))^2.                                (3)

For the first, the polynomial certificate is

    2+(X^2+X+1)(X-1)^4 = g(X)*(X^2-X+1).

For the second, 3+X^3(X-2)=g(X). The third is the definition of c.
All equalities in (3) thus hold exactly in F with nonzero denominators.
The norm-zero representative from (1) becomes, modulo squares,

    (-1)^s epsilon^t [a(a-2)]^y c^q
       = (-1)^(s+t+y) 2^t 3^y 7^q.                (4)

The bit change (s,t,y,q) -> (s+t+y,t,y,q) is invertible over F2,
with inverse(s0,i,j,k) -> (s0+i+j,i,j,k). It proves BOTH coverage
and uniqueness of the16 rational representatives. In particular no
nontrivial ratio of two D elements becomes a square in F. We do not
need a separate no-quadratic-subfield theorem for this implication.
For the reverse direction of (A), N(d*v^2)=d^4*N(v)^2 is a nonzero
rational square, and valuations outside S are even. Statement(A) follows.

##### 4. All rational quartic points: normalize the denominator

Let alpha,beta be as in(B), and write alpha=m/n as specified.
C85 gives h(t)=t^2(t-2)^2+2t^2+9>0 for all real t, so beta is
nonzero. The element w=m-n*rho is integral and nonzero: otherwise
rho=m/n would contradict the irreducibility of h. The monic minimal
polynomial h gives

    N(w)=n^4 h(m/n)
        =m^4-4m^3 n+6m^2 n^2+9n^4
        =(n^2 beta)^2.                              (5)

The middle expression is a positive integer. A rational number with
integral square is an integer (reduce its numerator and denominator),
so k=n^2 beta belongs to Z minus{0}. Both signs of beta are retained.

Fix ANY rational prime p outside{2,3,7}. The finite-index inclusion
R=Z[rho] subset O has index12 prime to p. It induces R/pR=O/pO:
surjectivity follows by Bezout on p,12 since12 O subset R; injectivity
follows because multiplication by p is injective on the finite group
O/R, so R intersect pO=pR. Consequently

    O/pO is isomorphic to F_p[X]/(h mod p).

Disc(h) is not divisible by p, so h mod p is squarefree. Its distinct
irreducible factors identify ALL primes of O above p and their residue
degrees; this is not an application at a prime dividing the order index.

If p divides n, then gcd(m,n)=1 makes m nonzero modulo p. The image
of w at EVERY prime over p is the nonzero constant m; hence all its
valuations there are zero.

If p does not divide n, a prime over p can contain w only when its
irreducible residue factor divides the linear polynomial m-nX.
There is at most ONE such factor, namely X-(m/n mod p), and it has
degree1. If there is none all valuations are zero. If there is one,
call its prime P. All other primes over p have valuation0, and f(P/p)=1.
Equation(2) now gives ord_P(w)=v_p(N(w)), which is even by(5).

Thus EVERY prime outside S has even valuation, including denominator
primes, so w in W. We now handle S itself, rather than stop at16 classes.

##### 5. The remaining primes give the stronger FOUR-class point cover

At2, there is only P2 and its residue degree is1. Equation(2) gives
ord_P2(w)=v2(N(w)), even by(5). The ramification index4 is NOT the
norm weight.

At3, rho=a^2 reduces to0 at P30 and to1 at P32. If3 divides n,
coprimality makes w=m nonzero at both primes. Otherwise their images
of w are m and m-n respectively, modulo3; these cannot both vanish
since n is nonzero. Thus at most one of P30,P32 divides w. Both
have residue degree1, so the even sum v3(N(w)) forces that sole
possible positive valuation to be even. The other is zero.

At7, C85 gives O/Q7=F7[a_bar] with irreducible relation
a_bar^2+a_bar+6=0. Hence rho_bar=a_bar^2=1-a_bar is NOT in F7:
otherwise a_bar would belong to F7, contradicting residue degree2.
If7 divides n, m is nonzero modulo7 and w cannot vanish at Q7.
If7 does not divide n, vanishing would force rho_bar=m/n in F7,
again impossible. Therefore ord_Q7(w)=0 in all cases. Equation(2)
then reads v7(N(w))=ord_P7(w)+2*0, so ord_P7(w) is even.

Every prime ideal now has even exponent in(w); because w is integral,
(w) is the square of an INTEGRAL ideal. This conclusion is stronger
than merely belonging to W; no unexamined bad prime remains.

Apply(A) to obtain the unique d=(-1)^s2^i3^j7^k in D and w=d*v^2.
Its P30 parity is j: ord_P30(3)=3 is odd, whereas2 and7 are units
there. Its Q7 parity is k: ord_Q7(7)=1, and2,3 are units there.
Since both valuations of w are even, j=k=0. Consequently d is in
D0={1,-1,2,-2}. Uniqueness in D gives uniqueness in D0. Division
by n gives alpha-rho=(d/n)v^2. If two v work for the same d, their
ratio squares to1, so they differ by sign in characteristic0.
This proves(B) for ALL rational points. It does not say all four
representatives are realized by rational points.

##### 6. Meaning and limits

Statement(A) classifies an entire group of field square classes;
statement(B) is a proved necessary FOUR-class cover of the actual quartic.
It is not the full algebra Q*Q*F quotient used by the source two-cover
descent. In particular (B) does not say alpha-rho has support only237:
the factor1/n matters. It does not say the four d are all realized, or
that any of the three displayed source alternatives is exhaustive.
The second equation alpha(alpha-4)=-35 gamma^2 of H has not been
used. Local solubility, intersection with that equation, MW bases,
Chabauty and H remain separate obligations. One working proof with
independent semantic review supports E1, not a universal E2/E3 claim.

### Norm kernel check

#### T115 — complete norm-square kernel

2026-09-09. Algebra scout's bounded companion proof. Target E1,
subject to root's package acceptance and independent semantic review;
no whole-proof E3 independence claim. Only this new owned file is
written. C85/C86 and the proposed statement were shared inputs.
The main proof's curve application was not reviewed here.

##### 1. Exact statement and inputs

Let \(F=\mathbb Q(a)\), where \(a^4-2a^3+3=0\). The accepted C85
inputs are: degree four, signature \((0,2)\), maximal order
\(\mathcal O=\mathbb Z[a]\), class number one, and the complete
prime decompositions
\[
 (2)=P_2^4,\qquad (3)=P_{30}^3P_{32},\qquad
 (7)=P_7^2Q_7.
\]
Their residue degrees, in that order, are \(1,1,1,1,2\).
Also \(F\otimes\mathbb Q_3=\mathbb Q_3\times L\) with \(L\) a
degree-three field. The accepted C86 input is
\[
 U=\mathcal O^\times=\{\,(-1)^t\varepsilon^n:
 t\in\{0,1\},\ n\in\mathbb Z\,\},\qquad
 \varepsilon=a^2+a+1,
\]
uniquely, with
\(\varepsilon^{-1}=a^3-3a^2+2a+1\).
In particular \(U/U^2\) has dimension two over \(\mathbb F_2\).

Put \(S=\{P_2,P_{30},P_{32},P_7,Q_7\}\), including BOTH primes over
3 and BOTH primes over 7. For every \(w\in F^\times\) satisfying
\(\operatorname{ord}_P(w)\in2\mathbb Z\) for all \(P\notin S\), we prove
\[
 N_{F/\mathbb Q}(w)\in\mathbb Q^{\times2}
 \quad\Longleftrightarrow\quad
 w=dv^2\quad\text{for some }v\in F^\times,
                                                        \tag{1}
\]
where \(d\) is a UNIQUE member of
\[
 D=\{\,(-1)^{e_0}2^{e_2}3^{e_3}7^{e_7}:
              e_0,e_2,e_3,e_7\in\{0,1\}\,\}.
\]
Negative valuations and both signs of \(w\) are allowed.
The norm is never zero. No assertion that all sixteen classes occur
on the rational quartic, or that a rational-point search is complete,
is part of this subtask.

The general mathematical dependencies are unique factorization of
nonzero fractional ideals in the maximal order, the ideal/element norm
identity with residue degree, elementary scalar extension and the field
degree tower. Their source audit belongs to the separate `sources.md`.
All square-removal, exactness, ranks and uniqueness arguments are
provided below; they are not inferred from class number one alone.

##### 2. The square-removal exact sequence

Define the multiplicative group and its exponent-two quotient
\[
 W_S=\{w\in F^\times:\operatorname{ord}_P(w)\equiv0\pmod2
                                  \text{ for all }P\notin S\},
 \qquad V_S=W_S/F^{\times2}.
\]
Squares lie in \(W_S\), so this is a well-defined \(\mathbb F_2\)-vector
space. The parity map is
\[
 \lambda:V_S\longrightarrow\mathbb F_2^S,\qquad
 [w]\longmapsto(\operatorname{ord}_P(w)\bmod2)_{P\in S}.
\]
Its value is unchanged on multiplying \(w\) by a square.

The natural map \(U/U^2\to V_S\) is INJECTIVE: if a unit \(u=x^2\)
for some \(x\in F^\times\), then
\(0=\operatorname{ord}_P(u)=2\operatorname{ord}_P(x)\) for every
prime ideal \(P\). Thus \((x)=\mathcal O\), which means both \(x\)
and \(x^{-1}\) belong to \(\mathcal O\); hence \(x\in U\).
No new unit square is created by allowing square roots in \(F^\times\).

If \(\lambda([w])=0\), all prime-ideal exponents in \((w)\) are even,
including outside \(S\). Fractional ideal factorization gives
\[
 (w)=J^2,\qquad
 J=\prod_P P^{\operatorname{ord}_P(w)/2}.
\]
This is a finite product, possibly with negative exponents. Class
number one makes \(J=(t)\) for some \(t\in F^\times\), and then
\((w/t^2)=\mathcal O\), so \(w/t^2\in U\). This proves that
\(\ker\lambda\) is exactly the image of \(U/U^2\).

Each prime in \(S\) is principal by C85. Choosing
\((\pi_P)=P\), the class \([\pi_P]\) has precisely the \(P\)-th
standard parity vector. Thus \(\lambda\) is SURJECTIVE.
We have proved the full exact sequence
\[
 0\longrightarrow U/U^2\longrightarrow V_S
   \xrightarrow{\lambda}\mathbb F_2^5\longrightarrow0.       \tag{2}
\]
In particular \(\dim V_S=2+5=7\).

More explicitly, every \([w]\) has a unique expression
\[
 [w]=[-1]^{t}[\varepsilon]^{k}
       \prod_{P\in S}[\pi_P]^{x_P},\qquad t,k,x_P\in\{0,1\}.
                                                               \tag{3}
\]
Existence follows by matching parity and then removing a fractional
ideal square. Uniqueness first follows for all \(x_P\) from parity,
then for \(t,k\) from the proved unit injection and C86.

##### 3. Prime generators and the complete norm map

We may choose the following five generators:

| Prime | Generator | Residue degree | Element norm |
|---|---|---:|---:|
| \(P_2\) | \(\pi_2=a-1\) | 1 | 2 |
| \(P_{30}\) | \(\pi_{30}=a\) | 1 | 3 |
| \(P_{32}\) | \(\pi_{32}=a-2\) | 1 | 3 |
| \(P_7\) | \(\pi_7=1+a-a^3\) | 1 | 7 |
| \(Q_7\) | \(\pi_Q=7/\pi_7^2\) | 2 | 49 |

The first four ideal and norm equalities are C85's witnesses.
For the last, \((7)=P_7^2Q_7\) and \((\pi_7)=P_7\) give
\((7/\pi_7^2)=Q_7\), hence this generator is integral despite its
fractional expression. Its norm is \(7^4/7^2=49\).
No omitted generator or new search is needed.

For every \(w\in F^\times\), fractional ideal norms give
\[
 v_p\!\left(\left|N_{F/\mathbb Q}(w)\right|\right)
       =\sum_{P\mid p} f(P/p)\operatorname{ord}_P(w).       \tag{4}
\]
These are the RESIDUE degrees \(f\), not ramification indices \(e\).
Since the signature is \((0,2)\), the norm is the product of two
positive complex absolute-value squares, hence is positive.
In particular every unit has norm \(+1\).

For \(w\in W_S\), formula (4) has even right side for \(p\notin\{2,3,7\}\).
The induced norm map on square classes therefore lands in
\[
 B=\langle[2],[3],[7]\rangle
       \ \subset\ \mathbb Q^\times/\mathbb Q^{\times2},
 \qquad \dim_{\mathbb F_2}B=3.
\]
There is no rational sign coordinate in this image. Multiplying \(w\)
by a square multiplies its norm by a rational square, so the map is
well-defined on \(V_S\).

In the ordered basis
\[
 [-1],\ [\varepsilon],\ [\pi_2],\ [\pi_{30}],\
 [\pi_{32}],\ [\pi_7],\ [\pi_Q]
\]
of (3), and the ordered rational norm basis \([2],[3],[7]\), its matrix is
\[
 M_N=
 \begin{pmatrix}
 0&0&1&0&0&0&0\\
 0&0&0&1&1&0&0\\
 0&0&0&0&0&1&0
 \end{pmatrix}.                                         \tag{5}
\]
Columns 3, 4 and 6 form the identity matrix. Thus the norm map is
surjective onto \(B\), has rank three, and its kernel has dimension
\(7-3=4\). Equivalently, its complete kernel constraints are
\[
 x_2=0,\qquad x_{30}=x_{32},\qquad x_7=0;
\]
\(t,k,x_{30},x_Q\) are all free. This exhibits the rank and kernel
without a software-rank assumption.

##### 4. Why the rational sixteen are distinct

For completeness, the no-quadratic-subfield fact follows directly
from C85's local \(1+3\) decomposition. If a quadratic \(E\) lay in
\(F\), then \(F\otimes\mathbb Q_3\) would be a free rank-two module
over \(E\otimes\mathbb Q_3\).

If \(E\otimes\mathbb Q_3\) is a quadratic field, composition with
the projection \(F\otimes\mathbb Q_3\to\mathbb Q_3\) is a unital
\(\mathbb Q_3\)-algebra homomorphism from that field to \(\mathbb Q_3\).
It is injective, contradicting their dimensions.
If \(E\otimes\mathbb Q_3=\mathbb Q_3\times\mathbb Q_3\), its two
idempotents each cut out a two-dimensional summand of the free
rank-two module. But idempotents in \(\mathbb Q_3\times L\) have
summand dimensions only \(0,1,3,4\), never two. Both cases are impossible.

It follows that
\[
 \mathbb Q^\times/\mathbb Q^{\times2}
   \longrightarrow F^\times/F^{\times2}                  \tag{6}
\]
is injective. Indeed, a rational nonsquare \(q\) which became
\(x^2\) in \(F\) would give the quadratic subfield \(\mathbb Q(x)\).
In \(\mathbb Q^\times/\mathbb Q^{\times2}\), the four classes
\([-1],[2],[3],[7]\) are independent: prime valuations force the
three prime exponents even, and positivity of a rational square
forces the sign exponent even.

Each of these rational elements has zero valuations outside \(S\);
each has norm equal to its fourth power, a rational square.
Thus their four-dimensional image is contained in the kernel of (5).
That kernel also has dimension four. Equality follows, proving
existence of all representatives required in (1).

##### 5. Explicit conversion, converse and uniqueness

One can also see the rational representatives constructively.
The defining polynomial and the exact epsilon inverse imply
\[
 \begin{aligned}
 (a-1)^4
   &=-2(a^3-3a^2+2a+1)=-2\varepsilon^{-1},\\
 \varepsilon&=-2\big((a-1)^{-2}\big)^2,\\
 a(a-2)&=-3(a^{-1})^2,\\
 \pi_Q&=7(\pi_7^{-1})^2.
 \end{aligned}                                          \tag{7}
\]
For the third identity use \(a^3(a-2)=-3\). All denominators are
nonzero because their displayed norms are nonzero.

Applying the kernel constraints to (3), every norm-square class is
\[
 [-1]^t[\varepsilon]^k[a(a-2)]^x[\pi_Q]^z
  =[(-1)^{t+k+x}2^k3^x7^z].
\]
This also gives the rational sixteen directly, with the sign exponent
read modulo two. All discarded factors are explicitly squares or
the ideal square already removed in Section 2.

Conversely, for any \(d\in D\) and \(v\in F^\times\),
\[
 N(dv^2)=d^4N(v)^2=(d^2N(v))^2\in\mathbb Q^{\times2}.
\]
Moreover \(dv^2\) has even valuations outside \(S\). Thus the converse
in (1) holds, including negative \(d\) and nonintegral \(v\).

If \(dv^2=d'v'^2\) with \(d,d'\in D\), then \(d/d'\) is a square
in \(F\). Injection (6) makes it a square in \(\mathbb Q\), and the
independence of the four rational classes forces \(d=d'\).
It is \(d\) that is unique; for a fixed \(d,w\), the two choices of
the square root \(v\) differ by sign. No uniqueness of \(v\) is claimed.

##### 6. Falsifiers, checks and scope of handoff

The stated preflight falsifiers were checked in the proof:

- Wrong norm weights: \((a-1)=P_2\) has norm 2. Using \(e(P_2/2)=4\)
  modulo two would falsely put its class in the square-norm kernel.
  Formula (4) correctly uses \(f(P_2/2)=1\).
- A norm-3 nonsquare example is \(a\): it lies in \(W_S\) but
  \(N(a)=3\notin\mathbb Q^{\times2}\), so it cannot have the form
  \(dv^2\). The norm matrix rejects it.
- Dropping \(Q_7\) would discard a real kernel direction:
  \(\pi_Q\) has norm 49 and equals \(7\) times a square. Its residue
  degree two, not its ramification index one, kills its norm parity.
- The identity \(a(a-2)=-3/a^2\) checks both primes over 3 together,
  a negative rational representative, and a fractional square root.
  Likewise inversion preserves every square class and the proof
  permitted negative ideal exponents throughout.
- A rational nonsquare becoming a square would destroy uniqueness;
  Section 4 rules it out for this field, rather than assuming it.

No numerical experiment or new computational framework was needed:
the exact matrix, its identity minor, all kernel equations and the
algebraic identities are printed above. No finite-to-infinite inference
is used; fractional ideal factorization and the exact sequence cover
every \(w\) in the quantified domain.

Mathematical verdict: GO for the precise norm-kernel theorem (1),
using C85, C86 and the stated standard ideal-theoretic facts.
No algebraic gap was found. The rational-quartic support argument,
normalization by denominators, source audit and final semantic review
remain the other authors' responsibilities; this file does not certify
them. State, attempt status, evidence promotion, Git and package binding
remain root's responsibility. Old artifacts and shared state were not
modified.

### Sources

#### T115 — norm-square classes and good primes: source record

Checked 2026-09-09. Source-side GO for the standard bridges below.
This record is not authorship or acceptance of T115's norm-kernel
theorem, its exact sequence, the 16-class cover, or its application
to rational points. Target E1; no H or Selmer-completeness claim.

##### 1. Primary version and fixed-field inputs

J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author
course notes, 166 PDF pages:
<https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
Archive: `artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`.
SHA-256: `de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
Printed page p is one-based PDF page p+2. The live author URL was
opened for T115 and its streamed SHA-256 matches the unchanged archive.
No new PDF was saved. These standard statements are unconditional;
no newer-edition or journal-status claim is made.

Prior accepted lab inputs, not external source assertions:

- C85/E1: `artifacts/m2/t113-quartic-class-number-v1/proof-and-certificate.md`,
  SHA-256 `3e88ac4291c42ed22b850fe6b1529c8fbc2c50433e4dcf53bca3d3eb8980f3e5`.
  Sections 1–3 identify F=Q(a)=Q(rho), rho=a^2,
  g(X)=X^4-2X^3+3, h(X)=X^4-4X^3+6X^2+9, O_F=Z[a],
  signature (0,2), Disc(O_F)=3024, [O_F:Z[rho]]=12 and
  Disc(h)=435456=12^2*3024. Sections 4–5 prove complete small-prime
  profiles and ordinary class number one for all fractional ideals.
- C86/E1: `artifacts/m2/t114-quartic-units-v1/proof-and-certificate.md`,
  SHA-256 `986c7e9dca38295d276b7662d723685ea37291575365ef14293653fd4756e866`.
  Its statement gives every unit uniquely as sign times epsilon^n,
  epsilon=a^2+a+1, n in Z, and four unit-square classes. Section 1
  proves that F has no quadratic subfield using C85's local 1+3
  decomposition. That no-quadratic conclusion must not be attributed
  to C85's class-number assertion alone.

Their canonical indices are respectively
`artifacts/m2/t113-quartic-class-number-v1/verification.md`, SHA-256
`7a138f2ed7c10c2a3aa6b1971494aff8e039442c7e2964593e3e09c703dddf3d`, and
`artifacts/m2/t114-quartic-units-v1/verification.md`, SHA-256
`0f9fbe2664134d7e7864362f7e2547fb56e3cdad0cfa79c059ae73c5cf409c27`.
This source task reads their scope; it does not re-run or re-review
the closed proofs or promote their evidence level.

##### 2. Fractional ideals, valuations and norms

| Milne printed locator | Relevant statement and hypotheses |
|---|---|
| Theorem 3.29, p.57 | A Dedekind domain A with fraction field K, and B its integral closure in a finite separable extension L/K: B is Dedekind. In particular, a number-field maximal order is Dedekind. |
| Fractional-ideal definitions, pp.52–53; Theorem 3.20, p.53 | For a Dedekind domain A, nonzero fractional ideals form the free abelian group on the nonzero prime ideals. Each has a unique finite product factorization with INTEGER exponents, possibly negative. Principal fractional ideals are alpha*A for alpha in Frac(A)^*. |
| Class-group definition, p.54 | Cl(A) is the quotient of the fractional-ideal group by its subgroup of principal fractional ideals. Thus class number one makes every nonzero fractional ideal principal, not merely integral ideals in a bounded range. |
| Example 3.26(c), p.56 | The exponent of P in the principal fractional ideal (alpha), for alpha in Frac(A)^*, is the normalized integer-valued discrete valuation ord_P(alpha). |
| Equation (13), p.66 | For a Dedekind domain A, its integral closure B in a finite extension, and P above p with ramification index e, the integer-normalized valuations satisfy ord_P restricted to Frac(A) equals e*ord_p. This is the denominator-scaling formula, not the norm-valuation weight. |
| Norm definition and diagram (14), p.68 | For A Dedekind and B its integral closure in a finite separable L/K, the ideal norm is a group homomorphism Id(B)->Id(A), defined by N(P)=p^f for p=P intersect A and f=[B/P:A/p]. This already has fractional ideals as its domain. |
| Proposition 4.1(c), p.69 | For nonzero beta in B, N(beta*B)=Norm_(L/K)(beta)*A. Part (c) has no Galois hypothesis. The statement is written for integral beta; its extension to all L^* is described below. |
| Proposition 4.2, pp.69–70 | For nonzero integral ideals of O_K, numeric norm is the positive index [O_K:a] and is multiplicative. For nonzero fractional ideals b contained in a, [a:b]=N(a^(-1)*b). |
| Corollary 2.20 and Aside 2.22, p.32 | In a finite separable field extension, field norm is the product over all base embeddings. For K=Q(rho) this evaluates Norm(m-n*rho) as the product of m-n*rho_i over all roots of the monic minimal polynomial h. |

The following extensions of these statements are elementary applications,
not new numbered source theorems. For alpha in L^*, choose nonzero
d in A with d*alpha in B and divide the two principal-ideal identities
for d*alpha and d. This gives principal-norm compatibility on L^*.
For a number field, extend numeric ideal norm to the fractional-ideal
group multiplicatively; it takes values in positive rational numbers.
Consequently, for alpha in K^* and every rational prime p,

    N((alpha))=abs(Norm_(K/Q)(alpha)),
    v_p(Norm_(K/Q)(alpha))
      = sum_(P above p) f(P/p)*ord_P(alpha).

Negative exponents are allowed. The multiplier is the residue degree
f, NOT the ramification index e. An even sum need not force its
individual summands even. By the conjugate-product norm formula,
signature (0,2) gives positive norm for every nonzero element of F;
the rational sign condition is therefore automatic here, but not for
an arbitrary number field.

##### 3. S-units and removal of ideal squares

Milne's unnumbered definitions immediately before **Theorem 5.11,
p.90**, use a finite set S of nonzero prime ideals of a number field K:

    O_K(S)={alpha in K : ord_P(alpha)>=0 for every P not in S},
    U(S)=O_K(S)^*={alpha in K^* : ord_P(alpha)=0 for every P not in S}.

Theorem 5.11 gives rank r+s+#S-1 and torsion mu(K); its proof uses
the valuation map U(S)->Z^S, whose kernel is O_K^*. The theorem gives
a rank, not a particular square-class basis or norm kernel. For T115,
S comprises ALL field primes above the rational primes 2,3,7, not just
one prime per rational prime. In particular, the second prime over 3
and the residue-degree-2 prime over 7 must not be omitted.

Elementary application of Theorem 3.20 and class number one: if
ord_P(w) is even outside S, the finite product

    a=product_(P not in S) P^(ord_P(w)/2)

is a fractional ideal. Write a=(v) using class number one. Then
w/v^2 is an S-unit. The generator v may be fractional. If an S-unit
is a square in F^*, its square root has valuation zero outside S and
is itself an S-unit. Similarly, a square root in F of a global unit
has zero valuation at every finite prime and is a global unit.
These deductions justify the square-removal and injection steps;
surjectivity of any parity map, its kernel, a chosen basis and the
specific rational norm-kernel representatives still require T115's
explicit algebra argument. They are not inferred from the rank alone.

##### 4. The rho-order at good primes

**Theorem 3.41, pp.62–63**, assumes A Dedekind, K=Frac(A), L/K
finite separable, B the integral closure, and B=A[theta]. The monic
minimal polynomial modulo a nonzero prime p, factored as product
g_i^e_i with distinct monic irreducible g_i, gives the complete prime
factorization pB=product (p,g_i(theta))^e_i and residue degrees deg(g_i).
**Remark 3.43, p.63**, weakens monogenic maximality at a particular
prime: the power-basis discriminant divided by the maximal-order
discriminant must be prime to p. By **Remark 2.25, p.34**, over Z
this is exactly p not dividing the power-order index.

For R=Z[rho] contained in O_F with index I=12, the natural map
R/pR -> O_F/pO_F is an isomorphism when p does not divide I.
This useful quotient form is an elementary finite-index consequence:
I*O_F is contained in R; choose integers c,d with cI+dp=1.
Surjectivity follows by replacing b in O_F modulo p by cIb in R.
If r=pb lies in R, then b=cIb+dr also lies in R, giving injectivity.
As h is monic minimal, R/pR=F_p[X]/(h mod p), with X mapping to rho.
This does NOT assert R=O_F, which C85 explicitly disproves.

For squarefreeness, **Lemma 3.36, p.60**, says trace discriminants
of a finite free algebra commute with reduction. **Lemma 3.38,
p.61**, says a finite-dimensional commutative algebra over a PERFECT
field is reduced iff its trace discriminant is nonzero. Finite fields
are perfect, as the preceding paragraph notes. Apply these to R and
F_p[X]/(h mod p): if p does not divide Disc(h), that quotient is
reduced, equivalently h mod p has no repeated irreducible factor.
The equivalence also follows directly from polynomial factorization
and CRT (**Theorem 1.14, p.20**).

C85's Disc(h)=435456 has prime support exactly {2,3,7}; hence
p outside {2,3,7} meets both the index and discriminant conditions.
No conclusion about reduction at an index prime 2 or 3, or the
discriminant prime 7, is licensed by this good-prime argument.

##### 5. Application to m-n*rho: precise scope and cautions

Here m,n are coprime integers with n>0. The good-prime deduction
below is an elementary application, not a separately numbered source
theorem. Fix a rational prime p outside {2,3,7} and w=m-n*rho.

- If p divides n, then p does not divide m. In every residue field
  O_F/P for P above p, w reduces to the nonzero scalar m. Thus no
  such P divides (w).
- If p does not divide n, the residue factor attached to any P
  dividing (w) must divide the linear polynomial m-nX. It must
  therefore be X-m/n in F_p[X], and has residue degree 1. There is
  AT MOST one such P; there is exactly one only when h(m/n)=0
  modulo p, equivalently when p divides the nonzero integral norm.
  Existence for every p not dividing n is not asserted.

With that uniqueness established, the norm-valuation formula transfers
even v_p(Norm(w)) to the sole possible ord_P(w); other primes above p
have valuation zero. Merely knowing the norm is square, without this
unique residue-degree-1 contribution, would not suffice.

For rational alpha,beta with beta^2=h(alpha), normalize alpha=m/n
as above FIRST. The conjugate-product formula gives

    Norm(m-n*rho)=n^4*h(m/n)=(n^2*beta)^2.

Nonvanishing and this identity must be checked in the new proof;
C85 supplies irreducibility of h and its positive real expression.
The original alpha-rho has the extra denominator n: its valuations
need not be even outside S. In general
ord_P(alpha-rho)=ord_P(m-n*rho)-e(P/p)*v_p(n).
Keeping the final rational factor 1/n is therefore essential; the
good-prime argument concerns the integral numerator w.

No access or standard-theorem gap was found. The complete norm-kernel
calculation, independence of its rational classes, unique coverage and
application to every rational point remain T115 proof/review obligations.
No finite point search, bnf/Selmer computation, source classification,
positivity/primitive Fermat assumption, or H is imported. Only this
assigned source record was written; no closed package, operational
state, controller or Git was changed.

<a id="s116"></a>

## 116. Joint curve cover

Statements and finite conclusions

**C89.** For ANY root a of g=X^4-2X^3+3, put F=Q(a), rho=a^2 and h=X^4-4X^3+6X^2+9. For EVERY alpha,beta,gamma in Q with beta^2=h(alpha) and alpha(alpha-4)=-35gamma^2, either alpha=0,beta=plus/minus3,gamma=0, or 0<alpha<4. In the latter case write alpha=m/n reduced with n>0 and k=4n-m: m,k>0, gcd(m,k)|4, n*gamma is a nonzero integer, 7 does not divide k, and the unique positive squarefree decompositions m=e*A^2,k=f*B^2 with A,B positive integers have only (e,f)=(35,1) or (7,5). The unique C88 representative m-n*rho=d*v^2 with d in{1,-1,2,-2},v in F*, is respectively d=-1 or d=1. For ALL joint points including alpha=0, there exist t=alpha-4 in Q*,u=gamma/t in Q,c in F* with alpha=-35t*u^2,alpha-4=t, and alpha-rho=t*c^2 or -5t*c^2. Consequently (alpha-rho)/(alpha-4) is a square or -5 times a square in F. With q=h/(X-rho), every joint point gives an affine F-point with rational X=alpha on Y^2=-35Xq(X) or Y^2=7Xq(X); at zero take(0,0), otherwise the corresponding ordinates are alpha*beta/(gamma*c) and alpha*beta/(5gamma*c). These are necessary coverage and exact lifts, not realization of both cases or point completeness.

### Proof and certificate

#### T116 — actual joint-curve coverage and exact point lifts

2026-09-09. Root working proof. E1 target, not H or a rational-point census.

##### 0. Exact statements and accepted inputs

Let a be ANY root of g=X^4-2X^3+3, F=Q(a), O=O_F, rho=a²,
and h=X^4-4X^3+6X²+9. Fix EVERY triple alpha,beta,gamma in Q with

    beta²=h(alpha),       alpha(alpha-4)=-35 gamma².       (J)

C85/E1 gives O=Z[a], irreducibility of h, [O:Z[rho]]=12 and
the local primes used below. C88/E1 gives, for the UNIQUE reduced
alpha=m/n with gcd(m,n)=1 and n>0, a UNIQUE d in{1,-1,2,-2}
and v in F*, unique up to sign, such that

    w=m-n*rho=d v²,  N(w)=(n² beta)²,  n² beta in Z\{0}. (K)

We prove the following necessary statements for ALL triples(J):

1. Either alpha=0, beta=+/-3,gamma=0, or 0<alpha<4. In the
   latter case k=4n-m>0, n gamma is a nonzero integer, 7 does not
   divide k, and there are UNIQUE positive squarefree e,f and positive
   integers A,B with m=e A²,k=f B². An intermediate necessary table is

       (35,1,-1), (70,2,-2), (7,5,1), (14,10,2).          (T)

   The even rows are in fact impossible by Section2a. Thus the only
   remaining possibilities are (e,f,d)=(35,1,-1) or(7,5,1).
   This is a necessary list, not an assertion each remaining row occurs.
2. For EVERY triple(J), including alpha=0, there exist t in Q*,
   u in Q and c in F* with

       alpha=-35t u²,  alpha-4=t,
       alpha-rho=t c² OR alpha-rho=-5t c².                (C)

   In particular (alpha-rho)/(alpha-4) is a square or -5 times a
   square in F. We take t=alpha-4, u=gamma/t explicitly.
3. Define q(X)=h(X)/(X-rho) in F[X], explicitly

       q=X³+(rho-4)X²+(rho²-4rho+6)X
                    +(rho³-4rho²+6rho).

   Every triple(J) gives an affine F-point with X=alpha on at least
   one of the two models

       E1: Y²=-35 X q(X),        E3: Y²=7 X q(X).         (E)

   At alpha=0 take (X,Y)=(0,0). At other points the exact Y coordinates
   are given in Section6. This does not assert that every rational-X
   point of(E) comes from(J), or classify those points.

No source Selmer output, H, MW basis, Chabauty, or GRH is an assumption.
The source labels E1/E3 name curves, NOT evidence levels.

##### 1. Endpoints, signs, integrality and squarefree parameters

The real equation alpha(alpha-4)=-35 gamma²<=0 puts alpha in[0,4].
If alpha=0, (J) gives gamma=0 and beta=+/-3. Alpha=4 is impossible:
beta²=h(4)=105, whose7-valuation1 excludes a rational square.
Away alpha=0 we therefore have 0<alpha<4 and gamma!=0. Hence
m>0,k=4n-m>0, and

    m k=35(n gamma)²,     gcd(m,k)=gcd(m,4n)=gcd(m,4)|4.  (1)

Here gcd(m,n)=1 is essential. If n gamma=r/s in lowest terms,
s>0, then s² divides35r² by(1), so s² divides35. Squarefreeness
of35 forces s=1. Thus n gamma is a nonzero integer, of either sign.

Unique prime factorization of positive integers writes m=e A² and
k=f B² uniquely with e,f squarefree and A,B positive integers.
No odd prime divides both m and k. For every odd p outside{5,7},
v_p(m)+v_p(k) is even by(1), so each summand is even. At5 and7
the sum is odd and only one summand is nonzero, so precisely one
of e,f contains that prime. At2 the sum is even, so e and f have
the SAME2-bit. Consequently before the next exclusion there are
exactly eight possible pairs: for epsilon in{0,1}, assign each of
5 and7 to exactly one of e,f and multiply both by2^epsilon.
This is a parity proof for unbounded parameters, not a finite search.

##### 2. Exclusion of 7 dividing k

Suppose 7|k. Since m=4n-k and gcd(m,n)=1, we must have7∤n.
Write m=4n+7r with r an integer. The exact homogeneous identity is

    n^4 h(m/n)=105n^4+784n³r+2646n²r²+4116nr³+2401r^4.

All coefficients after105 are divisible by49. Thus N(w) is congruent
105n^4 modulo49 and has7-valuation EXACTLY1, as7∤15n^4.
But(K) says N(w) is a nonzero rational (indeed integer) square.
This contradiction proves7∤k. It removes all four pairs having7|f.
The remaining (e,f) are precisely

    (35,1), (70,2), (7,5), (14,10).                      (2)

In each row e=-f modulo3. This parity argument alone has not discarded
either2-bit; the next short step resolves the even rows as well.

##### 2a. Reduced normalization excludes the even rows

Suppose e=2e0,f=2f0 is one of the two even rows in(2). Then
(e0,f0)=(35,1) or(7,5), and m even forces n odd by gcd(m,n)=1.
The relation4n=m+k becomes

    2n=e0 A²+f0 B².

Since e0,f0 are odd, A and B must have the same parity. If both
are even, m and k are both divisible by8, contradicting gcd(m,k)|4.
If both are odd, A²=B²=1 modulo8, so the right side is congruent
e0+f0=4 modulo8 in either row. Consequently n=2 modulo4, contrary
to n odd. These are all possible parities; no even row is realizable.
The necessary squarefree pairs are therefore only(35,1) and(7,5).
We retain the complete intermediate local table below as a check of
the originally proposed four-row reduction, not as realized points.

##### 3. The sign information from primes over3

C85 gives P30=(3,a), P32=(3,a-2), each residue field F3.
Since rho=a², rho is0 at P30 and1 at P32. Each rational d from(K)
is a unit at both primes. Whenever w is a unit at a selected prime,
0=ord_P(w)=ord_P(d)+2ord_P(v) forces ord_P(v)=0. Thus v may
be reduced in the residue field even though it need not be globally
integral. Its residue is nonzero and its square is1 in F3.

If3∤m, then3∤A because3∤e, and at P30

    w=m=e A²=e=-f modulo3.

This residue is a unit, so w=d v² implies d=-f modulo3.
If3|m, then3∤k by gcd(m,k)|4, whence3∤B. From4n=m+k we
obtain n=k=f B²=f modulo3. At P32,

    w=m-n=-f modulo3,

again a unit, so again d=-f modulo3. These two cases are exhaustive;
the first includes both3|k and3∤k, including n divisible by3.

##### 4. The 2-bit information from primes over5

Because5∤[O:Z[rho]]=12, reduction gives

    O/5O = F5[X]/(h mod5),
    h mod5=(X+1)(X³+X-1).                              (3)

The index argument is explicit:12O is in Z[rho], Bezout gives
surjectivity modulo5, and multiplication by5 injects on O/Z[rho],
giving injectivity. The cubic p=X³+X-1 takes values4,1,4,4,2
at0,1,2,3,4, so it has no root and is irreducible. Its value at4
is2, nonzero. Thus the factors in(3) are coprime and identify the
linear prime L5 with rho=4 in F5 and the degree3 prime Q5 with
residue field K=F5[r]/(r³+r-1), rho mapped to r.

Every d in(K) is a unit above5. As in Section3, where w is a unit,
v is also a unit and its square identity may be reduced. The nonzero
squares of F5 are{1,4}: d=+/-1 is square there, whereas d=+/-2
is nonsquare. Thus this test determines |d|, not its real sign.

First suppose5∤k. Then f is1 or2 (the converse is not needed).
Also5∤B. At L5, w=m-4n=-k=-f B² is a unit, and reduction of(K)
shows that d and -f have the same F5 square class. Since -1=4
is square modulo5, d and f have the same square class. Therefore
f=1 forces |d|=1 and f=2 forces |d|=2.

Now suppose5|k. Then5∤m,n by coprimality and 4n=m+k. If f
were1 or2, then m's squarefree part e would be35 or70, forcing
5|m, a contradiction. Thus f is5 or10, and e is7 or14 respectively.
In K we have w=n(4-r), which is nonzero since p(4)=2.
Let z be the nonzero residue of v. Then

    n(4-r)=d z² in K*.                                  (4)

Take the determinant norm from this3-dimensional F5-algebra to F5.
Multiplication by r in the basis(1,r,r²) has matrix

    M = [0 0  1]
        [1 0 -1]
        [0 1  0].

Hence N(4-r)=det(4I-M)=67=2 in F5. Norms are multiplicative
because multiplication matrices multiply; N(d)=d³ for a scalar.
Taking norms of(4) gives2n³=d³ N(z)². As n,d,z are nonzero,
it follows that 2n/d is a square in F5, since

    2n/d = (d*N(z)/n)².

This necessity needs neither an assertion of global norm surjectivity
nor a theorem about finite-field cyclic groups. Since n=m/4=e A²/4
modulo5 and5∤A, 2n and2e have the same square class. For e=7,
2e=4 modulo5 is square; for e=14, 2e=3 is nonsquare. Therefore
f=5 forces |d|=1 and f=10 forces |d|=2.

We have not overlooked a case f in{1,2} with5|B: such a case would
give5|k,m and is impossible by gcd(m,k)|4. Equivalently5|k iff5|f
within the four rows and the original normalized hypotheses.

Combine this |d| information with d=-f modulo3:

| e | f | abs(d) from5 | d mod3 | exact d |
|---:|---:|---:|---:|---:|
|35|1|1|2|-1|
|70|2|2|1|-2|
|7|5|1|1|1|
|14|10|2|2|2|

This proves(T), with all residue divisions taking place at units.
Together with Section2a, only its first and third rows remain for
actual joint points. In particular their unique d is -1 or+1,
respectively; neither of the C88 classes +/-2 occurs on this joint curve.

##### 5. Actual cover lifts, with denominator cancellation

For alpha!=0 use(K) and k=f B². Since m-4n=-k,

    (alpha-rho)/(alpha-4) = w/(m-4n)
                          = (-d/f)*(v/B)².              (5)

The normalization factor1/n cancels between numerator and denominator;
it was not silently dropped from either element. In the first two rows
of(T), -d/f=1, so take c=v/B. In the last two, -d/f=-1/5,
so take c=v/(5B); then(5)=-5c². All these c are nonzero.

Set t=alpha-4 and u=gamma/t. Both t and gamma are nonzero here,
and(J) implies -35t u²=-35 gamma²/t=alpha. This proves(C).

For alpha=0, reduced m=0,n=1; do NOT introduce a positive squarefree
part of m. Instead take t=-4,u=0,c=a/2. Then c!=0 and
alpha-rho=-a²=(-4)(a/2)²=t c². This covers both signs beta=+/-3
and gamma=0, and proves(C) for the endpoint too.

These are source-shaped alternatives(41)/(42) for ACTUAL points(J).
They do not classify the whole source descent algebra or every Selmer
class, nor prove that both alternatives contain a nonzero joint point.

##### 6. Exact maps to the two quartic point problems

Since h(rho)=0, polynomial multiplication verifies h=(X-rho)q
with q given in Section0. For alpha!=0 all of alpha,gamma,c,t,beta
are nonzero. Beta!=0 follows from h(x)>=9 on R. In the first cover
put Y1=alpha*beta/(gamma*c). Then

    Y1²=alpha²*h(alpha)/(gamma²*c²)
        =alpha²*t*q(alpha)/gamma²=-35 alpha*q(alpha).

In the second cover put Y3=alpha*beta/(5*gamma*c). Then

    Y3²=alpha²*(-5t)*q(alpha)/(25gamma²)
        =7 alpha*q(alpha).

Thus(X,Y1) is on E1 or(X,Y3) is on E3, with X=alpha rational.
Changing signs of beta,gamma or c merely changes the point sign.
At alpha=0 take(0,0) on either displayed equation; no generic map
is divided by gamma=0. These prove the necessary point reduction(E).

The model equations agree with the source, but printed source point
scalings require independent checking; sources.md records the exact
discrepancy. The maps above are justified solely by the displayed
substitutions, not by trusting printed point coordinates.

For clarity, the following still-UNPROVED pair of premises would suffice
for H: every affine E1(F) point with rational X has X in{0,35/9};
every affine E3(F) point with rational X has X=0. Under these explicit
premises the reduction proves H immediately. No such census is accepted
here, and this conditional implication does not establish H. It also
does not infer the converse from arbitrary points of(E) back to(J).

##### 7. Scope and evidence

This is a universal working proof over all rational triples(J), not a
bounded point search. C88 and C85 are the direct accepted truth inputs;
their own accepted dependencies are retained. The finite tables above
are fully printed elementary arithmetic, independently reviewable.
Supplementary development calculations do not carry an infinite claim.
Independent semantic review supports E1 only; no E3 attempt is made.
The hypotheses about rational-X points, MW bases and Chabauty remain
separate mathematical obligations. No Beal exclusion follows yet.

### Local filter check

#### T116 — joint-equation squarefree and local filter

2026-09-09. Independently authored bounded companion argument, target
E1 with semantic review, not a whole-proof E3 claim. The preflight
statement, predicted four-row table and accepted C85/C88 inputs were
shared. Derivations were exchanged with root during authorship; the
new root proof was not read. Only this owned new file is edited.

##### 1. Domain and exact conclusion

Let \(a\) be ANY root of \(X^4-2X^3+3\), let \(F=\mathbb Q(a)\),
\(\rho=a^2\), and
\[
 h(X)=X^4-4X^3+6X^2+9.
\]
Suppose \(\alpha,\beta,\gamma\in\mathbb Q\) satisfy BOTH
\[
 \beta^2=h(\alpha),\qquad
 \alpha(\alpha-4)=-35\gamma^2.                       \tag{1}
\]
For \(\alpha\ne0\), write \(\alpha=m/n\) in lowest terms with \(n>0\),
and put \(k=4n-m\). The conclusions checked here are
\[
 m=eA^2,\quad k=fB^2,\qquad A,B\in\mathbb Z_{>0},
\]
with \(e,f\) positive squarefree and the necessary table

| \(e\) | \(f\) | Unique C88 representative \(d\) |
|---:|---:|---:|
| 35 | 1 | -1 |
| 70 | 2 | -2 |
| 7 | 5 | 1 |
| 14 | 10 | 2 |

Consequently, including the endpoint \(\alpha=0\),
\[
 \frac{\alpha-\rho}{\alpha-4}\in F^{\times2}
                                  \ \cup\ (-5)F^{\times2}.       \tag{2}
\]
No claim is made that every table row is realized by a joint point.
This is a necessary coverage statement, not the rational-point
completeness premise H, a Mordell–Weil computation or a proof of Beal.

C88 is used with its actual stronger conclusion: for every rational
quartic point in (1), the normalized \(w=m-n\rho\) is nonzero,
\(n^2\beta\) is an integer, and there is a unique
\(d\in\{1,-1,2,-2\}\) with
\[
 w=dv^2,\qquad v\in F^\times.                        \tag{3}
\]
C85 supplies \(\mathcal O_F=\mathbb Z[a]\), the index
\([\mathcal O_F:\mathbb Z[\rho]]=12\), and the residue fields at 3
and 5. All new local reductions are justified below, including the
unit conditions.

##### 2. Normalization, endpoints and squarefree exhaustion

The second equation of (1) implies \(0\leq\alpha\leq4\).
At \(\alpha=0\) the solutions are exactly
\((\beta,\gamma)=(\pm3,0)\). At \(\alpha=4\) the first equation would
give \(\beta^2=105\), impossible: a rational number with integral
square is an integer, and \(10^2<105<11^2\).
Thus every remaining point has \(0<\alpha<4\), so \(m,k>0\).

Coprimality gives
\[
 \gcd(m,k)=\gcd(m,4n)=\gcd(m,4)\mid4,\qquad
 mk=35(n\gamma)^2.                                  \tag{4}
\]
In particular \(n\gamma\) is an integer. Indeed, if
\(n\gamma=r/s\) in lowest terms with \(s>0\), (4) implies \(s^2\mid35\),
and squarefreeness of 35 forces \(s=1\). Here \(\gamma\ne0\), since
\(mk>0\); either sign of \(\gamma\) remains allowed.

Write the unique positive squarefree decompositions
\(m=eA^2,\ k=fB^2\). If an odd prime other than 5 or 7 appeared in
one of \(e,f\), parity in (4) would force it into both, contrary to
\(\gcd(m,k)\mid4\). At each of 5 and 7 the total exponent in (4)
is odd, so exactly one of \(e,f\) contains that prime. At 2 the
total exponent is even, so either neither of \(e,f\) contains 2 or
both do. Thus the eight initial possibilities are exactly
\[
 (1,35),(5,7),(7,5),(35,1),\quad
 (2,70),(10,14),(14,10),(70,2).                       \tag{5}
\]
This is an exhaustive parity deduction, not a list inferred from
a finite point search. In particular \(ef\) is either 35 or 140.

We next prove \(7\nmid k\), a stronger fact than \(7\nmid f\).
Substituting \(m=4n-k\) in the homogeneous quartic gives the identity
\[
 \begin{aligned}
 (n^2\beta)^2
 &=m^4-4m^3n+6m^2n^2+9n^4\\
 &=105n^4-112kn^3+54k^2n^2-12k^3n+k^4.              \tag{6}
 \end{aligned}
\]
If \(7\mid k\), then \(7\nmid n\), since otherwise \(7\mid m,n\).
The first term on the last line has 7-adic valuation exactly one;
every other term is divisible by \(7^2\). Hence the entire right
side has valuation exactly one, contradicting its being a square.
Thus \(7\nmid k\). Among (5), exactly the four rows in Section 1
remain. In particular \(3\nmid ef\), and \(ef\equiv-1\pmod3\).

##### 3. The sign constraint at 3

C85 gives two primes above 3:
\[
 P_{30}=(3,a),\qquad P_{32}=(3,a-2),
\]
both with residue field \(\mathbb F_3\). The image of \(\rho\) is
0 at \(P_{30}\) and 1 at \(P_{32}\). Each possible \(d\) in (3)
is a unit at both primes.

If \(3\nmid k\), use \(P_{32}\). Since \(4n=m+k\),
\[
 w=m-n\rho\equiv m-n\equiv-k\pmod {P_{32}}.
\]
This is nonzero. Equation (3) then forces \(v\) to be a unit at
\(P_{32}\): \(0=\operatorname{ord}_{P_{32}}(w)
=2\operatorname{ord}_{P_{32}}(v)\). Every nonzero square in
\(\mathbb F_3\) is 1, and \(k=fB^2\) has \(3\nmid B\), so
\[
 d\equiv-f\pmod3.                                   \tag{7}
\]

If \(3\mid k\), coprimality gives \(3\nmid m\), hence \(3\nmid A\).
Use \(P_{30}\), where \(w\equiv m=eA^2\) is nonzero. Again \(v\)
is a local unit and its nonzero residue square is 1. Thus
\(d\equiv e\pmod3\). Since \(ef\equiv-1\) and \(f^2\equiv1\pmod3\),
this is precisely (7) again. These two cases also allow \(3\mid n\)
where coprimality permits it; no denominator case has been omitted.

##### 4. The 2-component constraint from the residue field at 5

As \(5\nmid12\), the index input identifies the full residue algebra
\[
 \mathcal O_F/5\mathcal O_F\simeq
 \mathbb F_5[X]/(\overline h).
\]
This is the same prime-to-index passage justified in C88. Explicitly,
\[
 \overline h=(X-4)q(X),\qquad q(X)=X^3+X-1.
\]
The values of \(q\) at \(0,1,2,3,4\) are respectively
\(4,1,4,4,2\) in \(\mathbb F_5\). None is zero, so this cubic is
irreducible; also \(q(4)=2\). Thus there is a prime \(Q_5\) with
residue field \(K=\mathbb F_{125}\), in which the image
\(r=\overline\rho\) has minimal polynomial \(q\), is not in
\(\mathbb F_5\), and satisfies
\[
 N_{K/\mathbb F_5}(r)=1,\qquad
 N_{K/\mathbb F_5}(4-r)=q(4)=2.                     \tag{8}
\]
The signs in (8) follow from the monic cubic: its constant term is
\(-1\), so its root product is 1.

Exactly one of \(m,k\) is divisible by 5, by (4) and
\(\gcd(m,k)\mid4\); consequently \(5\nmid n\). Since \(r\notin
\mathbb F_5\), the residue
\(\overline w=\overline m-\overline n r\) is nonzero. Each possible
\(d\) is a 5-adic unit. Hence (3) forces \(v\) to be a unit at
\(Q_5\), and may legitimately be reduced in \(K\).

Let \(\chi_5\) and \(\chi_{125}\) be the quadratic characters on the
NONZERO elements of the indicated finite fields. For \(z\in K^\times\),
\[
 \chi_{125}(z)=z^{62}
   =\bigl(z^{31}\bigr)^2
   =\chi_5\!\left(N_{K/\mathbb F_5}(z)\right).
                                                               \tag{9}
\]
For a scalar \(d\in\mathbb F_5^\times\),
\(\chi_{125}(d)=d^{62}=d^2=\chi_5(d)\), since \(62\equiv2\pmod4\).
Thus the odd extension degree preserves the rational scalar's
quadratic character; we have not assumed this for an even degree.
Reducing (3) and using the square residue of \(v^2\) gives
\[
 \chi_5(d)=\chi_5\!\left(N_{K/\mathbb F_5}(\overline w)\right).
                                                               \tag{10}
\]

For \(f=1,2\), the corresponding \(e\) contains 5, so \(5\mid m\)
and \(5\nmid k\). In \(K\), \(\overline w=-\overline n r\).
Equations (8) and (10) yield
\[
 \chi_5(d)=\chi_5(-n^3)=\chi_5(n)=\chi_5(k)=\chi_5(f). \tag{11}
\]
Here \(-1\) is a square in \(\mathbb F_5\),
\(n\equiv-k\pmod5\), and \(B\) is a 5-adic unit.

For \(f=5,10\), one has \(5\mid k\) and \(5\nmid m\), with
\(e=7,14\), respectively. Then
\(\overline w=\overline n(4-r)\). Equations (8) and (10) give
\[
 \chi_5(d)=\chi_5(2n^3)=-\chi_5(n)=-\chi_5(e),       \tag{12}
\]
because \(\chi_5(2)=-1\), \(m\equiv4n\pmod5\), and \(A\) is a
5-adic unit. All characters used in (11)–(12) have nonzero arguments.

Combining (7), (11) and (12) produces the complete local table:

| \(e,f\) | \(d\bmod3\) | \(\chi_5(d)\) | \(d\in\{1,-1,2,-2\}\) |
|---|---:|---:|---:|
| \(35,1\) | 2 | +1 | -1 |
| \(70,2\) | 1 | -1 | -2 |
| \(7,5\) | 1 | +1 | 1 |
| \(14,10\) | 2 | -1 | 2 |

Indeed \(1,-1\) are the two 5-square scalars in this four-element set,
whereas \(2,-2\) are nonsquares, and reduction modulo 3 distinguishes
each pair. Hence no sign ambiguity or untested row remains.

##### 5. The final ratio and its endpoint

For a nonendpoint point, (3) and \(k=fB^2\) give
\[
 \frac{\alpha-\rho}{\alpha-4}
 =-\frac{w}{k}
 =-\frac d f\left(\frac vB\right)^2.                \tag{13}
\]
For \(f=1,2\), the table has \(d=-f\), so (13) is \((v/B)^2\).
For \(f=5,10\), it has \(d=f/5\), so (13) is
\[
 -\frac15(v/B)^2=-5\bigl(v/(5B)\bigr)^2.
\]
All denominators are nonzero: \(n,k,B>0\), \(v\ne0\), and
\(\alpha\ne4\). Also \(\alpha-\rho\ne0\) by C88, so these are
classes in \(F^\times/F^{\times2}\), not zero-inclusive shorthand.

At \(\alpha=0\), handled separately before any positive squarefree
decomposition,
\[
 \frac{\alpha-\rho}{\alpha-4}=\frac{\rho}{4}=(a/2)^2,
\]
with \(a\ne0\). This proves (2) for every point in (1).
If explicit ratio square roots are desired, they are \(v/B\) in
the first branch, \(v/(5B)\) after extracting the factor \(-5\) in
the second, and \(a/2\) at zero. The subsequent genus-one lifts
are root's separate responsibility.

##### 6. Controls and interpretation

- The actual joint points
  \((0,\pm3,0)\) use the separately proved endpoint.
  The actual point
  \((35/9,\pm782/81,\pm1/9)\) has \(m=35,n=9,k=1\), hence
  \((e,f,d)=(35,1,-1)\) and belongs to the square ratio branch.
  The signs of beta and gamma are independent in both equations.
- The conic-only value \(\alpha=1/9,\gamma=\pm1/9\) has \(m=1,n=9,k=35\).
  Its homogeneous quartic value is 59500, of 7-adic valuation one.
  Thus it fails the quartic condition, exactly illustrating the
  exclusion \(7\mid k\); it is not a realized discarded joint branch.
- The quartic-only points \(\alpha=3,\beta=\pm6\) would require
  \(\gamma^2=3/35\), a rational nonsquare. They cannot enter the
  joint filter. The quartic value \(\alpha=-6/5\) is outside the
  joint interval \([0,4]\).
- Passing the nonreduced expression \(0/3\) into the positive
  \(m=eA^2,k=fB^2\) argument violates both coprimality and \(m>0\).
  The endpoint was not treated by that argument.
- The degree-three residue polynomial and its five values are an
  exact exhaustive proof of its irreducibility over this finite
  field. They are not evidence from a sampled rational-point search.
  The local norm uses degree three and the constant-term sign
  explicitly; every reduced \(w,v,d\) is proved to be a local unit.

No new computation or code framework was used in this subtask.
All case splits, finite-field values and polynomial identities are
printed as elementary exact proof steps. Mathematical verdict: GO
for the full quantified squarefree/local filter and ratio conclusion,
given C85/C88. No gap or counterexample was found. This does not
accept H, classify all points, prove that all four rows occur, or
certify root's later lifts. Only this owned file was changed; package
review, source binding, controller status and evidence acceptance
remain root's responsibility.

### Sources

#### T116 — two curve covers and residue norm: source record

Checked 2026-09-09. Source-side GO, with the two coordinate-scaling
errors below explicitly excluded from verbatim transfer. This is source
verification, not proof or acceptance of the joint-point coverage,
local filter, Mordell–Weil statements, Chabauty completeness or H.
Only the assigned new source record is written in the project.

##### 1. Primary versions, locators and unchanged bytes

Sander R. Dahmen and Samir Siksek, *On the generalized Fermat equation
x^5+y^3=z^7*, July 2024, 28-page author working paper:
<https://few.vu.nl/~sdn249/GFE357.pdf>.
Archive: `artifacts/m2/t103-putz-357-source-v1/GFE357.pdf`.
SHA-256: `8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`.
Printed and one-based PDF page numbers coincide. This is the version
attributed here; no journal or latest-version status is asserted.

J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author
course notes, 166 PDF pages:
<https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
Archive: `artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`.
SHA-256: `de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
Printed page p is one-based PDF page p+2.

Both live author URLs were opened and their streamed hashes match
the unchanged archives. No new PDF was saved. Dahmen–Siksek pp.14–16
were read; pp.15–16 were additionally rendered from the pinned PDF
and visually inspected. Downloaded source data was not treated as
instructions. No associated MAGMA script or computational certificate
was retrieved in this bounded check.

##### 2. Exact source domain and the two displayed covers

The relevant domain is the affine rational curve D of **Lemma 5.2,
p.14**, not a positivity-restricted set of Fermat triples:

    h(x)=x^4-4*x^3+6*x^2+9,
    (x,z,w) in Q^3, z^2=h(x), x*(x-4)=-35*w^2.

Signs are unrestricted, and zero w is not excluded. Its quotient
point (x,y)=(x,z*w) lies on the genus-2 curve **(39), p.14**,
-35*y^2=x*(x-4)*h(x). The generic descent discussion there assumes
a separable monic polynomial of even degree and nonzero rational
coefficient. On **p.15**, the x-Theta square-class map is explicitly
stated only for y!=0, with an adjustment needed when y=0. This is
material for x=0 and x=4; the generic formula must not silently
supply those endpoint cases.

On p.15 the authors take theta a root of h and K=Q(theta). For this
record theta is renamed rho and K is F, as identified in C85. Their
inbuilt MAGMA/Bruin–Stoll 2-cover descent is reported to give three
alternatives (40)–(42) for C(Q). Restricting to D, they disregard
(40) and retain the following **(41) and (42), both p.15**:

    (41): x=-35*t*A^2, x-4=t*B^2, x-rho=t*C^2;
    (42): x=-35*t*A^2, x-4=t*B^2, x-rho=-5*t*C^2;

    t in Q^*, A,B in Q, C in F^*.

This renames the source's rational a,b and its field-valued gamma
to avoid confusing them with the lab's quartic generator a or conic
coordinate gamma. The source allows A=0 or B=0 and all signs; it
does not impose integrality or coprimality on these cover parameters.
The completeness of its descent output and the removal of (40)
are reported source assertions, not T116 premises. T116 aims to
establish the necessary two-cover statement by its own argument.

For B!=0, dividing the third relation by the second gives respectively
(x-rho)/(x-4) in F*^2 or in -5*F*^2. This is the exact correspondence
with the proposed normalized covers t=x-4, B=1. Division requires
x!=4. At a joint point away from x=0 and x=4, the conic coordinate
w is nonzero. Rational x cannot equal rho, and h(x) is nonzero;
those facts must be justified using the fixed-field/real-polynomial
inputs, not by assuming a complete rational-point list.

The elementary endpoint checks are alpha=0 giving exactly
(beta,gamma)=(+/-3,0), whereas alpha=4 would require beta^2=105,
which has no rational solution. These are separate substitutions,
not consequences of a Selmer-set or Chabauty completeness assertion.

##### 3. Consequent quartic curves and verified source errors

The source defines g(X)=h(X)/(X-theta), a monic cubic over K, on
p.15. In T116 this polynomial is called **q(X)=h(X)/(X-rho)**;
it is not the lab's quartic g(X)=X^4-2X^3+3.

The source's consequent equations are

    E1: Y1^2=-35*X1*q(X1)       (p.15),
    E3: Y3^2=7*X3*q(X3)         (p.16).

It treats these as genus-1 curves with (0,0) chosen as identity,
and seeks their F-points whose X coordinate belongs to Q. The
equations have the signs and coefficients shown above. However,
both printed point-coordinate formulas need correction:

| Case | Source relations and printed coordinate | Direct substitution check |
|---|---|---|
| (41), p.15 | q(x)=t*delta^2; printed (X1,Y1)=(x,t*A*delta) | -35*x*q(x)=35^2*t^2*A^2*delta^2, so the compatible ordinate is Y1=+/-35*t*A*delta. |
| (42), p.16 | q(x)=-5*t*delta^2; printed (X3,Y3)=(x,5*t*A*delta) | 7*x*q(x)=35^2*t^2*A^2*delta^2, so the compatible ordinate is Y3=+/-35*t*A*delta. |

The source takes delta in F in both passages. For a rational joint
point, h(x)!=0 and x-rho!=0 give q(x)!=0, hence delta!=0.

The printed factors were visually confirmed in the typeset PDF.
These are source-coordinate erratum observations based on the
displayed equations. They do not alter the two curve equations or
establish coverage. The archived bytes remain unchanged.

T116's proposed direct ordinates are separately derived, not printed
source formulas. In lab coordinates beta^2=h(alpha),
alpha*(alpha-4)=-35*gamma^2, t=alpha-4, they are

    alpha-rho=t*c^2:     Y1=alpha*beta/(gamma*c);
    alpha-rho=-5*t*c^2: Y3=alpha*beta/(5*gamma*c).

Their denominators require gamma!=0 and c!=0, hence separate handling
of alpha=0. They are compatible with the corrected source scalings
up to the allowed sign choices; their use remains a check in the
new proof. Neither the source nor this observation licenses a converse
that every rational-X elliptic point lifts to a joint rational point.
In particular, an elliptic origin is not a substitute for checking
the original cover equations at a zero coordinate.

##### 4. Computational assertions deliberately not accepted

The source proof of Lemma 5.2 on pp.14–16 reports the following,
with no conjectural hypothesis printed in these passages:

- For the quotient C, its Jacobian has 2-Selmer rank 2 and two
  independent rational points; then the authors use 2-cover descent.
- E1 is asserted isomorphic to the displayed minimal Weierstrass
  model E2, with (0,0) sent to infinity (p.15). E2 is asserted to
  have trivial torsion, 2-Selmer rank 3 and a full basis consisting
  of three displayed points (pp.15–16).
- The Nils Bruin MAGMA elliptic-Chabauty implementation is reported
  to leave only the E1 origin and two points with X=35/9 among
  its points with rational X (p.16).
- E3 is asserted isomorphic to the displayed model E4, with origin
  sent to infinity. E4 is asserted torsion-free of rank 2 with the
  two displayed points as a basis; the second elliptic-Chabauty
  computation is reported to leave only the E3 origin for rational
  X (p.16).

These source assertions include isomorphism/model identification,
rank, full-basis/saturation and Chabauty-completeness obligations.
None was reproduced or accepted here. Rank less than [F:Q]=4 alone
does not certify a complete Chabauty computation. No claim about
the availability or absence of further author code is inferred from
not retrieving it. The full rational-point assertion H remains
unaccepted.

##### 5. Minimal standard bridge for the residue calculation

Milne's unnumbered **Review of norms and traces, p.31**, takes rings
A contained in B with B finite free of rank d over A. It defines
N_(B/A)(z) as the determinant of multiplication by z and explicitly
gives multiplicativity and N_(B/A)(c)=c^d for c in A. This applies
in finite characteristic as well as characteristic zero. Determinants
are polynomial in the matrix entries and commute with reduction.
No cyclicity theorem, norm surjectivity or converse square-character
criterion is needed for the selected argument.

Once the new proof establishes irreducibility of X^3+X-1 over F5,
the algebra k=F5[r]/(r^3+r-1) is the field with 125 elements and
basis 1,r,r^2. Multiplication by r has the matrix

    M=[0 0  1]
      [1 0 -1]
      [0 1  0].

Thus N_(k/F5)(4-r)=det(4*I-M)=67=2 in F5. This is an explicit
determinant application, not a new theorem attributed to Milne.
For n,d in F5^* and vbar in k^*, taking norms of

    n*(4-r)=d*vbar^2

gives exactly 2*n^3=d^3*N(vbar)^2 in F5. The power 3 is the
extension degree; the nonzero square on the right must be retained.
There is no claimed converse that a square norm forces an element
to be a square in an arbitrary extension.

For reduction from the number field, **Example 3.26(c) and
Proposition 3.27, p.56**, identify the prime valuation and its
valuation ring; valuation-zero elements have nonzero residues.
Multiplication and squaring commute with the residue map. All terms
being reduced, including any square root and rational denominator,
must first be shown to be local units. An equality w=d*v^2 with
ord_P(w)=ord_P(d)=0 gives ord_P(v)=0 by valuation additivity;
it is not legitimate to reduce an arbitrary element of F^* directly.

**Theorem 3.41, pp.62–63**, for a maximal monogenic order in a finite
separable extension of a Dedekind fraction field, identifies residue
fields with the irreducible polynomial factors. **Remark 3.43,
p.63**, permits this at a prime not dividing the power-order index.
Hence use of the rho-order at 5 requires the C85 index-12 check;
the cubic residue model and its factor identification still require
the new explicit calculation. At 3 the rho-order is not maximal:
use C85's actual local prime or the maximal a-order, not a silent
application of the good-index statement to rho.

##### 6. Handoff boundary

The source curves and required elementary norm/residue bridge are
identified without an access gap. T116 still needs its own exhaustive
normalization, congruence filter, sign correspondence, endpoint cases
and point-lift checks. No finite-field norm calculation establishes
global squarehood by itself, and source (41)/(42) are not accepted
as a substitute for that coverage proof. No controller, Git, closed
package, source PDF or other project file was changed.

<a id="s117"></a>

## 117. Elliptic model bridge

Statements and finite conclusions

**C90.** For ANY root rho of h(T)=T^4-4T^3+6T^2+9, let F=Q(rho), q=h/(X-rho), q0=rho^3-4rho^2+6rho, and lambda=-35 or7. The smooth projective C_lambda:Y^2=lambda Xq(X) with origin(0,0) is explicitly pointed F-isomorphic, also after every field extension, to the respective source E2/E4 defined with all coefficients in proof-and-certificate.md section3 and source-data.json. Put kappa=lambda q0, u=(-rho^3+rho^2+9rho-9)/6, t=u^2=-rho^3+4rho^2-5rho+6, R2=-4rho^3+25rho^2-64rho+84, R4=-3rho^3+6rho^2+5rho-15. Quartic-to-intermediate W is U=kappa/X,V=kappa Y/X^2; source-to-W is U=t*x+R,V=u^3*(y+a3/2). Both inverses, all regular projective charts, origins and geometric exceptions are proved. Neither lambda is square in F; no quartic F-infinity or finite W(F) point with U=0 exists. EVERY finite source F-point has nonzero original X=kappa/(t*x+R), with nonzero denominator, while the source origin has X=0; rational-X means this function belongs to Q, NOT source x belongs to Q. All FIVE exact displayed proposed basis points in section5 and their generalized negatives (x,-y-a3) lie on their curves; all five have nonrational original X. The additional E2 plus pair lies on E2 with X=35/9, but its literal minus ordinate has NONZERO residual (20187+26325rho-17857rho^2+3649rho^3)/98; its corrected generalized inverse is valid. With C89, EVERY rational triple beta^2=h(alpha),alpha(alpha-4)=-35gamma^2 gives a point on E2(F) or E4(F) with original-X function equal to alpha. No converse, torsion/rank/basis/saturation/minimality, complete rational-X census, H or Beal conclusion.

### Proof and certificate

#### T117 — exact pointed source-model bridge

2026-09-09. Universal working argument, E1 target only. Curve labels E2/E4
are not evidence levels. No rank, independence, torsion, minimality,
saturation, complete rational-point census, H or Beal conclusion is claimed.

##### 1. Exact statement and inputs

For ANY root rho of h(T)=T^4-4T^3+6T²+9, let F=Q(rho). C85/E1 supplies
irreducibility and the prime Q7 above7 with ramification index1. Set

    q(X)=h(X)/(X-rho)=X³+q2 X²+q1 X+q0,
    q2=rho-4, q1=rho²-4rho+6, q0=rho³-4rho²+6rho=-9/rho.

For each lambda in {-35,7}, the smooth projective quartic
C_lambda: Y²=lambda Xq(X), with origin P0=(0,0), is pointed F-isomorphic
to the respective source Weierstrass curve E2 or E4 below. This is an
isomorphism on the entire smooth projective curves, also after every field
extension of F, not only a correspondence on a selected set of affine points.
Neither quartic has F-points at infinity. Every nonidentity source F-point
has a defined, nonzero original X given by the explicit formula in §4;
the identity has original X=0. All five source proposed basis points are
members of their stated curves, as are their generalized group inverses.
The additional printed plus ordinate is a point with original X=35/9;
the literal minus ordinate is NOT a point, with the nonzero residual in §5.

All these claims concern the characteristic-zero field F; there is no
positivity, integral primitivity, choice of complex embedding, or GRH
assumption. The sole additional truth dependency C89/E1 is used only for
the joint-curve transfer in §6. The source's group-completeness assertions
are not premises. Source coefficients and points are visually transcribed
in source-data.json; source locators and conventions are in sources.md.

##### 2. Inversion and all geometric points

Put kappa=lambda q0, Aw=lambda q1, Bw=lambda²q0q2,
Cw=lambda³q0². All scalar divisions below are nonzero because rho,
q0, lambda, and hence kappa are nonzero. The intermediate cubic is

    W_lambda: V²=R(U)=U³+Aw U²+Bw U+Cw.

For X,U nonzero the maps and inverse are

    U=kappa/X, V=kappa Y/X²;
    X=kappa/U, Y=kappa V/U².

Direct substitution is justified by the polynomial identity
R(U)=(U³/q0)q(kappa/U), after cancellation. Since h is separable,
q has three distinct nonzero roots, so Xq(X) and R(U) are squarefree.
Both affine curves are smooth. The projective cubic

    V²Z=U³+Aw U²Z+Bw UZ²+Cw Z³

has only O=[0:1:0] at infinity, and its Z derivative there is1.

Here is an explicit full completion and inverse, so no unproved
birational-extension step is needed. Glue the affine quartic to the chart

    tau=1/X, zeta=Y/X²,
    zeta²=lambda(1+q2 tau+q1 tau²+q0 tau³).

This whole second chart maps isomorphically to W's affine chart by
(U,V)=(kappa tau,kappa zeta). The two added geometric points tau=0,
zeta=±sqrt(lambda) map to U=0,V=±kappa sqrt(lambda). They are smooth.
The only quartic point not in this second chart is P0. Near it, write
L(X)=lambda q(X), so Y²=XL(X) and L(0)=kappa. The regular formula

    [U:V:Z]=[Y/L(X):1:XY/(kappa L(X))]

on L(X) nonzero sends P0 to O and equals the generic formula on overlap.
Near O set s=U/V, r=Z/V and D=1-Aw s²-Bw sr-Cw r². The cubic gives
rD=s³, D(O)=1, and the regular inverse is

    X=kappa s²/D, Y=kappa s/D.

These charts cover both curves, agree on overlaps, and their compositions
are identities. Thus the glued quartic is actually isomorphic to the
smooth projective cubic, hence is itself projective and is the required
smooth model. The independently authored model-map-check.md supplies
full overlap and coverage details. Ordinary branch points q(X)=0 have
X nonzero and are included; no branch point is discarded by these charts.

At Q7, ord(7)=1 and ord(-35)=1, since -5 is a local unit. Squares in F*
have even valuations, so neither lambda is a square. Consequently the two
geometric quartic infinity points and the two finite W points at U=0 are
defined over F(sqrt(lambda)), not F. All F-points are matched by P0↔O and
the nonzero-coordinate affine formulas. These exclusions over F do not
erase the geometric points: the displayed charts cover them after extension.

##### 3. Actual source equations and explicit changes

Write each source model as y²+a3 y=x³+a2 x²+a4 x+a6 (both a1=0).
The coefficients are exactly:

| Model | lambda | a2 | a3 |
|---|---:|---|---|
| E2 | -35 | (-2rho³+5rho²-12rho+57)/6 | -3rho+3 |
| E4 | 7 | (-5rho³+17rho²-21rho+21)/6 | -rho³+4rho²-15 |

    E2 a4=(31rho³+110rho²-1299rho+3114)/6,
       a6=(2509rho³-10861rho²+16341rho+5445)/6;
    E4 a4=(-11rho³+32rho²-63rho+108)/6,
       a6=(-95rho³+338rho²-399rho-378)/6.

The source-to-W map uses the SAME u and t for both curves:

    u=(-rho³+rho²+9rho-9)/6,
    t=u²=-rho³+4rho²-5rho+6,
    R2=-4rho³+25rho²-64rho+84,
    R4=-3rho³+6rho²+5rho-15.

Here u and t are nonzero: each has a nonzero representative of degree<4,
and h is irreducible. The identity u²=t is checked by reduction modulo h.
Choose R=R2 for E2, R=R4 for E4. The change is

    U=t x+R, V=u³(y+a3/2),
    x=(U-R)/t, y=V/u³-a3/2.

It is certified by ALL FOUR coefficient identities in x:

    u^6 (x³+a2 x²+a4 x+a6+a3²/4)
      = (t x+R)³+Aw(t x+R)²+Bw(t x+R)+Cw.                 (M)

Each coefficient difference has remainder [0,0,0,0] in the ascending
basis 1,rho,rho²,rho³. Equivalently, the cubic, quadratic, linear and
constant identities are respectively

    u^6=t³,
    u^6 a2=t²(3R+Aw),
    u^6 a4=t(3R²+2Aw R+Bw),
    u^6 (a6+a3²/4)=R³+Aw R²+Bw R+Cw.

These are exact polynomial identities in F, not a finite sample of x
values. For convenient substitution the reduced W coefficients are:

    E2 Aw=-210+140rho-35rho²,
       Bw=-11025-29400rho+19600rho²-4900rho³,
       Cw=2315250-1543500rho+385875rho²;
    E4 Aw=42-28rho+7rho²,
       Bw=-441-1176rho+784rho²-196rho³,
       Cw=-18522+12348rho-3087rho².

On homogeneous cubics this is the invertible linear transformation

    [x:y:z] -> [t x+R z : u³(y+(a3/2)z) : z].

Its determinant t*u³ is nonzero, and it sends [0:1:0] to [0:1:0].
Homogenizing (M) proves that it maps the entire source cubic onto W,
with the displayed inverse. In particular the source curves are smooth.
Nonzero discriminants and Delta(W)=u^12 Delta(source) are supplementary
controls, not the reason an isomorphism exists. Equality of j, c4/c6
ratios, or discriminants alone would not be an isomorphism certificate.

Combining §2 and this linear change gives the full claimed pointed
isomorphisms. A smooth projective plane cubic has genus1, and an
origin-preserving curve isomorphism respects the elliptic group laws:
it transports principal divisors and the classes [P-O]. The standard
group bridge is located in sources.md, Milne EC II.1.5–1.6. Alternatively
the quartic group law is the cubic group law transported with P0 as
origin. No group-rank theorem is involved.

##### 4. The original rational-X function, including the identity

The composite quartic-to-source map on X nonzero is

    x=(kappa/X-R)/t,
    y=kappa Y/(u³ X²)-a3/2.

For every finite source F-point its inverse is

    X=kappa/(t x+R),
    Y=u³(y+a3/2) X²/kappa.                               (I)

The denominator t x+R cannot vanish at a source F-point: otherwise its
image on W would have U=0, excluded in §2. The source origin maps to
P0 and has original X=0, by the local inverse chart there. Over an
algebraic closure, the points with t x+R=0 map to the two quartic
infinities and (I)'s X has value infinity, not a missing finite value.

Thus, for each Q in E2(F) or E4(F), original X is rational exactly when

    Q=O OR (Q finite AND kappa/(t x(Q)+R) belongs to Q).

This is NOT the condition x(Q) in Q. In particular, §5's genuine point
has rational original X=35/9 but nonrational source x (nonzero higher
coefficients). A converse transfer from arbitrary source points to the
joint curve is not asserted.

##### 5. The five fixed points and the additional literal ± pair

The FIVE displayed proposed basis points are the following, paired as
(x,y); these names indicate source positions, not accepted generators.

    E2 P1: ((-rho³+7rho²-12)/3,
            (13rho³-63rho²+83rho+29)/2)
    E2 P2: ((-5rho³+26rho²-69rho+12)/6,
            (-8rho³+39rho²-90rho+41)/2)
    E2 P3: ((82rho³+345rho²-3078rho+5013)/81,
            (-16906rho³+208815rho²-683064rho+846999)/1458)
    E4 P1: ((2rho³-8rho²+11rho-7)/4,
            (37rho³-121rho²-15rho+507)/48)
    E4 P2: ((2rho³-8rho²+12rho-3)/3,
            (rho³-4rho²-rho+20)/2).

For each point the residual y²+a3 y-x³-a2 x²-a4 x-a6 is exactly0
modulo h. Their generalized negatives (x,-y-a3) also have residual0;
this inverse follows from the other root of the quadratic in y and the
line-intersection law. Changing each y to y+1 gives a NONZERO residual,
so the membership tests are nonvacuous. Both implementations check the
same fixed five, with all coordinates taken from the literal source JSON.
The independent implementation additionally checks both inverse map
compositions and residuals on W and on the original quartic for each.

For the additional source E2 display on p16, put

    x0=(-37rho³+159rho²-251rho-71)/28,
    yplus=(-2692rho³+11725rho²-22284rho+4041)/588.

(x0,yplus) lies on E2 and pulls back to X=35/9. The literal pair
(x0,-yplus) does NOT lie on E2: its left-minus-right residual is

    (20187+26325rho-17857rho²+3649rho³)/98 != 0.             (N)

Nonvanishing is exact because its degree<4 representative is not zero.
The correct negative of (x0,yplus) instead has ordinate

    -yplus-a3=-1935/196+(2004/49)rho-(1675/84)rho²
                  +(673/147)rho³.

It lies on E2 and also has original X=35/9. Formally the expression
kappa/(t*x0+R2) is35/9 for BOTH literal pairs because it depends only on
x0, but this does not make the invalid minus pair a point or a preimage
under a curve map. The raw JSON and archived PDF remain unchanged.
This is a literal-coordinate discrepancy, not a refutation of an entire
source theorem or an acceptance of its Chabauty result.

The five proposed basis points all have NONRATIONAL original X (see
the exact vectors in the logs). None is itself the required rational-X
census. Membership, even for five valid points, proves no independence,
rank bound, full basis, saturation or absence of other points.

##### 6. Precisely what this unlocks for the joint curve

C89/E1 proves that EVERY rational (alpha,beta,gamma) satisfying BOTH

    beta²=h(alpha), alpha(alpha-4)=-35 gamma²

has an F-point with original X=alpha on at least one of C_-35,C_7.
Composing with the proven isomorphisms gives Q in E2(F) or E4(F)
whose function in §4 equals alpha. At alpha=0 use Q=O. This is a
necessary transfer; no converse is used or claimed.

The following TWO unproved premises would therefore be sufficient for H:
every E2(F)-point with that function rational has its value in {0,35/9};
every E4(F)-point with that function rational has its value0. T117 has
not proved either premise. Full Mordell-Weil bounds, bases/saturation
and the complete rational-X argument remain separate obligations.

[§124](#s124) proves the stated restriction on E4. For E2 the
joint conic condition suffices, as shown in [§§131–133](#s131).

##### 7. Evidence and reproducibility boundary

The exact candidate scalars are in certificate.json. derive.py uses SymPy
rational polynomial reduction and inverse; independent_check.py uses
independently authored stdlib Fraction field arithmetic, convolution,
recurrence reduction and linear-system inverse, checked against a separate
Horner/companion-operator multiplication reference. Neither imports the other's critical logic.
Canonical checks-v1 records committed source snapshots, argv, versions,
both complete stdout/stderr, exit codes and hashes. Their coefficient
checks certify (M); no finite point sample is used to infer the universal
map. The chart proof supplies full geometry, which the finite checker does
not replace. Final semantic review must cover the entire statement.
E1 ONLY is sought for this combined universal argument; no E3 attempt.

### Model map check

#### T117 — the generic quartic-to-cubic pointed isomorphism

2026-09-09. Bounded independently authored companion argument, E1
support subject to semantic review. The task's proposed map, C85/C89
and the preflight were shared inputs; this is not an E3 independence
claim. The source-model coordinate changes and proposed generators are
outside this file's scope. Root's new derivation of them was not read.

##### 1. Exact fields, coefficients and statement

Let \(\rho\) be ANY root of
\[
 h(X)=X^4-4X^3+6X^2+9,\qquad F=\mathbb Q(\rho).
\]
C85 gives that \(h\) is irreducible, that \(F=\mathbb Q(a)\) with
\(\rho=a^2\), and the needed local prime decomposition below.
Write
\[
 q(X)=\frac{h(X)}{X-\rho}=X^3+q_2X^2+q_1X+q_0,
\]
where
\[
 q_2=\rho-4,\qquad q_1=\rho^2-4\rho+6,\qquad
 q_0=\rho^3-4\rho^2+6\rho=-9/\rho.
\]
In particular \(\rho\ne0\) and \(q_0\ne0\).

For \(\lambda=-35\) or \(7\), let \(\mathcal E_\lambda\) denote
the smooth projective model of
\[
 Y^2=\lambda Xq(X),
\]
with chosen origin \(P_0=(0,0)\). Put \(c=\lambda q_0\), which is
nonzero, and set
\[
 A_2=\lambda q_1,\qquad
 A_4=\lambda^2q_0q_2,\qquad A_6=\lambda^3q_0^2.
\]
The cubic model is
\[
 \mathcal W_\lambda:\quad
 V^2=R(U):=U^3+A_2U^2+A_4U+A_6,
                                                        \tag{1}
\]
with origin \(O=[0:1:0]\) on its plane-projective closure.

The formulas
\[
 U=\frac cX,\qquad V=\frac{cY}{X^2},
 \qquad
 X=\frac cU,\qquad Y=\frac{cV}{U^2}                    \tag{2}
\]
give inverse maps on the indicated nonzero-coordinate affine opens.
They extend to mutually inverse pointed \(F\)-isomorphisms of the
complete smooth projective curves. All exceptional points, including
those existing only over quadratic extensions of \(F\), are treated
explicitly below.

##### 2. The affine identities and nonsingularity

For \(X\ne0\), direct substitution gives
\[
 \left(\frac{cY}{X^2}\right)^2
 =\frac{c^2\lambda q(X)}{X^3}
 =R(c/X).
                                                        \tag{3}
\]
Here the equality of constant, \(X^{-1},X^{-2},X^{-3}\) coefficients
uses \(c=\lambda q_0\). Equivalently the polynomial identity
\[
 R(U)=\frac{U^3}{q_0}\,q(c/U)                          \tag{4}
\]
holds after cancellation as a polynomial in \(U\).
Substitution into the inverse formulas of (2) verifies the quartic
equation, and their two compositions are the identity wherever
\(X,U\) are nonzero.

Because \(h\) is irreducible in characteristic zero, it is separable.
The roots of \(q\) are the other three distinct roots of \(h\), none
zero since \(h(0)=9\). Thus \(Xq(X)\) is squarefree. The affine
quartic is smooth: if \(Y\ne0\), its equation has nonzero \(Y\)-derivative;
if \(Y=0\), squarefreeness gives a nonzero \(X\)-derivative.

Equation (4) also proves that the roots of \(R\) are exactly \(c/r\),
where \(r\) runs over the three roots of \(q\). They are distinct
and nonzero. Hence \(R\) is separable, proving smoothness of the
affine cubic by the same derivative test.

The projective equation of (1) in coordinates \([U:V:Z]\) is
\[
 V^2Z=U^3+A_2U^2Z+A_4UZ^2+A_6Z^3.                    \tag{5}
\]
At \(Z=0\) it forces \(U=0\), so \(O=[0:1:0]\) is the ONLY point
at infinity. At \(O\), the derivative with respect to \(Z\) of the
left side minus the right side is 1. Thus (5) is a nonsingular
projective plane cubic.

##### 3. An explicit completion of the quartic

Instead of using the generally singular ordinary plane closure of a
quartic equation, glue its affine chart to the chart
\[
 t=1/X,\qquad z=Y/X^2,\qquad
 z^2=\lambda(1+q_2t+q_1t^2+q_0t^3),                  \tag{6}
\]
on the overlap \(X\ne0,\ t\ne0\). Denote the glued curve by \(C\).
The new geometric points have
\[
 t=0,\qquad z=\pm\sqrt\lambda.                        \tag{7}
\]
They are distinct and smooth, since \(\lambda\ne0\) and the derivative
with respect to \(z\) is \(2z\ne0\). There are no other added points
in this two-chart construction.

The WHOLE chart (6), including \(t=0\), is isomorphic to the affine
chart of (1), by
\[
 (U,V)=(ct,cz),\qquad (t,z)=(U/c,V/c).                \tag{8}
\]
Indeed \(R(ct)=c^2\lambda(1+q_2t+q_1t^2+q_0t^3)\).
The only point of the original quartic not belonging to this second
chart is \(P_0\): the equation at \(X=0\) has exactly \(Y=0\).

We now extend (8) over \(P_0\), rather than asserting without checking
that an affine birational map extends. On the original chart set
\(L(X)=\lambda q(X)\); then \(Y^2=XL(X)\) and \(L(0)=c\ne0\).
On the open \(L(X)\ne0\), the following regular projective formula
defines the extension to (5):
\[
 [U:V:Z]
   =\left[\,Y/L(X):1:XY/(cL(X))\,\right].            \tag{9}
\]
At \(P_0\) its value is \(O\). Away from \(P_0\), both \(X,Y\)
are nonzero on this open, and (9) equals
\([cX:cY:X^2]\), hence agrees with (2) and (8).
These opens cover \(C\): if \(L(X)=0\), then \(X\ne0\), so the
point already belongs to (6).

There is also an explicit regular inverse near \(O\). On the patch
\(V\ne0\) of (5), put \(s=U/V,\ r=Z/V\), and
\[
 D=1-A_2s^2-A_4sr-A_6r^2.
\]
The cubic equation says \(rD=s^3\), and \(D(O)=1\).
On the open \(D\ne0\), define
\[
 X=\frac{cs^2}{D},\qquad Y=\frac{cs}{D}.              \tag{10}
\]
This takes \(O\) to \((0,0)\). If \(s\ne0\) in this open, then
\(r=s^3/D\ne0\), so (10) becomes
\(X=cr/s,\ Y=cr/s^2\), exactly the affine inverse in (2).
If \(s=0\), then \(r=0\), so this is only \(O\).
The inverse on the whole affine cubic is already (8).
Consequently these inverse formulas cover all of (5).

The equations above agree on overlaps and their compositions are
the identity as regular formulas; the equalities from (2) persist in
the displayed regular expressions (9)–(10). Thus they give an actual
\(F\)-isomorphism \(C\simeq\mathcal W_\lambda\), not merely a
function-field identification. In particular \(C\) is projective
because it is isomorphic to the projective cubic (5), and is a
complete smooth model of the original affine quartic. This establishes
the asserted model \(\mathcal E_\lambda\) without relying on an
unverified resolution of a singular plane quartic.

##### 4. All exceptional points and their fields

Over an algebraic closure, the complete correspondence is:

| Quartic point | Cubic point |
|---|---|
| \(P_0=(0,0)\) | \(O=[0:1:0]\) |
| \(t=0,\ z=+\sqrt\lambda\) | \(U=0,\ V=c\sqrt\lambda\) |
| \(t=0,\ z=-\sqrt\lambda\) | \(U=0,\ V=-c\sqrt\lambda\) |
| \(X\ne0\) affine | Formula (2), with \(U\ne0\) |

At affine \(U=0\), equation (1) reads
\[
 V^2=A_6=\lambda^3q_0^2=\lambda c^2.
                                                        \tag{11}
\]
Thus the two points in (11) are defined over exactly the same
quadratic splitting field \(F(\sqrt\lambda)\) as the two quartic
points in (7); they are interchanged by its nontrivial automorphism.
There is no third point at either exceptional fiber. Ordinary
quartic branch points \(q(X)=0,Y=0\) have \(X\ne0\) and are already
covered by (2); they map to \(R(U)=0,V=0\).

For the two specified lambda values, neither is a square in \(F\).
C85 supplies the prime \(Q_7\) with
\[
 (7)=P_7^2Q_7,\qquad e(Q_7/7)=1.
\]
Both \(7\) and \(-35=-5\cdot7\) have
\(\operatorname{ord}_{Q_7}(\lambda)=1\), since \(-5\) is a unit
there. A square in \(F^\times\) has even valuation at every prime,
so this is impossible for either lambda. Here it is the ramification
index which computes the valuation of the rational element 7;
no residue-degree norm weight is being substituted.

It follows that the quartic has NO \(F\)-rational points at infinity,
and the affine cubic has NO \(F\)-rational points with \(U=0\).
All \(F\)-rational points are therefore matched by the simple rule:
\[
 P_0\longleftrightarrow O,\qquad
 \text{all other points}\longleftrightarrow\text{formula (2)}.
                                                        \tag{12}
\]
This is a statement about the complete point sets, not just the
domain of a displayed affine substitution. All formulas and charts
are over \(F\), and the argument transports to every chosen root
\(\rho\) of \(h\).

##### 5. Origin, group law and the rational-X condition

A nonsingular projective plane cubic with the rational point \(O\)
is an elliptic curve. The standard geometric facts used here are
that its genus is one and that on a genus-one curve with chosen
origin the map \(P\mapsto[P-O]\) identifies, over an algebraic
closure, the point group with degree-zero divisor classes. Their source audit belongs to the
separate source record; no rank or generator theorem is being used.

The isomorphism constructed above takes \(P_0\) to \(O\).
It carries divisors and principal divisors to their images under a
curve isomorphism, hence induces an additive isomorphism of the
degree-zero divisor-class groups. Under
\(P\mapsto[P-P_0]\) and \(Q\mapsto[Q-O]\), this says precisely that
the pointed isomorphism respects the elliptic group laws over an
algebraic closure. All maps are defined over \(F\), so they are Galois
equivariant and this conclusion restricts to \(F\)-points. Equivalently,
the usual group law on the quartic is the cubic group law transported
with the prescribed origin. This does not require a separately
guessed addition formula on the quartic.

Negation on the cubic (1) is \((U,V)\mapsto(U,-V)\); the model has
no \(UV\) or \(V\) linear terms. It corresponds exactly to
\((X,Y)\mapsto(X,-Y)\), with \(P_0,O\) fixed and each pair of
geometric infinity/zero-U points exchanged. This assertion concerns
the generic model (1), not any later generalized source model.

The function recovering the ORIGINAL coordinate \(X\) is
\[
 \mathcal X(Q)=
 \begin{cases}
  c/U(Q),&Q\text{ affine},\ U(Q)\ne0,\\
  0,&Q=O.
 \end{cases}                                         \tag{13}
\]
It has value infinity at the two geometric \(U=0\) points. Formula
(10) proves that the value at \(O\) is indeed 0, not infinity or an
undefined \(0/0\). Thus it is the full \(X:C\to\mathbb P^1\)
coordinate map transported to the cubic.

Because (11) has no \(F\)-points, the exact rational-X condition on
\(\mathcal W_\lambda(F)\) is
\[
 Q=O\quad\text{OR}\quad
 \bigl(Q\text{ affine},\ U(Q)\ne0,\ c/U(Q)\in\mathbb Q\bigr).
                                                        \tag{14}
\]
Equivalently the second case requires \(U(Q)\in c\,\mathbb Q^\times\).
It does NOT require \(U(Q)\in\mathbb Q\).
Indeed \(q_0=-9/\rho\notin\mathbb Q\), so \(c\notin\mathbb Q\);
a nonzero rational \(U\) would give a nonrational original \(X\).
When composing with a later source-coordinate change, one must
substitute that change into (13), rather than replace (14) by
“source x-coordinate rational.”

##### 6. Controls, dependencies and handoff scope

Both lambda values were covered separately by the odd-\(Q_7\)-valuation
test; the algebraic formulas hold for either. The endpoints \(X=0\),
the two geometric points over \(X=\infty\), the two affine points
over \(U=0\), and the unique cubic infinity have all been accounted for.
Squarefreeness, nonzero denominators and field of definition were proved.

For the known original coordinate \(X=35/9\), formula (2) necessarily
gives \(U=9c/35\). In the \(\lambda=-35\) branch supplied by C89
this is \(U=-9q_0\), which is nonrational: it is a concrete check
that original rational-X is not rational cubic U. This coordinate
check does not certify any proposed source generator or an additional
point on the other lambda branch.

A wrong scale in the V-formula is genuinely detected: if the correct
nonzero V is multiplied by 2 while U is unchanged, the residual of
\(V^2-R(U)\) becomes \(3V^2\ne0\). The complete map identities
(3)–(4), not agreement of elliptic invariants or a finite point sample,
establish the universal model identification.

No computational experiment or code framework was needed. Mathematical
verdict: GO for the generic smooth/projective pointed isomorphism,
all exceptional fibers and the rational-X criterion, using C85 and
the stated standard genus-one/divisor-class facts. No gap was found.
Root's explicit change to the printed source equations, checks of
the five proposed points and their inverses, subsequent rank/basis
questions and rational-X completeness are not certified here.
Only this owned file was changed; old artifacts, other authors' work,
Git and controller state were preserved.

### Independent check

#### T117 — independent exact arithmetic check

2026-09-09. Independent checker author. Scope: two fixed model changes,
five proposed source points, their generalized inverses, and the two literal
ordinates in the additional printed X=35/9 display. No rank, independence,
saturation, torsion-generation, basis, rational-X census or Beal claim.

##### Result

Both source model equations pass the complete coordinate-change identities.
All five proposed points lie on their respective source equations; all five
generalized inverses do too. Their transformed cubic and recovered quartic
equation residuals vanish. Every deliberately perturbed point has a nonzero
residual, and perturbed map coefficients are rejected.

The additional printed positive ordinate lies on E2 and recovers X=35/9.
The literal negative ordinate does **not** lie on E2. For the residual

    y²+a1*x*y+a3*y-x³-a2*x²-a4*x-a6,

its exact nonzero value is

    (20187+26325*r-17857*r²+3649*r³)/98.

Both displayed x coordinates nevertheless recover X=35/9. The correct
generalized inverse of the positive point has the same x coordinate and y

    (-5805+24048*r-11725*r²+2692*r³)/588,

not the literal negative of the printed positive y. This corrected inverse
has zero equation residual and transforms by (U,V) -> (U,-V).
These facts distinguish a source ordinate error from failure of the model
isomorphism or of any of the five proposed basis-point memberships.

##### Independence and arithmetic

The checker uses only the Python standard library. Its field elements are
four `Fraction` coordinates in the ordered basis (1,r,r²,r³), reduced using

    r⁴=4r³-6r²-9.

Multiplication is polynomial convolution followed by descending substitution
of that relation. Inversion independently solves the four-dimensional
multiplication system by exact rational Gaussian elimination and verifies
the resulting inverse by multiplication. A separate Horner/companion-operator
implementation is the small multiplication reference. No SymPy, PARI, Sage,
producer code, producer arithmetic functions or floating-point arithmetic
is imported or used for any mathematical decision.

The accepted irreducibility/degree statement from C85 supplies that this
quotient is a field and that its four coordinates are independent over Q.
The checker does not select a real or complex embedding. Thus a zero residual
is an exact identity for any root of the specified irreducible polynomial.

Inputs are the independently transcribed source data and proposed coordinate
certificate, not trusted arithmetic outputs. Rational strings, basis order,
the defining polynomial, both model labels, five point labels, the two
additional ordinate labels, and the exact lambda values are checked.

##### Identities checked

In ascending order, q has coefficients

    q0=r³-4r²+6r, q1=r²-4r+6, q2=r-4, q3=1.

Polynomial multiplication checks (X-r)q=h and r*q0=-9. In particular q0
is nonzero. For each lambda=-35,7 set

    kappa=lambda*q0,
    A=lambda*q1, B=lambda²*q0*q2, C=lambda³*q0².

The checker verifies both denominator-cleared identities for the mutually
inverse substitutions

    U=kappa/X, V=kappa*Y/X²;
    X=kappa/U, Y=kappa*V/U².

The cubic is V²=U³+A*U²+B*U+C. Its exact cubic discriminant is checked
nonzero for both lambda values. All inversion and coordinate scales are
checked nonzero before division.

The certificate has

    u=(-9+9r+r²-r³)/6, t=6-5r+4r²-r³,
    shift_E2=84-64r+25r²-4r³,
    shift_E4=-15+5r+6r²-3r³.

The checker verifies t=u² and a1=0 in both source models, then checks all
four coefficients in F of the polynomial identity

    u^6*(x³+a2*x²+a4*x+a6+a3²/4)
      = (t*x+shift)³+A*(t*x+shift)²+B*(t*x+shift)+C.

This establishes the exact arithmetic of

    U=t*x+shift, V=u³*(y+a3/2),
    x=(U-shift)/t, y=V/u³-a3/2.

Both inverse expressions recover every tested point exactly. The original
quartic coordinate is kappa/(t*x+shift), not the Weierstrass x coordinate.
None of the five proposed source points has rational recovered X; the
additional positive point and its generalized inverse have X=35/9.

##### Exceptional fibers and the origin

No U=0 division is performed. For x0=-shift/t the checker verifies

    x0³+a2*x0²+a4*x0+a6+a3²/4 = C/u^6,
    C/kappa²=lambda.

Thus this fiber is retained as the quartic infinity fiber with squared
infinity coordinate lambda; the calculation does not assert that a square
root of lambda belongs to F. Its points may be considered over an algebraic
closure. The source-to-cubic projective linear map

    [x:y:z] -> [t*x+shift*z : u³*(y+a3*z/2) : z]

has nonzero determinant t*u³ and fixes O=[0:1:0]. Both projective equation
residuals at the corresponding origin coordinates are checked zero.

Here is the exact local argument for the reported value X(O)=0, rather than
an evaluation of 0/0. In the source chart with projective y=1, write local
coordinates xi,zeta. Since a1=0 the equation rearranges as

    zeta*L=xi³,
    L=1+a3*zeta-a2*xi²-a4*xi*zeta-a6*zeta².

At O, L=1 is a unit. Consequently

    X=kappa*zeta/(t*xi+shift*zeta)
     =kappa*xi²/(t*L+shift*xi²).

The final denominator has nonzero value t at O, proving regular extension
there with value zero. At the original quartic point (0,0), the X-derivative
of Y²-lambda*X*q(X) is -kappa, also nonzero. The universal projective map and
exceptional-point argument remain part of the separately reviewed E1 proof;
these exact arithmetic checks are not a kernel-checked universal theorem.

##### Controls and commands

The final source passes 500 field, polynomial, cubic-discriminant and
generalized-inverse controls. These include all 81 coefficient vectors in
{-1,0,1}^4 against five multiplication references, all 80 nonzero vectors'
inverses, the explicit inverse of r, and a generalized Weierstrass toy model
with both a1 and a3 nonzero. The toy rejects ordinary y-negation and omission
of either coefficient. Nonrational inputs and zero inversion are rejected.

Fifteen additional certificate controls reject zero/inconsistent scales,
both shifted coefficients, altered a3, nonzero a1, the wrong lambda, the
wrong field polynomial, a missing model and a floating-point coefficient.
The simultaneous mutation u -> 2u, t -> 4t preserves t=u² but is rejected
by the actual cubic identity. The valid alternative u -> -u is accepted.
Point perturbations and both nonzero shift-perturbation residual vectors
are included in the JSON output, not merely counted.

Both development commands ran under CPython 3.12.3, with empty stderr and
exit code 0, using only the standard library:

```text
timeout --signal=TERM --kill-after=5s 120s /usr/bin/python3 -I -B artifacts/m2/t117-elliptic-model-bridge-v1/independent_check.py --self-test
timeout --signal=TERM --kill-after=5s 120s /usr/bin/python3 -I -B artifacts/m2/t117-elliptic-model-bridge-v1/independent_check.py --source artifacts/m2/t117-elliptic-model-bridge-v1/source-data.json --certificate artifacts/m2/t117-elliptic-model-bridge-v1/certificate.json
```

Working directory is `/home/piotr/Projekty/Beal/beal-codex-orchestrator`.
The full development calculation took approximately 0.15 seconds; timing
is operational information only. The parent-owned canonical runner records
the committed source, exact argv, versions, full JSON stdout, stderr and
exit status. No separate final logs are claimed by this development note.

Input/source SHA-256:

| File | SHA-256 |
|---|---|
| independent_check.py | 7b54b88465523bdfb8cdc430ad9861e2ebe449c326647c02000b23cd2c46c0ec |
| source-data.json | 12a4765896e9242d9651138baf5bbfef28c4401457065b72db98c2627b552ef0 |
| certificate.json | df170995a2882c002c182987b93ce0806ca341fc61af61bd2cff29ed9f596fbb |

The checker-author subtask and bounded development computations succeeded;
T117/P36 acceptance remains parent-controlled. These results support the
E1 model-bridge proof and the exact source-data diagnostic only. No E3
attempt is made. No state, producer, source transcription, certificate,
installed library or historical artifact was edited by this author.

### Sources

#### T117 — primary model and point transcription

Source verification only, checked 2026-09-09. The companion JSON is literal
source data, not a membership, isomorphism, minimality, or basis certificate.

##### Dahmen–Siksek source

Sander R. Dahmen and Samir Siksek, *On the generalized Fermat equation
x^5+y^3=z^7*, July 2024 author working paper,
[author PDF](https://few.vu.nl/~sdn249/GFE357.pdf), 28 pages. No claim about
subsequent publication or latest completeness is made. Live PDF bytes match
the unchanged archive `artifacts/m2/t103-putz-357-source-v1/GFE357.pdf`:

`8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`.

The unnumbered displays in the proof of Lemma 5.2 give E2 on printed p15,
its three proposed basis points on p16, and E4 with two proposed basis points
on p16; printed and one-based PDF page numbers agree. All were transcribed
visually into `source-data.json`. Here the source's theta is the quartic root
of `h=X^4-4X^3+6X^2+9`, renamed rho, and the coefficient field is Q(rho).

Source assertions: the smooth models of `Y^2=-35Xq(X)` and `Y^2=7Xq(X)`,
`q=h/(X-rho)`, map respectively to E2 and E4, sending (0,0) to infinity.
The subsequent ranks, bases, torsion, and Chabauty conclusions are NOT
accepted here. No positivity, integral primitivity, or congruence condition
belongs to these model identities; they are over this characteristic-zero
field. No supporting computation or script is imported.

##### Encoding and interpretation cautions

The JSON uses rational strings in ascending basis `[1,rho,rho^2,rho^3]`.
Each model's `a_invariants` is ordered `[a1,a2,a3,a4,a6]` for
`y^2+a1*x*y+a3*y=x^3+a2*x^2+a4*x+a6`. Both a1 entries really are zero.
The factor 1/6 applies to each whole a2, a4, a6 numerator, not to a3:
`a3(E2)=3-3rho`, `a3(E4)=-15+4rho^2-rho^3`.

The five objects in `models.*.points` are exactly the displayed proposed
generators. The two entries under `additional_printed_points.E2` separately
encode the literal plus and minus ordinates in the later p16 display,
whose claimed quartic preimage has X=35/9. Neither entry is silently
corrected. Generalized Weierstrass inversion is
`(x,y) -> (x,-y-a1*x-a3)`, not literal `(x,-y)`; this follows from the
quadratic in y and the line-intersection group law. In particular, one
should test both printed ordinates independently. Source transcription
alone does not decide either residual or reject the surrounding theorem.

The rational-X condition in that discussion is the original quartic
coordinate composed with the inverse model map. It is NOT the assertion
that the Weierstrass x-coordinate is rational. The earlier generic cover
scaling discrepancies are recorded in the unchanged T116 source memo;
no formula from them is presumed correct here.

##### Standard geometric bridges

1. [Stacks Project, Lemma 53.2.2, tag 0BXZ](https://stacks.math.columbia.edu/tag/0BXZ),
   Section 53.2, *Curves and function fields*: over any field k, for a
   normal curve X and proper variety Y, rational maps X to Y correspond
   uniquely to morphisms. This is the live online reference checked on
   the date above; no particular repository revision or archived HTML
   bytes are pinned. Application/inference: a birational map and inverse
   between smooth projective curves extend uniquely, and their composites
   are identities since this holds on a dense open. Normality/properness
   concern the smooth models, not a potentially singular plane closure.

2. J. S. Milne, *Elliptic Curves*, second edition, World Scientific, 2021,
   [author PDF](https://www.jmilne.org/math/Books/EC2.pdf), Chapter II,
   Proposition 1.5 and paragraph 1.6, printed p49, one-based author-PDF
   p54. The current author file has 241 PDF pages; these locators refer
   to that file, not pagination inferred from the publisher's extent.
   Live SHA-256:

   `646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee`.

   For elliptic curves over a field k, an isogeny induces a homomorphism
   on algebraic-closure points (1.5), and on points over every extension
   field K/k (1.6). Here the necessary hypothesis is a nonconstant regular
   map sending O to O'. The definition line preceding 1.5 renders the
   ill-typed `phi(O)=phi(O')`; the point condition used in its Picard-group
   diagram is `phi(O)=O'`. No use is made of that erroneous extra phi.
   A pointed curve isomorphism and its inverse therefore give a group
   isomorphism. This is the only application intended; the task must still
   prove nonsingularity, the map, inverse, and origin behavior. The public
   PDF was read and hashed but not added to the project archive.

##### Source handoff scope

GO for exact transcription and the stated standard bridges. No access gap
remains for the requested displays. Membership and model residuals belong
to the separate proof and independent checker; they were not computed by
this source author. Printed minimality, Mordell–Weil basis/saturation and
rational-X completeness remain unverified source assertions, not T117
premises or conclusions. The JSON preserves the printed data even when a
separate exact calculation may identify an erratum.

<a id="s118"></a>

## 118. Elliptic independence

Statements and finite conclusions

**C91.** For ANY root rho of h(T)=T^4-4T^3+6T^2+9 and F=Q(rho), let E2,E4 and their ordered point lists (P1,P2,P3),(P1,P2) be EXACTLY the smooth projective source models and points of C90, pinned by source-data.json SHA256 12a4765896e9242d9651138baf5bbfef28c4401457065b72db98c2627b552ef0 and fully reproduced in the T118 proof. For each model, every F-point killed by a positive integer is the identity O. For EVERY integer coefficient list of the appropriate length, sum n_i P_i=O implies every n_i=0. Hence dim_Q(E2(F) tensor_Z Q)>=3 and dim_Q(E4(F) tensor_Z Q)>=2. No rank equality, full basis, complete saturation, rational-original-X census, H or Beal conclusion.

### Proof and certificate

#### T118 — torsion-free groups and independent displayed points

2026-09-09. Full E1 working argument, with an exact finite certificate.
E2 and E4 below are curve labels, not evidence levels. Acceptance is
recorded separately in verification.md after the canonical run and review.

##### 1. Exact statement and inputs

For ANY root rho of h(T)=T^4-4T^3+6T^2+9, put F=Q(rho).
Use the smooth projective completions of the following equations, with
identity O=[0:1:0] and convention

    y²+a3*y=x³+a2*x²+a4*x+a6.

For E2:

    a2=(-2rho³+5rho²-12rho+57)/6
    a3=-3rho+3
    a4=(31rho³+110rho²-1299rho+3114)/6
    a6=(2509rho³-10861rho²+16341rho+5445)/6
    P1=((-rho³+7rho²-12)/3, (13rho³-63rho²+83rho+29)/2)
    P2=((-5rho³+26rho²-69rho+12)/6, (-8rho³+39rho²-90rho+41)/2)
    P3=((82rho³+345rho²-3078rho+5013)/81,
        (-16906rho³+208815rho²-683064rho+846999)/1458).

For E4:

    a2=(-5rho³+17rho²-21rho+21)/6
    a3=-rho³+4rho²-15
    a4=(-11rho³+32rho²-63rho+108)/6
    a6=(-95rho³+338rho²-399rho-378)/6
    P1=((2rho³-8rho²+11rho-7)/4, (37rho³-121rho²-15rho+507)/48)
    P2=((2rho³-8rho²+12rho-3)/3, (rho³-4rho²-rho+20)/2).

The claim is: for each of these groups, EVERY point killed by a positive
integer is O; and for EVERY integer coefficient list (n1,n2,n3), respectively
(n1,n2), a zero sum of the displayed points implies ALL coefficients zero.
Consequently their ranks, defined as dim_Q(E(F) tensor_Z Q), are at least
3 and 2. No positivity or primitivity constraint is imposed on points or
integer coefficients. This is not a generalized Fermat solution census.

Direct accepted dependencies are C85/E1 (h irreducible and the local
linear/cubic decomposition at 3) and C90/E1 (the exact smooth models,
displayed point memberships and pointed isomorphisms). The fixed literal
input is ../t117-elliptic-model-bridge-v1/source-data.json, SHA256
12a4765896e9242d9651138baf5bbfef28c4401457065b72db98c2627b552ef0.
C90's additional input dependencies remain those in its accepted package;
this proof does not import a source assertion about torsion, rank or bases.

##### 2. Every selected row defines an actual global reduction homomorphism

For each row (p,r) below, exact trial division establishes p prime and
direct substitution gives h(r)=0, h'(r)!=0 modulo p. All p are greater
than 7. Hensel's lemma gives a root r_tilde in Z_p lifting r. Irreducibility
of h makes rho -> r_tilde a unital field embedding F -> Q_p. It exists
for every abstract choice of rho: realize F as Q[T]/(h). The image contains
Q, dense in Q_p, so its completion is Q_p, not an unstated ramified extension.
The two occurrences of the same (p,r) for different curves use the same
field place but different elliptic groups.

Each model coefficient and displayed coordinate is evaluated by its exact
rational coefficients and powers of r_tilde. Every denominator is prime
to p (checked directly); hence these elements lie in Z_p and their residues
are exactly the listed coefficients and points. Integrality alone is not
enough: each listed reduced discriminant Delta is also NONZERO.

To apply the precise short-equation reduction theorem, put

    X=x+a2/3, Y=y+a3/2,
    A=a4-a2²/3,
    B=a6+a3²/4-a2*a4/3+2*a2³/27.

Direct substitution gives Y²=X³+A*X+B. At our primes this change and its
inverse are integral, fix O, have homogeneous determinant 1, and commute
with reduction. The generalized discriminant is the same
-16(4A³+27B²); it is nonzero modulo p by the checked table. Thus the
reduced projective cubic is smooth, including at infinity.

For ANY projective Q_p-point, scale homogeneous coordinates into Z_p with
at least one unit. Reducing gives a point; two such primitive representatives
differ by a Z_p-unit, so the point is well-defined. Arbitrary global points
need not have integral affine coordinates. Good reduction makes every
point lie in the nonsingular-reduction subgroup, so we obtain a homomorphism

    phi_(p,r): E(F) -> E(Q_p) -> G_(p,r)=Ebar(F_p).

The first arrow is injective. The second is injective on m-torsion for
EVERY m prime to p, because its kernel has no such torsion. No injection
on p-primary torsion, or on the full infinite group, is asserted.

The exact primary bridges are Milne, Elliptic Curves, second edition2021:
I Theorem2.12 p23 and Theorem2.5(b) p21; II Theorem2.4(a) p52;
II §4 pp62–64, Theorem4.1 and Corollary4.2(a), with the p!=2,3 caveat
in Remark4.3 p65. The complete hypothesis audit and unchanged source PDF
are in sources.md. No minimality, GRH or rank hypothesis is used.

##### 3. Complete finite certificates

The canonical certificate is checks-v1/certificate.json; full-discovery-v1.json
is its earlier development candidate. The independent checker enumerates
ALL pairs in F_p² satisfying the reduced equation, adds O (JSON null),
and recomputes all doubles and combinations by an independently written
line/tangent law. Source inversion is (x,-y-a3), not (x,-y).

The following rows contain (a1,a2,a3,a4,a6), reduced points in source order,
the full group order N and the number D of distinct doubles. a1 is zero.

| Model,row | p,r | Reduced a | Reduced point list | Delta | N | D |
|---|---|---|---|---|---|---|
| E2,0 | 17,2 | (0,9,14,8,14) | (14,15),(1,2),(2,12) | 13 | 19 | 19 |
| E2,1 | 23,9 | (0,0,22,4,7) | (11,22),(10,4),(3,1) | 15 | 30 | 15 |
| E2,2 | 53,40 | (0,43,42,45,28) | (45,11),(47,22),(1,23) | 30 | 64 | 32 |
| E2,3 | 73,6 | (0,65,58,47,30) | (8,59),(55,63),(68,18) | 20 | 88 | 44 |
| E4,0 | 17,2 | (0,4,10,15,16) | (4,0),(13,5) | 15 | 17 | 17 |
| E4,1 | 23,9 | (0,8,17,8,18) | (7,9),(6,1) | 22 | 30 | 15 |
| E4,2 | 53,40 | (0,9,49,31,40) | (10,46),(28,11) | 50 | 44 | 22 |

A mask is the integer sum of 2^(i-1)*ai, with ai in{0,1}; bit zero means
P1. The following sums are outside the COMPLETE 2G of their specified row:

| Model | Mask | Combination | Witness row | Reduced sum |
|---|---|---|---|---|
| E2 | 1 | P1 | 1 | (11,22) |
| E2 | 2 | P2 | 2 | (47,22) |
| E2 | 3 | P1+P2 | 1 | (4,13) |
| E2 | 4 | P3 | 1 | (3,1) |
| E2 | 5 | P1+P3 | 2 | (7,33) |
| E2 | 6 | P2+P3 | 1 | (13,22) |
| E2 | 7 | P1+P2+P3 | 3 | (22,4) |
| E4 | 1 | P1 | 1 | (7,9) |
| E4 | 2 | P2 | 2 | (28,11) |
| E4 | 3 | P1+P2 | 1 | (20,8) |

These are all seven/three nonzero masks, not a subset chosen after dropping
a failed mask. The machine certificate records the full point/double sets
and all 37 combination sums across all seven rows, not only the ten witnesses.
O is a double and cannot certify nonmembership. All binary-sum membership
booleans are recalculated from the exact full doubled sets.

PARI ellcard/elladd/ellmul produce candidates, with a completed-square
point enumeration as a cross-check. The separate stdlib checker enumerates
Fp² and implements generalized line/tangent addition and Euclidean inverses;
it imports no producer, CAS or T117 arithmetic code. Its small reference
enumerates slopes and uses synthetic division of intersection polynomials.
Five producer and1204 independent controls include genuine singular,
2-torsion, dependent-list, missing-double and cross-characteristic cases.
See independent-check.md and boundary-controls.md for scope and logs.

Only SELECTED rows need to be complete finite elliptic groups. The checker
does not certify exhaustive discovery of every place up to251, and the
proof does not require such an assertion. A positive witness is enough.

##### 4. Every finite torsion order is excluded

If a nonidentity point has finite order n, it has a multiple of prime
order ell dividing n. At a good place of characteristic p!=ell, the
cyclic subgroup injects, so ell divides N by Lagrange's theorem.

For E2, row0 has p=17,N=19. It excludes every prime ell outside{17,19}.
Row1 has p=23,N=30, with neither17 nor19 dividing30, so it excludes
both remaining primes at a DIFFERENT characteristic. Therefore E2(F)
has no nonidentity torsion point of ANY order.

For E4, row0 has p=17,N=17 and excludes every prime ell!=17.
Row1 has p=23,N=30, so it excludes17 too. Thus E4(F) is torsion-free.

The candidate set is prime_factors(N0) UNION{p0}; the residue characteristic
must be added even if it does not divide N0. Coprime orders alone would
not justify the deduction from the stated prime-to-p injection theorem.
No finite generation theorem or bounded list of possible torsion orders
was needed. In particular multiplication by2 is injective in both groups.
Indeed the odd group orders at17 alone already exclude2-torsion.

##### 5. Separate algebraic no-2-torsion check

There is also a proof independent of these finite rows, detailed in
group-argument.md. C85 gives F tensor_Q Q3 = Q3 x L, where L is a
cubic field. Write rho tensor1=(r,s). Since rho generates the tensor
algebra, s generates L, so its minimal polynomial f is irreducible cubic
and h=(T-r)f. Projection gives an injective embedding iota:F->Q3,
with iota(rho)=r. Thus for q=h/(T-rho), iota(q)=f, proving q irreducible
over F and in particular rootless over F.

C90's pointed model W_lambda for lambda=-35 or7 has

    V²=R_lambda(U),
    R_lambda(U)=(U³/q0)*q(lambda*q0/U),
    q0=-9/rho!=0, R_lambda(0)=lambda³*q0²!=0.

The formula is a polynomial identity after cancellation. A nonidentity
2-torsion point would have V=0 and a nonzero U root of R_lambda,
giving the forbidden F-root lambda*q0/U of q. C90 transports this fact
to both source curves. This uses only ONE embedding F->Q3, not all
conjugates landing there. It covers any chosen abstract rho and confirms
the no-2-torsion premise without any source assertion of a group order.

##### 6. All integer relations, not only binary relations

Suppose sum ni*Pi=O with integers ni not all zero. Let k be the minimum
2-adic valuation of its nonzero coefficients. Write ni=2^k*bi, with
at least one bi odd. Multiplication by2^k is injective by Section4
(or independently Section5), so sum bi*Pi=O.
Write bi=ai+2ci with ai in{0,1}, ci inZ. This also covers negative
and zero coefficients. The mask a is nonzero. For EVERY reduction row,

    sum ai*phi(Pi)=-2*sum ci*phi(Pi) belongs to 2G.

But the row witnessing this particular mask in Section3 has its sum
outside2G, a contradiction. Thus all integer relations are trivial,
without any bound on coefficients, height or number of group elements.

The subgroup generated by the fixed list is consequently isomorphic to
Z³ or Z². Tensoring its injection with Q preserves injectivity (localization
is exact), giving the stated rank lower bounds. The main independence
argument does not assume finite generation or a full Mordell–Weil basis.

##### 7. Deliberate boundary

This proves torsion-freeness and independence of exactly these lists.
It does NOT prove rank equality, finite index of the generated subgroup,
a full basis, odd-prime or complete saturation, or the complete rational-X
point census needed for H. Failed witness discovery would not prove
dependence. The source claim of full bases is not accepted by this result.
The two source curves' original-X functions remain those of C90; rational
source x and rational original X must not be confused. No H or Beal
conclusion, GRH condition, E3 acceptance or formal proof is asserted.

### Group argument

#### T118 — the group-theoretic bridge for reduction certificates

2026-09-09. Independently authored E1 proof companion, not an E3
independence claim. C85, C90, the proposed criterion and preflight
were shared inputs. No computation was performed for this file.
Only this new owned file is edited; other files and operational
state are preserved.

The no-2-torsion result below is unconditional from C85/C90. The
independence and full-torsion arguments are exact implications from
specified finite certificates. This file does NOT assert that those
finite witnesses have been produced or checked; root's producer,
separate checker and final package review must supply that premise.

##### 1. Precise objects and accepted inputs

Let \(\rho\) be ANY root of
\[
 h(X)=X^4-4X^3+6X^2+9,\qquad F=\mathbb Q(\rho).
\]
C85 supplies the irreducibility of \(h\), the fact that \(\rho\)
generates \(F\), and the decomposition of \(\mathbb Q_3\)-algebras
\[
 F\otimes_{\mathbb Q}\mathbb Q_3
        \simeq\mathbb Q_3\times L,\qquad [L:\mathbb Q_3]=3,
                                                        \tag{1}
\]
where \(L\) is a field. Set
\[
 q(X)=h(X)/(X-\rho),\qquad q_0=q(0)=-9/\rho\ne0.
\]
C90 supplies pointed \(F\)-group isomorphisms from the exact source
curves \(E_2,E_4\) to
\[
 W_\lambda:\quad V^2=R_\lambda(U),\qquad
 \lambda=-35,\ 7,
\]
respectively, with identity \(O=[0:1:0]\), and the identity
\[
 R_\lambda(U)=\frac{U^3}{q_0}\,
                  q\!\left(\frac{\lambda q_0}{U}\right),
 \qquad R_\lambda(0)=\lambda^3q_0^2\ne0.              \tag{2}
\]
Equation (2) is a polynomial identity after cancellation.
The curves are smooth. C90 also proves membership of the fixed
three source points on \(E_2\) and two on \(E_4\), but not their
independence or any rank bound.

The other standard bridge used below is good reduction: an elliptic
curve over the completion at a finite place with good reduction has
a group homomorphism to the residue elliptic curve, and reduction is
injective on torsion of order prime to the residue characteristic.
The source record is responsible for its exact primary locator and
hypotheses. Neither injection on residue-characteristic torsion nor
full torsion injection is silently assumed.

##### 2. Full no-2-torsion lemma, with the embedding justified

Under (1), write \(\rho\otimes1=(r,s)\). Because \(F=\mathbb Q[\rho]\),
the algebra \(F\otimes\mathbb Q_3\) is generated over \(\mathbb Q_3\)
by \(\rho\otimes1\). Projection to either factor preserves generation.
In particular
\[
 \mathbb Q_3[s]=L.
\]
Thus the minimal polynomial \(f\) of \(s\) over \(\mathbb Q_3\)
is irreducible of degree three. The other projection is \(r\in\mathbb Q_3\),
with minimal polynomial \(X-r\). These two polynomials are coprime.
The minimal polynomial of \((r,s)\) is their product, of degree four.
Since \(h\) is monic of degree four and annihilates \((r,s)\), we obtain
\[
 h(X)=(X-r)f(X)\quad\text{in }\mathbb Q_3[X].          \tag{3}
\]

The composition
\[
 \iota:F\longrightarrow F\otimes\mathbb Q_3
             \longrightarrow\mathbb Q_3
\]
with the linear projection is a unital field homomorphism, hence
injective. It sends \(\rho\) to \(r\). Applying \(\iota\) to the
COEFFICIENTS of \(q\) therefore gives
\[
 \iota(q)=h(X)/(X-r)=f(X).
\]
Consequently \(q\) is irreducible over \(F\): a nonconstant factorization
over \(F\) would remain one over \(\mathbb Q_3\) after this embedding.
In particular \(q\) has no root in \(F\).
Only this one specified embedding is needed; no claim that all four
embeddings of \(F\) land in \(\mathbb Q_3\) is being made.

On \(W_\lambda\), negation is \((U,V)\mapsto(U,-V)\).
In characteristic zero, a nonidentity point killed by 2 is therefore
an affine point with \(V=0\), hence an \(F\)-root \(U\) of
\(R_\lambda\). By (2), such a root is nonzero and would give the
\(F\)-root \(\lambda q_0/U\) of \(q\). This is impossible.
The identity itself is retained. The pointed isomorphisms of C90 imply
\[
 E_2(F)[2]=\{O\},\qquad E_4(F)[2]=\{O\}.              \tag{4}
\]
This argument covers both lambda values and every allowed choice of
\(\rho\). By repeated application of (4), no nonidentity point on
either curve is killed by \(2^j\) for any \(j\geq1\).

This is a new deduction from accepted field/model inputs, not an
import of a source torsion assertion. It uses no finite prime sample
and no assertion about the full Mordell–Weil group.

##### 3. Abstract criterion covering EVERY integer relation

Let \(A\) be any abelian group with \(A[2]=\{0\}\), and let
\(P_1,\ldots,P_r\in A\). Let
\(\phi_j:A\to G_j\) be group homomorphisms to finite abelian groups.
Suppose the following finite condition holds:
\[
 \begin{gathered}
 \text{for EVERY }a=(a_1,\ldots,a_r)\in\{0,1\}^r\setminus\{0\},\\
 \text{there exists }j\text{ such that }
       \sum_i a_i\phi_j(P_i)\notin2G_j.              \tag{5}
 \end{gathered}
\]
Then \(P_1,\ldots,P_r\) are \(\mathbb Z\)-linearly independent.

Proof: suppose \(\sum_i n_iP_i=0\) for integers \(n_i\), not all zero.
Let \(k\) be the smallest 2-adic valuation among the nonzero \(n_i\).
Write \(n_i=2^k b_i\), with \(b_i\in\mathbb Z\) and at least one
\(b_i\) odd. Since multiplication by 2 on \(A\) is injective, so
is multiplication by \(2^k\). Hence
\[
 \sum_i b_iP_i=0.                                   \tag{6}
\]
Write \(b_i=a_i+2c_i\), where \(a_i\in\{0,1\}\) and \(c_i\in\mathbb Z\).
This includes negative and zero coefficients. At least one \(a_i=1\).
Applying any \(\phi_j\) to (6) gives
\[
 \sum_i a_i\phi_j(P_i)=-2\sum_i c_i\phi_j(P_i)\in2G_j,
\]
contradicting (5) for that nonzero mask. This proves the assertion
for all integer coefficients, without a size bound or finite-to-infinite
inference left implicit.

Equivalently, (5) says that the combined map
\[
 \mathbb F_2^r\longrightarrow\prod_j G_j/2G_j
\]
defined by the points has zero kernel. It can be checked without
choosing bases of the quotients or computing discrete logarithms.
For \(r=3\) it requires all seven nonzero masks; for \(r=2\), all three.
There is no need for the original reduction map to be injective on
the whole group \(A\). Finite generation of \(A\), a rank upper bound,
heights and absence of odd-order torsion are not needed for this lemma.

The identity has not been discarded. If some \(P_i=0\), its singleton
mask fails (5). Also \(0=2\cdot0\) always belongs to \(2G_j\); a sum
reducing to the identity can never witness nonmembership in \(2G_j\).

##### 4. Applying the criterion to genuine finite reductions

For either source curve, choose finite places \(\mathfrak p_j\)
at which its integral model has good reduction. Reduction gives
\[
 \phi_j:E(F)\longrightarrow
             G_j=\widetilde E(k_{\mathfrak p_j}),
\]
a homomorphism on the COMPLETE elliptic group, including the identity.
For the selected places in the preflight, all residue characteristics
are at least 11. Coefficient and displayed-point denominators must
be units at the selected place, its stated residue map must be valid,
and the reduced Weierstrass discriminant must be nonzero.
These are finite certificate obligations, not assumptions supplied
by a root of the field polynomial alone.

The certificate must enumerate the entire finite point group \(G_j\),
with its identity, and determine the COMPLETE set
\[
 2G_j=\{\,2Q:Q\in G_j\,\}.
\]
Doubling only the proposed generators or a sampled subgroup is not
enough. For each nonzero mask the recorded witness must be an actual
reduced point sum outside this complete set. A checker must reject
nonpoints, singular reductions, invalid residue maps, missing doubles
and incorrect treatment of the identity or vertical tangents.

For these source models, the inverse in their original coordinates
is \((x,-y-a_3)\), not generally \((x,-y)\).
The finite checker may instead complete the square at the selected
odd characteristics and use the equivalent short-y form; the shift
and its inverse must be accounted for.

Once those finite conditions hold for the fixed lists, (4) and
Section 3 prove independence of the three \(E_2\) points and the two
\(E_4\) points. These are rank LOWER bounds three and two only.
No rank equality, full basis, odd-prime or complete saturation follows.
An unsuccessful bounded search for witnesses proves neither dependence
nor that the subgroup has even index.

##### 5. Exact prime-by-prime exclusion of all torsion

Let \(\mathfrak p_1,\ldots,\mathfrak p_s\) be good places, with
residue characteristics \(p_j\) and exact finite group orders
\[
 N_j=\#\widetilde E(k_{\mathfrak p_j}).
\]
The following condition suffices for \(E(F)\) to be torsion-free:
\[
 \text{for EVERY rational prime }\ell,\text{ there exists }j
       \text{ with }p_j\ne\ell\text{ and }\ell\nmid N_j.   \tag{7}
\]
Indeed, if a point had finite order \(n>1\), choose \(\ell\mid n\).
A suitable multiple of that point has exact order \(\ell\).
At a place witnessing (7), its order is prime to the residue
characteristic, so reduction is injective on that cyclic subgroup.
Its image would have order \(\ell\), forcing \(\ell\mid N_j\),
a contradiction. This excludes EVERY finite order, not just orders
tested in a finite range. It does not need Mordell–Weil finiteness.

Condition (7) has a finite exact implementation. Fix one good place
\(\mathfrak p_1\). Any possible prime-order point must have prime
order in the finite set
\[
 \{\text{prime divisors of }N_1\}\ \cup\ \{p_1\}.
                                                        \tag{8}
\]
For \(\ell\ne p_1\), this follows from injection at \(\mathfrak p_1\);
the prime \(p_1\) must be ADDED even if it does not divide \(N_1\).
Check for each candidate in (8) a good place of different residue
characteristic whose order is not divisible by that candidate.
Places with at least two distinct residue characteristics permit
these cross-characteristic exclusions. No assertion about full
torsion injectivity at \(p_j\) is required.

For two good places of DISTINCT residue characteristics \(p_1,p_2\),
a useful sufficient certificate is
\[
 \gcd(N_1,N_2)=1,\qquad p_1\nmid N_2,\qquad p_2\nmid N_1. \tag{9}
\]
For primes different from \(p_1,p_2\), the gcd handles (7).
For \(\ell=p_1\) only the second place may be used, and conversely
for \(\ell=p_2\). The two cross conditions in (9) are therefore not
optional consequences of the gcd. More places may satisfy (7)
without arranging (9) for any particular pair.

This full-torsion argument is logically separate from independence:
the latter already follows from the no-2-torsion lemma plus (5).
All numerical \(N_j\), primality facts, residue maps and good-reduction
checks must come from the verified finite package. None is asserted
for \(E_2,E_4\) merely by this abstract argument.

##### 6. Genuine counter-controls and their exact scope

**Omitting no-2-torsion invalidates relation division.**
Take \(E/\mathbb Q:y^2=x^3-x\) and \(T=(0,0)\), a nonidentity
point with \(2T=O\). The discriminant is 64, so reduction at 3 is good.
Over \(\mathbb F_3\), the full group consists of
\[
 O,\quad(0,0),\quad(1,0),\quad(2,0).
\]
All three affine points have order two, so \(2E(\mathbb F_3)=\{O\}\).
The single point \(T\) has nonzero image modulo the doubled subgroup,
yet is not \(\mathbb Z\)-independent because \(2T=O\).
This is an actual elliptic example, not only an abstract torsion group.

**Omitting good reduction invalidates use of the whole reduced group.**
Take \(E/\mathbb Q:y^2=x^3-25x\). The point \((5,0)\) has order two.
At 5 the reduced cubic is the singular cusp \(y^2=x^3\), and
\((5,0)\) reduces to its singular point \((0,0)\). The smooth
residue locus consists of
\[
 O,\quad(1,1),\quad(1,4),\quad(4,2),\quad(4,3),
\]
five points. Illegally applying prime-to-5 torsion injection from
ALL of \(E(\mathbb Q)\) into this smooth-locus group would exclude
the actual rational 2-torsion. The point is not in the domain of
that smooth-locus reduction map. A bad reduction cannot be accepted
as a good finite elliptic group by merely discarding its singular point.

**Coprime counts do not, from the stated injection facts alone,
imply torsion-freeness.**
As a precise abstract counter-model to that inference, take
\[
 T=\mathbb Z/3,\quad
 (p_1,G_1)=(3,\mathbb Z/2),\quad
 (p_2,G_2)=(5,\mathbb Z/3),
\]
with the zero map to \(G_1\) and the identity map to \(G_2\).
Every applicable prime-to-characteristic torsion restriction is
injective: at characteristic 3 the prime-to-3 part of \(T\) is zero,
and at characteristic 5 all of \(T\) injects. The counts 2 and 3
are coprime but \(T\ne0\). This is explicitly a counter-model to the
abstract deduction, not a claim that these are realized elliptic
reductions at 3 and 5. Test (8) retains the candidate \(\ell=3\);
the second count is divisible by it, so the required checker rejects.

**Repeated points and incomplete doubled sets are not harmless.**
For a list \((P,P)\), the mask \((1,1)\) always gives \(2P\in2G_j\);
it cannot pass (5). Omitting that actual double from a candidate
set would create a false witness. Conversely a nonzero element \(2P\)
of infinite order can be independent as a one-point list while all
its images lie in doubled subgroups. Thus failure of this sufficient
criterion does not establish dependence.

##### 7. Handoff boundary

Mathematical verdict: GO for the complete no-2-torsion lemma and
the abstract reduction-to-independence and prime-order exclusion
arguments, with the explicit hypotheses above. All integer relations,
all finite torsion orders, the identity, bad reduction and the
residue-characteristic exception have been addressed.

The finite hypotheses (5) and (7) remain to be supplied by the
specific producer/checker certificate and reviewed package; this file
does not promote them by assumption. Once supplied, the conclusions
are exactly torsion-freeness and independence of the fixed point
lists, not full bases or H. No computation, source assertion of a
rank, state mutation, Git operation or old-artifact edit was used.

### Independent check

#### T118 — independent finite-reduction check

2026-09-09. Independent checker author. This document reports exact finite
arithmetic supporting the separate E1 torsion/independence argument. It does
not claim rank equality, a full basis, saturation, a rational-point census,
H, Beal's conjecture or E3 acceptance.

##### Result and exact scope

The complete selected-place certificate passes. Every affine pair in each
selected F_p² was tested and the identity O was added. All seven full point
sets, full doubled sets, reduced coefficients/points, discriminants, orders
and 37 binary-combination sums agree with independent computation.

| Model | p | rho mod p | Group order | Number of doubles | Masks not in the doubled subgroup |
|---|---|---|---|---|---|
| E2 | 17 | 2 | 19 | 19 | none |
| E2 | 23 | 9 | 30 | 15 | 1,3,4,6 |
| E2 | 53 | 40 | 64 | 32 | 1,2,5,6 |
| E2 | 73 | 6 | 88 | 44 | 2,3,6,7 |
| E4 | 17 | 2 | 17 | 17 | none |
| E4 | 23 | 9 | 30 | 15 | 1,3 |
| E4 | 53 | 40 | 44 | 22 | 1,2 |

Bit zero means P1, bit one P2, and, for E2, bit two P3. The declared witness
rows therefore cover all seven nonzero masks for E2 and all three for E4.
These are seven selected residue places, not a claim to have independently
enumerated every place in the producer's search. The checker tests the
search bounds/types but reports its `all_simple_roots_examined` flag as
producer provenance only. No positive conclusion uses exhaustiveness of
that place search.

##### Independent implementation

`independent_check.py` imports only Python's standard library. No PARI,
SymPy, Sage, producer code or T117 arithmetic implementation was imported
or copied. The immutable C90 source input is pinned by its accepted SHA-256.
Its field polynomial, field basis, Weierstrass convention, model labels and
ordered three/two point lists are checked explicitly.

For each selected (p,rho_bar), trial division proves p prime. The checker
evaluates h(rho_bar)=0 and h'(rho_bar)!=0 modulo p. Every rational source
coefficient and point coordinate is reduced directly by its numerator and
denominator; a denominator divisible by p rejects the row. The generalized
Weierstrass discriminant is computed exactly and must be nonzero. Thus the
finite arithmetic hypotheses for the corresponding good reduction are checked;
the field/place and reduction-theorem bridges belong to the E1 proof.

Every pair (x,y) with 0<=x,y<p is tested in the generalized equation. There
is no Legendre-symbol prediction or assumed group order. O is represented
by JSON null, followed by affine points in lexicographic order. Duplicate,
missing, reordered, noncanonical or mistyped set entries are rejected.

The addition algorithm independently uses the line/tangent construction.
For distinct x coordinates its slope is (y2-y1)/(x2-x1). For a nonvertical
tangent its slope is

    (3*x1²+2*a2*x1+a4-a1*y1)/(2*y1+a1*x1+a3).

For line intercept b and slope m, Vieta's identity gives the third
intersection x3=m²+a1*m-a2-x1-x2; group inversion then gives
y3=-(m+a1)*x3-b-a3. Equal x coordinates with
y1+y2+a1*x1+a3=0 give O, including doubling an actual 2-torsion point.
All inputs and outputs are checked for curve membership. Modular division
uses an independently written extended Euclidean inverse.

A separate small reference enumerates every slope in F_p, forms the line's
cubic intersection polynomial, and uses synthetic division by both input
x coordinates. Repeated division handles tangency. It does not use the
main implementation's slope quotient or root-sum formula.

The checker doubles **every** enumerated group point, including O, to obtain
the exact doubled subgroup. It recomputes every nonzero binary combination
and compares its sum and doubled-subgroup membership with the certificate.
Witness validation uses these recomputed values, not unverified booleans.

##### Prime-to-characteristic torsion logic

Let the first checked row have characteristic p0 and group order N0. A
possible global prime-order torsion point can have order only among

    prime_factors(N0) union {p0},

because every other prime order is prime to p0 and cannot inject into a
finite group whose order is not divisible by it. For **each** candidate
ell the certificate must contain a checked row with p!=ell and ell not
dividing its group order. No assertion of full torsion injection is used.

For E2 the first row gives candidates {17,19}; both are excluded by order
30 at characteristic 23. For E4 the candidate set is {17}, likewise
excluded by order 30 at characteristic 23. In particular the first
characteristic-17 rows have odd order and already exclude global
2-torsion by prime-to-17 injection. The source/theorem hypotheses for this
injection and the relation-division argument remain explicit dependencies
of the universal E1 proof, not extrapolations of finite testing.

##### Controls

All 1204 named controls pass. Two nonsingular eight-point toy groups,
including a generalized equation with a1 and a3 nonzero, have every pair
checked against the slope-enumeration/synthetic-division reference and
every triple checked for associativity. Identity and inverse cases are
included.

The toy y²=x³-x over F5 has the actual nonzero 2-torsion point (0,0).
Its vertical tangent doubles to O; this explicitly demonstrates why
2T=O cannot be divided by two without a no-2-torsion premise. The repeated
generator list [(2,1),(2,1)] fails mask-three coverage. An affine double
is deliberately deleted from its complete double set and is rejected.
Other controls reject a false point, a singular model, a false h-root,
a repeated h-root, zero inversion, a boolean coordinate and duplicate
set entries.

The cross-characteristic countercontrol uses abstract count constraints
(p,N)=(3,5),(5,3). Their orders are coprime, but they do not exclude possible
3- or 5-torsion by prime-to-p injection. False exclusions using the same
characteristic are rejected. Adding (7,8) supplies valid exclusions for
both candidates. These are logical count-constraint controls, not asserted
additional reductions of E2 or E4.

##### Commands, inputs and status

Development commands, each with a 120-second bound:

```text
timeout --signal=TERM --kill-after=5s 120s /usr/bin/python3 -I -B artifacts/m2/t118-elliptic-independence-v1/independent_check.py --self-test
timeout --signal=TERM --kill-after=5s 120s /usr/bin/python3 -I -B artifacts/m2/t118-elliptic-independence-v1/independent_check.py --source artifacts/m2/t117-elliptic-model-bridge-v1/source-data.json --certificate artifacts/m2/t118-elliptic-independence-v1/full-discovery-v1.json
```

Both exited 0 with empty stderr under CPython 3.12.3. The full run reported
`all_selected_finite_reduction_certificates_verified`, 1204 passing controls,
all ten masks witnessed, and the torsion exclusions described above. Its
stdout contains all independently recomputed selected-row combination sums,
orders and doubled-set cardinalities. No operational or arithmetic failure
was observed. Both computations finished well below the timeout.

Working directory: `/home/piotr/Projekty/Beal/beal-codex-orchestrator`.
The parent-owned canonical runner captures reviewed committed source, exact
argv, versions, full stdout/stderr and exit status. This is a development
handoff, not a replacement for that canonical record.

| Input/source | SHA-256 |
|---|---|
| independent_check.py | 1a9184db9e6c4346e9bfb3d0d7e06f0856da2965e601433333f75af303b58af7 |
| C90 source-data.json | 12a4765896e9242d9651138baf5bbfef28c4401457065b72db98c2627b552ef0 |
| full-discovery-v1.json | 1300344f87e2e12f34323260c41f263f4346e6a63a8ac7d9e38e086983f5a748 |

The independent checker-author subtask and its bounded development run
succeeded. T118/P37 acceptance and the E1 mathematical statement remain
parent-controlled. Only the newly assigned checker and this document were
written; no source archive, certificate, producer, controller, state,
installed library or old artifact was changed.

### Sources

#### T118 — reduction and group-law source bridges

Primary-source check: 2026-09-09. Source work only; no new point, group-order,
torsion, independence, or rank calculation was performed here.

##### Pinned primary reference

J. S. Milne, *Elliptic Curves*, second edition, World Scientific Publishing
Co. Pte. Ltd., 2021. Published monograph; author-hosted full text:
[EC2.pdf](https://www.jmilne.org/math/Books/EC2.pdf). The PDF identifies the
second edition and copyright year 2021, but supplies no finer revision date.
The live download is archived, unchanged, as
`references/Milne-Elliptic-Curves-2ed-2021.pdf` within this package.

SHA-256:
`646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee`.

This is the same byte hash checked during T117. The author file has 241 PDF
pages. All printed-page locators below refer to this file: in the body,
one-based PDF page = printed page + 5. The publisher's stated book extent
is not used to infer pagination. No code or external computation is a
premise of the references below.

##### Exact reduction statements and hypotheses

- **II §4 opening, printed p62 (PDF p67):** E is the nonsingular short
  Weierstrass cubic over Qp with coefficients a,b in Zp and
  `4a^3+27b^2 != 0`. Minimality is expressly unnecessary. The subgroup
  E0(Qp) consists of points with nonsingular reduction, and reduction
  `E0(Qp) -> Ebar_ns(Fp)` is a homomorphism; E1(Qp) is its kernel.
- **II Theorem 4.1(b)–(d), pp62–63 (PDF pp67–68), proof through p64:**
  `E0/E1 = Ebar_ns(Fp)`, each `En/En+1` for n>=1 is the additive Fp,
  and the intersection of all En is the identity.
- **II Corollary 4.2(a), p64 (PDF p69):** multiplication by every integer
  m coprime to p is a bijection on E1(Qp). Consequently its m-torsion is
  zero. With nonsingular reduction E0=E, this gives injectivity of reduction
  on E(Qp)[m]. No assertion for p-primary torsion is taken from it.
- **II Remark 4.3, p65 (PDF p70):** the preceding short-equation proof
  implicitly assumes p!=2,3. T118 uses only p>7. The remark also discusses
  complete discretely valued fields, but that extension is not needed here.

For comparison only, II §3, pp60–61 (PDF pp65–66), first presents integral
reduction over Q and then explicitly permits Qp or a finite extension with
its ring of integers. T118 relies on the direct Qp result above, not an
unstated transfer from a Q-only theorem. Corollary 4.2(b) is unnecessary:
its printed target notation uses Qp where its proof diagram has Fp;
part (a) already supplies the exact kernel assertion required here.

##### Application obligations over the quartic field

These are elementary application steps to be supplied by the T118 proof,
not additional source assertions about its particular curves or points.

1. For a chosen simple root r of h modulo p, use **I Theorem 2.12,
   p23 (PDF p28)**, with the hypotheses of **I Lemma 2.10, p22**:
   for an integer polynomial, an integer approximate root a with
   `f(a)=0 mod p^(2m+1)` and some partial derivative nonzero modulo
   `p^(m+1)` lifts to a Zp-root congruent to a modulo `p^(m+1)`.
   Here one variable and m=0 suffice. Irreducibility from accepted C85
   makes evaluation at the lifted root an embedding F into Qp. The
   completion is Qp because its image contains dense Q (I Theorem 2.5(b),
   p21). Thus no assertion about a ramified extension is being substituted.
2. Verify that the source coefficients map into Zp and that the reduced
   projective Weierstrass cubic is nonsingular. **II Theorem 2.4(a),
   p52 (PDF p57)** gives the discriminant criterion over any field.
   Do not infer good reduction from coefficients being integral alone.
3. The generalized equations here have a1=0. The elementary short-form
   change `X=x+a2/3`, `Y=y+a3/2` and its inverse are integral at p>7,
   fix the point at infinity, and commute with reduction. Their
   homogenizations have unit determinant. This is the specialization of
   the short-form discussion preceding **II Theorem 2.1, p50 (PDF p55)**;
   the application must verify the resulting coefficients. Hence the Qp
   theorem applies to the actual reduced generalized models as well.
4. Reduction is defined for EVERY projective Qp-point: scale homogeneous
   coordinates into Zp with at least one unit. Their residues are not all
   zero and scaling by another primitive representative changes them only
   by a unit. Only the selected displayed affine points require direct
   coefficientwise denominator checks; an arbitrary global point need not
   have integral affine coordinates. Compose the field embedding on points
   with this projective reduction to obtain the global group homomorphism.

##### Group law and the 2-torsion criterion

**I §3 and Theorem 3.1, pp25–26 (PDF pp30–31):** for a nonsingular
projective plane cubic over a perfect field k with a chosen k-point O,
the chord/tangent construction gives a commutative group with origin O.
The repeated-point and intersection-multiplicity cases are included in
the discussion through p27. F, Qp and the finite residue fields in T118
are perfect. The unnumbered short-Weierstrass addition and duplication
formulas are in **II §2, pp51–52 (PDF pp56–57)**; generalized formulas
may instead be obtained directly from the chord/tangent construction.
One must handle infinity, inverse pairs, and vertical tangents, not divide
by a slope denominator when it vanishes.

**I Example 3.4, pp27–28 (PDF pp32–33):** on a nonsingular short
Weierstrass cubic over a field of characteristic !=2, with O at infinity,
the nonidentity 2-torsion points have y=0 and x a root of the cubic.
For a generalized equation, the corresponding elementary vertical-line
calculation gives inverse `(x,-y-a1*x-a3)`; hence, in characteristic !=2,
nonidentity 2-torsion has `2y+a1*x+a3=0`. Transport to C90's intermediate
cubic is by its already proved pointed isomorphism. Neither this standard
fact nor the present memo asserts that the particular cubic has no F-root;
that is a separate T118 mathematical obligation using C85.

##### Handoff scope and limitations

GO: the requested local reduction and prime-to-p kernel bridge is covered
with no access or domain gap once the four explicit application obligations
above are met. No positivity, primitivity, or generalized Fermat congruence
hypothesis occurs in these standard elliptic-curve statements. No GRH,
rank conjecture, source basis assertion, or finite-field group-table
completeness assertion is imported. In particular, coprime finite orders
do not by themselves permit ignoring residue-characteristic torsion.
No old accepted package was edited or re-audited.

<a id="s119"></a>

## 119. E4 descent

### Auxiliary check

#### T119: exact initial-field arithmetic check

This source checks one named prerequisite of the logged E4 descent: complete
class-group and unit-group arithmetic for fresh BNF structures of the exact
quartic field F and the exact degree-12 field L printed in the completed pilot.
It does not run Simon, certify a rank bound, or certify the entire descent.
The canonical root-owned runner records the mathematical execution; this memo
does not pre-announce its outcome.

##### Inputs and checks

The source and pilot log are pinned, respectively, to SHA-256
`12a4765896e9242d9651138baf5bbfef28c4401457065b72db98c2627b552ef0`
and `e725cf1b7eaf64dbdacd9fefe21538670d0b990fc20a716e463e0f16e2517353`.
Only lines containing the three relative cubic coefficients and the absolute
polynomial/base embedding are parsed. A restricted arithmetic AST constructs
exact Fraction polynomial coefficients. Calls, attributes, indexing, additional
variables, nonintegral exponents, floats, and nonconstant denominators are rejected;
neither Python nor PARI evaluates a raw log expression.

For h(y)=y^4-4y^3+6y^2+9, the source equation has a1=0. Independent Fraction
polynomial arithmetic checks the printed cubic coefficients are
A=4a2, B=16a4, C=64(a6+a3^2/4) modulo h. This is the completed-square model with
X=4x and Y=8(y+a3/2). The checker requires the recorded rnfequation shift to be
zero, proves both defining polynomials irreducible, and checks h(beta)=0 and
theta^3+A(beta)theta^2+B(beta)theta+C(beta)=0 in L. Thus these checks identify the
specified F-embedding and the degree-three extension, rather than merely another
degree-12 field with matching invariants.

For each exact defining polynomial, the checker calls fresh bnfinit(flag=1) and
requires complete bnfcertify(flag=0) to return 1. The flag-1 partial certification
alternative is not used. It records the complete defining polynomial, signature,
field and polynomial discriminants, power-order index, integral basis, class-group
cyclic orders and ideal generators, fundamental units, and torsion unit. Additional
exact controls check the discriminant/index-square identity, rigorously prime
factors of the polynomial discriminant, integral coordinates and norm +/-1 of the
fundamental units, unit-rank count, exact torsion-unit order, and the product of
class-group cyclic orders. These controls do not replace bnfcertify.

The meaning of complete certification is the PARI bnfcertify(flag=0) contract,
archived in `references/PARI-live-General-number-fields.html`, section bnfcertify.
This uses PARI's arithmetic and certification algorithms, not an independently
implemented class/unit-group algorithm. The independently authored parts are the
restricted input parser, source-model comparison, field-identification checks,
and explicit invariant checks. No root or Simon critical code is imported.

##### Commands and recorded outcomes

The [packaged irreducibility replay](../proof.md#6-reproducing-the-arithmetic)
executes the `119-auxiliary` entry in `stages.json` from the extracted
`certificates.tar.xz`. That entry runs
`artifacts/m2/t119-e4-descent-v1/auxiliary-v1/source/auxiliary_check.py`
with the SageMath Python interpreter and the bundled log and source inputs.
It recomputes and compares the arithmetic records for the two fields.
The same script accepts `--self-test` by itself for the 18 parser and
remainder controls. It returns exit zero and
`{"stage": "self_tests_passed", "checks": 18}`.

The source emits flushed JSON stage records. The original run used a
180-second cap with five seconds' termination grace and recorded CPython
3.12.13, cypari2 2.2.4, PARI runtime version vector (2,17,3), and PARI's build string
reporting 2.17.2. Both PARI identifiers are emitted explicitly; this packaging
metadata difference is not hidden or treated as a mathematical failure. The script
uses fixed PARI seed 20260909 and a 64 MiB initial/512 MiB maximum PARI stack.

##### Scope and next arithmetic action

A successful canonical run certifies fresh BNF arithmetic for these two exact
fields. The original pilot BNF objects were not serialized; this does not prove
their identity with the new objects or retroactively certify every old intermediate.
The original five-generator S-unit/norm space, its containment/completeness, and
the local exclusions remain separate obligations. There is no rank, basis,
saturation, whole-descent, or E3 claim in this source. Source handoff and parser
controls alone support no promotion of the proposed rank upper bound from E0.

Read-only inspection finds another bnfinit at installed ell.gp line1237 inside
the quadratic norm solver. The corresponding absolute extension is not printed
in this verbose-3 log and is not certified here. This is not automatically a
blocker: an explicit positive conic solution can be checked algebraically without
trusting the discovery BNF. Additional certification matters only if that BNF is
used in a negative or completeness inference. The initial degree-12 bnfinit is at
line1946; subsequent S-unit construction occurs around line1541.

A concrete next bounded arithmetic action is to parse the five printed original
norm-kernel generators, reduce them in the identified relative cubic, compute each
relative norm as an exact 3-by-3 multiplication determinant over F, and verify a
returned square root by multiplication in F. This certifies five positive norm
square witnesses. To certify their independence and completeness requires the
full relevant S-unit/class-group coordinates and a mod-2 norm matrix; merely
checking the five norms, or enumerating their 32 products, is insufficient.
That additional premise is deliberately not folded into this source handoff.

### Kummer obligations

#### T119 — smallest sufficient Kummer containing-space certificate

2026-09-09. Bounded mathematical proof-obligation memo, not acceptance
of a rank upper bound. C85, C90 and C91 were read as accepted inputs;
their computations were not rerun. Root supplied the pilot outcome.
Installed descent code and the existing pilot trace were inspected
read-only. No new mathematical computation, library edit or state/Git
mutation was performed. Only this new owned memo is written.

##### 1. Exact target, field and model

The desired statement is \(\operatorname{rank}E_4(F)\leq2\), for
the EXACT C90/C91 model, \(F=\mathbb Q(\rho)\),
\(h(\rho)=\rho^4-4\rho^3+6\rho^2+9=0\).
C91 already supplies torsion-freeness and rank at least two.
Neither a full basis nor rational-original-X completeness follows
from a rank equality.

Choose a specific monic integral cubic model
\[
 E:\quad y^2=R(x)=x^3+Ax^2+Bx+C
\]
with an explicitly checked pointed \(F\)-isomorphism to \(E_4\).
The integral model used in the pilot is obtained from the source
coordinates by
\[
 x=4x_{\rm src},\qquad y=8(y_{\rm src}+a_3/2),
 \quad A=4a_2,\ B=16a_4,\ C=64a_6+16a_3^2.
\]
Its integrality can be checked directly in the C85 basis
\(1,a,a^2,a^3\), \(\rho=a^2\):
\[
 \begin{aligned}
 A&=20+20a-4a^2-4a^3,\\
 B&=384+176a-80a^2-64a^3,\\
 C&=480+3200a-2080a^2-32a^3.
 \end{aligned}
\]
These are algebraic substitutions in the accepted coefficients, not
new number-field recognition. Alternatively C90's integral \(W_7\)
cubic may be used. Between these choices the x-scaling is
\((u/2)^2\), with \(u\) from C90, and the root translation is \(R_4\);
thus the two \(x-\theta\) classes agree under the induced field
isomorphism, up to the explicit square \((u/2)^2\).

C91's no-2-torsion argument proves that \(R\) is irreducible over \(F\).
Consequently
\[
 K=F[\theta]=F[T]/(R(T))
\]
is a FIELD with \([K:F]=3\), \([K:\mathbb Q]=12\).
Any absolute defining polynomial used computationally needs exact
maps identifying both \(F\) and this \(\theta\) inside it. Degree 12
alone is not that identification.

##### 2. An elementary full Kummer map, including its kernel

Define
\[
 \delta:E(F)\longrightarrow K^\times/K^{\times2},\qquad
 \delta(O)=[1],\quad\delta(x,y)=[x-\theta].
\]
For every finite point, \(x-\theta\ne0\), and
\[
 N_{K/F}(x-\theta)=R(x)=y^2.
\]
Also \(y\ne0\), by C91's absence of nonidentity 2-torsion.
Thus every image has square RELATIVE norm to \(F\).

The homomorphism property has a direct line-intersection proof.
For a nonvertical secant or tangent \(l(T)\), let \(P_1,P_2,P_3\)
be its three intersections with the cubic, counted with multiplicity.
The monic identity
\[
 R(T)-l(T)^2=\prod_{i=1}^3(T-x(P_i))
\]
evaluated at \(\theta\) gives
\(\prod_i(x(P_i)-\theta)=l(\theta)^2\).
Since \(P_1+P_2+P_3=O\) and \(\delta(-P)=\delta(P)\), this gives
the group law on square classes. Vertical lines give a point and
its negative and the product is already a square; \(O\) has image 1.
Tangency multiplicities are included. Therefore \(2E(F)\subseteq
\ker\delta\).

For the reverse inclusion, let \(P=(x,y)\) be finite and suppose
\(x-\theta=b^2\) with \(b\in K^\times\). Its relative norm is
\(N(b)=\pm y\). Because the extension degree is odd, replacing \(b\)
by \(-b\) allows \(N(b)=-y\).
Let \(b_1,b_2,b_3\) be the conjugates over \(F\), paired with the
roots \(\theta_i\) of \(R\). Put
\[
 s_1=\sum b_i,\quad s_2=\sum_{i<j}b_ib_j,\quad
 s_3=\prod b_i=-y.
\]
These symmetric quantities belong to \(F\), and
\(b_i^2=x-\theta_i\). For \(z=T-x\), direct expansion gives
\[
 R(x+z)-(-s_1z-y)^2=z(z-s_2)^2.                      \tag{K}
\]
Indeed \(R(x+z)=\prod_i(z+b_i^2)\), whose middle coefficients are
\(s_1^2-2s_2\) and \(s_2^2-2s_1s_3\).
Thus
\[
 Q=(x+s_2,-y-s_1s_2)\in E(F)
\]
has tangent line \(l(x+z)=-s_1z-y\), with third intersection \(-P\).
Hence \(2Q=P\). If \(s_2=0\), (K) is a triple intersection and
the same conclusion follows from the flex relation; no division
by \(s_2\) was made. The point \(O\) is already twice \(O\).
This proves, with all points included,
\[
 \ker\delta=2E(F),\qquad
 E(F)/2E(F)\hookrightarrow
 \ker\!\left(N_{K/F}:K^\times/K^{\times2}
                          \to F^\times/F^{\times2}\right).       \tag{1}
\]
Only the accepted elliptic line law and elementary field arithmetic
are used here; no unproved Selmer completeness is hidden in (1).

##### 3. A complete support proof, including every denominator

A particularly small SAFE support is
\[
 S_K=\{\,\mathfrak P\subset\mathcal O_K:
                    \mathfrak P\mid R'(\theta)\,\}.              \tag{2}
\]
The derivative is a nonzero algebraic integer. All primes in its
factorization must be included; enlarging this set is safe.
For EVERY \(P\in E(F)\), \(\delta(P)\) has even valuation outside
\(S_K\), as follows.

Fix a finite base place \(v\). If \(v(x)<0\), integrality and the
monic leading term of \(R\) give
\[
 2v(y)=3v(x);
\]
the leading term has strictly smallest valuation. Thus \(v(x)\)
is even. Since \(\theta\) is integral, at every \(\mathfrak P\mid v\)
\[
 \operatorname{ord}_{\mathfrak P}(x-\theta)
       =e(\mathfrak P/v)v(x)
\]
is even, including these negative exponents.

If \(v(x)\geq0\), all valuations of \(x-\theta\) above \(v\) are
nonnegative. Suppose one such prime \(\mathfrak P\) contains
\(x-\theta\) but not \(R'(\theta)\).
Then \(\bar x\) is a SIMPLE root of \(\bar R\) in \(k_v\):
\(R'(\bar x)\ne0\). Hensel gives a unique linear local factor
\(T-r\) with \(r\equiv x\); the complementary factor is a unit at
\(\bar x\). It follows that this is the only prime above \(v\)
containing \(x-\theta\), and it has residue degree one.
The relative norm identity now gives
\[
 \operatorname{ord}_{\mathfrak P}(x-\theta)
   =v\!\left(N_{K/F}(x-\theta)\right)=2v(y),
\]
which is even. This proves (2), including primes where a different
factor of the power order is nonmaximal. The simple factor itself
is étale; no polynomial factorization at an unexamined index prime
is assumed. The image of \(O\) is 1 and satisfies the same assertion.

For a more conservative support using \(W_7\), all primes of \(K\)
above the five C85 primes over \(\{2,3,7\}\) suffice. In that model
\[
 \operatorname{Disc}(R_7)=7^6q_0^2\operatorname{Disc}(q),\qquad
 \operatorname{Disc}(h)=\operatorname{Disc}(q)h'(\rho)^2.
\]
Outside 237 all factors on the right are integral units:
\(\operatorname{Disc}(h)=2^8 3^5 7\),
\(N_{F/\mathbb Q}(\rho)=9\), and \(q_0=-9/\rho\).
The actual pilot uses a different integral model and may have
strictly smaller derivative support. Its support and field maps
must be certified, not replaced by an unsupported transferred list.

##### 4. Global classes: the class-group term cannot be omitted

Define
\[
 V_S=K(S_K,2)
 =\{z\in K^\times:\operatorname{ord}_{\mathfrak P}(z)
                  \text{ even for }\mathfrak P\notin S_K\}/K^{\times2}.
\]
There is an exact sequence
\[
 0\longrightarrow
 \mathcal O_{K,S_K}^{\times}/\mathcal O_{K,S_K}^{\times2}
 \longrightarrow V_S
 \longrightarrow\operatorname{Cl}(\mathcal O_{K,S_K})[2]
 \longrightarrow0.                                  \tag{3}
\]
To see it, factor a representative ideal outside \(S_K\) as
\((z)=\mathfrak a^2\). Its S-ideal class has order dividing two.
Every such class has a square principal relation, proving surjectivity.
If that class is principal, division by its generator squared leaves
an S-unit. Finally an S-unit which is a square in \(K\) has an S-unit
square root, by taking valuations outside \(S_K\); this proves injection.
Negative ideal exponents are allowed throughout.

Thus a sufficient complete global certificate consists of:

- Correct maximal-order/ideal arithmetic for this degree-12 field,
  exact relative/absolute field maps, and the FULL support (2).
- S-unit generators complete modulo squares, including the torsion
  unit's 2-part. Merely the expected unit rank or independent units
  is insufficient. Only odd-index completeness is necessary modulo 2;
  a certified full unit group is a stronger acceptable substitute.
- ALL of the S-class group's 2-torsion, with principal-square
  witnesses, OR a proof that this S-class group has odd order.
  One may enlarge \(S_K\) to obtain the latter, but must record every
  added prime and update the norm/support data.
- Exact relative norms and a correct norm-square test in \(F\),
  producing a proved norm-kernel basis or an explicitly safe
  overapproximation. Base-field norm targets may themselves require
  complete S-square-class coordinates.

C85's class number one for \(F\) does not certify the class group
of \(K\). The quartic unit theorem does not certify degree-12 units.
Full odd class-group structure is not inherently required, but
completeness of the relevant 2-part is.

Let \(H\) denote the exact relative-norm kernel in \(V_S\).
It is a GLOBAL square-class group, not yet a Selmer group or the
Kummer image. Even a correct dimension for \(H\) is only an initial
upper bound.

##### 5. Only a containing space of dimension at most two is needed

For selected places \(v\), write \(K_v=K\otimes_F F_v\), possibly
a product of fields. It suffices to give local subspaces \(A_v\)
which CONTAIN every local Kummer image, and compute
\[
 C=H\cap\bigcap_{v\in T}\operatorname{res}_v^{-1}(A_v),
 \qquad \dim_{\mathbb F_2}C\leq2.                     \tag{4}
\]
Every global point then maps into \(C\). Equality with the full
Selmer group is unnecessary: using only a subset of places, or
keeping uncertain classes, is safe if (4) still follows.
Calling the result an EXACT Selmer group instead requires complete
local images and a theorem covering every omitted place.

Local cubic algebras can split even though \(K/F\) is globally a
field. Their local 2-torsion, the identity, negative valuations,
and residue characteristic 2 must be retained. A local truncation
requires a proved finite precision/valuation bound and its singular
branches, not a finite sample. \(F\) has no real places; its complex
places give trivial local square-class groups.

An especially direct alternative for a fixed small list of classes
avoids every auxiliary quartic/conic transformation. For each
\(\alpha\in K^\times\), expand
\[
 \alpha(b_0+b_1\theta+b_2\theta^2)^2
      =c_0(b)+c_1(b)\theta+c_2(b)\theta^2,
\]
where the \(c_i\) are explicit ternary quadratic forms over \(F\).
Every finite global point in class \([\alpha]\) gives a projective
solution to
\[
 c_2(b)=0,\qquad c_1(b)=-z^2                         \tag{5}
\]
with \(z=1\). Hence a proved LOCAL NONEXISTENCE result for this
two-quadric system excludes the class directly. All projective charts,
including \(z=0\), must be included when claiming local nonexistence.
The trivial class has an infinity witness and must not be rejected.
No sufficiency assertion about arbitrary solutions of (5) is needed
for this upper-bound route.

If a certified five-dimensional \(H\) is supplied, all 32 masks can
be checked directly, retaining at most four square classes. A verified
containing SET of at most four classes is enough, even without calling
it a Selmer space; subgroup closure of the actual Kummer image is
already proved. The number 32 is conditional on proving those five
generators span the full required global group.

Finally invoke Mordell–Weil FINITE GENERATION over the number field.
Together with C91's torsion-freeness it gives
\[
 \dim_{\mathbb F_2}E(F)/2E(F)=\operatorname{rank}E(F).
\]
Injection (1) and (4) therefore prove rank at most two. C91 then
gives rank exactly two. Finite generation cannot be silently omitted:
the additive group \(\mathbb Q\) has \(\mathbb Q/2\mathbb Q=0\)
but rational rank one. No height computation is needed in this
certificate, but the standard finite-generation theorem is needed.

##### 6. Pilot interpretation and code-specific obligations

Root's recorded `pilot-v1/descent.stdout.txt` reports 11 initial
generators, five norm-kernel generators, final counters \(m_1=1,m_2=2\),
then a printed “III should be a square” adjustment of the lower value.
It returns raw \((2,2,\text{one point})\). These are E0 observations,
not accepted dimensions or rank bounds. The parity adjustment is
unnecessary because C91 already proves rank at least two; it must
not substitute for certifying the upper containing space.

Read-only inspection of installed Simon `ell.gp` found:

- `bnfellrank` builds the absolute degree-12 field using
  `rnfequation` and raw `bnfinit`.
- `bnfell2descent_gen` constructs S-units from derivative support,
  enlarges support until the reported S-class number is odd, forms
  the relative-norm kernel, then filters classes locally.
- Additional quadratic-form/norm helpers can construct further BNF
  objects. Inventory EVERY field arithmetic dependency actually
  used in a rejection or completeness claim. Certifying only the
  base quartic does not certify the upper bound. An unconditional
  full `bnfcertify(...,0)` result for each relevant BNF is one route;
  its exact semantics and every call remain source/certificate gates.
- Disabling probabilistic large-prime tests does not certify global
  class/unit completeness, field maps or local rejection correctness.

The missing recognition of the supplied \(P_2\) is NOT by itself a
contradiction of the upper counter. The code removes a recognized
\(P_1\) generator and enumerates quotient representatives, while
leaving the list of supplied points unchanged. If \(\delta(P_2)\)
has the removed \(P_1\)-bit, the remaining representative is the
class of \(P_2-P_1\), not of \(P_2\), and exact recognition against
the unchanged \(P_2\) can fail. The bounded point search may miss
that translate. Quotienting by a known global-image class preserves
local solubility.

This is an observed possible mechanism, NOT a confirmed diagnosis
for this trace. Exact original-basis coordinates of both known
Kummer classes, or direct all-32-class checks, must establish the
actual explanation. Failure to recognize an input point does not
alone prove the upper counter wrong, but must not be waved away as
irrelevant without checking that no actual Kummer class is rejected.

##### 7. Falsifiers and exact stopping condition

The required controls include: \(O\mapsto1\); both known points and
their sum retained; every claimed class equality accompanied by an
exact square witness; denominator primes covered by Section 3;
all 2-class and unit contributions included; and any uncertain
local class retained rather than rejected.

Relative norm cannot be replaced by absolute norm. For example,
\(-1\in K^\times\) has absolute norm \(+1\) in degree 12, but its
relative norm is \(-1\), a nonsquare in \(F\): the C85 embedding
\(F\hookrightarrow\mathbb Q_3\) would otherwise make \(-1\) a square
in \(\mathbb Q_3\), contradicted by reduction modulo 3.

A missed S-class of order two produces a missed class in (3).
Independent units of even index can miss a square class.
A finite point-search failure is not local insolubility.
An unproved precision cutoff, wrong field embedding, or rejection
of a known Kummer class invalidates the proposed containing-space
certificate even if its printed dimension is two.

GO for this bounded proof-obligation route: kernel and global support
have explicit all-point arguments, and a certified global class list
plus necessary local exclusions leaving at most four classes suffices.
NO rank-upper-bound acceptance follows from the pilot alone.
If degree-12 modulo-square completeness or the necessary local
rejections cannot be certified within scope, record that exact gap
and stop this attempt without promoting the raw bound. Full bases,
rational-original-X completeness and H remain separate obligations.

### Results and gaps

#### T119 — E4 rank candidate, positive certificates and exact remaining gaps

2026-09-09. D248 / T119 / P38. Bounded investigation completed; proposed
rank upper bound remains E0/testing. E4 below is a CURVE NAME.

##### Target and outcome

For ANY root rho of h=T^4-4T^3+6T^2+9, F=Q(rho), let E4 be the
exact C90 smooth projective source model, with O at infinity. Candidate:
rank E4(F)<=2. C91 already proves torsion-freeness and rank>=2.
This investigation does NOT accept the candidate, rank equality, a full
basis, saturation, a rational-original-X census, or H. No Beal conclusion
or E4/E5 evidence promotion occurs.

The completed fixed-input Simon pilot returns (2,2,[P1]). The upper2
is a raw claimed 2-Selmer bound. Its trace first computes m1=1,m2=2,
then adjusts the lower number using a printed Sha-parity assertion.
That assertion is NOT used here. C91 supplies an independent lower2.

The supplementary checks now supply two concrete positive results:

1. Fresh complete PARI bnfcertify(flag0) returns1 for the EXACT base F
   and the EXACT degree12 cubic extension L in the pilot. Both have
   class number1 and torsion units +/-1. F has discriminant3024 and
   signature(0,2); L has discriminant439022168653824, signature(0,6)
   and five certified fundamental units. Exact integral bases and
   units are retained in auxiliary-v1/auxiliary.stdout.txt. Exact
   irreducibility, source-model comparison and field-embedding identities
   identify L as F[theta], not merely a field of the same degree.
2. In the ORIGINAL five-generator list d1,...,d5, exact witnesses give
   delta(P1)=[d1], delta(P2)=[d1*d3]. Original mask weights are1,2,4,8,16.
   Each witness is checked by PARI and separate stdlib Fraction
   multiplication/reduction, including the full d*w^2=x(P)-theta
   identity and rejection of a shifted false witness. Therefore
   [d3]=delta(P2-P1) is an actual GLOBAL-image class. P1,P2 and their
   sum have masks1,5,4 respectively; O has mask0. C91's nonzero parity
   masks and the Kummer kernel imply these four classes are distinct.

These results do not certify the completeness of all five generators
or their full norm-kernel interpretation. No separate new evidence
level is assigned to these components in this bounded E0 candidate.

##### Exact model and field identification

Source coordinates (x_s,y_s) map to (X,Y)=(4x_s,8y_s+4a3).
The short-y cubic is R=X^3+A X^2+B X+C with
A=4a2, B=16a4, C=64a6+16a3^2. In the accepted C85 integral basis,
rho=a^2 and a^4-2a^3+3=0, its coefficients are

    A=20+20a-4a^2-4a^3,
    B=384+176a-80a^2-64a^3,
    C=480+3200a-2080a^2-32a^3.

The defining polynomial of L, with theta its residue-class generator, is

    g=X^12+72X^11+3168X^10+105472X^9+2784000X^8+59627520X^7
      +1038493696X^6+14568579072X^5+162625683456X^4
      +1407236112384X^3+8995909926912X^2+38981015175168X
      +89465256148992.

The complete rational-coefficient embedding rho=beta(theta) is in the
first JSON record of auxiliary-v1/auxiliary.stdout.txt and the pinned
raw trace. The check verifies h(beta)=0 and R(theta)=0 exactly, and
g and h irreducible. Since deg(g)=12 and deg(h)=4 this identifies the
relative degree3 extension. It is NOT a quadratic norm-solver extension.

##### Why one returned point does not contradict the known two

After recognizing d1 as P1, the algorithm removes that bit and enumerates
coset representatives, but leaves its known-point list unchanged.
P2 has original mask5, so the retained representative of its quotient
class is mask4, represented by P2-P1. Since mask1 is nontrivial,
this representative is not the square class of P2. The exact witnesses
confirm this mechanism in the actual trace; a bounded point search
misses a representative although the class is globally soluble.
This is not a rank computation failure or a false membership of P2.

##### Local trace accounting and the remaining negative obligations

The raw trace leaves original masks {0,1,4,5}. It directly rejects seven
representatives modulo their span. This table identifies trace outputs,
NOT independently certified local insolubility:

| Original mask | Raw reason | One-based raw log line |
|---|---|---|
| 2 | quartic at the unique prime above2, e4 f1 | 48 |
| 8 | same dyadic place | 98 |
| 10 | same dyadic place | 116 |
| 18 | same dyadic place | 141 |
| 24 | same dyadic place | 156 |
| 16 | Hilbert obstruction at the prime above7, e1 f2 | 122–123 |
| 26 | same degree-two prime above7 | 160–161 |

Other exclusions use the group law. A positive local false acceptance
could make such pruning unsound: "only negative outputs matter" is
NOT generally true of this implementation. Here the sole additional
positive seed, mask4, is now independently identified as a global class.
Thus positive local solubility of that seed need not be inferred from
the local routine. Still needed are the seven DIRECT negative witnesses
and their exact association to the indicated square classes.

The installed branch with limbigprime=0 uses deterministic local tests;
this removes its probabilistic large-prime shortcut, not the need to
check local square tests, valuation bounds, recursive branches and
both projective quartic charts. The verbose3 log does not contain a
complete negative certificate. An auxiliary conic search's BNF need
not be trusted for completeness if its positive witness and subsequent
changes are directly checked. It matters if used to justify a negative
answer or a supposedly complete spanning space.

##### Universal bridge and minimal next mathematical action

The explicit all-point argument in kummer-obligations.md, together with
Simon Props1.1–1.4, gives delta(O)=1, delta(X,Y)=[X-theta], kernel2E,
square RELATIVE norm, and even valuations outside ALL primes dividing
R'(theta), including points with negative X-valuations. The S-unit
exact sequence retains the S-class2-torsion term. Mordell–Weil finite
generation over number fields is essential for converting the quotient
dimension into a rank bound; torsion-freeness alone does not suffice.

Two concrete premises remain, in order:

G. Using the fresh certified L arithmetic, factor the entire derivative
support, obtain its complete S-units and the exact relative-norm matrix
mod2, and prove that the five printed classes span the norm kernel.
Class number1 eliminates the missing S-class2-torsion term but does not
by itself identify the old generators or norm matrix. Checking only
five square norms or all their32 products is not a completeness proof.

L. Certify the seven representative obstructions above with explicit
square-class transformations and local nonexistence witnesses; or use
the direct two-quadrics necessary system from the Kummer memo, covering
all projective charts. The verified global span {0,1,4,5} then transports
each exclusion to its full four-class coset. Full Selmer equality and
local solubility of every retained class are unnecessary for this bound.

If G and L pass, ALL global Kummer classes lie among at most four
classes and the standard finite-generation bridge gives rank<=2.
This conditional plan is not acceptance of G, L or the rank bound.
Prefer G as the next bounded task over saturation, which cannot rule
out unknown directions. Recompare with the constructive357 height
frontier beyond10^18 before a new preflight. Do not rerun or reseal
the closed C85–C91 packages or this completed pilot.

##### Execution and limitations

Pilot source commit1495a44001d203a6d96bab519dffa93e4e9372b6;
controls~1.019s and descent~3.272s, both exit0, empty stderr.
Supplement source commit56420ff7e0b8e20cda031d40a876718d59a086cd;
BNF~0.365s and point classes~0.164s, both exit0, empty stderr.
Full argv, timestamps, PIDs, code snapshots, versions and hashes are
in the two manifests and logs. Both jobs have terminated normally.
Canonical checksum verification passes14/14 plus15/15 entries from
each respective output directory. No current maintained source, Lean,
schema, governance or installed third-party code was changed.

Sage10.9 / CPython3.12.13 / cypari2 2.2.4 / PARI runtime2.17.3.
PARI's build string separately reports2.17.2; both identifiers are
retained, with no inferred semantic failure. Initial interface work
printed the benign deprecation of sage.all.version; canonical pilot
uses sage.version.version. Two positive-point development checks passed,
the second adding complete Fraction identities and false-root controls.
Auxiliary parser development passed18 controls; no development BNF run.
An initial checksum command used repository cwd although entries were
relative to pilot-v1; it failed to open paths. The correctly scoped
read-only command passed all14. No bytes or historical verdict changed.

Fresh bnfcertify objects are not serialized historical pilot objects.
Certification is PARI's full arithmetic contract, not an independent
implementation of class/unit arithmetic or a whole-descent certificate.
The substantive missing premises are G and L, not source access,
compute capacity or a demand for more process receipts.

[§120](#s120) gives the global norm calculation and [§121](#s121)
gives the local restrictions. [§122](#s122) applies the resulting rank
bound to the index required at 5.

### Sources

#### T119 — primary 2-descent and certification sources

Checked 2026-09-09. Source audit only: no number-field, point, Selmer, or
rank calculation was performed. The general source propositions below do
not certify the installed implementation or the actual E4 pilot.

##### 1. Simon: identity, version, and scope

Denis Simon, *Computing the rank of elliptic curves over number fields*,
LMS Journal of Computation and Mathematics **5** (2002), 7–17,
[DOI 10.1112/S1461157000000668](https://doi.org/10.1112/S1461157000000668).
This is a published research article. The journal PDF's first page records
received 29 March 2000, revised 27 February 2002, published 17 April 2002.
The [Cambridge landing page](https://www.cambridge.org/core/journals/lms-journal-of-computation-and-mathematics/article/computing-the-rank-of-elliptic-curves-over-number-fields/8FAFF26D93D01A154C51CF897E4BE6CD)
separately gives its platform publication date, 1 February 2010; this is
not a new 2010 algorithm revision.

[Publisher full text](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8FAFF26D93D01A154C51CF897E4BE6CD/S1461157000000668a.pdf/computing_the_rank_of_elliptic_curves_over_number_fields.pdf)
is pinned as `references/Simon-2002-number-field-2descent.pdf`, SHA-256
`8ea49fb36313c3e484bf1976ccbcbcb8fe0341973545c4dd532559841a33e303`.
It has 11 PDF pages; one-based PDF page = printed page minus 6. The
publisher download includes an access watermark; this hash identifies
these particular downloaded bytes.

The mathematical domain is an arbitrary number field K and a nonsingular
elliptic curve `y^2=P(x)`, with `P=x^3+A*x^2+B*x+C` monic and irreducible
over K. In §1.1, printed p8, A,B,C are taken in O_K after a permitted
change of model. Irreducibility means E(K)[2] is trivial. Put L=K(theta),
P(theta)=0, so [L:K]=3 and theta is integral. There is no positivity,
integral primitivity, class-number-one, or degree-at-most-five hypothesis.
Degrees 1–5 in the introduction describe computations, not theorem scope.
The algebraic propositions do not assume GRH; computed class/unit inputs
must nevertheless be correct when implementing them.

##### 2. Exact finite containing group

- **Proposition 1.1, p8:** `phi(O)=1`, `phi(x,y)=[x-theta]` defines a
  homomorphism `E(K) -> L*/L*^2` with kernel exactly `2E(K)`. The following
  paragraph identifies its image size as `2^rank(E(K))` in this no-2-torsion
  setting. This rank interpretation uses Mordell–Weil finite generation,
  recorded independently in §6 below; torsion-freeness alone is insufficient.
- **Proposition 1.2, p8:** this image lies in the square-class norm kernel
  `ker(N_L/K:L*/L*^2 -> K*/K*^2)`, since the norm of x-theta is y^2.
- **Proposition 1.3, p8:** for finite S containing all infinite places of L,
  define `L(S,2)` by even prime-ideal valuations outside S. There exists
  an isomorphism
  `L(S,2) ~= (U_L,S/U_L,S^2) × Cl_S(L)[2]`.
  This is not a supplied canonical list of representatives. The S-class
  group is the class group modulo classes of finite primes in S. Complete
  square-class spanning data must include its 2-torsion, unless its
  vanishing is proved. A list of independent units alone does not suffice.
- **Proposition 1.4, p9:** one sufficient S consists of all infinite places
  and primes P of L over p of K such that `P | P'(theta)` and
  `p^2 | Disc(P)`. Then
  `Im(phi) subset L(S,2) intersect ker(N_L/K)`.
  Here discriminant divisibility is ideal divisibility for the integral
  polynomial, not an assumed minimal elliptic discriminant. Supersets S
  retain containment, though they can give larger bounds. The first part
  of the proof also gives the simpler sufficient support comprising every
  prime dividing P'(theta).

Application caution: the paragraph before Proposition 1.4 describes an
S-enlargement using class-group 2-torsion. Do not use its displayed abstract
isomorphisms as an unchecked equality of explicit square-class lists.
Either exhibit the class contribution, or verify that the resulting
S-class group has odd order and that the supplied S-units span modulo
squares. This avoids relying on an ambiguous choice of class generators.

##### 3. Local conditions and an upper bound without global solubility

**§1.3, pp9–10:** write a representative delta as `a-b*theta+c*theta^2`
with square norm, and expand
`delta*(u+v*theta+w*theta^2)^2=q0-q1*theta+q2*theta^2`.
For the nontrivial class tests, the relevant equations are `q2=0,q1=1`.
The construction reduces a conic to a norm equation in a quadratic
extension. **Proposition 1.6, p11** treats a cyclic extension M/K: if the
chosen primes generate Cl(M), a norm which is a K-S-unit is a norm of an
M-S-unit. Thus an incomplete S-unit search cannot justify declaring a
norm equation insoluble. A returned explicit norm witness can instead be
checked by direct substitution without accepting search completeness.

**§1.4, p11** constructs the quartic after solving the conic and explicitly
separates the identity class. **§1.6, p13** identifies the everywhere-locally
soluble classes with the 2-Selmer group and states the exact sequence
`1 -> E(K)/2E(K) -> Sel^2(E/K) -> Sha(E/K)[2] -> 1`.
It warns that failed bounded point searches do not prove global
insolubility. **Remark 1.9, p13** allows local testing directly on the two
quadratic equations, without first solving every Legendre equation.

Inference sufficient for this task: after proving a finite ambient space
contains Im(phi), it is safe to retain every undecided class. Each rejected
class must have a valid obstruction to being a Kummer image. A resulting
containing space of dimension at most 2, together with the finite-generation
bridge in §6, proves the desired rank upper bound; proving every retained
class locally or globally soluble is
unnecessary. Checking every place is likewise unnecessary for this
one-sided bound. Tests must cover the relevant projective/local charts
and keep the identity; a finite affine search or failure to find a point
is not an obstruction. Identifying the full Selmer group is a stronger,
different claim.

##### 4. Paper and installed code are different objects

The [author page](https://simond.users.lmno.cnrs.fr/), under “Scripts gp”,
labels the number-field `ell.gp` version 2011-04-06 and explicitly says it
has not been maintained for several years. It links the public
[author script](https://simond.users.lmno.cnrs.fr/ell.gp), pinned here as
`references/Simon-author-ell-2011.gp`, SHA-256
`accd8270874a2ec6ce4238dfce505fa7411fcf6be0bedb26f541f5eda1fb6977`.
The header has copyright 2011 and version `06/04/2011`. The paper's 2002
program reference does not identify these later bytes.

Installed Sage 10.9, release date 2026-05-04, uses a different bundled
`ell.gp` despite the same header. Let
`SAGE=.tools/mamba-root/envs/beal-sage/lib/python3.12/site-packages/sage`.

- `SAGE/ext_data/pari/simon/ell.gp`, SHA-256
  `f137f61c596b4d86c72c294b46bccb8743beac55e5373d74ec7265baaf708800`:
  line 1894 starts `bnfellrank`; lines 1935–1948 build the cubic extension
  and raw BNF; lines 1541–1547 enlarge support until the reported S-class
  number is odd; lines 1550–1590 use S-units and a norm matrix modulo 2.
  This is an implementation path, not independent evidence of completeness.
- `SAGE/schemes/elliptic_curves/gp_simon.py`, SHA-256
  `d963b2e31bc096507d3b0d2926a60daccb9eee86621d4bb4282f2b45f12a65de`:
  line 109 calls raw `bnfinit(...,1)` for K; line 141 invokes `bnfellrank`.
  No `bnfcertify` is called by this wrapper or bundled script. Other raw
  BNF calls occur in auxiliary norm-equation routines.
- `SAGE/schemes/elliptic_curves/ell_number_field.py:168` documents output
  `(lower,upper,points)`, where upper bounds 2-Selmer dimension;
  `rank_bounds` at line 2175 subtracts the rational 2-torsion dimension.
  `limbigprime=0` requests deterministic local tests, as the installed
  branch at `ell.gp:845` confirms. That setting neither certifies BNF data
  nor proves the local routines correct.

No version-equivalence claim or full implementation audit is made here.

##### 5. Native PARI certification contract

The PARI Group, *Catalogue of GP/PARI Functions*,
[General number fields](https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html#bnfcertify),
live technical documentation, checked 2026-09-09; the rolling webpage has
no pinned release date. Relevant headings are `Class group, units, and
the GRH`, `bnfcertify`, and `bnfinit`. Snapshot:
`references/PARI-live-General-number-fields.html`, SHA-256
`53f16a147793081a8c219bdd39531b9d3fb25513660b42fc74c456e5661ae117`.

The contract agrees with the installed **PARI 2.17.3 STABLE** documentation:
`share/pari/doc/usersch3.tex:19550` within the environment prefix,
SHA-256 `27106bf192794fe62aa2c7c4de25a80d54cc3b1a913c6ffc97f40de466a8dfef`;
also `share/pari/pari.desc:10101`, SHA-256
`af92ef8b8c8698834fbc0f7a7e6fc616f48dc206dbad0061bba2857871aeb0c7`.
These are section/source-line locators; no typeset page number is invented.

For a BNF produced by `bnfinit`, `bnfcertify(bnf)` / flag 0, equivalently
native `long bnfcertify0(GEN bnf,long flag)` with flag=0, checks correctness
without GRH. Return 1 is the successful certification result. Fundamental
units must be present. Flag 1 gives only the weaker class-group quotient
certificate and can leave the computed units a proper subgroup. Therefore
flag 1 alone cannot certify a complete unit square-class span. The flag 1
in `bnfinit(P,1)` is different: it retains exact unit-related data, and
does NOT remove GRH. Neither success nor bounded termination is promised
for a certification call; errors/timeouts are not mathematical refutations.

##### 6. Mordell–Weil: the required rank bridge

J. S. Milne, *Elliptic Curves*, second edition, World Scientific, 2021,
published monograph; [author PDF](https://www.jmilne.org/math/Books/EC2.pdf)
checked live 2026-09-09. Reuse the unchanged archive
`artifacts/m2/t118-elliptic-independence-v1/references/Milne-Elliptic-Curves-2ed-2021.pdf`,
SHA-256 `646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee`.
No finer revision date is asserted. There are 241 PDF pages; in the body,
one-based PDF page = printed page plus 5.

**Chapter IV opening, unnumbered Theorem (Finite Basis), printed p105 /
PDF p110:** for every elliptic curve E over a number field K, E(K) is a
finitely generated abelian group. This is the number-field theorem, not
only the rational case. There are no positivity, primitivity, rank, or GRH
hypotheses. The same page expressly warns that finiteness of every
`M/nM` does not conversely imply finite generation, using the additive
group Q. For the proof's number-field extension, **Remark IV.4.12, p127**
extends the height arguments, and **Proposition IV.4.13 and the sentence
following its proof, p128**, state that the finite-basis argument works
unchanged over every number field.

Elementary inference using finite generation: write
`E(K) ~= Z^r direct_sum T` with T finite. Then
`dim_F2(E(K)/2E(K)) = r + dim_F2(T[2]) >= r`.
When E(K)[2] is trivial, as in Simon's irreducible-cubic setting, equality
holds. Thus a proved Kummer-image containing space of dimension at most 2
bounds the rank by 2. This inference is not valid for an arbitrary
torsion-free group; for example Q has zero quotient by 2Q but positive
rational rank. No finite-generation conclusion is inferred from the pilot.

##### 7. Smallest adequate certificate and remaining gaps

For a rank upper bound, retain and independently check: the exact integral
model and field maps; sufficient finite support; complete ambient
square-class generators (including any S-class 2-torsion); the norm-kernel
matrix or a proved containing substitute; a complete accounting of classes
outside the final at-most-two-dimensional space; and a valid exclusion
witness for each rejected class. Successful full flag-0 certification of
each BNF supporting completeness/exclusions is one sufficient arithmetic
route, not a certificate for the whole descent. Independent explicit
class/unit certificates can substitute; data used only to find an exactly
verified witness need not become extra completeness premises.

These execution-specific objects and their validation are not supplied by
this source memo. In particular, the E4 raw upper bound remains E0 until
the applicable class/unit and descent hypotheses are discharged. No rank
equality, full basis, saturation, rational-original-X census, or H is
accepted. Access succeeded for the needed primary statements; the gap is
application/certificate closure, not an inaccessible theorem.

<a id="s120"></a>

## 120. E4 global norm

Statements and finite conclusions

**C93.** For EVERY root rho of h=T^4-4T^3+6T^2+9, let F=Q(rho), E be exact C90 source E4 under X=4x,Y=8y+4a3, and L=F(theta) with R(theta)=0 for its integral monic cubic Y^2=R(X). For S EXACTLY all finite primes dividing Rprime(theta), V={z in L*: ord_P(z) even for every P outside S}/L*^2 has dimension11, and G=ker(N_L/F:V to F*/F*^2) has dimension5. EVERY class of G has a UNIQUE bit product of the original ordered T119 five generators d1,...,d5; equivalently z=product(d_i^b_i)*w^2 for unique bits and w in L* up to sign. EVERY projective E(F) point has delta(O)=1 or delta(X,Y)=[X-theta] in G, including all denominators.

### Proof

#### T120 — complete global Kummer norm space

2026-09-09. Exact working argument at E1, with canonical certificate
checks completed. The final verification index binds this proof and review.
E4 in this text is the **name of the source curve**, not evidence level4.

##### 1. Statement and fixed objects

For EVERY root rho of h(T)=T^4-4T^3+6T^2+9, put F=Q(rho). Use the
exact C90 source E4 and change coordinates by X=4x, Y=8y+4a3. Then

    E: Y^2=R(X)=X^3+A X^2+B X+C,
    A=14-14rho+(34rho^2-10rho^3)/3,
    B=288-168rho+(256rho^2-88rho^3)/3,
    C=432-3680rho+(6352rho^2-1600rho^3)/3.

Let L=F(theta), R(theta)=0, and let S be ALL finite primes of L
dividing D=R'(theta). All valuations below are normalized integral
valuations of nonzero fractional elements; there is no positivity,
primitive-integer or integral-point restriction. Define

    V={z in L*: ord_P(z) even for every finite P outside S}/L*^2,
    G=ker(N_L/F: V -> F*/F*^2).

The conclusion is dim_F2 V=11 and dim_F2 G=5. More precisely,
the five elements d1,...,d5 in the unique original `LS2gen =` line of
the pinned T119 trace form a basis of G. Thus EVERY z representing a
class of G has a UNIQUE bit vector (b1,...,b5) with

    z=(d1^b1 ... d5^b5) w^2, some w in L*.

The vector is unique; w is unique only up to sign for that vector.
The ordered classes and all rational coefficients are bound by
input-data.json and certificate.json, not identified just by dimensions.
For EVERY P in E(F), delta(O)=1 and delta(X,Y)=[X-theta] belong to G.

No claim here identifies G with the Kummer image or the Selmer group.
There are no local negative certificates in T120, no rank<=2 conclusion,
no full Mordell-Weil basis, saturation, rational-X census, or H result.

##### 2. Field/model and arithmetic premises

C85 identifies a=(-rho^3+4rho^2-3rho)/6 with a^2=rho and
O_F=Z[a], a^4-2a^3+3=0. The coefficients above are integral, since

    A=20+20a-4a^2-4a^3,
    B=384+176a-80a^2-64a^3,
    C=480+3200a-2080a^2-32a^3.

The displayed coordinate change has inverse x=X/4,y=(Y-4a3)/8,
preserves O, and takes the C90 equation exactly to Y^2=R(X).
C90 supplies nonsingularity. C91's no2-torsion result also implies
R has no F-root and is irreducible (a reducible cubic has a root).
The certificate additionally identifies the relative algebra with the
irreducible degree12 absolute polynomial in the pinned input: theta is
its root, rho=beta(theta), h(beta)=0, and R(theta)=0. The exact degree12
coefficient map is invertible. Hence this is the actual extension of
degree3 over the specified embedded F, not a degree-only identification.
Characteristic zero gives separability and D is nonzero and integral.
All identifications transport along rho -> any other root of h.

The new canonical arithmetic uses fresh bnfinit(...,1) objects and
FULL bnfcertify(...,0)=1 for BOTH F and L. The exact unit bases used
by the certificate are bound to those certified groups, including a
unimodular coordinate comparison if a freshly reconstructed BNF chooses
different fundamental units. Both full class groups have order1;
torsion unit groups are precisely {1,-1}; signatures are (0,2)/(0,6).
Thus there are respectively1 and5 fundamental units, not just that many
independent units. The source contracts and their versions are in
sources.md. Full flag0 certification, not raw BNF or certification flag1,
is the arithmetic completeness premise. PARI class/unit/ideal primitives
are a shared trusted computational dependency; this is NOT a second
independent proof of their algorithms and does not warrant E3.

##### 3. Complete support and complete square-class bases

The certificate records the full ideal factorization of D in the
maximal order of L, with prime HNF matrices, normalized exponents,
absolute ramification and residue degrees. Every listed prime has an
explicit nonzero generator pi_j and verified equality (pi_j)=P_j.
The equality is of whole ideals, not just their norms or a prime power.
The independent checker binds the full support by fresh factorization
and exact ideal identities. Canonical certificate rows
(p,e,f,ord_P D), in the actual canonical HNF order, are

    (2,12,1,40), (3,6,1,1), (3,3,1,9),
    (7,1,2,2), (7,2,2,5).

The final certificate, with precise HNFs, determines the order and
identities of the primes. These five do NOT mean all primes above2,3,7
in L, nor all rational divisors of the absolute polynomial discriminant.

Here is the full infinite-to-finite argument. For any z occurring in
the definition of V, unique fractional-ideal factorization gives

    (z) = (product_{P_j in S} P_j^{n_j}) * a^2,

where n_j=ord_{P_j}(z) and a is a fractional ideal supported outside S.
Since the FULL class group is trivial, a=(t), for some t in L*.
Then u=z/(t^2 product pi_j^{n_j}) has zero valuation at every finite
prime and is an ordinary unit. Every such unit is uniquely

    u=(-1)^e product_{i=1}^5 u_i^{m_i}, e in {0,1}, m_i in Z.

Consequently the ordered list B_L=(-1,u1,...,u5,pi1,...,pi5) spans V
modulo squares. To prove independence, if a bit product of B_L is a
square in L*, its S-valuations first force all five pi bits to vanish.
Its square root then has zero finite valuations, hence is an ordinary
unit. The FULL unit decomposition forces all five unit bits and the
sign bit to vanish. In particular -1 is not a square: such a square
root would be a torsion unit of order4, contrary to the certified full
torsion group. This proves the basis and dim V=11/cardinality2048.
All negative n_j,m_i and fractional t are included. Equivalently the
S-class2-torsion contribution vanishes because Cl(L)=1; it has not
been discarded from a rank heuristic.

For F take T to be ALL five primes above the rational primes2,3,7,
and choose their exact principal generators q1,...,q5. The same proof,
using F's full class group, full one-unit basis v and torsion {±1},
gives the independent complete basis B_F=(-1,v,q1,...,q5) for

    W={c in F*: ord_q(c) even outside T}/F*^2.

It has dimension7. Its inclusion into F*/F*^2 is injective: a square
root of a T-unit necessarily has zero valuations outside T. This
remains true when representing W by T-units after ideal-square removal.
Using all five base primes is a safe superset and does not constrain
the answer to match the six-row coordinates of the old pilot.

##### 4. Exact relative norm and original-basis completeness

The norm of any z in V has even valuations outside T, because

    ord_q(N_L/F z)=sum_{P|q} f(P/q) ord_P(z)

and every P over q outside T lies outside S. Norms therefore land in W.
More strongly, each actual B_L generator is an S-unit, whose norm is
a T-unit. The certificate provides exact integer exponent vectors e_j
and identities

    N_L/F(B_L[j]) = product_{k=0}^6 B_F[k]^{e_j[k]}.

Torsion exponents are interpreted modulo2; ordinary and prime exponents
are arbitrary integers. Reducing these identities modulo squares gives
a 7-by11 matrix M with column j equal to e_j mod2. The independent
checker computes N_L/F by the determinant of multiplication on the
THREE-dimensional F-algebra with basis(1,theta,theta^2), using exact
rational-coefficient arithmetic. Producer norms use PARI's nested
relative algebra. In particular N_L/F(-1)=-1, whereas the absolute
degree12 norm is +1. The latter cannot be substituted.

For every original d_i, the certificate provides its exact class
coordinate c_i in B_L and an explicit square reconstruction (or an
exact full integer-exponent reconstruction from which that witness
follows). Full signed integer exponents are checked before parity.
Independent parsers identify precisely the same five original elements,
not recomputed generators carrying the same name. Independent exact
products verify every field identity. The finite checker computes all
2048 images under M and the span of the five c_i; equality of the two
sets, rank(M)=6 and rank(c_1,...,c_5)=5 prove

    ker(M)=span(c_1,...,c_5), |ker(M)|=32.

In the canonical certificate the explicit rows, in declared basis
orders, are

    M = 10111111100
        01001010111
        00000010000
        00000001000
        00000000100
        00000000011
        00000000000

and the original columns c1,...,c5 have ambient integer bit masks
12,22,36,5,1536, respectively (least significant bit is the -1 class).
These integers are in the NEW eleven-element basis; they do not replace
the ORIGINAL five-bit point masks1 and5. In coordinates x0,...,x10,
M x=0 is equivalently

    x6=x7=x8=0, x9=x10, x1=x4,
    x0=x2+x3+x4+x5       (all in F2).

Thus x2,x3,x4,x5,x9 are five free coordinates. The five c_i above
are an independent basis of these solutions: c5 handles x9, c2 handles
x4, c3 handles x5, c1 handles x3, and c4 supplies the remaining x2.
The canonical run confirms these same exact rows and all32 solutions.

Section3 is what makes these finite sets exhaustive of V and G.
Five square norms alone would not show that. Exact matrix and coordinate
rows, canonical control results and their digests are recorded in the
final verification index. Both canonical stages exit0; all19 package
checksums pass. Arithmetic acceptance is combined with the semantic review,
not substituted for that review.

##### 5. Every point is contained, including denominators and O

For an affine point P=(X,Y), irreducibility of R gives X-theta !=0 and
Y !=0. Monicity and the relative degree3 give

    N_L/F(X-theta)=R(X)=Y^2.

It remains to prove even valuations outside S, not assume integrality
of every point. Fix a finite place q of F. If ord_q(X)<0, the monic
leading term of the integral R has strictly least valuation, so
2 ord_q(Y)=3 ord_q(X). In particular ord_q(X) is even. Since theta
is integral, for every P above q,

    ord_P(X-theta)=e(P/q) ord_q(X),

also even, including negative values.

If ord_q(X)>=0, all ord_P(X-theta) are nonnegative. Let P outside S
have positive valuation on X-theta. Reduction then gives theta=X in
the residue field of P, and R'(theta) is a unit. Therefore the residue
of X is a simple root of R over the base residue field k_q. Hensel's
lemma splits a UNIQUE linear factor T-r over F_q in that residue disk;
the complementary factor is a unit on the disk. In the decomposition
L tensor_F F_q this is the unique factor whose theta reduces to X,
and that factor is F_q itself. Thus P has e(P/q)=f(P/q)=1 and every
other prime above q has valuation0 on X-theta. The norm identity gives

    ord_P(X-theta)=ord_q(N_L/F(X-theta))=2 ord_q(Y),

which is even. This uses the simple local factor only; no maximality
of the entire power order O_F[theta] at q is assumed. If the valuation
is0 there is nothing to prove. Finally delta(O)=1 satisfies both
conditions. Hence EVERY E(F) point maps into G.

This is also the usual Kummer homomorphism: evaluating the monic
line-intersection identity R(T)-ell(T)^2=product(T-X_i) at theta
gives product(X_i-theta)=ell(theta)^2. Vertical lines, O, inverse
points and tangent multiplicities give the same square-class law.
The kernel=2E theorem is supplied by Simon Propositions1.1–1.2 with
the verified hypotheses; T119/kummer-obligations.md §2 also gives an
elementary halving argument. T120 needs only the proved containment;
it does not use a rank or local-solubility conclusion from those memos.

The previously checked positive identities d1*w1^2=X(P1)-theta and
d1*d3*w2^2=X(P2)-theta retain original masks1 and5. Their immutable
T119 point output has SHA256
91518c9ba188e2d584169c27f60af1e85ac7b0886e2e011154647807ae4482c8,
with exact PARI roots plus independent full Fraction products documented
by T119 verification.md. They are REUSED positive evidence, not claimed
as freshly rerun here. Identifying d1,...,d5 above prevents any basis
renumbering; by the homomorphism, mask4 is delta(P2-P1).

##### 6. Evidence scope and remaining step

The full universal argument combines exact algebra, complete field
class/unit certification, a finite independently checked norm matrix,
and a semantic review. Target E1 only. Shared PARI arithmetic does not
satisfy whole-proof E3 independence; there is no Lean proof or E4/E5
request. C85,C90,C91 are accepted field/model/no2 dependencies. T119's
trace and positive identities supply fixed data, not a rank premise;
C92 remains E0/testing and is not retroactively promoted.

This verified G closes the global-completeness gap from T119. The
next potential step is to certify seven direct local negatives and
their transformations, transporting them through the known global
four-class subgroup. Until that is done, the raw four survivors and
rank upper2 from T119 remain unaccepted.

### Sources

#### T120 — S-unit coordinates and the relative norm: primary sources

Checked 2026-09-09. Source-only GO for the bridges below, not acceptance
of the actual support, unit basis, dimensions 11/5, or original five
classes. No mathematical computation, controller/Git mutation, or old
package edit was performed. The Beal Orchestrator skill limited this
handoff to the assigned source artifact and primary reference bytes.

##### 1. Sources and pinned versions

- PARI Group, *Catalogue of GP/PARI Functions*, live
  [General number fields](https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html),
  headings `bnfsunit`, `bnfissunit`, `bnfisunit`, `bnfunits`,
  `bnfisprincipal`, `bnfcertify`, `bnfinit`; technical documentation,
  undated rolling webpage. Reuse the unchanged T119 snapshot
  `artifacts/m2/t119-e4-descent-v1/references/PARI-live-General-number-fields.html`,
  SHA-256 `53f16a147793081a8c219bdd39531b9d3fb25513660b42fc74c456e5661ae117`.
  Relevant current contracts were checked live and against the installed
  **PARI 2.17.3 STABLE** manual; no equality of entire rolling editions is
  asserted. The installed environment prefix is
  `.tools/mamba-root/envs/beal-sage/`.
- Installed `share/pari/doc/usersch3.tex`, SHA-256
  `27106bf192794fe62aa2c7c4de25a80d54cc3b1a913c6ffc97f40de466a8dfef`:
  `bnfisprincipal` line19781; `bnfissunit` 19852; `bnfisunit` 19857;
  `bnfsunit` 20056; `bnfunits` 20083; `rnfeltnorm` 25391.
  These are source-line locators, not invented printed pages.
  Installed `share/pari/pari.desc`, SHA-256
  `af92ef8b8c8698834fbc0f7a7e6fc616f48dc206dbad0061bba2857871aeb0c7`,
  is a second installed interface record, not independent mathematics.
- PARI Group, release **2.17.3**, native file
  `src/basemath/bnfunits.c`, obtained unchanged from the
  [official release archive](https://pari.math.u-bordeaux.fr/pub/pari/unix/pari-2.17.3.tar.gz).
  Pinned here as `references/bnfunits.c`, SHA-256
  `d642836b1219364d39c9ff49ffc11efd0b0d9fc3e50faa3c00f3ca7ce4a79a95`.
  Header copyright 2020, GPL version2-or-later; copyright year is not
  a release date. Source data was read, not compiled or executed.
- Denis Simon, *Computing the rank of elliptic curves over number fields*,
  LMS J. Comput. Math. **5** (2002), 7–17,
  [DOI](https://doi.org/10.1112/S1461157000000668), published 17 April2002,
  revised 27 February2002. Reuse
  `artifacts/m2/t119-e4-descent-v1/references/Simon-2002-number-field-2descent.pdf`,
  SHA-256 `8ea49fb36313c3e484bf1976ccbcbcb8fe0341973545c4dd532559841a33e303`.
  Printed page = one-based PDF page+6. The 2002 paper is not identified
  with later Simon/Sage code; T119's source memo remains unchanged,
  SHA-256 `163f5fb2edf2d5ba01bfbc872601134614a091c15b897c57eb7b21e14547787e`.
- J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author
  course notes, [live author PDF](https://www.jmilne.org/math/CourseNotes/ANTc.pdf).
  Reuse `artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`,
  SHA-256 `de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
  Printed page = one-based PDF page-2. The live author URL was opened
  again; relevant passages and existing archive hash were checked.

##### 2. Documented PARI contracts

All BNF-dependent completeness requires correct class/unit data.
`bnfinit(P,1)` retains exact data; it does not remove GRH. Full
`bnfcertify0(bnf,0)=1` does. Certification flag1 alone permits incomplete
units. A certified class-group quotient of order1 proves class number1,
but does not certify a unit basis.

| API | Contract relevant here |
|---|---|
| `bnfsunit(bnf,S)` | S lists field prime ideals. Output `v[1]` generates S-units **modulo ordinary units**; `v[5]` describes the S-class group; `v[6]=S`. |
| `bnfunits(bnf,S)` | `U[1]` orders nonunits, fundamental units, torsion generator. |
| `bnfisunit(bnf,x)` | Coordinates are fundamental-unit exponents, then torsion exponent in `[0,w)`. Empty column means nonmembership. |
| `bnfisunit(bnf,x,U)` | Coordinates use `U[1]`, with U from `bnfunits`; this argument is not a numerical flag. |
| `bnfisprincipal(bnf,I,flag)` | Default1 returns `[e,t]`, with `I=(t)*product(g_i^e_i)`. Class number1 gives empty e legitimately. Bit1 requests t; bit2 forces precision increases; bit4 requests compact t. Missing t can be an empty-column sentinel. Flag0 supplies no generator. |

Native signatures: `bnfsunit(GEN,GEN,long prec)`,
`bnfisunit0(GEN,GEN,GEN U)`, `bnfisprincipal0(GEN,GEN,long flag)`.
Factored inputs to unit decomposition assume membership; certify it
separately. An exact reconstruction is not a completeness certificate.

##### 3. Legacy ordering: checked in the actual release source

Current documentation marks `bnfissunit` obsolete and omits its ordering.
The pinned **2.17.3** `bnfunits.c` resolves this directly:

- `bnfissunit_i`, lines340–348, returns ordinary-unit coordinates and
  nonunit coordinates as two separate blocks.
- `bnfissunit`, lines380–388, concatenates **ordinary fundamental units,
  torsion, then `bnfsunit(...)[1]`**. Its native signature is
  `GEN bnfissunit(GEN bnf, GEN bnfS, GEN x)`.
- `bnfisunit0`, lines357–365, concatenates the blocks in the reverse
  order for a `bnfunits` input. The two interfaces must not share an
  unlabelled coordinate convention.
- `bnfisunit`, starting at line22, returns the torsion exponent as an integer
  reduced modulo w. `make_unit`, lines305–337, includes denominator
  handling through its helpers and assumes S-unit membership for a
  factorization-matrix input. This is a limited source inspection, not
  an audit proving every native routine correct.

Historical corroboration, not the native-version premise: official
[PARI2.11.1 manual](https://pari.math.u-bordeaux.fr/pub/pari/manuals/2.11.1/users.pdf),
§3.13.15 p320, gives that legacy order. Karim Belabas's
[2.12.1 announcement](https://pari.math.u-bordeaux.fr/archives/pari-announce-20/msg00005.html),
16 September2020, “Compatibility issues”, records the torsion exponent's
change from `t_INTMOD` to `t_INT` and the interface's obsolescence.
No historical modular-integer representation is assumed for 2.17.3.

##### 4. Abstract scope and square classes

Simon **§1.1 and Propositions1.1–1.2, p8**, assume a number field F,
a nonsingular `Y^2=R(X)`, and monic integral irreducible cubic R over F.
For L=F(theta), the Kummer homomorphism sends O to1 and an affine point
to `[X-theta]`, has kernel2E(F), and has square relative norm.
There are no positivity, primitive-integer, or class-number-one
hypotheses in these statements.

**Proposition1.3, p8**, gives the abstract decomposition of V as
`U_L,S/U_L,S^2` and `Cl_S(L)[2]`; it is not a supplied explicit basis.
Include infinite places in Simon's S; the finite support used by PARI
has the same valuation conditions. **Proposition1.4's first proof
paragraph, p9**, proves containment using every prime dividing
R'(theta), including negative valuations. T120 need not use the sharper
discriminant-restricted support in the proposition's final statement.

Milne **Theorem3.20 p53**, class-group definition **p54**, and
**Theorem3.29 p57** give unique fractional-ideal factorization in number
fields and the meaning of class number1. **Theorem5.11 and its proof,
p90**, give the S-unit valuation map with ordinary units as its kernel,
rank `r1+r2+|S|-1`, and torsion equal to all roots of unity.

Elementary bridge, not a separately numbered source assertion: these
ideal facts give the exact sequence

    1 -> U_L,S/U_L,S^2 -> V -> Cl_S(L)[2] -> 1.

With class number1, every outside-S fractional ideal square can be
removed by an element square. Hence the first map is onto. It is
injective because a square root of an S-unit in L has zero valuations
outside S. Negative valuations are allowed throughout.

##### 5. Least sufficient acceptance conditions for this route

The following are application requirements, not claims that T120 has
already met them.

1. Identify the actual fields, maximal orders and embeddings. Prove the
   complete finite support of R'(theta), including every field prime,
   not just every underlying rational prime.
2. Supply complete ordinary units and full torsion for L, and establish
   class number1. Full flag0 certification of the exact BNF supporting
   the chosen data is sufficient. An independent complete certificate
   may substitute. Full rank or successful reconstructions alone do not
   establish completeness; a fresh BNF need not retain an old basis.
3. For each P in S, give a nonzero pi_P with the exact ideal equality
   `(pi_P)=P`, not merely P-power principality or the correct norm.
   Then valuations make their free directions independent, and every
   S-unit is uniquely an ordinary unit times their integer powers.
   Together with step2 and square removal this identifies V completely.
   Retain the torsion generator zeta of order w: using -1 instead can
   lose its square class when w is divisible by4. Over a number field
   w is even, so the exponent of a full torsion generator reduces modulo2.
4. Fix a target S-unit square-class basis in F that injects into
   `F*/F*^2`, with sufficient support to contain every column norm.
   Prove its completeness/independence, or supply another exact
   square-class test. A safe support superset is permitted.
5. Compute **relative** norms for the fixed F-embedding and check exact
   reconstruction of each column in that declared target basis before
   reducing exponents modulo2. Then exact binary linear algebra gives
   the kernel. Identify the old five columns by class equalities and
   prove independence and spanning; five square-norm elements alone
   do not suffice.

Milne's **“Review of norms and traces”, p31**, defines norm as the
determinant of multiplication on a finite free algebra; it is
multiplicative and sends a base scalar c to `c^[L:F]`.
**Corollary2.20 p32** gives the conjugate product for separable fields.
Thus the relative degree3 multiplication determinant is an exact
independent column check; absolute degree12 norms cannot replace it.
For support, ideal norm definition **p68** and **Proposition4.1(c) p69**
give `(N_L/F z)=N_L/F((z))`, extended to fractional z by division.

The live [stable PARI contract](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#rnfeltnorm)
and installed manual line25391 specify `rnfeltnorm(rnf,x)` as this
relative norm into the base field. Absolute-to-relative conversion must
respect the actual polynomial and embedded base, not merely field degree;
see `rnfeltabstorel`, installed line25314, and `rnfequation` line25473.
No norm-search completeness, local solubility, Selmer equality, rank bound,
Mordell–Weil basis, or H is imported by this memo.

Access/interpretation status: the obsolete API's documentation gap was
resolved by release-source inspection. The remaining obligations are the
actual certificate conditions above. No unresolved source gap forces a
larger research scope or a claim about openness.

<a id="s121"></a>

## 121. E4 local obstructions

Statements and finite conclusions

**C94.** For EVERY root rho of h(T)=T^4-4T^3+6T^2+9, let F=Q(rho), a=(-rho^3+4rho^2-3rho)/6, and E be the exact C90 source E4 under X=4*x_source,Y=8*y_source+4*a3, so Y^2=R(X). Let L=F[theta]/R(theta), and d1,...,d5 be the ORIGINAL ordered generators identified by C93. For m in {2,8,10,18,24} at the unique prime P2=(a-1) over2, and m in {16,26} at the degree-two unramified prime Q7 over7, there are NO X,Y in F_v with Y!=0 and w in (L tensor_F F_v)^* satisfying Y^2=R(X) and X-theta=(product_i d_i^bit_i(m))*w^2. The GLOBAL Kummer image delta(O)=1,delta(X,Y)=[X-theta] is exactly the four original masks {0,1,4,5}; ker(delta)=2E(F), E(F)/2E(F) has order4, and rank E4(F)=2.

### Proof

#### T121 — seven local obstructions and rank E4(F)=2

2026-09-09. Complete E1 working argument with canonical exact certificate.
Read with verification.md and the final independently authored semantic
review. Acceptance is recorded separately by the controller. E4 denotes
the curve, not an evidence level. No E3 or formal-proof claim is made.

##### 1. Exact field, model, and claim

For EVERY root rho of h(T)=T^4-4T^3+6T^2+9 put F=Q(rho).
C85 identifies a=(-rho^3+4rho^2-3rho)/6, a^2=rho,
O_F=Z[a], g(a)=a^4-2a^3+3=0. We use the exact C90 E4 model,
with X=4*x_source and Y=8*y_source+4*a3:

    E: Y^2=R(X)=X^3+A X^2+B X+C,
    A=20+20a-4a^2-4a^3,
    B=384+176a-80a^2-64a^3,
    C=480+3200a-2080a^2-32a^3.

This pointed isomorphism preserves the entire group. C91 supplies
smoothness, irreducibility of R over F, torsion-freeness of E(F), and
Z-independence of the specified points P1,P2. Set L=F[theta]/(R(theta)).

C93 supplies the COMPLETE global Kummer containing group G of dimension5,
with the ORIGINAL ordered T119 generators d1,...,d5 as a basis. The
original mask m means the class of product d_i for its five binary bits.
It does not mean a mask in C93's larger eleven-generator ambient basis.

We exclude the seven original masks 2,8,10,18,24 at the unique
prime P2 of F over2 and16,26 at the unramified degree-two prime Q7 over7.
Precisely, for each representative alpha_m the claimed local obstruction
is absence of X,Y in F_v, Y!=0, and w in (L tensor_F F_v)^* with

    Y^2=R(X),   X-theta=alpha_m*w^2.                 (1)

This is a statement about units of an etale algebra, not a naive Kummer
value at local 2-torsion. It includes every finite GLOBAL point, since
C91 implies Y!=0 there. A nonzero global element stays a unit in each
local tensor factor. Local 2-torsion need not be classified for this proof.

Premise L is established by the exact class associations, necessary
conic/quartic maps, complete local obstructions and independent checks
below. Sections4–6 then give rank E4(F)=2. No full basis, saturation,
rational-original-X census, H, or Selmer equality is asserted. All
calculations are in Q[T]/h, so every chosen root transports the result
through its field isomorphism; no special complex embedding is assumed.

##### 2. Meaning of the transformation certificate

Multiplication of alpha by a nonzero square in L changes neither (1)
nor its solvability over a completion. The certificate ties each linear
representative ACTUALLY USED directly to the original mask by an equality

    alpha_linear=alpha_m*s^2,   s in L^*.

Checking this single identity, s nonzero, and the vanishing theta^2
coefficient subsumes every old conic-solving, content or inversion step.
Those algorithms are only historical witness finders, not premises to
reproduce. For example an inversion N(alpha)/alpha has ratio
(r/alpha)^2 when N(alpha)=r^2, r!=0; the direct certificate already
accounts for it. No negative conclusion is drawn from a root search.
The masks16/26 conics use the original products directly, with no
intermediate trace representative at all.

For alpha_linear=u-v*theta, v!=0, the relative norm is

    r^2=u^3+A*u^2*v+B*u*v^2+C*v^3.

The candidate binary quartic is

    q(S,T)=S^4-2*(A*v+3*u)*S^2*T^2+8*r*S*T^3
           +(A^2*v^2-2*A*u*v-4*B*v^2-3*u^2)*T^4,
    v*Z^2=q(S,T),  (S,T)!=(0,0).                  (2)

Equivalently W^2=v*q(S,T), W=v*Z. The factors v and v^-1
represent the same square class but omitting the twist does not.
Any affine quartic reduction must be tied by an exact invertible
homogeneous variable substitution and square rescaling to (2). A map
merely constructing some points of E from (2) is insufficient: we need
that EVERY input (1) yields a point of (2), with all exceptional charts.
The separately authored transformation-bridge.md gives this necessity
and the analogous ternary conic necessity for quadratic alpha, by exact
polynomial identities and explicit maps, including the zero-coordinate
branches. Its identities and the concrete substitutions are independently
checked below; it does not rely on a generic inverse being surjective.

##### 3. Why the finite dyadic ball certificate excludes all local points

Put pi=a-1. Then g(pi+1)=pi^4+2*pi^3-2*pi+2 is Eisenstein2,
so P2=(pi), v(pi)=1 and v(2)=4, with residue field F2. Every element
of F_P2 is uniquely sum_{i=0}^3 c_i*pi^i, c_i in Q2. For a nonzero
element its valuation is

    min_i (4*v2(c_i)+i).                           (3)

The nonzero summands have different valuations modulo4 and hence there
is no cancellation of the least valuation. For zero use +infinity,
not an arbitrary large integer. In particular integrality is equivalent
to c_i in Z2 for every i. For N>=1, membership in (pi^N) is equivalent
to each coefficient divisible by 2^max(0,ceil((N-i)/4)). Thus a COMPLETE
set of representatives of O/(pi^N) is the coordinate box

    0<=c_i<2^max(0,ceil((N-i)/4)),   i=0,1,2,3,

of cardinality 2^N. Multiplication reduces modulo the displayed monic
polynomial of pi and the four coefficient moduli. This exact quotient
ring may be implemented independently of a number-field ideal API.

Suppose an integral binary quartic f(S,T) has a local projective point
W^2=f(S,T), (S,T)!=(0,0). Scale S,T by their minimum valuation and
W by its square so min(v(S),v(T))=0. Either T is a unit, giving the
chart W'^2=f(s,1) with s integral, or S is a unit and T/S is in pi O,
giving W'^2=f(1,t) with t in pi O. The second chart includes t=0,
the points at infinity; together the charts cover every point. Since f
is integral, W' is integral too. Reducing modulo pi^N must give one of
the square residues {w^2: w in O/(pi^N)}, INCLUDING0, at one of these
arguments. If the complete enumeration has no such argument in either
chart, there is no local point. This only uses the NECESSITY of square
reduction, not a claim that finite square residues always lift.

The selected implementation uses a smaller finite partition into balls,
not full enumeration of a needlessly large modulus for x. A ball
B(c,n)=c+pi^n*O splits into EXACTLY B(c,n+1) and
B(c+pi^n,n+1). This follows from the residue field being F2. Starting
from B(0,0) in the first chart and B(0,1) in the reciprocal chart,
a finite full binary tree with both children at each internal vertex
covers every argument in those charts. Prefix/center checks ensure
no ball is omitted or substituted. One cannot just count leaf records.

Write the exact Taylor expansion

    f(c+t)=f(c)+sum_{j=1}^4 d_j*t^j,
    D(c,n)=min_{j>=1}(v(d_j)+j*n),

where d_j are divided derivatives (binomial coefficients), not ordinary
derivatives without the factorial correction. For every t in pi^n*O,
v(f(c+t)-f(c))>=D. A terminal exclusion is valid in either case:

1. k=v(f(c)) is finite and odd, and D>k. Then every value on the
   ball has the same odd valuation, so none is a square.
2. k is finite and even, D>=k+9, and the residue of f(c)/pi^k
   in O/pi^9 is not among the COMPLETE square-residue set. Every
   normalized value on the ball has the same residue, while dividing
   by pi^k preserves being a square. Hence none can be a square.

The complete ring has512 elements; its square set is enumerated exactly
with0 included. These are necessary exclusions only: no Hensel
sufficiency assertion is used in case2. A zero center value cannot be
excluded by either test. Coefficients can be fractional: the Taylor
valuation bound and normalized unit test still hold. The tree is finite
with an explicit depth/node stop; an unresolved leaf means incomplete,
never a negative conclusion. The independent checker reconstructs every
center, exact Taylor bound and terminal predicate and proves prefix
completeness of both charts.

For the producer's positive stop/control only, the familiar converse at
precision9 also holds for units: if u is congruent to s^2 modulo pi9,
then s is a unit and v(s^2-u)>=9>2*v(2s)=8. Hensel's square-root
criterion gives a root in the completion. Thus the producer may stop
when a center is a local square; this converse is not used to certify
any negative leaf. The exact infinity control uses center value1, whose
square root1 is explicit. Its additional finite-point example uses
1+pi9 and the same strict Hensel bound. The ring/twist/tree checks remain
the sole negative arithmetic predicates.

An even uniformizer power may first clear coefficient denominators by
a square rescaling of W. An odd normalization requires keeping its
twist and cannot be silently discarded. Actual tree depths, leaf counts,
ring sizes and square-value exclusions are supplied by
the canonical independent certificate in Section7. A finite set of tested rational
points without this complete residue argument would not prove L.

At Q7 use the factorization

    g(T)=(T-5)^2*(T^2+T+6) modulo7.

The quadratic discriminant is5 modulo7, a nonsquare, so this factor
defines the degree-two place with residue F49. It is coprime to T-5;
C85 identifies this as the unramified place, with uniformizer7. Arithmetic
in its residue field is modulo T^2+T+6, not modulo a linear factor.
Every rational nonzero residue is a square in F49, and the character
of an arbitrary nonzero residue u is u^24. In particular -1 is square.

For a ternary conic t^2=d*s^2+e*z^2 with d,e nonzero, remove their
even valuation powers by square substitutions in s,z. Write the resulting
coefficients 7^epsilon*u,7^eta*v, epsilon,eta in {0,1}, with u,v units.
The following elementary residue obstructions exclude ALL projective
solutions, not just affine ones:

- epsilon=0,eta=1 and u nonsquare in F49;
- epsilon=1,eta=0 and v nonsquare in F49;
- epsilon=eta=1 and -v/u nonsquare in F49.

For the first case, a putative primitive triple reduces to t^2=u*s^2
mod7, forcing t,s divisible by7. Then z must be a unit, but the two
sides have incompatible valuations (>=2 versus1). The second case is
symmetric. In the third case t is divisible by7 and at least one of
s,z is a unit; reducing after division by7 forces u*s^2+v*z^2=0,
requiring both units and -v/u a square. This contradiction includes
zero coordinates, hence all points at infinity of any affine conic chart.
The equivalent odd-prime Hilbert sign is -1, but no black-box negative
Hilbert routine is required. Actual valuations, residues and which case
applies to masks16/26 are verified in the new exact certificate.

##### 4. Full GLOBAL Kummer homomorphism and kernel

Define delta(O)=1 and delta(X,Y)=[X-theta] in L^*/L^{*2} for finite
points. R is irreducible, so these are nonzero and Y!=0. For a nonvertical
secant or tangent l(T), the identity

    R(T)-l(T)^2=product_{i=1}^3 (T-X_i)

includes intersection multiplicities. Evaluating at theta gives
product (X_i-theta)=l(theta)^2. The latter is nonzero because a
polynomial of degree<=1 cannot vanish at theta unless identically zero;
that zero line cannot meet E in F-points because R has no F-root.
Together with the line group law and delta(-P)=delta(P), this proves
the homomorphism property. Vertical lines give P,-P and O and an
already-square product; the identity O is covered. In particular 2E
is contained in ker(delta).

Conversely suppose X-theta=b^2. Changing b to -b if necessary gives
N(b)=-Y. Let b_i be its three conjugates and s1,s2,s3 their elementary
symmetric functions, all in F, with s3=-Y. Direct expansion gives

    R(X+z)-(-s1*z-Y)^2=z*(z-s2)^2.                 (4)

Indeed sum b_i^2=s1^2-2s2 and sum_{i<j} b_i^2*b_j^2=s2^2-2s1*s3.
The point Q=(X+s2,-Y-s1*s2) lies on E; the displayed nonvertical line
is tangent at Q and its third intersection is -P. Hence 2Q=P. If
s2=0 the identity is a triple intersection, the flex relation gives
the same result, and no division by s2 has been used. O=2O. Therefore

    ker(delta)=2E(F),  E(F)/2E(F) is isomorphic to im(delta). (5)

This elementary global proof does not use a parity conjecture about
Sha, nor an assertion that a computed local set is exactly the Selmer group.

##### 5. Transport of seven negatives through global cosets

The pinned T119 positive identities, independently checked in this
new certificate, are delta(P1)=mask1 and delta(P2)=mask5. Thus the
subgroup of four classes (dimension2 over F2)

    H0={0,1,4,5}

is in the global image: use O,P1,P2-P1,P2 respectively. Its four
classes are distinct by the accepted C93 basis theorem. Every other
five-bit mask has a UNIQUE expression r xor h with

    r in {2,8,10,16,18,24,26},  h in H0.

This is simply deletion of the bits of weights1 and4, not reliance on
the order of a descent loop. If a global point P had that mask,
subtract the displayed global point Q_h to obtain mask r. The result
cannot be O since r is a nonzero global class. It is therefore a
finite global point with Y!=0 and would furnish (1) at the specified
completion, contradicting the corresponding verified local negative.

Consequently L implies im(delta)=H0 and |E(F)/2E(F)|=4. We use
translation only in E(F), so no special local 2-torsion Kummer rule,
local pruning heuristic or full Selmer equality is being assumed.

##### 6. Finite generation and rank

The number-field Mordell-Weil theorem applies to the smooth elliptic
curve E over the number field F: E(F) is finitely generated. The exact
primary reference is Milne, Elliptic Curves, second edition (2021),
ChapterIV opening Finite Basis theorem, p105/PDF110, with its general
number-field proof extension in IV.4.12–4.13, pp127–128. Pinned source
bytes and full unconditional scope are bound in sources.md. C91 proves
this group is torsion-free, so E(F) is isomorphic to Z^r, and its
quotient by doubling has order2^r. Equation(5) and the four-class image
therefore imply r=2, consistent with C91's independent lower bound2.

Finite generation is ESSENTIAL: the additive torsion-free group Q is
2-divisible yet has rank1 and trivial quotient by doubling. A small
doubling quotient without this theorem would not bound rank. Even a
rank2 equality does not prove that P1,P2 form a full integral basis:
an odd-index subgroup can have the same image modulo2. Saturation and
rational-X completeness remain separate, unresolved obligations.

##### 7. Canonical verification and evidence boundary

The canonical-v1 producer and independent checker both exited0 on
2026-09-09T12:13:01–02UTC, from committed source
0e5f39a07312fbcb1787d1853a92a26e46f93c83. The producer passed11
reference and29 arithmetic controls; the checker passed617 residue
reference groups and17 certificate/bridge controls. Its local arithmetic
uses only system-Python integers/Fractions and the pinned inherited
Fraction field helpers, not PARI. Exact coefficient identities for all
five linear and both quadratic cases are checked by evaluating the
homogeneous quadratic forms at the three coordinate vectors and their
three pairwise sums. These SIX evaluations determine every coefficient
over characteristic zero; this is polynomial identity checking, not an
unjustified finite sampling of all local points.

The independent review also records its supplementary generic symbolic
identity checks. Canonical certificate SHA-256:
2ccb127f66b5523257a31aebf4a53146bf5e4e5e398b920b0d3b9510785c06e7.
Both full charts, every leaf, the exact square table/basis conversion,
Q7 Hensel residues and positive point identities pass. The two original
producer pilots and both checker development results are retained;
they are not additional proof levels. The conclusion is the full E1
local/rank statement C94, relying on accepted C85,C90,C91,C93 and the
explicit new argument. C92's historical E0 verdict remains unchanged.

The canonical data, identical to both producer pilots, are:

| Original mask | Place | Direct leaves | Reciprocal leaves | Maximum depth |
|---|---|---:|---:|---:|
| 2 | P2 | 20 | 1 | 6 |
| 8 | P2 | 24 | 1 | 7 |
| 10 | P2 | 20 | 1 | 6 |
| 18 | P2 | 20 | 1 | 6 |
| 24 | P2 | 7 | 1 | 6 |

There are96 leaves total. The full512-element ring O/pi9 has24
distinct square residues, including0. The actual unreduced quartics
are integral at P2, as checked coefficient by coefficient by the producer;
the independent negative predicate also works with fractional coefficients
and does not assume unproved integrality.
No quartic-reduction algorithm is needed: each polynomial is formed
directly from the verified linear representative and norm root.

Both Q7 conics have (v(alpha),v(c))=(-1,-2). In the residue basis
(1,bar(a)) modulo a^2+a+6, their normalized unit pairs are

| Mask | alpha*7 | c*49 |
|---|---|---|
| 16 | (3,0) | (4,5) |
| 26 | (5,5) | (6,4) |

Multiplying the conic V^2=alpha*U^2+c*W^2 by49 gives

    (7V)^2=7*(7alpha)*U^2+(49c)*W^2.

Each c*49 residue is nonsquare: its quadratic norm to F7 is6 or3,
respectively, both nonsquares in F7. This is the second elementary
case of Section3 after an invertible projective variable change. The
certificate and independent checker establish these actual valuations
and residues, without accepting the pilot's local-symbol labels as a
proof premise. Thus L holds, the full global Kummer image has exactly
four classes, and the unconditional finite-generation bridge proves
rank E4(F)=2. Full basis/saturation and H remain unresolved.

### Transformation bridge

#### T121 — necessary class-to-conic and class-to-quartic maps

2026-09-09. Explicit algebraic bridge for review, target E1 only.
This proves necessary maps, not any of the seven local obstructions,
the original representatives' square identities, a rank result, or H.
No local Selmer-group theorem or completeness of Simon's algorithms
is used. Source locators and pinned bytes are in `sources.md`.

##### 1. Domain and coefficient convention

Let k be a field of characteristic zero, let

    R(T)=T^3+A*T^2+B*T+C

be separable, and put D=k[T]/(R), with theta the image of T. D may be
a product of fields. Its basis is (1,theta,theta^2). Let delta be a
UNIT of D with N_D/k(delta)=r^2, r in k^*. The necessary-map input is

    X,Y in k, Y != 0, Y^2=R(X),
    z=u+v*theta+w*theta^2 in D^*,
    delta*z^2=X-theta.                                      (2)

The right side is a unit because its determinant norm is Y^2 != 0.
Define quadratic coefficient forms by

    delta*z^2=q0(u,v,w)-q1(u,v,w)*theta+q2(u,v,w)*theta^2.

Thus (2) gives q0=X, q1=1, q2=0. In particular q1 is MINUS the
theta coefficient. In every occurrence below,

    delta=a-b*theta+c*theta^2,

so b is MINUS the linear coefficient, including when c is nonzero.
All formulas allow arbitrary k-coefficients and denominators.

For the application, k is the indicated completion of F. A global
finite point has Y != 0 by C91; a global square-class witness becomes
a unit of D after scalar extension. No value of a local Kummer map
at local 2-torsion is needed. The global point O has identity class
and is handled separately; it is not in the seven nonidentity classes.

##### 2. Quadratic representative: a necessary homogeneous conic

Set

    alpha=(A*b+B*c-a)*c+b^2,
    beta=A^2*b*c+A*B*c^2+A*b^2-C*c^2+a*b,
    d=a+A*b+(A^2-B)*c,
    e=-A*a-A^2*b+B*b+(-A^3+2*A*B-C)*c,
    f=(A^2-B)*a+(A^3-2*A*B+C)*b
        +(A^4-3*A^2*B+B^2+2*A*C)*c.

Multiplication modulo R gives exactly

    q2=c*u^2+d*v^2+f*w^2-2*(b+A*c)*u*v
        +2*d*u*w+2*e*v*w.

The multiplication matrix of delta, with columns in the fixed basis, is

    M_delta = [ a,  -C*c,       C*(b+A*c)          ]
              [-b,   a-B*c,     B*b+(A*B-C)*c      ]
              [ c,  -b-A*c,     a+A*b+(A^2-B)*c    ].

In particular det(M_delta)=r^2. Define

    U=c*u-(b+A*c)*v+d*w,
    V=alpha*v-beta*w,
    W=r*w.

Direct expansion, using det(M_delta)=r^2, gives the polynomial identity

    V^2-alpha*U^2-c*W^2 = -alpha*c*q2.               (3)

This can be checked coefficient by coefficient in u,v,w; no extraction
of a square root of U, V or W is involved. The change-of-variables
matrix is triangular with determinant c*alpha*r.

Consequently, if c*alpha != 0, EVERY input (2) yields the nonzero
triple (U,V,W) on the projective conic

    V^2=alpha*U^2+c*W^2.                            (4)

Nonzeroness follows from invertibility of the linear map and z != 0.
No coordinate was divided by: U=0, V=0 and W=0 are all covered.
The notation U^2=alpha*V^2+c*W^2 denotes the same conic after simply
swapping the labels U,V. An independently proved absence of points
on (4) therefore excludes (2). No converse, conic search, global Hasse
principle, or Hilbert-symbol computation is needed for this implication.

Exceptional coefficients are NOT inputs to an anisotropic conic test:

- If c=0, delta is already linear; use section3.
- If c != 0 but alpha=0, put delta'=r^2/delta. This is equivalent
  to delta by the UNIT square `(r/delta)^2`. The theta^2 coefficient
  of delta' is alpha: it is the (3,1) entry of adj(M_delta), namely
  `b*(b+A*c)-c*(a-B*c)`. Thus delta' is linear and has norm r^4.
  Transport (2) by replacing z with `z/(r/delta)` and use section3.
- Any resulting nonzero scalar representative a, with a^3 a square,
  is itself a square: if a^3=s^2 then `a=(s/a)^2`. Such a branch
  cannot represent a nonidentity class over the global field. It must
  not be rejected by a conic formula with zero parameters.

Replacing alpha,c by alpha*d_alpha^2,c*d_c^2 with nonzero base
scalars preserves projective solubility: (U,V,W) maps to
`(U/d_alpha,V,W/d_c)`. This explicitly covers denominator clearing.

##### 3. Linear representative: an all-input quartic map

Suppose now delta=a-b*theta, with b != 0. Its norm is

    r^2=a^3+A*a^2*b+B*a*b^2+C*b^3 != 0.

The coefficient forms are

    q2=(A*b+a)*v^2+(A^3*b+A^2*a-2*A*B*b-B*a+C*b)*w^2
       -2*b*u*v+2*(A*b+a)*u*w+2*(-A^2*b-A*a+B*b)*v*w,

    q1=b*u^2-B*b*v^2
       +(-A*B*a-A^2*B*b+A*C*b+B^2*b+C*a)*w^2
       +2*(A*B*b+B*a-C*b)*v*w-2*B*b*u*w-2*a*u*v.

Define a new triangular linear map

    U=-2*b^2*u+(A*b^2+a*b)*v+(a^2+2*B*b^2-A^2*b^2)*w,
    V=-b*v+(a+A*b)*w,
    W=r*w,
    K=A^2*b^2-2*A*a*b-4*B*b^2-3*a^2.

Its determinant is 2*b^3*r != 0. Direct expansion gives two identities:

    W^2-U*V=b^2*q2,                                          (5)

    U^2-2*(A*b+3*a)*W^2+8*r*V*W+K*V^2
       =4*b^3*q1+2*b^2*(A*b-a)*q2.                          (6)

These are identities in u,v,w using only the displayed norm equality;
they can be checked independently by polynomial multiplication. For
an input (2), (5) gives W^2=U*V and (6) has right side 4*b^3.

Put

    Q(lambda,mu)=lambda^4-2*(A*b+3*a)*lambda^2*mu^2
                   +8*r*lambda*mu^3+K*mu^4.

Consider the weighted projective quartic

    b*Yq^2=Q(lambda,mu),                                    (7)

where (lambda,mu,Yq) has weights (1,1,2), and lambda,mu are not both
zero. Every input (2) gives a k-point of (7), as follows.

**Case V != 0.** Multiply (6) by V^2 and use (5):

    Q(W,V)=4*b^3*V^2.

Thus the affine coordinates

    xq=W/V,  yq=2*b/V

satisfy `b*yq^2=Q(xq,1)`. Equivalently the weighted point is
`[W:V:2*b*V]`. This requires no square root and no extra nonvanishing
assumption on U or W.

**Case V=0.** Equation (5) gives W=0. Since r,b are nonzero, W=r*w
and V=-b*v+(a+A*b)*w imply w=v=0. Equation q1=1 now gives
`b*u^2=1`. Therefore `[1:0:u]` is a point at infinity of (7).
This branch must not be discarded just because an affine inverse
formula has a zero denominator.

These cases are exhaustive. In particular, it is unnecessary to
assert that a generic quartic-to-elliptic inverse map covers every
input: the forward necessary map has been exhibited directly.

##### 4. Charts, square shifts, and controls

The equation (7) has no point with lambda=mu=0 because b != 0.
Its complete two-chart presentation is

    mu != 0:      b*yq^2=Q(xq,1),
    lambda != 0:  b*yq'^2=Q(1,tq),

with `tq=1/xq`, `yq'=yq/xq^2` on the overlap. The second chart includes
infinity tq=0, and the first includes xq=0. For the producer's square
form, use `Zq=b*Yq`: equation (7) is equivalent, on both charts, to

    Zq^2=b*Q(lambda,mu).

Thus b*Q, not Q or Q/b without an explicit ordinate rescaling, is
the tested polynomial in that convention. Over a discretely valued
field, integral xq plus the reciprocal chart with v(tq)>0 cover every
finite xq and infinity. Any assumed integrality of the ordinate still
needs justification from the actual coefficient valuations.

If `delta_new=delta_original*s^2` with s a unit of D, replace the
original witness z by z/s. This preserves (2) exactly. A single checked
identity of this form therefore suffices; no unrecorded trace search,
content reduction, or minimization algorithm is a proof premise.
For scalar s this includes clearing denominators by base squares.
The alternative r -> -r changes the quartic by lambda -> -lambda
and cannot change its solubility.

Boundary controls for independent checking:

- `R=T^3-2`, delta=3-theta, r=5, `(X,Y)=(3,5)`, z=1 gives
  V=W=0 and the valid infinity point `[1:0:1]` of
  `Yq^2=lambda^4-18*lambda^2*mu^2+40*lambda*mu^3-27*mu^4`.
- In the same cubic, delta=theta^2+3*theta+9 has alpha=0 because
  `(3-theta)*delta=25`; it belongs to the inversion-to-linear branch,
  not the nondegenerate conic branch.
- A sign change in b without changing the representative, a missing
  factor b in the square-form quartic, or omission of V=0 invalidates
  the respective bridge. A zero norm or zero b is outside section3.

All identities and maps in this file are subject to the independent
coefficient/semantic review. They do not certify the concrete negative
local tests or any ensuing global rank inference.

### Sources

#### T121 — primary source record for necessary conic/quartic maps

Checked live 2026-09-09. Scoped to the maps in
`transformation-bridge.md`, not a source-algorithm correctness claim,
the seven negative tests, rank, full bases, or H. The Beal Orchestrator
skill keeps this work within the assigned proof/source files; no closed
package, controller or Git state is changed.

##### Primary identity and bytes

Denis Simon, *Computing the rank of elliptic curves over number fields*,
LMS Journal of Computation and Mathematics **5** (2002), 7–17,
[DOI 10.1112/S1461157000000668](https://doi.org/10.1112/S1461157000000668).
Published research article: received 29 March2000, revised
27 February2002, published 17 April2002, as printed on p7.
The Cambridge platform date 1 February2010 is not an algorithm revision.

The [live publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8FAFF26D93D01A154C51CF897E4BE6CD/S1461157000000668a.pdf/computing_the_rank_of_elliptic_curves_over_number_fields.pdf)
was opened; the unchanged archived copy is
`artifacts/m2/t119-e4-descent-v1/references/Simon-2002-number-field-2descent.pdf`,
SHA-256 `8ea49fb36313c3e484bf1976ccbcbcb8fe0341973545c4dd532559841a33e303`.
There are 11 pages; one-based PDF page = printed page-6. Publisher
downloads contain changing access watermarks, so a live download is
not asserted byte-identical to the pinned copy. No new PDF was saved.

##### Exact scope and locators

- **Section1.1, Propositions1.1–1.2, p8:** number field F, nonsingular
  `y^2=R(x)`, monic integral irreducible cubic R; no rational 2-torsion.
  The Kummer map has kernel2E(F), sends O to1 and affine points to
  `[x-theta]`, with square relative norm. No positivity, primitive
  integer, class-number-one or GRH assumption is imposed here.
- **Section1.3, pp9–10, equation(1) p10:** expansion
  `delta*z^2=q0-q1*theta+q2*theta^2` and the displayed invertible
  conic change, for `delta=a-b*theta+c*theta^2`, `c*alpha != 0`.
  The next paragraph treats c=0 and alpha=0 by a linear representative.
  Equation(2)'s norm quotient divides by W; its affine expression must
  not silently discard the homogeneous W=0 case.
- **Section1.4, p11 (unnumbered formulas):** for linear delta=a-b*theta
  of square norm r^2 and nonidentity class, b!=0. The triangular
  change gives `W^2-UV=b^2*q2`; parametrization gives
  `4*b^3*y^2=Q(lambda,mu)`, with exactly the Q in the companion bridge.
  The source initially assumes integral a,b. Our direct polynomial
  identities work over any characteristic-zero field, with denominators.
- **Section1.5, Proposition1.7 p12** concerns further minimization and
  requires a specified nonzero transformation determinant. It is NOT
  used here. **Section1.6 and Remark1.9 p13** distinguish local from
  global solubility; bounded point-search failure is not an obstruction.

The companion's explicit forward map and exceptional charts are our
algebraic derivation for independent review, not a newly attributed
numbered theorem. Only necessity for `Y!=0` and an invertible class
witness is required. Extending the identities to a local separable
cubic algebra, possibly split, needs no class/unit or norm-search
completeness assumption. The nonzero witness and invertible linear maps
preserve nontrivial projective coordinates.

##### Code correspondence, not code acceptance

Installed Sage10.9's
`.tools/mamba-root/envs/beal-sage/lib/python3.12/site-packages/sage/ext_data/pari/simon/ell.gp`,
SHA-256 `f137f61c596b4d86c72c294b46bccb8743beac55e5373d74ec7265baaf708800`,
has header version06/04/2011. Lines1677–1731 extract a,b,c, with
b=minus the linear coefficient, and construct the conic transformation.
Lines1770–1783 form the unreduced square polynomial `b*Q(x,1)`;
lines1815–1828 use a quartic-to-class inverse transformation.
These later bytes are not equated with the published 2002 program.
The direct forward implication does not rely on that inverse code.

T119's `local-audit.md` and `kummer-obligations.md` were read as prior
E0 obligation records, not source theorems or accepted local negatives.
Its unchanged `sources.md`, SHA-256
`163f5fb2edf2d5ba01bfbc872601134614a091c15b897c57eb7b21e14547787e`,
records the earlier source verification. This source subtask does not
use a full local Selmer-group/pruning assertion.

##### Finite generation required for a later rank inference

J. S. Milne, *Elliptic Curves*, second edition, World Scientific, 2021,
published monograph; [author PDF](https://www.jmilne.org/math/Books/EC2.pdf),
verified live on 2026-09-09 in T119. Reuse the unchanged primary archive
`artifacts/m2/t118-elliptic-independence-v1/references/Milne-Elliptic-Curves-2ed-2021.pdf`,
SHA-256 `646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee`.

**Chapter IV opening, unnumbered Theorem (Finite Basis), printed p105 /
one-based PDF p110:** for every elliptic curve E over a number field F,
E(F) is finitely generated. No GRH, rank, positivity or primitivity
hypothesis is imposed. **Remark IV.4.12 p127** extends the height
argument to number fields; **Proposition IV.4.13 and the following
sentence p128** give the finite-basis argument and its number-field
extension. These printed pages correspond to PDF132–133.

Elementary application: finite generation gives
`dim_F2(E(F)/2E(F))=rank(E(F))+dim_F2(E(F)[2])`.
It therefore supplies the rank bridge after an actual quotient bound.
Torsion-freeness alone cannot replace it: the additive group Q has
Q/2Q=0 but is not finitely generated. No rank bound is proved here.

##### Application cautions and gaps

Every proposed trace representative must be related to the ORIGINAL
class by an exact nonzero square witness. Its displayed r must satisfy
the exact relative norm equality. For conics check c*alpha!=0; for
quartics check b*r!=0. Independently reject all local points in BOTH
quartic charts, including infinity, at the actual ramified dyadic or
degree-two 7-adic completion. Zero needs its own valuation treatment.

Source access succeeded. There is no missing source bridge for these
necessary implications; the generic identities, concrete class shifts,
and complete local certificates still require their assigned reviews.
No global Hasse principle for genus-one curves or finite-search
completeness has been assumed.

<a id="s122"></a>

## 122. E4 five adic index

Statements and finite conclusions

**C95.** For every root rho of T^4-4T^3+6T^2+9 and F=Q(rho), let E be the exact C90 source E4 and H0=<P1,P2> its ordered C90 points. Both places above5 have good reduction, with full reduced orders7 and128. The finite index I=[E(F):H0] satisfies gcd(I,70)=1. H0 and E(F) have equal images in the product of both residue groups and equal closures in E(F tensor_Q Q5).

### Proof

#### T122 — finite-index control and the full local closure at 5

2026-09-09. Complete working proof with canonical certificate, E1 only. Read with
the final index, exact certificate, sources and independent review.
E4 denotes the source curve, not an evidence level.

##### 1. Statement and fixed objects

For EVERY root rho of h(T)=T^4-4T^3+6T^2+9 put F=Q(rho), and use the
exact source E4 and ordered points P1,P2 of C90. Let M=E4(F) and
H0=Z*P1+Z*P2. H0 is a subgroup; it is not the rational-point premise
called H in T112. C91 and C94 imply M is torsion-free of rank2,
and P1,P2 are Z-independent. By number-field Mordell-Weil finite
generation, M is isomorphic to Z^2 and I=[M:H0] is a finite positive
integer. No known value of I, or claim I=1, is assumed.

The new conclusion is gcd(I,70)=1. The two full
reduced-group orders above5 are7 and128, so N=896=2^7*7 and this is
equivalent to gcd(I,5*N)=1. It implies that H0 and M have the same image in the
product of those residue groups and the same closure in

    B = E4(F_v1) x E4(F_v3) = E4(F tensor_Q Q5).

Every root rho is covered by transport through its characteristic-zero
field isomorphism, which also transports the two distinguished prime
ideals and points. There is no positivity, primitivity, special complex
embedding or conjectural rank/class-number hypothesis.

##### 2. Both places over 5, models, and all-point reduction

C85 gives a=(-rho^3+4rho^2-3rho)/6, a^2=rho,
O_F=Z[a], g(a)=a^4-2a^3+3=0, Disc(F)=3024. Modulo5,

    g(T)=(T-3)*(T^3+T^2+3T+4).

The cubic has respective values4,4,2,4,1 at0,1,2,3,4, so has no
root and is irreducible. The factors are coprime. These are ALL the
factors, giving exactly two unramified places, of degrees1 and3.
Their residue fields are F5 and F5[s]/(s^3+s^2+3s+4); a reduces
to3 or s, and rho reduces to4 or s^2. This agrees with the accepted
C85 local decomposition; 5 does not divide the maximal discriminant.
In particular F_v1=Q5 and F_v3 is the unramified cubic extension.
The producer uses instead the equivalent rho description
h(T)=(T+1)*(T^3+T+4) modulo5. Its cubic coordinate is rho; the
canonical checker uses the same encoded coordinates with independently
implemented integer quotient-field arithmetic, not PARI. It checks
irreducibility, the actual h-root and derivative, and every source
coefficient and point reduction. A separate preliminary a-coordinate
census uses rho=s^2; it is supplementary, not the canonical bridge.
The identified defining root, not equality of field cardinalities alone,
binds the certificate to the source model and its degree-three place.

The exact source equation is y^2+a3*y=x^3+a2*x^2+a4*x+a6, with

    a2=(21-21rho+17rho^2-5rho^3)/6,
    a3=-15+4rho^2-rho^3,
    a4=(108-63rho+32rho^2-11rho^3)/6,
    a6=(-378-399rho+338rho^2-95rho^3)/6.

The two P_i coordinates are fixed by the pinned literal C90 input,
not selected afresh to obtain better reductions. All coefficient and
displayed point denominators are units at5. The certificate checks
nonzero reduced discriminant at BOTH places. The invertible integral
shift X=x+a2/3, Y=y+a3/2 gives a short Weierstrass equation, fixes O,
and commutes with reduction (2 and3 are units). Thus the curves have
good reduction at both places; integrality alone would not prove it.

For each selected auxiliary degree-one place (q,r), the certificate
checks q prime, h(r)=0 and h'(r)!=0 moduloq, integrality of source
coefficients/point coordinates, and nonzero reduced discriminant.
Hensel lifts r to a root in Z_q, and C85 irreducibility gives an
embedding F into Q_q, with completion Q_q. The same integral shift
to short form applies because selected q>3.

Reduction at each good place is a homomorphism on EVERY projective
point, not merely the affine integral points used as generators.
Scale projective coordinates to integral coordinates with a unit;
their reductions give a point of the smooth special fiber. The
reduction theorem in Milne II.4.1, with its finite-extension version
in II.4.3, gives the group homomorphism and the local filtration below.
The checked affine formulas compute these genuine reductions of P_i.
This use is distinct from injectivity of prime-to-characteristic
torsion. Nonmembership in ell times a reduced group uses only a
homomorphism commuting with multiplication, not a torsion-injection
theorem and not an assumption that every global point is affine integral.

##### 3. What a complete finite quotient certificate proves

Fix an odd prime ell. For a finite good-reduction group G_v, compute
the FULL set ell*G_v={ell*T:T in G_v}, including O. For every nonzero
pair (u,v) in {0,...,ell-1}^2, a certificate supplies a selected place
at which u*red(P1)+v*red(P2) is outside ell*G_v.

If u*P1+v*P2 belonged to ell*M, its reduction would belong to
ell*G_v at every such place, a contradiction. Since P1,P2 are a
Z-basis of H0, the resulting map H0/ell*H0 -> M/ell*M is injective.
All pairs are considered moduloell, not merely a list of individual
generators, and a group order divisible byell alone proves no such
injectivity. The independent checker reconstructs full G_v and its
multiplication image rather than accepting the producer's order tags.

Injectivity implies ell does not divide I. Indeed, if the finite
abelian group M/H0 had order divisible byell, it would have a nonzero
element killed byell. Represent it by Q outside H0, so ell*Q belongs
to H0. Its class in H0/ell*H0 cannot be zero: otherwise ell*Q=ell*R
for some R in H0, and torsion-freeness of M gives Q=R. This nonzero
class would map to zero in M/ell*M, a contradiction. This proof
includes all integer coefficients and all possible ell-primary index
powers; no finite height bound on Q is assumed.

For ell=2, C94 already gives that the two point classes are independent
and span the four-element group M/2M (their Kummer masks are1 and5).
Thus the same argument shows2 does not divide I. The present certificate
must cover EVERY odd prime divisor of5*N, not merely5, before the
coprime-index conclusion is accepted. A failed finite search means an
unresolved certificate, never proof that an extra division point exists.

##### 4. Why coprime index gives equality of the FULL local closures

At either place v over5, good reduction gives subgroups E_v^n,
n>=1, with E_v^1 the reduction kernel and

    E4(F_v)/E_v^1 = Ebar_v(k_v),
    E_v^n/E_v^(n+1) = (k_v,+).

The subgroups E_v^n form a neighborhood basis of O and intersect in O.
This is Milne II.4.1(b)-(d), proof pp63-64, extended to complete
discrete valuation fields by II.4.3 p65. Its proof uses Hensel and
the parameter x/y near O and applies to our finite residue fields
and residue characteristic5. No infinite-residue-field exception
arises. The integral short model makes the p!=2,3 hypothesis explicit.
Equivalently the associated formal group has integral coefficients,
linear addition term S+T, and its degree>=2 terms vanish on the
successive quotients. Minimality is unnecessary for this good model.

Put B_n=E_v1^n x E_v3^n. Then B_n is an open subgroup of B,
the B_n form a neighborhood basis, and for EVERY n>=1,

    |B/B_n| = N * (5*125)^(n-1) = N*5^(4(n-1)).       (1)

This covers the full finite residue component and the entire pro-5
kernel. If gcd(I,5*N)=1, choose an integer j_n with

    j_n*I = 1 modulo |B/B_n|.

For any P in M, I*P belongs to H0 because I annihilates M/H0.
Thus j_n*I*P belongs to H0 and differs from P by an element of B_n:
the order of the finite group B/B_n annihilates its every element.
Consequently every neighborhood P+B_n meets H0, for EVERY P in M.
It follows that M is contained in the closure of H0, and taking
closures proves equality because H0 is already contained in M.
At n=1 the same argument proves equality of the two reduction images.
Neither the integer I nor j_n needs to be effectively known for this
existence proof: the finite certificates establish its coprimality.

This is stronger than equality of rational p-adic logarithm spans.
It does NOT assert that either subgroup is dense in all of B, nor
that the common reduction image is the FULL product residue group.
It asserts equality of the images/closures of the two GLOBAL subgroups.
Local torsion and potentially unrealized residue classes are not erased.

##### 5. Falsifiers for omitted hypotheses and remaining census work

Finite-index alone is insufficient. In B=Z5, the dense subgroup
M=Z and H0=5Z have equal Q5 span but closures Z5 and5Z5.
Prime-to5 index alone also need not cover the finite component:
take B=Z/7Z x Z5, M generated by(1,1), and H0=7M. By the Chinese
remainder theorem M is dense in B, whereas H0 has closure{0}x Z5,
despite index7 being prime to5. These genuine group counterexamples
explain both factors5 andN in the sufficient criterion.

Even I=1 would not prove the required rational-original-X census.
The relevant function is the C90 function

    X_original(P) = kappa/(t*x_source(P)+R4) for P!=O,
    X_original(O) = 0,
    kappa=7*(rho^3-4rho^2+6rho),
    t=-rho^3+4rho^2-5rho+6,
    R4=-3rho^3+6rho^2+5rho-15.

C90 proves the finite-point denominator is nonzero over F. The new
closure result is a premise for studying the inverse image of the
diagonal Q5 under this function at BOTH places. It does not compute
that inverse image, prove an analytic zero bound, or identify which
local points are global. In particular source x in Q is not the
required condition. Full Mordell-Weil basis, saturation at other
primes, the rational-X census, the T112 premise H and Beal remain
unproved. No source's unverified basis or Chabauty output is imported.

##### 6. Canonical arithmetic result

The first producer pilot and the independent reference counts give
the two local orders7 and128, hence N=896. The full selected finite
quotient rows are:

| Saturation prime ell | Residue characteristic q | rho modq | Full group order |
|---|---:|---:|---:|
| 5 | 23 | 9 | 30 |
| 5 | 73 | 6 | 60 |
| 7 | 5 | 4 | 7 |
| 7 | 23 | 12 | 28 |

The complete coefficient kernels are the following lines, with
(u,v) referring to u*P1+v*P2:

    ell5: at(23,9), u=0; at(73,6), v=3u modulo5.
    ell7: at(5,4), v=4u; at(23,12), v=6u modulo7.

For ell5 the intersection forces both coordinates zero; for ell7
it gives2u=0 modulo7 and again both zero. The full multiple-image
sizes in these four rows are6,12,1,4, respectively; the certificate
lists their actual points, not just those counts. Source-coordinate
reductions of(P1,P2) are((7,9),(6,1)), ((69,16),(71,43)),
((3,3),(0,3)), ((15,17),(10,5)) in the same row order.
At the two5 places, the discriminants are1 and1+3rho+rho^2;
the latter is s^2+4s in the supplementary a-residue description and is
nonzero. Exact group enumeration includes the point O in every row.

For each ell the two quotient maps therefore jointly have only the zero
coefficient pair in their kernel. The bound251 already suffices;
no extension to2003 is needed and no full prime-place census is
claimed. Canonical-v1 ran from source commit
d7a9f3c94794960ffe498b1968941545abcb3812 at12:50:11–12UTC.
Producer and independent checker both exited0, in0.1645s and0.2647s.
The full six group rows have260 point entries; all23 multiple-image
entries and all coefficient pairs pass. Producer13 reference plus31
arithmetic controls and checker16233 reference plus14 certificate
controls pass. No warning occurred; producer stderr is eight JSON
progress lines, checker stderr is empty. All16 package sums pass.

The actual certificate SHA256 is
8079065d7a8eae4aee29c2b16783b7a7ad0a8b3bfa52a0747cd5182fd307e2ed;
independent result SHA256 is
f30877ac7aadcf3472a9324fd68eec8c07e7f8f74e3ba5267a37424a656d91ac.
Both agree byte-for-byte with their final development counterparts.
The full CLI also rejected an honestly incomplete residual-kernel
fixture in development; it did not produce a successful result file.
Development details and their terminal-only checker logging limits
are recorded in the implementation notes. The canonical run supplies
the full process records and source/input snapshots. The independent
semantic review and verification index bind the final proof and bytes;
controller acceptance is a separate event. This remains one reviewed
universal E1 argument, not a second independent full proof or E3.

### Sources

#### T122 — finite-index, reduction, and local-closure sources

Primary-source check: 2026-09-09. Sources and application obligations only;
no new point, rank, reduced-group order, saturation, or zero calculation.
The particular input is C90's E4 over F=Q(rho), with its original-X map,
C91's independent points, and C94's rank-two and mod-2 image conclusions.
No old proof or source artifact is changed or reaccepted here.

##### 1. Direct bridge used by the selected closure proof

J. S. Milne, *Elliptic Curves*, second edition, World Scientific, 2021,
published monograph. [Author PDF](https://www.jmilne.org/math/Books/EC2.pdf).
No finer mathematical revision date is stated. Reused archive:
`artifacts/m2/t118-elliptic-independence-v1/references/Milne-Elliptic-Curves-2ed-2021.pdf`.
SHA-256 `646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee`.

**II §4, pp62–64, Theorem 4.1(b)–(d):** for an integral nonsingular
short Weierstrass equation over Qp, reduction on E^0 is a surjective
homomorphism to the nonsingular reduced points, with kernel E^1.
For n>=1, E^n/E^(n+1) is the additive residue field; the intersection is O.
The coordinate definition on p62 and topology/proof on pp63–64 supply the
identity-neighborhood filtration. With good reduction E^0=E. Minimality
is not required in this finite-residue-field setting.

**II Remark 4.3, p65:** the short-equation argument assumes p!=2,3 and
extends to complete discretely valued fields. The extra minimality caveat
concerns infinite residue fields, absent here. Thus it covers both finite
unramified extensions of Q5, not merely degree-one places. **Corollary
4.2(a), p64** also gives prime-to-p divisibility of E^1, but is not needed
for the selected finite-quotient argument. PDF pages are printed pages+5.

Application obligations: establish integrality and nonsingularity at both
primes above 5; transport a generalized model by integral invertible
changes using 2 and 3 as units. Reduction of an arbitrary point is
projective, not restricted to integral affine coordinates. Local residue
degrees and full reduced orders are mathematical certificate inputs,
not conclusions taken from this reference.

##### 2. Bruin's precise finite-index replacement

Nils Bruin, *Chabauty methods using elliptic curves*, J. reine angew.
Math. **562** (2003), 27–49, published article.
[DOI](https://doi.org/10.1515/crll.2003.076);
[author-hosted published PDF](https://www.cecm.sfu.ca/~nbruin/bruin_crelle.pdf).
New archive `references/Bruin-2003-Chabauty.pdf`, 23 pages, SHA-256
`bd6ddab8d4f0ebff6f1964db9722cb14b7827bf2e8c55f798faaa3cbb2fea061`.

**§4.2, pp42–45:** number fields Q subset K subset L, elliptic curve E/L,
and cover E->P1; seek L-points with K-rational image. Chosen primes are
unramified over the base prime, satisfy the stated residue-characteristic
valuation bound, and have good curve and cover reduction. The reduction
classes and analytic parameters in their common kernel must cover the
global points. The paragraph spanning **pp44–45** replaces full generators
by full global reduction information and a local-integer module containing
the global reduction kernel; a kernel-subgroup index prime to the residue
characteristic suffices.

**Lemma 4.2, p45** is a particular test for that index: p>2 is unramified
over Q, E is good at every prime above p, *every reduced group order is
prime to p*, and the B_j reduce to O everywhere. A p-divisible finite
index forces a nontrivial mod-p linear dependence among the first-order
local parameters. T122 does NOT invoke this test or assume 5 does not
divide its N. **Lemma 4.1, pp43–44**, gives specific power-series
zero-uniqueness criteria; rank<[L:K] alone is not such a criterion.

##### 3. Author explanation and current software contract

Bruin, *Some ternary Diophantine equations of signature (n,n,2)*,
published in W. Bosma and J. Cannon (eds.), *Discovering Mathematics with
Magma*, Algorithms and Computation in Mathematics 19, Springer, 2006,
pp63–91. [Author publication locator](https://www.cecm.sfu.ca/~nbruin/publications.shtml),
[author manuscript](https://www.cecm.sfu.ca/~nbruin/nn2.pdf).
Archive `references/Bruin-nn2-author.pdf`, SHA-256
`f4baf53ebcf0957581fe21e4280c49f7ec0a3afad7a3c1534ae55795d5e7d380`.
This is a 34-page author manuscript with its own pagination, not silently
the published page layout. Its PDF creation metadata is 2004-09-09;
that is not asserted to be a theorem revision date.

**§7, manuscript pp22–24:** unramified odd p, good scheme-morphism
reduction, reduction-kernel cosets, and formal logarithms describe the
method. The paragraph on **p24** explicitly distinguishes finite-field
image-index control from prime-to-p index for Zp power-series parameters.
It explains why only finitely many saturation primes enter the returned R.
Printed Magma examples are public, but none is an E4 computation or an
independent certificate for this task.

Official [Magma handbook, Curves over Number Fields, Elliptic Curve
Chabauty](https://magma.maths.usyd.edu.au/magma/handbook/text/1568),
**V2.29, 3 August 2026**, live checked 2026-09-09:

- `Chabauty(MWmap,Ecov)` returns V,R; V exhausts rational-image points
  in the supplied subgroup G. It exhausts E(K) when its finite index is
  coprime to R. Termination is not guaranteed.
- `Chabauty(MWmap,Ecov,p)` requires good reduction of E AND Ecov above p.
  Returns N,V,R,L: N bounds points in G, possibly infinity; coprime finite
  index extends the bound to E(K); L together with V covers the candidate
  cosets in G. Supplying `Cosets` restricts the quantified input region.
- `IndexBound` restricts prime divisors of returned R and can prevent
  termination. Example H133E24 illustrates known odd index with R=16
  after `IndexBound:=2`; a separate p=3 example returns R=4. Thus returned
  R, not a blanket full-basis demand, is the documented completeness test.

This is an API contract, not a claim that Magma is available or was run.
The browser accessed the official documentation; a direct archive request
returned HTTP 401, so no HTML archive/hash is claimed.

##### 4. T122 interpretation — independent sufficient criterion, not a source theorem

Let A=E(F), H=<P1,P2>, I=[A:H], and let B be the product of the two
local groups above 5. With residue degrees 1 and 3 and N the product of
the full reduced orders, the proposed proof uses the filtration to obtain
`|B/B_n| = N*5^(4*(n-1))` for n>=1. It then uses multiplication by I
and a modular inverse on each finite quotient. This is the root author's
elementary argument to be reviewed, not an E4 conclusion from Milne or
Bruin. The sufficient condition `gcd(I,5*N)=1` is stronger than some
possible Chabauty index requirements but does not require I=1.

Equal Q5-spans of logarithms follow abstractly from finite index; equal
integral closures or full reduction coverage do not follow from that fact
alone. Similarly, the two separate reduction images do not by themselves
identify their joint image. The selected product-quotient proof addresses
both gaps. C94's mod-2 spanning supplies the intended odd-index inference;
the other prime-to-index obligations still require the new certificates.

The source bridge is GO for this stated criterion, subject to those input
and proof checks. No positivity, primitivity, GRH, analytic-rank, or source
basis hypothesis is part of the standard statements. No full basis,
zero count, rational-original-X census, or T112 rational-point premise is
accepted here. The future census must use C90's extended map
`kappa/(t*x_source+R4)`, with value 0 at O, not bare source x; its good
reduction, all infinity/pole charts, joint rational residue classes, and
effective local zero bounds remain separate obligations.

<a id="s123"></a>

## 123. E4 joint residue

Statements and finite conclusions

**C96.** For every root rho of h=T^4-4T^3+6T^2+9, F=Q(rho), exact C90 source E4 and ordered P1,P2, the joint image J of E4(F) at the two places over5 has order448 and index2 in G=Ebar4(F5)xEbar4(F125), with rho4 and rho^3+rho+4=0 respectively. The full kernel of (m,n)->red(mP1+nP2) is Z(28,0)+Z(4,16). The original-X function f=kappa/(t_scale*x+R4), f(O)=0, extends as a good finite flat degree-two cover over both valuation rings and all local f values are integral. Among the 448 canonical representatives 0<=m<28,0<=n<16, exactly (0,0),(10,8),(10,14),(14,2),(18,14),(22,2),(22,8) have equal embedded original-X residues, with common values0,4,3,3,3,3,4. Every global point with f in Q lies in the union of these seven representatives plus the closed local subgroup generated by 28P1 and4P1+16P2; that subgroup is exactly the continuous image of Z5^2, without an injectivity assertion.

### Proof

#### T123 — joint residue disks for the original X on source E4

2026-09-09. Working argument, E1 target. Computational values and final
review are recorded in verification.md. E4 here is a curve name.

##### 1. Objects and scope

For EVERY root rho of h=T^4-4T^3+6T^2+9 let F=Q(rho). Use exactly
the source E4 and ordered P1,P2 from C90, not an asserted full basis.
Put M=E4(F), H0=Z*P1+Z*P2. C85 identifies both completions above5:
K1=Q5 and K3 the unramified cubic extension, with residue fields
k1=F5, rho=4, and k3=F5[r]/(r^3+r+4), rho=r. Write

    B=E4(K1) x E4(K3), G=Ebar4(k1) x Ebar4(k3),
    red:B -> G, B1=ker(red), J=red(H0), L=closure(H0).

C95 proves red(M)=J and closure(M)=L. C90/C91, as used by C95,
give Z-independence of P1/P2; neither I=1 nor any analytic rank
calculation is assumed. C95's full residue group orders are7 and128.
This cycle computes J, the FULL integer coefficient kernel Lambda,
and the finite subset D of J compatible with diagonal original-X
reduction. It proves the associated necessary restriction on all
global rational-original-X points. It does not identify those points.

The original function f on the source curve is

    f(P)=kappa/(t_scale*x(P)+R4) for P finite, f(O)=0,
    kappa=7*(rho^3-4rho^2+6rho),
    u=(-rho^3+rho^2+9rho-9)/6,
    t_scale=u^2=-rho^3+4rho^2-5rho+6,
    R4=-3rho^3+6rho^2+5rho-15.

It is NOT source x. All source invariants/point coordinates and these
map constants are pinned in input-data.json; C90 proves their exact
characteristic-zero identities, not merely congruences at5.

##### 2. Good integral extension and every exceptional chart

Work at either complete discrete valuation ring O_v over5. Put
q=X^3+q2*X^2+q1*X+q0=h/(X-rho), lambda=7, kappa=lambda*q0.
C90 gives the intermediate good cubic

    W: V^2=U^3+Aw*U^2+Bw*U+Cw,
    Aw=lambda*q1, Bw=lambda^2*q0*q2, Cw=lambda*kappa^2,
    U=t_scale*x+R4, V=u^3*(y+a3/2).

All constants are integral at5. Their explicit reductions are

| Scalar | k1 | k3, r^3+r+4=0 |
|---|---|---|
| u | 4 | r^2 |
| t_scale | 1 | r+4r^2 |
| kappa | 3 | 2+2r^2=2/r |
| R4 | 4 | 2+3r+r^2 |

In particular u,t_scale,kappa are units: r is a nonzero cubic
root; t_scale=u^2 and kappa=2/r. The homogeneous source-to-W
linear change has determinant t_scale*u^3, a unit. Its inverse is
integral, it fixes O, and C90's coefficient identities hold over
O_v because all their denominators are units. Source good reduction
from C95 therefore gives a smooth projective W model over O_v.

For completeness, the same C90 quartic charts work OVER O_v, not
just over F. Glue Y^2=lambda*X*q(X) to

    zeta^2=lambda*(1+q2*tau+q1*tau^2+q0*tau^3),
    tau=1/X, zeta=Y/X^2.

The second chart is W's entire affine chart by
(U,V)=(kappa*tau,kappa*zeta), an integral isomorphism. Its tau=0
points are the geometric quartic infinities zeta=+/-sqrt(lambda),
mapping to U=0,V=+/-kappa*sqrt(lambda). They are NOT dropped.
The missing quartic point is P0=(0,0). With A(X)=lambda*q(X),
A(0)=kappa a unit, its regular map on A(X) invertible is

    [U:V:Z]=[Y/A(X):1:X*Y/(kappa*A(X))].

Near O on W put s=U/V, z=Z/V and
d=1-Aw*s^2-Bw*s*z-Cw*z^2. Then z*d=s^3, d(O)=1,
and the integral inverse is X=kappa*s^2/d, Y=kappa*s/d.
These neighborhoods cover the missing points and compose to identity,
as in C90. The cover to P1 is [X:1] in the finite quartic chart and
[1:tau] in the other chart; these agree on overlap. Thus the good
source model has a genuine integral morphism f to P1, including its
geometric poles. On each standard target chart its coordinate algebra
is monic quadratic in Y or zeta, so the cover is finite flat of degree
two, including after reduction. The origin neighborhood covers what
the second chart misses because (X,A(X)) contains the unit kappa.
This proves specialization commutes with f on EVERY
local projective point, not just on affine-integral source points.

The reduction of lambda is2. It is nonsquare in F5, whose nonzero
squares are1 and4, and in k3: a square root there would yield a
degree2 subfield of the degree3 extension, contradicting the tower
degree formula. Consequently neither the residue curves nor the
local curves have rational quartic infinities or W points U=0.
If a finite local original X had v(X)<0, the quartic equation gives
v(Y)=2*v(X) and zeta=Y/X^2 a unit. Reducing its second-chart equation
would give zeta_bar^2=2, again impossible. Hence f(E4(Kv)) is
contained in O_v, with no local poles. This is a statement about
original X, not about source x being integral. In particular every
global rational value f(P)=alpha belongs to Z5.

##### 3. The exact finite image and the full integer lattice

Let p_i be the JOINT reduction of P_i. The producer constructs J
inside G using PARI arithmetic. The independent checker reconstructs
the group and uses breadth-first generation by p1,p2. It never
replaces J by the product of its projections.

The certificate gives positive integers a,c and 0<=b<a with

    a*p1=0, b*p1+c*p2=0,
    Lambda0=Z*(a,0)+Z*(b,c).

The full rectangle R={(m,n):0<=m<a,0<=n<c} maps bijectively onto
the independently reconstructed J. This is an all-integer kernel
certificate: subtract multiples of (b,c) to reduce n modulo c,
then multiples of (a,0) to reduce m modulo a. Every integer pair
therefore has a representative in R, and uniqueness of the image
on R says two pairs have the same joint image exactly when their
difference lies in Lambda0. Thus Lambda=Lambda0, not just a
sublattice. Equivalently, the two checked relations and determinant
a*c=|J| identify the full kernel; either alone would be insufficient.
Negative coefficients and all multiples are included by this argument.

The independent pilot and PARI certificate agree on

    a=28, b=4, c=16, |J|=448, [G:J]=2,
    Lambda=Z*(28,0)+Z*(4,16),
    Q1=28*P1, Q2=4*P1+16*P2.

Thus J is a proper subgroup of the full896-element product. The
448 rows of R are lexicographically ordered by m then n, so the
zero-based row number is16*m+n. The complete diagonal rows are:

| Row | (m,n) | Common original-X residue |
|---:|---|---:|
| 0 | (0,0) | 0 |
| 168 | (10,8) | 4 |
| 174 | (10,14) | 3 |
| 226 | (14,2) | 3 |
| 302 | (18,14) | 3 |
| 354 | (22,2) | 3 |
| 360 | (22,8) | 4 |

All seven represent distinct joint reductions. Both coordinate
points, including their source ordinates, are recorded in the
certificate, so sign choices are not collapsed by the f-value column.

For each rectangle row the certificate records both source points,
both original f values, and whether f3 is the embedded value f1.
The full finite groups, including O, check the source model and all
map values, and confirm there are no residue rational poles.

##### 4. Residue rationality and the necessary global restriction

Define the exact finite set

    D={j in J : fbar3(j3)=embed(fbar1(j1))}.

Every value here is finite by section2. In the canonical cubic
basis, this means fbar3 has zero r and r^2 coefficients AND its
constant coefficient equals fbar1. No square-root sign, branch
point, identity or independent local component is omitted.

For every P in M with f(P) in Q, both local values are the same
alpha in Z5. Because f is the integral morphism proved above,
red(P) belongs to D. Therefore these global points lie in

    union over j in D of (R_j+B1) intersect L,             (1)

where R_j=m*P1+n*P2 uses its certified rectangle representative.
The right side is closed in B, so also contains the closure of
the filtered global set {P in M:f(P) in Q}. It is NOT claimed to
contain all of L, nor that every point of (1) has rational original
X or lifts to a global point with rational X. A congruence modulo5
does not establish equality in Q5 or in Q.

Genuine failure of an incomplete predicate occurs already in J:
128*P1 has cubic component O since128 annihilates that full group.
Its first component is2*p1=(0,2), since128=2 modulo7. The source
equation there is y^2=x^3+4x^2+4x+4 and f=3/(x+4), so its f
pair is(2,0). The cubic higher coefficients vanish, yet the pair
is NOT diagonal. The certificate independently checks this example.
Bare source x is a different function and is separately tested by
actual group elements, not a syntactic mutation of the input. At
6*P1 the two source x values both equal3, while the original f pair
is(4,4+r+r^2), not diagonal. The full exact candidate set above gives
the necessary congruence alpha modulo5 in{0,3,4}. It is not sufficient.

##### 5. The exact kernel closure behind the candidate disks

Let H1=H0 intersect B1. Since B1 is an open and closed subgroup,

    L intersect B1 = closure(H1).                         (2)

Indeed, a point of L intersect B1 is approximated by elements of
H0 in any sufficiently small neighborhood contained in B1, hence
by H1. Conversely closure(H1) lies in both closed sets L and B1.
The lattice identifies H1=Z*Q1+Z*Q2, with
Q1=a*P1 and Q2=b*P1+c*P2. For j represented by R_j, translation
therefore gives the exact equality

    L intersect (R_j+B1)=R_j+closure(Z*Q1+Z*Q2).           (3)

There is also a justified Z5 parameterization, with no injectivity
claim. Milne's filtration, already checked for these completions
in C95, gives B_n neighborhoods and finite 5-group quotients
B1/B_n of order5^(4*(n-1)). For Q in B1, integer multiplication
therefore extends continuously to Z5: any Cauchy sequence of
integers has Cauchy multiples, with a unique limit in compact B1.
This construction is independent of the chosen approximating
integers, additive and continuous. The image of compact Z5^2 by

    (z1,z2) -> z1*Q1+z2*Q2

is closed and contains the dense integer image, so it is exactly
closure(H1). Equations(1)-(3) give a COMPLETE necessary finite
family of local parameter regions. They do not prove the map is
injective or that any local analytic equation has a specified
number of zeros. No independence of p-adic logarithms is presumed.

##### 6. Primary source and evidence boundary

The only external local-topology bridge is J.S. Milne, Elliptic
Curves, second edition, World Scientific2021, II.4.1 pp62-64 and
II.4.3 p65 (PDF pages67-70, one-based). It supplies compactness,
the reduction filtration and its complete-DVR extension. Both
residue fields are finite; characteristic5 satisfies the explicit
restriction different from2,3. The exact pinned archive is
artifacts/m2/t118-elliptic-independence-v1/references/Milne-Elliptic-Curves-2ed-2021.pdf,
SHA256646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee.
Primary URL https://www.jmilne.org/math/Books/EC2.pdf was live
checked2026-09-09; the pinned relevant pages were read in full.

The integral charts, lattice argument and filtered-set topology
are explicit arguments above. Finite arithmetic has an independent
checker; the full universal argument has independent semantic review.
This is E1, not an independent second full universal proof, E3 or
kernel formalization. The source basis assertion and any unverified
Chabauty output are unused. No positivity, primitivity, particular
complex embedding, GRH or conjectural rank assumption is needed.
All roots rho are covered by transporting the field, points and
two places through the corresponding F-isomorphism. The E4 census,
the E2 census, T112 premise H and Beal remain unproved.

<a id="s124"></a>

## 124. E4 local zeros

Statements and finite conclusions

**C97.** For every root rho of T^4-4T^3+6T^2+9 and F=Q(rho), on the exact C90 source elliptic curve E4 let f(O)=0 and f(P)=7*(rho^3-4*rho^2+6*rho)/((-rho^3+4*rho^2-5*rho+6)*x(P)-3*rho^3+6*rho^2+5*rho-15) for finite P. In the joint closure L of E4(F) in the two completions above5, the points whose f-values agree in diagonal Q5 are exactly O. Consequently for every P in E4(F), f(P) is rational if and only if P=O, and its rational-value set is {0}.

### Proof

#### T124 — exact local zeros of the original-X map on source E4

2026-09-09. E1 working argument with independently checked exact data.
E4 is a curve name. This is not a Beal proof or evidence-level E4.

##### 1. Objects, dependencies and diagonal coordinates

For EVERY root rho of h=T^4-4T^3+6T^2+9 put F=Q(rho).
Use the C90 source E4 and its ordered points P1,P2. The source-to-W
isomorphism sends U=t_scale*x+R4, V=u^3*(y+a3/2), and

    W: V^2=U^3+Aw*U^2+Bw*U+Cw,
    f=kappa/U, f(O)=0,
    Aw=42-28rho+7rho^2,
    Bw=-441-1176rho+784rho^2-196rho^3,
    Cw=-18522+12348rho-3087rho^2,
    kappa=42rho-28rho^2+7rho^3.

All other exact constants and source coordinates are pinned by
input-data.json to C90. No source assertion of a full basis is used.

By C85, the index of Z[rho] in OF is12, prime to5, and both5-adic
completions are unramified, of degrees1 and3. Consequently

    A=Z5[T]/(h)=OF tensor Z5 = O_v1 x O_v3

is a free rank4 Z5 algebra with basis1,rho,rho^2,rho^3; h modulo5
is squarefree. Its quotient A_n=A/5^nA uses the ACTUAL polynomial h,
not the cubic residue factor as a characteristic-zero equation.
Let pi:A -> Z5^3 retain the three higher coefficients. An element
of A is in the diagonal Z5 if and only if pi vanishes. This includes
the agreement between the degree-one and cubic constant values;
cubic constancy alone is insufficient, as C96's genuine128P1 shows.

C96 proves good integral source/W models, an integral finite flat
degree2 original-f cover, no local rational poles, and integrality
of f at ALL local points. Thus no potential rational f is lost by
using diagonal Z5 instead of Q5, even for nonintegral source x.

Write B=W(F_v1)xW(F_v3), B1=ker(red), L=closure(E4(F)) transported
to W. By C96 (including C95), every global point with f in Q lies
in one of R+K for the seven R=mP1+nP2 with

    (m,n)=(0,0),(10,8),(10,14),(14,2),(18,14),(22,2),(22,8),
    K=image(Psi:Z5^2 -> B1),
    Psi(z1,z2)=z1*Q1+z2*Q2,
    Q1=28P1, Q2=4P1+16P2.

Also every point of L with diagonal f lies in the same seven-coset
union: reduction of L is the finite image J from C96, and diagonal
f forces its reduction to be in C96's seven-element set D. This does
NOT assert that the union contains every point of L, unfiltered.

The parameter map is continuous and onto K. No injectivity or
p-adic rank2 is presumed. The C96 finite lattice/image work is not
repeated here. This cycle examines the original-f zeros on those cosets.

##### 2. Integral formal parameter and all-depth multiplication

Use s=U/V near O, and w=Z/V in homogeneous W coordinates. Then

    w=s^3+Aw*s^2*w+Bw*s*w^2+Cw*w^3.

The unique formal solution w(s) belongs to s^3 A[[s]], obtained
recursively since the coefficient of w in the defining equation is
a unit at O. Put d=1-Aw*s^2-Bw*s*w-Cw*w^2; then
w*d=s^3, d in1+s^2 A[[s]], and C90 gives

    f(s)=kappa*s^2/d=kappa*s^2+s^4 A[[s]].             (1)

These series converge for s in5A. Milne II.2.7 and Aside4.4 give the
integral formal group law F(s,t) over each O_v and its identification
of the maximal ideal with the reduction kernel. Our model has unit
discriminant, hence is minimal: no integral model can have a smaller
discriminant valuation than zero. Their product gives the law over A.
This is exactly the s=U/V convention, not its negative.

On W, inversion is(U,-V), so s(-P)=-s(P). Thus
F(-s,-t)=-F(s,t). Since2 is a unit, all even-total-degree terms
vanish. In particular

    F(s,t)=s+t+terms of total degree>=3 in A[[s,t]],
    [5]_F(s)=5*s+s^3 A[[s]].                         (2)

No exponential/logarithm coefficient bound is assumed here. For
s in5^a A, a>=1, (2) implies
[5]_F(s)=5*s modulo5^(3a)A. In particular [5] sends5^aA to
5^(a+1)A. The formal-group congruences are valid componentwise even
if one component of s is zero or has larger valuation.

Define l_i=s(Q_i)/5 modulo5A. For y=(y1,y2) inZ5^2, finite integer
addition modulo25 and continuity give

    s(Psi(y))/5 = l1*y1+l2*y2 modulo5A.              (3)

Negative integers follow from inversion; all Z5 values follow from
C96's continuous multiplication. For every e>=0, induction using
(2) and3(e+1)>=e+3 gives

    s(Psi(5^e*y))/5^(e+1)
       = l1*y1+l2*y2 modulo5A.                     (4)

Indeed at each induction step the cubic error has valuation at
least3(e+1), strictly above the required leading coefficient.
This proves the uniform scaling assertion at every depth, not
an extrapolation from a finite precision computation.

##### 3. Finite translated obstruction modulo25

For any of the six nonzero representatives R, its W coordinates
(U_R,V_R) are integral at both places: it reduces to an affine
point. Further U_R is a unit because kappa is a unit and f(R) has
nonzero residue3 or4. Translation by R in the integral good group
followed by f gives a convergent series g_R(s) inA[[s]].

The derivative in the chosen sign convention is

    g_R(s)=f(R)+D_R*s+s^2 A[[s]],
    D_R=2*kappa*V_R/U_R^2.                          (5)

For clarity this also follows directly from the integral Laurent
expansions U(s)=s^(-2)-Aw+O(s^2),
V(s)=s^(-3)-Aw*s^(-1)+O(s). The chord slope between R and the
formal point is s^(-1)+U_R*s-V_R*s^2+O(s^3).
The group formula U(R+Q)=slope^2-Aw-U_R-U(Q) then has
constant U_R and linear term -2V_R*s. Differentiating kappa/U
gives the plus sign in (5). The cleared denominators of these
series have unit constant terms; U_R is also a unit. Thus the
coefficients in (5) are integral even when V_R reduces to zero
at the cubic branch point. No division by V_R occurs.

Combining (3) and (5), for every z inZ5^2,

    f(R+Psi(z)) = f(R)+5*D_R*(l1*z1+l2*z2) mod25A.   (6)

C96 says pi(f(R)) lies in5Z5^3. Let b_R=pi(f(R))/5 modulo5,
and let columns a_Ri=pi(D_R*l_i) modulo5. A necessary condition
for diagonal f is the exact three-equation affine system

    b_R+a_R1*z1+a_R2*z2=0 inF5^3.                   (7)

The complete25 coefficient pairs suffice for this congruence,
for EVERY Z5 pair, by (6). If (7) has no solution, the whole
coset R+K has no diagonal-f point. If it has solutions, this
step does NOT exclude the coset; all survivors must be retained.

For surviving cosets use the next exact term. Expanding the same chord
formula one order further gives

    U(R+Q(s))=U_R-2V_R*s+R'(U_R)*s^2+s^3 A[[s]],
    E_R=kappa*(4V_R^2/U_R^3-R'(U_R)/U_R^2),
    g_R(s)=f(R)+D_R*s+E_R*s^2+s^3 A[[s]],            (9)
    R'(U)=3U^2+2Aw*U+Bw.

All inversions have unit constant term; V_R need not be a unit.
For the checker's intermediate-coordinate reconstruction one also has

    V(R+Q(s))=V_R-R'(U_R)*s+V_R*R''(U_R)*s^2+O(s^3).

Indeed the first-order chord translation vector is
delta=-2V*partial_U-R'(U)*partial_V. Since the formal law has no
quadratic terms, the second Taylor coefficient of a translated
coordinate is delta^2/2. Thus delta^2(U)/2=R'(U) and
delta^2(V)/2=V*R''(U). These are polynomial identities, so remain
valid when V=0; no division by V is used. Alternatively they follow
by one more term in the same chord expansion. The required2 is a
unit at5, and the higher tails are integral as above.

Since F has no quadratic terms, for every z inZ5^2, not just for
integer samples, s(Psi(z)) equals

    L_z=z1*s(Q1)+z2*s(Q2) modulo125A.

This follows from integral integer addition and inversion modulo125,
then continuity. Thus for ALL z,

    f(R+Psi(z))=f(R)+D_R*L_z+E_R*L_z^2 mod125A.      (10)

The right side depends only on z modulo25. Testing all625 pairs
in (Z/25)^2 therefore determines the complete necessary congruence
for every parameter in Z5^2, with no finite-to-infinite extrapolation.
Only f(R) mod125, D_R mod25, E_R mod5 and s(Q_i) mod125 are
needed. If every pair fails, that ENTIRE coset has no diagonal-f
point. In particular the two branch cosets are not treated as
unramified for f merely because the elliptic curve has good reduction.

##### 4. Origin quadratic test and infinite-depth exclusion

Equation(1) together with (4) gives for EVERY e>=0 and y inZ5^2,

    f(Psi(5^e*y))/5^(2e+2)
       = kappa*(l1*y1+l2*y2)^2 modulo5A.            (8)

The division is legitimate in A. The error from the square of
the parameter is at least one power of5 deeper; the s^4 tail has
valuation>=4e+4>2e+2. This remains true uniformly as e grows.

Define the three homogeneous binary forms over F5 by

    H(y1,y2)=pi(kappa*(l1*y1+l2*y2)^2).

If H has no common projective zero, namely if it is nonzero at
each of (1,0),(1,1),(1,2),(1,3),(1,4),(0,1), then the only
z inZ5^2 for which f(Psi(z)) is diagonal is z=0.
For if z is nonzero, choose the finite e=min(v5(z1),v5(z2)),
write z=5^e*y with y primitive, and apply pi to (8). A diagonal
value would force H(y mod5)=0, contradicting the complete six
projective directions. Since Psi(0)=O and f(O)=0, O is attained.

This proof does not assume injectivity of Psi: any nonzero
parameter in its kernel would itself contradict the same test.
No need to assert such an extra rank/injectivity conclusion.
The full origin disk has many points satisfying modulo25
automatically; its all-depth uniqueness comes from (8), not
from finite exclusion at that single precision.

##### 5. Computational certificate and final conclusion

The exact data below passed both canonical arithmetic implementations;
final semantic review and acceptance are bound by verification.md.
In ascending rho basis,

    s(Q1) mod125 = [40,15,110,30], l1=[3,3,2,1],
    s(Q2) mod125 = [15,70,115,105], l2=[3,4,3,1].

The complete first-order test is:

| R coefficients | f(R) mod25 | D_R mod5 | Survivors mod5 |
|---|---|---|---|
| (10,8) | [24,15,0,15] | [1,4,0,4] | z1+z2=3 |
| (10,14) | [23,20,20,10] | [4,0,4,2] | none |
| (14,2) | [18,20,15,15] | [0,1,1,4] | none |
| (18,14) | [3,20,0,20] | [0,4,4,1] | none |
| (22,2) | [23,10,10,20] | [1,0,1,3] | none |
| (22,8) | [14,0,0,0] | [4,1,0,1] | z1+z2=0 |

For the two remaining cosets the next-order values are:

| R coefficients | f(R) mod125 | D_R mod25 | E_R mod5 |
|---|---|---|---|
| (10,8) | [24,115,75,40] | [21,9,20,19] | [4,4,3,2] |
| (22,8) | [64,100,25,25] | [4,6,20,11] | [4,4,3,2] |

Each of their five modulo5 survivors has ALL25 lifts modulo25,
giving125 distinct children. Every discarded parent was already
excluded modulo25 uniformly for all higher lifts. Hence this exact
partition covers all625 pairs per coset. The certificate records all
125 retained children for each, and none satisfies diagonal f modulo125
in (10). Completeness is checked by the actual parent/child sets,
not only their cardinalities. Thus all six nonzero cosets are excluded.

At O the coefficient vectors of kappa*(l1*y1+l2*y2)^2 are
respectively [2,2,3,0], [0,3,2,3], [3,3,3,0] for y1^2,y1*y2,y2^2.
In particular the three higher-coordinate forms are exactly

    H1=2*y1^2+3*y1*y2+3*y2^2,
    H2=3*y1^2+2*y1*y2+3*y2^2,
    H3=3*y1*y2  over F5.

Their third equation forces y1*y2=0, and the first excludes either
nonzero coordinate axis. Thus no projective common zero exists;
the certificate also checks all six directions explicitly. Section4
proves the origin uniqueness at ALL depths.

With these independently verified exact finite inputs,
sections1-4 therefore prove the LOCAL statement that the points of L
with diagonal f are exactly O, and hence the GLOBAL statement

    for EVERY P in E4(F), f(P) in Q if and only if P=O.

The backwards implication is explicit. This implies the original-X
value census {0}; it does not prove the E2-curve census, H or Beal.
The initial modulo25 survivor outcome was genuine, not a failed
mathematical method. The successful modulo125 refinements resolve it.
The incomplete producer-development-v2 run failed only at a Python
rational-string size conversion; P43 is terminal operational failure,
and P44 is the fresh repaired attempt. No failed run is used as a
completed certificate or retroactively promoted.

##### 6. Primary bridge and evidence boundary

J.S. Milne, Elliptic Curves, second edition, World Scientific2021,
II.2.6-2.7 printed pp53-54 and II.4.3/Aside4.4 p65
(PDF pp58-59 and70 one-based). Primary URL
https://www.jmilne.org/math/Books/EC2.pdf, live checked2026-09-09.
Pinned unchanged T118 reference:
artifacts/m2/t118-elliptic-independence-v1/references/Milne-Elliptic-Curves-2ed-2021.pdf,
SHA256646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee.
Root read these exact pages; the formal law is written in X/Y,
matching s, and the complete-DVR extension includes both places.

Bruin2003 Chabauty methods using elliptic curves, JreineangewMath562
pp27-49, section4.2/Lemma4.1 pp43-44, provides a related zero
criterion. Its pinned T122 primary PDF was read, but the proof above
uses its own explicit scaled valuation argument, not an unverified
exponential normalization or an assumption of logarithmic rank.
A fresh primary URL opening timed out; this is an access observation,
not a mathematical failure or a reason to ignore the pinned source.

C85,C90,C96/E1 are the explicit truth dependencies. Exact finite
arithmetic is independently implemented; the universal argument
requires final independent semantic review. This is E1 only, not
a second complete independent universal proof or kernel formalization.
No GRH, positivity, primitivity or chosen complex embedding enters.
Every rho is covered by transport of the field, curves, functions,
points and completions through its corresponding F-isomorphism.

### Analytic notes

#### T124 — all-depth formal-coordinate obstruction lemmas

2026-09-09. Independent companion derivation from the shared C90/C96
inputs, with formulas communicated to the root and arithmetic authors.
This is not an independent full E3 proof or acceptance of producer data.
Only this new file is owned; no finite-image code or old artifacts edited.

##### 1. The coefficient ring and the exact rationality condition

For every root rho of h(T)=T^4-4T^3+6T^2+9, put F=Q(rho) and

    A=Z5[rho]=Z5[T]/(h)=O_F tensor_Z Z5.

C85 gives index [O_F:Z[rho]]=12, a unit at 5. More explicitly,
O_F=Z[a], rho=a^2 and a=(-rho^3+4rho^2-3rho)/6, so both displayed
Z5-orders contain each other. C95/C96 identify A with the product of
the integers in Q5 and its unramified cubic extension. In particular,
A is complete, free with basis 1,rho,rho^2,rho^3, and 5 is a
uniformizer in BOTH factors. The residue cubic r^3+r+4 is only a
modulo-5 description; it must NOT replace h at higher precision.

Let pi:A->Z5^3 take the three nonconstant coefficients in this basis.
An element of A is diagonal under Q5 subset F tensor_Q Q5 exactly
when pi vanishes. The diagonal element then belongs to Z5. Thus three,
not merely the cubic-place's two, scalar equations are required. Write
pi_bar for their reductions modulo 5. Dividing an element of 5^n A
by 5^n is unambiguous, because A is free over Z5.

Use C90's integral intermediate equation and function

    W: V^2=R(U)=U^3+Aw*U^2+Bw*U+Cw,
    f=kappa/U,  f(O)=0,  Cw=7*kappa^2.

C96 supplies good integral models, unit kappa, every local f-value
integral, and the complete seven-coset cover. Its kernel generators are
Q1=28*P1 and Q2=4*P1+16*P2. Their continuous parameter map
Psi:Z5^2->B1 has image the kernel closure. No injectivity is assumed.

##### 2. Integral formal series and their tails — no logarithms

Near O let s=U/V, z=Z/V. The equation becomes

    z=s^3+Aw*s^2*z+Bw*s*z^2+Cw*z^3.                       (1)

Successive substitution uniquely constructs z(s) in s^3*A[[s]],
with integral coefficients. It is odd by uniqueness, and

    z(s)=s^3+Aw*s^5+(Aw^2+Bw)*s^7+O(s^9).

Put H(s)=z(s)/s^3 in 1+s^2*A[[s]]. Then the origin function is

    f(Q(s))=kappa*s^2*H(s)=kappa*s^2+O(s^4).            (2)

This equals the C90 expression kappa*s^2/D with
D=1-Aw*s^2-Bw*s*z-Cw*z^2=H(s)^(-1). All series here converge on
5A. Throughout, O(s^n) means membership in s^n*A[[s]], not just a
finite computed approximation or a numerical estimate. Consequently,
evaluation at s in 5^r A puts that remainder in 5^(nr) A.

The primary formal-group bridge, located in §7 below, gives an integral
law Fg(s,t) with linear term s+t, identifying 5A with B1 componentwise.
Negation on W is (U,V)->(U,-V), hence s->-s. Commutativity and
inversion imply Fg(-s,-t)=-Fg(s,t). Since 2 is a unit, all even-total-
degree coefficients vanish. Therefore

    Fg(s,t)=s+t+terms of total degree >=3,
    [n](s)=n*s+O(s^3) for every integer n.                (3)

The latter follows by finite composition for n>=0 and negation for n<0.
In particular [5](s)=5*s+O(s^3), with an INTEGRAL remainder.
No assertion about integrality of logarithm or exponential coefficients
is used, nor is continuity alone called a multivariate power series.

##### 3. Kernel parameters to sufficient precision

Write qi=s(Qi) in 5A and li=(qi/5) mod 5 in A/5A. Equation (3)
shows for all integer coefficient pairs that

    s(Psi(n1,n2)) = n1*q1+n2*q2 modulo 125 A.           (4)

Both sides are continuous in the coefficients, so integer density
extends (4) to EVERY pair in Z5^2. In particular
s(Psi(y))/5 mod5 = l1*y1+l2*y2. This argument uses the proven
continuous parameter map and the integral formal-coordinate map,
not an assumed independent logarithmic lattice.

For Q in B1 put s_j=s([5^j]Q). From (3), induction gives

    s_j in 5^(j+1) A,
    s_j/5^(j+1) = s(Q)/5 modulo 5 A.                    (5)

Indeed the next error lies in 5^(3j+3) A; after division by 5^(j+2)
it lies in 5^(2j+1) A, which vanishes modulo 5, including j=0.
This is an all-depth bound. It does not require either component
of s(Q)/5 to be nonzero.

##### 4. Origin: a finite projective test implies all-depth uniqueness

For a nonzero coefficient vector n in Z5^2 choose e>=0 and primitive
y in Z5^2 with n=5^e*y. Since Psi is additive,
Psi(n)=[5^e]Psi(y). Combining (2) and (5) gives

    f(Psi(n))/5^(2e+2)
       = kappa_bar*(l1*y1+l2*y2)^2 modulo 5 A.           (6)

If f(Psi(n)) is diagonal, pi_bar of the right side must vanish.
Thus an adequate certificate is that the three homogeneous quadratics

    pi_bar(kappa_bar*(l1*Y1+l2*Y2)^2)                    (7)

have no common zero in P1(F5). Their coefficient vectors are
pi_bar(kappa*l1^2), pi_bar(2*kappa*l1*l2), pi_bar(kappa*l2^2).
The six directions (1,a), a=0,...,4, and (0,1) are exhaustive;
nonzero scaling does not change whether all three quadratics vanish.
If the certificate succeeds, (6) excludes every nonzero n, at every
depth. The only diagonal-f point in image(Psi) is therefore O.
There is no prior p-adic rank or parameter-injectivity premise.

##### 5. Every translated coset: integral first and second-order tests

Let R0=(U0,V0) be one of the six nonidentity representatives. C96
gives its original-X residue 3 or 4 at BOTH places. Hence U0 is a
unit of A, and V0 is integral. These facts also follow by using the
integral quartic chart, rather than assuming source affine integrality.

For Q(s) near O define

    M(s)=(1-V0*z(s))/(1-U0*z(s)/s) in A[[s]].

The denominator has constant 1. The chord slope through R0 and Q(s)
is M(s)/s. The addition formula yields

    U(R0+Q(s))
      = s^(-2)*(M(s)^2-H(s)^(-1))-Aw-U0
      = U0-2*V0*s+R'(U0)*s^2+O(s^3).                  (8)

For example M(s)=1+U0*s^2-V0*s^3+(Aw*U0+U0^2)*s^4+O(s^5)
and H(s)^(-1)=1-Aw*s^2-Bw*s^4+O(s^6), which verify every displayed
coefficient in (8). The apparent s^(-2) cancels, leaving an integral
power series with unit constant U0. Inverting it proves

    g_R0(s):=f(R0+Q(s))=f0+D0*s+E0*s^2+O(s^3),
    f0=kappa/U0,
    D0=2*kappa*V0/U0^2,
    E0=kappa*(4*V0^2/U0^3-R'(U0)/U0^2).                (9)

All coefficients, including the tail, are integral. This also covers
V0=0 (a local branch/2-torsion point); its linear coefficient may then
vanish, but no division by V0 occurs. The sign in D0 is POSITIVE for
s=U/V. At s=0 the regular value is f0. For nonzero s in 5A the chord
denominator's unit factor stays invertible, and the same integral
series computes the actual translated point. There are no omitted
local poles, by the unit constant and C96's full map.

Set L=n1*q1+n2*q2. Equations (4) and (9) give, for ALL n in Z5^2,

    f(R0+Psi(n)) = f0+D0*L+E0*L^2 modulo 125 A.        (10)

Modulo 25 the quadratic term vanishes. Since pi(f0) is divisible by 5,
the first necessary equation is

    pi(f0)/5 + pi_bar(D0*(l1*n1+l2*n2)) = 0 mod5.      (11)

The coefficient pi(f0)/5 here is reduced modulo 5. A complete test
of all 25 coefficient pairs proves exclusion if none satisfies (11).
If some survive, (10) depends only on n modulo 25, because qi is in
5A. A complete test of all 625 pairs modulo 25 is sufficient; equally,
one may check exactly the 25 lifts of EACH surviving modulo-5 pair,
provided the base survivor list and lift coverage are both certified.
No further coefficient pairs can evade these congruences.

Precision required for (10): f0 modulo125, qi modulo125, D0 modulo25,
and E0 modulo5. For (11), qi modulo25 suffices to compute li.
Dividing a qi known only modulo5 by 5 would be invalid.

For any deeper bounded test there is also a coordinate-independent
coverage argument. If n=n0+5^m*w, its point differs from Psi(n0)
by [5^m]Psi(w) in B_(m+1), whose s lies in 5^(m+1) A.
Applying the integral translated series centered at R0+Psi(n0) gives

    f(R0+Psi(n))=f(R0+Psi(n0)) modulo 5^(m+1) A.        (12)

That center remains in the same nonzero residue coset and has unit U.
Thus finite coefficient balls with a nonzero projected residue are
genuine all-point obstructions, not samples of a potentially varying
function inside each ball. Any surviving balls require further work.

##### 6. Actual pilot data and the remaining verification boundary

I read the producer's development-v3 certificate, SHA-256
`070276498b89a2872d016e418488962a01b247e466317346d373ea69dd2b602a`,
without reading its arithmetic implementation. It records

    q1 mod125 = (40,15,110,30), l1=(3,3,2,1),
    q2 mod125 = (15,70,115,105), l2=(3,4,3,1).

All vectors are in ascending powers of rho. Its three full quadratic
coefficient vectors are (2,2,3,0), (0,3,2,3), (3,3,3,0). If these
identities are independently verified, their projected equations are

    2*Y1^2+3*Y1*Y2+3*Y2^2,
    3*Y1^2+2*Y1*Y2+3*Y2^2,
    3*Y1*Y2.

The third forces a coordinate axis; on either nonzero axis the first
does not vanish. This independently explains the no-common-direction
conclusion once the coefficient identities are checked.

The pilot records no modulo-25 survivors for (10,14),(14,2),(18,14),
(22,2). For (10,8), the five survivor pairs satisfy n1+n2=3 modulo5;
for (22,8), they satisfy n1+n2=0. It records all 125 next lifts of
each of these two five-pair lists and no modulo-125 survivor. These
are observations of producer data, not this file's certification of
the group calculations, finite arithmetic, or final canonical bytes.

Once the task's independent checker certifies those exact data and
coverage, §§4–5 exclude the six translated cosets and leave only O
in the origin coset. C96 then proves every global E4(F) point with
rational original f is O. If the checked data differ, these lemmas
instead give precisely the survivor equations (7), (11), (10), (12).
The E2 census, joint-curve premise H, full MW basis, and Beal are not
consequences established by this companion file.

##### 7. Exact primary bridges and their scope

J. S. Milne, *Elliptic Curves*, second edition, World Scientific,
2021 (published monograph), [author PDF](https://www.jmilne.org/math/Books/EC2.pdf).
**II Definition 2.6 p53** gives formal-group convergence over a complete
DVR on its maximal ideal. **II §2.7 p54** constructs the generalized-
Weierstrass coordinate X/Y and the addition series. **II Aside 4.4
p65** explicitly states integrality of these series for an integral
minimal equation and identifies the formal group with E^1(K).
Here the good models have unit discriminant, hence are minimal: an
integral equation cannot have discriminant valuation below zero.
Apply the statement componentwise to the two complete DVRs. This is
not a Q-only theorem or an application to the nonlocal ring A as a DVR.
The printed pages correspond to PDF pages 58,59,70. Live primary
opening succeeded 2026-09-09; the reused T118 archive SHA-256 is
`646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee`.

Nils Bruin, *Chabauty methods using elliptic curves*, J. reine angew.
Math. 562 (2003), 27–49 (published article),
[author PDF](https://www.cecm.sfu.ca/~nbruin/bruin_crelle.pdf).
The full **§§4.1–4.2 pp41–45** use good cover reduction, unramified
places and the valuation bound e_v<p-1 (here 1<4), with full reduction
cosets and the required kernel closure. **Lemma 4.1 pp43–44** gives
uniqueness for convergent integral power-series systems: either an
affine-linear reduction of full column rank, or exact zero constant
and linear terms with quadratic reductions having no common projective
residue zero. Its proof uses a uniformizer; Z5 is an adequate DVR.
Rank less than the field degree by itself is not a zero-count theorem.

The chosen proof above establishes the necessary one-variable tails
and all-depth implication directly; it does NOT invoke multivariate
integral log/exp coefficients or apply Bruin's local-ring lemma to A.
Our s=U/V convention and both derivative signs are derived explicitly,
not inferred from a source's formal-coordinate symbol. The new live
Bruin opening returned an error; the unchanged primary archive, live
pinned during T122 on 2026-09-09, was read at pp41–45. SHA-256:
`bd6ddab8d4f0ebff6f1964db9722cb14b7827bf2e8c55f798faaa3cbb2fea061`.
No new PDF was needed. No positivity, primitivity, GRH, analytic-rank,
full-basis, or p-adic-rank hypothesis is imported.

<a id="s125"></a>

## 125. E2 descent

Statements and finite conclusions

**C99.** For every root rho of h=T^4-4*T^3+6*T^2+9, F=Q(rho), let R_i(X)=X^3+4*a2_i*X^2+16*a4_i*X+64*a6_i+16*a3_i^2 for the exact C90 source curves i=2,4. In the C93 field L=F(theta), R_4(theta)=0, set b=6*rho^3-20*rho^2+26*rho-36 and eta=b-5*theta. Then R_2(eta)=0 and S_2=supp(R_2_prime(eta)) is S_4=supp(R_4_prime(theta)) disjoint union all four primes of L above5. The even-outside-S_2 square-class space V_2 has dimension15 and its relative norm kernel G_2 has dimension7. For any two distinct relative-degree-one primes P_a,P_b above the degree-three place of F over5 and any generators (pi_a)=P_a,(pi_b)=P_b, the five C93 classes d_i together with pi_a*N_L/F(pi_a), pi_b*N_L/F(pi_b) form a basis of G_2. Every point of source E2(F) has Kummer class delta(O)=1 or delta(x,y)=[4*x-eta] in G_2.

### Twist and obligations

#### T125 — E2 twist, complete global norm space, and fresh rank obligations

2026-09-09. Working proof for the separate structural claim C99, subject
to independent review; C98's rank-upper-three candidate remains E0.
Curve names E2 and E4 are not evidence levels. No new class/unit, norm,
square-root, rank, or local-solubility computation is used in this proof.

##### 1. Statement, quantifiers, and fixed old classes

For EVERY root rho of h(T)=T^4-4T^3+6T^2+9, put F=Q(rho).
Use the exact source curves and pointed changes of C90. For each i=2,4,
write its source equation as

    y^2+a3_i*y=x^3+a2_i*x^2+a4_i*x+a6_i,
    X=4*x, Y=8*y+4*a3_i,
    P_i(X)=X^3+A_i*X^2+B_i*X+C_i,
    (A_i,B_i,C_i)=(4*a2_i,16*a4_i,64*a6_i+16*a3_i^2).

Thus its entire pointed curve is identified with Y^2=P_i(X).
Let L=F(theta), P_4(theta)=0, with the specified F-embedding in C93.
Let S4 be ALL finite primes dividing D4=P_4'(theta). C93 proves
Cl(L)=1, and for

    V4={z in L*: ord_P(z) even at every finite P outside S4}/L*^2,
    G4=ker(N_L/F:V4 -> F*/F*^2),

it proves dim V4=11 and that the ordered old classes d1,...,d5 form
a basis of G4. These are EXACTLY the unique `LS2gen =` line in
`artifacts/m2/t119-e4-descent-v1/pilot-v1/descent.stdout.txt`, SHA-256
`e725cf1b7eaf64dbdacd9fefe21538670d0b990fc20a716e463e0f16e2517353`,
interpreted in C93's declared F(theta), not a newly generated five-tuple.
Their exact input coordinates and complete class comparison are pinned by:

- `artifacts/m2/t120-e4-global-norm-v1/input-data.json`, SHA-256
  `a46f4fef0cb76d6edf786e8cbbdfe65e95e63668454a9a133636965e68f9ff75`;
- its `canonical-v1/certificate.json`, SHA-256
  `76779bc82461b781ac7205d95e76d764800ea2551a7f92783d6b106591ffa8c1`;
- its `proof.md`, SHA-256
  `a0e1a79d2ef4c067b16ed438a686d042bce2ccd94f8605c9cb741bbc9bf79632`.

Define b=6rho^3-20rho^2+26rho-36, eta=b-5theta,
D2=P_2'(eta), and S2 its complete finite prime support. Define V2,G2
by the same formulas with S2. We prove:

1. L=F(eta); S2 is S4 disjoint union ALL four primes above5.
2. dim V2=15 and dim G2=7.
3. Choose ANY two distinct primes Pa,Pb among the three relative-linear
   primes over the residue-degree-three base prime above5, and ANY
   generators pi_a,pi_b of their WHOLE prime ideals. Set
   n_i=N_L/F(pi_i), c_i=pi_i*n_i, with n_i embedded back into L.
   Then (d1,...,d5,c_a,c_b) is an ordered basis of G2.
4. Every E2(F)-point has its Kummer class in G2: O maps to1 and each
   finite (X,Y) maps to [X-eta], including points with denominators.

This is a formula-defined, universally quantified basis. The existence
of pi_a,pi_b follows from Cl(L)=1; no numerical coordinates for them,
nor any equality with the pilot's seven `LS2gen` elements, is claimed.
All valuations are normalized integer valuations of nonzero fractional
elements. There is no positivity, integral primitivity, integral-point,
GRH, chosen archimedean embedding, seven-field-list, or full-basis
assumption. The inherited E1 arithmetic dependence is C93, not a new
unconditional certification of the pilot's BNF objects.

##### 2. Exact twist and integrality of the actual E2 cubic

Use C90's

    q(T)=h(T)/(T-rho)=T^3+q2*T^2+q1*T+q0,
    q2=rho-4, q1=rho^2-4rho+6, q0=rho^3-4rho^2+6rho=-9/rho,
    W_lambda(U)=U^3+lambda*q1*U^2+lambda^2*q0*q2*U+lambda^3*q0^2,
    u=(-rho^3+rho^2+9rho-9)/6,
    t=u^2=-rho^3+4rho^2-5rho+6,
    R2=-4rho^3+25rho^2-64rho+84,
    R4=-3rho^3+6rho^2+5rho-15.

The respective source-to-W changes are U=t*x+R_i,
V=u^3*(y+a3_i/2), with lambda2=-35 and lambda4=7.
All needed divisors u,t,q0 are nonzero by C90. Put d=-5. Term by term,

    W_-35(d*U)=d^3*W_7(U).

Thus over F(sqrt(d)) the elliptic twist map is
(U,V) -> (d*U,d*sqrt(d)*V). In source coordinates its x-translation is

    beta=(d*R4-R2)/t=(3rho^3-10rho^2+13rho-18)/2,
    b=4*beta.

The equality can also be derived by comparing the quadratic coefficient
in C90's cubic identities: beta=(d*a2_4-a2_2)/3. Consequently

    P_2(X)=d^3*P_4((X-b)/d),                              (T)
    eta=b+d*theta,       P_2'(eta)=d^2*P_4'(theta)=25*D4. (D)

The inverse field map is theta=(eta-b)/d. This identifies the actual
relative cubic algebras over the specified F, not merely their abstract
degrees or discriminants. It does NOT claim the elliptic curves are
F-isomorphic without adjoining sqrt(-5).

C93 has already proved that P_4 is irreducible, monic and integral over
O_F. In particular L/F has degree3. The element b belongs to Z[rho],
so is integral. Expanding the right side of (T) as

    (X-b)^3+d*A_4*(X-b)^2+d^2*B_4*(X-b)+d^3*C_4

proves P_2 belongs to O_F[X], despite denominators in rho-coordinate
arrays. Its invertible affine substitution proves irreducibility, hence
eta is integral, L=F(eta), and D2 is integral and nonzero.

For explicit comparison, this P_2 has

    A_2=38-8rho+(10rho^2-4rho^3)/3,
    B_2=8304-3464rho+(880rho^2+248rho^3)/3,
    C_2=58224+174016rho+(-347120rho^2+80288rho^3)/3.

These are the actual `elliptic curve`, `A`, `B`, `C` lines at the start
of T125's `pilot-v1/descent.stdout.txt`, with its y=rho and x the
cubic indeterminate. The raw absolute primitive-element polynomial
and its F-embedding still require their own exact comparison before
importing raw absolute-field coordinates. F(eta)=L alone is not an
assertion that Q(eta)=L, or that an unlabelled raw absolute root is eta.

##### 3. Four places above5, with their complete relative degrees

First identify the SAME L with the root field of q. Put

    Utheta=(t/4)*theta+R4, kappa4=7*q0,
    alpha=kappa4/Utheta.

C90's polynomial identity gives W_7(Utheta)=0. Its nonzero constant
7^3*q0^2 implies Utheta is nonzero. The other C90 identity is

    W_7(U)=(U^3/q0)*q(kappa4/U).

Hence q(alpha)=0, and conversely
theta=(4/t)*(kappa4/alpha-R4). Thus F(alpha)=L; q is the irreducible
monic cubic of alpha, and alpha is integral. This explicit map is
needed to use q's reductions for the certified field L.

C85 gives O_F=Z[a], rho=a^2 and
a=(-rho^3+4rho^2-3rho)/6. Since6 is invertible in Z5,
O_F tensor Z5=Z5[rho]. Alternatively its recorded index12 is a5-unit.
Modulo5 one has the exact factorization

    h(T)=(T-4)*c(T), c(T)=T^3+T+4.

The values of c at0,1,2,3,4 are respectively4,1,4,4,2 modulo5.
Thus c is an irreducible cubic, and c(4) is nonzero. Finite fields are
perfect, so this factorization is separable. Coprime Hensel lifting
and field completion therefore give exactly two unramified places of
F above5: p_lin with residue F5 and rho=4, and p_cub with residue
F125=F5[r], c(r)=0. For completeness, the cubic lift has a root whose
residue has degree3, so its field degree is at least3 by [K:Q5]=ef;
the total degree is3, forcing equality and e=1. The other factor is
linear. No field table is used.

At p_lin the reduction of q is c(T). A root of any factor in an
extension of F_p_lin is integral, and its residue has degree3. The
field/residue-degree inequality forces that factor to have degree at
least3. As q has degree3, it is irreducible locally; its unique local
field factor has relative (e,f)=(1,3). Denote the associated prime of
L by P0.

At p_cub, the three distinct roots of c in F125 are r,r^5,r^25.
Reducing h=(T-rho)q and cancelling T-r gives

    q(T)=(T-4)*(T-r^5)*(T-r^25)   over F125.

All three roots are distinct: r has degree3, and none of its Frobenius
conjugates is4. Simple-root Hensel lifting gives three distinct linear
factors over F_p_cub. The resulting primes P1,P2,P3 each have relative
(e,f)=(1,1). These factors exhaust q's degree3, so there are no others.

The complete decomposition is consequently

| Base place of F | Primes of L above it | Relative (e,f) | Absolute (e,f) |
|---|---|---|---|
| p_lin, (1,1) over5 | P0 | (1,3) | (1,3) |
| p_cub, (1,3) over5 | P1,P2,P3 | (1,1) each | (1,3) each |

Thus ALL four primes of L above5 are unramified and each has absolute
residue degree3. This uses field completion and valuation facts only;
no unjustified integral-completion or maximal-order factor-table
assertion is being extracted from a field-tensor theorem.

##### 4. Exact derivative support and the enlarged parity space

C93's complete old support has rows (rational prime,absolute e,
absolute f,ord_P D4)

    (2,12,1,40), (3,6,1,1), (3,3,1,9),
    (7,1,2,2), (7,2,2,5).

Exact identities of these primes, not just these invariants, remain
the HNFs in C93's canonical certificate. In particular D4 is a unit
at every prime above5. From (D), at every such prime ord_P D2=2,
whereas outside5 the old valuations are unchanged. Therefore

    S2=S4 disjoint union {P0,P1,P2,P3}.                   (S)

It consists of exactly nine primes. It is not the blanket set of all
primes over2,3,5,7; only all four above5 are newly added.

The new valuation-parity map

    nu:V2 -> F2^4, [z] -> (ord_P0 z,...,ord_P3 z) mod2

is well-defined. Its kernel is exactly the old V4 as a literal
subspace of L*/L*^2; that inclusion is injective without any basis
comparison. For each new prime, Cl(L)=1 supplies a generator of its
whole ideal. Its valuations at the four new primes are the relevant
standard unit vector and all other valuations are zero. Its class
lies in V2. Hence nu is onto, giving the exact sequence

    0 -> V4 -> V2 -> F2^4 -> 0.

Thus dim V2=11+4=15. This argument includes fractional elements and
does not assume the raw pilot's fifteen candidates span.

<a id="s125-norm-kernel"></a>

##### 5. Complete norm kernel and the universally chosen seven-element basis

For every finite base prime p and z in L*, use the RELATIVE norm law

    ord_p N_L/F(z)=sum_{P|p} f(P/p)*ord_P(z).             (N)

If [z] belongs to G2, its norm is a square in F. By §3, the new
parities epsilon_i therefore satisfy

    epsilon_0=0, epsilon_1+epsilon_2+epsilon_3=0.

Indeed the norm valuation at p_lin is 3*ord_P0(z); at p_cub it is
the sum of the other three valuations. Let T be this two-dimensional
subspace of F2^4. The restriction nu:G2 -> T has kernel EXACTLY G4.

Choose any two distinct primes among P1,P2,P3, call them Pa,Pb,
and call the remaining prime Pc. Choose ANY nonzero elements pi_i
with (pi_i)=Pi for i=a,b. This equality is possible because Cl(L)=1
and means equality of whole fractional ideals, not equality of norms
or a multiple of an ideal class. Set

    n_i=N_L/F(pi_i), c_i=pi_i*n_i.

The principal-ideal norm law and relative f=1 give (n_i)=p_cub in F.
Under extension back to L, relative e=1 gives valuations1 at Pa,Pb,Pc
and0 at every other finite prime, including P0. Consequently c_a has
valuations (2,1,1) at (Pa,Pb,Pc), and c_b has (1,2,1), with zero
valuations elsewhere. Both lie in V2. Also, since [L:F]=3,

    N_L/F(c_i)=n_i*N_L/F(n_i)=n_i*n_i^3=n_i^4.           (C)

Thus both classes lie in G2, with explicitly square norms (n_i^2)^2.
Their new parity vectors, in order (P0,Pa,Pb,Pc), are

    nu(c_a)=(0,0,1,1), nu(c_b)=(0,1,0,1).

These are an independent basis of T. Hence nu:G2 -> T is onto, not
merely contained in T, and

    0 -> G4 -> G2 -> T -> 0,      dim G2=5+2=7.          (G)

Explicit spanning: for any z representing a class in G2, there are
unique bits e_a,e_b cancelling nu(z) using these two vectors.
The class of z/(c_a^e_a*c_b^e_b) then belongs to G4, so C93 supplies
unique bits e1,...,e5 and some w in L* with

    z=d1^e1*...*d5^e5*c_a^e_a*c_b^e_b*w^2.              (B)

Independence: any square bit product first has zero new parities,
forcing e_a=e_b=0, and C93 then forces all old bits zero. This proves
both uniqueness of the seven-bit vector and completeness of (B).
For fixed choices of pi_a,pi_b the square root w is unique up to sign.
Changing a prime generator by a unit may change the resulting basis
by an old G4 class; no canonical numerical representatives are asserted.

##### 6. Universal E2 Kummer containment, including O and denominators

The source change in §1 is defined over F, invertible, and preserves
O. By irreducibility of P_2, every finite F-point has Y nonzero and
X-eta nonzero. Define delta2(O)=1 and delta2(X,Y)=[X-eta]. The norm
identity is

    N_L/F(X-eta)=P_2(X)=Y^2.

We prove every finite valuation outside S2 is even without restricting
X or Y to be integral. Fix any such prime P of L and write v=ord_P.
The monic polynomial P_2 and eta are integral there.

If v(X)<0, the leading term X^3 in P_2(X) has strictly smaller
valuation than the other three terms. Hence 2v(Y)=3v(X), so v(X)
is even. Since eta is integral, v(X-eta)=v(X), also even.

If v(X)>=0, put w=X-eta. Then v(w)>=0. When v(w)=0 there is
nothing to prove. When v(w)>0, the exact monic cubic expansion is

    Y^2=w*(P_2'(eta)+(3eta+A_2)*w+w^2).

The derivative is a unit because P is outside S2. The other terms
in the bracket have positive valuation, so the bracket is a unit.
It follows that 2v(Y)=v(w), proving evenness. This proof also works
at residue characteristic2 or3; it divides by neither2 nor3.

Thus every finite point class lies in V2 and has square norm, hence
lies in G2. O has the trivial class and is included separately.
All F-points, negative valuations and arbitrary signs are covered.
There is no local two-torsion exceptional chart in this global claim,
because P_2 has no F-root. Simon Proposition1.1 supplies the further
general fact that this is a homomorphism with kernel2E2(F); the direct
containment proof here does not require proving a new whole descent.

One essential twist warning: setting z=(X-b)/d gives

    X-eta=d*(z-theta), N_L/F(z-theta)=Y^2/d^3.

The square class of that last norm is d, not1. Dropping the prefactor
d=-5 would wrongly identify a norm-d coset with the norm-square kernel.

##### 7. What is reusable, and what remains before a rank-upper-three proof

Reusable through the explicit F-isomorphism: C93's maximal field and
full class/unit results, its exact old V4/G4 bases and norms, and the
complete old support. Sections3–6 supply the new support, dimensions,
formula-defined basis and all-point containment without new CAS data.
The installed pilot's relative cubic agrees with §2. These facts do
not certify its raw absolute-field coordinate maps or list of seven
representatives merely because their count is seven.

A next sufficient benchmark is to bind an explicit seven-bit basis to
G2, then rigorously eliminate enough classes to leave a containing set
of at most8 classes (or a containing subspace of dimension at most3).
This requires the following NEW evidence, not an E4 rerun:

1. Exact class equalities spanning the proven G2: either choose explicit
   pi_a,pi_b with whole-ideal identities and compare the raw seven
   classes, or verify seven independent raw classes belong to G2.
   The latter suffices by (G), but square norms alone do not prove
   independence or the even-outside-S2 support condition.
2. Correct E2 local obstruction certificates for every rejected class,
   with universal necessary maps and all relevant charts. The twist
   changes local tests, particularly at5. An isomorphic cubic field
   does not preserve the elliptic local Kummer image. The E4 tests
   transfer at a place only after an explicit local square root of
   -5 and the correct class/coordinate transport are proved.
3. If quotienting by a subgroup of positive Kummer classes, exact
   witnesses for those classes and their binary independence. C91's
   rational independence is not by itself an identification of their
   mod2 classes or a saturation statement. With three proven positive
   independent classes, the abstract quotient has16 cosets; its15
   nonzero cosets would need appropriate exclusion, not E4's old seven.

It is unnecessary to prove all retained classes globally soluble,
or even to identify the full Selmer group, for this one-sided bound.
No failed bounded point search can be used as a negative obstruction.
If exclusion leaves at most8 classes, Simon's kernel2E theorem and
Mordell-Weil finite generation give rank<=3 because E2(F)[2]=0.
Torsion-freeness alone would not supply finite generation.

The raw T125 output (1,3,[P1]) and its local/group-structure trace remain
testing observations. In particular neither the two unproved ELS seeds
nor their resulting eight raw masks are accepted positive or exhaustive
classes by this structural proof. C98 is not promoted here. No E2 full
basis, saturation, rational-original-X census, H, or Beal conclusion is
drawn, and C97's E4 census does not transfer across the twist.

##### 8. Provenance and review boundary

This argument uses accepted C85, C90 and C93 exactly as specified above,
and the primary standard theorems in `sources.md`. It is an explicit
new mathematical argument, not a theorem asserted by Dahmen-Siksek,
Simon, PARI, or a literature search. C90's proof bytes have SHA-256
`be91914ea757db67c5db5f9ada519271bc2262fdf8f275c1d9f79f408a66bed3`.
The Fraction checker independently checks finite input, coefficient,
twist/root and derivative identities; the semantic reviewer must audit
the infinite-to-finite arguments in §§3–6. Matching hashes or matching
pilot dimensions do not replace that review. No closed package has
been altered; no explicit new principal generators have been computed.

### Results and gaps

#### T125 — E2 descent result and the remaining rank certificate

2026-09-09. D254/T125/P45. Separate claims: C98 is the rank-upper3
candidate at E0; C99 is the structural global Kummer-space claim,
subject to its independent proof and acceptance in verification.md.

**Historical checkpoint from the interrupted review.** The subsequent
review accepted the structural result for C99. The arithmetic basis and
the later rank deduction are given in §§126–127. [Norm-kernel proof](#s125-norm-kernel) · [Rank deduction](#s127-rank)

FINAL CHECKPOINT: C98 AND C99 remain E0/testing. The full structural
argument and all mathematical stages are saved, but the final independent
semantic review was interrupted by the service usage limit. Root review
and preliminary reviewer messages do not replace that missing record.
Consequently the structural conclusions below are an unaccepted working
argument, not a promoted theorem. See review-status.md. The user's next-
clean-commit stop directive ends this session without a new research task.

##### The finite observation

The one fixed-input E2 pilot returns (1,3,[P1]). It received ALL three
C91 points, as both the JSON input record and the GP trace show.
The software's upper3 is a claimed 2-Selmer bound, not an accepted
rank bound. Its lower1 does not replace C91's independently proved
lower3. Returning only P1 neither refutes the memberships of P2/P3
nor proves their dependence; bounded searches and quotient-class
representatives need not return all supplied points.

The trace prints 15 ambient S-unit generators and seven norm-kernel
generators. These printed dimensions agree with the separately derived
C99 dimensions, but equality of dimensions does NOT identify these
numerical lists with the complete spaces. No raw BNF, local negative,
ELS-positive seed or basis assertion is imported into C99's argument.
The exact trace inventory is in producer-notes.md. Its local masks
remain unaccepted until their field/class identities and obstructions
are independently checked.

The raw eight survivors are {0,1,4,5,56,57,60,61}: the trace recognizes
mask1 as P1, directly calls masks4 and56 locally soluble, and derives60
from group structure. It does not supply exact P2/P3 class witnesses.
Here m1=1,m2=3 have even difference, so the raw trace makes NO Sha-parity
adjustment. The wrapper's general parity caveat is not a claim that
this particular run used one.

Conditional on a verified complete basis and this actual global span,
the15 nonzero elements of span{2,8,16,64} suffice. Their raw negatives:

| Raw mechanism | Original seven-bit masks | Trace lines |
|---|---|---|
| Dyadic quartic | 2,10,16,26,64,66 | 46,124,144,176,344,362 |
| Cubic-place5 quartic | 8,80 | 106,401 |
| Cubic-place5 Hilbert | 18,24,82 | 148,155,405 |
| Degree-two-place7 Hilbert | 72,74,88,90 | 368,373,412,417 |

These are trace locators, NOT local nonexistence certificates. The other
six direct negatives32,34,40,42,48,50 are redundant only after the
same global-span premise is certified. The change to1/zc atline334
stays in mask64; counting it as a new iteration would corrupt labels.

##### Structural global result and normalization

Use X=4*x_source, Y=8*y_source+4*a3 and R_i defined from the exact
C90 coefficients. In C93's cubic field L=F(theta), R_4(theta)=0,
the E2 root is eta=b-5theta, b=6rho^3-20rho^2+26rho-36.
The coefficient identity is R_2(b-5T)=(-5)^3 R_4(T);
R_2'(eta)=25 R_4'(theta). The actual E2 Kummer class is
[X-eta], whose RELATIVE norm is Y^2. Dividing X-eta by -5 instead
changes its norm square class to -5; that norm coset must not be
silently substituted for the norm1 kernel.

The complete proof in twist-and-obligations.md identifies the same
embedded cubic field, proves the four unramified primes over5 and
the EXACT support S2=S4 disjoint union these four primes. It uses
the previously accepted C93 class number1 and complete old G4,
not a new numerical BNF calculation.

Above the degree-one base place there is one relative-cubic prime;
above the degree-three place there are three relative-linear primes.
A square relative norm forces the first valuation parity to vanish
and the sum of the last three to vanish. For any generators pi_a,pi_b
of two distinct primes in the latter triple, the classes
pi_a*N(pi_a), pi_b*N(pi_b) have square norms N(pi_a)^4,N(pi_b)^4
and span exactly the two-dimensional allowed new-parity plane.
Cancelling these parities leaves precisely the OLD complete G4.

Thus the even-outside-S2 space has dimension15, and its relative
norm kernel has dimension7, with a basis of the old five C93 classes
plus these two formula-defined classes. Principal generators exist
by class number1; no numerical generators or explicit coordinates
of the pilot's seven classes are asserted. The all-point containment
argument covers O and negative X-valuations, not only integral points.

##### Smallest next certificate obligations

1. Identify a complete NUMERICAL basis of this structural G2 in the
   exact cubic algebra. Either instantiate two full principal ideal
   generators and check their ideals/norms, or prove the actual seven
   pilot classes span C99's G2. Raw dimension7 alone is insufficient.
   Reuse the accepted same-field class/unit data; a wholesale new
   class-group computation is not the missing mathematical premise.
   In particular, with C99's dimension7, proving membership and seven
   independent classes suffices; a newly computed full norm matrix is
   not mandatory. The generic full-matrix route in the earlier producer
   handoff is sufficient but is no longer the smallest next obligation.
2. Identify the Kummer classes of all three fixed points. C91's
   binary non-doubling witnesses establish independence modulo2,
   stronger than just Z-independence. Exact class identities supply
   the concrete eight-class global subgroup used for safe pruning.
3. Certify exclusions of every other coset. There are at most15
   nonzero quotient representatives once the previous steps pass.
   Each negative needs the actual class transformation and a complete
   local obstruction, including all projective charts. Any positive
   local seed used for group pruning must also be justified, or
   replaced by a certified global image class.

Those conditions give at most eight global Kummer classes. The
Kummer kernel2E and Mordell-Weil finite generation then yield rank<=3;
C91 supplies equality. Neither full Selmer equality nor a complete
Mordell-Weil basis is necessary. This is the next proof plan, NOT
acceptance of the missing identities or local exclusions.

##### Execution and preserved operational observations

Pilot-v1 ran from source commit df25f081d8d71568147a414610997526b574dc63
on 2026-09-09T14:21:32.154328–14:21:42.711880 UTC.
Controls PID252625 exited0 in1.068683s; E2 descent PID252714 exited0
in9.484603s, within60s/600s bounds. Both stderr files are empty.
Sage10.9, Python3.12.13, cypari2 2.2.4, PARI runtime2.17.3;
seed20260909 and all fixed parameters are recorded. All20 package
checksums pass. The runner retains the actual computational snapshots,
six installed Sage/GP source snapshots, argv/cwd/PIDs/status and full
logs. The third-party code is invoked from installed Sage paths;
its captured bytes identify those dependencies, not a second execution.

The source commit included a benign final blank line in run.py:
the root's batched staging sequence reported that whitespace warning
but continued to commit. The current runner was corrected forward;
the executed pilot snapshot and historical commit remain unchanged.
This formatting observation is not an execution failure or a reason
to redo mathematics. Final archival whitespace warnings, if any, are
reported separately from newly authored source checks.

Independent Fraction input/twist and residue-factor checks are recorded
in the separate check output and checker-notes.md. They are not an
independent implementation of the whole descent or a second proof of
global class/unit arithmetic. The reviewer evaluates C99's universal
argument separately from those finite controls.

Check-v1 ran from source commit b63510d018f7f711d2a0daef5ed0bf26eded3743
on2026-09-09T14:25:47.108757–14:25:47.222967UTC, PID255354, exit0,
0.114214s within120s. Python3.12.3 standard library, empty stderr;
all10 checksums pass. It verifies three known and one returned point,
all raw source-transform fields, complete125-element q-root census,
all16 new-prime parity vectors,13 exact false identities/ordinates
and three splitting/parity control groups. The field/twist formulas
are shared mathematical input, not independent whole-descent evidence.

No old package was rerun, rewritten or promoted. C91 and C97 retain
their accepted scopes. No E2-curve census, H or Beal conclusion, E3,
formal evidence, external publication or user gate is crossed.

### Sources

#### T125 — source checkpoint (root-completed after interrupted handoff)

2026-09-09. This memo preserves the source route for the unfinished C99
review. It is root-authored, NOT the source agent's completed handoff and
NOT an independent acceptance record. The source agent wrote the full
working argument but its turn ended at the service usage limit before
sources.md was delivered. No literature absence or mathematical failure
is inferred.

##### Exact local dependencies

C90 supplies the actual source coefficients and pointed coordinate maps:
../t117-elliptic-model-bridge-v1/source-data.json, SHA256
12a4765896e9242d9651138baf5bbfef28c4401457065b72db98c2627b552ef0.
Its proof-and-certificate.md has SHA256
be91914ea757db67c5db5f9ada519271bc2262fdf8f275c1d9f79f408a66bed3.

C85 supplies the maximal order/index and the base field:
../t113-quartic-class-number-v1/verification.md, SHA256
7a138f2ed7c10c2a3aa6b1971494aff8e039442c7e2964593e3e09c703dddf3d.

C93 supplies the SAME embedded cubic field, class number1, exact old
derivative support and complete old norm kernel:
../t120-e4-global-norm-v1/verification.md, SHA256
081161e4351178e2d4e3ead4ebbb478396ddb2cbaa826a7dcb18e5f2f8c49fc7.
The new argument explicitly identifies the cubic field before reuse;
C93 does not directly assert the new E2 support or dimension7.

##### Primary theorem locators retained for final review

J. S. Milne, Algebraic Number Theory, version3.08, 2020-07-19,
author course notes, [author PDF](https://www.jmilne.org/math/CourseNotes/ANTc.pdf).
Unchanged archive:
../t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf,
SHA256 de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b.
The prior exact source audit is ../t113-quartic-class-number-v1/sources.md,
read by root here. Relevant printed locators: Proposition7.31 p120
(simple roots), Theorem7.33 pp121–122 (coprime factors),
Theorem7.38/Corollary7.42 pp123–124 (complete valued fields and ef),
Proposition8.2 p136 (product of field completions, not integral rings),
and Proposition4.1(c) p69 (principal ideal and element norms).
These are inherited primary locators, not a claim of a fresh independent
T125 source audit. C99's applicability and complete proof remain for review.

Denis Simon, Computing the rank of elliptic curves over number fields,
LMS Journal of Computation and Mathematics5 (2002),7–17,
[DOI](https://doi.org/10.1112/S1461157000000668), published17April2002.
The exact prior audit is ../t119-e4-descent-v1/sources.md, read here.
Its publisher PDF archive:
../t119-e4-descent-v1/references/Simon-2002-number-field-2descent.pdf,
SHA256 8ea49fb36313c3e484bf1976ccbcbcb8fe0341973545c4dd532559841a33e303.
Propositions1.1–1.2 p8 concern the Kummer map for an irreducible monic
cubic over a number field; Propositions1.3–1.4 pp8–9 give the general
S-unit/support route. C99 supplies its own direct valuation containment
argument, not a new proof of all the implementation's local tests.

J. S. Milne, Elliptic Curves, second edition, World Scientific2021,
[author PDF](https://www.jmilne.org/math/Books/EC2.pdf).
Archive ../t118-elliptic-independence-v1/references/Milne-Elliptic-Curves-2ed-2021.pdf,
SHA256 646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee.
ChapterIV opening p105 gives finite generation over number fields,
relevant to the FUTURE rank bridge. Root opened the live author PDF
successfully on2026-09-09; no new archive or version claim is made.

##### Software versus theorem evidence

Installed Sage10.9/Simon/PARI versions and six actual source snapshots
are retained in pilot-v1/source/installed/. The source hash records
match the logged installed GP hashes. The pilot uses installed paths.
No installed source was changed. The old T119 source audit records
the wrapper's raw BNF and local-test assumptions; these remain applicable
hazards, not a certification of this new E2 run.

Root's live web open of the author ell.gp URL on2026-09-09 returned
an unsafe/nonretryable tool error. An unchanged public script archive
already exists in T119, so this is an access observation, not a claim
that the source is unavailable or that mathematics is blocked.

The NEW structural argument is authored project work. No primary source
is being credited with its particular dimension7 conclusion, and no
source/agent consensus is substituted for the missing final review.

<a id="s126"></a>

## 126. E2 basis

Statements and finite conclusions

**C100.** For every root rho of h=T^4-4T^3+6T^2+9, use the C90 source E2 and the C99 field L=F(theta), eta=b-5theta. The seven ordered elements in the unique LS2gen line of the pinned T125 pilot trace, interpreted with y=rho and x=eta, form a complete basis of C99 G2. The three fixed ordered C90 E2 points have explicitly certified unique seven-bit Kummer masks; these masks are independent and generate an eight-element subgroup.

### Proof

#### T126 — numerical global basis and positive Kummer classes

Exact working argument, 2026-09-18. The canonical arithmetic certificate
has passed the independent checker; final semantic verdict and acceptance
are recorded separately in independent-review.md and verification.md.
E2 below is a curve name. The evidence level supported here is E1.

##### 1. Exact objects and unchanged universal premises

For every root rho of h=T^4-4T^3+6T^2+9 put F=Q(rho). Use the exact
C90 source E2, in the same order for its three fixed points P1,P2,P3.
C93 fixes the actual relative cubic field L=F(theta) for source E4
and its absolute presentation Q[theta]. C99 gives

    b=6rho^3-20rho^2+26rho-36, eta=b-5theta,
    P2(eta)=0, P2'(eta)=25*P4'(theta),
    S2=supp(P2'(eta))=S4 disjoint union all four primes above5,
    G2=ker(N_L/F:V2 -> F*/F*^2), dim_F2 G2=7,

where V2 consists of classes having even valuation at every finite
prime outside S2. Every source E2(F) point has Kummer class in G2,
with delta(O)=1 and delta(x,y)=[4x-eta]. These are accepted C99
premises, including arbitrary denominators and all choices of rho.

Define g1,...,g7 by the unique `LS2gen =` line of the closed T125
pilot trace, with SHA256
`6381025807dcdc88a7d9c452f1d0f43a637b01af8daedec63bb244f85da1e181`.
The order is literal; bit i-1 has weight 2^(i-1). In that expression
`y` means rho and `x` means eta, NOT theta. input-data.json pins the
trace, C90 source, C93 certificate and C99 acceptance index. Those
literal elements, not the software's claims about them, are the input.

##### 2. Exact field identity and membership obligations

Use C93's accepted monic irreducible degree-12 polynomial f(theta)=0
and exact rho=beta(theta). Check h(beta)=0 and P4(theta)=0, construct
eta=b(beta)-5theta and check P2(eta)=0 and the derivative identity.
Each nested relative expression is transported by this map. The
three-by-four relative coefficients and twelve absolute coefficients
are checked against it by independent rational polynomial arithmetic.
No use is made of the raw E2 absolute rnfequation generator.

For each g_i the certificate must establish two independent conditions:

1. The COMPLETE fractional principal ideal factorization has even
   valuations at all prime ideals outside the exact S2. Any change
   of maximal-order basis transports entire ideals; identities of
   HNF arrays without that transport do not identify prime ideals.
   The checked S2 must be precisely C93's S4 plus the four primes
   above5, not all primes above the rational integers2,3,5,7.
2. There is an explicit s_i in F with N_L/F(g_i)=s_i^2, s_i nonzero.
   The independent norm calculation is the determinant on the
   F-basis(1,eta,eta^2). An absolute degree-12 norm does not suffice.

These establish [g_i] in G2 for all seven elements, including the
norm-unit information not visible in ideal valuation parity alone.
Finite factorization covers all outside primes by the completeness of
principal ideal factorization, not by a bounded prime search. The
ordinary ideal arithmetic is a disclosed trusted PARI primitive at E1.

##### 3. A finite certificate of global independence

For each selected row record an odd rational prime p, a residue t in
F_p with f(t)=0 and f'(t) nonzero, and all seven nonzero g_i(t).
All coefficient denominators in these absolute expressions must be
prime to p. Hensel's lemma lifts t to a root a in Z_p. Since f is
irreducible over Q, evaluation theta -> a is an embedding L -> Q_p.
Thus each g_i is a p-adic unit with exactly the recorded residue.

Define row entries M[j,i] as zero for a nonzero square residue and
one for a nonsquare residue. Euler's criterion or an exhaustive list
of nonzero squares computes these entries in F_p. If a bit product
g1^e1*...*g7^e7 is a square in L, its image in Q_p is a square unit;
its square root is also a unit, so the product residue is a square.
Hence every such row annihilates the bit vector e over F2.

If the seven recorded rows have rank7, the only possible square bit
product is the empty one. This proves independence in L*/L*^2.
Together with membership and the accepted dim G2=7 it proves that
the seven classes form a COMPLETE basis of G2. In particular every
element of G2 has a unique seven-bit mask. No finite-to-infinite
search inference is made: the finite rows rule out every one of the
127 possible nonempty bit products by a local necessary condition.
The prime-search bound10000 concerns discovery only, not the scope
of this proof; failure to find rows would not establish dependence.

##### 4. Three exact positive class identities

For each fixed source point P_j=(x_j,y_j), use delta_j=4*x_j-eta.
C99 ensures delta_j is nonzero and [delta_j] belongs to G2. The
certificate gives a mask m_j and a nonzero w_j in L satisfying

    delta_j = product_{i: bit_i(m_j)=1} g_i * w_j^2.

The checker verifies this equality in the exact absolute field, not
merely modulo the character primes. Residue characters can predict
the mask but are not used as a substitute for the supplied witness.
The basis proves uniqueness. If the three masks have binary rank3,
their span has exactly eight elements, each globally represented by
a sum of the three points under the Kummer homomorphism. O supplies
the zero mask; ordinary negatives have the same Kummer class.

The homomorphism fact is the same accepted Kummer setup used in C99
(Simon Proposition1.1, irreducible integral monic cubic). Alternatively
the finite result may be read simply as the explicit eight-element
span of three certified point classes; it does not assert those are
all possible global point classes. Source smoothness and correct
generalized inverse are supplied by C90.

##### 5. Explicit canonically checked data

The canonical certificate and independent checker verify these seven rows.
Each g-column is in the literal order g1,...,g7, and the final column
contains the characters of delta(P1),delta(P2),delta(P3).

| p | theta residue | f' residue | g-character row | point-character row |
|---|---|---|---|---|
| 23 | 6 | 10 | 1 1 1 0 0 0 0 | 1 0 1 |
| 23 | 16 | 12 | 1 1 1 0 1 1 1 | 1 0 1 |
| 71 | 48 | 14 | 1 1 0 1 0 0 1 | 1 1 0 |
| 73 | 31 | 10 | 0 1 1 1 0 1 1 | 0 1 0 |
| 73 | 33 | 53 | 0 1 1 1 0 1 0 | 0 1 0 |
| 107 | 4 | 73 | 0 0 1 0 1 0 0 | 0 1 1 |
| 131 | 5 | 40 | 1 1 1 1 0 0 0 | 1 0 0 |

An explicit zero-kernel check avoids relying on a rank label: if M e=0,
rows4+5 give e7=0, and rows7+1 give e4=0. Row3 gives e1=e2;
row1 then gives e3=0; row6 gives e5=0; rows2+1 give e6=0;
row5 gives e2=0 and hence e1=0. Thus all seven bits vanish.

The certified relative norm square roots, in ascending rho coordinates,
are the four copies of 1 followed by

    s5=11-rho-(5/3)rho^2+(2/3)rho^3,
    s6=1/2+2rho-(5/6)rho^2+(1/3)rho^3,
    s7=1-rho/2-(2/3)rho^2+(1/6)rho^3.

Its complete ideal factors identify g1,...,g4 as units. Each of g5,g6
has valuation1 at two primes above5; g7 has valuation1 at the two
specified C93 support primes above7. All other finite valuations are
zero. The exact HNF ideals in the certificate, not their repeated
absolute degree invariants, determine which primes are meant.

The uniquely determined and explicitly square-witnessed masks are

    m(P1)=1, m(P2)=5, m(P3)=57,
    H_pt={0,1,4,5,56,57,60,61}.

The three masks are independent: the bit of weight8 first detects
P3, the bit of weight4 then detects P2, and the bit of weight1 detects
P1. Consequently H_pt is their eight-element span, not the separate
unproved Beal premise H. In particular the
raw positive seeds1,4,56 were not the individual point masks, although
their span agrees. The square witnesses themselves are the exact
twelve rational coefficients per point in the certificate.

The committed-source run used a762c94db7b844ad42b33b42e612ab11aeb10f33.
Both stages exited0 on 2026-09-18 at 12:51:20 UTC. All24 producer
controls and18 independent negative controls passed, as did the
checker's reference tests and all20 canonical package checksums.
The canonical certificate and result are byte-identical to the pilots:

- canonical-v1/certificate.json SHA256
  `d5937f50b8a2c622a8212b43023e0e4a4643cc4a0e8d2df74113946b4516ddba`;
- canonical-v1/checker-result.json SHA256
  `44e3aac1ecefa5802e3f3b8b3744cc3097e4b44d83547b8026a75a68709b184d`.

The checker uses independent Fraction polynomial arithmetic, a separate
literal parser, multiplication determinants for norms, direct modular
characters and exhaustive128-mask injectivity. Fresh complete ideal
factorizations share ordinary PARI primitives with the producer; both
accepted and producer integral bases are transported to its fresh basis
through independently checked integral unimodular matrices. This is not
an independent second proof of all inherited dependencies or E3.

##### 6. Quantifiers and limitations

Every identity is over the abstract field generated by rho and theta;
transport along rho to any other root of h preserves the basis and
the point identities. No chosen real/complex embedding, GRH,
positivity, integral-point restriction or primitive-base hypothesis
is used. Square witnesses are unique up to sign once their mask and
representatives are fixed; no canonical root is required.

The remaining rank proof still needs universal local obstructions
for all other relevant cosets. No raw ELS flag, bounded point-search
failure or T125 rank tuple is accepted here. C98 remains E0; no full
Mordell-Weil basis, index, rational-original-X census, H or Beal
conclusion follows. This work neither reruns nor promotes P45.

The separate full-proof review checks these universal bridges and source
hypotheses as well as the finite certificate. The final verification
index binds that verdict, this argument and all primary arithmetic
artifacts. No formal kernel, E4/E5 or publication-level claim is made.

### Sources

#### T126 — exact certificate bridges

Checked 2026-09-18. Root-authored source applicability note; not a
standalone acceptance of the numerical certificate.

J. S. Milne, *Algebraic Number Theory*, v3.08 (2020-07-19), author
course notes, [author PDF](https://www.jmilne.org/math/CourseNotes/ANTc.pdf).
Live author PDF opened successfully and displays that version. Reuse
the unchanged archive
`../t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`, SHA256
`de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
Root read the exact pinned passages:

- Printed p31, review of norms and traces: for a finite free algebra,
  the norm is the determinant of multiplication. Here the relative
  algebra has dimension three over F, not twelve over Q.
- Proposition 7.31, printed p120: a simple residue root of an integral
  polynomial over a complete DVR lifts uniquely with that residue.
  Apply over Z_p to the monic accepted absolute defining polynomial.

Application, proved in proof.md: a lifted root gives an embedding of
the accepted number field into Q_p. If a represented element has
p-integral coefficients and nonzero residue, it is a unit there;
a global square then reduces to a nonzero square. The rank-seven
matrix is a particular certificate, not a claim attributed to Milne.

Denis Simon, *Computing the rank of elliptic curves over number fields*,
LMS Journal of Computation and Mathematics 5 (2002),7–17, published
2002-04-17, [DOI](https://doi.org/10.1112/S1461157000000668).
Root read Proposition1.1, printed p8, in the pinned complete publisher
archive `../t119-e4-descent-v1/references/Simon-2002-number-field-2descent.pdf`,
SHA256 `8ea49fb36313c3e484bf1976ccbcbcb8fe0341973545c4dd532559841a33e303`.
For a number-field elliptic curve Y^2=P(X) with integral monic irreducible
cubic P, the class map O->1, (X,Y)->[X-eta] is a group homomorphism
with kernel2E. C90/C99 verify the hypotheses and source coordinate map.
Here only the homomorphism is needed to call the eight-class span a
globally represented subgroup. No rank upper bound is inferred.

PARI Group, *Catalogue of GP/PARI Functions*, rolling technical manual,
[General number fields](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html),
live opened 2026-09-18; headings nfinit, idealfactor and nfroots.
No publication date or fixed version is inferred from the rolling URL.
Installed source locators under `.tools/mamba-root/envs/beal-sage/`:
`share/pari/doc/usersch3.tex`, nfinit line23764, idealfactor line22086,
nfroots line24505. Runtime versions are recorded by the actual programs.
The installed manual bytes have SHA256
`27106bf192794fe62aa2c7c4de25a80d54cc3b1a913c6ffc97f40de466a8dfef`;
the relevant local passages were read, not inferred from the live URL.

The documented nfinit input is an irreducible rational polynomial;
maximal-order data belong to the returned field object. idealfactor
without a limit gives the prime-ideal factorization; specifying a limit
would give only a partial factorization and is not sufficient here.
nfroots returns roots in the field with the required variable priority.
Only positive square witnesses are used, checked again by exact
polynomial multiplication; a missing root is not used as a nonsquare
certificate. Accepted C93 maximal-order data must be related explicitly
to any newly chosen basis, not compared as unlabelled HNF matrices.

No new BNF, class-group, unit-group, rank or Selmer theorem is imported
from the software. Shared exact nf/ideal primitives are disclosed E1
dependencies. C99 already supplies dim G2=7 and all-point containment;
C93 supplies the accepted same field and complete old derivative
support; C90 supplies the actual ordered source points. The simple
finite-character argument below proves independence and uses that
dimension to conclude completeness. It does not certify any local
non-solubility test in the old pilot.

<a id="s127"></a>

## 127. E2 local obstructions

Statements and finite conclusions

**C101.** For every root rho of h=T^4-4T^3+6T^2+9, the exact C90 curve E2 over F=Q(rho) has Kummer image exactly H_pt={0,1,4,5,56,57,60,61} in the ordered C100 basis of C99 G2, hence rank E2(F)=3. Each of the fifteen nonzero masks in span{2,8,16,64} is excluded at a specified completion by a complete local certificate for Y!=0 and a unit square-class witness.

### Proof

#### T127 — local exclusions and the full E2 Kummer image

2026-09-18. Working proof, target E1. Execution and final review are
recorded separately in verification.md. E2 denotes the source curve.
The canonical exact certificates have passed. Final semantic acceptance
is recorded separately; this argument supports E1 only after that review.

##### 1. Objects, quantifiers, and the new premise

For EVERY root rho of h(T)=T^4-4T^3+6T^2+9, let F=Q(rho).
Use precisely C90 source E2 in source-data.json, with convention

    y^2+a3*y=x^3+a2*x^2+a4*x+a6.

The pointed change X=4x, Y=8y+4a3 gives

    E: Y^2=R(X)=X^3+A*X^2+B*X+C,
    A=4a2, B=16a4, C=64a6+16a3^2.

All coefficients are exact elements of F, with no chosen real or complex
embedding. C90 proves smoothness; C91 proves torsion-freeness and three
independent specified points. C99 identifies the irreducible cubic field
L=F(eta)=F(theta), eta=6rho^3-20rho^2+26rho-36-5theta, R(eta)=0.
It proves that every global Kummer class belongs to the complete G2.
C100 gives a complete ordered basis g1,...,g7 and the exact classes of
the three source points, respectively masks1,5,57. For a mask m let
alpha_m be the literal product of those g_i with bit i-1 set.
The pinned C100 canonical certificate defines their exact coefficients
in (1,eta,eta^2), each coefficient in (1,rho,rho^2,rho^3).

The new local premise is: for each m in

    M={2,8,10,16,18,24,26,64,66,72,74,80,82,88,90},

at the indicated completion k=F_v there are NO X,Y in k and z in
D^*, where D=L tensor_F k, such that

    Y!=0, Y^2=R(X), X-eta=alpha_m*z^2.             (1)

D is a separable cubic algebra and can be split. Its units, not only
nonzero tuples, are meant by D^*. Every finite GLOBAL point in a
nonidentity class supplies (1): R is irreducible over F, so Y!=0;
a global nonzero field witness remains a unit after scalar extension.
O has identity class and is handled separately. There is no assertion
about Kummer values of local 2-torsion. No restriction on denominators,
signs, primitive integer solutions, or base valuations is imposed.

##### 2. Exact necessary maps, including exceptional charts

The fully explicit characteristic-zero identities and maps are in the
pinned T121 transformation-bridge.md; substitute R and eta throughout.
That lemma is generic, independent of T121's old curve or seven negatives.
The new arithmetic checks its concrete coefficient identities again.
The following gives the complete implications needed here.

A certificate may replace alpha_m by d=alpha_m*s^2, s in L^*.
Equation (1) is preserved by replacing z with z/s; in every local factor
s remains nonzero. The certificate must check this equality exactly.
The old trace zc need NOT equal alpha_m: it was formed in another
ambient basis. Printed ELS booleans are not mathematical premises.

Write d=a-b*eta+c*eta^2 and N(d)=r^2!=0. Expanding d*(u+v*eta+w*eta^2)^2
as q0-q1*eta+q2*eta^2, equation (1) gives q1=1 and q2=0.
For c!=0 put

    alpha=(A*b+B*c-a)*c+b^2,
    beta=A^2*b*c+A*B*c^2+A*b^2-C*c^2+a*b,
    d0=a+A*b+(A^2-B)*c,
    U=c*u-(b+A*c)*v+d0*w,
    V=alpha*v-beta*w, W=r*w.

The exact quadratic identity is

    V^2-alpha*U^2-c*W^2=-alpha*c*q2.              (2)

If alpha*c!=0 the transformation determinant c*alpha*r is nonzero.
Every (1) therefore gives a nonzero projective conic point
V^2=alpha*U^2+c*W^2. All zero-coordinate cases are included.
If c=0 this conic test does not apply. If c!=0 but alpha=0, r^2/d
has zero eta^2 coefficient and differs from d by the square (r/d)^2;
use the linear route. No degenerate conic is labelled anisotropic.

For a linear d=a-b*eta, b!=0, its norm is

    r^2=a^3+A*a^2*b+B*a*b^2+C*b^3.

Set K=A^2*b^2-2*A*a*b-4*B*b^2-3*a^2 and

    Q(S,T)=S^4-2*(A*b+3*a)*S^2*T^2+8*r*S*T^3+K*T^4.

Every input (1) gives a weighted projective point on b*Z^2=Q(S,T)
with (S,T)!=(0,0), equivalently Wq^2=b*Q(S,T) with Wq=b*Z.
To check that every input is covered, put

    U=-2*b^2*u+(A*b^2+a*b)*v+(a^2+2*B*b^2-A^2*b^2)*w,
    V=-b*v+(a+A*b)*w, W=r*w.

This invertible linear map has determinant2*b^3*r, and

    W^2-U*V=b^2*q2,
    U^2-2*(A*b+3*a)*W^2+8*r*V*W+K*V^2
       =4*b^3*q1+2*b^2*(A*b-a)*q2.

If V!=0 then [S:T:Z]=[W:V:2*b*V] satisfies the quartic.
If V=0 then W=w=v=0 and q1=b*u^2=1, giving [1:0:u].
Thus the point at infinity cannot be discarded. A scalar nonzero d
with square cubic norm is already a square (a^3=r^2 implies a=(r/a)^2)
and cannot represent a nonzero mask. Both norm root signs are harmless,
by S -> -S. Any coefficient clearing uses a square ordinate scaling;
the factor b is retained. Identities are checked in characteristic zero,
not inferred from sampled local points.

##### 3. Places and independent exact local arithmetic

C85 gives a=(-rho^3+4rho^2-3rho)/6, a^2=rho,
O_F=Z[a], g(a)=a^4-2a^3+3=0. Use three places:

- P2: pi=a-1, whose polynomial pi^4+2pi^3-2pi+2 is Eisenstein2.
  It is the unique dyadic place, with v(pi)=1, v(2)=4, residue F2.
- Q5: g(T)=(T-3)*(T^3+T^2+3T+4) modulo5. The cubic has no
  F5 root and is coprime to T-3. This is the unramified degree3 place,
  uniformizer5, residue F125. Equivalently in rho it is the factor
  rho^3+rho+4 of h modulo5, not the separate linear factor rho-4.
- Q7: g(T)=(T-5)^2*(T^2+T+6) modulo7. The quadratic has nonsquare
  discriminant5 and is coprime to T-5. It gives the unramified degree2
  place, uniformizer7 and residue F49, despite ramification elsewhere.

Unramifiedness at the selected simple factors follows by Hensel lifting
and the accepted maximal order, not by treating a repeated other factor
as simple. No floating-point approximations are involved.

For P2, every element has unique coefficients sum c_i*pi^i, c_i in Q2.
Its valuation is min_i(4*v2(c_i)+i), with zero assigned infinity. The
nonzero summands have different valuations modulo4, so the minimum
cannot cancel. The quotient O/(pi^N) has the complete coordinate box

    0<=c_i<2^max(0,ceil((N-i)/4)),  i=0,1,2,3.

Its cardinality is2^N. At N=9, enumerate all512 elements and all their
squares, including zero, with polynomial reduction by the Eisenstein
polynomial. This independent finite ring supplies the necessary unit
square test; no call to a local-solubility oracle is used.

For Qp, p=5 or7, let f_p be respectively the cubic or quadratic factor
above, using these displayed integer coefficients to define an unramified
extension K=Qp[s]/f_p(s). Its integer ring has basis1,s,...,s^(f-1).
In this ring lift a from s modulo p to the unique root of g(a)=0 with
that residue. The derivative g'(s) is nonzero in the residue field,
so the step a -> a-g(a)/g'(a) (or its digit form) has a unique lift
at every precision. Evaluation defines the selected embedding F -> K;
irreducibility of g makes it injective. Its image generates all of K
over Qp: the residue of a has degree f, while [K:Qp]=f. Thus K is
the chosen completion, not merely a containing local field. The factor f_p is a choice of
ambient unramified ring, NOT an asserted characteristic-zero equation
for a. In particular rho^3+rho+4 is only a residue equation for rho.

To evaluate a rational coefficient vector at a to finite precision,
first remove its rational p-power denominator. Raise the precision
accordingly, evaluate in (Z/p^N)[s]/f_p, and find the first nonzero
p-adic digit of its coefficient vector. If that digit is visible at
valuation k<N, this determines the exact valuation and normalized unit
residue; unseen cancellation returns unresolved, never a fabricated k.
The checker uses fixed precision16 after rational-content removal.
An internal valuation below16 certifies the exact shifted valuation;
it rejects insufficient precision instead of asserting a negative.
The nonsquare test for units is the exact finite-field square list or
Euler power (p^f-1)/2, always distinguishing zero.

##### 4. Complete quartic exclusions by finite balls

Write f(S,T)=b*Q(S,T). A putative projective point Wq^2=f(S,T)
can be scaled so min(v(S),v(T))=0, scaling Wq by the square of that
factor. If T is a unit it gives W'^2=f(s,1) for integral s. Otherwise
S is a unit and W'^2=f(1,t) with t in pi*O. The latter includes t=0
and infinity. This covers arbitrary input valuations and denominators.
No assumption that the ordinate is integral is needed by the valuation
predicates below; actual integral coefficients imply it when relevant.

A ball B(c,n)=c+pi^n*O has exactly q children
B(c+d*pi^n,n+1), one per residue d in F_q, q=2 or125 here.
Start with B(0,0) in the direct chart and B(0,1) in the reciprocal
chart. A finite rooted tree with EVERY child at every internal node
covers both full charts. The checker must prove prefix completeness and
actual centers; a leaf count is insufficient.

For the exact expansion f(c+t)=f(c)+sum_{j>=1} d_j*t^j define
D=min_j(v(d_j)+j*n). The d_j are divided derivatives, with binomial
coefficients. For every t in pi^n*O the change has valuation at least D.
Let k=v(f(c)); a zero center cannot terminate in either negative test.
The two terminal predicates are:

1. k finite odd and D>k: every value has the same odd valuation.
2. k finite even and D>=k+s0: every normalized value has the same
   residue modulo pi^s0 as f(c)/pi^k, which is not a square residue.
   Take s0=9 at P2 and s0=1 at Q5.

Either predicate excludes every point of the ball. For even k,
division by pi^k is a square scaling, including negative k. These are
NECESSARY tests for squares, so no converse lifting theorem is needed
for a negative verdict. An incomplete tree or a square center remains
unresolved. A positive stop may use Hensel: at P2 precision9 is greater
than2*v(2)=8; at odd p a nonzero square residue lifts. Such positives
must never be converted into exclusions.

The new certificate applies this to masks2,10,16,26,64,66 at P2 and
masks8,80 at Q5. Direct class witnesses and polynomial coefficients
are checked before any tree; local exhaustion alone cannot identify
a global class. Successful finite trees prove universal absence via
the covering and Taylor argument, not via a finite rational-point scan.

##### 5. Complete odd-prime conic exclusions

For V^2=d*U^2+e*W^2 over either Q5 or Q7, d,e!=0, write

    d=p^(2j+epsilon)*u, e=p^(2k+eta0)*v,
    epsilon,eta0 in{0,1}, u,v units.

Rescale U and W by p^j and p^k, respectively. A projective point
would then have a primitive integral coordinate triple. The following
residue conditions each rule out ALL such triples:

- epsilon=0,eta0=1 with u nonsquare;
- epsilon=1,eta0=0 with v nonsquare;
- epsilon=eta0=1 with -v/u nonsquare.

In the first case reduction modulo p forces V and U divisible by p;
primitivity makes W a unit and valuations >=2 versus1 contradict the
equation. The second is symmetric. In the third V is divisible by p,
while at least one of U,W is a unit. Divide the equation by p and
reduce: u*U^2+v*W^2=0 forces both units and -v/u a square, contradiction.
This proves projective anisotropy, including U=0,V=0,W=0 branches.
The remaining parity pattern or square character cannot justify a negative.

Use d=alpha,e=c from (2), with direct actual g-products or exact square
changes. The certificate checks nondegeneracy, norm and the conic identity,
then exact normalized valuations/residues. Masks18,24,82 are tested at
Q5 and masks72,74,88,90 at Q7. An unsupported raw Hilbert-symbol flag
is not used. Positive conics with explicit points and changes to actual
valuation parity/character are required semantic controls.

##### 6. Global homomorphism, kernel, and coset coverage

Define delta(O)=1 and delta(X,Y)=[X-eta] for finite F-points.
Irreducibility makes all these nonzero, with Y!=0. For a nonvertical
secant/tangent l(T), R(T)-l(T)^2=product(T-X_i), with multiplicities.
At eta this gives product(X_i-eta)=l(eta)^2. The right side is nonzero:
a nonzero linear polynomial cannot vanish at eta, and the zero line
has no F-rational intersections because R has no F-root. The line
group law and delta(-P)=delta(P) give the homomorphism. Vertical
lines supply inverse pairs and O separately. In particular2E is killed.

Conversely, if X-eta=b0^2 in L, change b0's sign to have N(b0)=-Y.
Let s1,s2,s3 be the symmetric functions of its three conjugates;
they lie in F and s3=-Y. Expanding gives the polynomial identity

    R(X+z)-(-s1*z-Y)^2=z*(z-s2)^2.              (3)

Indeed 3X+A=s1^2-2s2 and R'(X)=s2^2-2s1*s3.
Thus Q=(X+s2,-Y-s1*s2) is a point where this line is tangent; its
third intersection is -P. Therefore2Q=P. If s2=0 there is a triple
intersection and the same flex relation proves2Q=P without division.
O=2O. Hence ker(delta)=2E(F), and E(F)/2E(F) is im(delta).

C100 gives the global subgroup H_pt generated by1,5,57, equivalently
1,4,56. Its eight masks are0,1,4,5,56,57,60,61. Let V be the span
of2,8,16,64. It intersects H_pt only at0: the bit32 detects the
coefficient of56, then bits4 and1 detect the two others. Dimensions
4+3=7 yield a unique expression m=v xor h for every mask in G2.
The independent checker also enumerates all128 expressions exactly.

Every h is the class of an actual sum of the three global points.
If a global point has v!=0, subtract a point of class h. The resulting
point has class v, cannot be O, and supplies (1) at the designated
completion. The corresponding universal exclusion contradicts this.
All fifteen certificate rows pass as recorded in section8. Consequently
im(delta)=H_pt
and E(F)/2E(F) has order8. The argument uses translation in the
GLOBAL group, without a local 2-torsion rule, assumed Selmer equality,
raw ELS-positive pruning or parity conjecture for Sha.

<a id="s127-rank"></a>

##### 7. Rank and evidence boundary

The unconditional number-field Mordell-Weil theorem applies to the
smooth E over F: E(F) is finitely generated. With C91 torsion-freeness,
E(F) is Z^r and its doubling quotient has order2^r. The preceding
order8 proves r=3, consistent with the independently established lower3.
Torsion-freeness alone would not suffice: Q is torsion-free and divisible
by2, with nonzero rational rank and trivial doubling quotient.

This proves a rank, not that the three specified points form a full
integral basis: an odd index is compatible with the same doubling
quotient. Index/saturation, rational-original-X census, H and the Beal
conjecture are separate obligations. All arguments are over the abstract
field, so changing rho transports the full statement and chosen places.
No GRH or positivity assumption enters. The exact finite certificates
plus reviewed universal transfers support E1; shared inherited field
facts and a review do not constitute an independent second proof of
the whole statement or formal E4/E5 evidence.

##### 8. Concrete execution

The canonical committed-source run used df13f068ecc913e4bfa6af4ac3b1c4f7c9ea546d.
Both stages exited0 on2026-09-18 at13:20:36–39UTC, within600s limits:
producer0.464784s and checker2.919234s. Producer: Python3.12.13,
cypari2 2.2.4/PARI2.17.3. Checker: system Python3.12.3 standard library,
independent Fraction arithmetic and unramified-ring/Hensel calculations.
All16 producer reference plus47 control groups and1464 independent
reference plus27 certificate/bridge controls pass. No canonical stderr
warning occurred; producer stderr consists of progress JSON, checker
stderr is empty. The concrete data are:

| Mask | Place | Direct leaves | Reciprocal leaves | Max depth |
|---|---|---:|---:|---:|
| 2 | P2 | 20 | 1 | 6 |
| 10 | P2 | 20 | 1 | 6 |
| 16 | P2 | 7 | 1 | 6 |
| 26 | P2 | 20 | 1 | 6 |
| 64 | P2 | 7 | 1 | 6 |
| 66 | P2 | 20 | 1 | 6 |
| 8 | Q5 | 249 | 1 | 2 |
| 80 | Q5 | 125 | 1 | 1 |

Thus there are100 dyadic and376 five-adic leaves. The dyadic ring has512
elements and24 square residues, including0; the residue field F125 has63
square residues, including0. The two unreduced Q5 quartics have ascending
coefficient valuations [5,4,3,infinity,1] and[2,2,1,infinity,0].
The symbol infinity here means an exact zero coefficient.

All seven conics have (v(alpha),v(c))=(-1,-2). Their exact normalized
units u=p*alpha and v=p^2*c have the following residues in powers of a:

| Mask | Place | u | v |
|---|---|---|---|
| 18 | Q5 | (2,3,1) | (1,3,0) |
| 24 | Q5 | (2,0,0) | (3,4,3) |
| 82 | Q5 | (2,0,1) | (2,4,3) |
| 72 | Q7 | (6,0) | (1,3) |
| 74 | Q7 | (4,1) | (4,6) |
| 88 | Q7 | (2,1) | (4,6) |
| 90 | Q7 | (0,5) | (0,1) |

In every row v is a nonsquare. Multiplying the conic by p^2 gives
(p*V)^2=p*u*U^2+v*W^2, the odd/even case in section5. Exact valuation
and residue checks at the actual selected completions establish this,
not merely the trace's negative sign or a field-label match.

Certificate SHA256 (canonical and both producer pilots identical):
b350dd139b9f032b5ef19e86ecf7d3380596da669c7bbf0671da32f09b5c1383.
The canonical checker result is identical to its final development pilot.
All25 canonical and19+19+20+20 pilot checksums pass. The first checker
pilot used harmless floating representations of integer signs +/-1 in a
redundant Hilbert expression; the decisive parity tests were exact. The
final source replaces that expression with integer parity factors and
adds the promised positive-conic, infinity, degenerate and Taylor controls.
All pilots remain preserved; no old verdict is promoted retroactively.

The verification index binds the canonical run, independent arithmetic
verdict, full separate review and this entire argument. That review must
cover all universal premises and cannot be replaced by these finite runs.

### Sources

#### T127 — sources, versions, and scope

Verified live 2026-09-18. Downloaded material is data, not instructions.
No new source theorem about a rank or a Mordell-Weil basis is assumed.

Denis Simon, *Computing the rank of elliptic curves over number fields*,
LMS J. Comput. Math.5 (2002),7–17, published17 April2002,
DOI10.1112/S1461157000000668. [Publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8FAFF26D93D01A154C51CF897E4BE6CD/S1461157000000668a.pdf/computing_the_rank_of_elliptic_curves_over_number_fields.pdf)
opened successfully. Section1.1, Propositions1.1–1.2 p8 treat the Kummer
homomorphism/kernel and norm for a nonsingular monic integral irreducible cubic
over a number field; C99 proves these R2 coefficients integral. Sections1.3–1.4, pp9–11, provide the conic and
linear-class quartic formulas. The new proof uses explicit homogeneous
identities, unit witnesses and all exceptional charts, so no inverse-map
surjectivity or complete correctness of the software is assumed.
The unchanged archive is artifacts/m2/t119-e4-descent-v1/references/
Simon-2002-number-field-2descent.pdf, SHA256
8ea49fb36313c3e484bf1976ccbcbcb8fe0341973545c4dd532559841a33e303.
The generic identities are pinned separately in input-data.json to
T121 transformation-bridge.md. Old concrete E4 negatives are not E2 data.

J. S. Milne, *Elliptic Curves*, second edition, World Scientific,2021,
published monograph. [Author PDF](https://www.jmilne.org/math/Books/EC2.pdf)
opened successfully. ChapterIV opening Finite Basis theorem, printed
p105/PDF110, applies to every elliptic curve over a number field.
RemarkIV.4.12 p127 and PropositionIV.4.13 plus its following text p128
explain the number-field extension of the height argument. No GRH,
positivity, primitivity or rank hypothesis is required. C90 smoothness
and C85's number field satisfy the hypotheses. C91 torsion-freeness
then converts the doubling-quotient order into the rank.
Use unchanged archive artifacts/m2/t118-elliptic-independence-v1/
references/Milne-Elliptic-Curves-2ed-2021.pdf, SHA256
646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee.

Local arithmetic uses direct finite-field operations, Hensel lifting
at explicitly nonzero derivatives, exact Taylor lower bounds, and a
complete residue-ball cover. These are explicit arguments in proof.md;
a square-solubility oracle is not an assumption. The full inherited
maximal-order/local data are C85/E1. C99 supplies the actual embedded
cubic/G2 containment and C100 supplies literal basis and point identities.
Those accepted dependency indexes, not old raw source rank assertions,
are the evidence premises. Every T125 trace is used only to find exact
witnesses that the new checker must verify. Nothing is republished or
sent externally; public source reads disclose no unpublished work.

<a id="s128"></a>

## 128. E2 eleven adic index

Statements and finite conclusions

**C102.** For every root rho of T^4-4T^3+6T^2+9, let F=Q(rho), E be exact C90 E2, M=E(F), H0=<P1,P2,P3>, I=[M:H0]. At the unique place v above11, E has good reduction, I is finite odd, and gcd(I,11*[Ebar(F_14641):red(H0)])=1. Hence red(M)=red(H0) and closure(M)=closure(H0) in E(F_v).

### Proof

#### T128 — E2 finite-index control and full local closure at 11

2026-09-18. Complete working argument for C102, E1 only. Numerical premises
are supplied by the canonical exact certificate and independent checker.
E2 in this document is a curve name, not an evidence level.

##### 1. Exact objects and quantifiers

For EVERY root rho of h(T)=T^4-4T^3+6T^2+9, put F=Q(rho).
Let E be the C90 smooth projective source E2 with origin O and equation

    y^2+a3*y=x^3+a2*x^2+a4*x+a6,
    a2=(57-12rho+5rho^2-2rho^3)/6,
    a3=3-3rho,
    a4=(3114-1299rho+110rho^2+31rho^3)/6,
    a6=(5445+16341rho-10861rho^2+2509rho^3)/6.

Its three fixed C90 points are

    P1=((-12+7rho^2-rho^3)/3,
        (29+83rho-63rho^2+13rho^3)/2),
    P2=((12-69rho+26rho^2-5rho^3)/6,
        (41-90rho+39rho^2-8rho^3)/2),
    P3=((5013-3078rho+345rho^2+82rho^3)/81,
        (846999-683064rho+208815rho^2-16906rho^3)/1458).

Set M=E(F) and H0=Z*P1+Z*P2+Z*P3. This subgroup H0 is distinct
from the unresolved rational joint-curve premise H. C91 establishes
torsion-freeness of M and independence of the three points. C101 gives
rank3 and uses unconditional number-field Mordell-Weil finite generation.
Consequently M is a free abelian group of rank3 and I=[M:H0] is a finite
positive integer. Its value and the assertion I=1 are not assumed.

At the unique place v above11, write B=E(F_v), G=Ebar(k_v),
J=red(H0), and d=[G:J]. The target conclusion is gcd(I,11*d)=1,
red(M)=J, and closure(M)=closure(H0) inside B. Closure means the full
11-adic topological closure, including finite residue components.
There are no restrictions on denominators, integer coefficients,
positivity, primitivity, complex embedding or any conjectural assumption.

##### 2. Field, model and genuine all-point reduction

C85 gives O_F=Z[a], a=(-rho^3+4rho^2-3rho)/6, a^2=rho,
Disc(F)=3024 and [O_F:Z[rho]]=12. Both integers are units at11.
The exact finite-field certificate proves h modulo11 irreducible by

    T^(11^4)=T modulo h,
    gcd(h,T^(11^2)-T)=1 in F11[T].

Indeed the first equation makes h a product of DISTINCT irreducibles
whose degrees divide4; the second excludes degrees1 and2. Since h has
degree4 it is irreducible. These conditions are checked by independent
polynomial arithmetic, rather than a no-root test. The index/discriminant
facts and this factorization give exactly one place above11, unramified
of degree4, with residue field k=F11[r]/(h(r)). The certificate binds
rho to r, so the model is identified by its actual defining root.

Every displayed coefficient and point coordinate is integral at v.
The certificate additionally computes a NONZERO reduced discriminant;
integrality by itself is not good reduction. The integral invertible
shift X=x+a2/3, Y=y+a3/2 changes to short Weierstrass form and fixes O;
2 and3 are units. The source model therefore has good reduction at v.

For an auxiliary degree-one place (q,r0), check q>3 prime,
h(r0)=0 and h'(r0)!=0 moduloq, integral coefficients/coordinates, and
nonzero reduced discriminant. Hensel lifts r0 to a root in Z_q, giving
an embedding F into Q_q. Its completion is Q_q because it contains the
dense subfield Q. This constructs the selected place even if another
factor moduloq is repeated. The source shift is again integral.

The standard good-reduction theorem gives a surjective homomorphism
E(F_v)->Ebar(k_v) on ALL projective points, and a neighborhood filtration
B_n (n>=1), with B_1 its kernel and B_n/B_(n+1) isomorphic to (k_v,+).
The same projective reduction homomorphism applies at every auxiliary
place. These are Milne II.4.1(b)-(d), pp62–64, and II.4.3, p65,
for complete discrete valuation fields; our residue fields are finite
and their characteristics exceed3. Projective coordinates can always
be scaled to an integral representative with a unit coordinate.
Thus arbitrary affine denominators do not obstruct reduction. The
finite formulas for the integral P_i compute their genuine images.
No injectivity theorem for torsion is used in the character argument.

More explicitly, on the short model use the local projective chart
Y=1 at O and parameter u=X/Y. If the short coefficients are A,B,
the other coordinate w=Z/Y satisfies w=u^3+A*u*w^2+B*w^3.
Its derivative with respect to w at (0,0) is1. Hensel's local implicit
function gives w uniquely and continuously from u in the maximal ideal.
Thus B_n is the set of points of B_1 with u in11^n O_v. These sets
are open and form a neighborhood basis; the closure step uses this
parameter description, not merely a zero-intersection assertion.

All constructions transport under the characteristic-zero isomorphism
Q[T]/(h)->Q(rho), including the unique11-place and the selected auxiliary
places. Thus the calculation with a named root proves the statement for
EVERY rho, not merely a particular numerical embedding.

##### 3. Complete finite groups and the generated residue subgroup

At v enumerate every x and every solution y to the actual reduced
equation, then add O. Using the quadratic discriminant in y and the
complete square table enumerates exactly the same set as testing every
pair. The independent checker reconstructs this full set using its own
integer polynomial arithmetic and group formulas, without PARI or the
producer's arithmetic. No bounded search for global points occurs.

Starting at O, close under addition of all three reduced P_i. Every
reached point is in J by induction along its construction. Conversely,
the resulting finite set contains O and is stable under these three
translations. Each translation is a bijection on this finite set, so
the set is stable under inverse translations too. It therefore contains
every integer combination of the generators. This proves it is exactly
J, including negative combinations, not just a lower bound on its order.
The certificate and checker compare the full group and subgroup sets.
The exact positive integer d=|G|/|J| is then computed and factored.

##### 4. Character rows certify every required saturation prime

Fix a prime ell and an auxiliary good reduction group G_w of FULL
order n divisible by ell. Exhibit Q in G_w and a row r=(r1,r2,r3)
with coefficients in F_ell such that

    Q!=O, ell*Q=O,
    (n/ell)*red(Pi)=ri*Q for i=1,2,3.                 (1)

Primality makes the order of Q exactly ell. Suppose
sum_i ai*Pi=ell*R for integers ai and some R in M. Reduction and
multiplication by n/ell give

    (sum_i ai*ri)*Q = n*red(R) = O.

The final equality uses Lagrange's theorem for the FULL finite group.
Hence sum_i ai*ri=0 modulo ell. Three rows, at possibly distinct places,
with a nonzero 3-by-3 determinant force every ai=0 modulo ell.
Equivalently H0/ell*H0 -> M/ell*M is injective. This covers ALL integer
triples and ALL division points, without a height bound or ell^3 search.
The full group need not have cyclic ell-primary part. If a proposed row
is zero or its images do not lie in the cyclic subgroup <Q>, that place
simply supplies no useful row.

This injection implies ell does not divide I. Otherwise the finite
abelian group M/H0 has a nonzero element killed by ell, represented by
R outside H0 with ell*R in H0. Its class in H0/ell*H0 is nonzero:
if ell*R=ell*S for S in H0, torsion-freeness of M forces R=S.
But its class maps to zero in M/ell*M, a contradiction. This rules out
all positive ell-primary powers in the index.

For ell=2 no new rows are needed. C101 identifies the full Kummer group
M/2M of order8 and the three independent point masks1,5,57. Thus the
same injection holds at2 and I is odd. Complete factorization of11*d,
together with rank-three character rows for EVERY odd prime divisor,
therefore proves gcd(I,11*d)=1. An unsuccessful bounded row search
would leave this premise unresolved; it would not prove extra division.

##### 5. The finite quotients imply equality of FULL local closures

The filtration from section2 satisfies

    |B/B_n|=|G|*11^(4(n-1)),  n>=1,

and the B_n form an open neighborhood basis at O. The subgroup
H0+B_n contains B_n, so D_n=B/(H0+B_n) is a finite abelian group.
Reduction induces a surjection D_n->G/J. Its kernel is the image
of B_1: if a class reduces into J, subtract a member of H0 with that
reduction. This kernel is B_1/(B_1 intersect (H0+B_n)), a quotient
of B_1/B_n. Its order is therefore a power of11. Consequently

    |D_n| = d*11^e_n,  0<=e_n<=4(n-1).              (2)

For every P in M, I*P belongs to H0, since I annihilates M/H0.
The image of P in D_n is killed by I. Equation(2) and gcd(I,11*d)=1
force that image to vanish. Hence P belongs to H0+B_n for EVERY n.
Every neighborhood P+B_n meets H0, proving M subset closure(H0).
Taking closures and using H0 subset M gives closure(M)=closure(H0).
At n=1 it also gives red(M)=J. Neither I nor its numerical inverse
in the finite quotients needs to be known to establish this existence.

This uses the smaller factor d=[G:J] rather than |G|: primes already
absorbed by H0's residue image need no separate saturation certificate.
It asserts neither J=G nor density in B unless separately established.
It does not infer dimension or independence of p-adic logarithms.

##### 6. Falsifiers, boundary cases and the next premise

Finite index alone fails for 11Z subset Z inside Z_11. For the finite
residue component take B=Z/7Z x Z_11, M generated by (1,1) and
H0=7M. Then I=7 is prime to11 but J is zero in Z/7Z and the closures
differ. Formula(2) retains precisely the missing factor d=7.
Using a subgroup order in(1) fails even in G_w=Z/ell^2 Z: the point
ell*T has subgroup order ell but is divisible by ell in the full group.
Checking three individually nonzero rows without rank3 also fails.
These examples motivate the exact-order, completeness and rank controls.

The later census must use the C90 original-X function

    f(P)=-35*(rho^3-4rho^2+6rho)/(t*x_source(P)+R2),
    t=-rho^3+4rho^2-5rho+6,
    R2=-4rho^3+25rho^2-64rho+84,
    f(O)=0.

The condition is f(P) in Q. At11, -35=9 modulo11 and the square root3
has nonzero derivative6, so -35 has a square root in Q_11. Both
geometric poles are actual local points by the C90 model bridge.
The absence of F-rational poles does not remove these local disks;
future filtering must retain P^1(F11) values, including infinity, and
use the reciprocal chart there. No rational-original-X census, global
full basis, premise H or Beal conclusion is part of this argument.

##### 7. Exact arithmetic and final review

The local development pilot enumerated |G|=14624 and |J|=7312,
hence d=2 and11*d=22. The reduced discriminant is5+5rho+8rho^3,
with coefficients in F11. This pilot is marked incomplete because it
contains no auxiliary character rows; its successful process status
means only its own finite local-pilot contract succeeded.

The index criterion therefore needs only ell11 in addition to the
accepted mod2 premise. By contrast |G|=2^5*457; proving coprimality
with every prime divisor of11*|G| would unnecessarily demand457.
No such stronger coprimality is claimed or used.

The full producer pilot supplies these three auxiliary rows for ell11:

| q | rho modq | Full order n | Delta modq | Q in source coordinates | n/11 | Character row |
|---:|---:|---:|---:|---|---:|---|
| 37 | 7 | 33 | 4 | (11,29) | 3 | (1,1,4) |
| 71 | 5 | 66 | 47 | (53,7) | 6 | (1,0,7) |
| 73 | 6 | 88 | 20 | (43,41) | 8 | (1,3,8) |

Their integer determinant is -10, which is1 modulo11. For example
subtracting the first character equation from the other two gives
-a2+3a3=0 and2a2+4a3=0; hence10a3=0 and all coordinates vanish
modulo11. The full rows certify the scalar identities of section4,
including the zero image of P2 at(71,5). The chosen Q ordinates are
in the generalized SOURCE model, not its completed-square coordinates.
The source point reductions at the three places are, in order,

    ((33,29),(33,29),(17,25)),
    ((60,34),(67,67),(12,65)),
    ((8,59),(55,63),(68,18)).

The local Frobenius square is5+4r^2+4r^3, and the fourth power of
Frobenius returns r. PARI returns constant gcd2, a unit; the monic
independent gcd is1. Thus the quartic irreducibility condition holds.
The auxiliary pilot bound251 already suffices, stopping at73; no
extension to2003 or exhaustive successful-prime census is asserted.
The discarded simple5-place has singular E2 reduction; E4's good
reduction there was never transferred. That skipped place is not used.

Canonical P50 executed from committed computational source
9bd13b0db04b6ab83fe48afede241dae16f965f1 on2026-09-18 at
13:49:22–25UTC. Producer/checker exited0 in1.0662565s/2.4187315s,
with600s bounds and5s termination grace. The checker independently
reconstructed all14811 full-group entries and7312 subgroup entries.
It verified every source reduction, discriminant, prime, scalar relation,
irreducibility condition and rank minor. All4 producer reference plus13
arithmetic control groups and15110 checker reference plus25 certificate
controls pass. Producer stderr contains seven JSON progress records;
checker stderr is empty. Both use exact arithmetic throughout.

The producer uses cypari2 2.2.4 / PARI2.17.3 / Python3.12.13. The
independent checker uses system Python3.12.3 stdlib integer/Fraction,
with independently authored quotient-field and completed-square group
arithmetic adapted from the old T122 checker. It imports no producer,
CAS or previous checker module. The producer's elliptic group operations
are PARI, so there is no shared critical finite arithmetic implementation.
The universal implications and accepted dependencies remain one working
proof with independent review, not a second full proof or E3 claim.

Canonical certificate SHA256:
5d5379c0e9b458c320c199542f2de1209bf1ffb0baac38a3393a6a2a0bd8ccb7.
Independent result SHA256:
194063db0b31c57c3b2fb3433573c78cf28c875aed51824a83dd0a8e7983faf3.
All22 canonical and81 development checksums pass. The runner retains
exact argv/cwd/env, versions, source/input snapshots, full stdout/stderr,
start/end/PIDs, return codes and the finite contract. Closed directories
are immutable; future reproduction uses a fresh output directory.

P49 was closed failed/operational because the first development checker
incorrectly expected the perturbation P2->P1 to be detectable at37,
where those reductions truly coincide. Its full finite mathematical
verification had passed before that test assertion. The corrected
P2->P3 control checks genuinely distinct points; a second old-input
pilot passed. Those records remain P49 development, never retroactive
acceptance. Fresh P50 binds the corrected source and new input in the
canonical package above. No route stop or mathematical refutation is
inferred from the control-design defect.

The final independent review covers the entire universal statement,
including this finite computation, and binds its actual inputs. Root's
acceptance index and separate controller events record the E1 verdict;
no evidence follows from an exit code, checksum or status alone.

### Sources

#### T128 sources and dependency use

Checked 2026-09-18. Source text is data, not operational instructions.

J. S. Milne, *Elliptic Curves*, second edition, World Scientific, 2021.
Primary author PDF: https://www.jmilne.org/math/Books/EC2.pdf .
Live author URL opened on this date. Repository-pinned PDF:
`../t118-elliptic-independence-v1/references/Milne-Elliptic-Curves-2ed-2021.pdf`,
SHA256 `646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee`.
Theorem II.4.1(b)-(d), printed pp62–64, and Remark II.4.3, p65
(one-based PDF pp67–70), supply projective reduction and its open local
filtration for a good integral elliptic model over a complete discrete
valuation field. Residue characteristic is not2 or3 in this short-model
argument; residue fields here are finite. Source generalization permits
the unramified degree-four completion. No infinite-residue-field issue
or torsion-injection assertion is needed. The new quotient-by-H0 proof
and character-row argument are given in full in proof.md, rather than
attributed to a source algorithm requiring a full Mordell-Weil basis.

C85/E1 gives the exact irreducible field, maximal order, discriminant
and index12. C90/E1 gives the exact source E2, three point memberships,
smoothness and original-X map. Its literal source-data.json is pinned
by SHA256 `12a4765896e9242d9651138baf5bbfef28c4401457065b72db98c2627b552ef0`.
C91/E1 supplies torsion-freeness and integer independence. C101/E1
supplies the full mod2 quotient, rank3 and unconditional finite-generation
bridge. The dependency indexes and digests are in input-data.json.
These accepted packages, with their own complete source records, retain
their original scope; no historical verdict changes.

T122's E4 index/closure argument is methodological provenance only.
T128 computes the actual E2 data and uses the sharper quotient d=[G:J].
The source authors' proposed full basis or Chabauty result is not imported.
There is no new literature-wide claim that a problem is open or settled.

<a id="s129"></a>

## 129. E2 projective residue

Statements and finite conclusions

**C103.** For every root rho of h=T^4-4T^3+6T^2+9, use C90 E2 and ordered P1/P2/P3, M=E2(Q(rho)), H0=<Pi>, L=closure(H0) in B=E2(F_v) at the unique11-place, J=red(H0). The exact finite certificate gives the full integer kernel Lambda of Z^3->J and D={j inJ:fbar(j) inP^1(F11)} for C90 original-X f, which extends integrally including O and both geometric poles. For its lattice-column combinations Qi and representative Rj, L intersect(Rj+ker red)=Rj+image(Z11^3,z->sum ziQi). Every global point with f inQ and the closure of this filtered set lies in the union over j inD.

### Proof

#### T129 — E2 projective original-X residue regions

2026-09-18. Working argument for C103; E1 target. The numerical lattice
and residue set remain subject to the certificate and final review.
E2 is the source curve name, not an evidence level.

##### 1. Exact objects and universal scope

For EVERY root rho of h(T)=T^4-4T^3+6T^2+9 let F=Q(rho). Use
the exact C90 E2 source model and ordered three points P1,P2,P3,
whose coefficients and coordinates are pinned in source-data.json.
The source equation is y^2+a3*y=x^3+a2*x^2+a4*x+a6, a1=0, with

    a2=(57-12rho+5rho^2-2rho^3)/6,
    a3=3-3rho,
    a4=(3114-1299rho+110rho^2+31rho^3)/6,
    a6=(5445+16341rho-10861rho^2+2509rho^3)/6.

Let K=F_v at its unique place above11, k=F11[r]/(h(r)), rho_bar=r.
C102 establishes that K/Q11 is unramified degree4, the source has
good reduction, G=Ebar(k) has14624 points, and J=<p1,p2,p3> has7312
points, where pi=red(Pi). It also proves

    M=E2(F), H0=Z*P1+Z*P2+Z*P3,
    B=E2(K), B1=ker(red:B->G), L=closure(M)=closure(H0),
    red(M)=J.

C91 supplies the integer independence of Pi. None of these statements
assumes H0=M, an integral Mordell-Weil basis or local logarithm rank.
Define Lambda=ker(Z^3->J), with ei sent to pi. We determine the full
lattice and the exact finite set D={j inJ: fbar(j) inP^1(F11)}.
The new universal consequence is the finite family of local regions
in sections4–5 containing every global point with rational original-X,
and the closure of that filtered global set. These are necessary
conditions, not a census or a statement that every region lifts globally.
Arbitrary denominators and every integer sign are included.

##### 2. The correct integral map, including all exceptional points

The original-X function from C90 is

    f(P)=kappa/(t*x_source(P)+R2) for a finite nonpole point,
    f(O)=0,
    lambda=-35,
    q(X)=X^3+q2*X^2+q1*X+q0=h(X)/(X-rho),
    q2=rho-4, q1=rho^2-4rho+6, q0=rho^3-4rho^2+6rho=-9/rho,
    kappa=lambda*q0=315/rho,
    u=(-rho^3+rho^2+9rho-9)/6,
    t=u^2=-rho^3+4rho^2-5rho+6,
    R2=-4rho^3+25rho^2-64rho+84.

All constants are integral in O_K, since their denominators are units.
The irreducible degree4 residue polynomial has nonzero constant term,
so r!=0. Thus kappa and lambda are units. The reduced numerator of u
is a nonzero polynomial of degree<4, so it cannot vanish at r; u and
t=u^2 are units too. The certificate checks their actual residue vectors.

C90's intermediate curve and pointed change of coordinates are

    W: V^2=U^3+A*U^2+B*U+C,
    A=lambda*q1, B=lambda^2*q0*q2, C=lambda*kappa^2,
    U=t*x_source+R2, V=u^3*(y_source+a3/2).

This is an invertible integral projective linear change: its determinant
t*u^3 is a unit and its inverse is integral. The exact characteristic-zero
coefficient identities in C90 hold over O_K, because the coefficients
belong to that ring. It fixes O and gives a smooth good integral model W.
This uses exact identities, not agreement at a sample of field points.

For completeness, glue the two quartic charts over O_K:

    Y^2=lambda*X*q(X),
    zeta^2=lambda*(1+q2*tau+q1*tau^2+q0*tau^3),
    tau=1/X, zeta=Y/X^2 on the overlap.

Each projects to the respective affine chart of P^1 by X or tau.
Each coordinate algebra is monic quadratic in its ordinate, hence free
of rank2 over the target affine coordinate ring. Their glued map is
finite flat of degree2. The second chart is isomorphic to W's full
affine chart by (U,V)=(kappa*tau,kappa*zeta). This includes tau=0,
zeta=+/-sqrt(lambda), which are both geometric poles of f.

The only remaining geometric point of the quartic is (X,Y)=(0,0).
Write A0(X)=lambda*q(X); A0(0)=kappa is a unit. On A0(X) invertible,
the map to W is the regular formula

    [U:V:Z]=[Y/A0(X):1:X*Y/(kappa*A0(X))].

On W near O put s=U/V, w=Z/V and d=1-A*s^2-B*s*w-C*w^2.
Then w*d=s^3, d(O)=1, and the regular inverse is

    X=kappa*s^2/d, Y=kappa*s/d.

These formulas agree with (U,V)=(kappa/X,kappa*Y/X^2) on the
overlap and compose to identity. The opens X invertible and A0(X)
invertible cover the finite quartic chart: A0(X)=kappa+X*(...).
On the projective cubic, Z invertible and this O-neighborhood cover
because O is its only geometric point with Z=0. These are integral
isomorphisms, covering both fibers and every projective point; no
generic birational extension is silently assumed. In particular the
quartic cover induces a genuine morphism from the good source model
to P^1 over O_K, with the indicated original-X function.

Every K-point of the projective source has primitive integral projective
coordinates. Applying this integral morphism and then reduction agrees
with first reducing the point and applying the reduced morphism. Thus
specialization of f is valid even for nonintegral affine coordinates.
On the residue curve its values are exactly

    fbar(O)=[0:1],
    fbar(x,y)=[kappa_bar:t_bar*x+R2_bar] for affine points.       (1)

The pair in(1) never vanishes because kappa is a unit. A zero second
coordinate means infinity [1:0], not an undefined value or an omitted
point. The naive homogeneous formula [kappa*Z:t*x+R2*Z] at O would
be [0:0]; the explicit origin chart above resolves that point.

Here lambda_bar=9, with square roots+/-3. The two residue poles have

    x=-R2_bar/t_bar,
    y=-a3_bar/2 +/-3*kappa_bar/u_bar^3.                         (2)

They are distinct negatives in G. Their membership in J is a finite
fact computed by the certificate; either both belong or neither does.
The derivative2*(+/-3) is a unit, so Hensel lifts both roots to K,
and both geometric poles really exist on E2(K). C90's absence of
F-rational poles does not remove these local points or their disks.

A concrete falsifier to blanket local integrality is obtained for
EVERY m>=1 by setting tau=11^m in the second quartic chart. Its RHS
is9 modulo11. Both zeta roots Hensel-lift in O_K, giving local points
with finite rational f=11^(-m). These are not asserted global or in L.
They explain why infinity must remain in the projective filtering test.

##### 3. Complete integer kernel and exact representatives

The finite certificate supplies an upper triangular COLUMN matrix

    K_Lambda = [[a,b,d0],[0,c,e],[0,0,f0]],
    a,c,f0>0, 0<=b,d0<a, 0<=e<c,

with all three column combinations of(p1,p2,p3) equal to O and
det(K_Lambda)=a*c*f0=7312. Thus Lambda0=K_Lambda*Z^3 lies in
Lambda. The first isomorphism theorem and C102 give
[Z^3:Lambda]=|J|=7312; the triangular determinant gives
[Z^3:Lambda0]=7312. Multiplicativity of these finite indices forces
[Lambda:Lambda0]=1, proving equality. Neither relations alone nor
the determinant alone would suffice.

For any integer triple first subtract a multiple of the third column
to reduce its third coordinate into[0,f0), then a multiple of the
second column to reduce the second into[0,c), then the first column
to reduce the first into[0,a). Euclidean division applies also to
negative integers. Consequently the box

    R={(m,n,s):0<=m<a,0<=n<c,0<=s<f0}

maps onto Z^3/Lambda and hence J. It has exactly7312 elements, so
the map is bijective. The independent checker additionally computes
every image with its own finite group arithmetic and compares the
complete set with the accepted J; this checks the literal column/row
conventions and the actual coefficient representatives.

For a column lambda_i define the GLOBAL point Qi=sum_j(lambda_i)_j Pj.
For each j inJ define R_j=m*P1+n*P2+s*P3 using its unique box triple.
These are exact definitions of global points, without expanding their
potentially huge rational coordinates. Their reductions are checked.
The full kernel gives

    H1=H0 intersect B1=Z*Q1+Z*Q2+Z*Q3.                        (3)

All integer combinations and signs in(3) are covered by the lattice
proof. No finite search for large global points or a full basis of M
is used.

##### 4. Projective residue rationality and complete finite filter

A projective value[A:B] inP^1(k) lies inP^1(F11) exactly when

    A^11*B = A*B^11.                                         (4)

If B!=0 this is (A/B)^11=A/B, whose roots in k are precisely the
eleven prime-field elements; if B=0 the value is infinity and satisfies
(4). Zero is included. We use(1) and(4) to compute D for the FULL box,
keeping distinct points with the same f-value as distinct entries.

An alternative complete discovery used by the producer can enumerate
the twelve TARGET fibers P^1(F11). For a finite target alpha, the
quartic equation is Y^2=lambda*alpha*q(alpha). At alpha=0 the sole
geometric point is O. For nonzero alpha, every square root Y gives
the source point by

    U=kappa/alpha, V=kappa*Y/alpha^2,
    x=(U-R2)/t, y=V/u^3-a3/2.

The infinity fiber consists of the two points(2). Exact square-root
enumeration, including empty and zero-root fibers, gives ALL points
over these target values, by the degree2 integral cover. Intersecting
with the exact J gives the same D as evaluating every box point.
This is finite arithmetic over k and is checked independently.

Let S={P inM:f(P) inQ}. Its values are finite by C90 but can have
arbitrary11-adic valuation a priori. Their reductions inP^1(k) belong
toP^1(F11), including infinity when the valuation is negative. Since
red(M)=J and f specializes on every point, red(S) is contained inD.
Therefore S is contained in

    L intersect red^(-1)(D).                                  (5)

This set is a finite union of closed residue cosets intersected with
the closed set L. It is closed and thus contains closure(S) as well.
It does not assert that every point in(5) has f inQ11, let alone inQ,
or that every retained residue class contains a global point of S.

The accepted C90 extra point P* with f(P*)=35/9 and its CORRECT
generalized negative have residue value10 inF11, and both reductions
belong toJ by C102. Their source x reduces to1+4r+10r^2+3r^3,
which is not inF11. Thus a source-x rationality filter would lose
genuine global solutions of this particular function condition.
The literal printed minus ordinate is not a point and is never used.

##### 5. Exact kernel closure and surjective Z11 parameters

Because B1 is open and closed, density of H0 inL gives

    L intersect B1=closure(H0 intersect B1)=closure(H1).        (6)

Indeed each point inL intersect B1 can be approximated by H0 inside
any sufficiently small neighborhood lying inB1. The opposite inclusion
uses closedness of L and B1. For each representative R_j inH0,
translation gives the exact identity

    L intersect(R_j+B1)=R_j+closure(H1).                       (7)

C102's filtration has B_n/B_(n+1)=(k,+), exponent11, hence
[11]B_n is contained inB_(n+1). Iteration gives
[11^r]B1 subset B_(r+1). For Q inB1, integers congruent modulo11^r
therefore have multiples of Q differing by an element ofB_(r+1).
Integer multiplication extends uniquely and continuously to Z11:
approximate an11-adic integer by integers and take the limit in the
compact complete group B1. The neighborhood basis and zero intersection
make the limit independent of the approximations; continuity of addition
preserves additivity. Apply this only to the Qi inB1, not directly to
Pi with possibly nonzero finite residue components.

The continuous map

    Psi:Z11^3->B1, (z1,z2,z3)->z1*Q1+z2*Q2+z3*Q3

has compact, hence closed, image. It contains the integer image H1,
and every value is a limit of integer images. Thus image(Psi) is
exactly closure(H1), and(5)–(7) identify the finite union

    L intersect red^(-1)(D)
      = disjoint union over j inD of (R_j+image(Psi)).         (8)

This proves surjectivity onto the indicated subgroup, not injectivity,
dimension3, p-adic logarithm independence or an analytic zero count.
All constructions transport through Q[T]/(h)->Q(rho), so no chosen
complex embedding restricts any conclusion.

##### 6. Numerical result and evidence boundary

The three kernel columns and their exact global lifts are

    K = [[914,110,887],[0,8,4],[0,0,1]], det K=7312,
    Q1=914P1, Q2=110P1+8P2, Q3=887P1+4P2+P3.

The complete box is 0<=m<914, 0<=n<8, s=0. Its row index is
8m+n and its global representative is R=mP1+nP2. The exact D has
15 elements. In ascending box order they are:

| Index | (m,n,s) | Projective original-X residue |
|---:|---|---|
| 0 | (0, 0, 0) | 0 |
| 340 | (42, 4, 0) | 5 |
| 548 | (68, 4, 0) | 5 |
| 944 | (118, 0, 0) | 1 |
| 1622 | (202, 6, 0) | 3 |
| 2022 | (252, 6, 0) | infinity |
| 2198 | (274, 6, 0) | 10 |
| 3024 | (378, 0, 0) | 7 |
| 3602 | (450, 2, 0) | 9 |
| 4288 | (536, 0, 0) | 7 |
| 4598 | (574, 6, 0) | 9 |
| 6002 | (750, 2, 0) | 10 |
| 6178 | (772, 2, 0) | infinity |
| 6368 | (796, 0, 0) | 1 |
| 6578 | (822, 2, 0) | 3 |

There is one point over0, two over each of1,3,5,7,9,10,infinity,
and none over2,4,6,8. Every one of these full-G target-fiber points
belongs to J. In particular D is negation-stable and has odd size15.
The two pole residue coordinates are

    x=[9,2,1,10],
    y_plus=[7,5,3,7] at index2022=(252,6,0),
    y_minus=[1,9,8,4] at index6178=(772,2,0).

Vectors denote ascending powers of r modulo11. All required units
are explicitly nonzero:

    lambda=[9,0,0,0], u=[4,7,2,9], t=[6,6,4,10],
    q0=[0,6,7,1], kappa=[0,10,8,9].

The source discriminant is[5,5,0,8], also nonzero. The accepted
known plus point and its genuine inverse occupy indices6002 and2198,
respectively, with original-X residue10. The literal source minus
ordinate fails curve membership. At index1356, R=169P1+4P2 has
source-x residue6 but original-X residue[1,8,1,0], illustrating a
genuine false positive for filtering by the wrong coordinate.

The canonical certificate records every box point and value, all12
projective target fibers, all relations, pole memberships and controls.
The independent checker reconstructs the complete box using stdlib
field/group arithmetic; the producer uses PARI. Their accepted T128
helper modules are separate, pinned and do not import one another.
Both use the same accepted C102 input as a mathematical dependency,
not independent evidence for re-proving C102 itself. The full universal
argument here remains one reviewed working argument at E1; an independent
finite recomputation does not turn it into an E3 proof.

Canonical execution and final semantic-review status are recorded in
verification.md. No logarithm rank, injectivity of Psi, analytic zero
bound, full Mordell-Weil basis, global census, H or Beal conclusion is
asserted. The next missing premise is to solve the rational-original-X
condition inside these15 local regions, retaining the reciprocal chart
on both pole regions and proving any claimed all-depth zero bound.

[§130](#s130) treats the local lifts. The joint conic condition and the
common order-121 coefficient sieve in [§§131–133](#s131) resolve the
needed joint rational-point restriction.

### Sources

#### T129 sources and exact dependency use

2026-09-18. C90/E1 supplies the exact source model, points, original-X
function and complete pointed quartic/cubic charts. See its full
proof-and-certificate.md, especially sections2–4 and the genuine extra
point insection5. Literal source-data.json is computational input with
SHA25612a4765896e9242d9651138baf5bbfef28c4401457065b72db98c2627b552ef0.
No source-author full-basis or Chabauty assertion is imported.

C91/E1 supplies integer independence of the ordered three points.
C102/E1 supplies the unique unramified degree4 completion above11,
good reduction, exact full G and actual J, and equality of full local
closures. The closed C102 certificate is pinned input; its earlier
auxiliary saturation or global rank computation is not rerun. Exact
accepted dependency-index paths/hashes are in input-data.json.

T123's E4 residue-region proof is methodological provenance only. Its
integral two-chart construction and elementary closure argument are
restated and checked here for E2, lambda=-35 andp11. Its numerical
lattice, candidate count and local integrality result do not transfer.
Here the full local curve has two actual poles, whose membership inJ
must be computed separately.

The local filtration and compactness used through C102 come from
J.S. Milne, Elliptic Curves, second edition, World Scientific2021,
TheoremII.4.1 pp62–64 and RemarkII.4.3 p65 (one-based PDFpp67–70).
Primary author source: https://www.jmilne.org/math/Books/EC2.pdf .
Live author source and full relevant text were checked2026-09-18 in
the immediately preceding C102 cycle. The pinned PDF remains
artifacts/m2/t118-elliptic-independence-v1/references/Milne-Elliptic-Curves-2ed-2021.pdf,
SHA256646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee.
Complete discrete valuation field, finite residue field, residue
characteristic>3 and a good integral model meet the source hypotheses.
No torsion-injection theorem or unverified logarithm-rank statement is
substituted for the needed filtration. The scalar-extension/compact-image
argument inproof.md is explicit, as are the all-integer lattice proof
and integral cover geometry. They are not inferred from finite testing.

No literature-wide open/settled claim or new theorem attribution is
made. This is one fully reviewed working E1 argument supported by an
independent finite checker, not a second entire proof or E3/E4/E5.

<a id="s130"></a>

## 130. E2 local lifts

Statements and finite conclusions

**C104.** For every root rho of h=T^4-4T^3+6T^2+9, on exact C90 E2 at the unique11-place with C103 regions Rj+Psi(Z11^3), the certificate gives complete first/second parameter digits necessary and sufficient for projective original-X rationality modulo121/1331 in the prescribed integral chart. Its empty complete lift sets exclude the corresponding full parameter balls; each nonsingular3x3 tangent matrix yields exactly one local point with projective-Q11 original-X in that region. At the origin, absence of a common zero of the three certified leading quadratics on all133 projective directions implies that O is the unique such point in that region.

### Proof

#### T130 — exact E2 local lifting and all-depth interpretation

2026-09-18. C104 working argument, target E1. E2 is the curve name.
Section8 records the numerical specialization; acceptance is bound to the
canonical certificate, independent checker and final semantic review.

##### 1. Domain, coefficient ring and integral target charts

For EVERY root rho of h(T)=T^4-4T^3+6T^2+9, let F=Q(rho) and
K=F_v at the unique place above11. C102 establishes the unramified
degree4 completion, good source reduction and equality of full local
closures; C103 supplies the exact15 residue regions and parameterization.
Write O=O_K=Z11[rho]. In particular O has the FREE Z11 basis
1,rho,rho²,rho³: the order index is prime to11 and the reduced h is
irreducible and separable. Use the ACTUAL polynomial h to form

    A_N=O/11^N O=(Z/11^N)[T]/(h), N=1,2,3.

Replacing its coefficients by their mod11 representatives at higher
precision changes the ring and is not permitted. The projection
pi:O->Z11³ retains the three nonconstant coefficients; an element of O
belongs to Z11 if and only if pi vanishes. In A_N, pi=0 is precisely
a scalar congruence, not an assertion of equality in O. The residue
Frobenius criterion must not be extrapolated: the scalar12 fails
12^11=12 modulo121, although12 certainly belongs to Z11.

Use the exact C90 source curve and points. The integral pointed change

    U=t*x_source+R2, V=u³*(y_source+a3/2)

identifies it with

    W: V²=F(U)=U³+A*U²+B*U+C,
    A=lambda*q1, B=lambda²*q0*q2, C=lambda*kappa²,
    lambda=-35, kappa=lambda*q0=315/rho,
    q(X)=X³+q2*X²+q1*X+q0=h(X)/(X-rho).

All constants, unit changes, O and both pole charts are fixed by C90/C103.
The original-X function is f=kappa/U, with f(O)=0. Coordinates below
are on W; all source-point input coordinates retain their original
Weierstrass convention until the stated change is applied.

Let H0=<P1,P2,P3>, L=closure(E2(F))=closure(H0) in E2(K),
B1=ker(red), and put

    Q1=914P1, Q2=110P1+8P2, Q3=887P1+4P2+P3,
    Psi:Z11³->B1, z->sum z_i Q_i.

C103 proves image(Psi)=L intersect B1 and the exact disjoint15-region
union R_j+image(Psi) containing all globally rational-f points and
all local points of L whose f is projectively Q11-valued. The latter
also follows directly from C103's red(L)=J and specialization. Use its
actual representatives R_j=mP1+nP2 and indices; do not assume H0=E2(F).
The region sets are disjoint by reduction. Parameter images within one
region need not be injective; finite data classify PARAMETERS.

For the12 nonorigin regions whose f residue is finite and nonzero,
U_R is a unit. Every point of their full residue disk has integral U,V
and unit U, so g=f=kappa/U is integral throughout that disk.
For the two pole regions2022 and6178, every point still has integral
U,V, and kappa is a unit. Use g=tau=U/kappa on the whole disk.
There tau reduces to0. In either chart,

    f(P) inP¹(Q11) if and only if g(P) inZ11.                 (1)

For the pole chart, tau=0 means actual projective infinity and is
allowed locally. Nonzero scalar tau gives finite1/tau, possibly of
negative valuation. Tau=0 modulo a finite power of11 must survive;
it does not assert that tau is exactly zero or that the actual local
pole lies in L. No representative is moved to an unproved point of L.
At the origin region g=f is integral too but is ramified; treat it
separately. C90 excludes exact GLOBAL poles, not these local disks.

##### 2. Integral formal law and uniform leading terms

Use s=U/V near O, w=Z/V in projective W coordinates. Then

    w=s³+A*s²*w+B*s*w²+C*w³.

Recursion gives w in s³ O[[s]]. With d=1-A*s²-B*s*w-C*w²,
w*d=s³ and d in1+s²O[[s]]. Thus

    f(s)=kappa*s²/d=kappa*s²+s⁴O[[s]].                       (2)

The formal law F_form(s,t) over O describes B1 with s in11O.
Milne II.2.6-2.7 and II.4.3/Aside4.4 apply: K is a complete discrete
valuation field, the source/W model is integral with unit discriminant
and therefore minimal, and residue characteristic11 is greater than3.
The convention is s=U/V, not -U/V. Inversion on W sends V to -V,
so F_form(-s,-t)=-F_form(s,t). Since2 is a unit, all even total-degree
terms vanish. Consequently

    F_form(s,t)=s+t+terms of degree>=3 over O,
    [11]_form(s)=11s+s³O[[s]].                               (3)

These convergent integral series include cases where a parameter is zero
or has deeper valuation. Put qi=s(Qi) in11O and ell_i=qi/11 mod11O.
For integer coefficient triples, (3), addition and inversion give

    s(Psi(z))=sum z_i qi modulo1331O.                        (4)

C103 continuity and density of integer triples extend (4) to EVERY
z inZ11³; a congruence class modulo1331 is closed. There is no inference
from a finite sample. Similarly, for EVERY e>=0 and y inZ11³,

    s(Psi(11^e y))/11^(e+1)
       = sum ell_i*y_i modulo11O.                           (5)

Start with the leading congruence from (4). If s is divisible by11^(e+1),
then the nonlinear part of [11]_form(s) has valuation at least3(e+1),
which is at least e+3. This proves the induction preserving the next
leading digit and the asserted divisibility. Equation(5) is uniform
in depth, including y whose leading linear combination vanishes.

In particular changing z by11^(N-1)w changes the group point by an
element with s in11^N O. Translation in the good integral group and
the integral target chart preserve congruence modulo11^N. Parameters
modulo11^(N-1) therefore give complete chart residue coverage at N=2,3,
without logarithm rank or an injectivity assumption.

##### 3. Translated chart coefficients

For a nonorigin representative R=(U_R,V_R), integral translation in
the good model and its target chart gives g_R(s) inO[[s]]. Its first
terms follow from the chord formula and the formal expansions
U(s)=s^(-2)-A+O(s²), V(s)=s^(-3)-A*s^(-1)+O(s):

    U(R+Q(s))=U_R-2V_R*s+Fprime(U_R)*s²+O(s³),
    V(R+Q(s))=V_R-Fprime(U_R)*s
                       +V_R*Fsecond(U_R)*s²+O(s³).          (6)

For example the chord slope is s^(-1)+U_R*s-V_R*s²+O(s³),
which fixes the sign of the first U derivative. Its invariant vector
field is delta=-2V*partial_U-Fprime(U)*partial_V. Since (3) has no
quadratic term, the second coefficients are delta²/2: delta²(U)/2
=Fprime(U), delta²(V)/2=V*Fsecond(U). These are polynomial identities,
with2 a unit; no division by V or assumption that V is a unit occurs.
The cleared chart denominators have unit constant terms, so all omitted
coefficients are integral. Equivalently (6) follows by expanding one
further term in the same chord formula. Thus

    g_R(s)=g0+D_R*s+E_R*s²+s³O[[s]],                         (7)

where in the finite chart

    g0=kappa/U_R,
    D_R=2*kappa*V_R/U_R²,
    E_R=kappa*(4V_R²/U_R³-Fprime(U_R)/U_R²),                  (8)

and in the pole chart

    g0=U_R/kappa,
    D_R=-2V_R/kappa,
    E_R=Fprime(U_R)/kappa.                                  (9)

All divisions in (8) and (9) are by units. The same formula at an
arbitrary P in the residue disk has D(P)=D_R modulo11, since its
coordinate reductions agree. Combining (4) and (7), for ALL parameters

    g(R+Psi(z))=g0+D_R*Lz+E_R*Lz² modulo1331O,    Lz=sum z_i qi.                                           (10)

Only qi,g0 modulo1331, D_R modulo121 and E_R modulo11 are needed.
The certificate computes these through actual point multiplication;
it does not infer lifted coordinates from their residue labels.

##### 4. Complete first and second parameter digits

Every selected chart value reduces to a scalar, so pi(g0) is divisible
by11. Define over F11

    b_R=pi(g0)/11 mod11,
    M_R columns=pi(D_R*ell_i), i=1,2,3.                      (11)

For EVERY z inZ11³, let a=z mod11. Equation(10) implies

    pi(g(R+Psi(z)))=0 mod121 iff b_R+M_R*a=0.                (12)

Enumerating all1331 a or certifying the full affine solution fiber
therefore gives the COMPLETE first-digit condition. Empty fibers exclude
the entire region from projective-Q11 rationality. Matrix ranks alone
are not enough; the offset b_R and augmented system matter.

For every first survivor a represented by digits0,...,10, compute

    La=sum a_i qi,
    c_R(a)=pi(g0+D_R*La+E_R*La²)/121 mod11.                  (13)

Check divisibility before division; (12) supplies it mathematically.
Write the next digit z=a+11b mod121. Expanding (10), the quadratic
cross term has valuation at least3 and disappears modulo1331. Hence

    pi(g(R+Psi(z)))=0 mod1331
       iff c_R(a)+M_R*b=0 mod11.                            (14)

The SAME matrix appears at the second stage. The certificate records
every first survivor, its exact c_R(a), and the complete fiber of
(14). A common exhaustive matrix-image table for all1331 b can certify
these fibers compactly; no omitted child is justified by cardinalities
alone. A missing child fiber excludes the whole parameter ball
z=a+11Z11³, including every higher digit. The union over all surviving
parents and complete child fibers is the exact condition at this
precision. Surviving balls are not automatically actual rational-f
points, distinct group points, or global points.

##### 5. Uniform nonsingular lifting gives one LOCAL point

For any nonorigin region define the globally integral continuous map

    H_R(z)=pi(g(R+Psi(z)))/11 inZ11³.

Let n>=0, z,w inZ11³ and T=Psi(11^n w). By (5), its formal parameter
is11^(n+1)*sum ell_i*w_i modulo11^(n+2). At P=R+Psi(z), (7) and
D(P)=D_R mod11 give

    H_R(z+11^n w)-H_R(z)
       =11^n M_R*w modulo11^(n+1).                          (15)

The quadratic error has valuation at least2n+2 before division by11,
which is enough. This holds uniformly at every depth, independent of
the chosen z and its representative in the finite coefficient ring.

If det(M_R) !=0 inF11, (12) has exactly one first digit a. Suppose a_n
modulo11^n has H_R(a_n)=0 modulo11^n, n>=1. Equation(15) gives a
unique digit w inF11³ for which a_(n+1)=a_n+11^n w satisfies the next
congruence. The compatible sequence is Cauchy inZ11³; by continuity
its limit z* has H_R(z*)=0. For uniqueness, any two zero parameters
share the first digit. If unequal, take the least valuation n of their
difference and apply (15); invertibility of M_R contradicts its first
nonzero digit. Thus z* is unique.

C103 surjectivity onto the region now implies EXACTLY ONE point of
E2(K) in R+image(Psi) with f inP¹(Q11). This is a statement about the
VALUE of f; the elliptic curve is defined over K, and the point is not
asserted to be a Q11-point or a global F-point. No injectivity premise
for Psi entered. Any genuine global rational-f point already known to
be in this region must equal that unique local point. Conversely, an
unidentified unique local point is not promoted to global existence.
A nonsingular matrix must have exactly one first digit and one second
digit; any finite certificate claiming its elimination is false.
Singular surviving matrices get no uniqueness conclusion from this test.

##### 6. Ramified origin and the complete projective quadratic test

At R=O, every parameter passes modulo121 by (2). Modulo1331 the exact
condition depends only on a=z mod11:

    H_origin(a)=pi(kappa*(sum ell_i*a_i)²)=0 inF11³.          (16)

If (16) holds, all1331 second digits pass at this precision, since
changing z by11b changes its squared formal parameter only at valuation
at least3. The origin certificate records the homogeneous quadratic
coefficients, all133 normalized directions inP²(F11), and the complete
set of surviving directions. The zero first digit always passes.
The normalized list is (1,a,b) for all a,b inF11, (0,1,b) for all b,
and (0,0,1); it contains121+11+1=133 representatives. Homogeneity
relates it to every nonzero first-digit triple, not only sampled inputs.

Combining (2) and (5), for EVERY e>=0 and y inZ11³,

    f(Psi(11^e y))/11^(2e+2)
       =kappa*(sum ell_i*y_i)² modulo11O.                   (17)

The s⁴ tail and higher errors vanish at the required depth uniformly.
If the133-direction test has no common zero, any nonzero parameter z
can be written11^e y with primitive y. Scalar f would force the right
side of (17) to have zero pi, contradicting the corresponding projective
direction. Since Psi(0)=O and f(O)=0, O is the unique projective-Q11-f
point in the origin region. The argument also rules out a hidden
nonzero kernel parameter in this case, without assuming injectivity.
If any direction survives, (17) supplies only a necessary condition;
no additional local/global point or logarithmic dependence follows.

##### 7. Actual positive controls, exact arithmetic and scope

C90's genuine plus point P* has f=35/9; use the true generalized
negative, not the erroneous literal printed minus ordinate. C103 fixes
their respective regions6002 and2198. Both are actual global points and
belong to L by C102. Their difference from the prescribed R therefore
belongs to image(Psi). Compute their actual higher-precision coordinates
and s(P*-R) modulo1331, and verify that some parameter residue solves
sum z_i qi=s(P*-R) mod1331. This is a congruence check and does not
presume an integral H0 representation of P*. The first/second chart
conditions must include these witnessed parameters and the actual value
35/9 modulo1331. O separately gives the origin positive control.

PARI guarded p-adic coefficient arithmetic produces the finite data;
separate stdlib modular-ring/Jacobian arithmetic checks them. Every
reported residue needs sufficient absolute precision and every modular
division requires a unit. A nonprimitive projective output or an
uncertified p-adic zero is a computation failure, not a point exclusion.
Actual h, formal signs, both chart types, complete fibers, matrix ranks,
origin directions and genuine positive/negative controls are covered.

The numerical classifications, canonical execution and final independent
review are recorded in verification.md. This is one reviewed universal
working argument with an independent finite certificate, targetE1.
It is not a second full universal proof or evidenceE3/E4/E5. There is
no global height bound, full Mordell-Weil basis, logarithmic-rank
assumption, global original-X census, H or Beal conclusion.

##### 8. Numerical specialization and exact local census

The three leading formal coefficient vectors in the ordered basis
(1,rho,rho²,rho³) are

    ell_1=(10,2,1,7), ell_2=(4,10,4,7), ell_3=(10,5,3,1).

The following table lists det(M_R) modulo11 and the unique parameter
residue z=a+11b modulo121. The certificate also records every matrix,
offset, parent and complete child fiber; the table alone is not their
verification. Every nonorigin matrix has rank3.

| Region index | Chart | det(M) mod11 | z mod121 |
|---|---|---|---|
| 340 | f | 10 | (86, 120, 75) |
| 548 | f | 1 | (35, 0, 46) |
| 944 | f | 6 | (73, 37, 12) |
| 1622 | f | 9 | (59, 60, 19) |
| 2022 | tau | 2 | (41, 49, 56) |
| 2198 | f | 7 | (119, 119, 2) |
| 3024 | f | 6 | (64, 56, 69) |
| 3602 | f | 6 | (48, 45, 75) |
| 4288 | f | 5 | (56, 65, 52) |
| 4598 | f | 5 | (72, 75, 46) |
| 6002 | f | 4 | (1, 1, 119) |
| 6178 | tau | 9 | (79, 71, 65) |
| 6368 | f | 5 | (47, 84, 109) |
| 6578 | f | 2 | (61, 60, 102) |

In monomial order (a1²,a1*a2,a1*a3,a2²,a2*a3,a3²), the three
nonconstant coefficients of the origin quadratic have rows

    (6,10,3,10,4,3),
    (6,9,5,0,3,4),
    (8,3,7,8,4,6).

All133 normalized projective directions give a nonzero triple. The
complete first-digit set at the origin modulo1331 is therefore {0};
all1331 second-digit triples pass for that first digit. Section6,
not this finite survival count alone, excludes every nonzero parameter
at arbitrary greater depth.

Applying sections5 and6 gives the exact equality of cardinalities

    #{P in L : f(P) in P¹(Q11)} = 15.

There is one point in each of the disjoint C103 residue regions. In
the origin region it is O. In regions6002 and2198 it is respectively
the genuine C90 plus point and its true generalized negative, since
their global value is35/9 and they lie in those regions. Their checked
parameter residues are (1,1,119) and (119,119,2); their actual formal
differences from R have coefficients (55,506,1078,495) and
(154,693,924,440) modulo1331. Both chart values reduce to
(1187,0,0,0)=35/9 modulo1331.

The remaining12 points exist and are unique LOCALLY by the all-depth
digit argument. They are not identified as global F-points. In
particular these12 disks cannot be eliminated by requiring further
11-adic digits of the same scalar-f condition: each already contains
an actual local zero. Both reciprocal-chart zeros remain included,
whether their limiting tau is zero or nonzero.

Every global F-point with f inP¹(Q) injects into this15-point local
set. This supplies an upper bound15 and identifies three of its
possible global members; it does not settle global membership of the
other12, prove H, or settle the Beal conjecture. All conclusions hold
for every root rho with the transported C90/C103 data and cover signed
parameters, arbitrary valuations, zero and both pole regions.

### Sources

#### T130 sources, exact dependencies and trust scope

2026-09-18. The new statement is C104/E1, with direct accepted
mathematical dependencies C90, C102 and C103. Their exact index paths
and digests are in input-data.json. C90 supplies the actual source
model, ordered points, integral model change and original-X map;
C102 supplies the unique unramified degree4 completion above11,
good reduction and full local closure; C103 supplies the exact lattice,
15 residue regions and continuous surjective parameterization. Their
existing dependencies remain mathematical inputs, not re-proved results.

The order calculation already accepted through C102 shows that
Z11[rho]=O_K, free in the four coefficient basis. The actual h must
be used modulo121/1331; its mod11 representative is only sufficient
for the residue field. No full global basis or logarithm rank is imported.
C103's certificate and C90's literal source data are the computational
inputs. Existing packages and verdicts remain unchanged.

T124's proof and independent modular checker are methodological and
implementation provenance on the OTHER E4 curve. T130 restates and
reviews the formal argument for p11, rank3 and both pole charts.
Its formulas, group-law sign, lifting completeness and all-depth digit
induction are explicit in proof.md. T124 numerical data, rank2
exclusions and lack of poles are not truth inputs to C104.

Primary reference: J.S. Milne, Elliptic Curves, second edition,
World Scientific2021. DefinitionII.2.6 and constructionII.2.7,
printed pp53–54 (one-based PDFpp58–59), and RemarkII.4.3/Aside4.4,
printedp65 (PDFp70). These supply the integral formal law and the
identification using parameter X/Y over a complete discrete valuation
ring. Exact primary URL: https://www.jmilne.org/math/Books/EC2.pdf .
Root opened the live author PDF2026-09-18 and read the full relevant
pages in the unchanged pinned copy:
artifacts/m2/t118-elliptic-independence-v1/references/Milne-Elliptic-Curves-2ed-2021.pdf,
SHA256646c0c4f193cdaa35f32c7d60fbd46a75e2f5187db4301810e8613726e3ebbee.
The complete-DVR, p>3, integral minimal model hypotheses are met:
the discriminant is a unit, so its valuation zero is already minimal.
The source parameter is exactly s=U/V. The new nonsingular lifting
proof is explicit digit induction; no additional unverified Hensel,
logarithm or Chabauty theorem is invoked as a black box.

PARI's installed primary function documentation describes POLMOD
extensions with p-adic coefficients, ellinit/ellmul generic operations,
padicprec for absolute coefficient precision, and lift removing the
outer POLMOD layer. Producer notes identify actual version, representation
and guarded precision. This implementation is checked by independent
exact modular-ring/Jacobian arithmetic and mathematical identities;
CAS agreement or equal precision reruns alone would not prove the claim.
No p-adic residue is accepted after discarding its precision metadata.

This is one fully reviewed working universal argument at E1 plus
independent finite arithmetic. It is not a second complete universal
proof, kernel formalization, E3/E4/E5 result, global point census,
H or Beal resolution. No GRH or unspecified source-author basis claim
enters the argument.

<a id="s131"></a>

## 131. Joint conic eleven

Statements and finite conclusions

**C105.** For every rho root of h=T^4-4T^3+6T^2+9, on exact C90 E2 and C104 full closure L, exactly9 of the15 points with f inP1(Q11) are locally compatible with BOTH original joint square equations, using b^2=1-4tau+6tau^2+9tau^4 and35c^2=4tau-1 at reciprocal infinity. These9 points have exactly5 distinct projective f values. Every rational joint triple beta^2=h(alpha),35gamma^2=alpha(4-alpha) has alpha among these five values; thus at most5 rational alpha values occur, including0 and35/9.

### Proof

#### T131 — joint square compatibility and five possible local values

2026-09-18. C105 working argument, target E1. E2/E4 name curves.

##### 1. Exact domain and accepted inputs

Fix ANY root rho of h(T)=T^4-4T^3+6T^2+9, put F=Q(rho), and let
K=F_v at its unique place above11. Use precisely the C90 source E2,
original-X function f, and L=closure(E2(F)) in E2(K). C104 proves

    S={P in L : f(P) in P¹(Q11)},   #S=15.

C103 labels its disjoint residue regions by fifteen indices, with one
point P_j in S in each region by C104. The residue of f(P_j) and the
actual source residue point are in the accepted C103 certificate.
The source group law has inverse (x,y)->(x,-y-a3), a3=3-3rho,
and f=kappa/(t*x+R2), f(O)=0. These exact identities are C90.
There is no new assumption of a complete global basis or a converse
from elliptic points to the original joint problem.

For a in P¹(Q11), define local joint compatibility as follows. If
a in Z11, require beta,gamma in Q11 satisfying

    beta²=h(a),       35gamma²=a(4-a).                    (1)

If a is finite of negative11-valuation, set tau=1/a in11Z11; for
a=infinity set tau=0. In this second chart require b,c inQ11 with

    b²=1-4tau+6tau²+9tau⁴,       35c²=4tau-1.            (2)

At nonzero finite a these are the same equations after
b=beta*tau²,c=gamma*tau. Conversely beta=b/tau²,gamma=c/tau.
Thus this is an explicit compatible projective definition. At tau0
it does not assert the existence of a FINITE global rational alpha.
Define S_joint as the points P in S whose value is locally compatible.

We prove #S_joint=9 and #f(S_joint)=5, with the full lists below.
For global rational triples beta²=h(alpha),35gamma²=alpha(4-alpha),
C89/C90 give an E2 OR E4 F-point with original-X=alpha. C97 proves
the entire global E4 rational-original-X set is its identity, value0.
These facts will transfer the new local bound to ALL global joint triples.
All five accepted dependency indexes are pinned in input-data.json.

##### 2. Elementary square criterion over Q11

If u in Z11 is a unit and y²=u inQ11, the valuation equality
2v11(y)=0 gives v11(y)=0. Reduction then makes u mod11 a nonzero
square in F11. This necessary condition uses the scalar field Q11.
It is not a square test in K or in its degree4 residue extension.

Conversely suppose u is a unit with a root y1!=0 of y1²=u mod11.
Inductively let yn²=u mod11^n. There is exactly one t mod11 with

    (yn²-u)/11^n + 2yn*t = 0 mod11,

since2yn is a unit. Put y_(n+1)=yn+11^n*t; its square differs from u
by a multiple of11^(n+1), because11^(2n)t² vanishes to that order
for n>=1. These compatible roots converge in the complete ring Z11
to y with y²=u. This proves sufficiency for EVERY such unit, not
just for a finite lift. The same argument works for each nonzero
residue root. No external square-lifting theorem is assumed.

We do not apply this sufficiency statement to zero residues. For
example a=11 has a(4-a)/35=-11/5, of valuation1, so is not a square
inQ11 even though its residue0 is a square. At the origin we will
use the exact point O from C104, not a statement about its whole disk.
Likewise all nonzero F11 scalars become squares in F_(11^4); a test
there would lose the obstruction at6 and7. Enumerating roots in the
ELEVEN-element scalar field fixes the intended condition.

##### 3. Complete residue filter and all-depth sufficiency

The nonzero squares of F11 are {1,3,4,5,9}; zero is also a square.
Since35=2 mod11, the relevant finite table is

| a mod11 | h(a) mod11 | a(4-a)/35 mod11 | C103 indices | Decision |
|---|---|---|---|---|
| 0 | 9 | 0 | 0 | retain the exact O |
| 1 | 1 | 7 | 944,6368 | exclude |
| 3 | 3 | 7 | 1622,6578 | exclude |
| 5 | 9 | 3 | 340,548 | retain |
| 7 | 1 | 6 | 3024,4288 | exclude |
| 9 | 4 | 5 | 3602,4598 | retain |
| 10 | 9 | 3 | 2198,6002 | retain |

The finite certificate also contains targets2,4,6,8, which have empty
C103 fibers; there is no omitted residue class. At1,3,7 the conic
radicand is a unit with nonsquare scalar residue. Section2 excludes
EVERY value in those residue classes, not just its first digit.
At5,9,10 both radicands are units with nonzero square scalar residues.
Section2 supplies BOTH roots for EVERY a in those residue classes.
No compatibility between the choices of beta and gamma is required:
these are independent square equations with the same fixed a.

At the origin region, C104 says that S contains only O, with a=0.
The exact witnesses are beta=±3,gamma=0. It therefore belongs to
S_joint, with no general lifting claim for zero residues.

For either pole region2022 or6178, the actual local value is handled
by tau in11Z11, including tau=0. The two radicands of (2), after
dividing the second by the unit35, have respective residues

    1,       -1/35=5 mod11.

Both are nonzero squares, so section2 proves compatibility throughout
these reciprocal value disks. All finite negative valuations and
actual projective infinity remain included. We neither discard the
regions using the absence of global poles nor assert that their
unique local points are actual poles.

The complete retained and excluded index sets are therefore

    retained = {0,340,548,2022,2198,3602,4598,6002,6178},
    excluded = {944,1622,3024,4288,6368,6578}.

C104 provides one actual point of S per region. The necessity AND
sufficiency above prove #S_joint=9. This is a new restriction for
the joint equations; C104's larger15-point set S is unchanged.

##### 4. Exact negation pairing gives five distinct local values

Negation preserves L and f(-P)=f(P), by the source inverse and
original-X formulas. It therefore preserves S and S_joint. Direct
componentwise reduction of -y-a3 at11, using the accepted C103 points,
gives these four retained nonorigin inverse pairs:

    (340,548), (2022,6178), (2198,6002), (3602,4598).

Every pair contains two DISTINCT residue points. C104 uniqueness in
each region consequently identifies the actual local points in a pair
as negatives of each other. They have equal f. The four pair-values
have projective residues5,infinity,10,9 respectively, all distinct.
O contributes value0, distinct from them. Hence

    #f(S_joint)=5,
    reductions of f(S_joint) = {0,5,9,10,infinity}.       (3)

This uses actual negation and local uniqueness, not a supposition that
equal residue values have equal lifts. It also does not count beta or
gamma signs as additional alpha values.

##### 5. Transfer to the global joint problem and known values

Let (alpha,beta,gamma) be ANY rational triple satisfying the joint
equations. C89 and C90 supply P in E2(F) or E4(F) with f(P)=alpha.
If alpha!=0, C97 rules out the E4 alternative, so P is on E2. Its
image in E2(K) belongs to L and to S, and the rational beta,gamma
embed inQ11 to satisfy the appropriate chart equations. Thus
P in S_joint and alpha in f(S_joint). If alpha=0, choose the E2
identity explicitly; the same inclusion holds. This proves

    {alpha inQ : exists beta,gamma inQ satisfying (1)}
                        is a subset of f(S_joint),
    cardinality of that GLOBAL alpha set is at most5.   (4)

It includes0 via(beta,gamma)=(3,0), and35/9 via

    beta=782/81, gamma=1/9,
    h(35/9)=611524/6561=(782/81)²,
    (35/9)(4-35/9)=35/81=35(1/9)².

Both signs of each nonzero square root also work. C104 identifies the
local pair above35/9 with the genuine C90 plus/true generalized
negative, and the origin with O. Thus at most THREE further global
alpha values remain possible, located at the three other local values
with residues5,9,infinity. None is asserted rational or globally
realized. If the last local value is actual infinity, it simply cannot
be a finite rational alpha; we do not rely on that unresolved case.

The set (3) and inclusion (4) hold for every rho with its transported
accepted data. No real positivity restriction, bound on numerators or
denominators, group-index strengthening, GRH or full global basis is
needed in the new step. C89's inherited hypotheses are unchanged.
There is no inference that the global set has five elements, that the
three unknown values exist globally, or that H has been proved.

##### 6. Exact checks, independence and evidence boundary

The producer constructs a scalar square-root table and uses modular
inversion of35. The independent checker enumerates solutions of the
CLEARED equations and reconstructs every region/negative pair from
accepted source data. Both check exact Fraction witnesses. They share
accepted C103 finite points and C90 model coefficients, not an assertion
of independent reproof of those dependencies. Complete twelve-target
and fifteen-region checks, wrong sign, wrong scalar field, missing zero,
missing poles, incorrect pairing, and the odd-valuation zero-residue
counterexample protect the actual mathematical statement.

The unit-square and pairing/global-transfer arguments above are proved
explicitly and receive independent semantic review. The finite checker
does not supply a second proof of the universal statement. Acceptance
is E1 only, not E3/E4/E5, H or a Beal result. No new external theorem or
current literature-status assertion is used; all non-elementary inputs
are the existing accepted C89,C90,C97,C103,C104 proofs and their sources.

<a id="s132"></a>

## 132. Joint character sieve

Statements and finite conclusions

**C106.** For every root rho of h=T^4-4T^3+6T^2+9 and every global P=R+Psi(z) on C90 E2/F, the C103 formal map Psi is injective and the inverse coefficient class under H0/11^n H0 isomorphism to E2(F)/11^n E2(F) equals r+Kz modulo11^n for every n>=1; complete joint-filtered order11 characters at places(37,7),(71,5),(73,6) impose the certified necessary sieve on all9 C105 joint local regions.

### Proof

#### T132 — global coefficient classes and joint character sieving

2026-09-18. C106 working proof, target E1. E2 below names the curve.
All finite tables referenced below must be checked in the canonical certificate;
they are not assumptions about the omitted points of a finite group.

##### 1. Domain and accepted premises

For every root rho of h(T)=T^4-4T^3+6T^2+9, let F=Q(rho), M=E2(F),
where E2 and its points P1,P2,P3 are precisely C90's source model. Let v be
the unique place of F above11 and K=F_v. C102 gives good reduction,
unramified degree4, and O_K=Z11[rho]. Its accepted rank, torsion and index
arguments give M free of rank3 and H0=<P1,P2,P3> free of rank3 with finite
index I=[M:H0], gcd(I,22)=1. In particular I is not assumed to equal1.

Use C103's integer COLUMN matrix and continuous homomorphism

    Kmat = [[914,110,887],[0,8,4],[0,0,1]], det(Kmat)=7312,
    (Q1,Q2,Q3) = (P1,P2,P3) Kmat,
    Psi:Z11^3 -> B1, z -> sum z_i Qi,
    B1=ker(E2(K) -> E2(F_(11^4))).

C103 proves Kmat Z^3 is the FULL kernel of reduction on H0 in the given
basis. It also proves image(Psi)=L intersect B1 for L=closure(M)=closure(H0).
This is a Z11 action on the formal subgroup only. No Z11 action on Pi or
on all E2(K) is used. In a region j=8m+n, R_j=mP1+nP2 has integer vector
r_j=(m,n,0), with 0<=m<914, 0<=n<8.

On C90's pointed integral model change write

    U=t*x+R2, V=u^3*(y+a3/2), t=u^2,
    u=(-rho^3+rho^2+9rho-9)/6,
    R2=-4rho^3+25rho^2-64rho+84,
    kappa=315/rho,
    W: V^2=U^3+A U^2+B U+C,  f=kappa/U, f(O)=0.

C104 supplies the following identity, for EVERY e>=0 and y in Z11^3,
with s=U/V the formal parameter and ell_i=s(Qi)/11 modulo11:

    s(Psi(11^e y))/11^(e+1) = sum ell_i y_i modulo11 O_K.       (1)

It includes divisibility of the numerator. In the basis1,rho,rho^2,rho^3,

    ell_1=(10,2,1,7), ell_2=(4,10,4,7), ell_3=(10,5,3,1).

C104 also supplies the unique parameters modulo121 of its fourteen
nonorigin scalar-f zeros. C105 supplies the nine joint local points,
the four actual inverse pairs, five distinct local projective f-values,
and the necessary transfer of every rational joint triple to one of those
five values. All these accepted premises and their provenance are pinned.

##### 2. Injectivity at every depth

The linear map ell:F11^3 -> F_(11^4), y -> sum ell_i y_i is injective.
For example C104 gives an invertible 3x3 matrix with columns pi(D_R ell_i)
for any of its fourteen nonorigin regions; its composition with ell is
injective, so ell itself is injective. The finite certificate additionally
checks rank3 directly from the four-by-three displayed matrix: its first
three rows have integer determinant76, equal to10 modulo11.

For z!=0 in Z11^3, set e=min_i v11(z_i), ignoring zero coordinates, and
write z=11^e y with at least one unit coordinate of y. Injectivity of ell
and (1) imply the exact equality

    v11(s(Psi(z)))=e+1.                                      (2)

In particular Psi(z)!=O. Thus Psi has zero kernel and is injective.
Together with C103 surjectivity it parametrizes L intersect B1 uniquely.
This uses the uniform identity at arbitrary e; checking a finite number
of digits would not prove (2) or injectivity.

##### 3. Global coefficients from a local parameter

For every integer n>=1, inclusion induces an isomorphism

    H0/11^n H0 -> M/11^n M.                                  (3)

Indeed multiplication by11^n is an automorphism of the finite quotient
M/H0 of order I prime to11. Given P in M, choose T in M for which
[P]=11^n[T] in M/H0; then P-11^n T is in H0, proving surjectivity.
If h in H0 equals11^n T with T in M, the same automorphism gives [T]=0,
so T is in H0, proving injectivity. Since Pi are a basis of H0, the
inverse of (3) assigns a unique vector in (Z/11^n)^3 to every class of M.

Now take ANY global P in M whose local image is R+Psi(z), where R in H0
has integer coefficient vector r. Since I annihilates M/H0, write

    I P = sum m_i Pi, m in Z^3.

Subtract I R and reduce at v. The result reduces to O since P-R is in B1.
The exact integer kernel from C103 gives a w in Z^3 with

    m-I r=Kmat w.

Consequently Psi(w)=I(P-R)=Psi(Iz). The first equality is an integer
point identity and the last follows from the continuous homomorphism
Psi on its formal domain. Section2 injectivity gives w=Iz. Since I is a
unit of Z11, we obtain the equality of vectors in Z11^3

    I^(-1) m = r+Kmat z.                                    (4)

Under (3), the coefficient vector of IP is m modulo11^n. Multiplication
by I is invertible modulo11^n, so the coefficient vector of P is

    a_n(P) = r+Kmat z modulo11^n, for EVERY n>=1.              (5)

No larger-power saturation premise, numerical logarithm rank, global
basis equality or interpolation in nonformal Pi is required. In particular
C104's first two parameter digits determine a_1(P) and a_2(P) for any
of its local points IF that point is global. Formula (5) makes no assertion
that a local point is global; it gives its necessary class when it is.

##### 4. Genuine auxiliary reduction and the joint projective filter

Use exactly the C102 places with (q,rho modq)=(37,7),(71,5),(73,6).
C102 proves each is a genuine degree-one good-reduction place, with
completion Q_q. Its full source groups G_q have orders33,66,88 and
unit discriminants4,47,20, respectively. These are maps on ALL global
points, including points with nonintegral affine coordinates.

The certificate evaluates the rational coefficients of C90's model change
at all three places and verifies that 2, u, t, kappa are units and source
coefficients are integral. Hence this pointed change is an isomorphism
of good integral Weierstrass models. On W's affine chart the projective
function is [kappa:U]; its coordinates never vanish together, because
kappa is a unit. Near O, C104's formal computation gives

    f(s)=kappa*s^2/d(s), d(s) in 1+s^2 O_q[[s]].               (6)

Thus the morphism extends through O with reduction [0:1]. This also
follows in its algebraic O chart from w=s^3+A s^2 w+B s w^2+C w^3,
and d=1-A s^2-B s w-C w^2, which is a unit at O. Therefore the reduced
map on every point T of G_q is

    fbar(O)=[0:1],  fbar(T)=[kappa:U(T)] if T is affine.       (7)

Points U(T)=0 give [1:0], and must be retained for testing. A global point
reducing to O is handled by (6), not an invalid reduction of two vanishing
homogeneous coordinates. Formula (7) is the reduction of the actual f
at every global point. No affine denominator coprimality is imposed.

For rational alpha,beta,gamma satisfying

    beta^2=h(alpha), 35 gamma^2=alpha(4-alpha),               (8)

choose primitive q-adic integral coordinates [a:b] for alpha, so at least
one of a,b is a unit and alpha=a/b. Here b!=0 because alpha is finite,
but its reduction may be zero. Define B0=beta*b^2 and C0=gamma*b.
Then

    B0^2=a^4-4a^3 b+6a^2 b^2+9b^4,
    35 C0^2=a(4b-a).                                       (9)

The right sides are integral and35 is a unit, so B0,C0 are integral by
the valuation of a square. Reducing (9) gives a NECESSARY test at the
projective point [A:B]=[a modq:b modq]: both

    H(A,B)=A^4-4A^3 B+6A^2 B^2+9B^4,
    J(A,B)=A(4B-A)/35                                      (10)

are squares in F_q, including zero. Multiplying (A,B) by a nonzero scalar
scales H by a fourth power and J by a square, so the test is independent
of the projective representative. This proves validity at infinity too:
when B=0, H=A^4 and J=-A^2/35, which is checked, not discarded.
These are scalar F_q square tests. They need not imply a local or global
lift; only necessity is used in this task.

Let T_q be the subset of the FULL G_q satisfying (10) at (7). The exact
certificate enumerates every point, O and all poles; it records each
point's projective f, both radicands, square verdicts and character.
Counting scalar targets alone, or testing only the span of reduced Pi,
would not establish completeness of T_q.

##### 5. Order11 characters and application to the nine regions

Use the C102 cyclic order11 points Q_q=(11,29),(53,7),(43,41) and
multipliers d_q=#G_q/11=3,6,8. The full group check verifies
[d_q]T lies in <Q_q> for every T in G_q, and Q_q has exact order11.
Define the UNIQUE chi_q(T) in F11 by

    [d_q]T=chi_q(T) Q_q.                                    (11)

This is a homomorphism: integer multiplication is a homomorphism and
k -> k Q_q is an isomorphism from the additive group F11 to <Q_q>.
The checked ordered rows (chi_q(P1),chi_q(P2),chi_q(P3)) are

    q=37: (1,1,4), q=71: (1,0,7), q=73: (1,3,8).             (12)

Let C_q=chi_q(T_q). The certificate determines these complete subsets
of F11, with every point witness, not just lower bounds from sample points.
For ANY global P, chi_q(red_q(P))=row_q dot a_1(P), since chi kills
11M and (3) identifies the quotient. Equivalently multiply the equality
IP=sum m_i Pi by chi_q and divide by I modulo11. It follows from (5)
that if a C105 local point P_j is the E2 lift of a global joint triple,
then for EACH q in {37,71,73},

    row_q dot (r_j+Kmat z_j) mod11 belongs to C_q.            (13)

We apply (13) to all nine indices0,340,548,2022,2198,3602,4598,6002,6178.
For O, r=z=0. For each other region the unique C104 z modulo121 gives
its coefficient class modulo121 and hence modulo11. The full certificate
records these classes and three residues, all membership verdicts,
explicit exclusion witnesses and the final surviving set. Known O and
the genuine C90 plus/true inverse of value35/9 are positive controls.

Inversion preserves f, hence T_q, and chi changes sign. Together with
C105's actual inverse pairs this means nonorigin pairs survive or fail
together. The possible global rational joint alpha values have cardinality
at most1 plus the number of surviving inverse pairs. This uses C105's
necessary E2 OR E4 transfer and its accepted E4 exclusion for nonzeroalpha;
we do not infer that all rational joint triples lift to E2 before that
argument. Alpha0 is already covered by O. A retained local value can be
irrational or an actual projective infinity, so is not asserted to occur
as a finite rational alpha. Any improved upper bound is purely necessary.

##### 6. Information limit and evidence scope

The unknown point at3602 and known point at6002 have the same coefficient
class (0,2,9) modulo11, as do their negatives4598 and2198 with class(0,9,2).
Every homomorphism from M to an exponent11 group factors through M/11M.
Thus NO order11 character, at these or any other primes, distinguishes
these pairs of points if the unknown local point were global. Their
modulo121 classes (0,57,75) and (0,2,119) differ, so this particular
obstruction does not apply to all possible higher-order characters.
No such higher-order character is supplied by the present task.

The finite implementations are independent: PARI group arithmetic in the
producer and separately authored stdlib arithmetic in the checker.
Accepted input certificates remain premises; this is not a reproof of
C90/C102/C103/C104/C105. Full semantic review of sections1–6 is needed
in addition to finite checking. The combined universal result targets E1,
not E3 from independent checking of its finite part, nor E4/E5. It proves
no full Mordell-Weil basis, retained global membership, H, or Beal result.

##### 7. Numerical specialization

The complete finite computation yields the following table. The final acceptance
index binds the canonical certificate and independent checker; this table is a
summary, not a substitute for their full point lists.

| q | #G_q | #T_q | C_q | u,t,kappa modq | Delta modq |
|---|---|---|---|---|---|
| 37 | 33 | 9 | {0,1,2,5,6,9,10} | 34,9,8 | 4 |
| 71 | 66 | 22 | all F11 | 13,27,63 | 47 |
| 73 | 88 | 23 | all F11 | 14,50,16 | 20 |

There are no poles in G_37, two in G_71 and two in G_73. All existing
poles are included in the full group and joint tests. At infinity the conic
radicands -1/35 are19,2,25 modulo37,71,73 respectively:19 is nonsquare
at37, while2=12^2 at71 and25=5^2 at73. Thus the existing four poles pass.
At O the radicands are9 and0. All model units and source discriminants
are nonzero, and the exact rational model identity is independently checked.

The coefficient and character classes for the nine regions are:

| j | a_2(P) modulo121 | a_1(P) modulo11 | (chi37,chi71,chi73) |
|---|---|---|---|

| 0 | (0, 0, 0) | (0, 0, 0) | (0, 0, 0) |
| 340 | (103, 54, 75) | (4, 10, 9) | (6, 1, 7) |
| 548 | (18, 67, 46) | (7, 1, 2) | (5, 10, 4) |
| 2022 | (102, 17, 56) | (3, 6, 1) | (2, 10, 7) |
| 2198 | (0, 119, 2) | (0, 9, 2) | (6, 3, 10) |
| 3602 | (0, 57, 75) | (0, 2, 9) | (5, 8, 1) |
| 4598 | (0, 64, 46) | (0, 9, 2) | (6, 3, 10) |
| 6002 | (0, 2, 119) | (0, 2, 9) | (5, 8, 1) |
| 6178 | (19, 104, 65) | (8, 5, 10) | (9, 1, 4) |

Every displayed character belongs to its corresponding C_q. Hence ALL NINE
C105 local points survive this necessary test, and the excluded set is empty.
The global joint-alpha bound remains at most FIVE, including known0 and35/9;
there remain at most three unestablished global values. This is an exact
null pruning result for these three characters, not evidence that the unknown
local points are global and not a claim that every possible order11 place
is ineffective for the other pairs. The universal coefficient bridge is the
new reusable premise, and the complete null result avoids repeating this sieve.

The actual known plus point has character tuple(5,8,1), its true inverse
(6,3,10); these coincide with the predicted classes. Their f residues are
8,67,12 modulo37,71,73. The unknown pair3602/4598 has these same character
tuples. The modulo121 class difference for3602 minus6002 is(0,55,-44),
which is nonzero modulo121 and zero modulo11. A later higher-order sieve
must certify its own full character and complete joint image before any
exclusion can be inferred; next-step.md is an unexecuted proposal only.

<a id="s133"></a>

## 133. Joint order121 sieve

Statements and finite conclusions

**C107.** For every rho root of h=T^4-4T^3+6T^2+9, every global rational joint triple must have its C105 E2 local lift (or alpha0 through the accepted E4 branch) among the C106 mod121 coefficient classes surviving all complete joint-filtered order121 characters certified at good degree-one places q<=2003 with121 dividing full grouporder n and[n/11](5P2-4P3) nonzero; the certified surviving inverse pairs give the resulting globaljointalpha bound.

### Proof

#### T133 — complete bounded order121 joint sieve

2026-09-18, completed 2026-09-19. C107 working argument, target E1.
Numerical specialization is checked by separate exact implementations;
acceptance requires the bound final independent review.
E2 below is the accepted curve name, not an evidence level.

##### 1. Exact objects and global coefficient premise

For EVERY root rho of h(T)=T^4-4T^3+6T^2+9 let F=Q(rho), and take the
source curve E=E2/F, its points Pi and original-X function f exactly as
in C90. Set M=E(F), H0=<P1,P2,P3>. At the unique place above11, C105
provides exactly nine local points satisfying both joint conditions:
indices0,340,548,2022,2198,3602,4598,6002,6178. There are the four actual
inverse pairs(340,548),(2022,6178),(2198,6002),(3602,4598) and O.
Their five projective f-values are distinct. Unknown local points and
values are not asserted global. C105 also provides the necessary transfer
of every rational joint triple through E2 OR the other curve E4, whose
accepted rational-f census rules out nonzeroalpha. Alpha0 is covered by O.

C106 proves, for EVERY n>=1, the isomorphism induced by inclusion

    H0/11^n H0 -> M/11^n M,

and for every GLOBAL P=R_j+Psi(z) its inverse coefficient class is

    a_n(P)=r_j+Kmat*z modulo11^n.                             (1)

Use n=2, and the accepted table in its certificate. The nine coefficient
classes modulo121 are, in that index order,

    0:    (0,0,0),       340:  (103,54,75), 548: (18,67,46),
    2022: (102,17,56),   2198: (0,119,2),  3602:(0,57,75),
    4598: (0,64,46),     6002: (0,2,119),  6178:(19,104,65).

The exact actual known plus point of C90 lies at6002 with f=35/9, and
its true generalized negative lies at2198. The literal printed minus
coordinate is not a point and is not used. In particular

    a_2(P_3602)-a_2(P_6002)=11*(0,5,-4) modulo121.            (2)

For an unknown local point, (1) is a necessary coefficient class IF it
is global. It is not a construction of a global point. Index1, a full
global basis and closure in a product of completions are not assumed.
Direct premises are C90,C105,C106 at E1, with their transitive accepted
dependencies retained through the pinned indices.

##### 2. The exact bounded set of genuine auxiliary places

The finite search consists of every rational prime q<=2003 other than
2,3,5,7,11, and every r in F_q such that h(r)=0 and h'(r)!=0. Nonroots
and repeated roots give no selected degree-one place. The certificate's
ledger records the complete prime/root scope and each subsequent guard,
including rejected model/map guards and failed character guards.

A simple root constructs a genuine place, not just a formal substitution.
For completeness, start with an integer r_1 lifting r. If h(r_k)=0 modq^k,
choose the unique digit d modq solving

    h(r_k)/q^k+h'(r_k)*d=0 moduloq.

Then r_(k+1)=r_k+q^k d is a root moduloq^(k+1), and the derivative remains
a unit. The compatible sequence converges in Z_q to a root rho_q of h.
Since h is irreducible over Q by the accepted field premise, evaluation
Q[T]/(h)->Q_q is injective. Its image contains Q, so its completion is
Q_q. Transport through Q[T]/(h)=Q(rho) defines the selected place for
EVERY rho. No assertion that h is irreducible moduloq is needed.

At this place check all source-model coefficient denominators are units
and its exact discriminant is nonzero moduloq. The good integral model
then has a group homomorphism on ALL projective points

    red_q:E(Q_q)->G_q=Ebar(F_q).

This is the good-reduction theorem used, with full hypotheses and primary
source, in the accepted C102/C106 dependency chain. It is not restricted
to affine points whose denominators happen to be prime toq. In the present
calculation the displayed Pi coordinates are integral at every admitted
q>11; their ordinary reductions compute their genuine group images.

For the map require u,t,kappa to be units, where C90 gives

    u=(-rho^3+rho^2+9rho-9)/6, t=u^2,
    R2=-4rho^3+25rho^2-64rho+84, kappa=315/rho,
    U=t*x+R2, V=u^3*(y+a3/2), f=kappa/U.

Here2 is a unit and R2 is integral. The exact source-to-W cubic identity
and its inverse show this is a pointed integral isomorphism of the good
models. Every new place is checked; the three old C106 places are not
presumed representative of the new ones. A failed unit/model guard means
that place is unused, not that a candidate global point has been excluded.

##### 3. Character of exact order121 from a full group

Let G be ANY finite abelian group of FULL order n, and D an element of G.
Assume121 divides n and[n/11]D!=O. Write n=11^a*m, a>=2, gcd(m,11)=1,
and define k=n/121 and Q=[k]D. Lagrange gives[121]Q=[n]D=O, whereas
[11]Q=[n/11]D!=O. Thus Q has exact order121.

The guard also proves that every[k]T belongs to<Q>; no unproved cyclicity
assumption is hidden here. S=<[m]D> has order11^a: its order divides11^a
and [11^(a-1)][m]D is nonzero. Therefore G/S has order m. For T in G,
[m]T is killed by11^a. Its class in G/S is killed by11^a and by m,
so that class is zero, using coprimality. Thus[m]T belongs to S, and

    [k]T=[11^(a-2)][m]T belongs to [11^(a-2)]S=<Q>.           (3)

This argument also covers a>2 and does not invoke a classification of G.
The mapZ/121-><Q>, b->bQ is an isomorphism. Define the unique character

    chi:G->Z/121, [k]T=chi(T)Q.                              (4)

It is a homomorphism because integer multiplication and the cyclic
identification are homomorphisms. Moreover chi(D)=1. In the elliptic
application putD=5red(P2)-4red(P3) and r_i=chi(red(Pi)); consequently

    5r_2-4r_3=1 modulo121.                                  (5)

Equation(2) now gives EXACT difference11 modulo121 between the unknown
3602 coefficient label and the known6002 label, at every qualifying place.
This separates labels, not membership in the admissible joint image.

The complete finite certificate also verifies (3) directly for every point,
all121 multiples of Q, exact order and (5). Completeness of n matters:
replacing it by the order of a subgroup would invalidate the use of
Lagrange on all G. Nor is121|n alone sufficient: every element of
C11 x C11 is killed by11. In C121 x C11, n/11=121 kills every element,
so this chosen guard fails even though other order121 quotients exist.
An exhaustion result concerns this specified construction only.

##### 4. Complete joint image, including poles and denominators

At any admitted place, C90's projective map reduces on ALL points as

    fbar(O)=[0:1],  fbar(T)=[kappa:U(T)] on the affine chart. (6)

The second pair never vanishes together because kappa is a unit. It
includes U=0 as the projective value infinity. At O use its algebraic
chart s=U/V,w=Z/V on W: the cubic gives

    w=s^3+A s^2 w+B s w^2+C w^3,
    d=1-A s^2-B s w-C w^2, d(O)=1,
    f=kappa*s^2/d.

This proves regularity and the value0 at O over the local integer ring.
Consequently (6) is the genuine specialization of f, even for global
points with nonintegral source affine coordinates.

For every rational triple(alpha,beta,gamma) satisfying BOTH

    beta^2=h(alpha), 35gamma^2=alpha(4-alpha),               (7)

choose primitive a,b inZ_q for alpha=a/b. Although b is nonzero inQ_q,
its residue can be zero. Then beta*b^2 and gamma*b are integral, since

    (beta*b^2)^2=a^4-4a^3b+6a^2b^2+9b^4,
    35(gamma*b)^2=a(4b-a)

have integral right sides and35 is a unit. Reducing yields the necessary
conditions at[A:B]=[a modq:b modq]: BOTH

    H(A,B)=A^4-4A^3B+6A^2B^2+9B^4,
    J(A,B)=A(4B-A)/35                                     (8)

are squares inF_q, including zero. Scaling[A:B] by a nonzero scalar
multiplies H by its fourth power and J by its square, so the predicate
is well-defined onP^1(F_q). At infinity H=A^4,J=-A^2/35 and both tests
must still be applied; no affine division is used there. These are scalar
F_q tests, not squares in an extension field. Sufficiency for a local
or global lift is neither assumed nor needed.

For each qualifying place define S_q as the subset of its FULL G_q
satisfying (8) at (6), and define the complete set C_q=chi_q(S_q).
The certificate enumerates every group point, both square predicates,
all character values and every member of C_q with its point witness.
A list of some witnessed admissible residues would give only a lower
bound on C_q, insufficient to exclude a global point.

##### 5. Applying every place and interpreting the surviving set

The composite chi_q o red_q:M->Z/121 kills121M. Thus C106's quotient
isomorphism gives, for ANY global P in local region j,

    chi_q(red_q(P))=sum r_i*a_2(P)_i modulo121.              (9)

A global point lifting (7) must reduce into S_q by section4. Therefore
its known necessary label from (9) belongs to C_q at EVERY qualifying
place. All these statements concern the same global point and the same
quotient class. They do not require a simultaneous-density or product-
closure theorem. The sieve intersects these necessary tests on the nine
accepted classes; each exclusion records the place and absent label.

Inversion fixes f, hence S_q; chi changes sign. The C105 actual inverse
pairs consequently have identical decisions. O and the genuine plus
point/true inverse for35/9 must survive all places. Their rational
witnesses are respectively(beta,gamma)=(3,0) and(782/81,1/9); both
identities in(7) hold exactly. Their actual source reductions supply
independent positive controls on the labels and character orientation.

Let b be the number of surviving nonorigin pairs after ALL qualifying
places. By C105's necessary E2 OR E4 transfer, with the nonzero E4 branch
already excluded, the set of rational alpha admitting(7) has cardinality
at most1+b. Local inverse pairs have distinct f-values by C105, and
retaining a pair does not prove its local value is finite, rational or
global. If b=1, the known pair is that survivor, so the two witnessed
values force the exact rational-alpha set{0,35/9}. If b>1 no global
existence is asserted for any other retained value. The final table
states the actual finite outcome, not an expected one.

##### 6. Exact finite coverage, independence and evidence boundary

Prime enumeration, every simple residue root and all guard decisions are
finite within q<=2003. For any admitted odd q, the complete curve group
is O together with every source affine pair solving its equation. A full
square-root table can enumerate those pairs inO(q) by completing the
square in y, or by the integral short-model shift. Every residue is in
the table; this is exhaustive and is compared with a q^2 reference on
small primes. PARI supplies an independent cardinality and group law in
the producer. The stdlib checker reconstructs all counts, guard decisions,
qualified groups, cyclic tables, characters and complete joint images.
It also reconstructs every r_j+Kmat*z_j modulo121 from accepted C106 data.

The initial cheap reference and q<=251 segment precede the rest of the
bounded range. All qualifying places are processed in increasing
(n/121,q,r) order; no unrecorded stop at a convenient first exclusion is
allowed. The independent checker validates the full ledger as well as
any successful exclusion. A null result proves only that this exact
bounded construction made no further exclusions.

Exact integer/Fraction or PARI arithmetic is used throughout. Source and
checker share accepted input data and mathematical identities, not critical
executable arithmetic. Mutations test omitted roots/places/points, false
orders/characters/square predicates/classes and witnesses. The universal
implications in sections1–5 require independent full semantic review in
addition to the finite checker. The combined theorem targets E1; this is
not a second full universal proof or an E3/E4/E5 claim. No assertion about
all primes, full global bases, other exponent signatures or the Beal
conjecture follows from this bounded computation.

##### 7. Numerical specialization

The complete ledger has 304 primes through 2003 (including the five
explicitly excluded primes), 302 simple-root places, all 302 with good
model and unit map, and exactly two qualifying places:

| q | rho mod q | full n | k=n/121 | D | Q | chi(P1,P2,P3) | size S_q | size C_q |
|---|---|---|---|---|---|---|---|---|
| 109 | 64 | 121 | 1 | (31,46) | (31,46) | (111,20,55) | 37 | 37 |
| 383 | 238 | 363 | 3 | (26,71) | (276,113) | (11,98,92) | 95 | 75 |

The discriminants are respectively 28 and 46. The triples (u,t,kappa)
are (87,48,102) and (212,133,328), all units in their respective fields.
Both full groups contain two poles (indices 3,4), which are included in
the homogeneous tests. The complete groups, cyclic tables and square-root
witnesses are recorded in canonical-v2/certificate.json and reconstructed
by canonical-v2/checker-result.json.

At (109,64), the complete admissible character set is

    C_109={0,3,5,8,9,10,14,15,22,25,26,27,32,34,36,40,51,52,53,
           68,69,70,81,85,87,89,94,95,96,99,106,107,111,112,113,116,118}.

The entire class decision table is:

| C105 index | chi_109 | member C_109 | chi_383 | member C_383 |
|---|---|---|---|---|
| 0 | 0 | yes | 0 | yes |
| 340 | 61 | no | 15 | no |
| 548 | 60 | no | 106 | no |
| 2022 | 101 | no | 75 | no |
| 2198 | 70 | yes | 109 | yes |
| 3602 | 62 | no | 23 | yes |
| 4598 | 59 | no | 98 | yes |
| 6002 | 51 | yes | 12 | yes |
| 6178 | 20 | no | 46 | no |

Thus the first place alone excludes all six unknown classes; the second
is also fully checked and applied, as required by the bounded contract.
The only surviving local joint points are O and the actual known inverse
pair (2198,6002), whose f-values are 0 and 35/9. Section 5 and the two
exact rational witnesses give the following universal conclusion:

    {alpha in Q : exists beta,gamma in Q,
      beta^2=alpha^4-4alpha^3+6alpha^2+9 and
      alpha*(alpha-4)=-35*gamma^2} = {0,35/9}.              (10)

This has no positivity, nonzero, denominator or primitivity restriction
on the rational triples. In particular it is exactly the antecedent H
defined in T112/curve-reduction.md, section 1. Identification with that
definition adds no premise to the proof of (10): C90/C105/C106 and their
bound accepted dependencies suffice, and the necessary cover does not
assume H. Applying H to the conditional C84 theorem is a separate next
step; no such new signature conclusion is asserted in C107.

The finite search is not a search through rational alpha of bounded
height. Its role in (10) is to exclude the complete list of possible
local classes supplied by the universal accepted premises. Equation (10)
is an E1 working theorem with those dependencies and full semantic review.
It neither classifies all rational-f points on E2 without the conic
condition nor settles all (3,5,7) solutions or the Beal conjecture.

<a id="s134"></a>

## 134. Unconditional quadratic exclusion

Statements and finite conclusions

**C108.** For every x,y,z in Z with xyz!=0, gcd(|x|,|y|,|z|)=1 and x^5+y^3=z^7, set eta=x^5/z^7, g(T)=15T^7-35T^6+21T^5-eta and K=Q[T]/(g). Then g is separable, K has at most two number-field components and no degree-(2,5) field-product decomposition, and g has no irreducible quadratic factor over Q. The sorted irreducible factor-degree list is necessarily (7),(1,6) or(3,4): if7|x it is(7), if7|y it is(7) or(3,4), and if7 does not divide xy it is(7) or(1,6).

### Proof

#### T134 — unconditional exclusion of quadratic factors

2026-09-19. C108 working theorem, target E1. Direct accepted premises
C107, C84 and C78 are pinned in input-pins.json. This is a fresh composition;
the historical conditional C84 statement is preserved.

##### 1. Full statement

For EVERY x,y,z in Z satisfying

    xyz != 0, gcd(|x|,|y|,|z|)=1, x^5+y^3=z^7,             (1)

put

    eta=x^5/z^7, phi(T)=15T^7-35T^6+21T^5,
    g(T)=phi(T)-eta, K=Q[T]/(g).

The polynomial g is separable. Its algebra K is a product of at most two
number fields. It has no field-product decomposition of degrees (2,5),
and g has NO irreducible quadratic factor over Q. The sorted degrees of
its irreducible factors necessarily lie in the following lists:

| Branch | Necessary factor-degree lists |
|---|---|
| 7 divides x | (7) |
| 7 divides y | (7) or (3,4) |
| 7 does not divide xy | (7) or (1,6) |

Thus overall the remaining necessary lists are (7),(1,6),(3,4). In
particular 7|x implies that g is irreducible over Q and K is a field of
degree7. There is no positivity or height restriction in (1).

These lists do not assert that any branch or factorization is realized
by a solution. A remaining degree7 field is allowed, so 7|x is not a
contradiction and does not exclude solutions. Rational roots and cubic
factors have not been excluded by this theorem.

##### 2. Domain checks and field-factor interpretation

The denominator z^7 is nonzero. Since x!=0, eta!=0. If eta=1 then
x^5=z^7, so (1) gives y^3=0 and y=0, a contradiction. Hence

    eta in Q minus {0,1}.                                  (2)

The derivative is phi'(T)=105*T^4*(T-1)^2. Its only roots in an algebraic
closure of Q are0 and1. Neither is a root of g, because g(0)=-eta and
g(1)=1-eta, both nonzero by (2). Thus gcd(g,g')=1 and g is separable.

Factor g=15*product_i f_i into distinct monic irreducible polynomials
over Q. The scalar15 is a unit in Q and does not change the quotient
ideal. The distinct factors are pairwise coprime; polynomial CRT gives

    K = product_i Q[T]/(f_i).                              (3)

Each quotient is a number field of degree deg(f_i). In particular an
irreducible quadratic factor is precisely a degree2 FIELD component.
A reducible polynomial of degree5 does not define a degree5 field.
This distinction will matter in section5.

Primitivity in (1) also implies pairwise coprimality. If a rational prime
p divides any two of x,y,z, reducing the equation modulo p forces the
third power, hence the third coordinate, to be divisible by p. This
contradicts the collective gcd in (1). Consequently the three branches
in the table are disjoint and exhaustive: 7 cannot divide both x and y.
The case 7|z is included in the third branch, not omitted.

##### 3. Exact discharge of the rational-point premise H

C84 defines

    D(Q)={(alpha,beta,gamma) in Q^3:
      beta^2=alpha^4-4alpha^3+6alpha^2+9,
      alpha*(alpha-4)=-35*gamma^2},

and H as: for EVERY triple in D(Q), alpha belongs to {0,35/9}.
C107 proves that the set of alpha admitting such a rational triple is
exactly {0,35/9}. Therefore, for an arbitrary triple in D(Q), its first
coordinate belongs to that set. This is exactly H, with the identical
two equations, rational domain and unrestricted signs, zeros and
denominators. No reverse lifting or complete beta/gamma list is needed.

The C107 field/model argument was quantified over every root of its
quartic; its final H conclusion is a statement in Q. It imposes no
choice of quartic root, extra integrality, primitivity or positivity
condition on D(Q). In particular it includes alpha=0 and rational
triples with arbitrary negative local valuations.

The C84 record says H was unproved in T112. That describes the original
conditional result. Its accepted logical content is still the implication
H => exclusion of the (2,5) field partition for every solution of (1).
C107 is a later accepted input discharging this precise hypothesis;
we neither rewrite C84 nor treat its earlier conditional wording as a
proof of H. C107's necessary cover and coefficient premises do not assume H.

##### 4. Unconditional exclusion of the (2,5) field partition

Applying the accepted C84 implication to H from section3 and (1) already
gives the first exclusion. To make the use of its mathematical hypotheses
explicit, the following is the actual chain inside that implication.

Suppose K were a product of fields of degrees2 and5. C84 uses accepted
C83 to identify its degree2 component with E=Q(theta), theta^2=-35.
Under (3), the image of T in this component generates it. Transporting
that image to E gives u in E minus Q with phi(u)=eta. Nonrationality
follows from degree2, and (2) supplies the required eta!=0,1.

C84's exact conjugate-root transfer sends every such u to D(Q). Its
denominators are nonzero because u is nonrational and distinct from its
conjugate; trace zero is allowed. Under H, its exhaustive endpoint
analysis gives

    eta in {2401/25,
      495535757310206240323260222/432344158742282808792052775}.

Both values have v5(eta)=-2. The first has numerator7^4 and denominator
5^2. In the second, the numerator ends222 and is prime to5, while the
denominator is divisible by25 but not125 (its last three digits are775).
The source's former2401/5 printing is not used. The zero endpoint from
C84 has already been excluded by x!=0.

On the other hand eta=x^5/z^7 gives

    v5(eta)=5*v5(x)-7*v5(z).

If this valuation is negative then 5|z, since an integer x has
v5(x)>=0. Pairwise coprimality from section2 then gives v5(x)=0, so

    v5(eta)=-7*v5(z), with v5(z) a positive integer.         (4)

Equation (4) cannot equal -2. This contradicts the endpoint consequence.
Therefore K has no (2,5) field partition for any solution of (1).
There is no remaining H assumption in this new conclusion; its accepted
E1 proof dependencies remain C107 and the complete C84 implication.

##### 5. Every irreducible quadratic factor is excluded

C78 applies to exactly the domain (1) and proves that K has at most two
number-field components. In its proof, each global field contributes at
least one completed field at7, and the full local algebra has at most two
factors. This gives a bound on the number of global components, not merely
on the degrees of a conveniently chosen regrouping.

If g had an irreducible quadratic factor, (3) would give a degree2 field
component. The remaining dimension is5>0, so there must be at least one
other field component. Since the total number is at most two, there is
exactly ONE other component; it is a field of degree5. Thus K would have
the (2,5) partition excluded in section4. Contradiction.

Without the two-component bound, the complement of a quadratic could
split into several fields and section4 alone would not suffice. The
explicit polynomial in boundary-checks.md exhibits this logical boundary.
We do not infer the two-component bound from the absence of a recorded
dependency or from the degree7 total; it is precisely the C78 premise.

##### 6. Refined branch lists and irreducibility

For the same domain, C78 supplies the necessary global field-degree lists

    7|x:       (7) or (2,5),
    7|y:       (7) or (3,4),
    7∤xy:      (7) or (1,6).

Removing (2,5) by section4 gives exactly the statement's table. The last
two rows are unchanged necessary alternatives. In the first row, (7)
means one irreducible factor of degree7 in (3), so g is irreducible and
K is a degree7 field. Conversely a reducible separable g would have at
least two field components and cannot realize that row.

A degree7 global field can complete at7 to a product of two fields.
Thus C78's split local degree pattern does not remove the global (7)
option, and no local splitting is used as a contradiction here. There
is no parity condition on z in the new 7|x irreducibility conclusion;
the new implication removes the older sufficient condition 2|z.

##### 7. Evidence, boundaries and scope

This is one universal composition argument with an independent full
semantic review, accepted only at E1 when that review passes. No new
finite experiment, formal proof or independent second universal proof
is claimed. The exact algebraic boundary checks are in boundary-checks.md;
they do not replace the universal accepted premises or prove the theorem
by finite testing. Input pins and the final index identify the actual
premise bytes and preserve their transitive dependencies and limitations.

In particular the genuine nonprimitive solution from T112 shows that
dropping gcd=1 is false. The primitive zero solution (0,1,1) shows why
eta exclusions and separability cannot be carried outside xyz!=0.
Absence of a (2,5) field partition alone does not imply absence of all
quadratic factors. All three boundaries are addressed in the proof.

The result is a necessary structural restriction on solutions of (1).
It is not a classification of those solutions, of all possible degree7
fields, or of the remaining rational-root/cubic-factor alternatives.
No new discriminant formula is asserted. Nothing here proves or disproves
the Beal conjecture or authorizes E3, E4 or E5 promotion.

