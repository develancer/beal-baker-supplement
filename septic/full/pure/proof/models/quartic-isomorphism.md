# T239 — exact certificates for a smaller actual genus-three model

This is a conditional universal E1 argument for the entire selected
contract. Its premises are the full current C270 and C271, including
the latter's complete inherited C240 and C269 scope. The new finite
certificate FP239 must supply a model, both rational maps, every
identity and denominator test, and geometric smoothness. At this
source stage no model type, coefficient, successful discovery or
verified target result is assumed.

## 1. Falsifiers and symbolic reference controls

The following are falsifiers of the proposed certificate or its
interpretation, to be checked before any conclusion is accepted.

* A presentation changes the actual function field or the fixed
  embedding \(K=\mathbb Q(\delta)\), \(\delta^2=-7\).
* A proposed quartic has a geometric singularity, possibly with
  coordinates outside \(K\), or a hyperelliptic polynomial has a
  repeated factor, wrong degree or silently changed scalar twist.
* A denominator is zero as an element of the appropriate function
  field, even though its displayed polynomial is nonzero. This
  includes denominators arising after substituting a rational map.
* A defining-equation or either composition identity fails, or
  the proposed maps factor through a proper subfield rather than
  identify the whole actual field.
* An affine chart is treated as the complete smooth projective
  curve; a zero of a map denominator loses a point or an entire
  \(t\)-fibre; or the displayed \(t\)-function is not the original one.
* Conjugating a model but not its maps changes its arithmetic
  interpretation, or a pair of marginal points is substituted for
  the actual incidence and odd-element descent condition.
* The C240 reverse assumes Fermat before deriving it, drops a
  coefficient or one norm, or loses an embedding, a signed-zero
  coordinate, the \(b=6\) trace conversion or an original local
  zero case.

Cheap controls are symbolic and require no target computation.
The quartic \(X^4+Y^4+Z^4\) is smooth: in its \(Z=1\) chart,
with \(q=u^4+v^4+1\),
\[
                q-\frac u4q_u-\frac v4q_v=1.
\]
The other two charts have the same identity. In contrast,
\(X^4+Y^4\) is singular at \([0:0:1]\).
Both \(u^7-u\) and \(u^8-u\) are squarefree in characteristic
zero. At zero their derivatives are \(-1\); at the nonzero roots
the derivatives are respectively six and seven. A polynomial
with the factor \((u-1)^2\) must fail the squarefreeness test.
The two infinity charts in Section 4 distinguish degrees seven
and eight without discarding any point.

An invertible rational change such as
\(U=u+1,\ V=v/(u-a)\), with inverse
\(u=U-1,\ v=V(U-1-a)\), has exact two-sided identities in the
function field. Its displayed pole is not permission to delete
points of a smooth projective model. A denominator equal to the
defining relation is zero in that field and must be rejected.
These controls test meanings, not the unknown target outcome.

## 2. The degree-six presentation is the same actual field

Use the complete C270 polynomial \(R_0(t,W)\), with the literal
orientation
\[
 \delta=\frac{\prod_{0\le i<j\le6}(\zeta^i-\zeta^j)}{343}
        =-1-2\zeta-2\zeta^2-2\zeta^4.
\]
C271 proves that
\[
 F=K(t,w)=\operatorname{Frac}(K[t,W]/(R_0))
          =L^{M_0}                                      \tag{1}
\]
is the actual function field of the smooth projective
geometrically integral genus-three curve \(Y_0/K\).
In particular \(R_0\) is monic irreducible of degree fifteen
in \(W\) over \(K(t)\). This is an accepted characteristic-zero
statement, not an inference from a reduction modulo a prime.

The recorded coefficient of \(t^6\) is \(aW+b\), where
\[
 \begin{split}
 a&=-\frac{10706059+5764801\delta}{22781250},\\
 b&=-\frac{161414428}{512578125}
                      +\frac{23059204}{1537734375}\delta .
 \end{split}                                                   \tag{2}
\]
All higher \(t\)-coefficients are zero. Since \(1,\delta\)
are linearly independent over \(\mathbb Q\), \(a\ne0\).
Thus \(\deg_t R_0=6\).

Monicity and irreducibility in \(K(t)[W]\), by Gauss's lemma,
give irreducibility in the unique factorization domain
\(K[t,W]\). Regarding the same polynomial as an element of
\(K[W][t]\), its content must be a unit: a nonconstant content
would factor this irreducible polynomial, whose \(t\)-degree
is positive. A second application of Gauss's lemma therefore
gives irreducibility in \(K(W)[t]\). The underlying elementary
fact is that the product of primitive polynomials over a UFD
is primitive, as reduction modulo each prime factor shows;
clearing denominators in a fraction-field factorization then
gives a factorization of the primitive polynomial.

The element \(w\) is nonconstant and hence transcendental over
\(K\). Otherwise the exact constant field \(K\) would put
\(w\) in \(K\), contradicting \([K(t,w):K(t)]=15\).
Consequently
\[
 F=K(w)[t]/\left(R_0(t,w)/(aw+b)\right),\qquad [F:K(w)]=6. \tag{3}
\]
The denominator \(aw+b\) is a nonzero field element. Its zeros
as a function are still points of \(Y_0\); the monic presentation
in (3) does not remove them from the projective curve.
This is a change of computational presentation with the same
generators and the same original \(t\), not a new cover.
The conjugate statements hold for \(R_1=\overline{R_0}\).

## 3. The complete finite model-and-map premise

All coefficients and identities below are over the fixed
\(K=\mathbb Q+\delta\mathbb Q\), with exact rational arithmetic.
FP239 chooses one of the following alternatives.

**Quartic branch.** Supply a nonzero homogeneous polynomial
\(Q(X,Y,Z)\) of degree four. On each of the three standard
projective charts, let \(q_j(U,V)\) be its dehomogenization.
Supply exact polynomial witnesses
\[
       A_jq_j+B_j\partial_Uq_j+C_j\partial_Vq_j=1
       \quad (j=X,Y,Z).                                  \tag{4}
\]
Equivalent witnesses using all homogeneous partials are
acceptable, since Euler's identity
\(4Q=XQ_X+YQ_Y+ZQ_Z\) gives the same nonsingularity test.
The identities must hold over \(K\), not only after evaluating
some points or reducing modulo primes. For rational map
coordinates write \(q(u,v)=Q(u,v,1)\).

**Hyperelliptic branch.** Supply \(h(u)\in K[u]\) of degree
seven or eight, with nonzero leading coefficient, and a Bezout
identity
\[
                    A(u)h(u)+B(u)h'(u)=1.                \tag{5}
\]
Here the affine equation is \(q(u,v)=v^2-h(u)=0\);
its full smooth projective completion is specified in
Section 4. A nonsquare leading scalar is retained.

In either case let \(F_C=\operatorname{Frac}(K[u,v]/(q))\);
Section 4 proves that this is a field of the proposed
geometrically integral curve. Supply
\[
 u=U(t,w),\quad v=V(t,w)\quad\hbox{in }F,
 \qquad t=T(u,v),\quad w=B(u,v)\quad\hbox{in }F_C,          \tag{6}
\]
as explicit rational functions. The letter \(B\) in (6)
denotes the inverse \(w\)-coordinate and is unrelated to the
Bezout coefficient in (5).

The full finite verification must establish all of the
following in the specified quotient fields:
\[
 \begin{gathered}
 q(U,V)=0,\qquad R_0(T,B)=0,                              \tag{7}\\
 T(U,V)=t,\quad B(U,V)=w,\qquad
 U(T,B)=u,\quad V(T,B)=v.                                \tag{8}
 \end{gathered}
\]
Every original denominator and every denominator needed
after substitution in (7)–(8) must be nonzero in its field.
Nonzero here means nonzero in the quotient, not merely as a
polynomial expression. Clear denominators only after that
condition has been checked.

There are exact finite ways to check this without importing
the discovery engine's Riemann–Roch or normalization routine.
For \(F\), division by its irreducible defining polynomial
in \(K(t)[W]\), or by (3) in \(K(w)[t]\), tests a numerator
for zero. For \(F_C\), one can use exact polynomial ideal
membership, or division in \(K(u)[v]\) after making \(q\)
monic there. Clearing its nonzero leading coefficient in
\(v\) is legitimate. A proposed certificate can record the
corresponding reduction identities and nonzero remainders.
All substitutions, signs and coefficients are retained.

The same complete data and identities are required for the
coefficient conjugates under \(\delta\mapsto-\delta\), with
\(R_1\) replacing \(R_0\). Conjugation of an exact identity
proves its conjugate mathematically, but the finite record
must still identify the whole corresponding model and maps,
as selected in the preflight. No guessed curve with matching
genus, moduli invariant, branch values or reduction substitutes
for (6)–(8).

FP239 is solely this complete exact finite premise. A
discovery timeout, an unsupported CAS method, a modular pilot
or successful generic controls do not discharge it. The
universal interpretation follows only from the proof below.

## 4. Why the certificates give the required smooth curves

For a quartic, (4) persists over every extension of \(K\).
At any geometric point of a chart, the equation and both
partial derivatives therefore cannot vanish simultaneously.
Localizing the ambient polynomial ring, a nonzero partial
is a unit and the hypersurface is regular by the Jacobian
criterion. Equivalently its equation has a nonzero linear
term in the regular local parameters. Thus all three charts
are geometrically nonsingular. In characteristic zero this
is geometric smoothness.

The homogeneous quartic is geometrically irreducible and
reduced. A repeated component would make every partial zero
along that component. Two distinct positive-degree components
in the projective plane meet over the algebraic closure, and
their product has zero gradient at any intersection. This
would contradict (4). One may justify the intersection fact
without a point search: an ideal generated by two homogeneous
positive-degree polynomials in three variables has height
at most two, whereas the irrelevant maximal ideal has height
three; hence its projective zero locus is nonempty over an
algebraically closed field. Therefore the quartic itself is
a smooth projective geometrically integral curve \(C\).
Its \(Z\ne0\) chart is dense and has function field \(F_C\).

For the hyperelliptic branch, (5) says that every root of
\(h\) over an algebraic closure is simple. Since its degree
is positive, \(h\) is not a square in \(\overline K(u)\):
at any of these simple roots it has odd valuation.
Hence \(v^2-h(u)\) is geometrically irreducible. In the
affine chart, a singular point would have \(v=0\), \(h=0\)
and \(h'=0\), contrary to (5).

The infinity chart is explicit. Set
\[
 s=1/u,\qquad z=v/u^4,\qquad
                    H(s)=s^8h(1/s).                     \tag{9}
\]
Glue \(v^2=h(u)\) to \(z^2=H(s)\) along \(u\ne0\)
using (9). These two charts give a finite degree-two
cover of \(\mathbb P^1_K\): on each base chart its coordinate
algebra is free of rank two. The glued curve is consequently
proper, and projective, over \(K\). The two charts agree
on their overlap and have the same function field \(F_C\).

If \(\deg h=8\), then \(H(0)=a_8\ne0\). There are two
distinct geometric infinity points \(z^2=a_8\), and
the derivative \(2z\) is nonzero at each. They are both
retained even if neither is \(K\)-rational; over \(K\)
they can form a closed point of degree two.
If \(\deg h=7\), then \(H(s)=a_7s+\cdots\) with
\(a_7\ne0\). There is one infinity point \(s=z=0\),
which is \(K\)-rational, and the \(s\)-derivative of
\(z^2-H(s)\) there is \(-a_7\ne0\). All other points
of the infinity chart are already covered by the affine
smoothness argument. Thus this is the complete smooth
projective geometrically integral hyperelliptic curve \(C\),
not the ordinary singular plane closure of its affine equation.

Over \(\overline K\), the degree-two \(u\)-map has eight
simple ramification points: the seven finite roots and
infinity in degree seven, or the eight finite roots in
degree eight. Riemann–Hurwitz in characteristic zero gives
\(2g(C)-2=-4+8=4\), so \(g(C)=3\). This also follows,
independently of the branch count, from the actual
isomorphism in the next section.

## 5. From rational identities to an actual global isomorphism

The nonzero denominators and (7) define rational maps
between the integral affine models. They also define
rational maps between their smooth projective models,
since these have the same function fields. The maps
are dominant. Indeed, were the image under \((U,V)\)
a closed point, every defined rational function of its
coordinates would be algebraic over \(K\); the identity
\(T(U,V)=t\) would contradict the transcendence of \(t\).
The analogous conclusion in the other direction follows
from \(U(T,B)=u\), where \(u\) is nonconstant on \(C\).
Equivalently, these substitutions induce injective maps
of the two function fields.

The four identities (8), on the field generators, prove
that these field maps are inverse \(K\)-isomorphisms.
Thus they identify all of \(F\) with \(F_C\), not an
unspecified common subfield. In particular the identified
element \(t\) is precisely the supplied \(T(u,v)\).

For smooth projective integral curves over \(K\), a
function-field isomorphism extends uniquely to an
isomorphism of curves. To see the point relevant here,
at a point of the normal source the local ring is a
discrete valuation ring. Properness of the target
extends a rational map across that point; separatedness
makes the extension unique. Doing this at all missing
points extends both maps. Their composites agree with
the identity on a dense open, and hence everywhere.
This is the curve/function-field equivalence recorded
precisely in Stacks 53.2.2 and 53.2.6.

We obtain an actual \(K\)-isomorphism
\[
             \psi_0:Y_0\xrightarrow{\ \sim\ }C_0,
 \qquad T_0\circ\psi_0=t.                                \tag{10}
\]
Here \(T_0\) denotes the morphism to \(\mathbb P^1_K\)
defined by the nonconstant rational function in (6).
Every zero of a displayed denominator is included by
this extension. If desired, its value at a point can
be expressed locally by multiplying homogeneous
coordinates by a power of a uniformizer so that their
minimum valuation is zero. At least one coordinate
then has a nonzero residue. The resulting point does
not depend on that common scaling or on the chosen
formula. The global extension proves existence and
uniqueness even when the original affine formulas
all display a pole.

Equation (10) is an equality of morphisms, since it
holds in the function field on a dense open. Therefore
for every extension \(k/K\) and every \(\eta\in\mathbb P^1(k)\)
it induces an isomorphism of whole fibres
\[
        (Y_0\times_K k)_{t=\eta}\ \simeq\
                         (C_0\times_K k)_{T_0=\eta}.
                                                                    \tag{11}
\]
This includes branch fibres as schemes and all of their
points. No new exceptional list is created by map
denominators. For arbitrary \(K\)-points of \(C_0\),
the parameter need not be rational; the rational-parameter
restriction in the later application is retained.

Conjugating every coefficient, rational map and identity
under the nontrivial automorphism of \(K/\mathbb Q\)
gives
\[
             \psi_1:Y_1\xrightarrow{\ \sim\ }C_1,
 \qquad T_1\circ\psi_1=t.                                \tag{12}
\]
C271 identifies \(R_1\) with this coefficient conjugate
of \(R_0\) in the fixed Vandermonde orientation, so these
are the same paired actual covers. This is not an
identification made from their abstract isomorphism
classes or a passport. The bare new equations may
have additional symmetries; no descent assertion for
their underlying abstract curves is inferred from them.

## 6. The verified output determines the canonical alternative

No nonhyperellipticity prediction is needed to start discovery.
For clarity, the nature of a successful output can also be
identified directly, without trusting a CAS type flag.
By (10), the target has genus three; the space of its regular
differentials consequently has dimension three.

In the quartic branch take the rational differentials
\[
 \omega=\frac{du}{q_v},\qquad u\omega,\qquad v\omega.
                                                                    \tag{13}
\]
The polynomial \(q_v\) is not zero in the function field.
An irreducible geometrically integral quartic cannot depend
only on \(u\), and in characteristic zero differentiating
in \(v\) lowers degree. On an affine patch where \(q_v=0\),
use \(\omega=-dv/q_u\); smoothness ensures the other
partial is a unit when needed.

Regularity at infinity is explicit. On the \(X=1\) chart
put \(a=Y/X,\ b=Z/X\), \(p(a,b)=Q(1,a,b)\), and
\(\eta=db/p_a=-da/p_b\). Using \(u=1/b,\ v=a/b\)
and homogeneity of degree four gives
\[
                (\omega,u\omega,v\omega)=(-b,-1,-a)\eta.
                                                                    \tag{14}
\]
On the \(Y=1\) chart put \(a=X/Y,\ b=Z/Y\) and
\(p(a,b)=Q(a,1,b)\). With the same local convention
for \(\eta\), the result is
\[
                (\omega,u\omega,v\omega)=(b,a,1)\eta.     \tag{15}
\]
For instance the relation \(p_a\,da+p_b\,db=0\) and
Euler's formula give these changes of coordinates.
Each \(\eta\) is a regular local generator of the
differentials, choosing its other expression when
one partial vanishes. Thus all three forms are
globally regular, and they have no common zero.

They are linearly independent over \(K\): a linear
relation would say \(a+bu+cv=0\) in the field and
put the integral quartic in a line. Since the
differential space has dimension three, they are
a basis. Their canonical map is
\([1:u:v]=[Z:X:Y]\), just the given plane embedding
up to a projective permutation. Hence the certified
quartic is a canonical model, not merely a plane
curve of the right arithmetic genus.

In the hyperelliptic branch, the analogous basis is
\[
          \frac{du}{v},\quad\frac{u\,du}{v},\quad
                                      \frac{u^2\,du}{v}. \tag{16}
\]
At a finite branch point use \(du/v=2\,dv/h'(u)\),
which is regular by (5). In the infinity coordinates
(9) these are
\[
                 -s^2\,ds/z,\quad -s\,ds/z,\quad -ds/z.
\]
If the degree is eight, \(z\ne0\) at both infinity
points. If the degree is seven, use
\(ds/z=2\,dz/H'(s)\), since \(H'(0)=a_7\ne0\).
All three are regular and independent, so again form
the full genus-three canonical basis. Their canonical
map is \([1:u:u^2]\), which factors through the
degree-two \(u\)-map onto a conic. It is not a plane
quartic embedding. This directly determines the
hyperelliptic outcome if that certificate is produced.

These calculations provide the required dichotomy
for an accepted output. They do not assert which
output the discovery will find, and they do not
convert a failed search for one type into a proof
of the other type.

## 7. Every rational fibre and the unchanged arithmetic descent

Give \(C_i\) the morphism \(T_i:C_i\to\mathbb P^1_K\)
from (10) or (12). Its degree is fifteen, its exact
constant field is \(K\), and it is geometrically
integral. The branch partitions remain
\(5^3,3^5,1\,7^2\) at \(0,1,\infty\), with no other
branch values. The unique unramified point over
infinity remains \(K\)-rational. All these assertions
are transported by the actual isomorphism; they
are not inferred from a new equation's appearance.

For every rational \(\eta\ne0,1\), including every
reducible original septic, C271 and (11) give
\[
 \{w_0\in K:R_i(\eta,w_0)=0\}
       \ \longleftrightarrow\ Y_{i,\eta}(K)
       \ \longleftrightarrow\ \{P\in C_i(K):T_i(P)=\eta\}.
                                                                    \tag{17}
\]
These are bijections of complete fibres. C270's
collision gcd has only the rational roots zero and
one, so the first bijection has no nonbranch rational
exceptions. This does not say that the old plane
model has no geometric collisions at nonrational
parameters; the construction never assumes that.
Likewise a rational-map denominator in (6) may
vanish at a point of (17). The second bijection
still uses the globally extended isomorphism.

For such an \(\eta\), let \(N_\eta\) be the actual
splitting field of
\[
 \Phi(T)-\eta,\qquad \Phi(T)=15T^7-35T^6+21T^5,
\]
and \(D_\eta\) its faithful action on those seven
original roots. C271's nonzero specialized
Vandermonde gives \(K\subset N_\eta\), and the
actual \(G_K\)-image is \(D_\eta^0=D_\eta\cap A_7\).
Thus
\[
 \{P\in C_i(K):T_i(P)=\eta\}\ne\varnothing
 \ \Longleftrightarrow\
 D_\eta^0\subseteq aM_i a^{-1}
                  \text{ for some }a\in A_7.             \tag{18}
\]
The chosen root ordering, constant embedding and
class labels are those of C271. An abstractly
isomorphic subgroup on unrelated roots is not enough.

The existing degree-eight maps from \(X_K\) to
\(Y_i\) compose with \(\psi_i\) to maps to \(C_i\).
The actual compositum remains
\[
                 L^{M_0}L^{M_1}=L^{H_0},
 \qquad H_0=\operatorname{AGL}(1,7)\cap A_7.
\]
Accordingly \(X_K\) is the normalization of the
degree-120 joint-image component in
\(C_0\times_{\mathbb P^1_K}C_1\). It is not the
normalization of the entire degree-225 product,
whose other geometric component has degree 105.

For every rational nonbranch \(\eta\), identify
the two geometric fibres with the complete classes
\(\mathcal C_0,\mathcal C_1\) via these isomorphisms.
The full rational descent condition stays literal:
choose any ACTUAL odd \(d\in D_\eta\). The rational
points \(X_\eta(\mathbb Q)\) correspond precisely
to pairs \((P_0,P_1)\) in the complete 120-point
incidence orbit which are fixed by \(D_\eta^0\)
and satisfy
\[
                  (dP_1d^{-1},dP_0d^{-1})=(P_0,P_1).     \tag{19}
\]
The group \(D_\eta\) contains odd elements because
its restriction onto \(\operatorname{Gal}(K/\mathbb Q)\)
is onto. On the \(D_\eta^0\)-fixed pairs the swap
is independent of the odd lift, and its square
acts by \(d^2\in D_\eta^0\), hence trivially.
These statements are not asserted on all 225
geometric pairs. The structural multiplier
\(j\mapsto3j\) is not automatically the chosen
actual specialization element. Two marginal
points on the smaller models need not by themselves
descend to a point on \(X\).

The two covers \(C_i\) are coefficient conjugate,
and remain nonisomorphic over the geometric
fixed \(t\)-line and non-descending as these
covers from \(\mathbb Q\), exactly as in C271.
This does not prohibit a \(\mathbb Q\)-model of
an underlying abstract curve. In particular a
surprisingly symmetric small equation would not
override the required \(t\)-map and descent data.

## 8. The entire signed, equipped and six-field application

For every signed integer triple with
\[
 xyz\ne0,\qquad \gcd(|x|,|y|,|z|)=1,\qquad x^5+y^3=z^7,
 \qquad \eta=x^5/z^7,
\]
one has \(\eta\ne0,1\). The full C271 dichotomy
gives \(D_\eta=S_7\) or a full conjugate of
\(\operatorname{AGL}(1,7)\). Hence all of the
following are equivalent:
\[
 \begin{gathered}
 \exists P\in C_0(K):T_0(P)=\eta;\qquad
 \exists P\in C_1(K):T_1(P)=\eta;\\
 R_0(\eta,W)\text{ has a root in }K;\qquad
 R_1(\eta,W)\text{ has a root in }K;\\
 Y_{0,\eta}(K)\ne\varnothing;\quad
 Y_{1,\eta}(K)\ne\varnothing;\quad X_\eta(\mathbb Q)\ne\varnothing;\\
 D_\eta\text{ is the full affine root group};\quad
 D_\eta\text{ is solvable};\\
 \exists b\in\{1,\ldots,6\},\ n\in\mathbb Z^6:
                                     S_b(x,y,z,n).
 \end{gathered}                                                   \tag{20}
\]
When they hold, each smaller complete fibre has
exactly one \(K\)-rational point, \(X_\eta\) has
exactly one rational point, and \(b\) is unique.
The smaller pair then has the required incidence
and descent. The point count is a count of root
structures, not of equipped generators or
unequipped integer coordinate tuples.

Here the full system is retained explicitly.
For each \(b=1,\ldots,6\), choose ANY
\(\theta_b\) in a fixed algebraic closure with
\(\theta_b^7=3\cdot5^b\), and set
\[
 F_b=\mathbb Q(\theta_b),\qquad
 m_i=\lfloor bi/7\rfloor,\quad
 w_i=\theta_b^i/5^{m_i}\quad(0\le i\le6).
\]
For any integer \(z\) and arbitrary signed
integer coordinates \(n=(n_1,\ldots,n_6)\),
including zero coordinates, put
\[
 \gamma=5z+\sum_{i=1}^6n_iw_i,\qquad a_0=5z,\quad a_i=n_i\ (i>0).
\]
Its full multiplication matrix \(Q_b(z,n)\)
has rows \(k\) and columns \(j\) in \(\{0,\ldots,6\}\):
\[
 (Q_b)_{k,j}=a_i3^q5^{\,bq+m_k-m_i-m_j},\quad
 i=(k-j)\bmod7\in\{0,\ldots,6\},\quad q=(i+j-k)/7.          \tag{21}
\]
Writing
\(\det(VI-Q_b)=V^7+c_1V^6+\cdots+c_7\),
the full \(S_b\) is
\[
 \begin{gathered}
 c_1=-35z,\quad c_2=315z^2,\quad c_3=c_4=c_5=c_6=0,\\
 \det Q_b=15^6x^5,\qquad
                       \det(15zI-Q_b)=15^6y^3,           \tag{22}
 \end{gathered}
\]
on the signed primitive nonzero \(xyz\) domain.
There is no Fermat premise in this system.
Both signed norms constrain the SAME element.
Equivalently, the first six coefficient equations
can be replaced by the six full traces with
right sides
\[
 (35z,595z^2,9800z^3,155575z^4,
                       2358125z^5,33528250z^6).
                                                                    \tag{23}
\]
The consequence
\(n_1n_6+n_2n_5+n_3n_4=2z^2\)
does not replace any higher coefficient or either
norm.

In the reverse direction FIRST form the actual
characteristic polynomial forced by (22):
\[
 P_{x,z}(V)=V^7-35zV^6+315z^2V^5-15^6x^5.
\]
Its evaluation, which requires no generation
or minimal-polynomial premise, gives
\[
 15^6y^3=\det(15zI-Q_b)=P_{x,z}(15z)=15^6(z^7-x^5).
\]
Thus the two norms first recover Fermat.
If \(\gamma\) were scalar its first trace would
make it \(5z\), with second trace \(175z^2\),
contradicting \(595z^2\) since \(z\ne0\).
The prime degree seven of \(F_b\) now proves
\(\mathbb Q(\gamma)=F_b\).
With \(\alpha=\gamma/(15z)\), the exact identity
\[
 P_{x,z}(V)=\frac{(15z)^7}{15}
          \left(\Phi(V/(15z))-x^5/z^7\right)              \tag{24}
\]
shows that \(\alpha\) is a generating root of
the original septic.

C240 identifies the actual normal closure of
this field as \(N_b=\mathbb Q(\zeta_7,\theta_b)\)
of degree 42. The bijection from a radical
conjugate to the corresponding \(\alpha\)-conjugate
identifies its full affine root action with the
ORIGINAL seven-root action. Only after these
reverse steps are the fibre criteria in (20)
applied.

Conversely, every equipped original root-field
isomorphism in the affine case, for the unique
\(b\) and ANY chosen radical presentation, gives
\(\gamma=15z\alpha\), integral by its monic
polynomial \(P_{x,z}\), with trace \(35z\).
Its unique integral trace-slice coordinates
satisfy every equation in (22). Thus the exact
equipped bijection is still
\[
              \alpha=\frac{5z+\sum n_iw_i}{15z},
                       \qquad\gamma=15z\alpha.           \tag{25}
\]
Every original embedding is included by transport
to its conjugate radical field; no original root
is equated to \(\theta_b\). For arbitrary signed
primitive nonzero \(x,y,z\), existence of some
\(b,n\) satisfying (22) is therefore equivalent
to Fermat together with either smaller-fibre
condition in (20). It is not a converse from
an arbitrary curve point without Fermat.

For \(b\le5\), \(\Lambda_b=\sum\mathbb Zw_i\)
is the maximal order. For \(b=6\) it is a proper
index-seven suborder. The maximal basis is
\(w_0,\ldots,w_5,\kappa\), where
\[
       \kappa=(5w_0+4w_1+2w_2+w_3+4w_4+2w_5+w_6)/7.
\]
If the maximal coordinates are
\(\gamma=\sum_{i=0}^5q_iw_i+q_6\kappa\),
the trace equation is \(7q_0+5q_6=35z\).
It forces \(q_6=7n_6\), and the exact conversions
in BOTH directions are
\[
 \begin{split}
 q_0&=5z-5n_6,\qquad q_6=7n_6,\\
 (q_1,q_2,q_3,q_4,q_5)
  &=(n_1-4n_6,n_2-2n_6,n_3-n_6,n_4-4n_6,n_5-2n_6).
 \end{split}                                                   \tag{26}
\]
The inverse divides \(q_6\) by seven and reverses
the five additions. Every signed or zero coordinate
is allowed. This trace condition removes the
extra coset; maximality of \(\Lambda_6\) is never
assumed.

All inherited integer and local facts stay in
force after the reverse has recovered Fermat:
\[
                      30\mid z,\qquad \gcd(xy,105)=1.
\]
At three, \(3\nmid n_6\) and
\(3\mid n_1,\ldots,n_5\). At five,
\(5\nmid n_{i_b}\) and five divides every other
coordinate, with
\((i_1,\ldots,i_6)=(6,3,2,5,4,1)\).
Given \(30\mid z\), each respective pattern is
equivalent to \(v_p(\gamma)=6/7\) in the unique
degree-seven totally ramified completion, with
\(v_p(p)=1\). These are exact necessary patterns,
not a complete list of all higher congruences.

The unconditional six-field discriminants and
power-basis indices remain
\[
 \begin{array}{c|c|c}
 b&\operatorname{Disc}(\mathcal O_b)&[\mathcal O_b:\mathbb Z[\theta_b]]\\ \hline
 1,\ldots,5&-3^6\,5^6\,7^7&5^{3(b-1)}\\
 6&-3^6\,5^6\,7^5&7\,5^{15}.
 \end{array}
\]
The former local-seven algebra is a degree-seven
field with \(e=7,f=1\); the latter is
\(\mathbb Q_7\times\mathbb Q_7(\xi_7)\).
All pairwise field distinctions and hence the
unique \(b\) remain. In a realized affine case
the intrinsic order-seven translation group
\(U\) has \(N^U=\mathbb Q(\zeta_7)\), as actual
subfields, with conjugation equal to the
cyclotomic character for every automorphism.
At each \(p=3,5\), ANY local embedding and ANY
original root give root field
\(\mathbb Q_p(\beta_p)\), \(\beta_p^7=p\),
with degree seven, \(e=7,f=1\); the actual
splitting field is
\(\mathbb Q_p(\beta_p,\iota(\zeta_7))\),
of degree 42, \(e=7,f=6\), with full decomposition
group and inertia \(U\). The unique sextic
completion is unramified. Both global fields
have a unique prime there; \(\beta_p\) need not
be global. The original \(N\) is unramified
outside \(3,5,7\), and its quotient outside seven.

BOTH ORIGINAL local-seven branches remain,
with their separate zero case.

* If \(7\nmid z\), all original coordinates
  are seven-adic units. Choose
  \(t_0\in\{2,\ldots,6\}\) congruent to
  \(\eta=x^5/z^7\) modulo seven, and put
  \(h_0=\Phi(t_0)-\eta\).
* If \(7\mid z\), put \(r=v_7(z)\ge1\),
  \(u_0=7^{7r}\eta\), and
  \[
  P_7(V)=15V^7-35\,7^rV^6+21\,7^{2r}V^5-u_0.
  \]
  Choose \(t_0\in\{1,\ldots,6\}\) congruent
  to \(u_0\) modulo seven, and put
  \(h_0=P_7(t_0)\).

In either branch nonzero \(h_0\) of valuation
one gives maximal discriminant exponent seven
and \(b\le5\). Nonzero \(h_0\) of valuation at
least two, or SEPARATELY \(h_0=0\), gives
exponent five and \(b=6\). Zero is not assigned
a finite valuation. This original local test
is unrelated to a rational-map denominator
or the branch values \(0,1,\infty\).

For every positive primitive
\(A^3+B^5=C^7\), substitute \(x=B,y=A,z=C\);
then \(\eta=B^5/C^7\in(0,1)\).
The whole chain (20), every equipped embedding,
the unique \(b\), all equations and BOTH signed
norms, both trace conversions and both original
local-seven branches hold at ALL heights.
Generator coordinates remain arbitrary signed
integers even in this positive specialization.

## 9. Evidence boundary

This proof establishes that the complete exact
FP239 certificate would give the actual paired
smooth projective models with the original
parameter map and every stated fibre and
arithmetic application. It does not assume
that discovery has succeeded or that either
particular model type has occurred.

Sage Riemann–Roch or maximal-order calculations
may be useful for discovery; the final proof
depends on the complete exact model, map,
denominator and smoothness identities, rather
than reproducing those internal algorithms.
A finite-field pilot does not prove the
characteristic-zero model or good reduction.

The new finite result and this universal E1
interpretation remain separate. Neither gives
a point census, Jacobian rank, effective height
bound, field occurrence, Fermat realization,
affine/signature exclusion, new E3/formal/E4/E5
promotion or Beal verdict.
