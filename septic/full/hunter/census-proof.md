# The finite field classification

**Proposition.** Let $K$ be a degree-seven number field with signature $(1,3)$, unramified outside $3,5,7$. At 2 suppose its algebra is unramified with residue degrees $(1,2,4)$ or $(1,3,3)$. Suppose its local algebras at $3,5,7$ are among the products derived in `local-types.md`. Then $K$ is isomorphic to a field defined by one of

$$T^7-3^a5\quad(1\leq a\leq6),\qquad T^7-483T^2+3955T-3945.$$

We prove containment by constructing a generator in an explicitly enumerable set for every such $K$, then checking the local isomorphisms of its possible fields. This use of Hunter searching follows the approach of Piet Hein Casper Putz, *Enumeration of local and global étale algebras applied to generalized Fermat equations* (doctoral thesis, 2024), Chapter 3, Theorem 3.50. The following construction supplies the arithmetic needed for the proposition. [Putz's thesis and chapter files](https://research.vu.nl/en/publications/enumeration-of-local-and-global-%C3%A9tale-algebras-applied-to-general/)

## An integral generator in the search region

Let $D_K=-d$. The sign follows from the signature. The valuations computed on maximal local bases give $d=3^a5^b7^c$ with $a\in\{2,4,6\}, b\in\{4,6\}, c\in\{5,7\}$. This gives twelve discriminants. Use the real Euclidean Minkowski embedding whose real coordinates for each complex embedding pair are $\sqrt2\operatorname{Re}$ and $\sqrt2\operatorname{Im}$. The square norm of an algebraic integer is $T_2=\sum_{i=1}^7|\theta_i|^2$, and the covolume of $\mathcal O_K$ is $\sqrt d$. The vector for 1 is primitive (a rational algebraic integer is in $\mathbb Z$) and has length $\sqrt7$. Its orthogonal projection to the complement, applied to the full lattice, has rank six and covolume $\sqrt{d/7}$, by extending 1 to a basis and computing volume. The dimension-six Hermite constant $\gamma_6=(64/3)^{1/6}$ supplies a nonzero projected vector of square norm at most $(64d/21)^{1/6}$. The value of the constant appears on p. 26 of Jaquet-Chiffelle. [Annales de l'Institut Fourier 43 (1993), 21–55](https://doi.org/10.5802/aif.1320)

Lift this vector to $\theta\in\mathcal O_K$. It is nonrational and hence generates $K$ because 7 is prime. Translation by a rational integer preserves its projection and changes its trace by a multiple of 7. Translation and negation put its trace in $\{0,-1,-2,-3\}$. Write

$$f(T)=T^7+a_1T^6+a_2T^5+a_3T^4+a_4T^3+a_5T^2+a_6T+n,\quad a_1=\tau=-\operatorname{Tr}\theta.$$

If $\tau=0$, choose the sign so that $s_3\geq0$, where $s_k=\sum_i\theta_i^k$. Negation preserves trace zero, squared length and the generated field. Both signs of $n$ are searched after this normalization. Restoring the component parallel to 1 gives

$$T_2\leq H=\tau^2/7+(64d/21)^{1/6}.$$

Let $Q=2^{-64}\lceil2^{64}H\rceil$. `bounds.py` checks the defining pair of sixth-power comparisons for $Q$ by rational arithmetic. The nonzero integer $N=|n|$ is bounded by the geometric–quadratic mean applied to $|r-\theta_i|$, with $r=0$. The same argument at $r=-1,1$ bounds the evaluations,

$$|f(r)|\leq E_r=\left\lfloor\left((Q+2r\tau+7r^2)/7\right)^{7/2}\right\rfloor,\qquad 1\leq N\leq E_0.$$

Each $E_r$ is checked by exact integer square root of the rational seventh power. The trace divisibilities below leave 30 pairs $(d,\tau)$. Summing their $E_0$ gives 173,175 positive norms. Every admissible field has a generator in this normalized search region.

For example, let $\alpha=\sqrt[7]{15}$ and $\theta=-(\alpha+\alpha^3)$. Its minimal polynomial is $T^7+105T^4+105T^2+1575T+3390$, its trace is zero, and $s_3=-315$. The field discriminant is $-3^6 5^6 7^7$. The cross terms in the squared lengths sum to zero over the seven embeddings, giving $T_2=7(15^{2/7}+15^{6/7})<98$, since $15^2<3^7$ and $15^6<11^7$. The inequality $21\cdot98^6<64\cdot 3^6 5^6 7^7$ puts this generator within the length bound. The sign choice retains $-\theta$, whose polynomial $T^7-105T^4-105T^2+1575T-3390$ occurs in context 667 of `reference-roster.txt.gz`.

## Exact power-sum bounds

Fix $Q,N$. The compact relaxed domain $y_i=|\theta_i|^2>0$, $\prod y_i=N^2$, $\sum y_i\leq Q$ contains every admissible tuple. For $k=-2,-1,3,4,5,6$ put $\alpha=k/2$. We maximize $\sum y_i^\alpha$. Equality in the arithmetic–geometric mean when $N^2=(Q/7)^7$ forces $y_i=Q/7$. Otherwise a maximum lies on $\sum y_i=Q$. Indeed, an interior stationary point for the product constraint has all $y_i$ equal, and this is a strict minimum under a nonconstant product-preserving perturbation. On the boundary the two constraint gradients are independent unless all coordinates are equal. Lagrange multipliers give $\alpha y^\alpha=\lambda y+\mu$ for each coordinate. Its difference from the right hand side has second derivative $\alpha^2(\alpha-1)y^{\alpha-2}$ of constant nonzero sign, so there are at most two positive coordinate values. For each multiplicity $1\leq m\leq6$ of the smaller value $w$, set $v=(Q-mw)/(7-m)$ and solve

$$w^m v^{7-m}=N^2,\qquad 0<w\leq Q/7.$$

The left side increases strictly before $Q/7$, giving a unique smaller solution. The envelope $m w^{k/2}+(7-m)v^{k/2}$ decreases there, as is seen by differentiating. Multiplying by $C_k=N^{-k}$ for $k<0$ and by $C_k=1$ otherwise, evaluate each envelope at an exact positive dyadic lower bound for $7w/Q$ converted back to $w$. Its floor bounds the integer $|C_k s_k|$. The maximum of the six floors gives $B_k$. The program `moments.cpp` finds the lower bound by rational bisection. Rational powers of even degree are compared by integer products. For an odd power the expression has form $A\sqrt w+B\sqrt v$ with positive rational $A,B$. Comparing with a nonnegative integer $t$ uses $s=t^2-A^2w-B^2v$ and $s^2-4A^2B^2wv$, with the sign of $s$ checked before squaring. Every row of the stored envelope is rederived by `bounds.py`, including each of the 1,039,050 multiplicity choices. The independent checker receives only a lower root witness and tests the product bound and all six rational or squared-radical inequalities itself, giving 6,234,300 exact comparisons.

Further inequalities shorten the search. Write $\theta_i=x_i+iy_i$ and put $S=T_2$. Cauchy's inequality gives $2s_1^2/7-S\leq s_2\leq S$. Also

$$\sum_i (x_i^2-3y_i^2)^2=s_4+8\sum_i y_i^4\leq s_4+(S-s_2)^2.$$

Here conjugate pairs imply $2\sum y_i^4\leq(\sum y_i^2)^2$. Applying Cauchy to $s_3=\sum_i x_i(x_i^2-3y_i^2)$ gives

$$s_4\geq-(Q-s_2)^2,\qquad s_4\geq 2s_3^2/(Q+s_2)-(Q-s_2)^2.$$

Replacing $S$ by $Q\geq S\geq|s_2|$ weakens both inequalities. If $Q+s_2=0$, then all real parts vanish. A real embedding would then send $\theta$ to zero, contradicting $N>0$. Reciprocal elementary symmetric functions and Cauchy yield

$$|a_6|=|n s_{-1}|\leq B_{-1},\qquad |a_6^2-2a_5n|=|n^2s_{-2}|\leq B_{-2},\qquad |a_6|\leq Q^3/49.$$

For the last bound, writing $r_i=|\theta_i|$, $e_6(r)^2\leq7e_6(r_i^2)\leq49(Q/7)^6$. The second inequality follows by averaging pairs at fixed sum, or from the elementary symmetric mean inequality. The two evaluation inequalities for $f(\pm1)$ keep both endpoints. Newton's identity $s_k=-\sum_{i=1}^{k-1}a_i s_{k-i}-k a_k$ converts these restrictions into closed integer intervals. For $a_6$ the reciprocal square condition can leave two closed intervals; the programs retain both. The precondition $2na_5\geq-B_{-2}$ is applied with the direction reversed for negative $n$.

## Integral local images

For each product at $p$ in `models.json`, use the maximal bases of `local-types.md`. If $u,t$ are tower generators with monic defining polynomials $q(u),g(u,t)$ and $\alpha=\sum b_{ij}u^it^j$, then the universal characteristic polynomial of $\alpha$ is

$$\operatorname{Res}_u\bigl(q,\operatorname{Res}_t(g,T-\alpha)\bigr).$$

Its coefficients are integral polynomials in the coordinates $b_{ij}$. Reduce them modulo $8,9,5,7$ respectively and evaluate all residue coordinates. At 2 use the full grid $8^{ef}$ per factor. At 5 and 7 a coordinate absent from the reduced symbolic polynomial is irrelevant. At 3, if all coefficient derivatives in a coordinate vanish modulo 3, translation of the coordinate by 3 leaves the polynomial unchanged modulo 9 by the integral Taylor formula. Use period 3 there and 9 otherwise. Products multiply characteristic polynomials, with all combinations of factor images retained. Taking unions with fixed discriminant exponent gives the following row counts, in coefficient order $a_1,\ldots,a_6,n$.

| $p$ | discriminant exponent | modulus | rows |
|---|---:|---:|---:|
|2|0|8|199728|
|3|2|9|3942|
|3|4|9|15426|
|3|6|9|17766|
|5|4|5|155|
|5|6|5|25|
|7|5|7|133|
|7|7|7|7|

`local_images.py` constructs all these symbolic polynomials and tests that every resulting row is present in `parameters.json.gz`. In this instance the sets agree. It verifies the recorded global divisors coefficient by coefficient on the full sets and checks the product of those divisors over the four distinct primes. For $v_7(d)=7$ the first six coefficients are multiples of 7, forcing $\tau=0$. This explains the reduction from 48 to 30 trace/discriminant pairs. The groups, exponents, moduli, component dimensions, jobs and allowed traces are checked explicitly. The search assigns $\tau,n,a_2,a_3,a_4,a_5,a_6$ in this order. A candidate residue is retained only if it extends a surviving whole row at each prime. The simultaneous residues have period $8\cdot9\cdot5\cdot7=2520$. Induction on the assigned coordinates shows the previously constructed generator remains among the possibilities at every stage.

Machine integer bounds can be checked directly on the same input. The six stored moment caps in order $-2,-1,3,4,5,6$ are less than $2^{31},2^{17},2^{12},2^{15},2^{19},2^{23}$, respectively. Also $Q<176$ and $N<78000$. Newton's formulas bound the absolute values of $a_2,a_3,a_4,a_5,a_6$ by $2^7,2^{11},2^{15},2^{19},2^{17}$, respectively (strict in each case). For example $5|a_5|<2^{19}+3\cdot2^{15}+2^7\cdot2^{12}+176\cdot2^{11}+3\cdot2^{15}$. Even the unrestricted Newton interval numerators have absolute value below $2^{37}$, and rational products involving $Q$ and discriminants use arbitrary precision. Per fixed $(\tau,n)$ the local images have at most 16 rows modulo 5 and 6 modulo 7. The Chinese remainder theorem then bounds the number of terminal pairs in each full block of 96 positive norms with both signs by

$$192\cdot16\cdot6\prod_{j\in\{8,12,16,20,18\}}\left\lceil 2^j/35\right\rceil=7{,}313{,}173{,}218{,}105{,}753{,}600<2^{63}.$$

`local_images.py` verifies those maxima. The signed 128-bit intermediate weighted sums fit too: fewer than $2^{74}$ tuples occur at a fixed signed norm even ignoring congruences, and each summand of total degree at most two in $a_5,a_6$ has absolute value below $2^{38}$. For cumulative moment sums on intervals, a period $M\leq2520$ and at most $2^{20}$ periods give a bound below $2^{102}$ by summing $1,t,t^2$ over complete arithmetic progressions. Integer square roots, floors and ceilings include ties and negative interval endpoints as appropriate.

## Sieve and exact discriminants

An irreducible generating polynomial satisfies $D=\operatorname{disc}f=[\mathcal O_K:\mathbb Z[\theta]]^2D_K$, so $-7D$ is a positive square for every one of the twelve discriminants. The sieve retains zero and square residues and excludes nonsquares. At $p=11,13,17,19,23$ the square character is found from $-7D=7\operatorname{Res}(f,f')$ modulo $p$ by Euclidean polynomial resultants. Translation $T\mapsto T-\tau/7$ preserves $D$ and depresses $f$. At $17,19,23$ scaling $f(T)\mapsto u^{-7}f(uT)$ multiplies $D$ by $u^{-42}$, a square. Seventh powering permutes the residue-field units at these primes, so one bank with constant 1 and another with constant 0 suffice. At $11,13$ all depressed coefficients are traversed. For $a_1=\tau=0,1,2,3$, corresponding to field traces $0,-1,-2,-3$, the re-expanded banks record nonsquares for each joint residue tuple. A bit mask is indexed by the last coefficient. If $a_j=7A_j$ for $j\leq6$, set $R=\operatorname{Res}(f,f'/7)$. Then $D=-7^7R$ and $-7D=7^8R$. Modulo 7, $R=(f'/7)(-n)$, since $f=(T+n)^7$ there. Thus exactly the residues $0,1,2,4$ are retained, including when $7\mid n$.

The independent sieve verifier checks the five banks entry by entry with the matrix of the $p$th-power map on $\mathbb F_p[T]/f$. If $f$ has a multiple root this map has singular determinant, because some iterate kills its nonzero nilradical. Otherwise let $V_{ij}=t_i^j$ be the invertible evaluation matrix at the seven distinct roots. If $M$ is the Frobenius matrix, $VM=PV$ for the permutation $P$ of these roots, and entrywise Frobenius sends $V$ to $PV$. Thus $\det M=\det P=(\det V)^{p-1}=D^{(p-1)/2}$. Multiplication by the quadratic character of $-7$ gives the required classification. The verifier then recovers each mask by direct Horner translation and checks all its bits.

The primary program loops on $a_5$ and intersects all masks on $a_6$. The two terminal coefficients generate 630,020,061,913 pairs satisfying the archimedean and integral local restrictions, before the square-character tests. For primes other than 7 dividing $33263,82861,190747$ further full square-residue tables again retain zero. The primary program calculates the resultant over $\mathbb Z$ with FLINT. Dense fibers use exact interpolation in $a_5,a_6$, justified by the following support bound. The discriminant has weighted degree 42, so $a_5^i a_6^j$ requires $5i+6j\leq42$. At $n=0$, $f=Tg$ and $\operatorname{disc}f=a_6^2\operatorname{disc}g$. The possible coefficients of $a_5^8$ and $a_5^7a_6$ would be divisible by $n$ yet have weight 2 and 1, below 7, so vanish. The remaining 37 positions form a lower set. The polynomials $\binom Xi\binom Yj$ on this set have triangular evaluation matrix with diagonal one at its 37 nonnegative integral nodes. Mixed finite differences give the expansion exactly, valid for every integer pair including both signs. The same support bound applies at normalized nodes $a_5=7X,a_6=7Y$ for $R$. In every case the last operation is a positive, exact integer square test with a checked square-root identity.

`independent/audit.cpp` computes the tail in the reverse order, prescribing $a_6$ before $a_5$ and transposing the joint residue masks. Its modular discriminant is a symbolic specialization of the universal polynomial $\det(s_{i+j})_{0\leq i,j\leq6}$. `independent/symbolic.py` independently derives its 1,103 terms by Newton identities and determinant expansion. At positive candidates the separate checker forms the integer trace matrix afresh and evaluates its determinant by exact fraction-free elimination. The complete square-discriminant roster has 52,966 labelled occurrences and 42,059 distinct polynomials. It is compared as a sorted list of full coefficient vectors in `reference-roster.txt.gz`. The first pass of the principal enumeration does not read that list.

The individual roster counts for $d=3^a5^b7^c$ are as follows. A polynomial arising in two discriminant searches contributes once to each corresponding column entry.

| $(a,b)$ | $c=5$ | $c=7$ |
|---|---:|---:|
|$(2,4)$|2|62|
|$(2,6)$|41|619|
|$(4,4)$|20|365|
|$(4,6)$|327|3,623|
|$(6,4)$|426|4,659|
|$(6,6)$|3,563|39,259|

## Final global and local tests

`fields.py` checks the maximal local bases using multiplication matrices and trace pairings. It then verifies the complete trees in `local-tests.json.gz` for 19 proposed class representatives. To describe the test, fix one defining polynomial $g$ of degree seven, and a local model $B=\prod L_i$. Every image of its generator under an isomorphism belongs to $\prod\mathcal O_{L_i}$ because $g$ is monic. In each complete factor enumerate disks successively in its uniformizer. Translate and scale $g$ on a disk, divide out common content and reduce to the residue field. Every residue class that can contain a root is a zero of this residual polynomial. Enumerate all residue elements and lift each simple root uniquely by Hensel. Expand every multiple-root disk, repeating the test. The complete finite trees end in certified simple lifts or empty disks. The tested centers carry rigorous precision, because an approximate root at derivative valuation $d$ and residual valuation $\geq d+m$ with $m>d$ determines a unique root within $\pi^m$. Exhaustion follows by induction from the first disk over the whole maximal ring.

Every selection of one lifted root per factor gives an algebra map $\mathbb Q_p[T]/g\to B$. Its determinant in the maximal product basis is formed from the coordinates of $1,t,\ldots,t^6$. A nonzero determinant makes this map an isomorphism by equality of dimensions. Writing $d_B=v_p(\operatorname{disc}\mathcal O_B)$ and $D_g=v_p(\operatorname{disc}g)$, the trace determinant identity forces $v_p(\det)=(D_g-d_B)/2$ for every such isomorphism. If this number is negative or nonintegral there is no isomorphism. Otherwise all determinants are tested modulo $p^{1+(D_g-d_B)/2}$ and every root center has at least that many $p$-adic digits in every coordinate. Therefore a zero determinant residue excludes that choice of roots, while a nonzero residue constructs an isomorphism. Exactly seven of the nineteen classes have some isomorphism to a model at every required prime.

The seven surviving class representatives may also be read directly. One is the displayed exceptional polynomial. The six others are $T^7-c$ for $c=15,45,135,75,675,6075$, in that order. Write $t^7=c$. For the first three take $t$ as generator. For the last three take $t^4/5$, $t^4/15$, $t^4/45$, respectively. Their seventh powers are $3^a5$ for $a=1,2,3,4,5,6$ in order. Each target polynomial is Eisenstein at 5. Thus the directions of the embeddings and the names of the fields can be checked without an isomorphism search.

For all 42,059 polynomials `fields.py` uses PARI to test irreducibility over $\mathbb Q$ and compute the maximal-order field discriminant by `nfdisc`. It factors the full absolute polynomial discriminant, proves each prime with `isprime`, multiplies the factors back, and passes the complete set of primes to `nfdisc`. A prime dividing the index of the polynomial order divides that discriminant, so the resulting order is maximal everywhere. Of 41,360 irreducibles, 293 have the target discriminant of at least one of their occurrences. For each the program exhibits an embedding of a member of its list of nineteen into the field, checking its defining polynomial at the image. Every proposed class representative is irreducible of degree seven, so each embedding is an isomorphism. Finally it checks that each of the seven locally admissible classes embeds into a field from the displayed list, again by direct polynomial substitution and irreducibility. This proves the claimed containment irrespective of whether any of these fields arises from an integer solution.
