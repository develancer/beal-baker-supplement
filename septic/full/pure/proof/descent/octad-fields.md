# T269 working proof — actual octad fields from the complete finite certificate

This argument is conditional on the ENTIRE FP269 certificate passing. It is
not an assertion that a matrix or polynomial has already been computed. The
fixed finite identities are a separate E2 target; this geometric and arithmetic
interpretation is working E1. ALL52 whole accepted statement AND scope records
are incorporated unchanged. In particular no part of the original signed,
equipped, all-six-system, same-element, reverse-first or all-height applications
is replaced by the abbreviated names used below.

## 1. Actual inputs and precise finite premise

For EACH i=0,1 use the actual C273 geometrically smooth, geometrically integral
canonical plane quartic C_i:F_i(X,Y,Z)=0 over the literal oriented
K=Q(delta), delta^2=-7. These are the actual original-t covers and their
Jacobians J_i, with every whole-fibre and extension clause of C273. Write H
for the canonical hyperplane class. C280 proves the entire K-rational torsion
has order dividing9, so J_i(K)[2]=0. C319 supplies the actual K-defined
noneffective theta line bundle Theta_i with 2Theta_i=H and h0(Theta_i)=0.
It also identifies the actual quadratic refinement and all28 odd theta
characteristics/bitangents, including hyperflexes. C329 defines Omega_i as
the actual eight size7 stars in their Weil polar graph, proves its primitive
transitive G_K action, and specifies the associated FIELD N_i/K of degree8.

FP269 supplies BOTH records in protocol.md. For each it checks exactly:
a symmetric linear4-by4 M, det M=lambda F with lambda in K*; a monic
squarefree g in K[T] of degree8; four coordinates r_j in A=K[T]/g; a rational
linear chart L(r)=1; a rational linear function e(r)=T; and the three quadric
identities r^t M_X r=r^t M_Y r=r^t M_Z r=0. It further supplies monic
squarefree H_abs in Q[Z] of degree16, rational d,h in B=Q[Z]/H_abs and an
integer c, checking the norm identity and d^2=-7, g(h)=0 using delta=d,
and h+c*d=Z. The data and all identities use the actual coefficient field,
not a numerical embedding or merely matching cycle types. Both literal model
records are required even when the second is produced by conjugation.

## 2. The symmetric matrix has the ACTUAL theta characteristic

Apply the converse of Beauville Proposition4.2 to the smooth degree4 form
F'=det M=lambda F. Its zero curve is exactly C. Over the given field K it
gives a noneffective theta line bundle tau, with the symmetric resolution
 0 -> O_P2(-2)^4 --M--> O_P2(-1)^4 -> i_*tau -> 0.
There is no requirement that lambda have a square or fourth root in K.
The source locator, version and field hypotheses are in source-applicability.md.

For clarity the resolution explains descent directly. Nonzero determinant
makes M injective as a sheaf map. Smooth det implies corank exactly1 along C,
so its cokernel is a line bundle there, defined over K. The resolution gives
degree tau=2 and h0(tau)=0. Dualizing against O_P2(-3), and using M^t=M and
adjunction, identifies tau with tau^-1 tensor omega_C. These are constructions
over K, not only invariant geometric divisor classes. Thus tau tensor Theta^-1
is a K-defined degree-zero line bundle killed by2. Its class lies in J(K)[2]=0,
so tau is isomorphic to the ACTUAL Theta. The actual rational point W also
removes any Picard-descent ambiguity; no Brauer class is dropped in this step.

Put E=tau(H). Twisting the resolution gives
 0 -> O_P2(-1)^4 --M--> O_P2^4 -> i_*E -> 0.
Consequently the four quotient sections span H0(C,E), which has dimension4.
The symmetric cubic matrix A=adj(M), restricted to C, kills im(M) in either
slot because AM=MA=lambda F I. It therefore descends to a pairing
 E tensor E -> O_C(3H).
At each point M has rank3 and A is nonzero of rank1, so this pairing between
line bundles is nonzero at every point and is an isomorphism. In particular,
after any constant change of the four coordinates, each nonzero diagonal
cofactor has divisor twice the divisor of a section of E. Its half-divisor
has class E=Theta+H. This fact requires no retained RR discovery basis and
does not assume a chosen scalar is a square.

## 3. Smooth discriminant implies the ENTIRE reduced Cayley octad

Let q_X(u)=u^t M_X u and similarly q_Y,q_Z on P3. Work first over an algebraic
closure of K. Their common projective zero set is nonempty: three homogeneous
equations in four variables cannot have only the irrelevant ideal as radical.
At any common point u, a dependence of the three gradients would supply a
nonzero x=(x_X,x_Y,x_Z) with M(x)u=0 (characteristic is0). If rank M(x)<=2,
adj(M(x))=0, so all derivatives of det M vanish at x. If rank M(x)=3, its
kernel is spanned by u and symmetry gives adj(M(x))=a*u*u^t for a!=0.
Then, for each k=X,Y,Z,
 partial_k det M(x)=trace(adj(M(x))*M_k)=a*q_k(u)=0.
Both cases contradict smoothness of F at the projective point x.

Thus the three gradients have rank3 at EVERY base point. The projective
scheme is zero-dimensional and smooth, hence reduced. The three quadrics
form a complete intersection (height3 in the polynomial ring); its degree
is2*2*2=8. There are exactly eight geometric points, and the K-scheme O is
finite etale of degree8. This proves completeness in projective space, not
only inside a selected chart. No three distinct base points are collinear:
three zeros of a quadratic on their line would force all three quadrics to
vanish on that whole line, contradicting zero-dimensionality.

## 4. The octad points identify Galois-equivariantly with the ACTUAL stars

Label the eight geometric base points u_1,...,u_8 only for this proof. For
i!=j the form b_ij(x)=u_i^t M(x)u_j is nonzero: if it were identically0,
their entire line would be in the base scheme. After extending u_i,u_j to
a basis of the four-dimensional vector space, the corresponding congruent
matrix has its first two diagonal entries0 and off-diagonal entry b_ij.
On the line b_ij=0 its determinant is the square of the determinant of the
opposite2-by2 block. Since F is geometrically integral this restriction is
not identically zero. Thus b_ij is a bitangent and
 div_C(b_ij)=2D_ij
for an effective degree2 divisor D_ij. The argument is scheme-theoretic and
allows D_ij=2P (a hyperflex). On a nonhyperelliptic genus3 curve an effective
degree2 divisor has h0=1: a degree2 pencil would make the curve hyperelliptic.
Hence D_ij is an odd theta characteristic. Put v_ij=[D_ij-Theta] in J[2].
For the ACTUAL theta refinement q, q(v_ij)=h0(D_ij)+h0(Theta)=1 modulo2.

Any three distinct u_i,u_j,u_k are linearly independent by the preceding
paragraph and extend to a vector-space basis. In those coordinates the
remaining diagonal cofactor is
 2*b_ij*b_ik*b_jk.
It is nonzero on C. Its divisor equals2(D_ij+D_ik+D_jk). Section2 identifies
the half-divisor class with Theta+H. Since H=2Theta,
 D_ij+D_ik+D_jk ~ Theta+H,
 v_ij+v_ik+v_jk=0.
This is equality in the actual Jacobian, not in an abstract group substituted
for its Galois module.

Set a_i=v_i8 for i=1,...,7. Then v_ij=a_i+a_j. Oddness implies
q(a_i)=q(a_i+a_j)=1 and their Weil polar products are1 for i!=j,0 for i=j.
The7-by7 Gram matrix has off-diagonal entries1, diagonal entries0, rank6 and
kernel spanned by the all-ones vector. Therefore the map F2^7 -> J[2] taking
the standard basis to a_i has rank6 and kernel exactly the all-ones vector.
The28 vectors a_i and a_i+a_j are all distinct: equality would put a nonzero
vector of weight at most4 in that kernel. They therefore exhaust the actual
28 odd theta characteristics. Their polar product is1 precisely when their
unordered octad pairs share one vertex, and0 when disjoint. This is the
complete even-eight-coordinate quadratic model, with the actual q and pairing.

All constructions used the K-defined matrix and actual theta; labeling was
temporary, so the bijection between unordered pairs and bitangents is G_K
equivariant. In the pair-intersection graph on eight letters the cliques of
size7 are exactly the eight stars. Indeed pairwise intersecting edges which
do not all share a vertex lie in a triangle and number at most3. It follows
that u_i maps canonically to the star consisting of its seven incident
bitangents. This is a G_K-equivariant bijection O(Ka) -> Omega_i, respecting
the ACTUAL theta/Weil graph. Hence O is the actual C329 etale scheme Spec N_i.
This is stronger than an abstract group or Frobenius-type match.

## 5. Relative RUR exhausts the projective scheme and gives the actual FIELD

Because g is monic squarefree of degree8, its algebra A becomes a product
of eight copies of Ka. The four coordinate polynomials r define a projective
point at each root: L(r)=1 ensures nonzero coordinates. The three quadrics
put each point in O. If two normalized tuples gave the same projective point,
their common chart value1 makes them equal; e(r)=T would then make the two
roots equal. Thus the eight points are distinct. Section3 proves O has exactly
eight reduced points in ALL projective charts, so these are the entire scheme.
The map Spec A -> O is an isomorphism after the algebraic closure and hence
over K. By section4 and C329 it identifies A with the actual FIELD N_i.

In particular g is irreducible over K, without assuming an irreducible mod-p
reduction. Fieldness is a consequence of the actual transitive action, not a
finite-group guess or an unverified polynomial factorization. The primitive
and no-proper-intermediate conclusions of C329 now apply to this explicit
presentation. The new presentation preserves all its supported cohomology
and symbolic rank conclusions; it does not evaluate their class2 terms.

## 6. Absolute degree16 presentation and literal K orientation

Let H_abs=Norm_(K/Q)(g(Z-c*delta)) and B=Q[Z]/H_abs as checked in FP269.
The exact identity d^2+7=0 defines a unital embedding of the actual K into B
by delta->d, since T^2+7 is irreducible over Q. The identity g(h)=0 gives a
homomorphism of Q-algebras A -> B taking relative T to h and delta to d.
The primitive recovery h+c*d=Z makes it surjective. Both Q-vector spaces
have dimension16; it is an isomorphism. Equivalently the reverse map sends
Z to T+c*delta, and the norm identity proves H_abs(T+c*delta)=0. Thus B is
the actual FIELD N_i over Q with its specified K embedding, and H_abs is
irreducible over Q. Generator integrality has not been asserted.

Under full FP269 the mandatory paired_conjugate check proves the entire
second matrix, relative polynomial and coordinates are literal coefficient
conjugates and still checks both F_i independently. With c_1=-c_0 the two
absolute polynomials H_abs and relative-generator images h are equal,
whereas d_1=-d_0. The common Q-algebra thereby carries the TWO correct K
structures, and supplies an explicit semilinear transport, rather than
identifying their oriented K embeddings. The unique-theta construction and
contact-star map commute with this literal coefficient transport. Such an
explicit common Q-presentation, if certified, does not assert that the original
covers descend to Q or that the two fixed-t covers are K-isomorphic.

## 7. Finite discovery bounds and the RR algorithm

These bounds guarantee finite searches in characteristic0; the endpoint
checker verifies successful witnesses independently of search internals.
For any one of eight projective points, the polynomial
u0+a*u1+a^2*u2+a^3*u3 is nonzero and has at most3 roots in a. Across all
points there are at most24 forbidden values, so a in0,...,24 finds a chart.
Normalize by it. Coordinates u1,u2,u3 determine u0 in this chart. For each
pair of different points the polynomial (u1-v1)+b*(u2-v2)+b^2*(u3-v3) is
nonzero, excluding at most2 values. Across28 pairs at most56 values are bad;
b in0,...,56 therefore separates all points.

The16 embeddings of a separable degree8 K-field have two groups of8 according
to delta->+sqrt(-7) or -sqrt(-7). For zeta=T+c*delta, distinct embeddings in
the same group never collide because T is relative primitive. Only the64
cross-group pairs can collide, each at at most one c. Among0,...,64 one c
makes zeta absolute primitive and H_abs squarefree. Writing
g(Z-c*delta)=a(Z)+delta*b(Z), its norm is a^2+7b^2. Squarefreeness implies
gcd(b,H_abs)=1: a common root of b and H_abs would also annihilate a and
make H_abs have a repeated root. Thus d=-a/b modulo H_abs and h=Z-c*d
are a concrete exact construction of the required inverse coordinates.

For discovery only, the complete accepted divisors give
D=P+Q+2U+2V-W=3Theta-div(t(t-1)), degree6, h0(D)=4 by Riemann--Roch.
With q=q0*ell_UV^2, deg q=4, a conic q0 through the reduced P+Q, exact sheaf
colons on the actual smooth curve can recover four sections p_j/q of L(D).
Let h=dt/(du/F_v) on Z=1. Then div(h)=2Theta-H, so
f_j=h*(p_j/q)/(t(t-1)) is a basis of H0(Theta+H), and h*f_j*f_k are sections
of O_C(3H). The plane degree3 restriction map is an isomorphism, giving a
cubic symmetric matrix. Ishitsuka--Ito--Ohshita Algorithm2 takes its adjugate
and divides by F^2 to obtain a symmetric linear determinantal representation.
The exact degree44 formula in the preflight is its homogeneous arithmetic
realization. Repeated zeros, tangencies and original-map0/0 points require
the actual sheaf/colon calculation, never an unchecked numerator radical.
These details guide discovery but are not hidden premises of sections2--6:
the final independent matrix and RUR identities suffice even if an alternative
correct discovery method is used.

## 8. Falsifiers, limits and evidence

A wrong determinant coefficient fails the finite equality. Symmetry and a
nonzero scalar are essential. A repeated-root g is not an eight-point etale
presentation. Point coordinates without chart and primitive recovery can
list fewer than eight points; all three quadrics and all coefficients matter.
A numerical or abstractly compatible degree8 polynomial does not identify
the actual stars. A nonzero rational2-torsion group would invalidate theta
uniqueness; a singular quartic would invalidate the smooth-discriminant lemma.
The accepted inputs rule out both here. Dropping either actual model, silently
changing delta, omitting the inverse absolute embedding, or confusing opposite
K structures fails the selected entire endpoint.

The new fieldness/no-intermediate assertions are over the given K, where
C329 applies. Geometric matrix/RUR identities persist under base extension,
but the algebra may split and new rational2-torsion may appear; no arbitrary
extension version of fieldness or theta uniqueness is claimed. Every inherited
universal original-cover statement retains its own full scope unchanged.

No prime decomposition, maximal order, unit basis, localized class2 value,
kappa/nu, complete Selmer computation, numerical upper/exact Jacobian rank,
Mordell--Weil basis, point census, height bound, Fermat/signature exclusion or
Beal verdict follows from this task. C329's symbolic bounds remain symbolic.
No GRH, numerical root recognition, formal kernel check or E3/E4/E5 claim is
used. Acceptance requires the complete finite endpoint and an independent
review of this whole argument and primary-source applicability.
