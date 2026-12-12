# T309 — complete local5 polar/cup certificate and its interpretation

Prospective proof for ENTIRE FP309. No new root, polar value, Hilbert bit,
character, survivor or improved bound is asserted before the complete
paired finite certificate. The finite arithmetic assertion and the
source-backed working E1 interpretation are separate. Incorporate ALL119
whole current accepted statements AND scopes through this package's
accepted-inputs.json and every input pin; none is replaced by a summary.
The ledger has1762491 bytes, SHA256
3fce1a27a7ddead00f245e4772da72a54099703b5225b62886158bd6c984de70.
The1254-pin inventory has239071 bytes, SHA256
b4b90b6fe11fe612937b293199eb10968ac6ff9cef975203ce75fcb55e37d218.
All prior118 rows/1242 pins remain unchanged. Exact input.json is2661
bytes, SHA2564883f9325f36485779a4f5c32926d411a4e0322b7c10dc43e9e91fa681197fd8.

## 0. Falsifiers before the proof

These are unrelated hand controls, not computations on either target.

1. A vector in the radical of diag(1,1,-1,0) is isotropic but represents
   no point of the quotient conic. A zero equation alone is insufficient.
   A valid exact-root branch must still certify a nonzero quotient vector.
2. Over an unramified extension of Q5, F(T)=T-5+T^2/5 at a=0 has
   v(F(a))=1>0=2v(F'(a)), but no root: T=5Y would give
   Y^2+Y-1=0, with nonsquare discriminant5. F must first be integral.
3. For the exact-root polynomial F(T)=T and polar p(T)=T, a=5 is an
   approximation with error valuation1 equal to v(p(a)); the actual
   polar is zero. Strict stability cannot be replaced by equality.
   Conversely a verified constant nonzero polar needs no error margin.
4. For a form whose coefficient valuations are(0,1,1), reduction before
   the stated parity change has only one nonzero diagonal coefficient
   and can give no smooth residue point. For example x^2+5y^2-5z^2 is
   split, despite this defect of that integral presentation.
5. A ground nonsquare residue unit can become square in its quadratic
   residue extension. Use each full F625 field, not the ground F25.
   If pi is replaced by u*pi and a valuation is odd, its normalized
   unit character changes by that of u. Different frames cannot be mixed.
6. Norm-square of the true LOCAL polar ratio does not prove square norm
   over K for its rational off-conic surrogate. A source norm test over
   the wrong field cannot replace the componentwise stability proof.
7. Corestriction preserves the local Brauer invariant. Multiplying
   these symbols by the even relative local degrees can erase a genuine
   invariant. Raw square/nonsquare indicators of arbitrary elements are
   not additive characters; the valuation and normalized-unit pair is.
8. In symplectic4 with U=<e1,e2>, d=e1 and h=e2, x=f1 has
   lambda(x,h)=0 but x is not in U. BOTH ambient characters are required.
9. In the same space, U*=<e1,f2> has tau=lambda(f2,e2)=1. A common
   fake image does not replace the true beta-projected Kummer plane.
10. A candidate's individual vectors being assignable to different
    branches does not give one branch for its entire subspace. Retain
    whole candidate spaces, all their vectors and the known line.
11. Equal nonzero absolute conic obstructions have zero difference but
    neither fibre splits. The actual W/V application uses separately
    certified absolute zero entries. An arbitrary common denominator h
    can vanish on a fibre; C396 chooses it nonvanishing at the support.

The generic pilot also corrupts an exact frame, scaling, residual,
derivative, residue, normalization, source embedding, symbol, character,
mask, survivor and full-to-pilot projection, one at a time. Such rejection
controls exercise the public reconstruction paths without target data.

## 1. Exact antecedents, fields and coordinates

For EACH i in{0,1}, retain the original-t C273 smooth genus3 curve C_i,
its actual Jacobian J_i and OWN K_i=Q(delta_i), delta_i^2=-7. All original
point labels, net/octad vectors, theta/Weil maps and field transports are
the accepted ones. Let k_i=(K_i)_5. It is unramified quadratic over Q5,
with uniformizer5 and residue F25. Its integral delta basis gives

 v_5(a+b delta_i)=min(v_5(a),v_5(b))                 (1)

for rational a,b, with v(0)=infinity. Reduction of delta_i^2+7 is
irreducible over F5, so leading coefficients cannot cancel in (1).

The actual octad algebra N_i tensor_K k_i has THREE distinct physical
factors L_(i,j), j=0,1,2. Their relative(e,f) are(2,2),(1,2),(1,2),
so every residue field is F625; their absolute degrees are8,4,4. These
are completions of the degree16/Q OCTAD field, not the degree56/Q
bitangent field. Reuse each T277 principal uniformizer, its integral
order basis, full residue polynomial and all basis images. Distinct
physical factors remain distinct even when abstractly isomorphic.

Let V0_i=F2^11 be the full supported norm-kernel quotient in the accepted
g0,...,g10 coordinates. Write rho_i:V0_i->L5_i for its localization into
the actual four-dimensional perfect symplectic quotient

 L5_i=beta_i*(ker O_(i,5))=ker O_(i,5)/<c_(i,5)>.

C377/C384 justify this ALL-local quotient and its cup pairing lambda_i;
it is not an assumed alternating pairing on full H1. C344 supplies the
FULL usual all-place Selmer decomposition with the known three-dimensional
complement. If T_i=Sel2(J_i/K_i) intersect ker O_i and T0_i=beta_i*T_i,
then beta_i* is injective on Sel2, dim T_i=dim T0_i, and

             dim Sel2(J_i/K_i)=3+dim T0_i.           (2)

C395 gives 1<=dim T0_i<=3 and its complete common-branch classification.
All statements refer to EVERY FULL Selmer class, without assuming that
it is globally represented by a rational divisor class.

Put ell=1656, d_i=rho_i(ell), D_V=[V-W], and
h_i=beta_i*kappa_(i,5)(D_V). The whole C396 conclusion is

 U5_i=beta_i*(W5_i^0)=<d_i,h_i>, dim U5_i=2,           (3)

and U5_i is Lagrangian in L5_i. In particular d_i,h_i are independent.
The actual finite local5 identities and injection on W5_i^0 in C365,
not an arbitrary choice in a fake fibre, establish this basis.

## 2. Certified conic charts and bounded discovery

For each A in{W,V}, the full T275 record supplies M_i(A), an invertible
4x4 matrix T_A and the exact identity

 T_A^t M_i(A) T_A=diag(d0,d1,d2,0),  d0 d1 d2!=0.    (4)

Its fourth column spans the radical; the first three give the entire
nondegenerate quotient. The actual stored absolute local5 conic value
is zero for W and V in BOTH models. Thus each quotient conic splits.
The new certificate reconstructs M_i(A) from the SAME original net and
point, binds (4), and records every later transformation. It does not
substitute another curve or infer splitting from an obstruction difference.

Here is the elementary parity normalization used only to find a simple
chart. If nu_l=v(d_l), change coordinate l by 5^(-floor(nu_l/2)). The
new coefficient has valuation nu_l-2floor(nu_l/2) in{0,1}, including
negative odd nu_l. If all three valuations are1, divide the equation
by5. If exactly one is0, multiply that coordinate by5 and divide the
equation by5; the new pattern is(1,0,0), up to permutation. Otherwise
there are already at least two unit coefficients. All transformations
are invertible over k_i and lift to exact K_i matrices/scalars. Every
identity, including the common scalar, must be checked, not just residues.

This normalized reduction has a smooth F25 point. If all coefficients
are units, a nondegenerate ternary quadratic over a finite odd field is
isotropic: with the last coordinate1, the sets of a first coefficient
times squares and the negative last coefficient minus the second times
squares each have(q+1)/2 elements, hence intersect. The resulting point
is smooth. If exactly two coefficients are units and the third has
valuation1, their binary reduction must split. Otherwise a primitive
local isotropic vector forces the first two coordinates divisible by5;
the third is then a unit, and its term has valuation1 while the other
terms have valuation at least2, a contradiction. A split binary form
has smooth nonzero zeros away from the radical point.

There are exactly25^2+25+1=651 canonical projective residue vectors.
Their deterministic enumeration is discovery, not the final witness.
At a smooth zero choose a nonzero coordinate, set it to1, and vary a
different coordinate with nonzero partial derivative. Such a derivative
exists: Euler's identity sum x_l partial_l Q=2Q excludes a sole nonzero
partial in the coordinate set to1. Fix the remaining coordinate to an
exact residue lift in Z[delta_i]. This gives an exact integral quadratic
F(T), an integral seed a, and an original vector v_A(T) affine in T.
The inherited universal local lemma covers more general certified affine
charts as well; FP309's finite schema fixes the standard chart just given.

The prescribed bank uses the651 residue points and eligible variable
choices, with precision levels16,32,64,128. Exact modular Newton is
only a discovery method. The accepted witness uses exact K_i residuals
and coefficients. Although split fibres have suitable local points,
a fixed precision/time cap need not produce their certificates.
Exhaustion or timeout is incomplete, never a negative local result.

## 3. Four actual local points from exact finite data

For each of the FOUR model/fibre pairs, first verify all chart identities,
F in O_(k_i)[T] and a in O_(k_i). If F(a)!=0 and F'(a)!=0, put

 r=v(F(a)), s=v(F'(a)), r>2s.                         (5)

C396's elementary Newton theorem gives a root t with
v(t-a)>=r-s, unique in v(T-a)>s. Briefly, the Newton displacement has
valuation r-s>s; integrality makes the new residual valuation at least
2(r-s), while the derivative valuation stays s. Iteration converges
in the complete valuation ring and the divided-difference identity
proves uniqueness in that ball. These steps require the integral
normalization, as the counterexample in Section0 shows.

If F(a)=0 exactly, use t=a as a separate branch, with no expression
involving the undefined infinite difference r-s. A zero derivative
there is allowed only without a uniqueness assertion. In every branch
certify that v_A(t) is nonzero modulo the radical. For the standard
chart a fixed quotient coordinate1 provides this directly; for an
arbitrary exact-root chart retain an explicit nonzero quotient check.
The complete congruence identity identifies this as an actual point
on the original quotient conic over k_i. The surrogate v_A(a) over K_i
need not itself be a conic point in the nonroot branch.

## 4. Twelve polar stability records and signed squareclasses

For each model, each A in{W,V} and each physical factor j, form the
actual original octad polar in that same chart:

 p_(A,j)(T)=u_j^t M_i(A)v_A(T)=b_(A,j)+c_(A,j)(T-a). (6)

The global octad value and slope are transported into the SAME accepted
degree16 field and integral basis. Verify the entire affine polynomial
identity; a vanishing derivative at one point of an unverified polynomial
does not suffice. Require b_(A,j)!=0 in every multiplicative field factor.

Write w_j for the normalized integer valuation and e_j=e(L_(i,j)/k_i).
Then w_j restricts to e_j v. Under (5), the sufficient strict condition is

      w_j(c_(A,j))+e_j(r-s)>w_j(b_(A,j)).             (7)

It gives p_(A,j)(t)/b_(A,j) in1+m_j, which consists of squares at odd
residue characteristic. Hence the true polar is nonzero and has the
same local squareclass. Certified LOWER bounds on the slope valuation
may replace it in (7); overestimates may not. A verified zero slope or
the exact-root equality t=a gives equality of values without (7).
All signed valuations, including negative values of b or c, are covered.

For clarity, a particularly cheap conservative bound is rigorous here.
If c=sum_l q_l B_l in the certified GLOBAL INTEGRAL octad basis B_l,
q_l in Q and c!=0, then

     w_j(c)>= e_j min_(q_l!=0) v_5(q_l).             (8)

Indeed w_j(B_l)>=0 and k_i/Q5 is unramified, so w_j(q_l)=e_j v_5(q_l).
The ultrametric inequality proves (8), including cancellation and
negative coefficients/valuations. It does not require that the B_l
form a local orthogonal basis. It is invalid if one silently uses a
nonintegral power basis or the wrong ground ramification multiplier.
Exact zero is tested before taking the minimum of an empty set.

Each finite normalization may be certified by an exact identity

       b_(A,j)=pi_j^n a_j/b_j,
       a_j,b_j integral and nonzero modulo P_j.      (9)

For negative n interpret (9) after multiplying by the appropriate
positive power. Together with pi_j in P_j minus P_j^2, it proves the
signed valuation n and normalized residue res(a_j)/res(b_j). The
generic denominator-clearing lemma already accepted in C365 supplies
a possible discovery method; the checker only needs the exact fraction
identity, integral coordinates and both nonzero residues. Reuse the
SAME T277 pi_j and residue map for old and new values. No general
factorization, degree56 order computation or new class-group premise
is needed for (9).

Apply (7) or its exact branch to ALL TWELVE records, not only a ratio
whose numerator and denominator errors might cancel. The six surrogate
ratios X_(i,j)=b_(V,j)/b_(W,j) then have the true local ratio squareclasses.
Their signed valuations are n_V-n_W and their normalized-unit character
bits are the XOR of the two unit bits, in that SAME uniformizer frame.

C396's surface/BPS comparison now gives

             j_N[X_i]=h_i=beta_i*kappa(D_V).         (10)

The auxiliary common section is chosen regular and nonvanishing at the
evaluation support by semilocal trivialization; its value is only one
ground scalar. All polar choices and octad vectors are consistent at
V and W. This identifies the actual beta class, not merely its fake
incidence image. The norm of the true LOCAL X_i is square in k_i.
This conclusion does not require or assert square global norm of the
K_i surrogate, and it never asserts a global rational conic point.

## 5. Complete Hilbert table and both ambient characters

For every i, j and l=0,...,10, retain the T277 valuation and normalized
unit of the SAME g_l at factor j. For a uniformizer pi in ANY odd local
field of residue cardinality q, and x=pi^a u,y=pi^b v, the exact formula is

 bit(x,y)=((q-1)/2 mod2)(a mod2)(b mod2)
          +(a mod2) bit_chi(v)+(b mod2) bit_chi(u)    (11)

in F2. It includes negative a,b. Here q=625 in each physical factor,
with its full residue polynomial, not merely the ground cardinality25.
The native exact Hilbert call is compared with the independently
reconstructed formula and signed residue arithmetic. No reported bit,
valuation or zero/nonzero flag substitutes for its witness.

Let h_(i,j,l)=bit(g_l,X_i) in L_(i,j). All33 entries per model,
66 total, are required. C346/C384 and (10) give

 a_(i,l)=sum_(j=0)^2 h_(i,j,l),
 chi_h,i(z)=sum_l z_l a_(i,l)=lambda_i(rho_i(z),h_i). (12)

Corestriction contributes NO local-degree multiplier. The invariant-bit
map sends0 and1/2 to0 and1; it is not multiplication by2 within Q/Z.
Norm-square and O=0 supply scalar/lift independence in the exact local
quotient. Full-H1 alternation is not assumed.

Write F5_i for the accepted complete11x11 alternating pullback matrix.
Coordinate vectors are columns and matrices are rows. Recover

 chi_d,i(z)=z^t F5_i ell=lambda_i(rho_i(z),d_i).       (13)

For EVERY z in F2^11, (3) and nondegeneracy imply

 rho_i(z) in U5_i IFF chi_d,i(z)=chi_h,i(z)=0.         (14)

Indeed U5_i is Lagrangian, hence equals its orthogonal complement,
and d_i,h_i form a basis. Formula(14) is an exact beta-IMAGE criterion;
it is not an iff for a chosen full H1 lift to be Kummer. The two lifts
can differ by the non-Kummer c_(i,5).

Every ambient mask0,...,2047 is checked in EACH model, using bit l for
g_l. Neither an optimized XOR table nor a complete list licenses an
infinite-to-finite claim: linearity (12)--(14) proves the full finite
coordinate domain independently. All22 NEW chi_h coefficients, all22
source-derived chi_d coefficients and all4096 mask records are retained.

The original tau components are

 t_(i,j)=h_(i,j,6)+h_(i,j,9),
 tau_i=sum_j t_(i,j)=chi_h,i(576).                    (15)

Their identity with the product g6*g9 is checked using its complete
sixteen-coordinate exact product and the full signed valuation/unit-pair
formula (11), not addition of square indicators. All SIX component bits
and BOTH totals are retained, together with their componentwise XOR check.

## 6. Exact classification of ALL eleven spaces

The ENTIRE C395 list, for each own model, consists of all subspaces
containing ell inside the three distinct dimension3 spaces

 N0=<280,576,1080>, N1=<164,576,1080>,
 N2=<444,576,1080>.                                  (16)

Their common pairwise intersection is calK=<576,1080>, with ell in
calK. The distinct list contains one line, seven planes and three
dimension3 spaces. All restrictions of the five accepted cup forms
vanish on every listed space. In particular, for EVERY vector z of
every listed H, since ell is also in H,

                    chi_d,i(z)=0.                   (17)

Thus (14) on these spaces reduces to vanishing of the SAME chi_h,i
on the ENTIRE H. Retain its full basis restriction AND all vectors.
No vectorwise choice of a different candidate branch is allowed.

C396 proves rho_i(calK)=rho_i(Nj)=U5_i*, an isotropic two-plane
containing d_i. With x_i=rho_i(576), U5_i*=<d_i,x_i>, and

                  tau_i=0 IFF U5_i*=U5_i.            (18)

If tau_i=0, (18) gives rho_i(H) subset U5_i for ALL ELEVEN spaces.
Every one passes THIS projected local test. This says nothing about
which unprojected H1 lift is Kummer or which space is globally realized.

If tau_i=1, chi_h,i is nonzero on calK and vanishes on ell, so

 ker(chi_h,i|calK)=<ell>,
 Pj=Nj intersect ker chi_h,i has dimension2.          (19)

The three Pj are distinct. If Pj=Pk for j!=k, that plane is contained
in Nj intersect Nk=calK, hence equals calK, contradicting its nonzero
character. Also Pj intersect Pk=<ell>. Each Nj has only one dimension2
subspace on which this nonzero character vanishes, namely Pj. Every
listed space lies in at least one Nj. Consequently EXACTLY P0,P1,P2
and <ell> survive among the eleven: three planes and the known line.
This conclusion covers the whole list, including all smaller spaces;
it uses no unproved extension of an arbitrary smaller space to an old
maximal candidate. The certificate records the actual canonical bases,
full vector union and maximum dimension in either outcome.

## 7. EVERY FULL Selmer class and evidence boundary

For EVERY xi in T_i, its localization is in the full local Kummer
space W5_i and has zero obstruction, hence beta_i*(xi_5) lies in U5_i.
The actual localization/coordinate map is rho_i, so T0_i satisfies
(14). C395 places the ENTIRE T0_i in one of the accepted common-plane
branches, not different branches for different vectors. The complete
finite classification above therefore bounds its dimension.

For EACH model separately, if its verified tau_i=1 then

 1<=dim T_i=dim T0_i<=2,
 4<=rank J_i(K_i)<=dim FULL Sel2(J_i/K_i)=3+dim T0_i<=5. (20)

If its verified tau_i=0, the current1..3/full4..6 bounds remain. Before
the complete paired certificate no bit, survivor or improvement is
asserted. A conic/root point certificate is a local existence witness;
it is not a globally rational point, a Mordell--Weil generator or an
exact Selmer computation. Identifying beta(W5_i^0) does not resolve
the remaining global<c> lift compatibility.

The new finite E2 obligation is ENTIRE BOTH models/four conic identities
and point certificates/twelve polar-factor stability records/six ratio
classes/66 symbols/22 new chi_h coefficients/both full chi_d rows/
4096 ambient masks/22
whole-space decisions/six tau components/two totals, with exact source
associations and the entire paired model0 pilot projection. Its E1
application uses C396 and the preceding universal reasoning. Generic
controls or one model cannot replace the full endpoint.

ALL119 whole inherited scopes remain: EVERY allowed S, full Pic/H2/
Brauer/cohomology/ideal-unit data, absolute versus supported distinctions,
ALL global/local Kummer and FULL usual all-place Selmer, original maps,
EVERY fibre/extension, signed primitive inputs, ALL6 systems, BOTH norms
of the SAME element, reverse-FIRST, ANY permitted equipped/radical
embedding, signed/zero coordinates, properb6/BOTH traces, local7 separate
zero, SAME embeddings and EVERY height. S* is complex plus EXACTLY five
ground primes above210 and ALL12 octad primes. T264 remains
0<abs(z)<=200000 and0<abs(x^5)<2abs(z^7). No arbitrary-extension rank,
GRH, new class/unit saturation, formal/E3+, signature/Fermat exclusion
or Beal verdict follows. Failed FP302/FP304 endpoints stay failed under
their original entire contracts; this different local5 certificate
does not retroactively complete them.
