# T327: complete rational-original-t paired-ball certificate

2026-10-07 UTC. Working E1 proof of the ENTIRE FP327 implication.
The actual finite classification is conditional on its complete separately
checked E2 certificate. No favorable numerical outcome is presumed here.

Incorporate ALL 149 WHOLE accepted statement AND scope rows in this
package's `accepted-inputs.json`, 2420316 bytes, SHA256
`ecb93e25e5311c6e5dcce2fa2b57d58d636b9d7780a1f93e00eac3708c046a38`,
and ALL 4748 entries of `input-pins.json`, 964271 bytes, SHA256
`829ad50a12c62a7ad6ddd2f84a2bbe5694eb2c038923c07897dd41d159e9177b`.
The prior 148 rows and complete C426 are retained, with the whole closed
C424/C425 packages. Their original assumptions, quantifiers, domains and
evidence levels persist. The reminders below never replace their texts.

## 0. Falsifiers before the proof

The preflight records the selected tests before target work. The following
mathematical counterexamples specify the distinctions protected here.

1. A consistent affine system of rank one does not decide exact existence
   or uniqueness. The systems (u,0,0) and (u,p,0) have the same reduction
   modulo p, but respectively infinitely many roots and no common root.
2. For EVERY N>=1, (u,v,p^(N-1)) has a nonzero residual at precision N,
   whereas (u,v,p^N) has zero residual modulo p^N despite having no exact
   common zero. The system (u,v,0) has an exact common zero. Thus a zero
   cutoff residual cannot certify existence.
3. Merely integer-valued G is insufficient. In one variable,
   f(u)=u^p-p=u-p+p*((u^p-u)/p) has an integer-valued last factor on Z_p
   and an apparently consistent affine reduction as a function. Yet f
   has no Z_p root, since p*v_p(u)=1 is impossible. The factor is not
   restricted integral or 1-Lipschitz. Adding a separate equation v=0
   gives the two-variable version. Our hypothesis is a restricted power
   series with INTEGRAL COEFFICIENTS, not just integral values.
4. A unit derivative at one residue alone does not give whole-polydisc
   uniqueness: u(u-1) has two roots. The uniform affine-plus-pG form,
   or a separately fixed residue class, is essential.
5. Dropping integrality after logarithm normalization loses precision:
   an error p^N in K times an input p^(-1) can have valuation N-1.
   C426's integrality on ALL local classes prevents this, not a sample
   of four integral columns.
6. A map presentation (N,D)=(t*a,t*b) has a simultaneous zero at t=0,
   even if the underlying projective ratio [a:b] is defined there.
   Deleting that point, calling it t=infinity, or cancelling a finite
   approximation of the common factor can be wrong. The unmodified
   cross-product remains necessary, possibly with extra survivors.
7. Replacing a chosen exact Hensel center by its literal residue tuple,
   or treating it as the original point W merely because reductions
   agree, changes the logarithm constant. The class [A-W] must use
   the actual lifted A and actual W. Known points usually have nonzero
   normalized parameter relative to these centers.
8. The universal lemma below includes p=2. Its particular logarithm
   construction here is p=29: the primitive t-t^2/2 at t=2u, divided
   by 2, is u-u^2, whose nonlinear coefficient is a unit. Odd-prime
   normalized-log estimates cannot silently be asserted at p=2.

## 1. Universal whole-polydisc affine and Hensel lemma

Let p be ANY prime. Write R=Z_p. A restricted integral power series in
two variables is a series sum_alpha a_alpha u^alpha with a_alpha in R
and v_p(a_alpha) tending to infinity with total degree. It converges at
EVERY u in R^2. A polynomial is included. Such a function is 1-Lipschitz
for the maximum p-adic norm: a difference of two monomials is an integral
linear combination of the coordinate differences, and passage to the
convergent sum preserves the resulting valuation inequality. Its partial
derivatives are restricted integral as well.

Fix any integer m>=0, c in R^m, B in M_(m,2)(R), and a vector G of m
restricted integral power series. Put

  Phi(u)=c+B*u+p*G(u),       u=(u_1,u_2) in R^2.          (1)

All zero coefficients, signed coefficients, and constant/linear terms of
G are permitted. No claim of positivity, nonzero coordinates, or a finite
height box is part of the domain.

Reduction of (1) is the affine system

  cbar+Bbar*ubar=0 in F_p^m.                              (2)

If (2) is inconsistent, Phi has no zero anywhere in R^2. If it is
consistent and rank(Bbar)<2, the two-row test supplies no further
exclusion or uniqueness assertion. In particular m=0 is the empty
system: (2) is vacuously consistent of rank0 and EVERY u in R^2 is
a common zero. For m=1 only the affine-inconsistency or rank<2 branch
is available. No pair of distinct rows exists in either case.

Suppose rows I=(i,j), i<j, give a unit 2-by-2 submatrix B_I. The two
selected equations have exactly ONE root in the ENTIRE R^2. Indeed

  u |-> -B_I^(-1)(c_I+p*G_I(u))                          (3)

maps R^2 to itself and is a contraction with Lipschitz constant at most
p^(-1). Completeness gives a unique fixed point u*, which is precisely
the root of Phi_I. This proof applies to ANY selected unit row pair,
not only a particular canonical pair. It does not assert that all m
equations vanish at u*.

Equivalently, let u^(1) be the unique solution of the selected two
equations modulo p. If u^(n) solves them modulo p^n, then

  u^(n+1)=u^(n)+p^n*e,
  B_I*e = -Phi_I(u^(n))/p^n modulo p                    (4)

gives the unique lift modulo p^(n+1). To justify (4), the linear part
contributes p^n B_I e; the 1-Lipschitz property makes the difference
p(G_I(u+p^n e)-G_I(u)) divisible by p^(n+1). Thus the SAME B_I modulo p
is valid at every level, including p=2. The compatible vectors converge
to u*. Conversely every selected-equation solution modulo p^N equals
u* modulo p^N, by the same inductive uniqueness. Here N is ANY integer
N>=1; for N=1 only the initial affine solve is needed.

For a finite certificate, suppose an integral polynomial Phi_N is
coefficientwise congruent to the exact restricted Phi modulo p^N.
Only finitely many coefficients can be nonzero modulo p^N. The error
is p^N times a restricted integral series, so the congruence holds
uniformly on ALL R^2, not only at sampled values. Coefficientwise
congruence is sufficient, though any separately proved uniform error
with the same exact hypotheses would suffice for the residual test.

Let u_N solve the two selected equations modulo p^N, as checked using
Phi_N and all lift records. Then u_N=u* modulo p^N. Every component
of Phi is 1-Lipschitz, so for every row h,

  Phi_h(u*) = (Phi_N)_h(u_N) modulo p^N.                 (5)

If ANY row outside I has a nonzero right side, no common zero of all
m equations exists: any such zero would have to be u*, contradicting
(5). If there ARE additional rows and all those residues vanish, the
full system has one solution modulo p^N, but the finite residual test
alone leaves exact common existence UNRESOLVED. The selected two exact
equations still have their unique root. If m=2, there are NO additional
rows: the selected pair is the entire system, and u* is already its
exact unique common zero. Thus vacuous residual conditions are not
mistaken for an unresolved extra equation.

For a consistent full-rank affine system, all rows in (2) are satisfied
by its unique solution; otherwise its inconsistency already excludes.
The finite algorithm therefore covers exactly these branches:
affine inconsistency; consistent rank<2; or consistent rank2 with its
full lift and residual decision. No success branch depends on guessing
what a vanished finite residual does at the next digit.

## 2. The original map and a necessary equation at every point

For EACH i=0,1 retain the original-t C273 curve C_i over its OWN oriented
K_i=Q(delta_i), delta_i^2=-7, and the original map t_i:C_i->P^1 of
degree 15. The authoritative rational function is `models[i].inverse[0]`
of the complete T239 certificate. Its variables are u=X/Z and v=Y/Z.
Both source numerator and denominator have total degree five. For their
coefficients n_ab,d_ab, define the SAME-degree homogeneous sections

  N_i=sum n_ab X^a Y^b Z^(5-a-b),
  D_i=sum d_ab X^a Y^b Z^(5-a-b).                        (6)

Their ratio in the actual function field is t_i. Both are nonzero
sections of O_C(5); their zero divisors have degree 20. The common
fixed divisor has degree 20-15=5. This generic-fibre fact does not
identify its reduction, supply an integral extension of t_i on a
chosen model, or justify removal of any simultaneous special zero.

At EACH own29 embedding r=14,15, multiply BOTH N_i and D_i by the SAME
documented nonzero scalar so their coefficients are integral. The actual
protocol chooses a positive rational L/G per model: L is the lcm of ALL
rational denominators in BOTH polynomials and BOTH field components;
G is the gcd of ALL integer components after multiplication by L. The
resulting exact homogeneous coefficients are integers A+B*delta_i.
Both L and G must be29-units in this selected application; this is a
required finite source check, not a reason to raise target precision.
Evaluation of the integral coefficients at the accepted delta lift
therefore gives precision8. The positive L/G rule is conjugation-covariant.
Independent numerator/denominator scaling would change the map and is
forbidden. No later finite cancellation strengthens an inconvenient output.

Let a global Q in C_i(K_i) have t_i(Q)=theta in P^1(Q). At any point of
the smooth curve, trivialize O_C(5) and factor the common order of N_i,D_i
in its local DVR. The remaining pair has a unit entry and represents
the unique projective extension of their generic ratio, which is t_i.
Consequently, if theta=[a:b] with a,b in Q not both zero, then

  b*N_i(Q)-a*D_i(Q)=0.                                  (7)

The equality remains true at a common zero, even though it may then be
vacuous. For theta=infinity it says D_i(Q)=0. Apply the SAME two field
embeddings to the SAME Q and theta. Since a,b are rational, (7) gives
the necessary equation

  E(Q_+,Q_-)=N_+(Q_+)*D_-(Q_-)
               -N_-(Q_-)*D_+(Q_+)=0.                   (8)

The chosen local common scalars only multiply E by a nonzero product.
Changing homogeneous representatives at either place multiplies the
corresponding N,D by the same fifth power; zero remains zero. On a
fixed good chart, normalizations are by units. Thus (8) is necessary
at poles, t=0, t=1, infinity, and every common zero, without assuming
an integral morphism or identifying every E-zero with rational t.

For a general independent pair of local points, (8) alone need not
imply that a global point exists. At common zeros it need not even
imply equality of the extended t-values. Only its necessity is used.

## 3. All local centers and actual logarithm constants

C280 supplies a smooth proper plane model at EACH of the four own
labels (i,r)=(0,14),(0,15),(1,14),(1,15), with EXACTLY 43 special
F_29-points and special Jacobian order m=39069. Every local point
extends by properness and reduces to one of those 43 points. Thus
the 43^2 paired balls for each fixed model cover every global point,
before any rational-t restriction. They are disjoint by their ordered
reductions. Closed original boundary points Q,S and all infinity
charts are included in this complete local enumeration.

At each residue point choose the protocol's first unit coordinate
X_a=1 and a free coordinate for which the other affine partial of the
exact quartic is a unit. Hold the free coordinate at its canonical
integer residue. Hensel's theorem gives one EXACT dependent constant
in the specified residue, defining the center A. The center is generally
only Q_29-rational; its literal residue tuple is not presumed to satisfy
the characteristic-zero quartic. The implicit formal series has integral
coefficients because each recursion divides by that same unit partial.

If z denotes the free-coordinate difference from A, the ENTIRE residue
disc is parametrized by z in 29 Z_29. Write z=29u, u in Z_29. Each
projective coordinate in this fixed chart has an integral series in z,
and after this substitution is a restricted integral series in u.
The parameterization is bijective on the whole disc: the unit implicit
equation has a unique dependent lift for each free value. It is not
merely a truncated approximate curve.

There are ALL 172 such centers, 43 at each of four labels. For EACH
center compute the ACTUAL local class [A-W], with W the original C277
point at that same embedding. A center reducing to W need not equal W.
C423's universal point-embedding theorem covers ANY pair of sections,
including equality and coincident reductions. The SAME exact line ell
through W gives the degree-eight representative for [A-W]. Its full
product/colon operations have the exact generic and special ranks
supplied by that theorem, so certified unit-pivot computations modulo
29^8 represent reductions of exact operations at unchanged precision.
Finite zero rows alone never supply those ranks.

Apply a fresh COMPLETE signed addflip graph with terminal integer
coefficient +39069 to EACH of these 172 input classes. Every node has
the sign a_new=-(a_left+a_right). C423 proves the exact class represented
at every node, including repeated/nonsplit/overlapping divisor support.
The old sixteen multiples represent their old four global columns;
they are not the arbitrary-center constants needed here. Complete
F_29 terminal equality tests are residue tests only. Lagrange's theorem
in the ACTUAL special Jacobian proves m[A-W] is in the formal kernel,
and m=29*1347+6 is a unit.

Use C425's complete translated extraction on every terminal class,
with a distinct noncollinear reference triple outside ell. Its two
negative-sum addflips, full product/colon, leading jets, primitive
sextic and three simple endpoints prove the ACTUAL identity

  [E'_A-E_0]=39069[A-W].                                (9)

All hypotheses are local and permit these Q_29 centers; global rationality
or split global support is not required. The reference triple exists by
the accepted count43 and the line-intersection bound4. The fixed complete
triple data may be supplied by the accepted C424 label; every new class
still receives its whole extraction. Applying the exact C421 logarithm
identity to (9), and all C425 finite/tail bounds, gives ALL 516 actual
logarithm entries modulo 29^8, three per center, in the SAME signed
integral X,Y,Z differential basis used by C424/C425.

C426 applies to EVERY local Jacobian class, so these center logarithms
are exactly in 29 Z_29^3, independently of the finite divisibility check.
Put l_A=log([A-W])/29 in Z_29^3. The recorded logarithms determine l_A
modulo 29^7. This is where one digit is lost. Zero residues do not assert
that an exact logarithm or an exact class is zero.

## 4. Exact necessary equations and their whole-ball shape

Fix one of the paired balls with centers A_+,A_- and free parameters
z_+=29u_+, z_-=29u_-. Write Q_+(u_+),Q_-(u_-) for its exact local
parametrizations. The integral forms omega_j are the SAME exact C425
adjunction basis: in chart X_a=1 and the remaining ordered coordinates
b<c, eta_a=(-1)^a du/(F_a)_v=-(-1)^a dv/(F_a)_u, and
omega_j=(X_j/X_a)eta_a. The unit-partial choice determines the sign.
Every coefficient of their local series is integral.

The exact local normalized logarithm function is

  l_A(u)=l_A(0)+(1/29)*integral_A^Q(u) omega
        =l_A(0)+sum_(k>=1) c_(k-1)*29^(k-1)*u^k/k.      (10)

It is a vector of restricted integral series. For k>=2, the coefficient
valuation is at least k-1-v_29(k)>=1, tending to infinity. Its reduction
is therefore affine, with derivative c_0 in the ORIGINAL form basis.
There is no further division of the derivative by 29: the parameter
change z=29u cancels that normalization. The whole function is integral
on every u, also by C426; no integral-span assumption on four sampled
classes is substituted.

Let S_i=T_i/29 be the actual normalized matrix for the SAME four global
classes at BOTH places. C425, using C421, defines an EXACT saturated
two-row left kernel K_i over Z_29. If the full exact transformed S_i is
[C;D], this basis is [-D*C^(-1)|I_2]U. The saved K_(i,0)=U_bottom is
congruent to K_i modulo 29^7, since all four Smith exponents are zero.
We use the exact K_i for mathematics and its certified finite approximation
for computation; K_(i,0) is not asserted to annihilate unknown exact
entries literally.

For any GLOBAL Q in C_i(K_i), finite index of H_i gives an exact integer
relation h[Q-W]=sum n_j D_j. The SAME rational coefficients n_j/h occur
at both embeddings. Additivity gives that its paired logarithm lies in
the Q_29-column span of T_i; hence

  K_i * ( l_(A_+)(u_+), l_(A_-)(u_-) )^t = 0.           (11)

This holds for every global point, before imposing rational t. C426's
prime-to29 index is consistent with it but is not needed to identify
the finite special-fibre image at primes dividing39069; no such image
claim is used. The two rows of (11) are restricted integral and have
the form constant plus linear part plus29 times a restricted integral
remainder, by (10).

Evaluate the integral source polynomials (6) along the two exact curve
series. Their cross-product F(z_+,z_-) is in Z_29[[z_+,z_-]]. At the
residue pair, F modulo29 is exactly the finite raw-map filter. If it
is nonzero, the whole ball is excluded by (8). Otherwise F(0,0) is
divisible by29. On this ENTIRE surviving ball the third exact function

  F(29u_+,29u_-)/29                                    (12)

is restricted integral. Its constant is F(0,0)/29; its linear terms
are the two first derivatives of F at the centers; a term of total
degree k>=2 has coefficient divisible by 29^(k-1), hence by29. The
coefficient bound tends to infinity. No division by N, D or a common
map factor occurs in this argument.

Stack (11) and (12) to obtain exactly

  Phi_i(u)=c_i+B_ball*u+29*G_i(u),                       (13)

with three equations, two variables and restricted INTEGRAL G_i.
B_ball is a derivative matrix, distinct from the historical boundary
subgroup B_i.
The top two derivative rows are K_i times the full6-by2 block matrix
of the original omega/dz coefficients at the two centers; the bottom
row is the two derivatives of F. Its reduction is the recorded 3-by2
matrix. The universal lemma applies on the entire original paired ball.

At simultaneous-zero map residues, singular behavior is expected and
harmless to this implication. If BOTH centers have N=D=0 modulo29,
each numerator and denominator is divisible by29 throughout its disc,
so (12) is divisible by29 throughout the paired polydisc; its constant
and entire derivative row vanish modulo29. If just one side is a
basepoint, the derivative in the OTHER coordinate vanishes modulo29,
and the remaining derivative may also vanish. No automatic unit minor
or integral extension of the t-map follows. Such balls remain in the
classification. The logarithm rows may still supply rank two, and a
higher residual may exclude, but no favorable result is presumed.

## 5. Complete finite precision at the fixed cutoff

Every constant, coefficient and endpoint below is attached to its exact
analytic object by the preceding constructions. We require precision8
for the curve/source/log data and precision7 for normalized equations.
No arbitrary next digit or later precision increase is part of FP327.

First, C425's complete extraction gives each center log modulo29^8.
The exact tiny integrals used there have their own coefficient, endpoint
and entire-tail estimates; dividing by the unit39069 loses no digit.
Division of the center log by29 gives l_A(0) modulo29^7.

Second, retain terms k=1,...,7 in (10), using the full differential
coefficient series c_0,...,c_6. The finite denominators are units. For
EVERY omitted k>=8,

  k-1-v_29(k)>=7,                                       (14)

and these lower bounds tend to infinity. For example the monotone
lower bound k-1-floor(log_29(k)) is7 at k=8 and diverges. Thus the
ENTIRE normalized tail is29^7 times a restricted integral series.
Finite coefficient errors modulo29^8 remain at least29^7 after all
normalizations; the factors29^(k-1)/k for retained k lose no digit.
The exact center fixes the zero of the free parameter, so no omitted
translation constant is hidden in these series.

Third, retain coordinate series through degree7 in z. After z=29u,
the omitted coordinate terms lie in29^8 Z_29< u >. All finite coefficient
and center errors are also at least29^8. Evaluating an integral polynomial
in such series preserves coefficientwise congruence modulo29^8. Hence
the numerator/denominator and full cross-product computed from these jets
agree with their exact versions modulo29^8 as restricted series. The
surviving-ball division by29 gives (12) modulo29^7. Terms of total degree
at least8 disappear modulo29^7 after this division. Keeping all total
degrees through7 therefore suffices; mixed terms must not be omitted.

Fourth, K_(i,0)-K_i is divisible by29^7. Every component of the exact
paired normalized local log is a restricted integral series, by (10)
and C426. Multiplication by the kernel error therefore changes every
coefficient of the top two equations by an element of29^7. The finite
log-coefficient errors have the same bound when multiplied by integral
kernel entries. This uniform argument covers ALL points of the ball,
not just the final root or the chosen centers.

Consequently the recorded finite polynomial equations Phi_(i,7) satisfy
coefficientwise Phi_(i,7)=Phi_i modulo29^7. All their retained coefficients
may be reconstructed from fully recorded local factors, but the checker
must rebuild every coefficient. Full c and derivative data modulo29
are reductions of these exact objects. The universal lemma with N=7
therefore certifies every branch and every final residual decision.

For a rank-two consistent ball, retain the unique selected root at
ALL levels1,...,7. A root vector modulo29^7 determines free curve
parameters z=29u modulo29^8. The dependent coordinates are determined
at that precision by their exact integral curve series. Every equation
at the last vector has absolute normalized error at least7; a NONZERO
canonical residue modulo29^7 is thus a valid obstruction. A zero residue
means only that no obstruction was detected at this fixed cutoff.

## 6. Exhaustive classification and the retained global set

The finite certificate must contain BOTH models' complete ordered lists
of43^2=1849 balls, total3698, with exactly one algorithmic branch for
each pair. It must also contain all172 new center constructions, graphs,
extractions and516 logs, even if an early filter excludes all partners
of a particular center. No cheap raw-map filter is substituted for
this entire endpoint.

For each ball, first retain the raw E residue. If nonzero, (8) excludes.
For every survivor, retain the full affine system and consistency/rank.
If inconsistent, (2) excludes. If consistent and rank<2, retain the ball
as unresolved under this algorithm. If rank2, choose the lexicographically
first unit row pair, record every lift and all final equation residues.
A nonzero residual excludes by (5); zero at cutoff retains the ball.
Every branch carries its exact finite witness, not just a textual label.

There are five accepted global points W,P,R,v0,v1 for each model.
Their original t-values are rational: t(P)=0, t(R)=1, and
t(W)=t(v0)=t(v1)=infinity, by the complete original boundary statements.
Only the unordered {v0,v1}={U,V} identification is inherited. Their
ordered residue pairs must all survive every necessary test. Their
parameters are computed relative to the exact new centers, not presumed
zero. The root coordinates and residuals must agree to the certified
precision wherever the rank-two procedure applies.

C425 already proves that EACH of these five points is the ONLY global
K_i-point in its ENTIRE paired ball, quantifying over all global points,
not just rational-t points. In particular the five balls are distinct.
Its rank-two logarithmic derivative test is unchanged by shifting to a
center with the same reduction, so the new affine derivative matrix has
rank two in each known ball. A known point is an actual common zero of
all three exact equations, so the finite root and residual conditions
must pass. Failure of this check is a computational/source failure,
not an exclusion of the known point.

Let U_i be the finite list of retained balls other than these five
known balls, including every rank-deficient or zero-cutoff case. Once
the ENTIRE finite certificate has passed, the actual conclusion is

  {Q in C_i(K_i): t_i(Q) in P^1(Q)}
    is contained in {W,P,R,v0,v1}
      union the global points lying in balls listed in U_i.           (15)

All five named points belong to the set on the left. If the computed
remaining list U_i is empty, (15) and that known inclusion establish that
the rational-t census equals those five. A nonempty list is a complete,
valid finite obstruction endpoint with unresolved global cases; it is
not a claim that those cases contain points or are mathematically open,
and supplies no such census without further information.
Nothing in (15) narrows C425's every-global-point uniqueness theorem.

## 7. Whole comparisons, independence and evidence boundary

The complete model0 pilot contains BOTH of its own29 labels, all86
centers,258 logs and1849 classifications. BOTH full outputs must project
to the ENTIRE respective pilot, not merely to its positive outcomes or
aggregate counts. Full verification includes each own label separately;
conjugacy cannot stand in for an omitted computation.

Coefficient conjugation interchanges the two own labels across models.
Compare their ENTIRE source/center/graph/extraction/log/jet objects with
the documented coordinate/class ordering. For the paired objects swap
the two local blocks and parameter coordinates. The exact annihilator
row space is transported under this swap; different canonical U choices
can give different row bases. Compare the complete kernel row spaces
and the induced equation covariance at their common certified precision,
not literal equality of unrelated kernel bases. The conjugation-covariant
common scaling makes the E equation change by EXACTLY a minus sign
after the two local variables are interchanged. No unmatched power of29
is allowed to weaken one side of a fixed-precision comparison.

An invertible row transformation preserves consistency and existence of
a full solution modulo29^7. For a rank-two system, the final residual
test decides exactly whether all three equations have a common solution
modulo29^7, independently of the chosen unit row pair. Accordingly
classification outcomes must transpose correctly under conjugacy. When
the third equation is inconsistent, roots of DIFFERENT selected pairs
need not themselves coincide; no false literal-root equality is required.
When all three equations vanish modulo29^7, their unique finite solution
does transform correctly. All these comparisons are supplemental to
the full independent reconstruction at every label and ball.

The independent checker must produce its entire mathematical object
before opening the native candidate and then compare whole objects.
Generator/checker agreement and hashes identify finite evidence; they
do not replace any theorem above. The finite certificate is E2, this
universal and actual implication working E1. An independent semantic
review is not a second independent proof of the universal theorem or
an E3/E4 promotion.

ALL149 inherited complete scopes persist. C403's ordinary ALL-place
2-Selmer/Sha result, C426's29-primary saturation, finite odd index
[M:H]=15[M:B], and cyclic UNKNOWN global torsion1or3 remain unchanged.
The index condition does not determine reduction images at primes
dividing39069. No new odd Sha, integral MW basis, global torsion order,
all-K-point census outside the stated rational-t subset, height bound,
GRH, signature exclusion, or Beal verdict follows. Original maps, whole
fibres/extensions, signed/CLOSED divisors, ALL SIX/BOTH norms of the
SAME element, reverse-FIRST/equipped-radical/properb6/BOTH traces,
local7 separatezero and EVERY-height clauses keep their entire original
domains. Any later transfer from (15) requires its own exact antecedents;
E4/E5 and proof/disproof announcements retain the user gates.
