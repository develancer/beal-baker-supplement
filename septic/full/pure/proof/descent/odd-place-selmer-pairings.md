# T275 — supplementary E1 corollaries of the ENTIRE actual result

2026-10-03 UTC. This file applies the frozen prospective proof and all63
WHOLE accepted statement AND scope rows to the completed FP275. It changes
no prospective source, old artifact, target range or finite computation.
The numerical inputs below are read from the entire verified certificate,
not obtained by a new target evaluation.

## 1. Actual premise and falsifiers

The native and independently reconstructed full certificates are identical:

    runs/v1/full-checker/output/certificate.json
    1468499 bytes
    SHA256 6966b8d8cfe87de5e81977ac1293e8aca31e3d29d180e05b97343eb474bb8e5d.

The entire model0 pilot projection is unchanged,1281613 bytes, SHA256
a77e4e3076f9279d7c0d6b84c5739cb357adf6be9c234c7c5b995733e70b89ab.
Both complete checker verifications are PASS, with all63 premise rows,
all169 declared pins and the entire requested tables. All four actual
run records have exit0, no timeout and unchanged source snapshots.

For EACH model independently, in point order W,P,R,U,V the invariant
bits are

    place5: (0,0,1,1,0),   place7: (0,0,0,0,1).

Hence in the exact saved order P,R,U,V the normalized difference rows are

    l_5=(0,1,1,0),        l_7=(0,0,0,1).                       (1)

Bits mean invariants0 or1/2: the identification Br(K_v)[2]->F2 sends
invariant0 to0 and invariant1/2 to1. It is NOT multiplication by2 inside
Q/Z. The table already supplies every zero and nonzero entry on BOTH
models and BOTH places, with complete conjugation.

Falsifiers for the new deductions are: replacing the complete fixed table
by a sample; using a different finite class from C340; treating a known
nonzero c_v as sufficient without its nonzero pairing; confusing the
conic Brauer alpha with C319's incidence alpha; dropping another place
from reciprocity without a vanishing premise; replacing FULL Sel2 by a
sampled space; or assigning separate dyadic values from their sum. These
conditions are checked in the argument below before drawing a conclusion.

## 2. Both odd places are non-Kummer; global kernels on FULL Sel2

Fix ANY i in{0,1}, retaining its OWN actual K orientation, curve, Jacobian,
theta, octad and Weil pairing. Write V_i=J_i[2], c_i for C340's actual
canonical class, and gamma_i for the global Kummer injection. For the four
actual boundary classes put

    D_P=[P-W], D_R=[R-W], D_U=[U-W], D_V=[V-W].

By the entire T275 bridge and row(1), D_R (also D_U) has nonzero pairing
with c_(i,5), and D_V has nonzero pairing with c_(i,7). Each local D_A is
a Kummer class. The FULL local Kummer image is self-annihilating, so

    c_(i,5) is not Kummer, and c_(i,7) is not Kummer.             (2)

Equivalently T_(c_i)(K_5) and T_(c_i)(K_7) are empty. In particular c_i
is not in the FULL usual all-place Sel2(J_i/K). Since EVERY global Kummer
class belongs to that group, c_i is not globally Kummer either, and the
underlying J_i-torsor T_(c_i) has no K-point. No converse from a zero
pairing is being used.

Let beta_i:V_i->Q_i be the octad-module map, and distinguish
alpha_i^inc:V_i->E_28^vee from the new conic Brauer class. The WHOLE C329
statement identifies the ABSOLUTE-cohomology kernels exactly:

 ker(beta_i*:H1(K,V_i)->H1(K,Q_i))
   =ker((alpha_i^inc)*:H1(K,V_i)->H1(K,E_28^vee))
   =<c_i>.                                                    (3)

These are not just equal dimension counts. Combining (2)--(3) gives

    ker(beta_i*) intersect Sel2(J_i/K) = 0,
    ker(beta_i*) intersect im(gamma_i) = 0,                    (4)

and the same equalities with (alpha_i^inc)*. Thus BOTH induced maps are
injective on the ENTIRE usual Sel2, and on the ENTIRE global Kummer image.
These are absolute cohomology statements over the specified K; they do
not assert an equality of old/new fake Selmer groups or a local analogue
of the absolute kernel equality.

C329 also identifies, on ALL J_i(K)/2J_i(K),

    ker(beta_i* gamma_i)=ker epsilon_i,

where epsilon_i is the accepted actual old bitangent evaluation map to
L_i^*/(K^* L_i^{*2}), with L_i the OWN degree28 bitangent field. Consequently
epsilon_i is globally INJECTIVE on ALL J_i(K)/2J_i(K). This resolves the
formerly undecided rational attainment of the one-dimensional absolute
kernel: its intersection is zero over K. No local injectivity, arbitrary
base-extension version, or surjectivity/fake-Selmer equality is inferred.

## 3. The full norm-obstruction rank lies in the sharper interval

Use precisely C340's minimum support S* and R=O_K[1/210]. To avoid
confusing it with the boundary subgroup, denote the supported cohomology
space by Hsup_i=H1_et(R,V_i). C329 supplies
im(gamma_i) subset FULL Sel2 subset Hsup_i, and generic restriction is
injective. Thus gamma_i(D) below denotes its UNIQUE supported lift as
well as its absolute class. The actual obstruction is

    O_i:Hsup_i->H2_et(R,mu2)=Br(R)[2],
    O_i(xi)=xi cup c_i.

Local restriction and the invariant-bit maps define a linear evaluation
map ev_(5,7):Br(R)[2]->F2^2. By (1),

    ev_(5,7)(O_i(gamma_i(D_R)))=(1,0),
    ev_(5,7)(O_i(gamma_i(D_V)))=(0,1).                          (5)

Thus the two obstruction images are independent, already for elements of
the FULL Sel2. In particular

    2<=dim O_i(Sel2(J_i/K))<=dim im O_i=6-nu_i.

The last equality is the ENTIRE supported C340 theorem, with all three
cohomological obstruction dimensions retained. C339/C340 already give
nu_i>=3. Therefore, for BOTH actual models,

    3<=nu_i<=4,
    14<=dim Hsup_i=18-nu_i<=15,
    2<=dim im O_i<=3,           dim ker O_i=12.                 (6)

Here nu_i is STILL the rank on the FULL17-dimensional H1_et(R,Q_i), not
the supported squareclass norm rank rho=3 alone. Equation(6) neither
decides nu_i nor replaces supported cohomology by squareclasses. The
dimension interval for Hsup_i is not an interval asserting Selmer equality.

## 4. Reciprocity forces a dyadic non-Kummer place

For each actual finite place v define the functional on the ENTIRE
K-boundary group B_i by

 lambda_(i,v)(D)=the invariant bit of O_i(gamma_i(D)) at v.

It is well-defined and additive, and its values on H_i=<D_P,D_R,D_U,D_V>
are four-entry rows. Values on the whole B_i are determined uniquely by
these values because C317 gives B_i/H_i of odd order15. This definition
does not claim a census of additional boundary points over K_v.

For EVERY D in B_i, O_i(gamma_i(D)) is an actual global Brauer class.
At3 its local value is zero because C340 gives c_(i,3)=0. At EVERY finite
place outside210, both c_(i,v) and the local image of gamma_i(D) are
Kummer by C340 and functoriality, so their pairing is zero. At the sole
complex place it is zero. These are all omitted places: K has no real
place and S* contains exactly the two dyadic places and the places3,5,7.

Global Brauer reciprocity now gives the exact functional identity on B_i

    lambda_(i,p20)+lambda_(i,p21)
                   =lambda_(i,5)+lambda_(i,7),                (7)

where p20=(2,omega),p21=(2,omega-1),omega=(1+delta)/2. On the four named
generators in saved P,R,U,V order, the right side from (1) is

    (0,1,1,1).                                                (8)

It is nonzero. If c_i were Kummer at BOTH dyadic places, both left-hand
functionals would vanish by local Kummer isotropy, contradicting (8).
Thus at least one of the two dyadic c_(i,v) is not Kummer. Equations
(7)--(8) do NOT select which place, and do NOT decide whether both fail.

For C340's exact set
U_i={v in{p20,p21,5,7}:c_(i,v) is not Kummer} and m_i=#U_i,
equations(2) and(8) give

    {5,7} subset U_i, U_i meets{p20,p21}, hence 3<=m_i<=4.      (9)

All other local membership premises stay as in C340. Literal conjugation
transports these conclusions between the OWN model orientations and swaps
the named dyadic places; no new K-isomorphism of fixed-t curves is asserted.

## 5. Rank boundary, retained quantifiers and unresolved values

The ENTIRE C340 bound remains

    4<=rank J_i(K)<=dim FULL Sel2(J_i/K)
       <=11+min(6-nu_i,m_i-1)<=14.                            (10)

Its positive-m branch applies by (9). If m_i=3, (10) gives the conditional
upper bound13. Also nu_i=4 would give13. Neither antecedent is decided:
the still-possible pair(nu_i,m_i)=(3,4) retains the uniform bound14.
No new unconditional improvement of that uniform rank bound is claimed.
The new information is (2), (4), global epsilon injectivity, (6) and(9).

These consequences hold for EACH of BOTH actual models, ALL global
Jacobian points in the kernel/injectivity assertions, the FULL usual
all-place Sel2, and EVERY signed K-boundary divisor class in (7). Absolute
kernel statements remain compatible with EVERY permitted larger support
via generic restriction; the numerical dimensions in (6) concern S* only.
They neither determine a full local Kummer image nor infer positive
membership from a zero test. The exact individual dyadic functionals,
which dyadic places fail, fullnu, m, Selmer group and exact rank remain
undetermined beyond the stated bounds and identities.

The frozen prospective proof, all63 WHOLE premise statement/scope rows,
and EVERY inherited EVERY-S/full Pic-H2-Brauer/cohomology/global-local
Kummer/original-map/EVERY-fibre-extension/signed primitive nonzero/ALL6/
BOTH norms of SAME element/reverse-FIRST/ANY radical-equipped/signed-zero/
b6 proper order BOTH traces/original local7 separatezero/SAME embedding/
EVERYheight clauses are retained. The previously unresolved global kernel
intersection is explicitly sharpened to zero here, not retroactively
rewritten in historical statements. No arbitrary-extension version,
fake-Selmer equality, point/height census, Fermat/signature exclusion,
Beal verdict, GRH, formal proof or E3+ claim is added. This is supplementary
working E1 interpretation of the ENTIRE actual finite E2 endpoint.
