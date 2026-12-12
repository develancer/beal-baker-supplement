# T238 — an actual primitive Fano coordinate and its complete model

This is the universal working E1 argument for the selected contract.
The complete current C233, C240, C268 and C269 are premises. Their old
finite premises are already discharged in their accepted statements.
The new finite algebraic output described in Section 6, denoted FP,
is prospective here. No displayed numerical model or collision list
is assumed to have been computed or verified.

## 1. Falsifiers and symbolic controls before the proof

The following would invalidate this particular construction or its
claimed application.

1. The seven triples assigned to an embedded subgroup fail the Fano
   pair-incidence condition, or their full permutation stabilizer is
   not the literal subgroup in the corresponding C268 class.
2. The cubic invariant collapses on the actual roots of this family:
   its stabilizer is larger than the intended order-168 subgroup.
   Independence of seven formal variables would not answer this.
3. The constant-field sign is chosen independently of the ordered
   roots, thereby interchanging the two labelled covers.
4. Polynomiality, the coefficient degree bound, or the truncation
   bound is inferred from observed coefficients rather than proved.
   Using only three factors in the low-order pilot, instead of the
   entire fifteen-factor product, would be a different computation.
5. A sign in a product or resultant is lost; a forbidden exponent,
   coefficient, rational collision or zero-component gcd case is
   omitted; or sampled specializations replace a complete polynomial
   identity without a degree argument.
6. A raw coordinate root is declared to be a rational point of the
   normalization at a collision. A marginal pair is substituted for
   the actual incidence and descent condition.
7. A reverse C240 application assumes Fermat before deriving it from
   both norms, or drops signed coordinates, a radical embedding, the
   exceptional maximal-order trace coset, or a local zero case.

Cheap symbolic controls can be settled without running the selected
target. The formal square-root recursion gives
\(1,\frac12,-\frac18,\frac1{16},-\frac5{128}\) through degree four,
and the generalized binomial formula gives the same coefficients.
The relation \(1+\zeta+\cdots+\zeta^6=0\) must be exact in the
six-dimensional cyclotomic basis. The normalized Vandermonde below
has square \(-7\); this checks its scale but does not choose its sign
without the ordered product.

The elementary discriminants
\(\operatorname{disc}(W^2-t)=4t\) and
\(\operatorname{disc}(W^3-t)=-27t^2\) detect a resultant sign error.
For a quadratic or cubic monic polynomial the same sign convention
used below is \((-1)^{n(n-1)/2}\operatorname{Res}(f,f')\).
For the collision operation,
\[
\begin{aligned}
\gcd(t(t-1)(t-2),t(t-1)(t-3))&=t(t-1),\\
\gcd((2t-1)t,2t-1)_{\rm monic}&=t-\tfrac12,\\
\gcd(t^2+1,0)_{\rm monic}&=t^2+1.
\end{aligned}
\]
The last polynomial has no rational root because a rational square
cannot be \(-1\). If both components are zero, the discriminant is
identically zero and the nondegenerate-model premise fails. Boundaries
\(0,1\) are removed only after the complete rational-root set is known.
These are reference controls, not evidence for the target coefficients.

## 2. The invariant does not collapse in this family

Write
\[
 \Phi(T)=15T^7-35T^6+21T^5,\qquad f_t(T)=\Phi(T)-t.
\]
Use the actual splitting field \(L/\mathbb Q(t)\), with its seven
ordered roots \(r_0,\ldots,r_6\), supplied by C269. Its arithmetic
group is \(S_7\), its geometric group is \(A_7\), and its exact
constant field is \(K=\mathbb Q(\sqrt{-7})\).
The two literal seeds \(M_0,M_1\), their complete fifteen-point
\(A_7\) conjugacy classes \(\mathcal C_0,\mathcal C_1\), and the
actual fields \(L^{M_i}\) keep the C268/C269 labelling.

A Fano system \(\mathcal F\) is a set of seven unordered triples
on these seven labels such that every unordered pair is contained
in exactly one triple. The finite identification in FP assigns to
each C268 class point the entire system whose stabilizer is exactly
that point's embedded subgroup. This is checked as equality of full
permutation inventories. Put
\[
 w_{\mathcal F}=\sum_{\{i,j,k\}\in\mathcal F}r_i r_j r_k.       \tag{1}
\]
For independent indeterminates, preservation of this polynomial
is exactly preservation of its seven monomials. We now establish
the necessary additional fact for the actual roots.

Work formally at \(t=0\) by setting \(t=s^5\), in
\(\overline{\mathbb Q}((s))\). A root tending to zero has the form
\(r=sV(s)\), where
\[
 21V^5-35sV^6+15s^2V^7=1.
\]
There are five choices for \(V(0)\), namely the distinct roots of
\(21V(0)^5=1\). For each, the derivative in \(V\) at \(s=0\)
is \(105V(0)^4\ne0\). Coefficient recursion therefore gives one
and only one series \(V(s)\). Indeed, once the coefficients below
degree \(n\) are fixed, the degree-\(n\) equation is linear in the
new coefficient with precisely this nonzero multiplier. All five
roots so obtained have \(s\)-valuation one.

The remaining two roots at \(t=0\) are the roots of
\(15T^2-35T+21\). Their discriminant is \(-35\), and they are
distinct and nonzero. Neither is one. Since
\(\Phi'(T)=105T^4(T-1)^2\), both lift by the same formal
coefficient argument to unit roots. These seven distinct series
exhaust the degree-seven polynomial, so they give an embedding of
its actual splitting field into \(\overline{\mathbb Q}((s))\).
No analytic convergence or Newton–Puiseux theorem is being assumed.

In any Fano system the pair of unit-root labels lies on one and
only one line. Its product in (1) has valuation one: its third root
is one of the five small roots. Every other line contains at most
one unit and hence has valuation at least two. The least-valued
term cannot cancel. Consequently
\[
 v_s(w_{\mathcal F})=1,\qquad v_t(w_{\mathcal F})=\tfrac15,
 \qquad w_{\mathcal F}\ne0.                              \tag{2}
\]
This proves nonvanishing for every one of the actual systems, not
just for a selected specialization or a finite series prefix.

The group \(A_7\) is transitive on unordered triples: a permutation
mapping one triple to another can have its parity corrected by a
transposition among the four complementary labels. Thus in each
orbit of fifteen Fano systems every triple occurs the same number
of times. Counting incidences gives \(15\cdot7/35=3\). The third
elementary symmetric function of the roots is zero, because the
coefficient of \(T^4\) in \(f_t/15\) is zero. Therefore, for each
of the two orbits,
\[
 \sum_{\mathcal F\in\mathcal C_i} w_{\mathcal F}=3e_3=0.    \tag{3}
\]
If the seed's actual value were \(A_7\)-fixed, all fifteen terms
would equal that value; (3) and characteristic zero would contradict
(2).

Its actual stabilizer \(J\) in \(S_7\) contains the seed \(M_i\),
and hence the fixed seven-cycle subgroup. C233 is a complete list
of every subgroup containing that cycle, not a list only up to
conjugacy. Of those eight groups, the only ones that can contain
the given order-168 seed are that seed, \(A_7\), and \(S_7\):
the other order-168 group is distinct, and all other proper listed
orders are smaller. The latter two possibilities contradict (3).
Thus \(J=M_i\). Conjugating proves the same assertion for every
class point. Galois correspondence now gives the actual equality
\[
 K(t,w_{\mathcal F_i})=L^{M_i}.                           \tag{4}
\]
The full \(S_7\) orbit has thirty distinct values, and each
\(A_7\) orbit has fifteen. In particular
\[
 R_i(t,W)=\prod_{\mathcal F\in\mathcal C_i}(W-w_{\mathcal F})
        =\sum_{k=0}^{15}c_{ik}(t)W^{15-k},\quad c_{i0}=1,   \tag{5}
\]
is the degree-fifteen minimal polynomial over \(K(t)\).
The two polynomials are conjugate under \(K/\mathbb Q\), distinct,
and their product is the degree-thirty minimal polynomial of the
seed value over \(\mathbb Q(t)\).

## 3. The formal roots and the labelled constant field

Fix a primitive seventh root \(\zeta\) and work in
\(C=\mathbb Q(\zeta)\), with basis \(1,\zeta,\ldots,\zeta^5\).
The cyclotomic polynomial has degree six: its translate by one is
Eisenstein at seven. Define \(Z\in\mathbb Q[[u]]\) by
\[
 Z(0)=1,\qquad
 Z^7-\frac73uZ^6+\frac75u^2Z^5=1.                         \tag{6}
\]
Formal recursion as above, now with derivative seven, proves
existence and uniqueness in every degree. On putting
\[
 t=15u^{-7},\qquad
 r_j=u^{-1}\zeta^j Z(\zeta^{-j}u)\quad(0\le j\le6),         \tag{7}
\]
direct substitution verifies \(f_t(r_j)=0\). Their leading terms
\(\zeta^j/u\) are distinct. They are all the roots, so (7) gives
an embedding of the actual splitting field into \(C((u))\).
Transport the literal group and Fano labels through this ordering.
The substitution \(u\mapsto\zeta u\), fixing \(t\) and the
constants, sends \(r_j\) to \(r_{j-1}\), with subscripts modulo
seven. This is the cycle \(c=\tau^{-1}\) for \(\tau(j)=j+1\),
as in C268/C269. Thus these are a root ordering and a place of
the same actual splitting field. Simultaneous transport of the
root labels transports the literal subgroups and their systems
together; it does not identify a new curve merely by a passport.
In particular, two identifications preserving this specified
seven-cycle differ by its centralizer in \(S_7\), namely its
cyclic subgroup, which lies in both seeds. No additional twist
or independent choice of arithmetic descent is introduced.

Use the ordered product, not an independently chosen square root,
\[
 \delta=\frac1{343}\prod_{0\le j<k\le6}(\zeta^j-\zeta^k).
                                                                    \tag{8}
\]
The product of the squared differences for \(X^7-1\) is
\(-7^7\): the derivative is \(7X^6\), its resultant with \(X^7-1\)
is \(7^7\), and the discriminant sign is \((-1)^{21}=-1\).
It follows that \(\delta^2=-7\).

This also fixes the embedding of the *actual* constant field.
C269 gives the nonmonic discriminant
\[
 \operatorname{disc}_T(f_t)=-7[105^3t^2(t-1)]^2.
\]
Accordingly the ordered element
\[
 s_L=\frac{15^6\prod_{j<k}(r_j-r_k)}
             {105^3t^2(t-1)}                             \tag{9}
\]
has square \(-7\). Under (7), numerator and denominator have
order \(-21\), and their leading quotient is
\[
 \frac{15^6}{105^3\,15^3}
       \prod_{j<k}(\zeta^j-\zeta^k)=\delta.
\]
In the integral domain \(C((u))\), an element whose square is
\(\delta^2\) equals either \(\delta\) or \(-\delta\); this leading
term selects \(\delta\). Thus (9) maps exactly to (8).
Writing each coefficient as \(a+b\delta\) binds it to the same
labelled \(K\)-cover. An odd relabelling changes the Vandermonde
sign and exchanges the two classes together. A fixed Gauss-sum
convention would require its exact sign relation to (8); none is
silently substituted here.

## 4. Polynomial coefficients and complete finite extraction

The roots are integral over \(K[t]\), since \(f_t/15\) is monic.
The invariants and all their symmetric orbit coefficients are
therefore integral over \(K[t]\). Each \(c_{ik}\) is \(A_7\)-fixed,
so belongs to \(K(t)\). The polynomial ring \(K[t]\) is integrally
closed, hence \(c_{ik}\in K[t]\). For completeness, a reduced
fraction integral over this principal ideal domain cannot have
an irreducible denominator factor: a monic equation, multiplied
by the denominator power, would make that factor divide the
coprime numerator. This proves the needed integral-closure fact.

Each root in (7) has pole one in \(u\), and each \(w_{\mathcal F}\)
has pole at most three. The \(k\)-th orbit coefficient has pole
at most \(3k\). A nonzero polynomial of degree \(d\) in \(t\)
has pole exactly \(7d\) after \(t=15u^{-7}\), since distinct
degrees give distinct powers. Thus
\[
             \deg_t c_{ik}\le\left\lfloor\frac{3k}{7}\right\rfloor.
                                                                    \tag{10}
\]
The zero polynomial satisfies this bound as well.

Put
\[
 \begin{split}
 W_{\mathcal F}(u)&=u^3w_{\mathcal F}\\
 &=\sum_{\{j,k,l\}\in\mathcal F}\zeta^{j+k+l}
 Z(\zeta^{-j}u)Z(\zeta^{-k}u)Z(\zeta^{-l}u),\\
 \prod_{\mathcal F\in\mathcal C_i}(X-W_{\mathcal F}(u))
 &=\sum_{k=0}^{15}p_{ik}(u)X^{15-k}.
 \end{split}                                                        \tag{11}
\]
This always uses all fifteen factors. If
\(c_{ik}(t)=\sum_{m=0}^{\lfloor3k/7\rfloor}a_{ikm}t^m\), then
the exact identity in \(C((u))\) is
\[
 p_{ik}(u)=u^{3k}c_{ik}(15u^{-7})
 =\sum_{m=0}^{\lfloor3k/7\rfloor}15^m a_{ikm}u^{3k-7m}.
                                                                    \tag{12}
\]
Consequently every coefficient is recovered by
\[
 a_{ikm}=15^{-m}[u^{3k-7m}]p_{ik}(u),                       \tag{13}
\]
and every other exponent in \(p_{ik}\) vanishes. Each recovered
coefficient must be in the two-dimensional subfield
\(\mathbb Q+\delta\mathbb Q\). The sign \((-1)^k\) is already
contained in the product (11); it is not applied a second time.

All the normalized factors are power series with nonnegative
exponents. Reducing the factors modulo \(u^{N+1}\) therefore
preserves their products modulo \(u^{N+1}\). Since \(3k\le45\)
for every \(k\le15\), the coefficients \(z_0,\ldots,z_{45}\)
of \(Z\), and no unknown higher coefficient, determine all of
(12)–(13). This proves the precision bound before computation.
For the pilot \(k\le3\), coefficients through degree nine suffice,
still with the entire fifteen-factor product in each class.
The full result must project to precisely that pilot object.
Failure of a finite prefix to distinguish two values is not
equality of the actual values; their distinctness was proved in
Section 2 independently of all such prefixes.

## 5. An independent exact formula for the root series

The following derivation supplies a checker route separate from
implicit coefficient recursion. Define
\[
 A(v)=1-\frac73v+\frac75v^2,\quad V=\frac{u}{Z}.
\]
Equation (6) is equivalent to \(Z^7A(V)=1\), whence
\[
 V=uA(V)^{1/7},\qquad Z=A(V)^{-1/7}.                       \tag{14}
\]
All fractional powers here are formal binomial series with
constant coefficient one in characteristic zero.

We prove the required coefficient identity directly. If
\(V=u\phi(V)\), with \(\phi(0)=1\), then \(u=v/\phi(v)\) is
the inverse formal substitution. For \(n\ge1\), formal residues
give
\[
 [u^n]F(V(u))=\frac1n[v^{n-1}]F'(v)\phi(v)^n.               \tag{15}
\]
Indeed substitution in the residue of \(F(V)u^{-n-1}\,du\)
gives the residue of
\[
 F(v)\{\phi(v)^n v^{-n-1}
            -\phi(v)^{n-1}\phi'(v)v^{-n}\}\,dv.
\]
The residue of the derivative of \(F(v)\phi(v)^nv^{-n}\)
is zero, and rearranging gives (15). The substitution rule itself
follows on Laurent monomials: for \(a(v)=v\) times a unit,
\(\operatorname{res}(a^m a')=0\) if \(m\ne-1\), by differentiation,
while \(\operatorname{res}(a'/a)=1\). Linearity and coefficientwise
finite sums establish the general rule. This is a formal proof;
no analytic Lagrange theorem is imported.

With \(F=A^{-1/7}\) and \(\phi=A^{1/7}\), (15) becomes
\[
 z_n=-\frac1{7n}[v^{n-1}]A'(v)A(v)^{(n-8)/7}
 \quad(n\ge1),\qquad z_0=1.                              \tag{16}
\]
In particular \(z_1=1/3\). For \(n\ge2\), differentiate
\(A(v)^{(n-1)/7}\) and compare coefficients to obtain the
equivalent formula
\[
 z_n=-\frac1{n-1}[v^n]A(v)^{(n-1)/7}.                     \tag{17}
\]
Thus an entirely finite rational expression for each such \(n\) is
\[
 z_n=-\frac1{n-1}
 \sum_{j=0}^{\lfloor n/2\rfloor}
 \binom{(n-1)/7}{n-j}\binom{n-j}{j}
 \left(-\frac73\right)^{n-2j}\left(\frac75\right)^j.        \tag{18}
\]
Formula (17) is not used at \(n=1\); (16) handles that boundary.
Both exact routes compute the unique series in (6). All divisions
are by nonzero rational numbers, and no floating approximation,
coefficient-height bound or guessed rational reconstruction occurs.

## 6. Discriminants, the exact collision locus and the finite premise

Let
\[
 D_i(t)=\operatorname{disc}_W R_i(t,W).
\]
Section 2 proves that all fifteen roots of each \(R_i\) are
distinct over the function field. Consequently \(D_i\ne0\).
It is a polynomial over \(K\), because the discriminant is a
polynomial in the coefficients, and \(D_1=\overline{D_0}\).
The monic degree-fifteen sign is
\[
 D_i=\prod_{\mathcal F<\mathcal G}
       (w_{\mathcal F}-w_{\mathcal G})^2
     =-\operatorname{Res}_W(R_i,\partial_W R_i).            \tag{19}
\]
The ordering of the unordered pairs in the squared product
does not affect its value.

There are \(15\cdot14/2=105\) differences in this product, each
of pole at most three in \(u\), and each is squared. Hence the
pole is at most \(630\), giving
\[
                         \deg_t D_i\le90.                \tag{20}
\]
Cancellation may lower this bound but cannot invalidate it.
Thus an independent computation of the resultant at each of
the ninety-one distinct rational nodes \(0,1,\ldots,90\),
followed by exact interpolation in \(K\), determines the whole
discriminant. Two polynomials of degree at most ninety with
these values have a difference with ninety-one roots, and are
equal. Nodes at the original branch parameters and zero
determinants remain legitimate evaluations; no inverse of a
specialized discriminant is needed for a Sylvester determinant.
Checking an unspecified smaller sample would not give this
uniqueness argument.

Write, in the orientation (8),
\[
                  D_0(t)=A(t)+\delta B(t),\qquad A,B\in\mathbb Q[t].
\]
For every \(\eta\in\mathbb Q\), the linear independence of
\(1,\delta\) over \(\mathbb Q\) gives
\[
 D_0(\eta)=0
 \ \Longleftrightarrow\ A(\eta)=B(\eta)=0
 \ \Longleftrightarrow\ G(\eta)=0,                         \tag{21}
\]
where \(G\) is the monic gcd of \(A,B\).
The rational zero sets of \(D_0,D_1\) coincide. If exactly one
of \(A,B\) is zero, \(G\) is the monic normalization of the
other. If the gcd is a nonzero constant, it is one and has no
roots. The case \(A=B=0\) is impossible by \(D_0\ne0\), and is
an explicit failed check if it occurs in a finite output.

Gcd completeness can be certified by \(G\mid A,B\) and
polynomials \(U,V\in\mathbb Q[t]\) satisfying \(UA+VB=G\).
These assertions prove both inclusions of the generated ideals,
including the one-zero-component cases. A complete factorization
of \(G\) into monic irreducibles over \(\mathbb Q\), with every
multiplicity retained, has rational roots precisely at its linear
factors. The list of roots is a set; multiplicities in the
factorization are not extra collision parameters.

There is also an elementary complete rational-root method if
one is needed. Clear denominators to obtain a primitive integer
polynomial. A nonzero reduced root \(a/b\), \(b>0\), satisfies
\(a\) dividing the nonzero constant coefficient and \(b\) dividing
the leading coefficient: multiply by \(b^d\) and reduce modulo
\(a\), respectively modulo \(b\). Factor off any power of \(t\)
first to handle the zero constant coefficient. Exhausting those
finite divisors and evaluating exactly is complete. A factor
product identity alone does not prove that its nonlinear factors
lack rational roots; the claimed irreducibility or the actual
complete root method must also be justified. The selected protocol
permits independent exact Sage and SymPy rational factorization,
with their actual versions and trusted algorithms recorded and
all factors, multiplicities and products checked. An unproved
inference from a few sampled primes is not substituted for this.

Distinguish the complete rational collision set and its nonbranch
part:
\[
 E_{\rm all}=\{\eta\in\mathbb Q:G(\eta)=0\},\qquad
 E_{\rm nb}=E_{\rm all}\setminus\{0,1\}.
                                                                    \tag{22}
\]
This proof predicts neither its members nor its emptiness.
The complete rational-root list is formed before its intersection
with, and removal of, the two boundary parameters.

Here is the new finite premise FP to which the explicit output
will be bound. It supplies both whole class products, the complete
Fano support-to-subgroup identifications, the oriented value of
\(\delta\) in the six-dimensional cyclotomic basis, every
\(z_0,\ldots,z_{45}\), every \(p_{ik}\) through degree \(3k\),
and every coefficient \(a_{ikm}\) in its full range in (13).
Every forbidden exponent and every \(K\)-membership is verified.
It supplies the complete conjugate polynomials \(R_0,R_1\),
their entire product in \(\mathbb Q[t,W]\), both whole nonzero
discriminants of degree at most ninety, and the complete gcd,
factorization and rational collision data in (21)–(22).
The low-order pilot is the corresponding whole-product projection,
with no changed support or omitted factor.

The independent checker must first construct its own complete
mathematical object, then compare that whole object with the
producer. Recurrence versus (16) or (18), independent exact
cyclotomic arithmetic, and direct resultants versus all-node
interpolation are mathematically legitimate independent routes.
The protocol fixes common representation, not shared critical
arithmetic. A successful process exit, a count or a hash by itself
does not establish FP. Conversely, once the complete stated
identities and coverage are verified, Sections 2–6 prove that
their output is the actual model and its full rational collision
locus. The finite computation need not and does not search
infinitely many values of \(t\).

## 7. The actual normalization and every rational fibre

By (4)–(5) the affine domain
\[
 B_i=K[t,W]/(R_i)
\]
has function field exactly \(L^{M_i}\), with its specified
parameter \(t\) and coordinate \(w_{\mathcal F_i}\).
Let \(Y_i\) be the actual C269 smooth projective curve with this
field, and let \(Y_i^{\rm aff}\) be its inverse image of
\(\mathbb A^1_K\) under its finite map to \(\mathbb P^1_K\).
Since the coordinate is integral over \(K[t]\), it is regular
on this finite open. Its coordinate ring is the integral closure
of \(K[t]\) in \(L^{M_i}\). This ring is also the integral closure
of \(B_i\): integrality in either direction follows from
\(K[t]\subset B_i\), with \(B_i\) integral over \(K[t]\).
It is finite over \(B_i\), since it is finite over \(K[t]\).
Thus \(Y_i^{\rm aff}\) is the affine normalization of \(R_i=0\).

The whole \(Y_i\) is the smooth projective function-field model,
equivalently the normalization of the projective closure of
that integral affine curve. It is not the affine normalization
alone. The same function field and the same \(t\) identify the
cover, rather than only the underlying abstract curve.
C269 therefore gives degree fifteen, exact constants \(K\),
geometric integrality, genus three, partitions
\(5^3,3^5,1\,7^2\) at \(0,1,\infty\), and no other branch
points. Its unique unramified geometric point above infinity
is \(K\)-rational. The covers remain conjugate and geometrically
nonisomorphic over the fixed \(t\)-line; no conclusion about
descent of the bare abstract curves is being added.

For clarity, equality with the normalization away from \(D_i=0\)
has a direct algebraic proof. Put
\[
 A_i=K[t,1/D_i],\qquad C_i=A_i[w_{\mathcal F_i}].
\]
The basis \(1,w,\ldots,w^{14}\) has trace Gram determinant \(D_i\),
a unit of \(A_i\). If \(x\in L^{M_i}\) is integral over \(A_i\),
then each \(xw^j\) is integral. Its trace is both integral over
\(A_i\) and in \(K(t)\); the integrally closed ring \(A_i\)
therefore contains that trace. Write \(x=\sum_{\ell=0}^{14}
x_\ell w^\ell\) over \(K(t)\). The equations
\[
 \operatorname{Tr}(xw^j)
   =\sum_{\ell=0}^{14}x_\ell\operatorname{Tr}(w^{j+\ell})
 \quad(0\le j\le14)
\]
and the invertible Gram matrix imply every \(x_\ell\in A_i\).
Thus \(C_i\) is the entire integral closure. The discriminant-unit
coordinate algebra is consequently already the normal finite
étale model on this open; the trace argument proves the equality
without needing a new general normality theorem.

It follows for every rational \(\eta\notin\{0,1\}\cup E_{\rm nb}\) that
\[
 \{w\in K:R_i(\eta,w)=0\}\ \longleftrightarrow\
                         Y_{i,\eta}(K)                  \tag{23}
\]
is a bijection, induced by the actual coordinate. A point of the
affine fibre over \(K\) is exactly evaluation \(W\mapsto w\in K\);
the discriminant is nonzero there, so the fibre is separable.
No irreducibility of the original specialized septic is required.

At any \(\eta\in E_{\rm nb}\), a \(K\)-rational normalized point still
gives a \(K\)-root of \(R_i(\eta,W)\). The converse is asserted
only if that affine point has a \(K\)-rational lift to the
normalization. A raw root can merge branches and need not
supply such a lift. Unless a separate complete exceptional
branch calculation is certified, the exact criterion remains
the normalized fibre criterion of C269, restated next. This
retains every rational nonbranch parameter; it does not remove
an exceptional parameter from the universal theorem.

For every rational \(\eta\ne0,1\), including a reducible septic,
let \(N_\eta\) be its actual splitting field and \(D_\eta\) its
faithful seven-root group. The specialized nonzero Vandermonde
in (9) gives \(K\subset N_\eta\), so the actual image of \(G_K\)
is \(D_\eta^0=D_\eta\cap A_7\). With a compatible oriented
labelling, the geometric fibre of \(Y_i\) is the complete class
\(\mathcal C_i\), on which \(D_\eta^0\) acts by conjugation.
Hence, exactly as in C269,
\[
 Y_{i,\eta}(K)\ne\varnothing
 \ \Longleftrightarrow\
 D_\eta^0\subseteq aM_i a^{-1}
 \text{ for some }a\in A_7.                              \tag{24}
\]
This is the full normalized-fibre statement at collisions too.

The degree-eight maps from \(X_K\) and the joint incidence
also remain literal. Inside the same \(L\),
\[
 L^{M_0}L^{M_1}=L^{H_0},\qquad H_0=H\cap A_7.
\]
Thus \(X_K\) is the normalization of the degree-120 image
component of the joint map into \(Y_0\times_{\mathbb P^1}Y_1\),
not of the entire degree-225 product. The other component
has degree 105. If \(\mathcal I\subset\mathcal C_0\times
\mathcal C_1\) is the complete 120-point incidence orbit,
then for any actual odd \(d\in D_\eta\), the set \(X_\eta(\mathbb Q)\)
is in bijection with the pairs \((P_0,P_1)\in\mathcal I\)
fixed by every element of \(D_\eta^0\) and satisfying
\[
       (dP_1d^{-1},dP_0d^{-1})=(P_0,P_1).                 \tag{25}
\]
Such odd elements exist because the restriction onto
\(\operatorname{Gal}(K/\mathbb Q)\) is surjective.
On the \(D_\eta^0\)-fixed pairs this swap is an involution:
its square is conjugation by \(d^2\in D_\eta^0\).
Replacing \(d\) by another odd lift changes it by an element
of \(D_\eta^0\) and hence leaves this action unchanged on
that fixed set. These assertions are not made on all 225 pairs.
The structural multiplier \(j\mapsto3j\) is not automatically
the actual specialization element \(d\). Neither two arbitrary
marginal points nor two raw coordinate roots at a collision
replace incidence and actual descent.

## 8. The complete signed Fermat and six-system application

First take every signed integer triple with
\[
 xyz\ne0,\qquad \gcd(|x|,|y|,|z|)=1,\qquad x^5+y^3=z^7,
 \qquad \eta=x^5/z^7.
\]
Then \(\eta\ne0,1\). The full dichotomy retained in C269 gives
the actual original septic group \(D_\eta=S_7\) or a full
conjugate of \(H=\operatorname{AGL}(1,7)\).
For \(S_7\), its even subgroup is \(A_7\), which cannot lie
in a subgroup of order 168. For a full affine group its even
part is a conjugate of \(H_0\), and the complete C268 fixed-set
calculation gives one fixed point in each class. Therefore all
of the following are equivalent, as in the entire C269:
\[
 \begin{gathered}
 Y_{0,\eta}(K)\ne\varnothing,\qquad
 Y_{1,\eta}(K)\ne\varnothing,\qquad X_\eta(\mathbb Q)\ne\varnothing,\\
 D_\eta\text{ is a full affine root group},\qquad
 D_\eta\text{ is solvable},\qquad
 \exists b\in\{1,\ldots,6\},\ n\in\mathbb Z^6:\ S_b(x,y,z,n).
 \end{gathered}                                                        \tag{26}
\]
When they hold, each smaller fibre and the rational \(X\)-fibre
has exactly one rational point over its stated field, and \(b\)
is unique. The two smaller points are an incident pair with the
actual descent property (25). The singleton count is a count of
structures on the seven original roots, not a count of equipped
generators or integer coordinate tuples.

For \(\eta\notin E_{\rm nb}\), each of the first two conditions in (26)
can be replaced by the existence of a \(K\)-root of its explicit
polynomial \(R_i(\eta,W)\), using (23). The root is then unique
when the affine conditions hold. For \(\eta\in E_{\rm nb}\), (26)
continues to hold literally with normalized fibres, and a
coordinate formulation must include a \(K\)-rational lift to
the normalization. No exceptional \(\eta\) is excluded from
the Fermat theorem. In particular, if the separately verified
nonbranch collision set is empty, the established simple-root
dictionary (23) applies at every rational nonbranch parameter.
Otherwise the normalized-fibre criterion remains in force
pending any separate exceptional analysis. The proof makes
no prediction about the actual collision set.

We give the full meaning of the last condition and its reverse
to make clear that no coordinate or sign condition was weakened.
For every \(b=1,\ldots,6\), choose any radical \(\theta_b\) in a
fixed algebraic closure with \(\theta_b^7=3\cdot5^b\), and put
\[
 F_b=\mathbb Q(\theta_b),\quad
 m_i=\lfloor bi/7\rfloor,\quad w_i=\theta_b^i/5^{m_i}
 \quad(0\le i\le6).
\]
These degree-seven fields and their maximal orders have the
full unconditional C240/C239 properties. The radical is not
identified with an original root of \(g=\Phi-\eta\).
For arbitrary integer \(z\) and \(n_1,\ldots,n_6\), including
negative and zero coordinates, define
\[
 \gamma=5z+\sum_{i=1}^6n_iw_i,\qquad a_0=5z,\quad a_i=n_i\ (i\ge1).
\]
Its complete integer multiplication matrix \(Q=Q_b(z,n)\)
has rows \(k\) and columns \(j\) in \(\{0,\ldots,6\}\):
\[
 Q_{k,j}=a_i3^q5^{\,bq+m_k-m_i-m_j},\quad
 i=(k-j)\bmod7\in\{0,\ldots,6\},\quad q=(i+j-k)/7.          \tag{27}
\]
Every one of the 49 entries is specified by this formula.
It follows from
\(w_iw_j=3^q5^{bq+m_k-m_i-m_j}w_k\), where
\(q=\lfloor(i+j)/7\rfloor\), \(k=i+j-7q\); the exponent of
five is zero or one. Thus \(\Lambda_b=\sum\mathbb Zw_i\)
is a ring, including the proper suborder when \(b=6\).

Write
\[
 \det(VI-Q)=V^7+c_1V^6+\cdots+c_7.
\]
On the domain \(xyz\ne0\), \(\gcd(|x|,|y|,|z|)=1\), without
assuming Fermat, the full system \(S_b\) is exactly
\[
 \begin{gathered}
 c_1=-35z,\quad c_2=315z^2,\quad c_3=c_4=c_5=c_6=0,\\
 \det Q=15^6x^5,\qquad \det(15zI-Q)=15^6y^3.              \tag{28}
 \end{gathered}
\]
The same \(Q\) and the same \(\gamma\) occur in both norms.
No higher coefficient or norm is replaced by a necessary
congruence. Determinants mean their full signed permutation
sums; coefficients are the signed sums of all principal minors,
with the empty determinant one. Thus (27)–(28) are finite
integer polynomial definitions for every coordinate tuple.

Equivalently the first six coefficient equations are the six
trace equations with right sides
\[
 (35z,\ 595z^2,\ 9800z^3,\ 155575z^4,\
          2358125z^5,\ 33528250z^6).
                                                                    \tag{29}
\]
Each trace is the full cyclic index sum of entries of \(Q\).
Newton identities in characteristic zero give both directions.
In particular the second trace gives
\[
                  n_1n_6+n_2n_5+n_3n_4=2z^2,
\]
which does not replace any other equation.

The reverse implication of C240 is applied **before** invoking
any Fermat, group or local necessity. From (28) the characteristic
polynomial is
\[
 P_{x,z}(V)=V^7-35zV^6+315z^2V^5-15^6x^5.                \tag{30}
\]
Evaluate this characteristic polynomial, without requiring
minimality:
\[
 15^6y^3=\det(15zI-Q)=P_{x,z}(15z)=15^6(z^7-x^5).
\]
Thus both norms first give \(x^5+y^3=z^7\).
If \(\gamma\) were rational, its trace would force \(\gamma=5z\),
whose second trace is \(175z^2\), contradicting \(595z^2\)
because \(z\ne0\). A nonrational element of the prime-degree
field \(F_b\) generates that field, by the degree tower formula.
Thus (30) is its minimal polynomial.
Now put \(\alpha=\gamma/(15z)\). The full scaling identity
\[
 P_{x,z}(V)=\frac{(15z)^7}{15}
                     g\!\left(\frac V{15z}\right)         \tag{31}
\]
proves \(g(\alpha)=0\) and \(\mathbb Q(\alpha)=F_b\).

The actual normal closure of \(F_b\) is
\(N_b=\mathbb Q(\zeta_7,\theta_b)\), of degree 42, by C240.
Since \(\alpha\) generates that actual field, its conjugates
generate the same splitting field \(N_b\). The map from a
conjugate of \(\theta_b\) to the corresponding conjugate of
\(\alpha\) is well-defined and bijective: both sets parametrize
the embeddings of \(F_b\). Through this bijection the full
affine radical-root action is the original seven-root action.
Thus (28) gives the actual affine group of the recovered \(g\);
it does not merely construct an abstract group of order 42.
This is the reverse step needed before (26) can be applied.

Conversely, the full C240 forward statement transports any
original affine root-field embedding or isomorphism to its
unique \(b\) and any chosen radical presentation \(F_b\).
The equipped \(\alpha\in F_b\) generates it. Then
\(\gamma=15z\alpha\) satisfies the monic (30), is integral,
and has trace \(35z\); its characteristic polynomial is (30).
The two signed norms are exactly those of (28), by its constant
coefficient and its value at \(15z\). The integral trace slice
gives unique \(n_1,\ldots,n_6\). Consequently, for each fixed
presentation \(F_b\), the maps
\[
                 \alpha=\gamma/(15z),\qquad\gamma=15z\alpha
                                                                    \tag{32}
\]
give the complete C240 equipped bijection between \(S_b\)
tuples and the tuples including such a generating original
root. Every original embedding is retained by transport to
the corresponding conjugate radical field, and every chosen
radical is allowed. No restriction to a real radical or
nonnegative coordinate is imposed.

Accordingly, for arbitrary signed primitive nonzero \(x,y,z\),
existence of \(b,n\) satisfying (28) is equivalent to Fermat
together with either normalized-fibre condition of (26).
It is an existential assertion over all six fields and all
integer coordinates, not an assertion that a fixed tuple
must occur or that any rational point yields Fermat. The
unique \(b\) comes from the inherited pairwise nonisomorphism
and actual-field classification. Failure for only one of
the six presentations is not an affine exclusion.

The exceptional integral trace condition is retained in both
directions. For \(b\le5\), \(\Lambda_b=\mathcal O_b\); for \(b=6\)
the maximal basis is \(w_0,\ldots,w_5,\kappa\), with
\[
 \kappa=(5w_0+4w_1+2w_2+w_3+4w_4+2w_5+w_6)/7.
\]
Here \([\mathcal O_6:\Lambda_6]=7\). If
\(\gamma=\sum_{i=0}^5q_iw_i+q_6\kappa\) has trace \(35z\),
then \(7q_0+5q_6=35z\), so \(q_6=7n_6\). Expansion gives
\[
 \begin{split}
 q_0&=5z-5n_6,\qquad q_6=7n_6,\\
 (q_1,q_2,q_3,q_4,q_5)
   &=(n_1-4n_6,n_2-2n_6,n_3-n_6,n_4-4n_6,n_5-2n_6).
 \end{split}                                                        \tag{33}
\]
Conversely these equations for any signed integer \(n\)
give an integral element in the maximal order with that
trace. Given maximal coordinates in the trace slice, the
inverse is \(n_6=q_6/7\) and the five reverse additions in
(33). The trace condition, not an incorrect assertion of
maximality of \(\Lambda_6\), removes the extra coset.

All remaining inherited necessities keep their full scope.
After the reverse above has recovered Fermat, every \(S_b\)
tuple has
\[
 30\mid z,\qquad \gcd(xy,105)=1.
\]
At three the exact necessary coordinate pattern is
\(3\nmid n_6\) and \(3\mid n_1,\ldots,n_5\). At five it is
\(5\nmid n_{i_b}\) and \(5\mid n_j\) for every other \(j\),
where
\[
 (i_1,i_2,i_3,i_4,i_5,i_6)=(6,3,2,5,4,1).
\]
Given \(30\mid z\), each respective pattern is equivalent
to \(v_p(\gamma)=6/7\) in its degree-seven totally ramified
completion, with \(v_p(p)=1\); it is not asserted to exhaust
all higher congruences of the full system. Zero coefficients
and arbitrarily large positive valuations are included.

The maximal discriminants and power-basis indices remain
\[
 \begin{array}{c|c|c}
 b&\operatorname{Disc}(\mathcal O_b)&
                  [\mathcal O_b:\mathbb Z[\theta_b]]\\ \hline
 1,\ldots,5&-3^6\,5^6\,7^7&5^{3(b-1)}\\
 6&-3^6\,5^6\,7^5&7\,5^{15}.
 \end{array}
\]
At seven the former local algebra is a degree-seven field
with \(e=7,f=1\); the latter is
\(\mathbb Q_7\times\mathbb Q_7(\xi_7)\), with degrees one
and six. These are unconditional facts about the six fields.

For any realized original affine input, the intrinsic
translation group \(U\) has order seven,
\(N^U=\mathbb Q(\zeta_7)\) as actual subfields, and conjugation
on \(U\) is the cyclotomic character for every automorphism
and every element of \(U\). At each \(p=3,5\), for any local
embedding and any original root, its local root field is
\(\mathbb Q_p(\beta_p)\), \(\beta_p^7=p\), of degree seven
and \(e=7,f=1\). Its actual normal closure is
\(\mathbb Q_p(\beta_p,\iota(\zeta_7))\), of degree 42 and
\(e=7,f=6\), with full decomposition group and inertia \(U\).
Both \(N\) and its sextic quotient have one prime there;
the sextic completion is unramified. The locally constructed
\(\beta_p\) need not be global. The original \(N\) is unramified
outside \(3,5,7\) and its quotient outside seven.

Both original local-seven branches are retained, separately
from the new coordinate-collision issue.

* If \(7\nmid z\), the original \(x,y,z\) are seven-adic
  units. Choose \(t_0\in\{2,\ldots,6\}\) congruent to
  \(\eta=x^5/z^7\) modulo seven, and set \(h_0=\Phi(t_0)-\eta\).
* If \(7\mid z\), put \(r=v_7(z)\ge1\), \(u_0=7^{7r}\eta\),
  \[
  P_7(V)=15V^7-35\,7^rV^6+21\,7^{2r}V^5-u_0.
  \]
  Choose \(t_0\in\{1,\ldots,6\}\) congruent to \(u_0\)
  modulo seven, and set \(h_0=P_7(t_0)\).

In either branch, nonzero \(h_0\) of valuation one gives
maximal discriminant exponent seven and \(b\le5\). Nonzero
\(h_0\) of valuation at least two, or **separately \(h_0=0\)**,
gives exponent five and \(b=6\). Zero is not assigned a
finite valuation. These are original local-field tests;
they are neither the branch fibres \(0,1,\infty\) nor the
new exceptional raw-coordinate set \(E_{\rm nb}\). None is discarded
because another kind of zero has been considered.

Finally, for every positive primitive solution
\(A^3+B^5=C^7\), substitute \(x=B,y=A,z=C\). Then
\(\eta=B^5/C^7\in(0,1)\), and all of (23)–(33), with the
stated collision distinction, hold at every height.
The same equipped bijection, unique \(b\), every embedding,
both norms, both local patterns and both zero-inclusive
local-seven branches remain. The generator coordinates
are arbitrary signed integers even in this positive case.

## 9. What the completed finite output would establish

The new coordinate is primitive for the actual field, and
Sections 3–6 give a finite exact contract recovering its
whole defining polynomial and every rational collision.
After FP is verified, the complete output is an effective
equation with its actual parameter map for each existing
genus-three cover. Sections 7–8 give its precise point
interpretation and retain the full earlier universal scope.
No exceptional-fibre calculation is assumed unless separately
present in the certified output; normalization keeps the
universal statement valid regardless.

This supplies a model, not a canonical plane quartic or a
rational-point census. It gives no effective point-height
bound, field occurrence, Fermat solution, affine exclusion,
whole-signature theorem, Faltings application, GRH hypothesis,
formal/E3/E4/E5 promotion or Beal verdict. In particular
finitely many exact algebraic identities establish the
explicit model only through the proved degree, valuation,
Galois and normalization arguments above.
