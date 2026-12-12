# T305 — the actual unramified detector and marked component criterion

2026-10-04 UTC. Working E1 proof. Incorporate every statement, scope,
assumption and application clause in the ENTIRE accepted-inputs.json and
input-pins.json bound in source-applicability.md. Failed T302/T304 searches,
their native prefixes and the earlier E0 notes are not premises. There is no
new numerical experiment. Source evaluations below are accepted T290 data.

## 0. Falsifiers and hand pilot, before proof

1. In a symplectic six-space with basis e1,e2,e3,f1,f2,f3, let ker b=<e1>.
   The Lagrangians <e1,e2,e3> and <f1,e2,e3> give image dimensions 2 and 3.
   In both cases the image intersected with the detector kernel has dimension
   2. Two sampled zero-detector directions cannot distinguish the cases.
2. Restriction of xi to E being zero does not remove the ground correction:
   the corrected trace detector is a*o. Values a=o=1 give 1, not 0.
   An odd accepted factor6 valuation of P would falsify our a=0 application.
3. A factor with relative e=2,f=3 has norm valuation 3n, not 6n. For n=1
   these give opposite parity. For ramified E/k, restriction can multiply
   ground valuations by an even number and lose the needed parity.
4. On Phi=Z/2 with tau=1, tbar=1 is not in (tau-1)Phi. On Phi=Z/4 with
   tau=-1, tbar=2 IS in that image. Nonzero specialization does not alone
   decide the component obstruction. The case t=0 must remain included.
5. Finite C2 does not have cohomological dimension 1: the trivial module
   F2 has nonzero H1 and H2. We will solve equations in a COMPLETE finite
   unramified extension, not use a false maximal-unramified completion.
6. A uniformizer is not a norm from an unramified quadratic field extension.
   Algebra norms with even valuations nevertheless need not be Jacobian
   norms, point evaluations, or images of any finite point bank.
7. Degree 2 cannot replace degree 3 for a SINGLE effective representative
   of every genus-three divisor class: the degree-two Abel image is a
   proper theta divisor. This does not disprove generation by sums of
   degree-two classes. Removing W also removes the stated Picard/Brauer
   bridge. Contacts, repeated points and a degree-three closed point are
   allowed; the latter need not split over the chosen quadratic E.
8. Zero bitangent evaluations are not assigned a valuation parity. Use good
   divisors and moving. Hyperflex contact multiplicities must be retained.
   Independent scalars at separate factors do not define the common scalar
   quotient. Neither current failed prefixes nor global nonzero classes
   supply an unproved nonzero local Kummer class.

The hand pilot checks (1) by rank-nullity and U=U-perp, (2) by bilinearity,
(3) by the ideal norm formula, and (4) by the two displayed finite modules.
All checks are symbolic and precede the argument below. They compute no
target field product, new matrix rank, component group or local image.

## 1. Actual objects, absolute sequences and existing comparisons

Treat EACH i=0,1 separately. Use the original-t C273 smooth canonical
genus-three curve C_i and J_i over its OWN K_i=Q(delta_i), delta_i^2=-7,
with every original isomorphism, point and field map. Work at model0 p20
and model1 p21, respectively; both are the own single8 completion k=Q2.
Write D_P=[P-W], D_R=[R-W], D_U=[U-W], D_V=[V-W]. These are the SAME
accepted points and ordered divisors. P is the first/index0 boundary
column, not a zero image. The accepted obstruction values are (1,0,1,0).

For the actual eight-star G_k-set Omega and actual pair set Delta put

    M8=F2^Omega, E8=ker(sum), Q8=M8/<1>, V=E8/<1>=J_i[2],
    T28=F2^Delta/<1>.

All H1 groups below are continuous ABSOLUTE Galois cohomology. Use

    (A) 0 -> mu2 -> M8 -> Q8 -> 0,
    (B) 0 -> V --beta--> Q8 --sum--> mu2 -> 0.

The accepted actual dot/Weil realization gives c=boundary_B(1),
O=boundary_A beta_* and O(x)=x cup c. Identify Br(k)[2] with F2 by the
invariant-bit map 0->0, 1/2->1, not by multiplication by 2 in Q/Z.
Write <x,y> for that Weil-cup bit. The actual c is non-Kummer here.

Let calW=J_i(k)/2J_i(k), let kappa be its Kummer injection, and set

    calW0=ker(O kappa), W0=kappa(calW0),
    L=beta_*(ker O), U0=beta_*(W0).

C377 and C385/C386 give dim calW=4, dim calW0=3, and dim L=6.
Exactness gives ker beta_*=<c> and O(c)=0; the latter follows from
beta_*(c)=0, not from alternation of the entire local H1 pairing.
Local duality makes the Kummer image self-annihilating. Therefore beta_*
is injective on it, and the quotient cup form lambda on L is perfect.
The accepted norm-square cup formula makes lambda alternating. U0 is a
Lagrangian of dimension 3 in this symplectic six-space.

Let A_N=N be the actual degree-eight local OCTAD field. Let A_B be the
ENTIRE degree-28 local BITANGENT algebra, with physical factors F0,F2,F6.
Their (e,f) over k are (4,3),(4,1),(2,6). These are completions of the
degree-56 absolute bitangent field, not of the degree-16 octad field.
Every eta in L has a lift X in N*/N*2 with Norm_(N/k)(X) square. The
actual pair product Phi(X)_{ab}=X_a X_b defines

    b:L -> A_B*/(k* A_B*2), eta |-> [Phi(X)].             (1)

Changing X to dXY^2 changes Phi by d^2 Phi(Y)^2, so (1) is well-defined
and linear. The scalar-square quotient injections j_N and j_B follow
from the permutation-module sequences modulo constants. The square-root
cocycle identifies j_B b with the actual incidence map on cohomology.

C296/T251, C331 and C368 give the geometric comparison on ALL local
Jacobian classes, using the rational W. In particular

    epsilon|calW0=b beta_* kappa.                       (2)

This ALL-J comparison is a hypothesis supplied by the actual geometry;
it is not inferred from an abstract eight-star module alone.

On the SAME eleven norm-kernel coordinates the accepted maps satisfy
M=coord b rho and z^t F z'=lambda(rho(z),rho(z')) for EVERY z,z' in F2^11.
The complete accepted ranks are rank F=6 and rank M=5. Thus rho is onto,
rad F=ker rho, and ker b is a line. C385/C386 identify its nonzero element
as

    k0=rho(80),                                       (3)

where 80 is the packed eleven-vector in the fixed g0,...,g10 convention.
The representative is not asserted Kummer. Define I=b(U0)=epsilon(calW0).

## 2. Universal symplectic detector and its two alternatives

For ANY symplectic six-dimensional F2-space (L,lambda), ANY linear b with
ker b=<k0> a nonzero line, and ANY Lagrangian U0 of dimension 3, define

    chi:b(L) -> F2, chi(b(x))=lambda(x,k0).             (4)

It is well-defined: replacing x by x+k0 changes the value by
lambda(k0,k0)=0. It is nonzero by perfectness and k0!=0. Rank-nullity
gives dim b(U0)=3-dim(U0 intersect <k0>). Since U0=U0-perp,
lambda(-,k0)|U0 vanishes exactly when k0 belongs to U0. Consequently

    dim I=2 iff k0 in U0, and then chi|I=0;
    dim I=3 iff k0 notin U0, and then rank(chi|I)=1;
    dim(I intersect ker chi)=2 in BOTH cases.          (5)

Thus any two independent certified images in I with chi0 span this last
subgroup, not necessarily I. A certified image in I with chi1 forces the
second alternative. No finite sample of zero values forces the first.
Apply (4)--(5) to EACH own actual setup of section 1.

## 3. Matching fields, unramified base change and the actual block class

Put E=k(eta), eta^2+eta+1=0, tau(eta)=-1-eta. It is the unramified
quadratic extension, corresponding to the ground class [5]. The quartic
matching field Hm=F2 embeds in N by the actual two-to-one map from a star
to its matching edge (C368 section 7). Its relative (e,f)=(4,1); N has
(e,f)=(4,2). The whole C366 ground square restriction kernel for N is
exactly <[5]>. The field Hm does not contain E because its residue degree
is 1. Therefore

    k*/k*2 -> Hm*/Hm*2 is injective.                   (6)

The unique unramified quadratic subfield of N is E. Since Hm is totally
ramified, Hm intersect E=k, and [Hm E:k]=8=[N:k]; hence

    N=Hm E.                                           (7)

This uses actual field inclusions and ramification, not degree equality
alone. The two E-components of N tensor_k E are degree-four fields.

Restriction E*/E*2 -> N*/N*2 is also injective. Indeed, if a in E* is
square in N, (7) gives Norm_(E/k)(a)=Norm_(N/Hm)(a), square in Hm and
therefore square in k by (6). Write this norm as s^2. Hilbert90 yields
a=d u^2 with d in k*, u in E*: apply it to a/s of norm 1 to get
a/s=u/tau(u), then d=s/Norm(u). This elementary step includes a/s=-1:
use a nonzero trace-zero u; otherwise u=1+a/s suffices. As d is square
in N, its ground class is 1 or [5], both square in E. Hence a is square
in E. The same argument applies to the other E-embedding of N.

Under G_E the eight stars therefore form two four-element orbits A,B,
and the common quadratic-character restriction kernel of their two fields
is zero. For clarity, an invariant [v] in V has gv-v=chi_v(g)*1 for a
quadratic character killed by both orbit stabilizers. The character must
be zero by the preceding injection. Thus v is constant on each orbit,
and quotienting the two orbit indicators by their sum gives

    V^(G_E)=<t>, t=[1_A]=[1_B]!=0.                    (8)

This is the relevant case of the accepted eight-star invariant argument.
The full G_k action interchanges the blocks or preserves them, so t is
fixed by G_k and is an actual rational element of `J_i[2](k)`. No rational
star or rational contact point is asserted.

## 4. The explicit unramified cocycle and its incidence kernel

Let chi_E:G_k->F2 be the quotient character and define

    xi_g=chi_E(g)*t.                                  (9)

It is a continuous cocycle. If it were a coboundary gv-v, its restriction
to G_E would force v in V^(G_E)=<t>, which is fixed by G_k; this would
make the coboundary zero. Hence xi!=0, whereas Res_(E/k) xi=0.

Lift t to f=1_A in E8. Then gf=f+chi_E(g)*1. The lift
z_g=chi_E(g)f of beta_*(xi) has coboundary

    dz(g,h)=chi_E(g)chi_E(h)*1.

Therefore O(xi)=chi_E cup chi_E. In the accepted Q2 squareclass basis
this is the Hilbert bit (5,5)=0 (T276v2 section 3); equivalently -1 is
a unit norm from the unramified quadratic field. Thus

    O(xi)=0.                                          (10)

This computation is not a claim that the full H1 Weil-cup form alternates.

Let y be the indicator, in F2^Delta, of the six pairs internal to A.
If g swaps A,B, then gy-y is the union of the pairs internal to A and B.
Modulo the all-pair constant, that union equals the cross-block indicator,
which is the incidence image of t. If g preserves the blocks the difference
is zero. Thus in T28 the incidence image of beta_*(xi) is the coboundary
of [y]. Injection j_B in (1) proves b(beta_*(xi))=0.

Also c_E=Res c is nonzero: the two G_E-star orbits both have even size,
so the accepted odd-orbit criterion gives nonzero boundary_B(1). One can
see this directly: an invariant odd-weight class in M8/<1> cannot be
swapped with its complement, as that would force weight4; an invariant
odd representative cannot be a union of even orbits. Since Res xi=0,
xi differs from c. Exactness ker beta_*=<c>, together with xi!=0, now
gives a nonzero element beta_*(xi) in the already identified line ker b:

    beta_*(xi)=k0=rho(80).                             (11)

The lift xi is a cohomology class, not yet a Kummer class. In particular
Res k0=0 does not by itself settle any Kummer membership.

## 5. True descent, every divisor class and the signed factor6 parity

The twelve pairs internal to A or B form a G_k-invariant subset. The
complete actual pair orbit sizes are 4,12,12, so this subset is one orbit
of size12. Its stabilizer fixes its block and thus lies in G_E. Its field
therefore contains E. Of the two actual degree12 fields, only physical6
has even residue degree; physical0 has f=3. The internal-pair field is
exactly F6. Under E its two components correspond to the six pairs in A
and in B, each with relative (e,f)=(2,3).

Let Theta be the ACTUAL rational even theta class identified in C331, and
let Hh be any canonical hyperplane divisor. For every geometric pair,
the line ell_ab cuts 2D_ab, including multiplicities at hyperflexes, and
[D_ab-Theta]=[e_a+e_b]. Hence the degree-zero divisor over E

    T_A=sum_(pairs in A) D_ab - 3Hh

has class t: 6Theta-3K_C=0, and every vertex in A occurs in three of the
six pairs. Choose the lines from the accepted universal F6-valued line
and its E-conjugates. If h cuts Hh, the function

    f_A=(product_(pairs in A) ell_ab)/h^6

satisfies div(f_A)=2T_A. The product is over the full E-orbit, so it is a
function over E. Equivariant rescaling changes it by a nonzero constant,
which does not change its degree-zero squareclass evaluation.

The rational W removes the Picard/Brauer obstruction. More explicitly,
Br(k)->Br(C_i) is split by W, and the Picard descent exact sequence then
represents t by a k-rational degree-zero divisor T. It may be moved away
from any chosen finite divisor support. Since 2[T]=0, there is f_t in
k(C_i)* with div(f_t)=2T. For an arbitrary class D in J_i(k), choose a
rational degree-zero representative Z that is good for the bitangent
evaluation and f_t. Such representatives exist by the ALL-J/moving bridge
C296; no support-degree bound is imposed in this step.

Published BPS Definition6.2 and Proposition6.4, pp14--16, applied with
n=2, Delta=Spec(k) and the line bundle O(T), identify

    [f_t(Z)] = e_t(kappa(D)) in k*/k*2,                (12)

where e_t:V->mu2 is Weil pairing with t. Closed-point evaluation in (12)
includes residue-field norms and signed divisor multiplicities. Changing
T by a principal divisor multiplies f_t by a square and a constant;
the constant evaluates to 1 on degree zero.

Over E the divisors T_A and T_E have the same actual Picard class. Thus
T_A-T_E=div(g) and f_A=d f_t g^2 for d in E*. Moving T and Z as needed
makes the evaluations legitimate. The constant again cancels, giving

    [f_A(Z_E)]=Res_(E/k)[f_t(Z)] in E*/E*2.             (13)

Use the SAME h in the bitangent functions ell/h, and let rho(Z) be their
evaluation in A_B*. Evaluation on closed points commutes with finite
etale norms; this follows by multiplying over all embeddings, including
all factors of tensor products. The six functions in f_A are precisely
the F6/E norm orbit. Consequently

    f_A(Z_E)=Norm_(F6/E)(rho(Z)_6).                    (14)

If other projective normalizations are used, their common h-ratio enters
with exponent6 and changes (14) only by a square. No independent scalars
at separate factors are introduced.

Write n6(Z)=v_(F6)(rho(Z)_6), a finite SIGNED integer. The norm valuation
formula uses relative residue degree3, and E/k is unramified, so (13)--(14)
give

    v_k(f_t(Z)) = 3 n6(Z) modulo 2.                   (15)

Cup product with the unramified quadratic character is valuation parity.
For k=Q2 this follows directly from the accepted (-1,2,5) Hilbert matrix:
only the valuation generator2 pairs nontrivially with5. Bilinearity with
the rational torsion t and (9),(12) therefore prove

    <kappa(D),xi> = n6(Z) modulo 2                     (16)

for EVERY D in J_i(k)/2J_i(k).

There is also an intrinsic parity map on the entire fake target: squares
change v_(F6) by an even integer, and a ground scalar changes it by
e(F6/k)v_k(a)=2v_k(a). Thus (16) is independent of representatives,
hyperplane choices and moving. An initially vanishing line evaluation
requires a good moved divisor; its zero is not assigned a finite valuation.
The proof covers all signed divisor combinations and all local classes,
not only differences of named rational points. It does not claim that a
good representative can always retain degree at most3.

For D in calW0, (11) and the quotient pairing give

    chi(epsilon(D))=<kappa(D),xi>.                    (17)

Only epsilon(D) in I is used in (17); no extension of chi from b(L) to
unrelated cohomology or fake classes is required.

The finite values now used are OLD, completely accepted C370/T290 data.
In its full-checker/output/partial directory, records
normalization-j-6-i.json, j=3,4,5,6 and i=0,1, have names rho0,...,rho3.
T290 protocol section 5 binds these to D_P,D_R,D_U,D_V and their original
own point/line values. The records give, in EACH model separately,

    (n6(D_P),n6(D_R),n6(D_U),n6(D_V))=(-2,0,0,0),
    all four stored valuation_parity fields are 0.    (18)

The whole T290 certificate, its exact normalization identities, and the
source-model associations remain the finite premise. These are not values
from a failed T304 prefix. In particular

    a=<kappa(D_P),xi>=0.                              (19)

## 6. ALL corrected unramified Jacobian traces and the exact plane

For EVERY D in J_i(E)/2J_i(E), Kummer connecting maps commute with trace,
and local Weil cup satisfies projection/corestriction:

    kappa_k(Tr D)=Cor_(E/k) kappa_E(D),
    <Cor x,y>_k=<x,Res y>_E.                          (20)

These are the actual comparisons in C346/C390; the second identity uses
inv_k(Cor z)=inv_E(z), with NO degree factor. Restriction of Brauer
invariants instead multiplies by [E:k]=2. Define

    o=O_k(kappa_k(Tr D)), A=Tr D+o D_P.

Since O(kappa D_P)=1, A belongs to calW0. Equations (17),(20) retain the
ground correction term before specialization:

    chi(epsilon(A))
       =<kappa_E(D),Res xi>_E+o <kappa(D_P),xi>
       =o a=0.                                       (21)

We used Res xi=0 and then the independently established a=0. Correcting
upstairs or dropping the SAME ground D_P term would not prove (21).

All original B0 slots D_R,D_P+D_U,D_V have obstruction zero. Equations
(16),(18) show their chi values are zero. Their accepted rank-one fake
span is retained even though the three images coincide. Therefore B0
and ANY collection of the corrected traces (21) lie in

    S0=I intersect ker chi, dim S0=2.                  (22)

Two independently certified images in S0 span S0. They prove neither
dim I=2 nor injectivity of epsilon on calW0. Conversely, a rank-three
mixed rational/unramified-trace span in I requires at least one of its
rational corrected additions to have chi1; it need not be the last
addition. This structural restriction does not preclude the separate
rank-two all-three-whole-H exclusion branch. There is no assertion that
traces alone span S0 or that any specified finite bank finds such images.

## 7. Universal finite unramified component criterion

Here A is ANY abelian variety over ANY finite extension k/Q2, E/k is its
unramified quadratic extension, G=<tau>, and t is ANY element of `A[2](k)`,
including zero. Let R=O_k, R'=O_E, residue fields Fq and Fq^2. Let calA
be the Neron model, calA0 its open identity-component subgroup, and Phi
the geometric component group of its special fibre. Write tbar for the
specialization in Phi(Fq)[2]. Unramified base change preserves the Neron
model and its identity component. On Phi(Fq^2), tau is residue Frobenius.

First prove the needed finite cohomology directly. Let
U=calA0(R'), U1=ker[U->calA0(Fq^2)], and Um the formal congruence
filtration for m>=1. Smoothness gives surjectivity of reduction and
the G-equivariant graded descriptions

    Um/U_(m+1)=Lie(calA0_Fq) tensor_Fq Fq^2.            (23)

A uniformizer of k is also a uniformizer of E. G acts trivially on the
Lie coefficients over Fq and by Frobenius on Fq^2. On each additive
graded piece trace 1+tau is onto the invariant part and
ker(1+tau)=im(tau-1), including characteristic2. These identities follow
from the separable finite-field trace and equal dimensions (or a normal
basis); no division by2 is involved.

They imply norm surjectivity U1->U1^G by successive correction: lift a
trace preimage of the target in the first graded piece, subtract its
group norm, and repeat in progressively deeper pieces. The sums converge
in the complete ring R'; continuity gives an exact solution. Similarly,
for x in U1 with x+tau x=0, its leading graded term lies in the trace
kernel. Subtract (tau-1)y at that layer and repeat. The convergent sum
solves x=(tau-1)y exactly. Hence

    H1(G,U1)=0, H2(G,U1)=0.                            (24)

Let G0=calA0_Fq, a smooth connected commutative algebraic group. Lang's
theorem gives H1(G,G0(Fq^2))=0 explicitly: if x+tau x=0, choose y over
Fqbar with (Fr_q-1)y=x; then (Fr_q^2-1)y=0, so y is already over Fq^2.
For any finite G-module M, elementary counting gives
|ker(1+tau)/im(tau-1)|=|M^G/(1+tau)M|. Thus H2 of this finite group of
points also vanishes. Lifting a solution from the special fibre and
then using (24) proves

    H1(G,U)=H2(G,U)=0.                                (25)

This proof uses completeness ONLY for the finite extension R'. It does
not identify the maximal unramified ring R^un with its m-adic completion.
Milne's 2006 book Proposition I.3.8, pp46--47, and its addendum revised
2025-10-26, pp2--3, are consistent with this finite argument; the original
last H2 limit paragraph is corrected by that addendum and is not used here.

Every Fq^2-rational component is a torsor under G0 and has a rational
point by Lang; smooth Hensel lifting makes the component map onto. The
Neron property therefore supplies the exact G-module sequence

    0 -> U -> A(E) -> Phi(Fq^2) -> 0.

By (25), reduction induces the natural isomorphism

    H1(G,A(E)) = H1(G,Phi(Fq^2)).                      (26)

This is also the finite consequence of corrected Milne I.3.8: apply its
maximal-unramified comparison over k and E and identify the two kernels
of restriction by inflation-restriction. In particular we never assign
cohomological dimension1 to the finite group G=C2.

Let chi_E be the quotient character. The image of chi_E*t in H1(k,A)
is the inflation of the cocycle tau|->t in H1(G,A(E)). Inflation is
injective by the absolute inflation-restriction sequence. Kummer
exactness and (26) therefore give the full equivalences

    chi_E*t belongs to kappa_k(A(k)/2A(k))
    iff t=(tau-1)Q for some Q in A(E)
    iff tbar in (tau-1)Phi(Fq^2).                      (27)

Indeed t+tau t=2t=0, so the cocycle and its component class are defined.
The equivalences include t=0, arbitrary reduction type and arbitrary
ramification of k/Q2; E/k itself must be unramified. Good or semistable
reduction is not assumed. In particular t in A0(k) suffices. A nonzero
tbar can still be a coboundary, as the Z/4 example shows.

## 8. The actual marked-component test and the alternate lift

Apply (27) to EACH actual single8 J_i, with t from (8) and xi from (9).
The only two lifts of k0 under beta_* are xi and xi+c. Both have O=0,
but (19) and O(kappa D_P)=1 give

    <kappa D_P,xi>=0, <kappa D_P,xi+c>=1.

The local Kummer image is isotropic, so xi+c is NOT Kummer. Thus k0 is
in U0 exactly when xi is Kummer; there is no untested alternate lift.
Combining (5) and (27) yields

    dim I=2 iff tbar in (tau-1)Phi(F4),
    dim I=3 iff tbar notin (tau-1)Phi(F4).              (28)

A future positive component certificate may prove t in J_i^0(k), or
produce an actual marked component y over F4 with (tau-1)y=tbar.
A negative certificate must prove nonmembership using the correct
component group, Frobenius action and specialization of THIS t.
An unmarked graph, group order alone, or a different torsion class is
insufficient. Odd order of Phi(F2) would be a sufficient positive test,
but is not known here. No such group/action/specialization is computed.
C328's good reduction outside 2,3,5,7 does not supply a dyadic premise.

## 9. Algebra norms do not resolve the Jacobian detector

For EVERY eta in L choose the norm-square octad representative X from
section 1 and put zeta=Phi(X) in A_B*. The matching component satisfies

    Norm_(Hm/k)(zeta_2)=Norm_(N/k)(X).

C368 proves ker Norm_(Hm/k)=image(k*/k*2) in Hm*/Hm*2: restriction (6)
has rank3, local norm/restriction are adjoint under perfect Hilbert cup,
and the quartic squareclass space has dimension6. All scalar classes are
in the norm kernel, so dimensions give equality. Thus zeta_2 is scalar
times a square. Its signed valuation n2 is even because e(Hm/k)=4.

Every vertex occurs in seven pairs, giving the exact identity

    Norm_(A_B/k)(Phi(X))=Norm_(N/k)(X)^7.

Writing nj=v_(Fj)(zeta_j), the product norm valuation is
3n0+n2+6n6. It is even, hence n0 is even as well. These statements
hold for every element of b(L), before any Kummer or global condition.

For F0 and F2 the residue degrees are odd, so Fj E/Fj is unramified
quadratic. Such a field norm has image exactly the elements of even
valuation: residue-unit norms are onto over finite fields, principal
unit norms are onto by successive trace corrections, and a uniformizer
has norm its square. The argument includes all negative valuations.
For F6, E is already contained in F6, and F6 tensor_k E=F6 times F6;
the product norm is onto, for example by zeta6=(zeta6)*1. Therefore

    every class in b(L) has a representative in
    Norm_((A_B tensor_k E)/A_B)((A_B tensor_k E)*).      (29)

The representative zeta is fixed using the SAME common scalar convention;
no independent factorwise quotient is substituted. Formula (29) is an
algebra norm statement. It neither produces a Jacobian preimage nor
identifies any of its factors with a point evaluation. In particular it
does not contradict the proper detector restriction (21)--(22), and gives
no norm-surjectivity or point-generation theorem for J_i.

## 10. Complete theoretical degree-at-most-three trace scope

Let C/k be ANY smooth projective geometrically integral genus-three curve
over a characteristic-zero local field, with ANY W in C(k). For EVERY
a in J(k), W splits Br(k)->Br(C), so a is represented by a degree-zero
line bundle calL over k. Riemann--Roch over k gives

    h0(calL(3W))-h0(omega_C tensor calL^-1(-3W))=1.

A nonzero k-section therefore gives an effective k-divisor D of degree3
with a=[D-3W]. Write D=sum m_j x_j with distinct closed points x_j,
positive integer multiplicities m_j and d_j=[k(x_j):k]. Then
sum m_j d_j=3, each d_j<=3, and characteristic zero makes the extensions
separable. With Q_j the associated k(x_j)-point,

    a=sum_j m_j Tr_(k(x_j)/k)[Q_j-W_(k(x_j))].         (30)

This holds in J(k), not only modulo2, and includes arbitrary negative
original classes a; effectiveness is a property of D after adding 3W.
It is precisely the applicable case of published BPS Hypothesis11.1 and
Lemma11.2(b), pp39--40. The characteristic condition concerns k, not its
residue field, so k=Q2 is included.

For EACH actual setup, all traces over ALL extensions of degrees1,2,3
therefore generate J_i(k)/2. The linear projection
x|->x+O(kappa x)D_P maps that entire group onto calW0 and is the identity
on calW0. Applying it to (30), and then epsilon, proves that all such
corrected traces span calW0 and I respectively.

This known source application asserts no generation by rational points
alone or by the single chosen quadratic extension. The effective divisor
may have contacts or repeated points. General moving/divisor evaluation
is available, but (30) does not promise noncontact degree<=3 representatives
for the currently selected evaluator. No extension list, field computation,
point-bank coverage or evaluation certificate over every extension is
supplied. C390 certifies its specified unramified quadratic setting; it
does not automatically verify the additional extensions required by (30).

## 11. Entire inherited scope and unchanged bounds

All statements and scopes of the whole accepted ledger remain literal
premises. For BOTH own original curves retain FULL usual all-place Sel2,
T_i=Sel2 intersect ker O and its SAME injective eleven-coordinate image
T0_i, with

    1<=dim T_i=dim T0_i<=4,
    4<=rank J_i(K_i)<=dim FULL Sel2=3+dim T0_i<=7.

C388/C389's ENTIRE necessary64 domains and three possible dimension-four
spaces [20957,55131,77470], with all original bases and images, remain.
The present proof computes no new component datum, image coordinates,
local point, bank result, necessary filter, actual dimension2/3, global
rank or improved bound. It does not turn a whole-space exclusion into
individual-vector exclusion or require smaller spaces to extend to a
recorded survivor. Passing is not global or local realization.

Retain EVERY permitted support S and its Pic-H2-Brauer/cohomology/ideal-unit
domains, absolute versus supported groups, ALL Kummer classes, original
maps and EVERY fibre/extension, signed primitive nonzero inputs, ALL SIX
systems, BOTH norms of the SAME element, reverse-Fermat-FIRST, ANY equipped
or radical presentation, signed/zero coordinates where permitted, proper
b6 order and BOTH traces, original local7 branches with separate zero,
SAME embedding and EVERY height. S* is the complex place plus EXACTLY the
five finite ground primes above210, with all twelve octad primes. The
T264 constructive range remains 0<abs(z)<=200000 and
0<abs(x^5)<2abs(z)^7. No arbitrary-extension global bound, GRH, finite E2,
formal E3+, exact rank, Fermat/signature exclusion or Beal verdict follows.
