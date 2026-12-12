# T322: complete paired Chabauty certificate bridge

2026-10-05 UTC. Working E1 argument, covering the entire selected (A)-(E).
This is a proof/source endpoint. It computes no logarithm entry or actual
matrix rank and asserts no newly verified residue-ball uniqueness.

The exact input is `input.json`, 1127 bytes, SHA256
`cd58c9afe3bc9734c722a45268368e162ffb4de1f57bf78a7a6b72ee8056d7d0`.
Incorporate ALL 143 WHOLE accepted statement AND scope rows in
`accepted-inputs.json`, 2316926 bytes, SHA256
`73e3b5d3f3e229c5857e3e49182fa0a17f3d537dd9b49f4da1d97c2b4c18609f`,
and ALL 4231 entries of `input-pins.json`, 858002 bytes, SHA256
`9d4459c8d0c0bdb5a0254ee2ef9f20b6630ed765679531237e1f727e54206348`.
Prior 141 rows/3902 pins and the entire new C419/C420 are retained. The
complete bound texts, with their own domains and evidence levels, are the
inherited premises; reminders below never replace their full statements or
scopes. Source versions, precise locators and limitations are in
`source-applicability.md` and `source-check.json`.

## 0. Falsifiers before the proof

1. Set D=0 and m=1. Choosing a nontrivial displacement of an Abel chart
   gives on-curve endpoints with the right reductions but a nonzero class.
   Such endpoints cannot certify the logarithm of mD. Actual divisor-class
   equality, not just membership and congruence, is mandatory.
2. Three collinear distinct points on a smooth plane quartic annihilate a
   nonzero canonical differential simultaneously. The evaluation matrix
   is singular. Distinctness alone is not the Abel-chart hypothesis.
3. At p=2, the primitive t-t^2/2 has derivative 1 at 0 but roots 0 and 2
   in 2 Z_2. The odd-prime whole-ball estimate below cannot simply be
   transported to a dyadic ball.
4. At the precision boundary N=a_r, a top diagonal entry p^N can be
   cancelled by an allowed p^N perturbation. Actual rank can then change.
   For example, take a tall matrix with top diagonal (1,...,1,p^N), lower
   rows zero, and subtract p^N in that last diagonal entry. The strict
   inequality a_r<N is necessary for the stated certificate.
5. Replacing a primitive integral kernel row by p times that row keeps
   its Q_p-span but destroys its status as a basis of the integral kernel
   and can make its reduction zero. Rational nullspace dimension alone
   does not certify the reduced annihilator.
6. A conjugate-model calculation at one place is not both embeddings of
   one fixed curve. The same global integer coefficients must occur in
   the two local expansions of any one global class.
7. Global rank four does not imply rank four of a displayed p-adic
   logarithm matrix, nor rank two of its derivative test. A finite zero,
   a missing tail estimate, or a modular class identity is insufficient.
   Even ten successful known-point tests would not establish that every
   global point belongs to one of their paired balls.
8. An index divisible by p is allowed in the finite-index argument.
   Demanding integral coefficients after division by that index would
   incorrectly exclude a valid case. Conversely, good reduction of a
   curve does not supply all of the integral-basis hypotheses of the
   Balakrishnan--Tuitman algorithm.

## 1. Local setting and the translated degree-three Abel chart

Fix ANY odd prime p, R=Z_p, k=Q_p, and a smooth proper geometrically
integral plane quartic C/R. Write J/R for its relative Jacobian, which is
an abelian scheme, and choose a section W. Let omega_1,omega_2,omega_3
be an R-basis of H^0(C,Omega^1_{C/R}). For a section A, its residue disc
B(A) consists of all k-points with the same reduction as A. Properness
identifies these k-points with R-sections. A good parameter t at A has
t(A)=0 and gives B(A) bijectively as pR; its reduction is a uniformizer
at the special point. Integral regular differentials have coefficients
in R[[t]]. These are integral, smooth-model parameters, not arbitrary
rescalings of a generic-fibre parameter.

Choose ANY three sections A_1,A_2,A_3 with distinct, noncollinear special
points. The auxiliary W may be A_1, so choosing W imposes no extra
existence hypothesis on this universal three-section statement. Put
E_0=A_1+A_2+A_3. Consider

  Psi : B(A_1) x B(A_2) x B(A_3) -> J_1(R),
  (A'_1,A'_2,A'_3) |-> [A'_1+A'_2+A'_3-E_0],                 (1)

where J_1(R)=ker(J(R)->J(F_p)). The relative divisor and Abel maps are
defined over R. The differential of (1), paired with omega_j, has columns

  ((omega_1/dt_nu)(A_nu),...,(omega_3/dt_nu)(A_nu))^t.       (2)

Indeed the Abel pullback of an invariant differential is the corresponding
curve differential, and on a product it is their sum. Milne Proposition
2.2 and Proposition 5.3 identify these maps. Formation of the regular
differential module commutes with reduction for this smooth proper family;
on the special fibre the plane canonical sheaf is O_C(1). Evaluation at
the three points in a basis of canonical differentials is, up to invertible
basis and column factors, their homogeneous coordinate matrix. Noncollinearity
therefore says exactly that (2) has unit determinant. Equivalently,
h^0(E_0 bar)=1 by Riemann--Roch and the absence of a line through all
three points; Milne Theorem 5.1(b) gives the same Abel differential test.
This argument includes p=3: it never divides by 3! or assumes the degree
of the ordered-to-symmetric quotient is a unit. Distinct residue discs
already distinguish the three factors.

For completeness, the unit differential proves a statement about the
ENTIRE residue polydisc. Choose integral formal coordinates x at the
identity of the smooth group J/R. The map (1) has formal expansion
F(t) in R[[t_1,t_2,t_3]]^3 with F(0)=0 and unit linear matrix L.
For every y in (pR)^3, start t=0 modulo p. If F(t)=y modulo p^n,
the correction t+p^n e is uniquely determined modulo p^{n+1} by
L e=(y-F(t))/p^n modulo p. At every t in (pR)^3 the Jacobian reduces
to L. The compatible corrections converge, and uniqueness at each level
proves uniqueness of the limit. Substitution converges because every
variable lies in pR. Thus (1) is bijective onto J_1(R), not merely an
injective map on a smaller unspecified neighborhood.

Let D be ANY element of J(k), and m ANY positive integer with
m Dbar=0 in J(F_p). Properness extends D to R; hence mD is in J_1(R).
The preceding bijection gives a UNIQUE ordered triple of endpoints in the
three fixed discs such that

  [E'-E_0]=mD,  E'=A'_1+A'_2+A'_3.                         (3)

An underlying global divisor representing D may have arbitrary closed,
nonsplit or repeated support. Nothing in this local statement requires
that divisor to split over its global field. The reference and endpoint
sections themselves need only be defined over k.

## 2. Logarithm identity and the exact class obligation

For a regular differential omega on C_k, identify it with the invariant
differential on J_k under the Abel pullback and define log_omega(D) by
the abelian integration pairing from 0 to D. This is additive in D and
k-linear in omega. On a formal disc it is integration of the regular
power series; translations on J preserve invariant differentials.
These are the properties recorded in Siksek section 3, pp.769-770.
They also follow by the characteristic-zero formal group logarithm and
extension to J(k): multiply into the formal group and divide by the
same nonzero integer, with additivity making the extension independent.

Pulling an invariant form back through (1) gives the sum of its three
curve pullbacks. Its primitive is zero at the reference triple. Therefore
the ACTUAL equality (3) gives, for every omega,

  m log_omega(D) = sum_(nu=1)^3 integral_(A_nu)^(A'_nu) omega. (4)

Each integral on the right is within one disc. Formula (4) retains the
global class information through (3); it does not discard an unknown
constant between distinct discs.

For a numerical certificate, a description of genuine roots/endpoints
and a certified actual equality (3) are separate requirements. A valid
method may prove exact divisor identities along an addition graph,
exact function-field identities, or another proved class-arithmetic
algorithm with all branch and precision hypotheses checked. There is
no selected implementation here. Curve equations and congruences alone,
or a claimed equality modulo p^N, do not discharge (3). The uniqueness
theorem describes the correct endpoints but does not turn arbitrary
approximations into certificates of them. Exact roots may be specified
by equations, isolating residue conditions and a proved lifting theorem;
they need not have finite rational coordinates.

## 3. Entire integration tails and finite arithmetic precision

Normalize v=v_p by v(p)=1 and v(0)=infinity. Suppose on one good chart

  omega=sum_(k>=1) c_(k-1) t^(k-1) dt,   v(c_j)>=-b,

where b is a fixed nonnegative integer applying to EVERY coefficient.
Let z_0,z_1 be endpoint parameters with v(z_i)>=s, an integer s>=1.
Either endpoint may be zero. The primitive difference is

  I=sum_(k>=1) c_(k-1)(z_1^k-z_0^k)/k.                    (5)

Each summand has valuation at least k*s-v_p(k)-b. For all k>=1,
v_p(k)<=floor(log_p(k)). Furthermore

  k*s-floor(log_p(k))

is nondecreasing with integer k: upon replacing k by k+1 the floor
increases by either zero or one, and the linear term increases by
s>=1. This expression tends to infinity. Consequently, if terms
1,...,r_0 are retained, where the cutoff r_0>=0 is an integer, the ENTIRE omitted tail lies in

  p^B Z_p,  B=(r_0+1)*s-floor(log_p(r_0+1))-b.             (6)

Here p^B Z_p denotes a valuation ideal in k if B is negative. In
particular B>=N is a finite sufficient certificate for tail precision
N, and such a cutoff exists for every required finite N. The proof covers
all k>r_0, including omitted indices divisible by high powers of p.
A bound on a finite sample of coefficients is not the assumed bound
on every c_j. For an integral regular form in a good parameter b=0
is supplied by regularity on the integral formal chart. A fixed scalar
or a proved denominator bound gives other b. Exact zero forms, equal
endpoints and polynomial primitives cause no exception; cancellation
can improve precision but is not needed for (6).

The retained finite sum has its OWN error obligation. A ball (a,N)
means a known exact quantity x satisfies v(x-a)>=N; it is not an exact
number unless separately so specified. Define lower(a,N)=min(v(a),N).
For two such inputs, addition has error at least min(N_x,N_y), and
multiplication can use

  min(N_x+lower(y), N_y+lower(x)).                         (7)

The error cross-term is included by these lower bounds. Inversion
requires v(a)<N, so v(x)=v(a), and then has precision N-2v(a).
These assertions follow by subtracting the exact expressions; for
inversion use 1/x-1/a=(a-x)/(a*x). They permit signed valuations and
propagate all coefficient and endpoint errors through every retained
power and division. A ball containing zero does not prove zero,
denominator nonvanishing, a degree drop, or an equality branch.

If the right side of (4) is certified modulo p^N, division by m gives
log_omega(D) modulo p^(N-v_p(m)). To promise absolute precision L
after division, both whole-tail and finite-sum errors must therefore
be at least L+v_p(m) before division. Summing finitely many integrals
takes the minimum guaranteed precision; no archimedean error summation
is used. Keeping a single common m-scaled matrix is also valid since
m is nonzero in k. Scaling the entire matrix by any common nonzero
scalar preserves its exact rational AND integral left kernels.
Independently rescaling different rows is not the same operation; it
requires the corresponding change of differential and derivative data,
and a fresh check of the needed integrality conditions.

## 4. Exact saturated kernel from finite-precision Smith data

This lemma holds for EVERY prime p, EVERY 1<=r<n, and EVERY integral
n by r matrices S,S_0 over R=Z_p. Suppose S-S_0 is in p^N M_(n,r)(R),
where N>=1. Suppose U in GL_n(R), V in GL_r(R) are integral unimodular
and the following FULL matrix congruence is certified:

  U S_0 V = [diag(p^a_1,...,p^a_r);0] modulo p^N,
  0<=a_1<=...<=a_r<N.                                    (8)

The congruence need not be an exact Smith normal form. Write the exact
matrix U S V as [A;B], with A square r by r. Put D_a=diag(p^a_j).
There exist integral E,F with

  A=D_a+p^N E=(I+p^N E D_a^(-1))D_a,  B=p^N F.

Every entry of p^N E D_a^(-1) is in p^(N-a_r)R, which is contained
in pR. The inverse of I plus this matrix exists by the convergent
geometric series and is integral. Hence A is invertible, entries of
A^(-1) have valuation at least -a_r, and S has exact rank r. The
following EXACT matrix, although it need not be calculated exactly,
is well-defined:

  K=[-B A^(-1) | I_(n-r)] U.                              (9)

It satisfies KS=0 and

  K=U_bottom modulo p^(N-a_r),                           (10)

where U_bottom consists of the last n-r rows. All rows of K are
integral. They form a basis of the ENTIRE integral left kernel:
if x in R^n and xS=0, write xU^(-1)=(u,v). Then uA+vB=0, so
u=-v B A^(-1) and x=vK with v in R^(n-r). The last identity also
proves independence. Thus the kernel is saturated: if px is in it,
then xS=0 because R has no p-torsion. Equivalently R^n/kernel is
torsion-free. No presumed exact zero row of S_0 was used.

In particular (8), together with the independently certified input
error S-S_0, determines the reduction of a genuine primitive kernel
basis from finite data. It is enough to retain exact integral lifts of
U,V with unit determinants and verify their congruence modulo p^N;
no unique normal form or canonical basis is required. Any other R-basis
of this kernel differs by GL_(n-r)(R), so the rank of its reduced
product with any integral derivative matrix is unchanged. The case
a_r=0,N=1 is included. The case a_r=N, a missing diagonal, or an
unresolved matrix precision fails the hypotheses and yields no rank
or uniqueness conclusion. A merely rational basis with denominators
cleared row by row need not satisfy this lemma.

## 5. Odd-prime analytic remainder on a whole residue disc

Let p be odd, let t be a good parameter centered at a point Q, and
let omega=(gamma_0+gamma_1 t+...)dt with every gamma_j integral.
For z in pR, direct integration gives

  integral_Q^P omega=gamma_0 z+z^2 beta(z), beta(z) in R.   (11)

Indeed, for every k>=2, v_p(k)<=k-2. For k=2 this uses p odd.
For k>=3, if v_p(k)=a>=1 then k>=3^a>=a+2; the a=0 case is
immediate. Thus each term gamma_(k-1) z^(k-2)/k is integral.
Their valuations tend to infinity for z in pR, so their entire sum
is integral. At z=0 define the limit by the same convergent series.
More precisely, if v(z)>=s>=1, the error in (11) is in p^(2s)R.
This proves the needed whole-disc estimate, rather than only a
formal first-order expression. It is the split unramified case of
Siksek Lemma 3.2. The p=2 falsifier explains the prime restriction.

## 6. Paired split-quadratic criterion for EVERY global point

Let K be ANY quadratic number field and p ANY odd rational prime
split in K. Label its TWO completions k_1,k_2, both Q_p. Let C/K be
smooth, proper and geometrically integral of genus three, with good
reduction at BOTH places and a K-rational base point W. Choose a smooth
proper integral model at each place, an integral differential basis
omega_(v,1),omega_(v,2),omega_(v,3), and FOUR actual independent classes
D_1,...,D_4 generating a finite-index subgroup H of J(K). No assumption
on the exact torsion subgroup, coprimality of [J(K):H] to p, or a Q-model
of C is made. This section does not require a plane presentation; the
plane presentation in section 1 supplies a particular certificate route.
For the assertion at any Q in C(K), W may be chosen to be Q. Thus an
auxiliary base point adds no hypothesis to the universal EVERY-Q criterion;
if C(K) is empty, that quantified criterion is vacuous.

Stack the SAME ordered four classes at the two places into

  T_(v,j),h = log_(omega_(v,j))(D_h),   T in M_(6,4)(Q_p). (12)

Choose any common nonzero scalar c such that S=cT is integral.
Require a certified approximation and the hypotheses (8) with n=6,r=4.
This is an additional rank/precision antecedent; global rank four does
not establish it. Section 4 supplies the two-row exact integral kernel
K_T, with known reduction. Multiplication by c changes neither kernel.

For ANY Q in C(K), at each place choose a good uniformizer z_v centered
at its actual local image. Define the integral 6 by 2 matrix

  A_Q = diag(a_1,a_2),
  a_v=((omega_(v,1)/dz_v)(Q),...,(omega_(v,3)/dz_v)(Q))^t. (13)

Here diag means the first three rows have only first column a_1 and
the last three rows only second column a_2. If

  rank_Fp( K_T A_Q modulo p )=2,                         (14)

then

  {P in C(K): red_1(P)=red_1(Q), red_2(P)=red_2(Q)}={Q}.   (15)

Proof. Let M=[J(K):H], a finite positive integer. For ANY such P there
are integers n_h with M[P-Q]=sum n_h D_h. The SAME n_h occur at both
places, since this is one equality of global classes. Additivity of
the integration pairing gives the stacked local integral vector
I(P-Q)=T(n_1/M,...,n_4/M)^t. These coefficients may be nonintegral
at p; the equality is over Q_p and remains valid. Hence K_T I(P-Q)=0.

If P differs from Q, at least one parameter z_v is nonzero. Set
s=min(v_p(z_1),v_p(z_2)); it is finite and at least one. Section 5
gives I(P-Q)=A_Q z+e with all entries of e in p^(2s)R. Since K_T is
integral, K_T A_Q z is in p^(2s)R^2. Write z=p^s w with w integral
and nonzero modulo p. Reduction gives (K_T A_Q mod p) wbar=0,
contradicting (14). If both parameters vanish, each good parameter
identifies the point with Q in its disc, so P=Q. This proves (15).
It also covers the case only one parameter is nonzero. Existence of
Q provides the reverse inclusion.

This is precisely the split quadratic genus-three specialization of
Siksek Theorem 2, now with the finite-precision antecedent that certifies
its actual integral kernel. Section 4 permits computing (14) using
U_bottom modulo p and the certified reduction of (13). No exact infinite
kernel entries are needed. A change of integral differential basis or
good uniformizer changes the corresponding data by unit transformations
and does not invalidate the criterion; the transformations must be
recorded consistently, not silently mixed.

There is no assertion that a failed test disproves uniqueness, or that
rank(T)=4 is forced by the rank of J(K). If rank(T)<4 there may be more
annihilators, but that is outside the full-rank certificate (8). The
criterion is universal in Q, without a rational-original-parameter or
height restriction. It proves uniqueness in the specified paired ball,
not that all global points lie in a collection of known balls. A later
covering or sieve theorem would need its own complete hypotheses.

## 7. BOTH original C273 applications and the complete future domain

For EACH i in {0,1}, take the actual original-t C273 curve C_i over its
OWN oriented K_i=Q(delta_i), delta_i^2=-7. Retain the accepted equations,
maps, closed points and SAME embeddings. C277 identifies the rational
W_i as the original unramified t-infinity point, with original place
11 for i=0 and 14 for i=1; this is not the plane line at infinity.
C317 and C403 identify the SAME actual classes

  D_P=[P-W], D_R=[R-W], D_U=[U-W], D_V=[V-W].              (16)

The accepted sorted v_0,v_1 are transported as the historical U,V pair;
any interchange must be made consistently at both places. C403 proves
that these four independent classes generate a subgroup H_i of finite
odd index in J_i(K_i), with [J_i(K_i):H_i]=15[J_i(K_i):B_i]. The index
and global torsion order need not be known for section 6; even divisibility
of the index by 29 would not obstruct its annihilation argument.

C280 gives actual good smooth plane models at BOTH places above 29 for
EACH fixed i, with delta residues 14 and 15, completions Q_29 and
residue field F_29. At all FOUR labels it gives

  #Cbar_i(F_29)=43,   #Jbar_i(F_29)=39069.                 (17)

These are inherited complete verified values, not new computations.
Choose two distinct special points. A line through them cannot be a
component of the smooth geometrically integral quartic, so its
intersection has total degree four and contains at most four distinct
special points. Since 43>4, a third special point lies off that line.
Thus a distinct noncollinear triple EXISTS at each of the four labels.
Smoothness lifts each F_29-point to a Z_29-section by the unit-partial
Hensel argument. No reference triple is actually selected or evaluated
in this cycle, and no assertion that these lifts are K_i-rational is
needed. A common choice

  m=39069=29*1347+6                                      (18)

kills every special Jacobian class by Lagrange's theorem and is a
29-adic unit. Sections 1-3 therefore apply to every class in (16) at
every one of its two places. In particular division by this particular
m loses no 29-adic absolute precision, though all other divisions still
need their own bounds.

For these integral differential bases every tiny integral lies in 29 Z_29:
each term has valuation at least k-v_29(k)>=1. Formula (4) and the
unit m therefore give T_i in 29 M_(6,4)(Z_29). Thus T_i/29 is one
permitted integral common scaling. Its input precision is one less
than that certified for T_i; this algebraic integrality observation
does not supply its entries, rank or Smith exponents.

The complete future numerical domain is ALL

  2 models x 2 places/model x 3 differentials/place x 4 classes
  =48 logarithm entries,

assembled into BOTH 6 by 4 matrices, followed by all TEN conditional
paired tests for Q in {W,P,R,U,V} on EACH model. The two rows of exact
annihilators and the derivative reductions remain future certificate
outputs. Conjugation may be a consistency check but cannot replace one
of the two embeddings of a fixed curve or any of the four label records.
The selected theorem also covers EVERY other Q in each C_i(K_i) with
the same stated test, not only these ten planned specializations.

No one of the 48 entries, no Smith exponent, no derivative rank and no
new residue-ball uniqueness is computed or asserted here. Rank four,
good reduction, and a reference-triple existence proof establish that
the certificate route is mathematically available; they do not certify
any numerical implementation or its successful rank outcome.

## 8. Dependency graph, overlap and boundary of the result

The direct logical graph is:

  C273 + C277 + C280 -> four pointed smooth p29 plane models;
  Milne 2.2/5.1(b)/5.3/8.1 + section 1 -> translated Abel chart;
  actual class identity (3) + integration pairing -> exact (4);
  whole coefficient bounds + finite error propagation -> certified T;
  certified T error + finite data (8) -> exact saturated kernel (9);
  C317 + C403 + odd split good models + (14) -> every-point (15).

The last two arrows with numerical hypotheses are conditional. The new
working result is the full universal certificate bridge and its exact
own-model applicability, not a hidden numerical outcome. T144 already
proves translated-logarithm, finite-index annihilation and precision
principles for a different genus-two rank-one curve over Q. Its Mumford/
Cantor class arithmetic is not an implementation for these plane quartics.
T319 already proves integral charts for a different dyadic local3-torsion
problem, not the p29 translated multiples or paired logarithm matrix.
Siksek's published theorem is reused honestly; the explicit finite-error
Smith correction here makes its exact-kernel premise certifiable without
treating an approximate zero row as exact. BT v4 is a limitation source,
not an imported algorithm with unverified Q-model/integral-basis premises.

All 143 inherited full scopes persist, including the original covers,
EVERY-fibre/extension statements, actual incidence/descent, signed
primitive nonzero Fermat domain, ALL SIX systems and BOTH norms of the
SAME element, reverse-FIRST recovery, equipped/radical choices, proper
b=6 order and both trace conversions, separate local7 zero branch, and
EVERY-height conclusions. Their statements are not extended or weakened
by this p29 application. The original fixed S* and ordinary ALL-place
Selmer/Sha domains remain distinct. C403's rank four, complete ordinary
2-Selmer basis, finite odd indices, all 2-power inclusion isomorphisms
and Sha[2^infinity]=0 without finiteness of all Sha remain unchanged.

C409/C410's full pole-space and CLOSED-divisor/c*g^3 criterion, the
C413/C414 special classifiers, C415/C416 exact own local3-classes, and
C417/C418 finite bank and universal nonsplit descent/derivative theorem
remain WHOLE. Their negative banks do not prove global absence or a
complete height bound. C419/C420's p67 endpoint leaves global torsion
cyclic of UNKNOWN order 1 or 3. None of these questions must be settled
before the finite-index annihilator argument. No odd index, Mordell--Weil
integral basis, global3-class, rational-point census, Beal/signature
exclusion, GRH assertion, finite E2 experiment or E3+ result is added.

The next dependency unlocked is an exact genus-three translated-class
arithmetic certificate and all48 certified logarithms, followed by the
two rank certificates and ten paired derivative tests. It is not a
ready-made implementation. Relative to competing bounded candidates,
the selected bridge has value/tractability/verifiability/information
scores 5/4/5/4 and cost/epistemic-risk scores 2/2 on a 1-5 scale
(higher cost/risk is worse). Those are selection assessments, not
mathematical evidence. A rational-t dimension refinement is unselected
and does not replace the full C_i(K_i) scope.
