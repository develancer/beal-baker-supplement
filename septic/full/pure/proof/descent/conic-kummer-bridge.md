# T275 — the actual conic class and all local boundary pairings

Prospective working E1 proof, 2026-10-03 UTC. No new target matrix,
quaternion, valuation or symbol is evaluated here. The entire finite FP275
is a separate prospective E2 premise; no favorable outcome is assumed.

## 1. Falsifiers before proof

1. An octad vector in the radical, or rank below three on the curve, would
   invalidate the conic and its sections. Smoothness must exclude BOTH.
2. A set-theoretic intersection of sections is insufficient: its Cartier
   multiplicity must be half the polar-pairing divisor. Hyperflexes stay.
   On the split Veronese, sections with parameters 0 and t^r must have
   coincidence order r and polar order 2r, for BOTH r=1 and r=2.
3. The relative degree-one class must give the actual canonical octad
   cocycle, not twice that class or an unidentified theta characteristic.
   The Hochschild--Serre edge must be derived with its Cech mixed component.
4. That edge lives in H1(K,J), after Picard identification, not uniquely in
   H1(K,J[2]). A constant Brauer class must cancel from normalized differences.
   Neither alpha(W)=0 nor a rational octad point is assumed.
5. The evaluation--Tate source must cover general smooth proper curves.
   The finite Kummer comparison must cover EVERY finite completion, including
   residue characteristic two. No hyperelliptic-only formula is transplanted.
6. The full matrix identity is a CONGRUENCE T^t A T=diag(d1,d2,d3,0), with
   T invertible and each d nonzero. Eigenvalues or an unsupported minor do
   not suffice. The quaternion signs and projective-scaling invariance matter.
7. At5 use the entire residue field of size25. At7 use normalized valuation
   v(delta)=1, not v(7)=1. Negative valuations, zero coordinates of a nonzero
   field element, conjugate uniformizer signs and unit normalization are kept.
8. The entire two-model/five-point/two-place table must be supplied even if
   an obstruction occurs early. A zero table annihilates the localized image
   of the K-boundary group only; it is not a local Kummer-membership test.

These are mathematical rejection conditions. Time or coefficient caps make
a finite attempt incomplete; they do not refute the universal bridge.

## 2. Entire premises and exact objects

Incorporate ALL63 WHOLE current accepted statement AND scope records in
accepted-inputs.json, with EVERY declared input pin. This retains the62
T274 premises unchanged and the entire C340 result. No historic arithmetic
is replayed, and a narrower paraphrase is not substituted for a premise.

Fix either i in{0,1}. Work on the ACTUAL original-t-preserving smooth plane
quartic C=C_i over literal oriented K=Q(delta), delta^2=-7. Put J=Jac(C).
C331 gives its actual symmetric linear matrix M with det(M)=lambda*F,
lambda nonzero, its actual eight-point octad Omega, and the identification
with C329's intrinsic star Galois set. C319/C331 give the actual rational
noneffective even theta Theta. For distinct a,b in Omega the nonzero linear
form b_ab=u_a^t M u_b cuts out 2D_ab, including contact multiplicity; the
ACTUAL classes t_ab=[D_ab-Theta] satisfy

    2t_ab=0,  t_ab=t_ba,  t_ab+t_bc=t_ac;  t_aa=0.                 (1)

The identities include repeated labels when interpreted using t_aa=0.
The actual identification with J[2] is t_ab=[e_a+e_b] in the even-subset
quotient, with its actual Weil pairing, as in C329/C340.

Use C340's SAME class c=boundary(1) in H1(K,J[2]), and its restrictions;
for a chosen geometric label a a cocycle is

    c_sigma=t_(a,sigma a).                                      (2)

Write cbar for its image in H1(K,J). C340 also identifies cbar with the
underlying J-torsor T_c; its degree64 map to J is a different torsor
structure. Neither class is assumed trivial, globally or locally.

The actual K-points W,P,R,U,V are C277/C294/C300, with the two infinity7
points U,V in the saved T253 order specified in input.json. Put
H=<[P-W],[R-W],[U-W],[V-W]>. C315 proves its rank and mod2 independence.
C317 gives the ENTIRE group B of images of degree-zero K-divisors supported
on all seven CLOSED boundary points, with B/H cyclic of order15. In
particular 15B is contained in H. No completion's larger boundary group is
identified with B.

The dependency graph for the new result is

    C331 contact/matrix identities -> conic and degree-one descent -> cbar
    Creutz general-curve pairing + Milne Kummer compatibility -> local cup
    full FP275 congruence/symbol table -> all boundary pairings
    C317 odd index15 -> the whole localized K-boundary implication.

C340's all-place Selmer/rank conclusions and all inherited EVERY-S and
application clauses remain premises, not claims newly computed below.

## 3. A smooth conic over the entire curve

Regard M on C as an O_C(1)-valued symmetric bilinear form on O_C^4. At any
geometric point of det(M)=0 its rank is three. Indeed rank at most two
makes its whole adjugate zero, so all derivatives of det(M) vanish and the
plane quartic is singular. Constant rank gives a line subbundle R=rad(M)
and a rank-three quotient E=O_C^4/R. The induced O_C(1)-valued form on E
is nondegenerate. Its isotropic lines form a smooth proper conic f:S->C,
etale-locally P1; let alpha in Br(C)[2] be its Severi--Brauer class.

This construction does not choose a global trivialization of O_C(1).
Changing a local trivialization scales the form by a unit, preserving its
isotropic conic. The associated PGL2 torsor and Brauer class therefore
glue. A conic class is killed by two: for example its degree-two relative
hyperplane bundle kills the relative-degree-one Brauer obstruction, or
the local quaternion presentations in section7 show the same fact.

Every geometric octad vector u_a is isotropic for every member of the net.
It never enters R. If M(x)u_a=0, rank three implies adj(M(x))=r*u_a*u_a^t
for a nonzero scalar r. Writing M=XM_X+YM_Y+ZM_Z, each determinant partial
would be r*u_a^t M_j u_a=0, since a is in the whole octad. This contradicts
smoothness. Thus u_a has a nowhere-zero image in E and gives a section
s_a:Cbar->Sbar. The formation of these sections commutes with Galois:
sigma(s_a)=s_(sigma a). The octad is not assumed rational over K.

Each section is an effective Cartier divisor on the smooth ruled surface
Sbar, and L_a=O_Sbar(s_a) has degree ONE on every geometric conic fibre,
where degree means its P1 degree. It is not the degree-two plane embedding.
Its existence gives Sbar=P(V_a) for the rank-two bundle V_a=f_*L_a, with
quotient convention and tautological bundle L_a. The relative Picard
sequence is

    0 -> Pic(Cbar) --f*--> Pic(Sbar) --fibre degree--> Z -> 0.     (3)

For completeness, the kernel consists of pullbacks: a line bundle whose
restriction to every P1 fibre is trivial has a rank-one pushforward, and
the evaluation map from its pullback is an isomorphism fibrewise, hence
everywhere. Injectivity follows by pulling back along s_a. The same
fibrewise calculation for degree one justifies the asserted projective
bundle and tautological bundle.

## 4. Exact coincidences and the relative Picard cocycle

Fix distinct a,b. Work etale-locally at a point of Cbar, trivializing E
and its value line. A split nondegenerate ternary form can be put into
the form XZ-Y^2 up to invertible linear change and unit scale. Its conic
has Veronese parameter (r:s)->(r^2:rs:s^2). The polar pairing of two such
vectors is a unit times (r_a*s_b-s_a*r_b)^2; the factor1/2 is a unit in
characteristic zero. The primitive images of u_a,u_b differ from these
Veronese vectors by local units, since neither image vanishes. Consequently
the Cartier coincidence divisor E_ab of the two sections satisfies

    div_C(b_ab)=2E_ab.

The inherited exact identity div_C(b_ab)=2D_ab gives E_ab=D_ab, including
every multiplicity. Sections a,b are not generically identical because
b_ab is not identically zero. This proof also covers coincident contacts
of three sections and hyperflexes; it does not require transverse contact.

By (3) there is a unique class N_ab in Pic(Cbar) such that

    L_b tensor L_a^-1 = f* N_ab.

Choose any third label d different from a,b. Pullback along s_d is valid
even if sections meet: neither image is contained in the other divisor.
The exact coincidence computation gives

    N_ab = O_Cbar(D_bd-D_ad),
    [N_ab]=t_bd-t_ad=t_ab in J[2].                              (4)

No cancellation of a factor two in the Jacobian is used. As a useful
independent identification, let N_a=s_a*L_a. Pulling the ratio to s_a and
s_b gives N_a+N_b=2D_ab=K_C in Pic(Cbar). Three distinct labels imply all
N_a are equal. Add L_b-L_a and L_c-L_b and compare L_c-L_a to obtain
N_a=D_ab+D_bc-D_ac=Theta from the actual triangle relation and
2D_ac=2Theta. Thus even this normal bundle is the ACTUAL Theta, not an
unspecified square root of K_C.

Taking b=sigma a in (4), the connecting cocycle of the relative degree-one
element in (3) is

    sigma(L_a) tensor L_a^-1 = f* t_(a,sigma a).                 (5)

It is precisely the image of (2) in H1(K,Pic(Cbar)).

## 5. Explicit Cech comparison with the Brauer edge

We verify that the class in (5) is h_C(alpha), where h_C is the algebraic
Brauer Hochschild--Serre edge. This comparison is needed in addition to
knowing that both classes have order at most two.

Work over a finite Galois extension defining a selected s_a and the
finitely many bundles/isomorphisms used, refining covers as necessary;
equivalently use continuous Galois Cech cochains over Kbar. Take a common
Galois-stable etale cover of Cbar on which V=f_*L_a and the bundles
N_sigma=sigma(L_a)/L_a (viewed on Cbar by (3)) are free. Write g_jk for
the GL2 transition matrices of V and n_(sigma,jk) for those of N_sigma.
Projection formula supplies

    sigma(V) = f_*sigma(L_a) ~= V tensor N_sigma.

Choose local matrices A_(sigma,j) expressing these isomorphisms. With
consistent frame convention the overlap equation is

 A_(sigma,j) sigma(g_jk) A_(sigma,k)^-1
                  = n_(sigma,jk) g_jk.                         (6)

The Galois action on cover indices is implicit in this equation; all
terms can be compared on the common refinement. Projectivizing gives
the descent data of S itself. In particular the A's are GL2 lifts of
its genuine PGL2 descent data, not new arbitrary twists of the conic.

The central extension 1->Gm->GL2->PGL2->1 computes the class alpha by
the failure of these lifts to glue. In the total complex of Galois and
cover cochains, its degree-two scalar cocycle has: trivial (0,2)
component, since the g_jk already glue V; (1,1) component n_(sigma,jk)
from (6); and a (2,0) component from the scalar discrepancy between
A_sigma sigma(A_tau) and A_(sigma tau), using
N_sigma tensor sigma(N_tau) ~= N_(sigma tau). Associativity makes this
a total cocycle. Changes of frames, cover or lifts change it by a total
coboundary. This is the usual defining boundary of the PGL2 torsor, so
it represents alpha.

The Hochschild--Serre edge takes precisely the classes of the mixed
(1,1) component in H1(K,H1(Cbar,Gm))=H1(K,Pic(Cbar)). Here they are
[N_sigma]. Thus

    h_C(alpha)=[sigma -> t_(a,sigma a)] in H1(K,Pic(Cbar)).      (7)

Reversing a projectivization or cocycle convention can negate both
descriptions; the classes are killed by two, so the equality is unchanged.
This also explains why using the plane hyperplane class would lose the
information: its fibre degree is two, whereas L_a has degree one.

The K-point W splits the Galois sequence
0->J(Kbar)->Pic(Cbar)->Z->0 by n->[nW]. Hence H1(K,J) injects into
H1(K,Pic(Cbar)); indeed it is an isomorphism because continuous
H1(K,Z)=0. Under this identification (7) is exactly cbar. It does NOT
distinguish all lifts of cbar in H1(K,J[2]); their differences are global
Kummer classes. No such extra distinction is needed or asserted.

The conic is geometrically split, already by s_a, so alpha lies in the
algebraic Brauer group used in the source. Replacing alpha by alpha+A for
A in Br(K) preserves (7). The normalized class alpha-alpha(W) has value
zero at W and the same edge, without any assumption that alpha(W)=0.

## 6. Local evaluation, Tate duality and the SAME finite class

Let v be ANY finite place of K and k=K_v. Base change all the preceding
objects through this SAME embedding. C is proper, smooth and geometrically
integral over k, with W in C(k). Creutz v2 section3.3, diagram(3.3), printed
p9, states the compatibility of degree-zero Brauer evaluation with the
Tate pairing through h_C for precisely this general curve setting. Its
Lemma3.4 pp8--9 also identifies the normalized class at W. The source's
Br denotes the algebraic Brauer group, and alpha belongs to it as just
proved; no hyperelliptic specialization in its later section4 is used.

For EVERY P in C(k), applying the diagram to [P-W] gives

    alpha(P)-alpha(W) = Tate([P-W],cbar_v) in Br(k)[2].          (8)

Use the canonical principal polarization of the ACTUAL J and its ACTUAL
Weil pairing from C319/C329. Milne ADT2006 Theorem I.3.2, its Kummer diagram
on printed p42, and Remark I.3.5 p44 identify (8) with

    alpha(P)-alpha(W) = kappa_v([P-W]) cup_(e2) c_v.            (9)

This is an equality of Brauer classes; applying inv_v gives values in
{0,1/2}. There is no extra factor two or conversion of a nonzero class
into zero. Possible duality sign conventions agree on these two-torsion
values. The theorem's characteristic-zero hypothesis holds at EVERY
finite completion, including BOTH dyadic completions; good reduction and
odd residue characteristic are not required for (8)--(9).

The finite Kummer image is self-annihilating, as already supplied in C340
and by the same Milne diagram. Thus changing a lift of cbar_v by a Kummer
class leaves (9) unchanged. We nevertheless use the specific c_v of (2).
If any value in (9) is nonzero, c_v cannot be Kummer. Conversely vanishing
on a specified subgroup tests only its annihilation. Vanishing for all
J(k) would imply cbar_v=0 by local Tate duality, but a finite set of known
global points is not asserted to generate J(k)/2J(k).

## 7. Congruences, the Clifford quaternion and projective scaling

Let A=M(P) at any actual rational point, after choosing its saved nonzero
projective coordinate vector. The protocol's exact symmetric elimination
uses column additions, swaps and orthogonalization. Each changes the
basis by an invertible matrix of determinant1 or-1. If remaining diagonal
values are zero but a polar entry is nonzero, q(v_i+v_j)=2b(v_i,v_j) is
nonzero. If both kinds of entry are zero, the remaining form is zero.
Induction therefore gives a full invertible T with

    T^t A T=diag(d1,d2,d3,0), each d_j!=0, det(T)=+1 or-1.      (10)

Rank is exactly three by section3, and the last column is its radical.
The first three columns identify the WHOLE quotient form, not just a
candidate three-dimensional piece. The finite certificate verifies (10)
entry by entry, together with T's determinant.

For the nondegenerate ternary form q=<d1,d2,d3>, its Clifford generators
e_j have e_j^2=d_j and anticommute for distinct indices. The even algebra
has basis1,e1e2,e1e3,e2e3. Taking I=e1e2 and J'=e1e3 gives

    I^2=-d1*d2, (J')^2=-d1*d3, I J'=-J' I.

Thus C0(q) is the quaternion(x,y), x=-d1*d2, y=-d1*d3. Both are nonzero.
Its Brauer conic is the SAME isotropic conic: multiplication of q=0 by
d1 gives z^2-x Y^2-y Z^2=0 with z=d1 X. To see the Brauer identification
directly, if x is nonsquare set r=z+sqrt(x)Y and s=z-sqrt(x)Y, so
rs=y Z^2. Over k(sqrt(x)) parameterize this conic by
(r:Z:s)=(y t^2:t u:u^2). Conjugating sqrt(x) swaps r,s and acts on
(t:u) by (u:y t). The matrix [[0,1],[y,0]] squares to y*Id. Its scalar
descent obstruction is the cyclic algebra for k(sqrt(x))/k with parameter
y, exactly the quaternion(x,y). If x is square both are split. This
argument is over any field of characteristic different from two.

Consequently (10) computes alpha(P), not a different Clifford invariant.
Scaling the projective coordinates by lambda scales A and all three d's
by lambda under the same congruence; it multiplies x,y by lambda^2 and
preserves their squareclasses and conic. A different quotient basis also
preserves the conic class. No selected affine chart is excluded.

## 8. Exact local valuations and the odd Hilbert formula

This section proves the mathematical meaning of the protocol's finite
records; it evaluates none of its target parameters.

At the unique place over5 the accepted ground field has unramified
quadratic completion, uniformizer pi=5 and residue field
F25=F5[d]/(d^2+7). The basis1,delta is an integral local basis: its
discriminant is a5-adic unit, and the residue polynomial is irreducible.
For a,b in Q, not both zero, reduction after dividing by the lesser
coordinate valuation cannot cancel in the residue basis1,d. Therefore

    v5,K(a+b*delta)=min(v5(a),v5(b)).                           (11)

Zero coordinates have valuation+infinity. After normalization by pi^v,
the full two-coordinate residue is nonzero.

At the unique place over7, X^2+7 is Eisenstein, delta is a uniformizer,
O_k=Z7[delta], and the residue field is F7. The valuations of a and b*delta
are respectively even and odd, so finite equality is impossible and

    v7,K(a+b*delta)=min(2v7(a),2v7(b)+1), v7,K(delta)=1.         (12)

This includes arbitrary negative coordinate valuations. A unit has both
coordinates integral and its constant coordinate is a unit; its residue
is that coordinate modulo7. Normalizing by delta^v produces the exact
unit whose residue must be used. Replacing v by the rational v7 would
give the wrong invariant.

Here is an elementary formula valid for EVERY complete discretely valued
field k of odd finite residue cardinality q. Write x=pi^r u,y=pi^s w with
r,s in Z and u,w units, and chi(zbar)=zbar^((q-1)/2) in{+1,-1}. Then

 (x,y)_k=(-1)^(r*s*(q-1)/2) * chi(ubar)^s * chi(wbar)^r.         (13)

The symbol is+1 for the split quaternion and-1 for the nonsplit one;
inv(x,y)=(1-(x,y)_k)/4 in{0,1/2}. We justify every ingredient. Quaternion
classes are the Kummer cup symbols, hence bilinear on k*/k*2; symmetry
follows from cup commutativity in two-torsion (also from exchanging the
quaternion generators). A unit is a square iff its residue is square,
by simple-root Hensel, since2 is invertible. A nonsquare unit u defines
the unramified quadratic extension by X^2-u. Its unit norm is surjective:
the finite-field norm F_(q^2)*->F_q* is onto, and after lifting a residue
norm, the remaining quotient in1+pi*O_k has a square root by Hensel;
multiplication by this ground square root corrects the norm exactly.
Finite-field norm surjectivity follows from cyclicity of finite-field
multiplicative groups and the exponent q+1. The usual elementary proof
of cyclicity uses the bound on roots of X^n-1 to find an element of the
full exponent; that exponent then equals the group order.

The quaternion(u,z) is split iff z is a norm from k(sqrt(u)); this follows
also from the conic z0^2-u z1^2-z z2^2=0 above (a nontrivial point has
z2!=0 when u is nonsquare). Thus two units have symbol+1, whereas
(u,pi)=chi(ubar), since valuations of norms from the unramified quadratic
extension are even. Finally (pi,-pi)=+1 because -pi is the norm of
sqrt(pi). Bilinearity gives (pi,pi)=(pi,-1)=chi(-1), and symmetry gives
(pi,w)=chi(wbar). Expanding the two arguments pi^r u,pi^s w proves (13),
including negative r,s. The character of -1 is(-1)^((q-1)/2).

Formula(13) is NOT used at dyadic places. Equations(8)--(9) remain valid
there. At5 equation(13) uses q=25; at7 it uses q=7 and (12).

The native implementation may obtain its symbol from its exact local
Hilbert API; the independent checker applies (11)--(13). Agreement has
mathematical meaning because of this proof, not just two equal outputs.
The stored invariant BIT is (1-symbol)/2, so it represents twice the
local invariant. Subtraction of classes is therefore XOR of these bits.

## 9. Complete finite endpoint and both possible interpretations

The ENTIRE FP275 obligation is exactly BOTH models, ALL five labels in
order W,P,R,U,V, and BOTH places5,7. It includes all ten evaluated4x4
matrices, full congruences/determinants/diagonals, all ten quaternion pairs,
all twenty complete local valuation/unit/residue/character/symbol records,
and all sixteen differences relative to the same model/place W. The
whole four old source certificates remain embedded unchanged. Their
acceptance is inherited; current matrix evaluation and all new finite
identities are checked independently. The exact whole model0 pilot is
retained in the full result. No successful subtable replaces this premise.

For model i, place v in{5,7}, and A in{P,R,U,V}, let eps_(i,v,A) be the
recorded XOR. Once the ENTIRE finite premise is supplied, (9) proves

    eps_(i,v,A)/2 = inv_v(kappa_v([A-W]) cup c_(i,v)).          (14)

For every four integers n_A, including negatives and zero, bilinearity
therefore identifies the pairing on sum_A n_A[A-W] with the parity sum
of the four recorded bits. This supplies the ENTIRE homomorphism on the
localized image of H, not only the four individual point values.

If ANY one of the four bits for a fixed i,v is1, c_(i,v) is not in the
FULL local Kummer image. In C340's notation this proves v in U_i. Its
translated torsor T_c consequently has no K_v-point. This tests the
same c as the accepted Selmer obstruction, rather than a new class.

If ALL four bits for that i,v vanish, the functional vanishes on H.
For every b in the ENTIRE K-boundary group B, 15b lies in H by C317.
The pairing has exponent two, so pairing(b,c_v)=pairing(15b,c_v)=0.
Thus the image of B in J(K_v)/2J(K_v) annihilates c_v. More generally
the computed functional on H has a UNIQUE extension to B, since B/H
has odd order. This does not assert that B generates J(K_v)/2J(K_v),
and does not enumerate boundary points that split only over K_v.

All-zero output is a successful bounded endpoint with the preceding
annihilation conclusion, not a failed test warranting automatic escalation.
It proves neither c_v Kummer nor cbar_v zero. No outcome is presumed here.
In either case C340's unconditional4<=rank<=dim FULL Sel2<=14 and its
conditional m,nu bounds persist, with no new uniform improvement asserted.

Literal conjugation exchanges the two own K orientations and transports
the complete matrices, forms, points and symbols. Places5,7 are stable.
At7 the chosen uniformizer conjugates to-delta: a normalized unit changes
by the factor(-1)^v in addition to conjugation, so raw units need not be
simple conjugates. The conic class and invariant, and hence the difference
tables, transport exactly. Since the prescribed pivot choice depends only
on zero/nonzero tests and indices, its full congruence transports as well.
This is semilinear transport, not a K-isomorphism of the fixed-t curves.

## 10. Symbolic controls, evidence boundary and retained scope

For the geometric controls, in the split form XZ-Y^2 over a characteristic
zero DVR use Veronese vectors (1,0,0) and(1,t^r,t^(2r)). The section
coincidence ideal is(t^r), while their polar value is t^(2r)/2. Thus r=1
has multiplicities1 and2 and r=2 has2 and4. The second case specifically
detects replacing a hyperflex contact by its reduced support. These are
unrelated symbolic examples, not evaluations of the actual octad.

For the constant-twist control, replace any Brauer class alpha by alpha+A
with A in Br(k)[2]. Every individual evaluation changes by A, while
(alpha+A)(P)-(alpha+A)(W)=alpha(P)-alpha(W). Thus even a class nonzero
and constant on all five points has zero normalized table; a checker must
not report non-Kummer merely from a nonzero individual invariant.

The proof also covers offdiagonal pivots, arbitrary square rescaling,
fractional parameters and both possible residue characters. Exact rank2
or rank4 records, zero quaternion parameters, invalid local residues,
or a omitted label/place/model fail the finite contract. They do not
produce a mathematical local verdict. Finite time/bit guards and exact
whole source/pilot bindings are operational completeness requirements.

The new universal result is working E1. The fixed full table, once supplied,
is separate E2 arithmetic; it does not by itself establish the geometric
or Tate interpretation. No target numerical table is assumed in this file.

Every inherited EVERY-S/full Pic-H2-Brauer/cohomology/ALL global and local
Kummer/FULL usual all-place Sel2 statement remains with its original
quantifiers. In particular the full three-dimensional obstruction quotient,
unknown fullnu, all old/new absolute-kernel identities, and the unresolved
rational Kummer intersection are retained. The exact new evaluation identity
holds at EVERY finite completion; the finite table is only at5 and7.

The entire63 statement AND scope rows also retain original-map,
EVERY-fibre/extension, signed primitive nonzero, ALL6 full systems, BOTH
norms of the SAME element, reverse-Fermat-FIRST, ANY radical/equipped
embedding, signed/zero coordinates, b6 proper order/BOTH trace maps,
original local7 branches with separate zero, SAME embedding and EVERY
height. No antecedent is removed. New local statements concern actual
models and places; arbitrary-extension fieldness, saturation, rank bounds
or boundary censuses are not inferred from transport of identities.

There is no full local-image or Selmer census, exact m/nu/rank computation,
Mordell--Weil basis, point or height census, new Fermat/signature exclusion,
Beal verdict, GRH assumption, formal proof or E3/E4/E5 assertion. No closed
artifact, historical evidence or controller state is changed by this proof.
