# T241 — exact identification of the paired infinity base points

This is the working E1 implication from the **entire finite premise FP241**
specified below. FP241 is prospective in this source-stage proof: no target
coordinate, jet, leading order, successful precision, or finite verification
is assumed. The accepted C270–C275 premises are separate and unchanged.
The conclusion, when FP241 is supplied for both models, identifies its two
coordinate vectors with the actual points $W_0,W_1$ of C275, including all
map poles. The proof uses no target arithmetic.

## 1. Falsifiers and symbolic controls before the proof

The proposed interpretation fails if a source polynomial or map belongs to
the wrong model, the variables are reversed, the sign of $\delta$ is changed
without transporting all coefficients, a higher $t$ term is omitted, or the
whole specialization at $v=0$ is not affine linear with nonzero slope.
A zero denominator in the actual function field is invalid. A denominator
which merely vanishes at the selected point is permitted and must be handled.

A residual calculation without the correct initial root and a unit
derivative does not certify a jet. A leading term must be known in **all
three** homogeneous coordinates. Missing the loss of precision caused by
$t=v^{-1}$, replacing the strict error inequality by a weak one, or interpreting
a zero truncation as a zero function invalidates the conclusion. Membership
in a quartic alone does not identify its point with the selected infinity
place. Failure of a proposed finite certificate does not contradict C275's
previously established existence and uniqueness of that place.

The following cheap controls are symbolic and independent of the selected
target coefficients.

1. For $F=w-(1+v+v^2)$ the unique root is exactly $1+v+v^2$; padding its
   coefficient list with zeros changes no precision meaning.
2. For $F=w^2-(1+v)$ and initial value $1$, direct coefficient comparison gives
   $w=1+v/2-v^2/8+v^3/16-5v^4/128+O(v^5)$. The initial derivative is $2$,
   so the other initial root $-1$ is a different branch, not another lift of
   the specified one. For $F=w^2-v$ at $(0,0)$ the derivative is zero and
   no root in $K[[v]]$ exists: the order of a nonzero square is even. This
   shows why a nonsimple residual root cannot use this proof.
3. For $F=w-(\delta+v)$ coefficient conjugation sends the exact root to
   $-\delta+v$. It must also conjugate every map and defining equation.
4. The vector $(t^4,t^3,1)$ has, at $t=v^{-1}$, common order $-4$ and
   leading vector $(1,0,0)$. Its identity $X^3Z-Y^4=0$ is an algebra control;
   no smoothness claim about this auxiliary equation is used. Both zero
   entries are meaningful projective coordinates.
5. With $F=w-1-v^2-v^3$, the expression $t^2(w-1)-1$ is $v$: its initial
   cancellation must be carried through before reporting an order.
6. The essential negative precision control is $F=w-1-v^5$, $N=4$ and
   $(t^5(w-1),1,1)$. The valid jet $w_N=1$ would suggest $(0,1,1)$, whereas
   the actual vector is $(1,1,1)$. Here the first error bound is $N-5=-1$,
   and the apparent common order $0$ is not strictly smaller. Extraction
   must fail. With $N=5$ its error bound is $0$; equality still does not
   suffice. This also falsifies a non-strict version of the acceptance test.

These calculations test the meanings of the proposed certificates. They do
not evaluate an actual $w_{i,0}$, jet, map, or point in this task.

## 2. Complete premises, notation and FP241

Use the six complete current claim payloads C270, C271, C272, C273, C274 and
C275 in this package's `accepted-inputs.json`, **including their entire
statement fields**, and every inherited file in `input-pins.json`. In
particular

\[
 K=\mathbb Q(\delta),\qquad \delta^2=-7,
 \qquad \delta=\prod_{j<k}(\zeta^j-\zeta^k)/343
\]

has the literal C271 orientation. For each $i=0,1$, the whole C270 polynomial
$R_i(t,w)$ is monic irreducible of degree fifteen in $w$ over $K(t)$ and
defines the actual field $E_i=K(t,w)$ of C271. Write $Y_i$ for its smooth
projective curve. The whole C272 data give the actual smooth canonical
quartic $C_i:Q_i(X,Y,Z)=0$ and the forward pair

\[
 U_i=A_i/B_i,\qquad V_i=C_i^{\rm num}/D_i.                 \tag{1}
\]

Here $C_i^{\rm num}$ denotes a numerator polynomial, never the curve. Below,
for one fixed model, abbreviate these four polynomials to $A,B,C,D$.
They are the full nonempty source polynomials in the protocol's order
$(t,w)$. C273 establishes nonzero denominators in $E_i$ and the actual
projective isomorphism

\[
 \psi_i:Y_i\longrightarrow C_i,\qquad T_i\circ\psi_i=\pi_i,\quad
 \pi_i=t.                                                   \tag{2}
\]

This is an equality of morphisms to $\mathbb P^1_K$, including every pole.
C274/C275 give exactly one geometric unramified point over infinity on each
curve; it has residue field $K$ and is denoted $W_i$. Its separate accepted
class representatives are $11$ and $14$. No arbitrary odd switch is used to
identify those two representative indices.

**FP241** means the entire successful **full**, two-model certificate under
`protocol.md`, not a model-zero pilot or a list of coordinates alone. It
contains and verifies all of the following, with exact rational/K arithmetic:

- complete source binding and the whole transformed polynomials
  $F_i(v,w)=v^6R_i(v^{-1},w)$; the source degrees and the entire specialization
  $F_i(0,w)=b_i+a_iw$, with $a_i\ne0$;
- the initial value $c_i=-b_i/a_i$, every coefficient of a length-$N$ jet,
  its complete length-$N$ residual, and all full-source $t$ degrees;
- all three conservative product-degree bounds, every trial in the fixed
  precision ladder through the first certified one, all three shifted
  homogeneous jets, and the strict common-order tests;
- the complete leading and normalized projective vectors, the exact value
  of the whole quartic there, and the literal paired coefficient conjugation
  of sources, jets, products and points.

The finite interpretation of those entries is proved below. Strict scalar
types, canonical encodings, independent whole-object reconstruction and the
whole pilot projection are part of the selected finite checking contract;
they do not replace any of these mathematical identities. In particular a
finite ladder exhausted without a certificate is an incomplete attempt,
not proof of nonexistence of $W_i$.

## 3. The simple formal branch is the actual infinity place

Fix either model and suppress $i$. The complete polynomial checks in FP241
give $F\in K[v,w]$ and

\[
 F(0,w)=a(w-c),\qquad a\ne0,\qquad c=-b/a.                \tag{3}
\]

There is a unique series $\omega(v)\in K[[v]]$ with constant term $c$ and
$F(v,\omega)=0$. Indeed, suppose its coefficients below degree $r$ have
already been chosen. Changing the coefficient of $v^r$ by $q$ changes the
coefficient of $v^r$ in $F(v,\omega)$ by exactly $aq$. Terms of higher degree
cannot affect that equation. Since $a$ is invertible in $K$, there is exactly
one choice at every $r\ge1$. This constructs and proves uniqueness of the
entire formal series without an analytic convergence assertion.

This formal root belongs to the **actual field presentation**. The polynomial
$R$ is irreducible in $K[t,w]$ because it is monic and irreducible in $K(t)[w]$.
After inverting $v$ and substituting $t=v^{-1}$, $F$ differs from it by a unit.
Thus any factorization of $F$ in $K[v,w]$ would have a factor which is a power
of $v$ up to a constant. Equation (3) excludes a $v$ factor. Hence $F$ is
irreducible in $K[v,w]$ and has the same function field $E$.
Equivalently, over $K(v)$ it is a nonzero scalar multiple of the irreducible
degree-fifteen polynomial, so substitution $w\mapsto\omega(v)$ induces an
injective field map

\[
 E\hookrightarrow K((v)),\qquad t\mapsto v^{-1}.          \tag{4}
\]

Consider the local ring of $F=0$ at the $K$-point $(0,c)$:

\[
 B=\bigl(K[v,w]/(F)\bigr)_{(v,w-c)}.
\]

It is a one-dimensional Noetherian local domain. Since
$F=a(w-c)+vG(v,w)$, its maximal ideal is generated by $v$. Therefore it is
regular, hence a discrete valuation ring, and its residue field is exactly
$K$. These are the equivalent curve-local conditions in Stacks Lemma
33.43.8; the base field here has characteristic zero. In particular $v$ is
an actual uniformizer, not merely a series of positive order in a larger
completion. Its completion is $K[[v]]$: explicitly, in
$K[[v,w-c]]$ the polynomial difference identity gives

\[
 F(v,w)=(w-\omega(v))H(v,w),\qquad H(0,c)=a,
\]

so $H$ is a unit and the completed local quotient is obtained by setting
$w=\omega(v)$. The same identity shows directly that the formal construction
has selected only this simple branch.

As $B$ is integrally closed in $E$, normalization introduces no additional
point above this local ring. On the actual smooth projective model $Y$ it
is the local ring of its corresponding point: the curve/function-field
correspondence and extension across a regular curve point are Stacks
53.2.1–2 and 53.2.6. The ramification index above infinity is
$\operatorname{ord}_B(t^{-1})=\operatorname{ord}_B(v)=1$, and the residue
degree is $[K:K]=1$. Thus the constructed point is exactly the C275 $W_i$
by uniqueness. This proves place identification before evaluating a new
canonical coordinate. It does not replace the other two infinity places or
the other boundary fibres by this affine chart.

## 4. A finite residual certifies every required coefficient

Let $N\ge1$ and let $w_N\in K[v]$ have degree less than $N$, constant term
$c$, and residual $F(v,w_N)\equiv0\pmod{v^N}$. The polynomial difference
identity yields

\[
 F(v,w_N)-F(v,\omega)=(w_N-\omega)J(v),\qquad J(0)=a\ne0.
\]

Here $J\in K[[v]]$ is a unit. Consequently

\[
 F(v,w_N)\equiv0\pmod{v^N}
 \quad\Longleftrightarrow\quad
 w_N\equiv\omega\pmod{v^N},                              \tag{5}
\]

provided the prescribed constant term is retained. The implication from
right to left also follows by direct polynomial substitution. Thus the
checker can certify a proposed jet by full residual substitution; it need
not share the producer's Newton or coefficient-lifting algorithm.

In (5) the derivative is a unit in the **$v$-adic** formal ring because its
constant term is $a\ne0$. No integrality of a rational coefficient at a
number-theoretic prime is required. Padding all known coefficients through
$N-1$ with their exact zeros is legitimate. The proof covers every $N$ used
by the protocol, including the low-precision unsuccessful trials.

## 5. Degree loss and the protocol's shifted products

For a nonzero polynomial $P(t,w)$ put $e=\deg_tP$ and

\[
 \widehat P(v,w)=v^eP(v^{-1},w)\in K[v,w].
\]

Because both $\omega$ and $w_N$ are regular in $v$, the difference of any
two corresponding powers of them is divisible by $v^N$. Applying this to
every monomial proves

\[
 \widehat P(v,\omega)-\widehat P(v,w_N)\in v^NK[[v]],
 \quad
 P(v^{-1},\omega)-P(v^{-1},w_N)\in v^{N-e}K[[v]].          \tag{6}
\]

Cancellation can improve this lower bound but cannot worsen it. No
assumption that $\omega(0)$ is a unit or that a map numerator has nonzero
residue was used.

Let $e_A,e_B,e_C,e_D$ be the exact $t$ degrees of the complete source
polynomials and set

\[
 d_X=e_A+e_D,\qquad d_Y=e_C+e_B,\qquad d_Z=e_B+e_D.        \tag{7}
\]

The true homogeneous coordinate functions on (4) are

\[
 h_X=(AD)(v^{-1},\omega),\quad
 h_Y=(CB)(v^{-1},\omega),\quad
 h_Z=(BD)(v^{-1},\omega).                                \tag{8}
\]

All three $v^{d_j}h_j$ are regular. If each $\widehat P(v,w_N)$ is computed
modulo $v^N$, multiplication of those regular series preserves precision
$N$. Hence the protocol's length-$N$ product list $q_j(v)$ satisfies exactly

\[
 h_j-v^{-d_j}q_j(v)\in v^{H_j}K[[v]],
 \qquad H_j=N-d_j,\qquad j=X,Y,Z.                         \tag{9}
\]

This proves the protocol's shifts $-d_j$ and error bounds without expanding
the full sparse products. The chosen $d_j$ are conservative sums even if
some product coefficients cancel. In particular they are not recomputed
from a truncated product with accidentally missing high terms.

Let $m$ be the least exponent carrying a nonzero coefficient among all
three recorded shifted lists. If none exists, no leading vector is
certified. Suppose instead that

\[
                     m<H_X,\qquad m<H_Y,\qquad m<H_Z.    \tag{10}
\]

Below $-d_j$ the true coordinate is identically zero by regularity of
$v^{d_j}h_j$. Between $-d_j$ and $H_j-1$ every coefficient is known exactly
by (9). Thus every true coordinate has zero coefficients below $m$, and
its coefficient at $m$ is exactly the recorded $\lambda_j$. If $m<-d_j$
that coefficient is zero. Otherwise it occurs at the legitimate index
$m+d_j$ in the recorded list. At least one $\lambda_j$ is nonzero. It follows
that $m$ is the true common least order and

\[
 [\lambda_X:\lambda_Y:\lambda_Z]
      =\left.(v^{-m}h_X:v^{-m}h_Y:v^{-m}h_Z)\right|_{v=0}. \tag{11}
\]

This covers negative $m$, zero coordinates, initial cancellation, and lists
that are zero to their entire recorded precision. For such a zero list (10)
still proves its coefficient at $m$ is zero; it does not declare the whole
function zero. Equality $m=H_j$ would leave the leading coefficient of that
coordinate unknown, which is why the inequalities are strict.

The denominator product $BD$ is nonzero in $E$ by C273, and remains nonzero
under the injection (4). Therefore the true triple is not identically zero
and has a finite common order. Arbitrarily long jets would eventually
determine it, but this fact does not assert success within the selected
finite ladder. FP241 specifically requires the first successful trial in
$N=d+16,d+32,d+64,d+128,d+256$, $d=\max d_j$, and verifies every preceding
trial. Disagreement or exhaustion does not permit a guessed leading vector.

## 6. The certified vector is the actual canonical point

In the function field the vector $(AD,CB,BD)$ represents
$[A/B:C/D:1]$, since both denominators are nonzero there. Its specialization
must use the projective extension in (2), rather than separately evaluating
those affine fractions at their zeros.

Equation (10) implies that all $v^{-m}h_j$ lie in $K[[v]]$ and at least one is
a unit. They therefore define a morphism from $\operatorname{Spec}K[[v]]$
to $\mathbb P^2_K$. The C273 defining identity implies
$Q_i(h_X,h_Y,h_Z)=0$ in $K((v))$; homogeneity then gives the same identity for
the scaled regular triple. This formal morphism lies on $C_i$. At the
generic point it is exactly the accepted rational map $\psi_i$. The unique
projective extension across the point, or equivalently equality of maps to
the separated target on the dense generic point, identifies its closed
value with $\psi_i(W_i)$. Thus (11) is that actual point.

The protocol divides all entries of $\lambda$ by its first nonzero entry.
This changes no projective point and retains every zero entry. Its resulting
`point` is a nonzero homogeneous $K$-vector. The separately required exact
test of the **whole** $Q_i$ provides a finite consistency check of these
coordinates; the point identification itself uses the branch, precision and
map argument above, not membership alone.

The parameter of the point is infinity and its ramification index remains
one, because $T_i\circ\psi_i=t$ as a morphism on all of $Y_i$. No evaluation
of an inverse rational expression at a possible $0/0$ is required. This
also explains why a forward denominator zero, or a point with last
homogeneous coordinate zero, creates no excluded case. The output is the
specified place, rather than an arbitrary point on the quartic at a map pole.

## 7. Literal conjugation and all field extensions

Let $\tau$ be the nontrivial automorphism of $K/\mathbb Q$. The inherited
source data and full FP241 checks give
$R_1=\tau R_0$, $Q_1=\tau Q_0$ and coefficient conjugation of the complete
forward maps, with $t,v$ fixed. Thus $F_1=\tau F_0$ and $c_1=\tau c_0$.
Uniqueness in Section 3 gives the identity of **entire formal series**

\[
                  \omega_1(v)=\tau\bigl(\omega_0(v)\bigr). \tag{12}
\]

It follows for every finite precision that the jets, all shifted product
lists, all zero/nonzero decisions and all error bounds are conjugate.
An automorphism preserves the support of a nonzero polynomial, so the
source degrees agree. The first successful precision and common order
agree, the first nonzero normalization position agrees, and

\[
       \lambda_1=\tau\lambda_0,\qquad
       \mathrm{point}_1=\tau\mathrm{point}_0.              \tag{13}
\]

This is the semilinear relation between the actual conjugate covers in
C273. Uniqueness of their unramified infinity places makes it the relation
between $W_0$ and $W_1$. It is not a claim that the two separately recorded
representatives are connected by an arbitrarily chosen odd switch, nor that
either point or cover descends to $\mathbb Q$.

For every field extension $k/K$, coefficient inclusion sends the formal
identity and all finite witnesses into $k[[v]]$. The initial derivative
stays nonzero, so the simple branch remains unique, with residue $k$ and
uniformizer $v$. Nonzero leading coordinates stay nonzero under a field
embedding, and zero entries stay zero. Consequently the same projective
vector represents the base-changed $W_i$, with $e=f=1$ over $k$. The same
statement holds for any embedding $K\hookrightarrow k$ when all coefficients
are transported through that embedding; an embedding which changes the
orientation transports the model and maps too.

More generally, the inherited C273 isomorphisms still give, for every
$k/K$ and every $\eta\in\mathbb P^1(k)$, the whole fibre isomorphism

\[
 (Y_i\times_Kk)_{\pi_i=\eta}
       \simeq (C_i\times_Kk)_{T_i=\eta}.                  \tag{14}
\]

The new coordinate calculation does not limit that assertion to the one
fibre used to compute its two base points.

## 8. Exact inheritance and the limited new conclusion

The **entire statement fields** of C270–C275 in `accepted-inputs.json` are
incorporated here without alteration, abbreviation of their meaning, or
new hypotheses. At source-stage read this complete snapshot has 67,444
bytes and SHA256

    bf52e50788080405d4e09cfa8c6f6154c7a9e9a6b497155cb3871ba1e86ccf46

Its unabridged C275 already includes the unabridged C273 premise, and C273
incorporates the entire C271 statement. The present proof adds only the
explicit-point implication from FP241. It does not make any existing
accepted conclusion conditional on success of this new finite computation.

For scope clarity, the retained application includes every rational
nonbranch parameter, also reducible septics; actual degree-120 incidence
and descent by an actual odd specialization element; every signed
primitive nonzero Fermat input; all six full C240 systems, with both norms
of the same element; Fermat **first** in their reverse implication before
scalar exclusion and prime-degree generation; every radical presentation
and equipped original embedding; unique $b$; arbitrary signed and zero
generator coordinates; the proper $b=6$ suborder with both exact trace-slice
conversions; all inherited local necessities; both original local-seven
branches and the separately retained $h_0=0$ case. Positive
$A^3+B^5=C^7$ inputs use $(x,y,z)=(B,A,C)$ at every height. None of these
clauses is replaced by the existence of a boundary base point.

Indeed, when $xyz\ne0$ and $x^5+y^3=z^7$, the parameter $x^5/z^7$ is finite,
nonzero and different from one. Thus neither new infinity coordinate can
itself realize such an input. Both models' other boundary places and all
nonboundary fibres remain as in the complete inherited statements.

Conditional on the **whole FP241 for both models**, its two normalized
vectors are therefore exactly the canonical coordinates of the unique
unramified infinity points $W_i$, with the original parameter, residue
field, ramification, conjugation, and all field-extension meanings proved
above. The finite certificate is a separate E2 target. The conclusion gives
no Jacobian rank, torsion, height bound, nonboundary census, field/Fermat
occurrence or exclusion, new E3/formal/E4/E5 result, or Beal verdict.
