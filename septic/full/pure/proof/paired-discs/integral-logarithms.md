# T324: complete translated extraction and certified paired logarithms

Working E1 proof and conditional application of the ENTIRE selected FP324.
No target values, Smith exponents or point-test outcomes are presumed here.
All146 whole inherited statement AND scope rows in the root-bound ledger
remain premises without truncation; in particular the full universal and
actual scopes of C421 and C423 are retained. This proof does not replace
the independently checked finite E2 endpoint.

## 0. Falsifiers before the proof

1. In a local parameter t, intersecting the ideals (t^a) and (t^b) gives
   (t^max(a,b)), whereas additive divisor vanishing requires (t^(a+b)).
   Separate vanishing tests for D' and B cannot replace the full colon.
2. A collinear degree3 reference divisor on a canonical plane quartic has
   an extra section: a line through it gives a section of K-E0, so RR gives
   h0(E0)>=2. A rank1 extraction chart is then unjustified.
3. Choosing f only to be primitive need not make its residual divisor avoid
   the reference points. The sextic s can have a multiple zero there, and
   the unit two-variable Hensel determinant need not exist.
4. A residue field can have more than three elements in characteristic2.
   The integer residues0,1,2,3 are then not four distinct choices. The
   universal greedy argument uses four DISTINCT residue scalars; the
   actual F29 specialization may use0,1,2,3.
5. Hasse coefficients, not ordinary derivatives divided by factorials,
   measure high vanishing orders in arbitrary characteristic. A missing
   complete row of W_D can change a reported minimum vanishing order.
6. Dropping the sign on the middle projective chart or on a switched local
   parameter can change a differential between residue discs. Independent
   rescaling of logarithm rows without transforming derivative data is not
   a harmless common matrix scaling.
7. Endpoint equations modulo29^8 alone do not identify an exact Jacobian
   class. The class identity must come from actual relative divisor
   operations and the full colon/principal-divisor argument.
8. Integral coefficients through a finite series cutoff do not prove that
   the whole omitted tail is integral. The entire series needs the
   implicit-function/unit-partial argument below. Terms indexed by powers
   of29 must be included in the bound despite their nonunit denominators.
9. Dividing T by29 costs one digit. A Smith exponent equal to the available
   precision7 cannot certify full rank or a saturated annihilator. Nor are
   the approximate bottom rows of U exact zero rows of the true matrix.
10. Rank0 or1 of a certified paired derivative product gives no uniqueness
    conclusion. Rank2 in ten specified balls does not show that those balls
    cover all global points. Conjugate curves cannot replace the two places
    of one fixed curve.

These are mathematical failure modes for the complete target, not invented
numerical outcomes. The unrelated controls must exercise them before the
selected actual endpoint.

## 1. Relative setting and a complete reference chart

Let R be a DVR with uniformizer pi, fraction field F and residue field k.
Let C/R be a smooth projective plane quartic with geometrically integral
fibres, and let W be a section. Take a primitive line ell containing W
IDENTICALLY. Write

    H=div_0(ell), D0=2H, L=3D0=6H,
    A=H-W,                  deg(A)=3,
    B=D0-A=H+W,             deg(B)=5.                    (1)

The divisors H,A,B are relative effective Cartier divisors finite flat over
R. In particular subtracting W from H retains all remaining multiplicity
if ell is tangent at W. C423 supplies this relative setting and complete
RR modules, products, colons, primitive choices and their base changes.
No support is required to split, be reduced or avoid other input divisors.

Choose three sections Q1,Q2,Q3 with DISTINCT noncollinear special points
outside H_k, and put E0=Q1+Q2+Q3. They are disjoint sections: any meeting
would specialize to a meeting in the proper curve. Thus E0 is finite flat
of degree3 and disjoint from H, including W. Its special divisor is reduced.
The hypotheses specify actual sections, not just residue points. When R is
complete, residue points can be lifted by the good-chart construction in
section4. The algebraic assertions below do not need R complete.

The canonical bundle on a smooth plane quartic is O_C(1); section5 proves
the integral identification and its precise signs. Over k, a nonzero
canonical section vanishing on E0_k would be a line through all three
noncollinear points. Consequently h0(K-E0_k)=0. Serre duality and RR give

    H1(C_k,O(E0_k))=0,       h0(C_k,O(E0_k))=1.           (2)

The unique projective nonzero section has zero divisor exactly E0_k.
This proves nonspeciality; it is not inferred from a computed rank.

The universal extraction accepts ANY supplied relative effective degree8
divisor D_m whose class x=[D_m-D0] specializes to zero. This is exactly the
represented formal-kernel input produced by C423. More generally, for any
degree-zero invertible sheaf representing a formal-kernel class, tensoring
with O(D0) gives degree8; its complete rank6 module has primitive sections,
whose zero divisors supply such a D_m. Thus there is no restriction on the
represented class x. The original section W supplies the usual rigidified
Picard interpretation when classes are expressed as Jacobian points. The
actual application already carries explicit relative divisor representatives,
so no unproved rationality or splitting assertion is required.

## 2. The auxiliary divisor and the exact translated class

Define the relative effective divisor

    D_aux=D0+E0-A=H+W+E0.                               (3)

It has degree8 and class [D_aux-D0]=[E0-A]. Let A_d denote the COMPLETE
degree-d homogeneous coefficient quotient by the quartic. A5 has rank18:
there are21 quintic monomials and3 independent quartic-times-linear
relations, with a unit relation minor as in C423. The spaces needed are

    W_B=ell*ker(ev_W:A5->R),                             rank17,
    W_aux=ell*ker(ev_(W,Q1,Q2,Q3):A5->R^4),             rank14. (4)

These are respectively H0(L-B)=H0(5H-W) and
H0(L-D_aux)=H0(5H-W-E0), embedded in A6 by multiplication by ell.
The evaluations use unit trivializations. Surjectivity and all base changes
follow from H1 of the respective residual line bundles of degrees19 and16
being zero, so the kernels in (4) are full, saturated and have the stated
ranks over BOTH fibres. They are not favorable submatrices of an incomplete
evaluation map.

Use TWO addflips to add [D_aux-D0] to x, retaining every product/colon map
and the sign on both steps. The result is an actual relative effective
degree8 D with

    [D-D0]=x+[E0-A], hence [D-B-E0]=x.                  (5)

This is the only required class sign. All intersections, repeated points
and nonsplit closed support in D are allowed.

Choose a primitive f in W_D=H0(L-D). As a section of L it has zero divisor
D+D', where D' is relative effective of degree16. Define

    S_ext=Colon(W_D,Product([f],W_B)) subset A6.         (6)

Every section of W_D is tested against the FULL target quotient. Since
W_D generates L-D, local Cartier divisibility gives the EXACT equality

    S_ext=H0(L-D'-B).                                  (7)

Indeed f*W_B consists of all sections of 2L vanishing along D+D'+B;
its residual degree19 gives rank17 and complete base change. Requiring
s*W_D to lie in this space cancels the generated factor vanishing at D
and forces vanishing at the SUM D'+B. This remains true on overlap; a
mere intersection of separate vanishing spaces would not.

The bundle M=L-D'-B has degree3 and, by the divisor of f, is isomorphic
to O(D-B). Its special class is O(E0_k), because x_k=0 in (5). By (2),
H1(M_k)=0 and h0(M_k)=1. Proper coherent cohomology is finite over R.
The exact pi sequence and Nakayama give H1(C,M)=0; hence H0(C,M) is free
of rank1 and, for EVERY e>=1,

    S_ext/pi^e S_ext = H0(C_(R/pi^e),M_(R/pi^e)).        (8)

Restriction to the finite-flat divisor D'+B shows S_ext is a saturated
submodule of the rank22 A6. Thus the full constraint matrix in (6) has
EXACT generic and special rank21. In the fixed interface there are
14*(46-17)=406 constraints, all of which are reconstructed and checked.

A primitive s in S_ext has a relative effective residual divisor E' of
degree3, with

    div_0,L(s)=D'+B+E',
    div(s/f)=B+E'-D,
    [E'-E0]=x.                                          (9)

The rational ratio is independent of the common sextic trivialization.
The equality is an ACTUAL divisor-class identity, proved before numerical
root recovery. Since M_k is O(E0_k) and its section is unique up to scalar,
the effective divisor E'_k equals E0_k. No arbitrary effective divisor
representative is assumed unique away from this nonspecial chart.

## 3. A bounded primitive choice making the reference roots simple

For explicit root extraction we choose f so D'_k avoids E0_k. At Q_j,k,
choose a good local parameter and a unit trivialization of O_C(6), possible
because Q_j,k is smooth. Every complete basis section of W_D,k vanishes
to order at least the multiplicity of D_k there. Because W_D,k generates
L_k-D_k, some section attains that order. Therefore

    m_j=min_basis ord_(Q_j,k)(basis section)
       =mult_(Q_j,k)(D_k) <=8.                          (10)

Curve-series coefficients through degree8 suffice to determine m_j and
the nonzero linear functional lambda_j taking the coefficient at that
order. In arbitrary characteristic these are formal/Hasse coefficients,
not derivatives divided by factorials. No whole basis row is omitted.
The trivialization changes all lambda_j values by a nonzero scalar and
does not affect the nonvanishing condition.

Assume for this deterministic rule that k has at least four elements.
Choose four DISTINCT residue scalars, the first zero, and lifts to R.
Starting from f=0, at stage j=1,2,3 choose a basis row b on which
lambda_j is nonzero. Among f+c*b for the first j+1 chosen scalars, at
most j are excluded by the first j functionals; their nonzero linear
conditions each exclude at most one scalar (or none). Thus some candidate
satisfies all first j conditions. Lifting the final coefficients gives
an integral primitive f with

    lambda_1(f),lambda_2(f),lambda_3(f) nonzero in k.     (11)

At the actual residue field F29 the scalars at stage j are literally
0,...,j; these are distinct. Cardinality>3 alone does not justify these
integer residues in characteristic2 or3. The extraction identities (6)-(9)
hold whenever a suitable f is supplied; the size condition is the stated
simple deterministic existence rule for this choice, not a restriction
silently imposed on all of C423's universal algebra.

Equation (11) says that f has order EXACTLY m_j at Q_j,k. Subtracting
the multiplicity of D_k in its zero divisor proves D'_k avoids these
points. B_k also avoids them by construction. Since E'_k=E0_k is reduced,
s has order EXACTLY1 on C_k at every Q_j,k. It follows that the two affine
equations F=0,s=0 have invertible two-by-two Jacobian there: F is smooth,
and the derivative of s along its tangent is nonzero.

## 4. Exact sections and finite endpoints without precision loss

Suppose now R is complete. An affine curve chart at a smooth residue point
has one unit partial derivative. Fix the free coordinate at a chosen lift
of its residue. Ordinary unit-derivative Hensel yields the UNIQUE dependent
constant in that residue class. This, not the literal residue tuple, defines
the reference section. If the free coordinate is later written as its
constant plus t, recursive coefficient lifting gives a formal solution
with coefficients in R. The only divisors in that recursion are units.

For the pair F,s with invertible residue Jacobian, the elementary Hensel
iteration also has no precision loss. If an approximate pair solves the
equations modulo pi^e, solve the linear correction with the inverse unit
Jacobian to gain the next digit (or a doubled range). Taylor expansion
shows the corrected residual has the claimed higher order. Completeness
gives an exact common zero, and applying the same linear relation to a
lowest-order difference proves uniqueness in that residue pair. Thus the
three simple zeros lift to three disjoint sections Q'_j.

Their sum exhausts E': it is an effective sub-divisor of the finite-flat
degree3 E', already of degree3 and with all its special points. Hence
E'=Q'_1+Q'_2+Q'_3, and (9) supplies the correct translated equality for
those particular branches. No polynomial division by f is used; f is
allowed to vanish at reference points as part of D. No A14 space or
support factorization is required.

Every exact module operation above is an integral operation on full
geometric section spaces. The exact generic and special ranks have been
proved, so C423's unit-block lemma applies to every unit-pivot quotient,
kernel and image. A canonical finite basis/primitive row is the reduction
of the corresponding exact integral basis/row. The full graph starting
from C422 therefore has an exact lift with class meaning fixed by C423.
It is not an arbitrary lift of modular matrix entries.

In particular data known modulo pi^N give reference sections, modules,
primitive s and endpoints modulo pi^N. Perturbing their exact coefficients
by pi^N preserves the chosen residue charts and unit minors, and unit
Hensel uniqueness preserves all outputs modulo pi^N. This supplies the
required coefficient/endpoint error bound. It does not reconstruct their
exact global rational coordinates or declare a finite zero exact.

## 5. The complete integral adjunction basis and all chart signs

Use the SAME exact integral homogeneous quartic F in coordinates
(X_0,X_1,X_2)=(X,Y,Z) as in the bound T243/C280 model. No unexplained
per-label or per-chart scalar replacement of that equation is allowed.
For chart index a, let b<c be the other indices, put X_a=1 and
u=X_b/X_a,v=X_c/X_a. Write F_a(u,v)=F|_(X_a=1). Define

    eta_a = (-1)^a du/(F_a)_v
          =-(-1)^a dv/(F_a)_u,
    omega_j=(X_j/X_a)*eta_a,    j=0,1,2.                (12)

Each expression is used where its denominator partial is a unit. They
agree where both are defined because (F_a)_u du+(F_a)_v dv=0 on C.
Smoothness ensures that these unit-partial opens cover the curve over R.
Their generators are relative regular differentials, not meromorphic
approximations chosen only at finitely many points.

The chain rule for the degree4 homogeneous F gives on overlapping charts

    eta_a=(X_a/X_c)*eta_c                               (13)

where c here is the other chart index. The extra terms in differentiating
the homogeneous transition are multiples of F and vanish on C. For
example, between Z=1 with coordinates x=X/Z,y=Y/Z and X=1 with
u=Y/X,v=Z/X, x=1/v,y=u/v gives eta_Z=v*eta_X. The middle chart Y=1
uses the remaining coordinates in increasing order (X/Y,Z/Y), hence its
minus sign. Switching the free parameter introduces the second minus in
(12). These identities fix the convention without depending on an
unspecified sign convention for the word residue.

Equation (13) identifies the invertible sheaf of regular relative
differentials with O_C(1): its frame X_a is sent to eta_a. This is also
the determinant of the short exact conormal sequence

    0 -> O_C(-4) -> Omega_(P2_R/R)|_C -> Omega_(C/R) ->0.

The smooth-source hypothesis for this exact sequence is the precise
condition in Stacks 06AA. Finally the hypersurface sequence
0->O_P2(-3)->O_P2(1)->O_C(1)->0 and projective-space cohomology
(Stacks 01XT) give H0(C,O_C(1))=R*X+R*Y+R*Z. Therefore the THREE
forms (12) are a COMPLETE integral basis, not only independent rational
differentials. This proof holds over the original DVR and includes all
charts and all fibre points, not just the reference discs.

## 6. Integral local series and the entire logarithm error

Now specialize to R=Z29, with valuation v(29)=1. In each good reference
chart fix the free coordinate at its residue integer to define Q_j, and
use t equal to the difference from that exact constant. If (F_a)_v is
a unit, solve v=v(t),u=u0+t and use the first formula (12). If (F_a)_u
is a unit, solve u=u(t),v=v0+t and use the second formula. The implicit
series coefficients are integral by unit recursion. The chosen partial
remains a unit power series; its reciprocal has ALL coefficients integral.
Thus, for every one of the three global forms,

    omega=sum_(n>=0)c_n t^n dt,          c_n in Z29.     (14)

This proves a bound on the ENTIRE series, not merely its stored prefix.
The coefficient computations through n=6 divide only by units and are
correct modulo29^8 when their exact inputs are known to that precision.
Both the endpoint parameter z and its error are known modulo29^8, with
z in29Z29 because the endpoints lie in the same disc.

The tiny integral from its exact reference parameter0 is

    I=sum_(k>=1)c_(k-1)*z^k/k.                         (15)

For ALL k>=1 its kth term has valuation at least k-v29(k). For k>=8,
this is at least8. One direct uniform justification is the C421 bound
k-floor(log_29 k): it is nondecreasing in k (a logarithm jump is at most
one while k increases by one), and its value at8 is8. It diverges, so the
series converges and the ENTIRE omitted tail after k=7 belongs to29^8Z29.
This explicitly includes k divisible by29, including every power of29.

The retained k=1,...,7 denominators are units. Replacing any stored c_n
or z by another value congruent modulo29^8 changes each retained term by
an element of29^8Z29: use the polynomial identity for z^k-z'^k and
integrality of all factors. Thus both the finite-arithmetic error and the
whole omitted tail have the required absolute precision8. Zero z, equal
endpoints and zero coefficients are included; no finite residue proves
an exact zero integral. All I are in29Z29 by the same termwise bound.

For EVERY one of the sixteen actual classes, (9) and the inherited
Abel/Jacobian comparison C421(A) give

    39069*log_(omega_l)(D_class)=sum_(j=1)^3 I_(j,l).   (16)

The scalar39069 is a29-unit, because39069=29*1347+6. Dividing by it
preserves precision8. Therefore the COMPLETE 144 tiny integrals give
ALL48 required logarithm entries modulo29^8, with all entries divisible
by29. This is an application of C421's general translated formula, not
a replacement for its broader odd-prime/multiple/closed-divisor scope.
The seven-term cutoff is specific to the present prime/precision/bound;
it is not asserted for all primes or different coefficient valuations.

## 7. Paired matrices and a certificate for the entire saturated kernel

For EACH fixed original model stack the three forms at root14, then the
three forms at root15, and use the SAME four ordered global columns
P-W,R-W,v0-W,v1-W. Let T be the exact6-by4 logarithm matrix, with T0 its
certified reduction modulo29^8. Equation (16) proves T in29*M_(6,4)(Z29).
Set S=T/29 and S0=T0/29 modulo29^7, retaining the loss of one digit.
Common scaling leaves the exact left kernel unchanged. The derivative
forms below remain the ORIGINAL integral omega basis; division of the
whole T does not rescale them individually.

Suppose the full recorded unimodular U,V satisfy

    U*S0*V = [diag(29^a1,...,29^a4);0] modulo29^7,
    0<=a1<=...<=a4<7.                                  (17)

Unit determinants and the complete matrix congruence are essential.
Take any integral lifts of U,V with unit determinants. For the exact
matrix write U*S*V=[C;D], with C of size4-by4. Then C is invertible,
C^(-1) has entries of valuation at least -a4, and D has entries in29^7.
Consequently

    K=[-D*C^(-1) | I2]*U                               (18)

is an integral basis of the ENTIRE saturated left kernel of S and T.
Indeed for x*S=0 write x*U^(-1)=(y,z); the equation gives
y=-z*D*C^(-1). Every integral x is therefore the integral combination
z*K, and all such combinations annihilate S. Furthermore

    K = U_bottom modulo29^(7-a4).                      (19)

This is the full C421(C) theorem instantiated with a rigorously established
input error. In particular (19) determines the exact kernel reduction
modulo29. It does NOT say that U_bottom itself annihilates the exact T.
No unsupported rational-basis denominator clearing is used.

The selected complete analytic endpoint REQUIRES all four exponents<7
for BOTH matrices. Global rank4 alone does not force this finite-precision
condition. If it is not certified, the full intended endpoint is unmet;
the logs and finite transform output remain valid only in their actual
verified scope, and the dependent ten uniqueness tests are not pretended
discharged. A zero diagonal modulo29^7 means unresolved rank/precision,
not exact rank deficiency. There is no automatic precision extension.

## 8. All ten paired tests and their exact interpretation

For EACH of W,P,R,v0,v1 on EACH original model, retain the SAME original
point at both root14/root15 places. Normalize its projective coordinates
using source-backed unit charts. In each place choose a free coordinate
whose complementary partial is a unit, and center that parameter at the
exact point. Formula (12) gives the three integral coefficients
(omega_l/dt)(Q); only their residues are needed for the test.

Form the FULL6-by2 matrix A_Q: its first three rows contain the root14
coefficients in column1 and zeros in column2; its last three contain zeros
in column1 and root15 coefficients in column2. With (17) certified, compute

    R_Q=(U_bottom mod29)*(A_Q mod29).                    (20)

By (19), this is the reduction of the exact saturated kernel times the
actual derivative block. Record every entry, determinant and rank0,1 or2.
Changing a good local parameter multiplies its whole block column by a
unit and preserves the rank. Changing the differential basis must transform
BOTH the logarithm and derivative data consistently; the chosen basis
avoids such an extra transformation.

If rank(R_Q)=2, EVERY global P on that original curve reducing to Q at
BOTH places equals Q. C421(D) proves this for the entire paired residue
ball. For clarity, the finite-index argument uses the SAME rational
coefficients of the four classes in both embeddings; the index may be
unknown or divisible by29. The integral odd-prime remainder and the
rank2 linear term exclude every nonzero pair of parameters in29Z29.
No knowledge of the actual order1-or3 global torsion is required.

If rank(R_Q)=0 or1, the rank test is an exact finite outcome but gives no
uniqueness conclusion. It proves neither an extra point nor a positive-
dimensional global set. The TEN tests include all such outcomes. Even
ten successful tests do not supply a cover of all possible global paired
residues and hence do not prove a complete rational-point census.

## 9. Whole actual endpoint, source associations, and evidence boundary

The actual labels are (0,29,14),(0,29,15),(1,29,14),(1,29,15), each for
its OWN C273 model over K_i=Q(delta_i),delta_i^2=-7, with the original
maps and C277 W. C422/C423 provide ALL16 actual terminal modules modulo
29^8 and their exact local class meaning. They are read as immutable data,
not recomputed by a historical engine. C280 supplies the actual integral
smooth models,43 special points and special Jacobian order39069 at every
label. The four columns are literally P,R,v0,v1 from the original source
order, consistently at both places. Only the unordered historical
{v0,v1}={U,V} is known; no individual assignment is invented.

Reference selection is finite and guaranteed: a line meets an integral
quartic in at most4 distinct points, so at least39 of the43 points lie
outside H. After choosing two of them, at most4 lie on their joining line;
a third outside it exists. Enumerate the whole special curve and choose
the prescribed first triple, not a guessed partial list. Noncollinearity,
outside-H membership, smooth unit partials and every lifted branch remain
explicit independently checked conditions.

The complete finite antecedent includes all reference states, all16
auxiliary additions and rank1 extractions, all48 endpoint sections, all
coefficient and residue-jet rows, all144 tiny integrals, all48 logarithms,
BOTH full6-by4 matrices and transforms with (17), and ALL TEN tests,
including rank<2 outcomes. It includes every new full product/colon
constraint, all source/pilot/conjugation associations, and the exact
arithmetic/provenance obligations of the root-owned protocol.

The pilot is BOTH roots of model0: ALL8 extractions,24 logarithms, its
complete6-by4 matrix and ALL5 tests. Full verification includes both models
and the ENTIRE pilot as a literal projection. Conjugacy is an additional
check, never a replacement for either place or a missing model. The
prospective proof does not assert that (17) or any rank2 point test has
already passed.

The finite E2 record certifies the complete exact identities and residue
values at the stated precisions. This working E1 argument interprets them
as actual classes, logarithms, saturated kernel data and conditional paired
uniqueness. It does not promote independent agreement, stored hashes or
finite zeroes into infinite assertions without these hypotheses.

All146 inherited WHOLE scopes remain intact, including C403's ordinary
ALL-place Selmer/rank4/finite odd-index/all2-power statements, C410's full
L9W/closed-divisor criterion, C415/C416's local-only3-lift, C417/C418's
finite-bank and exact descent limits, C419/C420's complete prime67 scope,
and ENTIRE C421/C422/C423. Neither the new charts nor the ten known points
narrow any inherited EVERY-fibre, extension, signed or original-map
quantifier. Unknown global cyclic torsion1or3 and the unknown odd index
remain unchanged. No rational-t restriction, global point cover, new
height/torsion/Sha theorem, E3+, GRH assumption, signature exclusion or
Beal proof/disproof is claimed. The selected numerical ranks and outcomes
must still be supplied by the complete independently checked target.
