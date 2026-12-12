# T325: complete prime-29 saturation consequence

2026-10-07 UTC. Working E1 argument for the ENTIRE FP325(1)-(3).
This is a new group-theoretic consequence of accepted local analytic and
finite premises. It is not a new numerical logarithm experiment.

Incorporate unchanged ALL 148 WHOLE accepted statement AND scope rows in
`accepted-inputs.json`, 2407154 bytes, SHA256
`cc5495479a6a0833d6d750e09cc20b26a7cfe0c16e61b6d22efebc67557807bc`,
and ALL 4728 entries in `input-pins.json`, 960636 bytes, SHA256
`68687bc02ceb9c3d91ca01a394d500773ab8b0b2100831e1f5f78b48768d7915`.
These retain the previous 146 complete rows/4460 pins, the whole accepted
C424/C425, and the entire closed T324 package. Every inherited quantifier,
hypothesis, mathematical scope and evidence level remains its own. The
reminders below do not substitute shorter claims for those full texts.

## 0. Falsifiers fixed before proof

The selection preflight records these before this proof was written.
For any prime p, the following examples separate the hypotheses.

* Without M[p]=0, use M=Z direct-sum Z/p, H=Z direct-sum 0 and
  lambda the projection to Z_p. The one column is 1, but the index is p;
  a nonzero torsion element x satisfies px=0 in H while x is outside H.
* Without integrality on ALL M, use M=Z, H=pZ and lambda(a)=a/p in Q_p.
  Its H-column is 1 but the index is p. Being integral only on H fails.
* With Q_p-column independence in place of independence modulo p, use
  M=Z, H=pZ and lambda(a)=a. The one column is p and the index is p.
* Without finite index, use M=Z^2, H=Z(1,0) and lambda(a,b)=a.
  The columns satisfy the test, but H/pH does not surject onto M/pM.
* Prime-to-p torsion must be allowed: for a prime q different from p,
  M=Z direct-sum Z/q and H=Z direct-sum 0 satisfy the hypotheses with
  the same projection. The index is q; all asserted p-power quotients
  are correct even though H is a proper subgroup.

For the application, a loss of integrality on ANY local Jacobian class,
a change of differential basis or embedding, a multiplier divisible by
29, or failure of the complete modular rank test would break this proof.
No finite sample of local classes can establish all-class integrality.

## 1. Universal integral-homomorphism saturation theorem

Let p be ANY prime. Let M be a finitely generated abelian group with
M[p]={x in M:px=0}=0. Let D_1,...,D_r be a Z-basis of a free subgroup
H of finite index in M, with r>=0. Let d>=0 and let

  lambda: M -> Z_p^d

be an additive homomorphism defined and integral on ALL M. Suppose the
r vectors lambda(D_j) modulo p are linearly independent over F_p.
Thus r<=d; independence is vacuous when r=0. No splitting of M and no
integral basis of M is assumed.

Suppose px is in H for x in M. Write px=sum_j a_j D_j, with a_j in Z.
Applying lambda and reducing modulo p gives

  0 = sum_j (a_j mod p)(lambda(D_j) mod p),

because lambda(x) is integral. Independence implies a_j=p b_j for
integers b_j. Hence p(x-sum_j b_jD_j)=0. The hypothesis M[p]=0 gives
x=sum_j b_jD_j in H. We have proved

  px in H implies x in H.                                (1)

Repeatedly applying (1) proves for EVERY integer n>=0 and EVERY x in M

  p^n x in H implies x in H.                              (2)

The n=0 case is literal membership. Zeros and negative coefficients are
included; no positivity or nonzero-element restriction occurred.

Let Q=M/H. It is finite by hypothesis. Its p-torsion is zero by (1),
so multiplication by p on Q is injective and hence bijective. Equivalently
the finite abelian group Q has order prime to p: otherwise Cauchy's
theorem gives a nonzero element of order p. Therefore

  p does not divide [M:H].                               (3)

For EVERY intermediate subgroup H <= B <= M, the finite exact sequence

  0 -> B/H -> M/H -> M/B -> 0

shows that both [B:H] and [M:B] are finite and prime to p. Thus B is
also p-primary saturated in M: if p^n x is in B, its image in the
finite prime-to-p group M/B is killed by p^n and is zero. This holds for
EVERY x in M and EVERY n>=0. In particular, both H and B are their own
p-primary saturations inside M.

## 2. Every p-power inclusion quotient, without a splitting

We prove the exact general fact needed here. Let L <= N be abelian groups
such that Q=N/L is finite of order prime to p, and let n>=1. Multiplication
by p^n is an automorphism of Q. For any y in N, choose z in N whose class
in Q satisfies p^n(z+L)=y+L. Then y-p^n z belongs to L. This proves that
the literal inclusion induces a surjection L/p^n L -> N/p^n N.

If l in L maps to zero, write l=p^n z with z in N. Then p^n(z+L)=0
in Q, so z is in L. Hence l is in p^n L, proving injectivity and the
identity L intersect p^n N = p^n L. No choice of complement was used.

Apply this to (L,N)=(H,B), (B,M), and (H,M), using section 1. For
EVERY intermediate B and EVERY n>=1, BOTH literal inclusions induce

  H/p^n H -> B/p^n B -> M/p^n M                            (4)

as isomorphisms. Their composite is the direct inclusion isomorphism.
Every quotient in (4) is abstractly (Z/p^n Z)^r, because the first has
the basis induced by D_1,...,D_r. These maps commute with every natural
reduction p^(n+1) -> p^n, since each map is induced by the same inclusion
of elements. Thus compatibility holds for the entire inverse system,
not merely for finitely many exponents. This does not identify H with M.

The proof applies at p=2. It includes r=0: then H=0 and M is finite;
M[p]=0 makes its order prime to p, every B is prime-to-p finite, and
all the displayed quotients are zero. Any torsion of M has order prime
to p and is killed by lambda, since Z_p^d is torsion-free. Such torsion
does not need to vanish; multiplication by p^n is bijective on it.
Consequently no hidden torsion-free assumption on M is present.

## 3. Exact logarithm integrality on every local Jacobian point

Fix EACH i in {0,1} and EACH own place v_(i,r) above 29 with delta_i
residue r in {14,15}. The global field is the OWN oriented
K_i=Q(delta_i), delta_i^2=-7. C_i is the SAME original-t canonical
quartic of C273 and J_i its Jacobian. All equations, original maps,
points and embeddings are retained. C280 supplies at each of these FOUR
labels a smooth proper geometrically integral plane model over Z_29,
completion Q_29, and its actual relative Jacobian, an abelian scheme.
At each label the exact accepted special-fibre values are

  #Cbar(F_29)=43,      #Jbar(F_29)=39069.

Use precisely C425's COMPLETE integral differential basis on the exact
source quartic F in its fixed coordinates (X_0,X_1,X_2)=(X,Y,Z). In chart
X_a=1, with b<c the two other indices, u=X_b/X_a, v=X_c/X_a, it is

  eta_a=(-1)^a du/(F_a)_v=-(-1)^a dv/(F_a)_u,
  omega_j=(X_j/X_a) eta_a, j=0,1,2.                        (5)

Expressions use the appropriate unit-partial open. C425 clause 3 proves
all chart transitions, both parameter signs, and that the three forms
are an integral Z_29-basis. The exact equation scale and this SAME
basis are those used by every logarithm entry in C424/C425. We do not
rescale a row or substitute a generic-fibre differential basis.

Choose a triple of distinct noncollinear special points. Such a triple
exists since a line has at most four distinct intersections with this
geometrically integral quartic, whereas there are 43 special points.
Smoothness lifts the triple to Z_29-sections A_1,A_2,A_3. The already
selected C424 triples are one permissible choice. Their points need
not be defined over K_i. Set E_0=A_1+A_2+A_3.

Let D be ANY element of J_i(Q_29), including zero or torsion. Properness
extends it to a Z_29-section. Put m=39069. Lagrange's theorem in the
actual special Jacobian gives m Dbar=0, and

  m=29*1347+6

is a 29-adic unit. The universal C421(A) theorem applies to this EVERY-D
domain. It gives unique local endpoints A'_nu in the three full residue
discs such that [A'_1+A'_2+A'_3-E_0]=mD as an ACTUAL Jacobian class,
and, for each form in (5), the exact analytic identity

  m log_(omega_j)(D)
    = sum_(nu=1)^3 integral_(A_nu)^(A'_nu) omega_j.        (6)

Any global closed/nonsplit/repeated divisor representation of D is
irrelevant to this local existence theorem; no split representation
over K_i is assumed. Equation (6) is not inferred from finite roots or
from the numerical class records of a chosen sample.

In a good integral parameter t centered at A_nu, every coefficient of
omega_j=sum_(k>=1)c_(k-1)t^(k-1)dt belongs to Z_29, by integral regularity.
The endpoint parameter z is in 29 Z_29. C421(B), with its WHOLE-series
coefficient bound, gives the convergent exact integral

  sum_(k>=1) c_(k-1) z^k/k.

Each term has valuation at least k-v_29(k)>=1; these lower bounds tend
to infinity. Thus the entire sum is in the closed ideal 29 Z_29. This
includes z=0 and all vanishing coefficients. The sum of three such
integrals remains in that ideal. Dividing (6) by the unit m proves

  log_(omega_0,omega_1,omega_2)(J_i(Q_29))
      is contained in 29 Z_29^3                         (7)

at ALL FOUR own labels. This is an exact all-class assertion, proved
without a height cutoff, coefficient sample, truncation, or a finite
test over J_i(Q_29).

The abelian logarithm is additive, as in C421 section 2 and its inherited
integration-pairing premises. Consequently the SAME two embeddings and
ordered bases define an additive, everywhere integral homomorphism

  lambda_i: M_i=J_i(K_i) -> Z_29^6,
  D |-> ( log_(i,14)(D), log_(i,15)(D) ) / 29.             (8)

Here each local logarithm has its three ordered X,Y,Z coordinates.
Division by 29 is justified on ALL M_i by (7), not merely on a known
subgroup. This local theorem says containment; surjectivity of (7) or
(8) is not needed or asserted.

## 4. Complete application to both actual subgroups

For EACH own model define the SAME ordered classes

  D_1=[P-W], D_2=[R-W], D_3=[v0-W], D_4=[v1-W],
  H_i=<D_1,D_2,D_3,D_4> <= M_i=J_i(K_i).

W is the original C277 unramified t-infinity point, with original place
11/14 for the two models, rather than an arbitrary plane infinity point.
Only the unordered equality {v0,v1}={U,V} is inherited. A simultaneous
swap at both embeddings changes a basis of the same H_i; it introduces
no individual historical naming claim.

C317/C403 give the four classes as a free rank-four basis of H_i and
finite generation and rank four of M_i, with finite odd index. Let B_i
be the image in M_i of ALL degree-zero signed divisors on the seven
CLOSED original-t boundary points P,R,v0,v1,W,Q,S, of respective degrees
1,1,1,1,1,2,4. The whole accepted statements give H_i <= B_i <= M_i,
B_i free of rank four, B_i/H_i cyclic of exact order 15, and

  [M_i:H_i]=15[M_i:B_i], both indices finite odd.          (9)

C408's actual application gives the entire M_i torsion cyclic of UNKNOWN
order 1 or 3. In particular M_i[29]=0. Even the older whole-order bound
dividing 9 would suffice for that implication. No exact torsion decision
or splitting of M_i is required.

The exact 6-by-4 matrix of the four vectors (8) is S_i=T_i/29 in the
same root14/root15, X/Y/Z, P/R/v0/v1 orders as C424/C425. C424 is the
complete finite premise; C425 identifies its entries as approximations
to ACTUAL logarithms, certifying T_i modulo 29^8 and hence S_i modulo
29^7. The ENTIRE two matrices, not selected columns, have verified
Smith exponents [0,0,0,0], with the full unimodular U_i,V_i congruences

  U_i S_(i,0) V_i = [I_4;0] modulo 29^7.                 (10)

Since U_i,V_i are invertible modulo 29, reduction of (10) proves
rank_F29(S_(i,0) mod 29)=4. The certified error is divisible by 29^7,
so the EXACT S_i has the same reduction and its four columns are
independent modulo 29. This is stronger than merely Q_29-rank four.
For a direct inspection witness, `root-checks.stdout.json` retains both
full reductions in the same orders:

  S_0 mod 29 = [25 12 25 16]     S_1 mod 29 = [28  2 22  7]
               [16 13 11 17]                  [ 3 27  7  7]
               [ 2 11  8  6]                  [23 14 15  9]
               [28  2 22  7]                  [25 12 25 16]
               [ 3 27  7  7]                  [16 13 11 17]
               [23 14 15  9]                  [ 2 11  8  6].

Here S_0,S_1 denote the exact normalized matrices of models 0 and 1,
not the earlier approximation subscript in S_(i,0). The first four
rows have determinants 15 and 22 modulo 29, respectively, both units.
The root check recomputes all 15 maximal minors of EACH matrix by the
permutation formula and checks all 48 scaled entries T=29S directly
from the complete frozen certificate. These stored-data checks agree
with (10); they do not establish (7) for an unsampled class.

The old saturated LEFT kernel of S_i is a separate lattice statement;
it is (7), M_i[29]=0 and this modular column independence together that
permit a new conclusion about saturation inside M_i.

All hypotheses of section 1 now hold with p=29, r=4, d=6 for EACH i.
Therefore, for EVERY x in M_i and EVERY n>=0,

  29^n x in H_i implies x in H_i,
  29^n x in B_i implies x in B_i.                         (11)

Furthermore 29 divides neither [M_i:H_i] nor [M_i:B_i]. Equation (9)
and both oddness statements persist exactly. In particular the two
indices are prime to 58, while the known factor 15 in [M_i:H_i]
remains. For EVERY n>=1 the literal inclusions induce compatible
isomorphisms

  H_i/29^n H_i -> B_i/29^n B_i -> M_i/29^n M_i,            (12)

all abstractly (Z/29^n Z)^4. The proof also applies to EVERY other
intermediate subgroup H_i <= B <= M_i, including its corresponding
indices, saturation and compatible quotient isomorphisms. In particular
M_i=H_i+29^n M_i and M_i=B_i+29^n M_i for all n>=1.

## 5. Evidence, overlap and limits

The root's independent arithmetic check (`root-checks.py`,
`root-checks.stdout.json`, `root-checks-process.json`) reads the whole
closed C424 certificate directly and recomputes the reductions/ranks of
BOTH stored 6-by-4 matrices; it does not rerun either historical engine.
Its purpose
is to verify the invocation of an accepted finite premise, not to claim
a new E2 experiment or a second independent proof of the universal
theorem. The complete certificate remains the authority for all 48
entries, not any shortened displayed minor or exponent list.

C317/C403 already supply 2-saturation, (9), all 2-power quotients and
the specified full 2-Selmer/Sha statements. These old conclusions remain
whole. C421/C425 already supply all-class analytic tools and the exact
meaning of finite logarithms. The new conclusion is complete 29-primary
saturation, prime-to-29 indices and all 29-power inclusion quotients.
The elementary criterion is a precise working proof, not a claimed new
general theorem in the literature.

No exact value of [M_i:B_i], integral Mordell--Weil basis, determination
of global torsion order 1 versus 3, 29-Selmer exhaustivity or 29-primary
Sha vanishing follows. A full-rank image of global points is not a
computation of the ordinary ALL-place 29-Selmer group. Nor does (11)
establish residue-image equality at primes dividing 39069. No global
paired-ball cover, rational-t census, all-height point census, new
signature exclusion, GRH assertion, E3+, or Beal verdict is added.
The global assertions are over EACH own K_i or an isomorphic transport
of ALL the data; they do not assert these saturations over arbitrary
extensions. Every inherited broader map/fibre/extension theorem keeps
its own full scope. No closed attempt or historical verdict is changed.
