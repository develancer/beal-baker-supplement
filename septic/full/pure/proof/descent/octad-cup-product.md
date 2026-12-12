# T274 — the actual octad obstruction and full Selmer bound

Working E1, 2026-10-03 UTC. This is a proof/source endpoint. No new target
arithmetic, local point test, numerical experiment or formal kernel proof is
used. ALL62 whole current statement AND scope records in accepted-inputs.json,
and every input pin, are incorporated without narrowing. The entire C338/C339
finite/working-E1 distinction and their dependencies remain. The new conclusion
is unconditional relative to these accepted mathematical premises; no new
favorable local outcome is an assumption.

## 0. Falsifiers and boundaries, before the proof

1. The dual extension must be the pullback of the ACTUAL octad sequence under
   its ACTUAL J[2] inclusion, with the actual Weil pairing. A dimension match
   or another theta-group extension is insufficient. The cochain computation
   below must include the Galois action on the second cochain factor.
2. Brauer vanishing over K alone would not kill an arbitrary supported H2
   class when Pic(R)/2 is nonzero. Here ground Pic(R)=0 and generic Brauer
   restriction is injective; both are used explicitly. No analogous omission
   of a target Pic term is permitted.
3. The Selmer conditions quantify over EVERY place and the ENTIRE local
   Jacobian point groups, including residue characteristic2. Known global
   points, sampled local points, or fake descent values cannot replace them.
4. A nonzero supported c need not be Kummer. The c-in-Selmer and c-outside-
   Selmer cases must both be proved. For the latter the intersection with a
   12-dimensional kernel has dimension at most11, not necessarily12.
5. Orbit sizes are RELATIVE local degrees over the specified K_v. At5 they
   are(4,2,2), not the absolute degrees(8,4,4). At3 an odd orbit kills c_v;
   at the other four places nonzero c_v does not mean non-Kummer c_v.
6. The rational even theta line bundle, rational point W and symmetric
   determinantal representation do not by themselves identify c with a
   rational Kummer class, a half-theta class, or an octad rational point.
7. The proposed geometric target must impose EVERY pair relation using
   the actual contact divisors and satisfy every triangle identity. T_c is
   a J-torsor; its map to J is a degree64 J[2]-torsor. These are different
   assertions. Its zero fibre, not merely an abstractly isomorphic cover,
   must represent the same c.

A small linear boundary control explains why the nonmember branch matters.
Take H=F2^15, c=e_1, O the last-three-coordinate projection and
S=span(e_2,...,e_15). Then dim ker O=12, c is in ker O but not S, and
dim S=14 with dim(S intersect ker O)=11. Thus the kernel dimension12 alone
cannot yield dim S<=12. For the local support argument, one allowed Brauer
coordinate has zero sum kernel, whereas four allowed coordinates have a
three-dimensional zero-sum subspace. These are symbolic controls, not target
computations or assertions that either actual local outcome occurs.

## 1. Actual objects and the entire supported premises

Fix EITHER i=0 or i=1. All arguments below apply to EACH of the actual C273
original-t genus3 curves C_i over the literal oriented field

    K=Q(delta), delta^2=-7, omega=(1+delta)/2.

Write J=J_i, V=J[2], Theta=Theta_i, and Omega=Omega_i. C319 gives the actual
K-defined noneffective even theta line bundle and the actual Weil pairing.
C329 constructs Omega intrinsically as the eight size7 stars in the complete
odd-theta Weil graph, and identifies its degree8 FIELD N_i/K. C331 identifies
these stars with the complete actual Cayley octad and identifies each unordered
pair {a,b} with its actual degree2 bitangent contact divisor D_ab, including
hyperflexes. Temporary geometric labels do not replace any Galois action.

Use the fixed support

    S*={complex place,p_20,p_21,p_3,p_5,p_7},
    p_20=(2,omega), p_21=(2,omega-1), p_3=(3), p_5=(5),
    p_7=(7,omega-4), R=O_K[1/210].

Let R_N be the integral closure, with ALL primes above this support inverted.
The actual V and octad action are unramified outside210, by the accepted good
reduction theorem and C329. Therefore M=(Spec R_N -> Spec R)_* mu2 is a finite
locally constant etale sheaf. Write mu2 additively as F2, with 1 representing
-1. Set

    M=F2^Omega, E=ker(sum:M->F2), Q=M/<1>, V=E/<1>.

The last identification includes the ACTUAL Weil pairing, which in these
coordinates is x dot y on even representatives. All constructions refer to
the actual absolute Galois representation; no finite group is substituted
for the absolute Galois group in cohomology. C329 gives exact sequences

    (A) 0 -> mu2 --diagonal--> M -> Q -> 0,
    (B) 0 -> V --beta--> Q --sum--> mu2 -> 0.

These hold over R, K and every completion. The accepted primitive action
gives H0(R,Q)=H0(K,Q)=0. Thus

    c=boundary_B(1) != 0,
    ker beta_* = <c>

in both supported and absolute H1. The natural supported-to-absolute H1
maps are injective. The global c is the image of the supported one.

Let H=H1_et(R,V), Y=H1_et(R,Q), and define

    O:H -> H2_et(R,mu2), O=boundary_A composed with beta_*.

C339 gives the complete dimensions and maps

    L=N_i(2,T)/K(2,S*) -> Y,
    0 -> L -> Y -> B_i -> 0,
    dim L=14, dim Y=17, dim B_i=3,
    rank(sum_* restricted to L)=3,
    nu_i=rank(sum_*:Y->H1_et(R,mu2)), 3<=nu_i<=6,
    dim H=18-nu_i.

Here E'(2,T') always means ALL squareclasses of E' with even valuation at
EVERY finite prime outside T', including fractions, roots of unity and ideal
class contributions. The squareclass injection and its norm map are the
COMPLETE C339 maps, not maps on selected units or points. B_i remains the
kernel of restriction on the FULL H2(mu2), with its Pic/Brauer meaning.

C329 also places the FULL usual all-place Selmer group S_i=Sel2(J_i/K)
inside H. The global Kummer image is contained in S_i. C280/C319 give
J_i(K)[2]=0; the inherited rank lower bound is4. No local image census or
value of nu_i is supplied by these statements.

## 2. The actual dual extension and the cochain identity

The dot pairing gives a perfect Galois-equivariant pairing E times Q -> F2:
changing a representative in Q by1 does not change its pairing with an even
vector. Its perfectness follows from the nondegenerate coordinate dot pairing
on M: the annihilator of E is exactly <1>. Under this pairing the dual of
sum:Q->F2 is the inclusion of1 into E. On the quotient E/<1>=V the induced
pairing is precisely the accepted Weil pairing. Consequently the dual of(B)
is the exact sequence

    (C) 0 -> mu2 -> E -> V -> 0.

This is also the pullback of(A) along beta:V->Q: a representative in M maps
to V exactly when its coordinate sum is zero. Hence O is the connecting map
of(C). This identifies the extension, not merely its dimension or dual rank.

For completeness compute the connecting map over K. Choose a singleton vector
o in M, so o dot1=1. For any g in the ABSOLUTE Galois group G_K put

    c_g=[g o+o] in V.

This is the cocycle of boundary_B(1). Let xi_g be any continuous V-valued
1-cocycle, and choose continuous lifts x_g in E. Its lifted coboundary has
the form

    x_g+g x_h+x_(gh)=epsilon(g,h)*1.

The 2-cocycle epsilon represents O(xi) for(C). Put r(g)=o dot x_g. Then

    epsilon(g,h)=d r(g,h)+(g o+o) dot g x_h
                =d r(g,h)+e2(c_g,g xi_h).

All displayed sums are in F2. In the middle equality, the second term equals
o dot x_h+o dot g x_h, which cancels the extra o dot x_h in d r. Thus

    O(xi)=c cup_(e2) xi=xi cup_(e2) c.                 (1)

The last equality uses graded commutativity together with the symmetry of
the alternating Weil pairing in characteristic2; the degree1 sign is
irrelevant in a group killed by2. The ordered calculation above specifies
the convention even without using that final interchange. No claim that
xi factors through the finite octad permutation image is made. Changing o
or the lifts changes cocycles by coboundaries.

The calculation applies without alteration to every K_v and to any extension
field of characteristic0 with the transported module and pairing. Natural
restriction commutes with all these maps. To get the stated identity in
SUPPORTED H2 without assuming a pi1 comparison in degree2, note that O_K is
the accepted PID, so Pic(R)=0. Kummer and generic restriction give

    H2_et(R,mu2)=Br(R)[2] -> Br(K)[2]=H2(K,mu2),      (2)

with the arrow injective. The S-integer Brauer invariant sequence in
Milne II.2.1 proves this injection and identifies it with generic restriction.
The supported connecting map and cup product both restrict to the field
maps just computed, so (1) holds over R as well. Exactly the same reasoning
works for EVERY permitted larger support, since its ground ring remains a
localization of the PID. No target H2 or target Pic term has been dropped.

## 3. The exact obstruction kernel, before imposing local conditions

Exactness of(A) says ker boundary_A=L inside Y. Exactness of(B) says that
beta_*(H)=ker(sum_*:Y->H1(R,mu2)) with kernel<c>. On L the sum map is the
complete supported relative norm, of rank3 by C339. Therefore

    L_0=L intersect ker(sum_*) has dimension14-3=11,
    0 -> <c> -> ker O --beta_*--> L_0 -> 0.           (3)

In particular

    dim ker O=12, dim im O=(18-nu_i)-12=6-nu_i.       (4)

Every element of L_0 has a lift in H by exactness, which is why(3) is a
surjective statement. Conversely a class in ker O maps into L_0. This proves
the entire kernel formula, including any obstruction lifts in H or Y. It
does not assert H=ker O, nu_i=3, or that this kernel is the Selmer group.
The class c lies in ker O because beta_*(c)=0.

## 4. Full local Kummer isotropy and the unconditional dichotomy

For EVERY finite place v, let

    K_v^J=gamma_v(J(K_v)/2J(K_v)) subset H1(K_v,V).

The actual canonical principal polarization identifies J with its dual and
the induced finite pairing with e2. Local Tate duality says that the two
Kummer images for dual abelian varieties are exact annihilators under the
finite cup-product pairing. Here they are the same group K_v^J. This applies
to finite extensions of Q_p in characteristic0 for every p, including p=2.
Precisely, Milne I.2.3 supplies the perfect finite pairing, and the diagram
in the proof of I.3.2 makes Kummer inclusion adjoint to the map from finite
cohomology to H1 of the abelian variety. Its kernel is the Kummer image, so
that image is its own annihilator. I.3.5 identifies the finite pairing with
the Weil pairing. These source hypotheses and locators are checked in
source-applicability.md. At the unique complex place the H1 group is zero.

First suppose c belongs to the FULL usual Selmer group S_i. For EVERY xi in
S_i and EVERY place v, both xi_v and c_v lie in K_v^J; hence their cup product
is zero. Equation(1) says that O(xi) has zero local Brauer invariant everywhere.
Global Brauer injectivity and(2) give O(xi)=0 in supported H2. By(4),

    c in S_i implies dim S_i<=12.                    (5)

If c is not in S_i, it is still a nonzero element of H. Thus S_i is a proper
subspace of H, and

    c not in S_i implies dim S_i<=17-nu_i<=14.        (6)

These two exhaustive cases already prove the new unconditional conclusion

    4<=rank J_i(K)<=dim FULL Sel2(J_i/K)<=14          (7)

for BOTH i=0,1. The first inequality is inherited. For the middle inequality,
Kummer injectivity, Mordell--Weil and J_i(K)[2]=0 give
dim J_i(K)/2J_i(K)=rank J_i(K). We have not decided either branch in(5)--(6),
and have not substituted a fake Selmer group for S_i.

## 5. Exactly four undecided local memberships for c

For any subgroup of the octad permutation group, the boundary class c_v
vanishes exactly when there is an invariant element of Q of coordinate
sum1. Represent such an element by an odd-weight vector x in M. Invariance
means g x=x or x+1. The second possibility would imply
weight(x)=8-weight(x), hence weight(x)=4, contradicting odd weight. Thus x
itself is invariant and is a union of orbits of odd total size. At least one
orbit has odd size. Conversely an odd orbit's indicator is invariant and
has sum1. We have proved

    c_v=0 iff the actual local octad has an odd-size orbit.               (8)

The orbit sizes are the relative field degrees of the factors of
N_i tensor_K K_v, with multiplicities of distinct factors retained. The
complete C333 physical contraction table gives:

| Place | Model0 relative orbit sizes | Model1 relative orbit sizes |
| --- | --- | --- |
| p_20=(2,omega) | (8) | (4,4) |
| p_21=(2,omega-1) | (4,4) | (8) |
| p_3=(3) | (1,3,1,3) | (1,3,1,3) |
| p_5=(5) | (4,2,2) | (4,2,2) |
| p_7=(7,omega-4) | (4,4) | (4,4) |

For example K_5/Q_5 has degree2, so the absolute degrees(8,4,4) are not the
relative degrees in this table. At7 ramification of K/Q also matters. The
dyadic rows use each model's OWN contraction, not merely absolute norms.
This is a reading of the accepted complete prime table, not a new factorization.

Consequently c_v=0 at p_3 and c_v!=0 at all four other listed finite places.
The latter assertion alone says nothing about Kummer membership. At every
finite v outside210, c_v is unramified because c is supported over R. The
actual J has good reduction there and2 is a unit. BPS Lemma7.1 gives the
FULL equality H1(K_v,V)_unr=K_v^J (the two Tamagawa numbers are1 for [2] on
the good Jacobian). Thus c_v is automatically Kummer at every such place.
At the complex place it is zero. This checks ALL places, and proves

    c in S_i iff c_v is Kummer for EVERY v in
    F={p_20,p_21,p_5,p_7}.                            (9)

This is the exact finite membership frontier. No decision at any of these
four places, no local polynomial solver and no full local-image census is
claimed.

## 6. The sharper bound retaining all undecided places

Define U_i={v in F:c_v not in K_v^J}, and m_i=#U_i. If m_i=0, equation(9)
puts c in S_i and(5) gives dim S_i<=12.

Suppose m_i>0. Then c is in ker O but outside S_i, so by(4)

    dim(S_i intersect ker O)<=11.                   (10)

For xi in S_i and v outside U_i, xi_v and c_v are both Kummer, and local
isotropy gives O(xi)_v=0. Every O(xi) is therefore a global Brauer class
supported in U_i. The invariant sequence injects these classes into the
tuples with one F2 coordinate at each place of U_i and with coordinate sum0.
That space has dimension m_i-1. Independently, im O on the entire H has
dimension6-nu_i by(4). Hence

    dim O(S_i)<=min(6-nu_i,m_i-1).

Combining this with(10) gives the complete refinement

    dim S_i <= 12,                           if m_i=0;
    dim S_i <= 11+min(6-nu_i,m_i-1),          if m_i>0.                 (11)

Both m_i and the exact nu_i remain unknown. In particular no m_i is inferred
from the four nonzero c_v. Since m_i<=4 and nu_i>=3, equation(11) also gives
the unconditional bound14. If m_i=1 its zero-sum obstruction image must be
zero, and the strict kernel-intersection bound is11; this is a boundary
case of the theorem, not an assertion that it occurs.

## 7. An actual geometric 2-cover for each remaining local test

Use the ACTUAL C331 octad/contact-divisor identification. For a!=b define

    t_ab=[D_ab-Theta] in J[2], and put t_aa=0.

Since 2D_ab is canonical and 2Theta is canonical, each t_ab is killed by2.
It is symmetric in a,b. C331 proves, for EVERY triple of distinct labels,
D_ab+D_ac+D_bc is linearly equivalent to3Theta; hence

    t_ab+t_bc=t_ac.                               (12)

The same identity for repeated labels follows from t_aa=0 and2t_ab=0.
These are actual Jacobian classes, also for hyperflex contact divisors.
They form a Galois-equivariant family, and under the actual V=E/<1> model
t_ab is the vector[e_a+e_b]. No arbitrary independent choices of bitangent
signs or theta characteristics are made.

Inside Res_(N_i/K)(J over N_i), define T_c by ALL pair relations

    P_b-P_a=t_ab for every ordered pair (a,b).       (13)

More intrinsically these are equalities over Omega times Omega, so they
descend over K. Weil restriction along the finite etale octad exists for
the projective J, and the equations are closed conditions; this also gives
a concrete scheme-theoretic definition without choosing an affine chart.
After the algebraic closure, choosing a label a0 identifies T_c with J by

    u |-> (u+t_(a0,a))_a.

Equation(12) proves this satisfies every relation, and the a0 coordinate
is its inverse. Diagonal translation gives T_c the structure of a smooth
projective J-torsor, descended from J over the octad algebra.

Because2t_ab=0, the expression

    pi:T_c -> J, pi((P_a))=2P_a                    (14)

is independent of a and is defined over K. Under the displayed geometric
identification it is [2]:J->J. It is therefore finite etale of degree
2^(2*3)=64, and is a J[2]-torsor OVER J under diagonal translation. This
does not confuse the structure group of T_c over Spec K with that of pi.

To identify the covering class, the geometric tuple z_a=t_(a0,a) lies in
pi^-1(0). For g in G_K the coordinate action gives

    (g z)_a=t_(g a0,a),
    (g z-z)_a=t_(g a0,a0)=[e_(g a0)+e_a0]=c_g.

Thus the zero fibre is exactly the V-torsor of class c used in sections1--6.
In particular T_c is not an unspecified cover with the same degree. The
underlying J-torsor class is the image of c in H1(K,J).

For ANY extension field k/K, the Kummer exact sequence now gives

    T_c(k)!=empty iff c_k lies in gamma_k(J(k)/2J(k)).                (15)

This can also be checked directly. A rational point of T_c has, relative to
z, a coordinate u with g u-u=c_g, and pi sends it to2u in J(k). Conversely,
if a half of a rational Jacobian point has cocycle cohomologous to c, changing
that half by a2-torsion point makes z+u rational. Signs are immaterial because
c is killed by2. Equation(15) includes all four required completions, but
asserts neither local solubility nor an explicit bounded implementation of
the equations in local charts. A rational point on C and a rational even
theta bundle supply the accepted objects, not a point of this torsor.

## 8. Scope, dependency distinction and evidence boundary

The new cochain identity holds naturally at supported, absolute and all local
levels. Its algebraic constructions survive base change with the actual
objects. The numerical dimension12 and rank/Selmer bounds use the specified
K, fixed S*, and the COMPLETE C339 maps. No such numerical statement is
asserted over an arbitrary extension or for an unrelated octad field.

For EVERY larger permitted finite S all full C329/C335/C339 statements remain:
every outside-S local Kummer class is unramified, the full usual Sel2 is
contained in the corresponding supported H1, the entire Pic/Brauer obstruction
is retained, and with own unweighted counts and maps

    kappa_i(S)=max(#E_i(S)-1,0),
    dim H1(Q_i)=7+s_Ni-s_K+kappa_i(S),
    dim H1(J_i[2])=8+s_Ni-s_K+kappa_i(S)-nu_i(S).

Here E_i(S) is the set of finite v IN S with all relative local degrees even;
it is unrelated to the even permutation sheaf E used above. Class number1
supplies zero localized class2 for every such S. No new supported basis or
prime census for a larger S is computed. Semilinear transport uses the two
OWN K embeddings and sends a general S to its conjugate, without asserting
a new K-isomorphism or Q-descent of the original covers.

Every inherited original-map, EVERY-fibre/extension, signed primitive nonzero,
ALL6 full systems, BOTH norms of the SAME element, reverse-Fermat-FIRST,
ANY radical/equipped embedding, signed/zero coordinates, b6 proper order/BOTH
trace maps, original local7 branches with separate zero, SAME embedding and
EVERYheight clause remains literally in all62 whole premise records. This
proof narrows none of their antecedents or conclusions. It adds a bound on
the full Selmer dimensions/ranks of the two specified actual Jacobians.

Compared with C329, the new content is the actual cup-product identity and
its consequence for full Selmer local conditions. Compared with C339's
rank<=15 envelope, it proves rank<=14 unconditionally and the sharper
conditional formulas(5),(11), plus the exact four-place torsor criterion.
It does not compute nu_i, m_i, the full Selmer group, an exact rank, a
Mordell--Weil basis, a local point census or any new Fermat/signature exclusion.
The rational Kummer intersection with<c> is still not decided. No source
theorem says a rational even theta automatically settles it.

This is working E1, with the previous finite E2 certificates and the full
source-backed E1 premises inherited intact, including C335's arithmetic
meaning. There is no new E2 computation, GRH assumption, formal proof,
E3/E4/E5 promotion, point/height census or Beal verdict. Independent review
must check the whole proof, source hypotheses and complete statement/scope;
status labels, hashes and agreement between agents are not mathematical proof.
