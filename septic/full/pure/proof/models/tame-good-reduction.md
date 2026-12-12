# T267 working proof — actual good reduction and complete support outside 210

2026-10-02. Working E1 only. All 50 complete current statement AND scope
records in accepted-inputs.json are retained. The first 48 equal the entire
T266 input ledger; C326/C327 are added without altering old records. This
proof uses accepted exact inputs, not historical reruns. No numerical
experiment, new unit/class-group computation or formal proof is asserted.

## 1. Fixed objects, inherited scope and the smallest failure test

Write K=Q(delta), delta^2=-7, with the literal oriented embedding of C271.
Let mathcal L be the actual splitting field of 15T^7-35T^6+21T^5-t.
C271 gives exact constants K and geometric Galois group A7, the two literal
subgroups M_i of order168, each with A7 conjugacy class of size15, and the
actual fixed fields mathcal L^M_i. Their smooth projective curves Y_i have
degree15 over the SAME t-line, genus3 and precisely branch values0,1,infinity.
C273 gives the OWN K-isomorphisms psi_i:Y_i -> C_i and T_i psi_i=pi_i.
Here C_i is the entire actual canonical quartic, including all projective
points and map poles, not an arbitrary curve with the same passport.

For EACH i use its actual Jacobian J_i, rational point W, full bitangent
field L_i/K of degree28 including hyperflexes, and the full epsilon_i map
of C320. These L_i are number fields, not the function field mathcal L.
They have absolute degree56, signature(0,28), and the own C288 isomorphisms
to F=Q[alpha]. No field or arithmetic form is replaced.

The omitted-automorphism hypothesis is tested BEFORE the new inference.
Over Q13, a primitive cube root of unity exists (a simple root of
Z^2+Z+1 modulo13 lifts). The cover

    E: y^2=13(x^3-1),       t=x^3

has degree6 with geometric group C3 x C2 and branch0,1,infinity, with
disjoint integral branch sections and residue characteristic prime to6.
It is geometrically the good cover y^2=x^3-1, yet its actual elliptic curve
has bad reduction. Indeed X=13x,Y=13y gives Y^2=X^3-13^3, whose discriminant
is -432*13^6. Its valuation is6. Any Weierstrass change over Q13 changes
the discriminant valuation by an integer multiple of12; hence there is no
unit-discriminant Weierstrass model, which good elliptic reduction would
require. The point at infinity is rational in both forms. Thus good
geometric cover data, even with a rational point, do not alone prove good
reduction of every arithmetic form. Its nontrivial cover automorphisms are
the precise hypothesis our next argument must exclude.

## 2. Both geometric cover automorphism groups are trivial

For EACH i, orbit-stabilizer in A7 gives

    |N_(A7)(M_i)| = |A7|/15 = 2520/15 = 168 = |M_i|.

Since M_i is contained in its normalizer, N_(A7)(M_i)=M_i. For a finite
Galois extension E/k(t) with group G and subgroup H, every k(t)-automorphism
of E^H extends to E: extend its field embedding to a separable closure and
use normality of E/k(t). The extending elements are exactly those in N_G(H),
and two have the same restriction exactly when they differ by H. Thus

    Aut_(k(t))(E^H) = N_G(H)/H.

Apply this over an algebraic closure of K to the actual regular splitting
field and the two accepted subgroups. The equivalence between smooth
projective curves and their function fields, with t fixed, gives

    Aut_(P1_Kbar)(Y_i)=1,       Aut_(P1_Kbar)(C_i,T_i)=1.       (1)

This is the group of COVER automorphisms, not a claim about all automorphisms
of the bare curve. These statements persist over an algebraically closed
extension such as K_vbar: the geometric splitting-field cover and its
connected components remain geometrically integral, and the same finite
Galois extension/action and fixed subgroups survive constant extension.
Equivalently, the finite characteristic-zero scheme of cover isomorphisms
has the same geometric points after enlarging an algebraically closed field.

The geometric monodromy of each degree15 cover is the image of A7 on its
cosets of M_i, so its order divides2520=2^3*3^2*5*7. This divisibility is
all that is required; no separate faithfulness or group computation is used.

## 3. Source hypotheses and descent to the actual arithmetic form

Use Flon, published2001, Section5.5 and Theorem5.7 on printedp115, together
with Definitions1.1,2.1,2.2,4.1 and Sections3.2,5.3. The exact version,
PDF bytes and applicability are in source-applicability.md and input-pins.
The notation (G-)cover includes ordinary non-Galois covers. Isomorphisms
fix the target P1, hence its coordinate t. Good integral models have smooth
projective relative source and geometrically irreducible fibres.

Take Flon's base number field to be OUR K. His Section5.5 requires that the
branch divisor be defined over that field; it need not be its smallest field
of definition. Since each actual cover is already defined over K, every
sigma in Gal(Qbar/K) preserves its geometric cover class. By Definition2.2
its relative field of moduli M is therefore exactly K. There is no assertion
that the absolute field of moduli is Q, or that the cover descends to Q.

Fix ANY finite place v of K with residue characteristic p outside{2,3,5,7}.
The group order condition in Definition4.1 holds by the divisibility above.
On P1_(O_(K_v)), the sections0=[0:1],1=[1:1],infinity=[1:0] are disjoint
in every fibre. Their sum is a relative smooth Cartier divisor: it is the
disjoint union of three copies of Spec O_(K_v). Thus v is a good place.

Theorem5.7 gives a good integral cover model over O_(M_v)=O_(K_v) whose
generic fibre f'_i is geometrically isomorphic to the actual cover. In
particular its source is smooth and projective, hence proper, over O_(K_v).
This theorem gives a model over K_v itself, not only over its maximal
unramified extension or a further ramified extension.

To identify the actual form, let h:C_i,K_vbar -> C'_i,K_vbar be a geometric
isomorphism over P1_K_vbar. It exists by the meaning of model. For EVERY
sigma in Gal(K_vbar/K_v), sigma(h) is another such isomorphism, since both
covers are K_v-defined. Their ratio is a cover automorphism, so (1) forces
sigma(h)=h. Morphisms of these finite-type projective varieties are defined
over a finite extension; Galois descent of the invariant morphism gives an
isomorphism over K_v. Its inverse descends as well. Consequently the good
integral cover, together with this generic identification, is a model of
the ACTUAL C_i,T_i. This applies separately for BOTH i.

We have proved the whole universal local claim:

    for each i and every finite v with p outside{2,3,5,7},
    (C_i,T_i) has a good tame fixed-target model over O_(K_v).          (2)

The accepted own psi_i transports the same conclusion to Y_i,pi_i.
The identification preserves t, hence every original fibre parameter eta.
It makes no new K-isomorphism between the two covers. No twist, Mobius
change, coefficient orientation change or branch relabelling is introduced.
Existence of these smooth proper models does not imply that the displayed
plane equation Q_i has smooth reduction in its existing coordinates.

## 4. Good Jacobian reduction and complete all-place support

For the smooth projective relative curve in (2), the relative degree-zero
Picard/Jacobian scheme is an abelian scheme, with generic fibre the actual
J_i. This is Milne, Jacobian Varieties, corrected2021-06-12, Theorem8.1 and
the smooth-family discussion onpp27–28; compare Corollary12.3p39. Thus J_i
has good reduction at EVERY v in (2). The special fibre of its abelian
scheme is geometrically connected. The abelian scheme is its Neron model,
so its component group is trivial and its Tamagawa number is1. BPS's proof
of Corollary10.6 also explicitly uses this good-reduction implication.

Let S* consist of the single complex place and EVERY K-prime over210.
Fix ANY finite S containing S*. Let S_K be its finite primes, S_i all
primes of L_i above them, s_K=#S_K and s_i=#S_i. Each count is an unweighted
count of prime ideals. For F=K,L_i define

    F(2,S) = {[ell] in F^*/F^{*2}: ord_w(ell) even for every w outside S_F}.

Define L_tilde_i(2,S) inside L_i^*/(K^*L_i^{*2}) by the existence of a
representative ell and a fractional K-ideal a such that

    ord_w(ell)+e(w/v)ord_v(a)=0 mod2                         (3)

for EVERY v outside S_K and EVERY w over v. Negative valuations and
fractional ideals are allowed. Replacing ell by c*u^2 replaces a by
a*(c)^(-1), so the definition depends only on the fake class.

Define Sel_fake_i by the FULL BPS Definition9.3: localization lies in
im epsilon_(i,v)(J_i(K_v)/2J_i(K_v)) at EVERY place v. The actual rational
W ensures the global and every local all-Jacobian domain via Lemma10.2(i);
we do not substitute named points or the subgroup they generate.

For every v outside S, residue characteristic is odd and both Tamagawa
numbers for A=J_i, phi=[2] are1 by (2). Thus all of Proposition9.2's bad
places are in S. Lemma7.1 and Lemma10.5(a) give an unramified local image;
Proposition7.2 identifies the corresponding fake support with (3).
Equivalently Theorem10.9(a) with T empty gives the second inclusion below.
Functoriality of global evaluation under localization gives the first:

    epsilon_i(J_i(K)/2J_i(K)) subset Sel_fake_i
                              subset L_tilde_i(2,S).        (4)

The published BPS version and exact locators are retained in the source
memo. These are general-number-field statements, not the algorithm
restricted to Q later in that paper. Equality with a finite tested local
intersection or a computed Selmer group is not inferred. The complex
place is included and contributes no additional parity/sign condition.

This replaces the good-reduction premise in C320 by (2). It does not infer
curve good reduction from bitangent-field unramification. D_plane is now
unnecessary in the minimum support; its previous finite identity and all
historical results remain intact.

## 5. The whole scalar and unit/class2 arguments for every new S

C320's scalar-injection argument does not depend on S. Its absolute Galois
cohomology sequence of0->mu2->Res_(L_i/K)mu2->E_i^vee->0 has preceding
H0(K,E_i^vee)=0 by C318/C319. Therefore Kummer and Shapiro give injection
K^*/K^{*2}->L_i^*/L_i^{*2}. Explicitly EVERY scalar c square in L_i is
already square in K; there is no quadratic intermediate extension of K
inside L_i. This is not injectivity of epsilon_i.

C313 gives O_K=Z[omega], omega=(1+delta)/2, and the PID property. Inclusion
of scalars takes K(2,S) into L_i(2,S), since ord_w(c)=e(w/v)ord_v(c),
and is injective as just proved. The quotient map from L_i(2,S) lands in
(3) with a=O_K. Given any class in (3), principalize a=(c). Then c*ell
has even valuations outside S_i and gives a lift from L_i(2,S); this proves
surjectivity including fractional adjusting ideals.

For the kernel, write a fake-trivial ell=c*u^2. Since S contains EVERY
K-prime over210, C292 gives e(w/v)=1 for every w over every v outside S.
Then even ord_w(ell) implies even ord_v(c), so c belongs to K(2,S).
The reverse inclusion is immediate. Hence the ENTIRE short exact sequence

    0 -> K(2,S) -> L_i(2,S) -> L_tilde_i(2,S) -> 0          (5)

holds for every new permitted S. This uses field unramification precisely
for reverse scalar parity, not for the earlier curve claim.

For A=O_(F,S), unique factorization of fractional ideals sends [ell] in
F(2,S) to [b] with (ell)=b^2. Multiplying by a square changes b by a
principal ideal. Every ideal2-class has principal square; its generator
supplies a preimage. The kernel consists exactly of A-units modulo squares,
and a unit square in F has an A-unit square root. Thus

    0 -> A^*/A^{*2} -> F(2,S) -> Cl(A)[2] -> 0.            (6)

This is BPS(17), also the elementary C320 proof. The S-class group is a
quotient of the finite ordinary class group. Dirichlet's S-unit theorem
gives rank r1+r2+#S_F-1. The finite cyclic roots of unity have even order,
so their square quotient has dimension1. We retain that contribution
without claiming mu(L_i)={+1,-1} or that -1 generates its square quotient.
For c_i(S)=dim_F2 Cl(O_(L_i,S))[2], signatures(0,1),(0,28) and K's PID give

    dim K(2,S)=1+s_K,
    dim L_i(2,S)=28+s_i+c_i(S),
    dim L_tilde_i(2,S)=27+s_i-s_K+c_i(S).                  (7)

This proves finiteness and the whole dimension, including every ideal2-class.
C319 bounds dim ker epsilon_i by1; C280 gives J_i(K)[2]=0. Mordell-Weil
finite generation and (4) imply, for EACH i and EVERY such S,

    rank J_i(K) <= 28+s_i-s_K+c_i(S).                     (8)

No numeric value of c_i(S) or numeric upper rank has been obtained. Complete
S-unit and S-class2 information with principalizations is still needed to
construct the supported group. A list of known units is insufficient.

## 6. Entire minimum support and its exact specialization

Now take S=S*. Put omega=(1+delta)/2, whose polynomial is Z^2-Z+2, and
name the five K-primes

    q_(2,0)=(2,omega), q_(2,1)=(2,omega-1),
    q_3=(3), q_5=(5), q_7=(7,omega-4).

They are EVERY prime over210. Indeed O_K=Z[omega] is the whole integer
ring; reduction of its defining polynomial modulo2 is Z(Z-1), modulo3
and5 is irreducible (discriminants2 and3 respectively are nonsquares),
and modulo7 is (Z-4)^2. Quotient-ring prime correspondence gives exactly
these2,1,1,1 primes. This also agrees with both complete C325 contractions.

Let P_(i,p,j) be the prime of OWN L_i obtained via its C288 isomorphism
from the labelled p-component j of the whole C324/C325 aggregate. For
p=2 use j=0,...,6; p=3 use0,...,8; p=5 use0,...,10; p=7 use0,...,6.
Their union is EXACTLY S_i, with no other rational primes required. The
entire actual residue maps, e,f and contractions remain in that accepted
aggregate, not replaced by sampled primes or merely a splitting multiset.

| K-prime | Labels in model0 | Labels in model1 | Number over that prime |
| --- | --- | --- | --- |
| q_(2,0) | 0,2,6 at2 | 1,3,4,5 at2 | 3 and4 respectively |
| q_(2,1) | 1,3,4,5 at2 | 0,2,6 at2 | 4 and3 respectively |
| q_3 | all0,...,8 at3 | all0,...,8 at3 | 9 for each model |
| q_5 | all0,...,10 at5 | all0,...,10 at5 | 11 for each model |
| q_7 | all0,...,6 at7 | all0,...,6 at7 | 7 for each model |

Thus s_K=5 and BOTH s_i=7+9+11+7=34. Since localizing at all primes over
an integer is the same as inverting that integer,
O_(K,S*)=O_K[1/210] and O_(L_i,S*)=O_(L_i)[1/210]. Set
c_i=dim_F2 Cl(O_(L_i)[1/210])[2]. Substitution into the FULL formulas gives

    dim K(2,S*)=6,
    dim L_i(2,S*)=62+c_i,
    dim L_tilde_i(2,S*)=56+c_i,
    rank J_i(K)<=57+c_i.                                  (9)

The own absolute Q-isomorphisms of C288 preserve algebraic integrality and
the rational integer210. They identify these localized integer rings with
O_F[1/210]. Consequently c_0=c_1=c=dim_F2 Cl(O_F[1/210])[2]. This equality
also follows from the accepted semilinear conjugation, since S* is stable.
It does not assign any numeric value to c. C327 supplies a certified global
basis for subsequent arithmetic. The class2 dimension c remains uncomputed.
The existing rank lower bound4 is unchanged.

## 7. Full scope, sanity checks and remaining obligation

For arbitrary S, accepted semilinear conjugation carries S to tau(S), all
primes/valuations/ideals, and the scalar/support sequences accordingly.
Only S* is necessarily stable. Both models were proved separately; no new
K-linear equipped-cover isomorphism or fixed-F conjugation automorphism,
Q-descent, arbitrary-base-extension version of the new support theorem or
assertion at the excluded residue characteristics is made.

The twist counterexample in Section1 detects the omitted actual-form step.
The other preflight falsifiers are discharged by the full normalizer proof,
all three disjoint branch sections, the integral (not potentially good)
source conclusion, and the preserved models. C320's sanity examples remain:
Q(sqrt(3)) loses scalar3, Q3(sqrt(3))/Q3 reverses parity with even e, and
(2,1+sqrt(-5)) over Z[sqrt(-5)] has nonprincipal square(2). They respectively
forbid dropping the absolute invariant, odd-e and class2 hypotheses. The
five versus four ground-prime count and the swapped dyadic3/4 lists detect
confusing rational primes with K-primes or deleting the second model.

Every inherited EVERY-extension whole-fibre map/pole/infinity clause,
reducible septic and actual odd incidence/descent, signed primitive nonzero
Fermat input, ALL6 full C240 systems, BOTH norms of the SAME element,
reverse Fermat FIRST, ANY radical/equipped embedding, all signed/zero
coordinates, b6 proper order and BOTH trace conversions, both original
local7 branches with separate zero, SAME embedding and EVERY height remain
literally in the 50 whole premise records. No new Fermat occurrence or
signature exclusion is deduced from (2)–(9).

The package proves the entire selected E1 premise and identifies its full
minimum arithmetic domain. It does not supply complete S-units, class2,
a supported basis, full local images, Selmer equality, numerical/exact rank,
a point census, a height bound, GRH, E2/E3+ or a Beal verdict. Historical
plane singularities are compatible with (2), since an existing equation
need not be the good model. All closed evidence remains unchanged.
