# Irreducibility of the septic attached to a primitive Fermat solution

**Theorem.** Suppose that $X,Y,Z$ are integers satisfying $XYZ\ne0$, $\gcd(|X|,|Y|,|Z|)=1$ and $X^5+Y^3=Z^7$. Set
$$
  \nu=X^5/Z^7,\qquad \Phi(T)=15T^7-35T^6+21T^5 .
$$
Then $\Phi(T)-\nu$ is irreducible over $\mathbb Q$. In particular its quotient algebra is a number field of degree seven.

The rational map and the investigation of its reducible specializations originate in the work of S. R. Dahmen and S. Siksek. The following proof uses their map, their descent curves and several of their proposed points. The coefficient transformations, field classifications, Mordell–Weil bounds and local obstructions used below have mathematical derivations and executable finite verifications in this supplement. The detailed sections are numbered so that a reader can follow each intermediate proposition from its hypotheses through its proof and its arithmetic. [Dahmen and Siksek, July 2024](https://few.vu.nl/~sdn249/GFE357.pdf) · [Index of the detailed proof](derivations/index.md)

The detailed derivations retain intermediate statements and their original
hypotheses. In particular, the premise $H$ of the early quadratic
transfer is settled in [§133](derivations/quadratic.md#s133), the two
extra third-class discs are settled in [§152](derivations/rational-third.md#s152),
and the first-class cosets are excluded in [§188](derivations/rational-first.md#s188).
The quartic proof ends with the six-disc calculation and square obstruction in
[§§215–216](derivations/quartic-discs.md#s215).

## 1. Possible factorizations

A prime dividing two of $X,Y,Z$ divides the third by the equation. Thus the coordinates are pairwise coprime. Also $\nu\ne0,1$, since $X,Y\ne0$. As $\Phi'(T)=105T^4(T-1)^2$, the septic is separable. The field factors of its quotient algebra correspond to its irreducible factors. Every global field factor contributes at least one local field at 7. The Newton polygons at 7 give the following local degrees, including the case $7\mid Z$.

| Condition | Local degrees over $\mathbb Q_7$ | Possible proper global partition |
|---|---|---|
| $7\mid X$ | $2,5$ | $2+5$ |
| $7\mid Y$ | $3,4$ | $3+4$ |
| $7\nmid XY$ | $7$ or $1,6$ | $1+6$ |

The last column follows by grouping the primitive idempotents of the completed algebra. For the local calculations one may pass from $T$ to $1/T$ since $\nu\ne0$. The reciprocal equation is $\nu V^7-21V^2+35V-15=0$. A Newton side with width equal to the denominator of its slope in lowest terms is irreducible by the ramification-index inequality. The cases of repeated residual factors use the translated polynomials and Hensel lifts proved in the local appendix. Its calculations at 2, 3 and 5, and its treatment of primes away from $2,3,5,7$, give the maximal-order discriminants used in the two field classifications below. Strict increase of $\Phi$ on $\mathbb R$ follows from its derivative and gives exactly one real root. [Local proofs, especially §§107–111](derivations/local.md#s107)

## 2. A quadratic factor

A hypothetical global quadratic factor is imaginary because the septic has one real root and the quintic factor has one. The local profiles imply that the quadratic field is unramified outside $3,5,7$ and ramified at both $5$ and $7$. Its negative squarefree radicand is therefore $-35$ or $-105$. The latter gives discriminant $-420$, contradicting unramifiedness at $2$. Thus $F=\mathbb Q(\theta)$ with $\theta^2=-35$. The integral generator $(1+\theta)/2$ satisfies $x^2-x+9$, which is irreducible modulo $2$ and has distinct roots $0,1$ modulo $3$. Hence $F$ is inert at $2$ and split at $3$. Let $u$ be the image of $T$ in $F$, $v=\bar u$, $a=u+v$, $b=uv$, and $H_j=(u^j-v^j)/(u-v)$. We have $b(u-v)\ne0$. Since $\Phi(u)=\Phi(v)$, the expression $E=15H_7-35H_6+21H_5$ vanishes. The recurrence $H_j=aH_{j-1}-bH_{j-2}$ gives
$$
 (42H_5-35H_6)^2+35(a^2-4b)(a^8-4a^6b+6a^4b^2+9b^4)=84H_5 E.
$$
Consequently the three rational numbers
$$
 A=a^2/b,\qquad B=(42H_5-35H_6)/(b^2(u-v)\theta),
 \qquad G=a(u-v)/(b\theta)
$$
satisfy $B^2=h(A)$, $A(A-4)=-35G^2$, where $h(T)=T^4-4T^3+6T^2+9$. The quotients are rational by conjugation. This transfer allows $a=0$. [Quadratic field and conjugate-root identities, §112](derivations/quadratic.md#s112)

Let $r$ be a root of $h$ and $K=\mathbb Q(r)$. Factorization of $h(A)$ over $K$, including the valuations of the denominator of $A$, transfers every joint solution to one of the curves
$$
  V^2=\lambda U\,h(U)/(U-r),\qquad U=A,\qquad \lambda=-35,7 .
$$
The two curves have the rational origin $(0,0)$. Their Weierstrass models are denoted by $E_2,E_4$, respectively. A Minkowski bound and an exhaustive determination of the units of the quartic field supply the first scalar descent. [The covering and change of model, §§113–118](derivations/quadratic.md#s113)

The elliptic 2-descent uses the common degree-twelve field $L=K(\vartheta)$. Write $Y^2=R_i(X)$ for the monic cubic model of $E_i$ and take $R_4(\vartheta)=0$. The root $\eta=6r^3-20r^2+26r-36-5\vartheta$ of $R_2$ generates the same field and satisfies $R_2'(\eta)=25R_4'(\vartheta)$. The discriminants of $K$ and $L$ are $3024$ and $439022168653824$. Both have class number one and their full unit groups are respectively $C_2\times\mathbb Z$ and $C_2\times\mathbb Z^5$.

For a set $S$ of finite primes of $L$, let $V(S)$ be the subspace of $L^\times/L^{\times 2}$ of classes with even valuation at every finite prime outside $S$. For $E_4$, $S_4=\operatorname{supp}(R_4'(\vartheta))$. For $E_2$, $S_2=\operatorname{supp}(R_2'(\eta))$ is the disjoint union of $S_4$ and the four primes of $L$ above $5$. The spaces $V(S_4)$ and $V(S_2)$ have dimensions $11$ and $15$, respectively. The same norm $N_{L/K}$ to $K^\times/K^{\times 2}$ has kernels of dimensions $5$ and $7$ on these respective domains. [The five-dimensional kernel, §120](derivations/quadratic.md#s120) · [The seven-dimensional kernel and Kummer containment, §125](derivations/quadratic.md#s125-norm-kernel)

Complete local square-class tests and the independent point classes give Kummer images of dimensions $2$ for $E_4$ and $3$ for $E_2$. Neither curve has $K$-rational 2-torsion, so the Mordell–Weil ranks are $2$ and $3$, respectively. [The $E_4$ descent, §§119–121](derivations/quadratic.md#s119) · [The $E_2$ basis, §126](derivations/quadratic.md#s126) · [The $E_2$ rank deduction, §127](derivations/quadratic.md#s127-rank)

For $E_4$ the subgroup generated by the two exhibited points has index prime to 70. Its closure at both places over 5 therefore equals the full closure, using the computed reductions of orders 7 and 128. Of the 448 joint residue classes seven can have equal original $U$-coordinates. The integral expansions and leading-term bounds in §124 leave precisely the origin with rational $U$. For $E_2$ the three exhibited points have index coprime to $11[\bar E_2(\mathbb F_{11^4}):\overline H]$. Thus the subgroup has the full 11-adic closure. Sections 129–131 treat both projective charts of the $U$-map. Integral congruences, Hensel's lemma and the leading forms at the origin leave nine local points compatible with both square conditions. Reduction of the same global coefficient triple modulo $11^2$ at auxiliary good places cuts the nine region labels to the origin and a single inverse pair. Their original coordinates are $0,35/9$. Conversely $(A,B,G)=(0,3,0),(35/9,782/81,1/9)$ give both. The auxiliary-prime search has a finite bound because rejection by any one verified character suffices for each excluded class. [5-adic closure, §§122–124](derivations/quadratic.md#s122) · [11-adic closure and joint sieve, §§128–133](derivations/quadratic.md#s128)

At $A=0$, $v=-u$ gives $u^2=-7/5$ and $\Phi(u)=2401/25$. At $A=35/9$ the two conjugates have the form $t(35\pm\theta)$. The relation $E=0$ reduces to $137200t^4(30t-1)(40310t-1083)=0$, with $t\ne0$. Substitution shows that the only additional nonzero possible value is $495535757310206240323260222/432344158742282808792052775$. The other conjugate pair has $\Phi(u)=0$, excluded because $X\ne0$. Both possible nonzero permitted values have 5-adic valuation $-2$. But $v_5(X^5/Z^7)<0$ implies $5\mid Z$, $5\nmid X$, hence $v_5(\nu)=-7v_5(Z)$. This excludes a quadratic factor. [Endpoint substitutions and valuations, §§112 and 134](derivations/quadratic.md#s134)

In Lean, `QuadraticDescentInputs` takes the
nonrational root in the specified quadratic field and the abscissae allowed by the two
rational equations. `quadratic_parameters_of_descents` checks the change of variables
and derives the two nonzero parameter values. It includes both signs of the imaginary
coordinate and the trace-zero case. The finite replays below still certify the arithmetic
for the auxiliary curves and their local sieves. [Lean proof](../../../formal/BakerBeal.lean)

## 3. A rational root

Suppose $s\in\mathbb Q$ is a root and put $w=sZ$, $\omega^2+\omega+9=0$. Then
$$
 \beta=(Z^2+wZ-3w^2)-w(Z+w)\omega,\qquad
 N(\beta)=\bigl(-Y/(w-Z)\bigr)^3 .
$$
The local profiles imply $3\nmid Z$, $5\nmid YZ$, $7\nmid XY$. Applying the rational-root denominator argument to the homogeneous equation gives $3w\in\mathbb Z$ and $v_p(w)=0$ at $p\mid Z$. The calculation of ideals in $\mathbb Q(\sqrt{-35})$ gives valuation divisible by 3 outside 3. The class group is $C_2$ and its units are $\{\pm1\}$. Thus
$$
 \beta=\alpha(u+v\omega)^3,\qquad
 \alpha\in\{1,9\omega,3\omega^2\},\quad u,v\in\mathbb Q.
$$
Exact substitution and parity eliminate the second class and any witness with $v=0$. Write $S=(Z+w)^2+3w^2$. For the third class, $u/v,S/(3v^3)$ is a point on
$$
 C_3:\quad y^2=76x^6-240x^5+5649x^4-10538x^3+5541x^2-1320x+79564.
$$
For $x=-2$ the original relations force $s=-1/4$, which contradicts the required 5-adic valuation. [Ideal descent and normalization, §§135–137](derivations/rational-third.md#s135)

We include the rational-point calculation for $C_3$. A 2-descent gives a torsion-free Jacobian of rank one. The field of the sextic has discriminant $-24111675$ and class group of order 3. The 2-descent includes the scalar kernel for an even-degree model. Reductions and a nonzero annihilating differential at 19 restrict the points to the discs of the known $(-2,\pm540)$ and two possible extra discs. If $G$ generates the rank-one group abstractly and $2H=[(-2,540)-(-2,-540)]$, write $H=dG$. The parity and reduction calculations give $\gcd(d,2\cdot3\cdot19\cdot97)=1$. Modulo $796176=16\cdot27\cdot19\cdot97$ any rational point supplies one coefficient, used at every place. For the two extra discs its required residues modulo 3 at 13 and 431 are respectively $2,0$ and $0,2$. Both discs are empty. Therefore the only rational points have $x=-2$ and the third class is excluded. [Even-degree descent and local annihilator, §§138–145](derivations/rational-third.md#s138) · [Saturation, common coefficient and census, §§146–153](derivations/rational-third.md#s146)

Every rational root must consequently yield a witness with $\beta=(u+v\omega)^3$. Here $w,u,v\in\mathbb Z$, $uv\ne0$ and $\gcd(Z,w)=\gcd(u,v)=1$, taking gcds of absolute values. The point
$$
 P=(u/v,S/v^3),\qquad C_1:\;y^2=x^6-6x^5+69x^4-38x^3+6x^2-240x+1057
$$
lies in the 3-adic disc above $(2,1)$. Let $I_+$ and $I_-$ be the infinities distinguished by $y/x^3=\pm1$, and $j(P)=[P-I_+]$. The restriction from the original witness, in particular $7\nmid Y$, and the full local descent images force $j(P)\in2J(\mathbb Q)$. An explicit 2-descent gives $J(\mathbb Q)$ torsion-free of rank three. The sextic field here has discriminant $-217005075$ and class group of order 3. The three displayed divisors generate a subgroup of index prime to 30. This suffices for the maps to $J(\mathbb Q)/720J(\mathbb Q)$. Successive reductions at good primes, together with the bad-prime calculation at 5, give the following inclusion on the doubling locus.
$$
 j(P)\in 720J(\mathbb Q)\ \cup\ (2D_1+720J(\mathbb Q)),\qquad 2D_1=[I_--I_+] .
$$
The computations use the full curve modulo the chosen primes and their proper charts. [Transfer and exact rank, §§154–165](derivations/rational-first.md#s154) · [Saturation and Mordell–Weil sieve, §§166–187](derivations/rational-first.md#s166)

Over $\mathbb Z_3$ the two proper charts of $C_1$ form a regular model. Writing $t=x-1$, its special fibre has components $y=\pm t^3$ meeting in $\operatorname{Spec}\mathbb F_3[t]/(t^3)$. Their intersection matrix has rows $(-3,3),(3,-3)$. Raynaud's specialization theorem identifies the group of geometric components of the Néron model with $\mathbb Z/3\mathbb Z$. Its identity component is given by the gluing units $1+t\mathbb F_3[t]/t^3$ over $\mathbb F_3$, of exponent 3. Thus multiplication by 9 kills the finite reduction image. Every point in the disc $(2,1)$ has the same Abel reduction because the Abel map on its smooth locus extends over $\mathbb Z_3$. The gluing unit of the section $(2,\sqrt{1273})$ in that disc is $1-t$ up to inversion. It gives a nonzero identity-component class, whereas $[I_--I_+]$ has nonzero component. Neither possible global coset can specialize to this disc, since $9\mid720$. This contradicts the point forced by the rational root. [Regular model and Néron specialization, §188](derivations/rational-first.md#s188) · [Raynaud, §§8.1–8.2](https://numdam.org/articles/10.1007/BF02684651/)

Lean checks the special-fibre equation and the gluing ring arithmetic. `LinearDisc.no_reduction_data` proves the contradiction with the two global cosets. `LinearDisc.ReductionData` specifies the component sequence, the disc and the opposite infinity on the ambient special-fibre group, and the required coset coverage for the actual Abel point. [Lean proof](../../../formal/BakerBeal.lean)

## 4. A cubic and a quartic factor

The cubic component $L$ has one real embedding. Grouping the local factors at $2,3,5,7$ gives the four possible maximal discriminants $-735,-3675,-6615,-33075$. Projection of the Minkowski lattice perpendicular to $1$, followed by reduction in dimension two, gives a primitive integral generator with trace $0,\pm1$ and squared Euclidean norm less than 122. Enumerating its bounded coefficients and testing maximal orders leaves exactly the two fields $\mathbb Q(\sqrt[3]{35})$ and $\mathbb Q(\sqrt[3]{175})$. For the quartic component $M$, the action on the three pair partitions of its embeddings gives a cubic étale resolvent. The local types and the bounded enumeration of totally real cubic fields exclude a transitive resolvent. The surviving fixed pair partition and local discriminants force a quadratic subfield $F=\mathbb Q(\theta),\theta^2=-35$. [Generator bounds, cubic census and resolvent, §§189–190](derivations/quartic-fields.md#s189)

Write $\omega=(1+\theta)/2$, $d=(7+\theta)/2=\omega+3$. In $F$ the ideal discriminant of the quadratic extension has norm 21. The valuation parities above 3 and 7, $\mathrm{Cl}(F)=C_2$, and $\mathcal O_F^\times=\{\pm1\}$ give eight possible square classes, represented by $\pm d\omega^i,\ \pm\bar d\bar\omega^i$, $i=0,1$. The dyadic calculation leaves $d,\bar d$. The two extensions are conjugate over $\mathbb Q$. We may consequently identify the quartic factor with $M=F(\zeta)$, $\zeta^2=d$. This is an existence assertion for every quartic factor. [Relative discriminant, unit and class-group calculation, §191](derivations/quartic-fields.md#s191)

Let $s$ be the projected image of $T$. The factor map $\mathbb Q[T]\twoheadrightarrow M$ is surjective, so $[\mathbb Q(s):\mathbb Q]=4$. Let $s'$ be its conjugate over $F$, $a=s+s'$, $b=ss'$, and $H_j=(s^j-s'^j)/(s-s')$. We have $b(s-s')\ne0$. If $a=0$ then $\Phi(s)-\Phi(-s)=6s^5(5s^2+7)=0$, contradicting the degree. Section 192 proves that
$$
  (x,y)=\bigl(a^2/b,\ a(42H_5-35H_6)/(\theta b^3)\bigr)
   \in C(F),\qquad C: y^2=x(x-4)h(x).
$$
Its rational function $\rho$, displayed with both charts in §192, satisfies $\rho(x,y)=\nu$ and $x\notin\mathbb Q$. Moreover the reciprocal coordinate $u=1/x$ satisfies
$$
 (1-4u)/d=\big((s-s')/(a\zeta)\big)^2\in F^{\times2}.
$$
Indeed the quotient before squaring is fixed by the nontrivial automorphism of $M/F$. [Transfer, §192](derivations/quartic-fields.md#s192) · [Necessary square, §216](derivations/quartic-discs.md#s216)

The 2-descents on $\operatorname{Jac}(C)$ and its $-35$-twist over $\mathbb Q$ prove ranks 1 and 2, hence rank 3 over $F$. Torsion over $F$ is cyclic of order 10. Section 196 proves that the displayed classes span modulo $2^6$ using all of $J(F)/2J(F)$. Section 198 proves the required coverage modulo 5 and 7 from finite characters on the base curve and twist and from $2D=(D+\sigma D)+(D-\sigma D)$. Together these imply $J(F)=H+2240J(F)$ for the stated explicit subgroup $H$, since $2240=64\cdot5\cdot7$. Section 199 constructs full coordinates on $J(F)/2240J(F)\simeq C_{10}\times C_{2240}^3$. The finite map uses precisely this quotient. [Full local 2-descent images and saturation, §§193–198](derivations/quartic-fields.md#s193) · [Exact quotient coordinates, §199](derivations/quartic-discs.md#s199)

For one global point the reductions at the two primes over 13 and the inert prime over 23 must arise from one coefficient vector in this quotient. Imposing rationality of $\rho$ in both proper charts gives 64 allowed paired states at 13 and 58 initially possible proper residue points at 23. Sections 208–214 handle the zeros, poles, exceptional centres and reductions at infinity in the proper model using exact leading terms and integral tail estimates on the whole residue discs. Applying the common coefficient vector to these local conditions and to the stronger generator constraints leaves precisely six possible proper points at 23. In the reciprocal coordinates $(u,v)=(1/x,y/x^3)$ they are
$$
    (4,\pm6),\quad(9,\pm9),\quad(12,\pm3).
$$
These are residue points in $\mathbb F_{23^2}$, with coordinates in its prime subfield. With $t^2=-35$ in the residue field and basis $(1,t)$, the values of $(1-4u)/d$ at these three pairs are respectively $(9,2),(21,20),(19,17)$. Each is a unit with 264th power $-1$, and each has zero roots among the 529 elements of the residue field. A square root of the unit anywhere in its full local disc would reduce to a square root in the residue field. This contradicts the square forced by the generator. [Common vector and full-disc restrictions, §§200–215](derivations/quartic-discs.md#s200) · [Residual square tests, §216](derivations/quartic-discs.md#s216)

The three proper partitions from §1 have all been excluded. The degree-seven quotient is therefore a field. Every step applies unchanged when a nonzero coordinate has absolute value one. [Final factor argument, §217](derivations/quartic-discs.md#s217)

## 5. General theorems used by the local computations

The local factor counts can be obtained directly from the Newton polygon. If $f(U)=c\prod_j(U-\alpha_j)$ over an algebraic closure of a complete discretely valued field, then for every rational $t$ one has
$$
 \min_i\{v(f_i)+it\}=v(c)+\sum_j\min\{t,v(\alpha_j)\}.
$$
Indeed, the minimum valuation of the coefficients of a product is the sum of those of the factors, since after division by scalars giving minima zero, their residual polynomials have nonzero product. Apply this to $f(t_0 U)$ in an extension containing $t_0$ of valuation $t$. The breakpoints therefore give the root valuations with their multiplicities. Roots of each valuation form a Galois-stable block under the unique extension of the valuation. A root of valuation $m/n$ in lowest terms over a base with value group $\mathbb Z$ has ramification index divisible by $n$. Thus a block of width $n$ and slope $-m/n$ gives one field of ramification index $n$. The local appendix computes all residual refinements when this width test alone is insufficient. Standard local-field facts used there include Hensel's lemma and the discriminant–different formula in a monogenic maximal order. [Serre, *Local Fields*, Chapters II–III](https://doi.org/10.1007/978-1-4757-5673-9)

The elliptic Kummer maps use the usual exact multiplication-by-two sequence. For even-degree hyperelliptic curves the relevant descent map into the norm kernel modulo scalar squares is more delicate. Each application in §§138, 158 and 193 specifies the covering, the rational degree-one divisor or the relevant Weierstrass factors and the resulting kernel of the map on the Jacobian. These applications use Proposition 3.2, Theorem 11.3 and the statements in §12 of Poonen and Schaefer. [Poonen and Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line*](https://math.mit.edu/~poonen/papers/descent.pdf)

The arithmetic with Mumford pairs on an odd-degree model follows Cantor's composition and reduction. A squarefree polynomial of odd degree with leading coefficient $c$ can be made monic over the same field by $x'=cx, y'=c^gy$. A rational point on a smooth proper curve identifies degree-zero rational divisor classes with rational points on the Jacobian. For even-degree models the proofs specify the infinity divisor or the extension across a nonsplit pair and verify the corresponding divisor equivalences. The finite-ring uses of Cantor arithmetic in §§208 and 212 include a lift of the Bézout identity in a finite free algebra, a unit leading coefficient and integral monic divisions. This proves commutation with reduction to the asserted precision. [Cantor, *Computing in the Jacobian of a hyperelliptic curve*](https://doi.org/10.1090/S0025-5718-1987-0866101-0) · [Integral lift, §208](derivations/quartic-discs.md#s208)

The $p$-adic pairing is the abelian logarithm paired with a regular differential. On one smooth residue disc it is the integral of the differential's local expansion from the chosen base point. Additivity gives its value on divisor classes. Its vanishing on a nontorsion class spanning a rank-one group over $\mathbb Q$ implies its vanishing on the whole group. For example, at 19 let a primitive differential have vanishing order $e\le2$ at the reduction. On substituting the integral parameter $t=19s$, the term of degree $e+1$ in its integral has valuation $e+1$. Later terms of degree $n$ have valuation at least $n-v_{19}(n)>e+1$. Strassmann's theorem bounds the zeros on the disc by $e+1$, whether or not its constant term vanishes. This explains the local bounds used for $C_3$. For the inert prime 23 the proofs give the leading terms and convergence bounds for the actual rational function and trace pairing, including nontransverse discs. [Coleman, *Torsion points on curves and p-adic abelian integrals*](https://annals.math.princeton.edu/1985/121-1/p03) · [Siksek, *Explicit Chabauty over number fields*, §§2–3](https://msp.org/ant/2013/7-4/ant-v7-n4-p01-p.pdf)

## 6. Reproducing the arithmetic

From the supplement directory run

```sh
python3 septic/full/irreducibility/check.py
```

The Python invoking the script needs SymPy. The checker uses the installed SageMath interpreter for cypari2 and its PARI library. Set `--sage-python /path/to/python` to select another Python with cypari2. One interpreter containing both sets of packages suffices. The archived runs used Python 3.12, SymPy 1.12 and PARI 2.17.3. The arithmetic runs in an extracted temporary directory and needs no network. Use `--jobs 1` for serial replay. The 106 reader invocations check exact packets by arithmetic and witness checks. Reader 135 tests the polynomial identities used in the written cube descent. A separate fresh computation reconstructs both genus-two sextic fields, verifies maximality, obtains the class and unit groups with `bnfcertify(0)`, and expresses the displayed units in the certified basis. The quartic and degree-twelve BNF groups used by the elliptic calculations are independently reconstructed inside the replay.

The following entries identify the computations used at the ends of the infinite arguments. The stage numbers in the index point to their arithmetic entry names in the command manifest. The verifier checks the entire manifest against the separate list of required reader names and their command and result digests. [Required readers](required-readers.sha256)

| Mathematical assertion | Replayed computations and the coverage proof |
|---|---|
| Full class and unit data in the two elliptic descent fields | Readers 119–120 construct and certify the quartic and degree-twelve fields. Reader 126 verifies the specified classes for the twist. The initial proposed classes and points are treated as candidates and their spanning properties are proved by the norm and local-image calculations. [§119](derivations/quadratic.md#s119) · [§120](derivations/quadratic.md#s120) · [§126](derivations/quadratic.md#s126) |
| The simultaneous rational $A$-set is $\{0,35/9\}$ | Readers 121–124 and 127–133 verify local exclusions, the rank and index inputs, the projective lifts and the finite order-121 character constraints. [§124](derivations/quadratic.md#s124) · [§130](derivations/quadratic.md#s130) · [§133](derivations/quadratic.md#s133) |
| Full unit and class groups in the sextic 2-descents | The separate [field computation](field_data.py) certifies the displayed order and unit data for both fields. The readers at 139, 159 and 160 independently use exact traces, integral arithmetic and finite characters in the global dimensions. [§139](derivations/rational-third.md#s139) · [§159](derivations/rational-first.md#s159) · [§160](derivations/rational-first.md#s160) |
| The two entire extra discs of $C_3$ contain no rational points | The ranks and 19-adic annihilator are verified in readers 137–145. Readers 146–148 and 151–152 check the common coefficient and the two incompatible reductions. [§144](derivations/rational-third.md#s144) · [§152](derivations/rational-third.md#s152) |
| The $C_1$ doubling locus misses the Fermat disc | Readers 155–164 verify the global and local Kummer images, 167–168 verify saturation and 169–187 check the residue restrictions. Reader 188 checks the gluing-ring arithmetic. Raynaud's specialization argument turns the final arithmetic into an exclusion on the whole disc. [§168](derivations/rational-first.md#s168) · [§187](derivations/rational-first.md#s187) · [§188](derivations/rational-first.md#s188) |
| Every quartic component gives the specified absolute field | Readers 189–191 check the complete bounded cubic enumeration, the cubic resolvent test and all eight relative quadratic classes. [§189](derivations/quartic-fields.md#s189) · [§190](derivations/quartic-fields.md#s190) · [§191](derivations/quartic-fields.md#s191) |
| The same global class acts at 13 and 23 | Readers 193–199 check the descent, torsion, finite quotient bases and relations. Readers 200–207 verify point/group maps, retaining the unscaled Abel class at 23. [§198](derivations/quartic-fields.md#s198) · [§199](derivations/quartic-discs.md#s199) · [§207](derivations/quartic-discs.md#s207) |
| Six full quartic-generator discs fail the square test | Readers 208–214 verify proper local expansions, the centre integrals and disc relations. Readers 215 and 216 retain six points and check all $6\cdot529$ candidate roots in the inert residue field. [§208](derivations/quartic-discs.md#s208) · [§213](derivations/quartic-discs.md#s213) · [§215](derivations/quartic-discs.md#s215) · [§216](derivations/quartic-discs.md#s216) |

To inspect the individual programs and certificates, unpack `certificates.tar.xz` into an empty directory and consult `stages.json` there. It gives every command, certificate path and output identity. Five readers dispense with byte-for-byte copies of third-party publications when checking bibliography metadata. Their arithmetic inputs and predicates are identical to the readers run against the full source archive. The drivers compare every mathematical output against its expected value. The proof of coverage, the transfer from rational points to the tested regions and the validity of the infinite local-disc implications are in the linked derivations. The program performs the arithmetic used there. This is a mixed written and exact computational proof.
