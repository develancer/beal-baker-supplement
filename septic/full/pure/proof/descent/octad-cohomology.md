# T268 — the complete supported octad cohomology envelope

Working E1 argument, 2026-10-02 UTC / 2026-10-03 Warsaw. This is a proof
attempt, not a numerical experiment or an asserted formal proof. The direct
accepted premises are the ENTIRE C319 and C328, including their dependencies.
All51 current statement/scope records are retained in accepted-inputs.json;
the50 older rows are unchanged. Source locators and versions are recorded in
source-applicability.md. No conditional class-group output is a premise.

Fix either i=0 or i=1, over the literal oriented K=Q(delta), delta^2=-7.
Write C for its ACTUAL C271/C273 original-t genus3 curve, J=Jac(C), Theta for
the ACTUAL C319 rational even theta characteristic, and Delta for its complete
28-bitangent Galois set, including hyperflexes. Write V=`J[2](Kbar)`. Nothing
below replaces the curve, its arithmetic form, its map or its bitangent field.
Every argument applies to both models. G denotes the actual finite image on
V; field cohomology throughout means the ABSOLUTE Galois group, not G.

## 1. The actual eight-star field

C319 identifies the quadratic space (V,q_Theta) equivariantly with

    V8 = {x in F2^8 : sum x_j=0}/<1>,  q([x])=weight(x)/2 mod2.

The28 anisotropic vectors are the actual odd-theta differences, and therefore
the actual bitangents. Their Weil polar graph joins two vertices exactly when
their two-element representatives meet in one letter. Its size7 cliques are
exactly the eight stars. The elementary proof is already part of C319: a
pairwise intersecting edge family without a common vertex is contained in a
triangle, hence has at most3 members. Define Omega intrinsically as these
eight size7 cliques. Their intersections recover all28 vertices. Thus Omega
is a CANONICAL actual G_K-set attached to (C,Theta); choosing coordinates
labels it but does not change it. It is not inferred merely from survivor
names AGL(3,2), A8 or S8.

The actual action on Delta is transitive by the irreducibility premise in
C319. Pair transitivity implies transitivity on Omega: a nontrivial letter
orbit would distinguish a within-orbit pair from a crossing pair (and if all
orbits were singletons the pair action would be trivial). It also implies
primitivity: any nontrivial block system distinguishes pairs inside a block
from those in different blocks. Let

    N = (Map(Omega,Kbar))^(G_K).

This is therefore a FIELD of degree8 over K, not a product of fields. Its
eight K-embeddings give exactly Omega. It has absolute degree16 and signature
(0,8), since it contains the imaginary quadratic K. A proper intermediate
K-field determines a nontrivial imprimitivity system on these embeddings;
consequently there is no such intermediate field, in particular no quadratic
one. Hence K*/K*2 -> N*/N*2 is injective: a nonsquare made square would give
the quadratic field K(sqrt(a)) inside N. This field identity/existence proof
does not supply a defining polynomial, integral basis or computed prime list.

## 2. All support places and the two exact sheaf sequences

Let S be ANY finite set of places of K containing its complex place and ALL
finite places over210. Let S_K be its finite part, s_K=#S_K, and let S_N be
ALL finite N-primes above S_K, s_N=#S_N. Counts are unweighted, with no prime
omitted. Put R=O_(K,S_K), R_N=O_(N,S_N). In particular2 is invertible on R.

C328 proves actual good reduction of J at EVERY finite place outside210.
At v outside S, its abelian scheme over O_(K_v) has a finite etale kernel
of multiplication by2. Thus inertia acts trivially on V. Its action on Omega
also vanishes, since the eight-star construction is functorial in V (indeed
the eight-letter action is faithful). Hence N/K is unramified at EVERY v
outside S. The integral closure R_N is finite etale over R.

Equivalently the unramified representation V extends to a finite locally
constant etale sheaf on R, again written V. Let f:Spec(R_N)->Spec(R), and
write all mu2 groups additively as F2; this is valid because2 is a unit. Set
M=f_*mu2 and Q=M/mu2, where mu2 enters diagonally. At each geometric point,
M=F2^Omega and Q=F2^Omega/<1>. Sum of coordinates descends to Q because8=0
in F2. It is surjective, with kernel even(F2^Omega)/<1>=V. Consequently the
following are EXACT sequences of finite locally constant etale sheaves:

    0 -> mu2 -> M -> Q -> 0,                         (A)
    0 -> V --beta--> Q --sum--> mu2 -> 0.            (B)

These are also the corresponding exact sequences over K and every K_v.
The inclusion beta is an actual map of the given J[2] representation. No
unproved isogeny to a different Jacobian is being used.

## 3. The invariant term really vanishes

We claim H0(R,Q)=Q^G_K=0. If [a] in F2^Omega/<1> is invariant, for every g
one has g(a)=a or a+1. If a is not constant, its two nonempty level sets form
a G-stable two-block partition; transitivity forces both blocks to have size4,
contradicting primitivity of this degree8 action. If a is constant,
its class is zero. This proof does not interchange invariants and quotients.
The same vanishing holds for H0(K,Q). Both R and K have H0(mu2)=F2, so (B)
gives exact sequences

    0 -> F2 -> H1(R,V) -> H1(R,Q) -> H1(R,mu2),     (C)
    0 -> F2 -> H1(K,V) -> H1(K,Q).                 (D)

In (C) the image at H1(R,Q) is the kernel of the displayed last map. In
particular beta_* has an EXACT one-dimensional kernel, over both rings and
fields. A positive cohomological kernel does not imply an actual nonzero
Kummer class lies in it.

## 4. The entire first cohomology, including its obstruction

For a number field E and a set T of its finite primes, write E(2,T) for
squareclasses a in E*/E*2 whose valuation is even at EVERY finite prime
outside T. Fractions and negative valuations are allowed. The Kummer exact
sequence over O_(E,T), where2 is invertible, identifies H1(mu2) with E(2,T):
a torsor is represented by its generic squareclass and a fractional ideal
whose square is its principal ideal outside T. This description is exhaustive.
It gives

    0 -> O_(E,T)*/O_(E,T)*2 -> E(2,T)
      -> Cl(O_(E,T))[2] -> 0.                      (E)

For the last surjectivity, choose any fractional ideal in an order-dividing2
class and a generator of its square; no positivity or effective-ideal
restriction enters. The unit square quotient injects, since a square root
of a unit in E has valuation0 at every noninverted prime.

Finite etale pushforward is exact, and its higher direct images vanish;
Shapiro/Leray therefore gives Hq(R,M)=Hq(R_N,mu2). Sequence(A) now yields

    0 -> N(2,S_N)/K(2,S) -> H1(R,Q) -> B_S -> 0,
    B_S = ker[H2(R,mu2) -> H2(R_N,mu2)].           (F)

Here scalar injection follows either from Section1 plus the generic Kummer
description, or from the initial H0 portion of(A) and Section3. Every supported
class and every obstruction lift is included; (F) is not a construction from
a finite list of known points or selected units.

The group Pic(R) is zero because O_K is the accepted PID and localization
preserves that property. The next part of the Kummer sequence gives

    H2(R,mu2) = H2(R,Gm)[2] = Br(R)[2].

The global invariant exact sequence for this S-integer ring over imaginary K
identifies Br(R) with tuples in the local Brauer groups at S summing to zero.
The complex local group is zero; each finite local invariant group is Q/Z.
Thus Br(R)[2] has dimension s_K-1. In particular, if kappa=dim B_S, then

    0 <= kappa <= s_K-1.                          (G)

It is essential that B_S in(F) retains the FULL target H2(R_N,mu2). Indeed
Kummer gives

    0 -> Pic(R_N)/2Pic(R_N) -> H2(R_N,mu2)
      -> Br(R_N)[2] -> 0.

A class mapping to zero in Br(R_N)[2] can still have a nonzero image in its
Pic/2 term. We therefore neither replace B_S by a Brauer-only restriction
kernel nor assert equality with a field-cohomology obstruction. Inequality(G)
does not need such an equality.

## 5. Exact dimensions of the complete supported spaces

Put c_N=dim_F2 Cl(R_N)[2], still UNKNOWN. By the S-unit theorem, the free unit
rank for N is7+s_N. Its finite roots of unity form a cyclic group of even
order, whose quotient by squares has dimension1. This uses the full torsion
group, and does not assert that the class of -1 is its nonzero generator.
Equation(E) gives

    dim N(2,S_N)=8+s_N+c_N,   dim K(2,S)=1+s_K.

All these groups are finite-dimensional. Define

    nu = rank_F2[sum_*:H1(R,Q)->H1(R,mu2)].

This is the map on ALL of H1(R,Q), including obstruction lifts. On classes
coming from N(2,S_N) it is induced by the field norm, and it kills scalar
classes since [N:K]=8. But nu is NOT defined by only that norm-image subspace.
Using(F) and(C), without assuming any splitting or vanishing, gives EXACTLY

    dim H1(R,Q) = 7+s_N-s_K+c_N+kappa,
    dim H1(R,V) = 8+s_N-s_K+c_N+kappa-nu.          (H)

In particular 0<=nu<=1+s_K. These formulas retain every roots-of-unity,
localized class2, invariant-connecting, and degree2 obstruction term.

## 6. Full Selmer containment, not a sampled local test

Generic restriction H1(R,V)->H1(K,V) is injective and identifies the source
with the everywhere-unramified-outside-S torsors. One can see injectivity
without a higher-cohomology comparison: a generically trivial finite etale
V-torsor has a section on the normal base R, since its generic section
extends through the finite integral morphism. Conversely, normalize R in
the finite torsor algebra; being unramified at all noninverted primes makes
this normalization finite etale, with the torsor action extending uniquely.
The standard affine cohomology/G_S comparison in the source audit gives
the same identification. It does NOT replace absolute H1 by H1 of G.

For every v outside S and EVERY P in J(K_v), properness of the good abelian
scheme extends P to O_(K_v). Its inverse image under multiplication by2 is
a finite etale V-torsor. Thus the local Kummer class of P is unramified.
This proves the required statement on the ENTIRE local point group, with
no search bound, coordinate assumption or reduction-surjectivity shortcut.

Define Sel2(J/K) in the usual way as all xi in H1(K,V) whose localization
at EVERY place lies in the actual local Kummer image J(K_v)/2J(K_v). Every
such xi is unramified outside S by the preceding paragraph, so under the
generic injection

    gamma(J(K)/2J(K)) subset Sel2(J/K) subset H1(R,V).     (I)

There is no equality assertion here: local conditions at places of S can
cut out a proper subspace, and no local-image census was performed. C319
retains the accepted J(K)[2]=0, so Mordell--Weil and Kummer injectivity give
dim J(K)/2J(K)=rank J(K). From(H), (G), and nu>=0 we obtain

    rank J(K) <= dim Sel2(J/K)
              <= 8+s_N-s_K+c_N+kappa-nu
              <= 7+s_N+c_N.                            (J)

At S*=infinity plus all ground primes over210, C328 gives s_K=5, precisely
(2,omega),(2,omega-1),(3),(5),(7,omega-4), omega=(1+delta)/2. Here

    dim H1(R,Q)=2+s_N+c_N+kappa,
    dim H1(R,V)=3+s_N+c_N+kappa-nu,   0<=kappa<=4,
    rank J(K)<=7+s_N+c_N<=47+c_N.                       (K)

The last inequality uses ONLY that each of five K-primes has at most eight
primes in a degree8 extension, so s_N<=40. No actual octad prime splitting
or value of c_N was computed. Bounds(J),(K) remain SYMBOLIC, not numerical
rank bounds. The relation of c_N to the old degree56 c is not asserted.

## 7. Comparison with the entire old bitangent kernel

Write M28=F2^Delta and E28=ker(sum:M28->F2). Its dual is E28^vee=M28/<1>.
Define the actual incidence map

    b:Q->E28^vee,  [a] |-> [(a_j+a_k)_{ {j,k} in Delta }].

Adding1 to every a_j leaves all pair sums unchanged, so b is well-defined.
If all pair sums equal a constant t, comparing {i,j} and {i,k} for distinct
letters forces a_j=a_k, and thus every coordinate is equal and t=0. Therefore
b is injective even after quotienting its target by constants. It is Galois
equivariant because it comes from the actual pair/star incidence.

For v=[x] in V, the Weil polar with the bitangent vector e_j+e_k is x_j+x_k.
Consequently b beta=alpha, precisely the C319 map dual to summing odd-theta
differences on E28. It is not a different map based on arbitrary root labels.
Sequence(D) says ker beta_* on ABSOLUTE H1(K,V) has dimension1. Its inclusion
in ker alpha_* follows from this factorization. C319 says that the latter
kernel ALSO has dimension exactly1 for EACH actual model. Hence

    ker[H1(K,V)->H1(K,Q)] = ker[H1(K,V)->H1(K,E28^vee)].  (L)

Intersecting with the SAME global Kummer image and using the accepted actual
epsilon comparison gives

    ker(beta_* gamma) = ker epsilon

inside J(K)/2J(K), of dimension at most1. No nonzero rational class attaining
this bound is furnished. Equality(L) concerns kernels only, not the images,
the whole cohomology groups, or equality of old/new fake Selmer groups.
In particular it does not remove B_S from(F) or justify replacing H1(K,Q)
by N*/(K*N*2).

## 8. Semantic falsifiers and the remaining arithmetic

The positive module pilot is Sections1--3 and7: all maps are defined on the
entire eight-letter and28-pair spaces and checked by identities, not by a
selected subgroup. Two explicit negative controls detect the central false
shortcuts.

* For the regular cyclic C8 action on eight letters, the alternating vector
  01010101 changes by1 under a generator. It gives a NONZERO invariant in
  Q, although the action is transitive. This action is imprimitive. Thus
  transitivity alone cannot replace the required primitivity in Section3.
* Let k=Q and E=Q(sqrt(2)). For the two-letter permutation module, Q2=M2/<1>
  is constant F2 and the quotient M2->Q2 is sum. Under Kummer and Shapiro,
  H1(k,M2)->H1(k,Q2) is norm E*/E*2 -> k*/k*2. The class3 is not in its
  image: a rational norm representing3 modulo squares would give coprime
  integers x,y,z, z!=0, with x^2-2y^2=3z^2. Modulo3, x and y are divisible
  by3, after which the equation also forces3|z, a contradiction. Its
  connecting class in H2(k,mu2) is therefore NONZERO and dies in H2(E,mu2).
  This falsifies the general squareclass-only identification of H1(Q),
  without claiming that the actual octad B_S is nonzero.

The need for the class2 term is already explicit in(E); no search for units
alone supplies its omission. A missing good-reduction hypothesis would also
break Section6. Field discriminant support by itself is not a replacement
for the actual Jacobian good reduction supplied by C328.

The geometric incidence flag set {(j,{j,k})} has size56, with degrees2 over
the pair set and7 over the star set. The odd degree7 lies on the latter map:
it is not an odd-degree extension of the degree28 bitangent field. Thus it
does not prove any injection of its whole class2 group into that of N. Our
proof uses cohomology of J[2] directly and makes no such transfer assertion.

To use this result computationally one still needs an EXACT presentation of
each actual N (with the correct star action), its full S-primes and certified
supported squareclasses/class2. A complete computable H1 envelope must also
retain B_S and sum_*, or use the proved upper bounds without discarding them.
Full local Kummer conditions and any resulting Selmer equality are subsequent
tasks. Nothing here supplies those computations or a Mordell--Weil basis.

All inherited original-t, EVERY-fibre/extension, signed primitive nonzero,
ALL6 systems, BOTH norms of the SAME element, reverse Fermat FIRST, ANY
radical/equipped embedding, b6/BOTH trace conversions, original local7
branches with separate zero, SAME embedding and EVERY-height clauses remain
literally in the full accepted-inputs ledger. The NEW invariant/kernel and
rank conclusions are over the specified K, not arbitrary base extensions.
Constructions are functorial under isomorphisms of the actual curve together
with Theta; a semilinear transport sends arbitrary S to its conjugate, not
automatically to itself. No new K-isomorphism or Q-descent of the covers is
introduced. No GRH, numerical rank, Fermat/Beal verdict, E2 or E3+ conclusion.
