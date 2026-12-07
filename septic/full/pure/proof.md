# Exclusion of the six pure septic fields

Let \(K=\mathbb Q(\delta)\), with \(\delta^2=-7\). For every
\(t\in\mathbb Q\setminus\{0,1\}\), the algebra
\(\mathbb Q[T]/(15T^7-35T^6+21T^5-t)\) is different from each of the
fields \(\mathbb Q(\sqrt[7]{3\cdot5^b})\) for \(1\le b\le6\).
For the signed equation in the article, \(X^5+Y^3=Z^7\) with
\(XYZ\ne0\), the original parameter \(t=X^5/Z^7\) belongs to this domain.

The local calculation takes place over the two places of \(K\) above 29.
The upper bound for the Jacobian rank is the global arithmetic input.
The proof of that bound, the identification of the original parameter,
and the error estimates that turn the computations into statements
about whole residue discs are included in the archive. Document paths
below start at the root obtained by extracting the two proof archives.

## The Fano cover and the two smooth models

For the pure fields the Galois action is the full affine group on
\(\mathbb F_7\), since the radical polynomial is Eisenstein at 3 and
its normal closure has degree \(7\cdot6\). The subgroup fixing \(K\)
contains precisely the square multipliers and all translations. It
stabilizes both cyclic Fano planes obtained from the translates of
\(\{1,2,4\}\) and \(\{3,5,6\}\). The two sets of lines each contain
seven triples, and every pair of labels lies on one line. The action
of all 5,040 permutations on either plane yields two orbits of size 15
under the alternating group. All 168 permutations of its stabilizer
are even. Negation interchanges the two cyclic planes. The proof using the
[ordered-root cover](../fano-bridge.md) explains why a fixed plane of
one orientation yields a \(K\)-point in the corresponding smooth
quotient over the *same* original parameter. The use of the finite
étale ordered-root cover suffices at every \(t\ne 0,1,\infty\).

Over the generic parameter the invariant is \(w_{\mathcal F}=\sum_{L\in\mathcal F}\prod_{j\in L}r_j\)
with the \(r_j\) the unscaled roots. It has degree 15 over \(K(t)\).
Here are details of the degree check. The arithmetic splitting-field
constant is \(K\), and the geometric group is \(A_7\) by the branch
permutations in the ordered-root cover. A subgroup strictly between
the Fano stabilizer and \(A_7\) would have index three or five, by
Lagrange's theorem. Its coset action would inject the simple group
\(A_7\) into \(S_3\) or \(S_5\), which is impossible by order. The
index-one case would make all 15 invariant values in the plane orbit
equal. Their sum is \(3e_3(r_0,\ldots,r_6)=0\), since every triple
occurs three times and the coefficient of \(T^4\) is zero. The common
value would therefore be zero. At \(t=0\), write \(t=21s^5\). Five roots have
valuation one in \(s\), and two are units lifting the two nonzero
roots of \(15T^2-35T+21\). There is one line containing both units.
Its product has valuation one, while all other products have valuation
at least two. Hence every invariant is nonzero and its orbit has size 15.

The coefficients of the orbit polynomial belong to \(K[t]\): the roots
are integral over \(K[t]\) and the coefficients are invariant. At infinity
set \(t=15u^{-7}\) and
\[
 r_j=u^{-1}\zeta_7^j Z(\zeta_7^{-j}u),\qquad
 Z^7-\tfrac73 u Z^6+\tfrac75 u^2 Z^5=1,\qquad Z(0)=1.
\]
The derivative with respect to \(Z\) at the origin is seven. This gives
all seven distinct formal roots by exact Newton iteration. The \(k\)-th
coefficient of the orbit polynomial has pole order at most \(3k\), so its
polynomial degree in \(t\) is at most \(\lfloor 3k/7\rfloor\). The
coefficients through \(u^{45}\) of the product with each invariant
multiplied by \(u^3\) recover all coefficients. For the \(t^m\) term, take
the \(u^{3k-7m}\) coefficient and divide by \(15^m\). The ordered
Vandermonde for the leading terms gives the exact choice
\(\delta=-1-2\zeta_7-2\zeta_7^2-2\zeta_7^4\). In this ordering the
plane from \(\{3,5,6\}\) is in orbit 0. `verify-resolvent.py` checks both
full products against the exact coefficient arrays and verifies that all
other truncated terms vanish. The finite comparison uses the proof
of the pole bound, so it checks the entire coefficient arrays.

Let \(R_i(t,w)\) denote those two orbit polynomials. Set
\(F_i=\operatorname{Frac}(K[t,w]/(R_i))\). The supplement verifies the
homogeneous quartic equations \(Q_i\), all three smoothness charts,
and the two maps between \(F_i\) and the affine quartic field
\(K(u,v)\) with relation \(Q_i(u,v,1)=0\). In both directions each
denominator is checked in the function field. The checked identities
are the equations of both targets and the four coordinate identities
for the two compositions. Hence the maps extend to mutually inverse
isomorphisms on the smooth projective curves, including fibres where a
displayed denominator vanishes. The function \(t\) is `inverse[0]`
in the model certificate. This certifies the original function, which is
the one evaluated in the residue-disc test. Model 1 is the coefficientwise
conjugate of model 0.

In Chocian's normalization the roots are scaled by \(15\) and the
sum of their line products is divided by \(225\). This gives
\(q_{\mathcal F}=15w_{\mathcal F}\), so the orbit polynomials in a
fixed orientation define the same smooth quotient with the same \(t\).
The degree-120 cover of compatible pairs maps to that quotient over
\(K\) by keeping the plane of the chosen orientation. Chocian identifies
the five points of rational parameter using both places above \(23\).
The proof here obtains the same five-point classification at \(29\)
in each orientation. [Chocian, §6.1.1 and Theorem 6.1](https://arxiv.org/html/2609.26996v1#S6.SS1)

- [Orbit calculation and field comparison](artifacts/m2/t238-fano-resolvent-model-v1/proof.md), §§2–7. The pure-case transfer uses the ordered-root cover above.
- [Equations, maps, and smoothness witnesses](artifacts/m2/t239-genus3-small-model-v1/runs/v8/checker-result/certificate.json).
- [Proof that the verified identities give the complete projective isomorphism](artifacts/m2/t239-genus3-small-model-v1/proof.md), §§2–7.

## Global rank and the logarithm matrix

The [checked quartic model certificate](artifacts/m2/t239-genus3-small-model-v1/runs/v8/checker-result/certificate.json)
specifies both smooth quartics and the maps preserving \(t\).
Write \(J_i=\operatorname{Jac}(C_i)\) for the Jacobian of the corresponding
quartic over its own \(K\)-model. The descent proves \(\dim\operatorname{Sel}_2(J_i/K)\le4\).
The ordinary Kummer injection implies \(\operatorname{rank}J_i(K)\le4\).
On each curve let \(P,R\) be the unique \(K\)-points above \(t=0,1\),
respectively. The fibre above infinity consists of the \(K\)-rational
points \(W,v_0,v_1\). The point \(W\) is unramified and the two
points \(v_0,v_1\) have ramification index seven and are ordered as in
the paired-disc certificate. The numerical proofs apply to the ordinary
all-place Selmer group. The following are the principal dependencies,
with the full proofs and source hypotheses in the linked files.

1. The Cayley octad and bitangents give the supported cohomology and the
   evaluations on all local divisor classes. The support comprises the
   complex place and the five ground primes above \(2,3,5,7\).
   Outside these primes the branch sections \(0,1,\infty\) of each
   quotient cover remain disjoint, and the geometric monodromy group
   has order dividing \(2520\), prime to the residue characteristic.
   The cover is already defined over \(K\), so its field of moduli
   relative to \(K\) is \(K\). Flon's theorem gives a good integral
   cover model over \(\mathcal O_{K_v}\) at each such place \(v\).
   Triviality of the geometric cover automorphism group makes the
   isomorphism to this model invariant under the local Galois action.
   The isomorphism thus descends to \(K_v\), giving good reduction of
   the underlying smooth curve. See the [good-reduction argument for the actual covers](artifacts/m2/t267-tame-good-reduction-v1/proof.md#3-source-hypotheses-and-descent-to-the-actual-arithmetic-form)
   and [Flon, Theorem 5.7](https://emis.de/ft/47130#page=15).
   The common absolute octad field of degree 16 has the displayed polynomial in
   `class-group.gp`. The order proof checks the field identifications,
   the integral basis, and the 12 primes above the support. Its class group
   is trivial by a class-group computation followed by unconditional
   `bnfcertify(B,1)`. This flag proves that the displayed class group
   surjects onto the actual one. The target Picard obstruction is
   consequently zero. The only possible nonzero ground Brauer invariants
   are at the four finite places whose relative local degrees are all
   even, and these satisfy one sum relation. Thus the relevant full
   Brauer/Pic kernel has dimension three. See the [supported cohomology
   proof](artifacts/m2/t268-octad-cohomology-v1/proof.md), the
   [octad field](artifacts/m2/t269-actual-octad-fields-v1/proof.md), the
   [maximal order](artifacts/m2/t270-octad-order-v1/proof.md), and the
   [class group and kernel calculation](artifacts/m2/t271-class2-v1/proof.md).
2. The obstruction \(O_i(\xi)=\xi\cup_{e_2}c_i\) takes values in
   \(H^2(K,\mu_2)=\operatorname{Br}(K)[2]\). Here \(e_2\) is the
   Weil pairing and \(c_i\) is the connecting class of \(1\) for the
   octad sequence
   \(0\to J_i[2]\to\mathbb F_2^{\Omega_i}/\langle\mathbf 1\rangle\to\mathbb F_2\to0\)
   for the Cayley octad \(\Omega_i\), with coordinate sum as its last
   map. On the supported cohomology the
   same cup product takes values in
   \(H^2_{\mathrm{\acute{e}t}}(\mathcal O_K[1/210],\mu_2)\),
   which injects into the field Brauer group because
   \(\operatorname{Pic}(\mathcal O_K[1/210])=0\). The ordinary
   Selmer group lies in the supported cohomology. The conic calculation uses
   the local Tate pairing on the full local Jacobian quotient and the
   Brauer comparison for the same curve and rational base point. The
   invariant vectors on the global Kummer classes of
   \([P-W],[R-W],[v_1-W]\) form a basis of the entire obstruction image
   on the ordinary Selmer group. Their span is therefore a
   three-dimensional complement to
   \(T_i=\operatorname{Sel}_2(J_i/K)\cap\ker O_i\).
   See the [octad cup-product identity](artifacts/m2/t274-octad-cup-obstruction-v1/proof.md),
   the [conic and Kummer bridge](artifacts/m2/t275-conic-local-pairing-v1/proof.md),
   the [completed odd-place pairings and Selmer injection](artifacts/m2/t275-conic-local-pairing-v1/result-corollaries.md#2-both-odd-places-are-non-kummer-global-kernels-on-full-sel2),
   the [dyadic pairing argument](artifacts/m2/t276-dyadic-pairing-v2/proof.md),
   and the [completed obstruction image and boundary complement, §§3–4](artifacts/m2/t276-dyadic-pairing-v2/result-corollaries.md#3-the-entire-supported-obstruction-image).

   For \(H_i=H^1_{\mathrm{\acute{e}t}}(\mathcal O_K[1/210],J_i[2])\),
   the octad map induces the exact sequence
   \[
   0\longrightarrow\langle c_i\rangle\longrightarrow
   \ker(O_i|_{H_i})\longrightarrow\ker(\mathrm{Nm}_i)\longrightarrow0,
   \]
   where \(\mathrm{Nm}_i\) is the rank-three norm on the fourteen-dimensional
   supported square-class quotient. The class \(c_i\) fails the local Kummer
   condition at 5, so restriction to \(T_i\) gives an injection into the
   eleven-dimensional norm kernel. [Exact supported sequence, §3](artifacts/m2/t274-octad-cup-obstruction-v1/proof.md#3-the-exact-obstruction-kernel-before-imposing-local-conditions)
   The local restrictions, including those at 5 and 7, leave the line
   spanned by mask 1656 or the plane spanned by masks 164 and 1656 as
   the only possibilities for the image. Mask 1656 is the image of the
   Kummer class of \([P+R+v_0-3W]\). On each model the conic checker
   labels the two ordered ramified points of the boundary certificate
   \(U,V\), and the class arithmetic checker labels those same points
   \(v_0,v_1\) in the same order. See the [complete coordinate basis](artifacts/m2/t277-odd-kernel-pairing-v1/result-corollaries.md#entire-fixed-finite-result),
   the [conic checker](artifacts/m2/t275-conic-local-pairing-v1/check.py),
   the [class arithmetic checker](artifacts/m2/t323-prime29-class-arithmetic-v1/checker.py),
   the local arguments [at 5](artifacts/m2/t309-local5-polar-cup-v1/proof.md)
   and [at 7](artifacts/m2/t310-local7-new-image-v1/proof.md),
   and the completed deductions [at 5](artifacts/m2/t309-local5-polar-cup-v1/result-corollaries.md#5-actual-full-selmer-and-rank-consequences)
   and [at 7](artifacts/m2/t310-local7-new-image-v1/result-corollaries.md#4-every-full-usual-selmer-class-unchanged-bounds).
3. In each orientation the remaining local test at a dyadic completion
   has image of dimension exactly two on the obstruction-zero subgroup.
   The dimension follows from the unramified Kummer criterion and the
   verified smooth model. It ensures that the two independent computed
   columns span the image on *all* eligible local classes. The four image
   masks are \(0,2953320448,8724682752,11676942336\). In both orientations
   the global mask 164 and its sum with 1656, labelled 1756, both map
   to \(2380273664\), outside that image. The surviving masks 0 and 1656
   lie on the line generated by 1656, so the remaining Selmer dimension
   is at most one.
   Together with the boundary summand this gives the upper bound four.
   See the [unramified local criterion](artifacts/m2/t305-unramified-kummer-detector-v1/proof.md),
   the [dyadic smooth-model argument](artifacts/m2/t306-dyadic-smooth-model-v1/proof.md),
   the [completed smooth-model and local dimension calculation, §§2–3](artifacts/m2/t306-dyadic-smooth-model-v1/result-corollaries.md#2-complete-actual-transforms-valuations-and-reductions),
   and the [completed comparison and global Selmer deduction for both models](artifacts/m2/t311-single8-fixed-image-v1/result-corollaries.md#5-every-full-selmer-class-and-the-exact-global-conclusion).

The cohomological comparisons used here are those of
[Bruin, Poonen and Stoll, *Generalized explicit descent and its application to curves of genus 3*](https://doi.org/10.1017/fms.2016.1),
[Creutz, *Relative Brauer groups of torsors of period two*](https://doi.org/10.1016/j.jalgebra.2016.03.034),
and Milne's *Arithmetic Duality Theorems*. The indicated proof files
explain the geometric and local hypotheses. The archived proofs give
bounds on a containing space for the actual Selmer group. They require no
converse from arbitrary fake descent classes to genuine global classes.

On both \(K\)-models use the same embeddings \(\iota_+,\iota_-\) of
\(K\) into \(\mathbb Q_{29}\). They send \(\delta\) to the roots of
\(X^2+7\) congruent to \(14,15\) modulo \(29\), respectively.
For each model and each embedding the quartic has smooth proper
reduction with 43 residue points and Jacobian order \(m=39069\),
prime to 29. The adjunction forms are a complete integral
basis. In particular the abelian logarithm, expressed in this basis,
satisfies \(\log J_i(\mathbb Q_{29})\subset29\mathbb Z_{29}^3\): multiplying
by \(m\) puts any class into the formal group and division by \(m\) is
integral. The formal logarithm is injective on the first congruence
subgroup. For example, with formal coordinates in \(29\mathbb Z_{29}^3\),
the linear term is the identity and the terms of degree \(n\ge2\) have
valuation at least \(n-v_{29}(n)\) for unit-scaled coordinate inputs. The
restricted higher terms are a contraction after the first factor of 29
is removed. In particular \(J_i(K)[29]=0\).

Form the \(6\)-by-\(4\) matrix \(M_i\)
using the four global classes \([P-W],[R-W],[v_0-W],[v_1-W]\)
in this order. The three-dimensional boundary summand in the Selmer
bound enters through the rank bound. Each column stacks the logarithms
at \(\iota_+,\iota_-\) and divides by 29. At each place the basis is
the same ordered set of three integral adjunction forms. The computations
verify the matrices modulo \(29^7\) and compute the exact Smith congruences.
The minors from the first four rows of \(M_0,M_1\) are respectively 15
and 22 modulo 29. Thus the divisors have independent logarithms. They
generate a rank-four group \(H_i\) of finite index in \(J_i(K)\) by the rank
upper bound. If \(29D\in H_i\), reducing the corresponding log combination
modulo 29 makes all four integer coefficients divisible by 29. Since there
is no 29-torsion, \(D\in H_i\). This proves the index is prime to 29, without
requiring the exact index or a full Mordell–Weil basis.

Let \(U\) be an integral lift of the Smith row matrix modulo \(29^7\).
It has unit determinant over \(\mathbb Z_{29}\) and gives
\[
 UM_i=\begin{pmatrix} C\\D\end{pmatrix},\qquad
 C\in\operatorname{GL}_4(\mathbb Z_{29}),\qquad D\equiv0\pmod{29^7}.
\]
The two rows \(\lambda_1,\lambda_2\) of \((-DC^{-1}\mid I_2)U\)
form a basis of the exact integral left kernel of \(M_i\) in the original
logarithm coordinates. They agree with the bottom rows of \(U\) modulo
\(29^7\). Every global class has some nonzero integer multiple in \(H_i\).
Using that same multiple at both embeddings shows that the two rows
annihilate its normalized paired logarithms.

- [Good reduction, finite counts and Jacobian orders](artifacts/m2/t243-certified-jacobian-reductions-v1/proof.md).
- [Original infinity point](artifacts/m2/t241-infinity-basepoints-v1/proof.md) and [boundary point identifications](artifacts/m2/t253-remaining-boundary-points-v1/proof.md).
- [Actual finite-precision divisor arithmetic](artifacts/m2/t323-prime29-class-arithmetic-v1/proof.md) and [extraction, integral forms, matrices and base-point tests](artifacts/m2/t324-prime29-logarithms-v2/proof.md).
- [Full all-local integrality and lattice argument](artifacts/m2/t325-prime29-saturation-v1/proof.md), §§1–4. The stronger torsion and index details there are optional for the exclusion above.

## Whole paired discs and rational original parameters

At each place, use the 43 special points, including the projective charts
and the points where both displayed sections of the parameter vanish.
The two places give 1,849 paired residue discs per model. The exact
normalized logarithms in a single disc with center \(A\) are
\[
 \ell_A(u)=\tfrac1{29}\log[A-W]
        +\sum_{j\ge1} c_{j-1}\,29^{j-1}u^j/j,\qquad u\in\mathbb Z_{29},
\]
where the physical free coordinate is \(29u\) and the vector \(c_j\)
comes from the three integral forms in the chosen implicit-function
chart. For every \(j\ge2\), the coefficient valuation is at least
\(j-1-v_{29}(j)\ge 1\). For \(j\ge8\) the same bound is at least seven.
The complete divisor charts used for the constants first multiply by
\(m=39069\), then compute the class near zero by the exact Abel formal
group construction. The translated extraction proves the class represented
by the finite calculation, including overlapped or nonsplit divisors.
Its error is divisible by \(29^8\) before division by 29. [Abelian
integration and the translated-class proof](artifacts/m2/t322-paired-chabauty-certificate-lemma-v1/proof.md) ·
[Complete class arithmetic](artifacts/m2/t323-prime29-class-arithmetic-v1/proof.md) ·
[Signed forms, integral logs and bounds](artifacts/m2/t324-prime29-logarithms-v2/proof.md)

Let \(Q\) be a global point and write \(Q_\pm,W_\pm\) for the images
of \(Q,W\) under \(\iota_\pm\). Write \(\log_\pm\) for the logarithms
in the corresponding integral bases. The two left-kernel equations are
\[
 L_i(Q)=\frac{1}{29}
 \begin{pmatrix}
   \log_+[Q_+-W_+]\\
   \log_-[Q_--W_-]
 \end{pmatrix},\qquad
 \lambda_1 L_i(Q)=0,\qquad \lambda_2 L_i(Q)=0.
\]
Write \(t=[N:D_t]\) using homogeneous sections of the same degree, with
a common scale integral and invertible at 29. Rationality of the original
parameter gives the third equation
\[
 E=N(Q_+)D_t(Q_-)-D_t(Q_+)N(Q_-)=0.
\]
If both sections vanish at either local point, both terms in \(E\)
vanish by substitution. Such a paired disc passes the raw parameter test
and is retained for the logarithm and lifting tests. On a paired disc whose raw
cross product vanishes modulo 29, divide this equation by 29. The two
logarithm equations and the divided cross product have constant plus
linear reduction modulo 29 in the two free variables. The integral
series and their certified tails determine all three equations modulo
\(29^7\), including in the common-zero discs.

The check is exhaustive. A nonzero raw cross product or an inconsistent
affine system excludes the whole paired disc. On each consistent
rank-two disc, a unit minor of two equations gives a unique Hensel lift
starting from the unique solution modulo 29. If the remaining equation
has a nonzero residue at the final lift modulo \(29^7\), there is no
common root. Rank-deficient or unresolved discs would be carried forward.
The entire check gives the following counts independently for each
orientation.

| Decision | Count per orientation |
|---|---:|
| Nonzero raw cross product modulo 29 | 1591 |
| Inconsistent affine system | 219 |
| Nonzero normalized residual modulo \(29^7\) | 34 |
| Known global point | 5 |
| Unresolved | 0 |

The five known discs have a unit minor for the two logarithm equations
alone. The known point is therefore the only global point in its paired
disc. The original boundary computations identify their parameters as
\(t(P)=0\), \(t(R)=1\), and \(t(W)=t(v_0)=t(v_1)=\infty\). This argument
uses every pair of residue discs and the precise homogeneous original
function. It proves the claimed exclusion for every rational nonbranch
parameter, without a height bound. [Whole-ball proof](artifacts/m2/t327-rational-t-paired-cover-v1/proof.md) ·
[Full counts and the ten explicit known-pair identifications](artifacts/m2/t327-rational-t-paired-cover-v1/realization.md#exact-known-pair-identifications)
