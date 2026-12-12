# T243: certified primes and the actual paired Jacobians

Conditional source-stage E1 argument, 2026-10-01. The entire finite premise
FP243 defined below is pending until the full independent certificate is
supplied. No value of D, selected prime, point count, Jacobian order or torsion
gcd is predicted. The closed failure of FP242 is not changed or reused as a
successful arithmetic premise.

## 1. Falsifiers and symbolic controls before the argument

These tests precede the proof and determine its acceptance boundaries.

1. Transporting a chart cofactor by multiplication rather than division by the
   model scale gives the wrong identity. Both rational components of every
   coefficient, every multiplier and all six charts must be retained.
2. Swapping chart variables or confusing affine derivatives with the omitted
   homogeneous derivative invalidates the witnesses. The exact source order
   is essential; it is specified in Section 3.
3. C278 gives a rational singular point in the first literal reduction at 11.
   A correctly transported common integer D must be divisible by 11. A contrary
   result contradicts evaluation of the integer chart identity at that point.
4. A prime dividing D is not thereby proved bad. Conversely, omitting an earlier
   eligible prime, ignoring an inert-prime record or expanding the window after
   fewer than two qualify changes the selected finite contract.
5. A chosen extension polynomial must be irreducible in its specified basis.
   Rejecting a smaller code requires an actual root witness; the selected code
   requires the complete absence of roots in the base field.
6. Omitting plane infinity, double-counting charts, counting root multiplicity
   or dropping zero/constant specialized polynomials changes the point count.
   All N_1,N_2,N_3 are needed for the genus-three reconstruction.
7. Exact Newton division and coefficient orientation matter. A finite count on
   a singular equation cannot be interpreted by the smooth genus-three formula.
8. Prime-to-p torsion injection alone does not justify a gcd of whole orders.
   The full local kernel argument with e=1<p-1 is required.
9. The new torsion bound concerns J_i(K), not J_i(k) for every extension k/K.
   A gcd greater than one does not establish nontrivial torsion, and a nonzero
   divisor class need not have infinite order without the stated extra condition.

Cheap controls are symbolic and unrelated to the target coefficients. Put
q=u^4+v^4+1. Then q-(u/4)q_u-(v/4)q_v=1. For h=6q, division of the three
cofactors by 6 has common reduced denominator 24 and gives

    4h-u h_u-v h_v=24.                                             (1)

This checks the scale direction and the constant on the right. Over any finite
field the zero polynomial has every element as a root, a nonzero constant has
none, and (Y-a)^2 has one distinct root. The three projective forms
[x:y:1], [x:1:0], [1:0:0] are disjoint. The unrelated F_3 quartic
(X^2-2Z^2)^2+Y^4 has geometric singularities at Y=0, X^2=2Z^2 but no such
F_3-rational point, so rational-point sampling cannot establish smoothness.
The first formal Newton identities also give a_1=-s_1,
2a_2=s_1^2-s_2, 6a_3=-s_1^3+3s_1s_2-2s_3. None of these controls evaluates
the actual D, tests the selected prime window or counts target-curve points.

## 2. Entire premises and the meaning of full FP243

The complete current C272,C273,C274,C275,C276,C277,C278 statement payloads in
this package's `accepted-inputs.json` are incorporated unchanged and in their
entirety. The snapshot is 61615 bytes, SHA256

    60d9a22e6b14aa05418658c32a137d7111aa878f868c40b7d091a882ab2e6890.

All seven whole payloads matched the current read-only controller rows, and
all ten initial direct file pins matched before authorship. The selected
preflight, whole protocol and both source-certificate bindings are used.

Let K=Q(delta), delta^2=-7, in the literal C271 Vandermonde/343 orientation.
C272 supplies both complete canonical quartics Q_i and all six complete chart
identities. C273 identifies C_i:Q_i=0 with the actual smooth projective genus-
three cover Y_i by psi_i, preserving the original parameter t at every point.
Put J_i=Jac(C_i), i=0,1. The original equations, maps, witnesses and entire
coefficient conjugation are fixed; an abstractly isomorphic equation does not
replace either input. C275 supplies its rational boundary points P_i above
t=0 and W_i above t=infinity; its S_i is the degree-four point above t=1.
Use the unambiguous divisor notation

    D_i=[psi_i(P_i)-psi_i(W_i)] in J_i(K).                           (2)

The common localization integer D has no subscript and is different from D_i.
C277 supplies the actual canonical coordinates of psi_i(W_i), though those
numerical coordinates need not be reduced or evaluated for this argument.

C278 supplies the exact integer scaling of both Q_i and the singularity at
the single specified F_11 place. It supplies no point counts, L-polynomials,
Jacobian orders, torsion result or good-reduction theorem. New reconstruction
from C272 must agree with its full integer-model data; this comparison does
not replace reconstruction.

Full FP243 means all of the exact content of `protocol.md`, not just a success
flag. In particular it includes:

- Both entire integral normalizations from all source coefficients; all
  eighteen source multipliers; the exact common denominator D and every
  integer cofactor; all six complete integer identities; literal conjugation;
  and the C278 consistency check 11|D.
- The complete record of EVERY prime 7<p<=67, its complete roots of X^2+7,
  D modulo p, and eligibility; exactly the FIRST TWO increasing eligible
  primes. If fewer than two qualify, full FP243 has not been supplied.
- For those primes, all six exact extension-field presentations, including
  every smaller rejected code and its smallest base-field root, and complete
  rootlessness of each chosen quadratic/cubic modulus.
- All eight keys (model, selected prime, root of X^2+7), their entire nonzero
  reduced equations, all three modular four-generator chart identities,
  and all three complete extension-count records. There are 24 chart
  identities and 24 complete counts, using the six fixed field presentations.
- Every vertical count, every prescribed plane-infinity root and extra point,
  all sums, all power sums, exact Newton coefficients, eight whole L-polynomials,
  eight positive Jacobian orders, full conjugate-place comparisons and both
  four-order gcds.

Both engines independently reconstruct the whole deterministic object. The
checker saves its complete object before opening the producer output and
compares all canonical bytes. Original discovery of the C272 multipliers is
an inherited premise, not claimed to be repeated independently here. In this
new protocol even the modular witnesses are determined by the integer
transport; none is filled in by a new unverified ideal computation.

The pilot contains all six integer identities, the whole window, all six
field presentations and both integral models, but only the first reduction
with all its extensions and charts. It does not substitute for the other
seven reductions. All new numerical conclusions below require full FP243.
Existing accepted premises do not become conditional on this new computation.

## 3. Exact integer localization of all six accepted chart identities

For each source quartic let L_i be the positive lcm of all rational-component
denominators, and let g_i be the positive gcd of all integer components after
multiplication by L_i. Since Q_i is nonzero, these are positive integers. Put

    s_i=L_i/g_i,   H_i=s_i Q_i in Z[delta][X,Y,Z].                   (3)

This is the protocol's whole primitive integer-component normalization, with
no further sign or local scalar change. C278 records, for this actual source,
g_i=1 and L_i=53377312238241773270706; FP243 reconstructs rather than assumes
the normalization. The scalar s_i is nonzero, so (3) defines exactly the same
generic projective curve as Q_i. Integer-component primitivity alone would
not guarantee nonzero reduction at each quadratic place.

The source charts and variable orders are

    X=1: (u,v)=(Y,Z),
    Y=1: (u,v)=(X,Z),
    Z=1: (u,v)=(X,Y).

In each chart q is the corresponding dehomogenization of Q_i, h=s_i q is the
same chart of H_i, and the three stored multipliers A,B,C satisfy the exact
identity A q+B q_u+C q_v=1. Since s_i is constant,

    (A/s_i)h+(B/s_i)h_u+(C/s_i)h_v=1.                             (4)

Write each coefficient of these eighteen polynomials uniquely as a+b*delta,
a,b in Q. Reduce both rational components with positive denominators, counting
zero as denominator 1. Define D as the positive lcm of ALL those denominators,
across both models and every chart. Thus D is the least positive integer
clearing those prescribed rational coordinates. It is not asserted to be a
minimal integral discriminant or an optimal localization among other witnesses.

The three polynomials in every chart

    U=D A/s_i,   V=D B/s_i,   W=D C/s_i                            (5)

have every coefficient in Z[delta]. Multiplying (4) by D gives the complete
integer identity

    U h+V h_u+W h_v=D.                                            (6)

These are identities of bivariate polynomials, so every coefficient, including
the constant, is tested by FP243. They are stronger than pointwise evaluation
at a finite set. Factoring D is unnecessary either for (6) or for later tests
of D modulo a prescribed prime.

In homogeneous generator order [H_i,(H_i)_X,(H_i)_Y,(H_i)_Z], restricted to a
chart, the corresponding four cofactor vectors are exactly

    X: [U,0,V,W],   Y: [U,V,0,W],   Z: [U,V,W,0].                 (7)

Indeed a derivative in either retained variable commutes with setting the
omitted coordinate to 1. No derivative in the omitted coordinate is needed.
Formula (7) requires neither division by the degree nor a guessed Euler sign.

The field conjugation sigma(delta)=-delta changes the signs of the second
rational components, and preserves their reduced denominators. It preserves
the denominator lcm and integer content in (3). Since all source equations
and multipliers are literal conjugates, s_0=s_1 and (5)--(7) are conjugate in
their entirety. The common positive rational integer D is fixed by sigma.
Both models' full data are nevertheless reconstructed and checked.

Finally C278 forces

    11 divides D.                                                 (8)

If not, reduce the X-chart identity (6) for model 0 at p=11, delta=2 and
evaluate at (Y,Z)=(8,8). C278 says H and all its homogeneous derivatives vanish
at [1:8:8], hence h,h_Y,h_Z vanish there. The left side of (6) is zero, whereas
its right side is a nonzero residue. This contradiction proves (8). It is a
consistency check on the actual denominator transport, not an assumption that
all primes dividing D are intrinsically bad.

## 4. Every prime outside D gives actual good reduction

Fix ANY nonarchimedean place v of K with residue characteristic p not dividing
D. Let F=K_v, R its complete valuation ring, pi a uniformizer and k its finite
residue field. The coefficients in Z[delta] are integral in R. Reducing (6)
and dividing by the unit D gives an affine unit identity on every chart.
Equivalently the reductions of (7), multiplied by D^(-1), give the protocol's
four-homogeneous-generator identities.

In particular the reduced H_i is nonzero: if it were zero, every derivative
and every left side would be zero. The three chart identities survive over
an algebraic closure of k and exclude any point at which a dehomogenized
equation and both its partial derivatives vanish. The whole special fibre is
therefore geometrically smooth. It is a nonzero homogeneous plane quartic.

It is also geometrically integral. A repeated factor produces a singular
component. Two distinct projective plane components over an algebraically
closed field intersect; at an intersection all partials of their product
vanish. Both possibilities contradict the unit identities. Hence the
projective special fibre is geometrically irreducible and reduced, therefore
geometrically connected. The plane-curve genus formula gives genus three.

Consider the actual projective model

    Ccal_{i,v}=Proj R[X,Y,Z]/(H_i).                                (9)

Its generic fibre is C_i tensor_K F by (3). It is of finite presentation and
projective over R. It is flat as follows. In an affine chart its equation h
has nonzero reduction (also immediate from (6)). If pi f=h a in R[u,v],
reduction modulo pi and the domain property of k[u,v] force a_bar=0. Write
a=pi a_1 and cancel pi to get f=h a_1. Thus the quotient has no pi-torsion
and, by iteration, no R-torsion. Torsion-free modules over a DVR are flat:
their finitely generated submodules are free and their directed union is
flat. This proves flatness on all charts and hence of (9).

The generic fibre is geometrically smooth and integral by C273; the special
fibre has those properties by the preceding argument. A flat finitely
presented morphism with smooth fibres is smooth. Consequently (9) is a smooth
proper family of geometrically integral genus-three curves over R. These
facts concern the actual generic curve, not an unrelated reduction with a
matching genus.

The relative-Jacobian theorem supplies an abelian scheme Jcal_{i,v} over R,
commuting with base change, with

    (Jcal_{i,v})_F = J_i tensor_K F,
    (Jcal_{i,v})_k = Jac((Ccal_{i,v})_k).                           (10)

Thus J_i has good reduction at every such v. If a pointed relative
description is desired, psi_i(W_i) extends to an R-section of (9): scale its
local homogeneous coordinates to be integral with at least one unit. The
homogeneous integral equation still vanishes. The source for (10) is Milne's
Theorem 8.1 and the explicit smooth-family/base-change continuation, whose
hypotheses have now all been verified.

This is a sufficient criterion at every place above every p not dividing D.
For p dividing D this proof asserts no bad-reduction classification, either
for this equation or for the abstract curve or its Jacobian. In particular
it does not broaden the single-place negative assertion C278.

## 5. The complete bounded prime rule and the actual split completions

The window is exactly the integers 7<p<=67. Trial division by all possible
prime divisors at most sqrt(p) proves which integers are prime; a composite
integer has a factor at most its square root. For every prime in that window
the full scan of residues 0,...,p-1 records every root of X^2+7, including an
empty list. The same record includes the exact residue of D, whether or not
the prime splits. For p>7 a root is nonzero and has nonzero derivative 2r;
the roots, if present, are exactly the two distinct residues r and p-r.

A record is eligible precisely when there are two roots and D is nonzero
modulo p. The selected p_1<p_2 are the first two eligible primes. FP243 includes
the full ordered window, so it rules out a skipped earlier eligible prime.
If there are fewer than two, the prescribed result is insufficient-window
failure; no counting certificate or full arithmetic success is inferred.
No theorem in this proof guarantees two eligible primes in the finite window.

Assume now full FP243, so p_1,p_2 exist. At either selected p and each recorded
root r, direct simple-root lifting gives a unique root lambda_r in Z_p:
if a is a root modulo p^n, the next digit c is uniquely determined by

    (a+c p^n)^2+7=0 mod p^(n+1),

because 2a is a unit. The compatible roots converge in Z_p. The two distinct
linear factors then give

    K tensor_Q Q_p = Q_p x Q_p.                                  (11)

The maps delta -> lambda_r are the two actual local embeddings and the two
places over p. In particular every selected completion has residue field F_p
and absolute ramification index

    e=v(p)=1, with v(Q_p^*)=Z.                                    (12)

The coefficient a+b*delta reduces to a+b*r at that place. Section 4 applies
because D is a p-unit, proving actual good reduction for every one of the
eight keys. The model, its place and all coefficients are transported together.
Conjugation sigma sends (model 0,p,r) to (model 1,p,p-r), with literally equal
reduced equations and modular identities. It does not assert equality for
the same residue label without that complete comparison.

## 6. Canonical finite fields and exhaustive projective counts

For either selected p and n=2 or 3, the code 0<=c<p^n represents the monic
polynomial T^n+sum_{j=0}^{n-1} digit_j(c) T^j. These are all monic degree-n
polynomials, in the fixed coefficient order. Such a polynomial is reducible
if and only if it has a base-field root: a nontrivial factorization in either
of these two degrees has a linear factor.

For clarity the specified first-code search is finite. There are p^2 monic
quadratics, of which p(p+1)/2 have the form (T-a)(T-b), indexed by unordered
pairs with repetition. Hence (p^2-p)/2 are irreducible. For cubics, inclusion-
exclusion over distinct base-field roots gives

    number with a root = p*p^2-binomial(p,2)*p+binomial(p,3),
    number without a root = (p^3-p)/3 > 0.                         (13)

A cubic has at most three distinct roots, so there are no further terms.
Thus an irreducible modulus occurs before code p^n, and the first such code
is determined. FP243 checks complete rootlessness of that code and the
smallest root of every earlier code, including all smaller residues needed
for the word "smallest". This establishes the exact chosen presentation,
not merely an isomorphic field.

The resulting quotient is a field with p^n elements, uniquely represented by
the n base-p digits. For n=1 the presentation is the base field with modulus
T, as specified. All arithmetic and enumeration use these explicit bases.
The same six field presentations are used at all 24 extension-count records.

Let k=F_q, q=p^n, and fix a reduced quartic Hbar. Every point of P^2(k) has
exactly one representative in

    [x:y:1] with x,y in k;
    [x:1:0] with x in k;
    [1:0:0].                                                       (14)

This follows by scaling Z to 1 when Z is nonzero, then Y to 1 if Z=0 but Y
is nonzero, leaving only the last point. This plane-infinity partition is
not a partition by the original t-map; in particular no original infinity
point is assumed to lie on Z=0.

For each x, the stored affine contribution is the number of DISTINCT roots
of Hbar(x,Y,1). Every element a of k satisfies a^q=a, by the finite group
law for k^* and the zero case. Hence Y^q-Y has all q field elements as simple
roots, its derivative being -1. For a nonzero f in k[Y],

    deg gcd(f,Y^q-Y)=#{a in k:f(a)=0}.                             (15)

Multiple roots of f are counted only once. If f=0 the answer is q; if f is
a nonzero constant it is zero. Degree drops are treated as their actual
polynomials, not skipped. Exact modular powering and polynomial gcd compute
(15). Native distinct-root computation and an independent gcd engine have
this same mathematical meaning; neither agreement nor a CAS label excuses
an omitted x or an incorrect field basis.

The complete infinity list similarly records all x with Hbar(x,1,0)=0, and
the separate last test records Hbar(1,0,0)=0. Equation (14) proves these counts
are disjoint and exhaustive. Thus all recorded totals really are

    N_n(i,p,r)=#Cbar_{i,p,r}(F_{p^n}), n=1,2,3.                    (16)

The entire arrays and root lists, not only their sums, belong to FP243. Even
generic zero or constant infinity polynomials must be handled completely;
geometric smoothness of the actual quartic is not a licence to make an
unchecked shortcut in the count validator.

## 7. Complete genus-three L-polynomials and finite Jacobians

Fix a selected reduction and put q=p. By Sections 4--5 it is smooth,
projective and geometrically connected of genus three. The finite-field
curve/Jacobian theorems give six Frobenius eigenvalues alpha_j, an integral
degree-six zeta numerator L(T), and

    N_n=q^n+1-s_n,  s_n=sum_j alpha_j^n,
    Z(Cbar,T)=L(T)/((1-T)(1-qT)),
    L(T)=product_j(1-alpha_j*T),
    #Jac(Cbar)(F_q)=L(1).                                         (17)

These imports apply to the actual special-fibre Jacobian in (10). A count on
a singular curve would not satisfy the hypotheses used here.

Writing L(T)=1+a1*T+a2*T^2+a3*T^3+... and using all three totals in (16),
Newton's identities give

    s1=q+1-N1, s2=q^2+1-N2, s3=q^3+1-N3,
    a1=-s1,
    a2=(s1^2-s2)/2,
    a3=(-s1^3+3*s1*s2-2*s3)/6.                                   (18)

Indeed s1+a1=0, s2+a1*s1+2a2=0 and s3+a1*s2+a2*s1+3a3=0 imply precisely
these formulas. The divisions are exact rational-integer divisions, not
truncation or modular inverses. The genus-three functional equation supplies
the other coefficients:

    L(T)=1+a1*T+a2*T^2+a3*T^3+q*a2*T^4+q^2*a1*T^5+q^3*T^6.
    M=L(1)=1+a1+a2+a3+q*a2+q^2*a1+q^3.                           (19)

The other common convention, the characteristic polynomial of Frobenius, is
X^6 L(1/X). Formula (19) is the complete zeta numerator and its positive
integer value counting the finite Jacobian group. The three counts are
essential to this reconstruction.

Literal conjugation and the conjugate-place pairing in Section 5 make the
entire reduced equations equal. With the same chosen extension bases, all
arrays, infinity lists, totals, L-polynomials and orders are therefore equal
for (0,p,r) and (1,p,p-r). FP243 checks these whole objects. It retains both
models and all keys rather than replacing them by one unlabelled order.

## 8. The whole K-rational torsion group and its four-order gcd

For a selected v=(p,r), good reduction gives the homomorphism

    J_i(K) -> J_i(K_v)=Jcal_{i,v}(O_{K_v}) -> Jcal_{i,v}(F_p).      (20)

The first arrow is injective. The middle equality uses properness of the
abelian scheme and the valuative criterion. The kernel of the local reduction
map is the maximal-ideal group of the integral formal group at the identity.

Clark, Section 2.2 and Proposition 7(a), states that for a formal group over
the valuation ring of a complete discretely valued characteristic-zero local
field with residue characteristic p and absolute e=v(p), any finite subgroup
of that maximal-ideal group has exponent dividing

    p^floor(e/(p-1)).                                              (21)

All its hypotheses apply: the formal group comes from the actual good
abelian scheme, and (11)--(12) give e=1. Every selected p is greater than 7,
so floor(1/(p-1))=0 and (21) equals 1. A torsion point in the kernel generates
a finite subgroup, hence must be zero. This proves injection of the ENTIRE
J_i(K)_tors, including the residual p-primary part, into each finite group
of order M_{i,p,r} supplied by (19).

Already one injection into a finite group proves this torsion subgroup is
finite. Lagrange's theorem at all four selected places then proves

    #J_i(K)_tors divides G_i,
    G_i=gcd(M_{i,p1,r1},M_{i,p1,p1-r1},
            M_{i,p2,r2},M_{i,p2,p2-r2}).                           (22)

The root order within each pair is immaterial for the gcd and is fixed
canonically in FP243. No Mordell--Weil finite-generation assumption is needed
to deduce finiteness of the torsion here. Prime-to-p injection alone would
require a separate primewise bound and would not justify (22); that shortcut
is not used. The four-order multisets, and hence G_0,G_1, agree under the
literal conjugate-place permutation, while both complete rows remain checked.

The stated proposition and its preceding kernel identification are the source
imports. The proof printed in that preprint has a filtration index i+p which
is not used here as a lemma. Its exact e<p-1 consequence is applied as stated;
the source note records this precision.

If the actual G_i equals 1, (22) proves J_i(K)_tors={0}. Otherwise the new
conclusion is the displayed divisibility only. The order G_i is not thereby
realized by any rational torsion subgroup, and its group structure is not
determined by this computation.

## 9. The actual nonzero divisor and the precise field quantifiers

The inherited P_i and W_i are K-rational points of Y_i with distinct original
t-values 0 and infinity. Their images under psi_i are distinct K-points of
C_i. The Abel--Jacobi map based at psi_i(W_i) is a closed immersion for this
smooth projective positive-genus curve. Consequently the class (2) satisfies

    D_i != 0.                                                      (23)

Equivalently, a principal divisor equal to that difference would yield a
degree-one map to P^1, forcing genus zero rather than three. Neither explicit
new coordinates for P_i nor the degree-four inherited S_i is needed or used.
Combining (22) and (23) gives exactly the conditional implication

    IF G_i=1, THEN D_i has infinite order in J_i(K).                (24)

No actual gcd value is assumed at source stage. If it is larger than one,
(23) remains true but (24)'s conclusion is not obtained from the present data.

For an embedding of K into another field, transport the equations, points,
places and all coefficients through the SAME embedding. The isomorphic image
of K has the identical rational-point group and the same bound. The new
statement (22) is only about J_i(K), or that transported copy. It does not
bound J_i(k)_tors for arbitrary extensions k/K: new torsion can become rational,
and local ramification/residue degrees need not remain (12). The inherited
projective curve and fibre isomorphisms continue to hold over EVERY field
extension exactly as in C273/C277. The particular nonzero class (23), and its
infinite order if (24) applies, persist under extension because the map on
field-valued points is injective. These facts are not a uniform torsion bound
on the larger group.

## 10. Unchanged inherited application and evidence limits

The ENTIRE current C272--C278 payloads incorporated in Section 2 retain the
complete C273/C275/C277 application, hence the whole C271/C240 scope. This
argument changes no generic curve, original t-map, projective extension,
normalization component or field embedding. Choosing finite good places is
not an additional restriction on any Fermat input.

In particular the retained scope includes every rational nonbranch parameter,
also reducible original septics; the actual degree-120 joint incidence
component and descent by an actual odd specialization element; EVERY signed
primitive nonzero integer input x^5+y^3=z^7; and ALL SIX C240 systems with all
coefficient equations and BOTH norms of the SAME element. The reverse still
starts without a Fermat premise: the complete characteristic-polynomial and
two-norm equations first imply Fermat by evaluation at 15z, before scalar
exclusion and prime-degree generation. No finite-field count substitutes for
that reverse implication or any norm equation.

All equipped original embeddings, ANY radical presentation, the unique b,
arbitrary signed and zero generator coordinates, the proper b=6 index-seven
suborder and BOTH exact trace-slice conversions remain. Both original local-
seven branches and the separately retained h_0=0 case are unchanged. Positive
primitive A^3+B^5=C^7 uses (x,y,z)=(B,A,C) at EVERY height, with generator
coordinates still allowed to be signed or zero. No arbitrary pair of marginal
curve points replaces the inherited incidence and descent condition.

The boundary points used for (23) themselves cannot represent a primitive
nonzero Fermat input: x^5/z^7 is then finite, nonzero and different from 1.
The proposed finite counts are complete counts over the specified finite
fields, not a census of K-points or nonboundary points. No exact rank,
saturation, height bound, field/Fermat occurrence, affine/signature exclusion,
new E3/formal/E4/E5 result or Beal verdict follows here. New explicit orders
and their gcd require the entire independent FP243; a D-only checkpoint or
single-key pilot is not the restored full arithmetic result.
