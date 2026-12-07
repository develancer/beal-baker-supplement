# Cubic and quartic fields and the quotient of the Jacobian

The section numbers below identify mathematical derivations and the matching finite certificates. Identifiers beginning with C are cross-references. The index gives their section numbers. Each computation is accompanied by the argument relating its finite output to the stated domain.

<a id="s189"></a>

## 189. Cubic factor census

Statements and finite conclusions

**C170.** For EVERY cubic number field L/Q, its maximal-order discriminant belongs
to {-735,-3675,-6615,-33075} if and only if L is Q-isomorphic to one of
Q(theta), theta^3=35, or Q(eta), eta^3=175. There is exactly one
isomorphism class at discriminant -3675, represented by theta^3=35 with
integral basis (1,theta,(1-theta+theta^2)/3), and exactly one at -33075,
represented by eta^3=175 with integral basis (1,eta,eta^2/5).
There are no cubic fields at discriminants -735 or -6615. Both displayed
fields have signature(1,1). Their complete coarse local profiles at
2,3,5,7, with each entry (ramification index,residue degree,local maximal
discriminant exponent), are respectively:

theta^3=35:
  p2: (1,1,0),(1,2,0); p3: (1,1,0),(2,1,1);
  p5: (3,1,2); p7: (3,1,2).
eta^3=175:
  p2: (1,1,0),(1,2,0); p3: (3,1,3);
  p5: (3,1,2); p7: (3,1,2).

Consequently, for EVERY signed x,y,z in Z with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x^5+y^3=z^7, put
g(T)=15T^7-35T^6+21T^5-x^5/z^7 and K=Q[T]/(g).
Then K is either a degree7 field, or a product L x M of number fields
with [L:Q]=3,[M:Q]=4. In the latter case 105 divides y, z is odd,
5 does not divide z, and L is one of the two cubic fields just listed.
These are necessary conditions for a Fermat solution, not existence
or sufficiency statements. Repeated isomorphic local factors are kept
as distinct indexed factors when regrouping the accepted local algebras.

The complete field census uses a proved finite generator bound and
independently checked exact polynomial/order/isomorphism certificates.
This is a working universal E1 theorem. It does not classify quartic
partners, the irreducible-septic branch, all (5,3,7) solutions, or the
Beal conjecture. Finite certificate arithmetic is a separate scope.

**C171.** Let Dset={-735,-3675,-6615,-33075}. For the exactly195375 integer
triples(a,b,c) with -1<=a<=1, -62<=b<=62, -260<=c<=260, set
P=X^3+aX^2+bX+c and delta=Disc(P). Exactly66 of these triples have
delta/D a positive integer square for at least one D inDset; exactly6
of those P are reducible overQ and exactly60 are irreducible.

The fields Q[X]/P for these sixty irreducible polynomials represent
exactly18 Q-isomorphism classes. Among them there are no classes of
maximal-order discriminant -735 or -6615, exactly one of discriminant
-3675 (Q(cuberoot35)), and exactly one of discriminant -33075
(Q(cuberoot175)). The remaining16 classes have discriminants outside
Dset. Every one of the sixty polynomials has an explicit checked
isomorphism to one of the18 certified maximal-order representatives;
distinct representatives are distinguished by field discriminants or
a good-prime splitting witness.

The two target classes have maximal integral bases
(1,theta,(1-theta+theta^2)/3), theta^3=35, and
(1,eta,eta^2/5), eta^3=175, respectively. In each of these displayed
bases the maximal-order algebra modulo2 has exactly4 idempotents.
The corresponding D/49 residues modulo7 are2 and4, respectively.
Both pass the fixed necessary predicates: mod2 idempotent count<8
and nonzero quadratic-residue D/49 modulo7.

This E2 claim concerns only the explicitly bounded polynomial domain
and its exact order/isomorphism arithmetic. It does not assert that
all cubic number fields are covered. That extension requires the
separately reviewed generator bound; the universal Fermat implication
is a separate E1 claim with all its assumptions retained.

### Proof

#### T189 — cubic census and its universal Fermat implication

Working E1 proof. Exact statement: statement.txt. The finite evidence is in
the canonical certificate/checker result once recorded by verification.md.
The bound below was written and independently reviewed BEFORE enumeration.
No field-list claim in the source's Proposition4.3 is an assumption.

##### 1. Domain and decomposition

Throughout the Fermat application, x,y,z are arbitrary signed integers,
xyz!=0, gcd(|x|,|y|,|z|)=1 and x^5+y^3=z^7. Thus the triple is primitive
in Z_p for every prime p, so every accepted local statement applies with
all its hypotheses. In fact two coordinates divisible by a prime would
force the third, and is impossible. Do not drop nonzero, primitive or
signed-domain conditions.

C108 gives separability, at most two number-field components, and the
only necessary degree lists(7),(1,6),(3,4). C169 excludes a rational
root and hence(1,6). Thus either K is a degree7 field or K=L x M with
degrees3,4. This does not prove that either case is realized.

For a product of number fields, tensoring with Q_p gives a product of
their completions. A subproduct L tensor Q_p is a subset of the indexed
whole field factors, and their dimensions sum to3. Factors with isomorphic
abstract fields still have different primitive idempotents: they must not
be collapsed. The complement has dimension4. Trace discriminants of product
maximal orders multiply, so local exponents ADD, with residue-degree factors
already included in the local exponents d_p.

##### 2. Four discriminants from all indexed local alternatives

C74 gives K tensor R=R x C^3 and ramification only at3,5,7. A cubic
field has at least one real embedding; since K has only one, L has
signature(1,1). Its field discriminant is negative. No prime outside3,5,7
ramifies in L, as its completions form a subproduct; equivalently the
integer discriminants of L and M multiply to the discriminant of K, so
there can be no prime cancellation. In particular Disc(O_L) is odd.

C77/C78 and the degree3 subset condition give 7|y: all other whole
degree profiles(5,2),(7),(1,6) have no dimension3 subset. The 7|y
profile consists of the two totally ramified fields of degrees3,4;
the cubic is the degree3 field and has tame discriminant exponent2.

C79 gives whole degree profiles(2,5),(1,2,4),(2,2,3),(7), all totally
ramified. Only(1,2,4) and(2,2,3) admit a degree3 subproduct: uniquely
{1,2} in the former, exponent1, and uniquely {3} in the latter,
exponent2. The repeated quadratics in(2,2,3) remain distinct. The
degree7 case when5|z is impossible here, so5 does not divide z.
The first compatible alternative occurs in S0/S1 with h0=0 or nonzero
v5(h0)>=2, using EXACTLY C79's definitions; v5(h0)=1 gives the
incompatible(2,5). The second occurs precisely in S2, where5|y.

At3, C81 gives(1,6), (1,1,5) or(7) outside S2; none admits a cubic
subproduct. Thus3|y. For S2 retain these ordered indexed factors:

| Whole local factors, written(degree;d3) | All cubic subsets by index |
|---|---|
| (1;0),(1;0),(2;1),(3;3) | {4}, {1,3}, {2,3} |
| (1;0),(1;0),(2;1),(1;0),(2;1) | {1,2,4}, {1,3}, {1,5}, {2,3}, {2,5}, {3,4}, {4,5} |

The first row occurs when v3(h0)=1; the second when h0=0 or nonzero
v3(h0)>=2, with G,b,h0 as in C81. C81's proof supplies the INDIVIDUAL
discriminants: the small wild cubic has exponent3, each tame quadratic
exponent1 and each rational factor0. Hence v3(Disc(O_L)) is0,1 or3.
The all-rational subset is locally legitimate and is excluded only by
the following GLOBAL congruence.

For any integral basis of any number field, its discriminant is0 or1
modulo4. To recall a proof without assuming a power basis, take the
embedding matrix. Let P and N be the sums of products in its determinant
expansion belonging to even and odd permutations. Galois automorphisms
permute rows, and therefore preserve or interchange P,N. Consequently
P+N and PN are rational algebraic integers and belong to Z. The basis
discriminant is(P-N)^2=(P+N)^2-4PN, proving the congruence.

Writing Disc(O_L)=-3^a*5^b*7^2, we have a in{0,1,3}, b in{1,2}.
If a=0 this negative odd integer is3 modulo4, impossible. The remaining
values are exactly -735,-3675,-6615,-33075. We have also proved21|y
and5 not dividing z, using complete profiles with zero constants retained.

##### 3. Additional necessary squareclass at7

Let E/Q7 be the totally ramified cubic completion from Section2. Choose
a uniformizer pi, normalized by v7(pi)=1/3. Its residue field is F7.
The unit pi^3/7 has some residue ubar inF7*, which lifts to u inZ7*.
Hensel's simple-root lemma in E gives w congruent1 with
w^3=pi^3/(7u): the right side is1 in the residue field and3 is a unit.
Then beta=pi/w has valuation1/3 and beta^3=7u. It generates E by
the degree/value-group argument and has minimal polynomial X^3-7u.

The polynomial discriminant is -27(7u)^2. Since -27 is1 modulo7,
Hensel over Q7 makes it a square. Changing from this Q7 basis to any
other multiplies the discriminant by a nonzero square. Thus the global
field discriminant has square class1 in Q7. No assertion that an
arbitrary original defining polynomial is a maximal power order is used.

For the four discriminants, D/49 modulo7 is respectively6,2,5,4.
Only2 and4 are squares. Equivalently b=2 in Section2. The correlation
with C79's indexed profiles now forces5|y, so105|y. We still enumerate
ALL four original discriminants below; this extra argument is not used
to omit target arithmetic. The Hensel and uniformizer facts also occur
in the accepted local proofs, ultimately Milne ANT v3.08,7.31 and7.56.

##### 4. Complete finite generator bound

The full elementary proof is in source-applicability.md, including its
independent derivation and primary Hunter-theorem cross-check. For any
cubic field with negative discriminant D, |D|<=33075, embed its maximal
order by(alpha_real,sqrt2 Re(alpha_complex),sqrt2 Im(alpha_complex)).
The lattice covolume is sqrt|D|, and the primitive vector1 has normsqrt3.
Project modulo this vector. The projected rank2 lattice has covolume
sqrt(|D|/3). A shortest planar vector has squared length at most2/sqrt3
times covolume: reduce a second basis vector so its parallel coordinate
is at most half the shortest vector, and compare its length and area.

Lift this vector to beta inO_L and translate by an integer to make
Tr(alpha) in{-1,0,1}. The nonzero projection makes alpha nonrational,
and prime degree3 makes it a generator. Then

    T2(alpha) <= 1/3+(2/3)*sqrt33075 <122.

For its integral monic minimal polynomial X^3+aX^2+bX+c, Newton's
identity and AM-GM give |a|<=1, 2|b|<123, |c|^2<122^3/27<260^2.
Thus |b|<=61,|c|<=259. The enumerated slightly larger inclusive box
|a|<=1,|b|<=62,|c|<=260 covers EVERY such field. This proof does not
assert O_L=Z[alpha]. It is the completeness bridge from an infinite
field domain to195375 explicitly checked integer polynomials.

##### 5. Exact coverage, orders and isomorphisms

For P=X^3+aX^2+bX+c the producer uses its integer cubic discriminant.
The independent checker recomputes the finite decisions with separately
written arithmetic. If P is a minimal polynomial for a target field,

    Disc(P)=Disc(O_L)*[O_L:Z[alpha]]^2.

Thus Disc(P)/D must be a positive integer square for at least one target
D. We retain every such polynomial, without stopping at a first matching
D. Among195375 polynomials,66 pass this discriminant test;6 are reducible
and60 irreducible. Reducibility of a monic cubic is tested exactly by
an integer root, including c=0. Every irreducible candidate receives an
explicit field isomorphism certificate, INCLUDING candidates whose actual
maximal discriminant is outside the four targets.

The candidate polynomials are covered by18 representatives:2 target
fields and16 auxiliary fields. For each representative R, a rational
column basis in(1,theta,theta^2) is supplied. The checker establishes
irreducibility, inclusion of1, full rank and integral multiplication
constants. The resulting unital finite free Z-algebra is an order in
the cubic field: all its elements are integral by Cayley-Hamilton.
Its trace pairing gives the certified discriminant d.

Maximality is checked without PARI. If this order were properly contained
in O_L, some prime p would divide the finite index, so p^2 divides d
and O_L/R contains an element of orderp. Such an integral element lies
in(1/p)R but not R. Write it as h/p; its nonzero vector h modulo p can
be normalized to a projective vector. Multiplication by an integer prime
to p and adding an element of R preserve integrality; conversely Bezout
recovers integrality of the original element, so projective normalization
loses no candidate. The checker visits EVERY projective nonzero vector
for EVERY prime with p^2|d. It tests the degree3 characteristic polynomial
of multiplication by h/p. Equivalently Tr(h), s2(h), Norm(h) must be
divisible by p,p^2,p^3. These conditions are necessary and sufficient
for integrality: necessity follows from integral conjugates, sufficiency
from the monic characteristic polynomial. All such nonzero candidates
are rejected. Therefore each displayed order is the full maximal order.

For each box polynomial P, the supplied image beta in one representative
field satisfies P(beta)=0, and the exact determinant of(1,beta,beta^2)
is nonzero. Hence it generates that field and induces a Q-algebra
isomorphism. No CAS boolean is accepted in place of these identities.
Distinct representative discriminants imply nonisomorphism. For the
one equal-discriminant pair among auxiliary representatives, a prime
away from BOTH polynomial discriminants gives different root counts
modulo that prime. Cubic squarefree residue factorization types are
determined by these root counts, giving different unramified splitting
and proving nonisomorphism. The two target discriminants are different.

The PARI reference uses nflist("S3",EXACT positive |D|,1) separately
for each D, never example mode. The signature parameter counts complex
places; negative cubic discriminants give(1,1) and non-square discriminant
gives Galois groupS3. Reference counts are0,1,0,1; its outputs also have
explicit isomorphism maps checked independently. Its completeness is
cross-checked by the entire proved box, not by a second wrapper around
PARI. The checker uses only Python standard-library exact arithmetic.

Only theta^3=35 and eta^3=175 have maximal discriminants in the target
set, respectively -3675 and -33075. Their displayed bases in statement.txt
are exactly the checked bases. Combined with Section4 this proves the
ENTIRE universal field census, not only bounded-height fields.

##### 6. Complete coarse local filters and parity

For each target field the odd maximal discriminant implies its maximal
order modulo2 is an etale algebra of dimension3. The checker enumerates
all8 elements and finds exactly4 idempotents. For a product of finite
fields the number of idempotents is2^(number of factors), so there are
two factors; their positive degrees sum to3 and are1,2. Thus both fields
have unramified local profile(1,1),(1,2) at2. C75 permits this cubic
subproduct when z is odd, and gives only an unramified cubic field when
z is even (two indexed choices in the whole algebra). The latter is
incompatible, so z must be odd. No squarefree defining-polynomial
reduction is used at a prime that could divide its index.

At5 and7, ramification is tame for every field factor of a cubic
algebra. A ramified quadratic plus rational factor contributes exponent1;
a totally ramified cubic contributes2; unramified factors contribute0.
The certified exponent2 therefore forces a single totally ramified cubic.
At3 a ramified quadratic plus rational factor contributes1, whereas a
ramified cubic must be totally ramified and has exponent at least3:
with extended valuation normalized by v3(3)=1, in an Eisenstein
uniformizer polynomial every derivative term has
valuation at least1, so its norm has valuation at least3. An unramified
cubic has exponent0. Thus exponent1 for theta gives a rational plus
tame quadratic completion, and exponent3 for eta gives a totally
ramified cubic completion. These exhaust degree3 possibilities and
prove every entry in statement.txt.

Both fields pass all these NECESSARY coarse filters. For D=-3675,
the cubic at3 can be a rational factor plus the middle quadratic in
the wild whole row, or one rational and one quadratic in the split row.
For D=-33075 it must be the single wild cubic in the first row.
The remaining whole degree4 factors are separate quartic obligations.
No finer local isomorphism matching, simultaneous Fermat realization,
quartic census or classification of the degree7 case is inferred.

##### 7. Evidence boundary and falsifiers

The generator bound and the full signed Fermat implication are universal
working arguments reviewed at E1. The finite certificate covers exactly
the explicit box and the displayed order/isomorphism calculations; those
data alone do not establish a universal theorem without Sections1--6.
Dropping zero constants, treating a cubic valuation block as automatically
irreducible, conflating polynomial and maximal discriminants, accepting
an unjustified generator bound, omitting auxiliary fields, or discarding
a repeated indexed factor would each break the argument. The independent
checker and semantic review address these distinct obligations.

### Source applicability

#### T189 generator bound and source applicability

Source memo, 2026-09-27, /root/t188_sources. The complete bound section
was written and reported to root BEFORE target enumeration. This final
memo adds primary-source and installed-manual checks. No target field or
polynomial enumeration was performed by this author. The bound is
unconditional; target arithmetic and the universal Fermat reduction are
separate verification obligations.

##### Complete elementary cubic generator bound — GO

Let L/Q be ANY cubic field of signature(1,1), with maximal order O_L
and field discriminant D satisfying |D|<=33075. There exists an integral
generator alpha whose monic minimal polynomial is

    X^3+aX^2+bX+c, |a|<=1, |b|<=61, |c|<=259.

Consequently the proposed larger closed box |a|<=1, |b|<=62, |c|<=260
covers every such field, up to Q-isomorphism. It need not represent a
field uniquely and does not assert that O_L=Z[alpha]. No monogenicity
assumption or defining-polynomial-discriminant bound is used.

**Normalization and covolume.** Let sigma:L->R and tau:L->C be the
real embedding and one complex embedding. Embed L into R^3 by

    Phi(u)=(sigma(u),sqrt(2)*Re(tau(u)),sqrt(2)*Im(tau(u))).

Its Euclidean norm squared is T2(u)=sum_i |sigma_i(u)|^2, counting
both complex conjugates. Its inner product with e=Phi(1) is Tr(u),
and ||e||^2=3. If B has as columns the images of an integral basis,
the trace-form matrix is B^t diag(1,1,-1) B. Thus

    |D|=(det B)^2, covolume Phi(O_L)=sqrt(|D|).

The vector1 is primitive in O_L: a rational algebraic integer is an
integer, so O_L intersect Q=Z. More explicitly,
Phi(O_L) intersect R*e=Z*e: an element all of whose conjugates equal
the same scalar has degree1 in characteristic0. Therefore e extends
to an integral lattice basis. Orthogonal projection p onto e-perp
has kernel Z*e on Phi(O_L); the images of the remaining two basis
vectors form a rank2 lattice Lambda. Its covolume is

    covolume Lambda = sqrt(|D|)/sqrt(3).

This uses the volume of a parallelepiped as length of e times the area
of its orthogonal projection. The projection is a lattice, not a dense
image of an irrational direction.

**Planar Hermite inequality, with proof.** In any rank2 Euclidean
lattice choose a shortest nonzero vector u. It is primitive (otherwise
a nonzero proper integer divisor is shorter), so extend it to a lattice
basis(u,v). Replace v by v+m*u to make its component parallel to u
have absolute length at most||u||/2. Since ||v||>=||u||, its orthogonal
component has length at least sqrt(3)*||u||/2. The area is therefore at
least sqrt(3)*||u||^2/2. Hence the shortest squared length is at most
(2/sqrt(3))*covolume. The hexagonal lattice realizes equality, giving
the usual Hermite constant gamma2=2/sqrt(3); only the proved upper
bound is needed here.

Apply this to Lambda. There is beta inO_L with p(Phi(beta)) nonzero
and

    ||p(Phi(beta))||^2 <= (2/3)*sqrt(|D|).

Its trace is integral. Replace beta by alpha=beta-m for an integer m
so that Tr(alpha) is in{-1,0,1}. This leaves its projection unchanged.
Pythagoras gives

    T2(alpha) <= Tr(alpha)^2/3 + (2/3)*sqrt(|D|)
              <= 1/3 + (2/3)*sqrt(33075) < 122.

The final inequality is exact: 4*33075=132300<365^2=133225, so
2*sqrt(33075)<365. The nonzero projection shows alpha is not rational;
since[L:Q]=3 is prime, the tower law forces Q(alpha)=L.

**Coefficient bounds.** For its three conjugates alpha_i, set
s1=sum alpha_i=Tr(alpha) and s2=sum alpha_i^2. Then a=-s1 and
2b=s1^2-s2. The triangle inequality gives |s2|<=T2(alpha), so

    |a|<=1, 2|b|<=1+T2(alpha)<123, hence |b|<=61.

Arithmetic-geometric mean on the three nonnegative numbers
|alpha_i|^2 gives

    |c|^2 = product_i |alpha_i|^2
          <= (T2(alpha)/3)^3 < 122^3/27 < 260^2.

Here122^3=1815848<27*260^2=1825200. Therefore |c|<260 and its
integrality yields |c|<=259. All endpoints of the proposed wider box
are safe. Enumeration must still test irreducibility and maximal-order
discriminant, and must not drop c=0 merely because an intermediate
local profile allows a zero constant: global irreducibility, if tested,
will reject the reducible global polynomial for the correct reason.

This finite coverage is a universal lattice proof. Running a bounded
search alone would not establish the bound. Its two-dimensional
argument is the cubic case of Hunter's generator theorem; precise
primary-source cross-checks and PARI contracts follow below.

##### Primary literature cross-check and exact scope

Benjamin Linowitz and John Voight, *Small isospectral and nonisometric
orbifolds of dimension 2 and 3*, Mathematische Zeitschrift **281** (2015),
523–569, DOI [10.1007/s00209-015-1500-1](https://doi.org/10.1007/s00209-015-1500-1).
We consulted the [author's corrected PDF](https://jvoight.github.io/articles/isospectralsurfaces-102018.pdf),
not an unversioned third-party transcription. The author's
[publication page](https://jvoight.github.io/research.html) identifies the
published article and explains that author PDFs incorporate corrections.
The retained file is the one named `isospectralsurfaces-102018.pdf`;
our hash fixes the actual bytes. The separate
[errata](https://jvoight.github.io/articles/isospectralsurfaces-errata.pdf)
is dated20 October2018. It corrects orbifold/isometry statements,
Theorem D, Theorem6.4, Proposition2.5 and other indicated references;
it does not amend the Hunter lemma. Publication and correction dates
are distinct from our27 September2026 retrieval timestamps.

**Exact locator:** section6, the paragraph on the Minkowski norm on
printed/PDF p42, **Lemma6.7 (Hunter) on printed/PDF p43**, and its
following discussion through equation(6.8). Their statement is: for a
number field F of degree n there is alpha in O_F outside Z with
0<=Tr(alpha)<=n/2 and

    T2(alpha) <= Tr(alpha)^2/n
                 + gamma_(n-1)*(|Disc(F)|/n)^(1/(n-1)),

where T2 sums squared absolute values over ALL n embeddings, and gamma
is the Hermite constant. The preceding paragraph derives the setup
from O_F as a lattice and the quotient by the rational integer direction.
The section concerns almost totally real fields, meaning exactly one
complex place, and hence includes the present cubic signature(1,1).
The following paragraph explicitly warns that in composite degree such
an element may only generate a proper subfield. Our prime-degree tower
argument removes that issue here. The lemma has no GRH assumption;
conditional discriminant bounds displayed elsewhere in the article are
not being used. Its trace normalization is slightly narrower than our
{-1,0,1} normalization; both imply the same numerical bound needed here.

The paper is a primary computational research article, but attributes
this standard theorem to Hunter and refers to Cohen's exposition.
The elementary proof above supplies the needed special case in full,
including the planar constant, rather than treating the paper's theorem
name or an unexamined original source as a proof. Its own field tables,
orbifold computations and software are not inputs to this census. No
external precomputed cubic list or supplementary dataset is required
for the displayed bound.

##### Official PARI contracts, installed version and conditional hypotheses

The PARI Group's official *Catalogue of GP/PARI Functions* was checked
live on27 September2026:
[Galois theory and class field theory, nflist](https://pari.math.u-bordeaux.fr/dochtml/html/Galois_theory_and_class_field_theory.html#nflist),
[General number fields](https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html).
These are maintained software documentation, not journal theorems.
Their complete retrieved pages are retained below. To avoid substituting
current web behavior for the actual executable, we also inspected and
extracted the corresponding entries from the local installed
`share/pari/doc/usersch3.tex`. The actual `.tools/bin/gp --version`
reports **PARI/GP2.17.3, released**, compiled10 March2026, 64-bit GMP
kernel and pthread engine. The version output and original manual hash
are fixed by `pari-installed-manual.json`; the relevant exact manual
text is `pari-2.17.3-field-contracts.tex`. No target command was executed
while inspecting these contracts.

The following are source-backed semantics, paraphrased from those exact
function entries:

- **nflist(G,N,s,F).** It returns number fields up to isomorphism whose
  Galois closure has group G and which have s complex places. A positive
  integer N means *all* fields of exact absolute field discriminant N;
  an interval[a,b] means the interval of absolute discriminants. Omitting
  N means only a few examples and does not give completeness. The
  sign is (-1)^s, so `nflist("S3",N,1)` has signature(1,1) and
  discriminant -N. S3 is the degree3 group3T2. Optional F would impose
  an additional subfield/resolvent restriction and is unnecessary here.
  The manual says these fields are computed on the fly; table lookup
  and the optional `nflistdata` package concern A5/A5(6), not S3.
  Its class-field/GRH caveat is explicitly for degree n>3. Thus the
  documented cubic call has no GRH condition.
- **nfbasis(T,&D).** For an irreducible integral polynomial T, this
  returns a Z-basis of the maximal order, with optional D equal to its
  discriminant. The basis is in Hermite normal form relative to powers
  of the generator. The modified Round4 algorithm is cited in the
  manual. **nfdisc(T)** uses Round4 to return the field discriminant,
  which need not equal poldisc(T).
- **nfinit(T).** Requires an irreducible defining polynomial and
  returns the number-field structure. Members `.sign`, `.disc`,
  `.index` and `.zk` mean respectively[r1,r2], maximal-order
  discriminant, index of the power order in the maximal order, and
  an integral basis. Do not interpret approximate embeddings in other
  members as evidence for an exact discriminant or equality.
- Passing **[T,listP]** to basis/discriminant routines computes an
  order maximal at the stated primes; it need not be globally maximal.
  The **nfcertify(nf)** contract says an empty returned vector certifies
  the basis and discriminant unconditionally; a nonempty vector records
  unresolved composite factors. Our planned exact witness checks should
  expose and discharge maximality instead of silently treating a partial
  order as the maximal one.
- **nfisincl(f,g,0)** returns0 when no embedding exists, otherwise all
  embedding polynomials a with rational coefficients satisfying
  g divides f composed with a. Inputs must define fields; the result
  is undefined for reducible inputs. **nfisisom(f,g)** is the analogous
  isomorphism test. A positive equal-degree cubic witness can be
  checked without that routine: verify both cubics irreducible and
  f(a)=0 in Q[X]/(g); the resulting field embedding is an isomorphism
  by equal degrees. The actual rational coefficients should be kept.
- **idealprimedec(nf,p)**, for a positive prime p, returns all prime
  ideals above p with ramification index e and residue degree f. Its
  optional third argument restricts residue degrees and should be
  omitted for complete profiles. The degree of the corresponding local
  field is e*f. A factorization of the defining polynomial modulo p
  is not a substitute when p divides the power-order index.

The additional `polisirreducible` and `polredabs` entries are retained
as context. Reducing a polynomial label does not itself certify an
isomorphism, maximality, or coverage; keep the corresponding exact
witnesses. `nfdisc`, `nfbasis` and the basis stage of `nfinit` are not
independent implementations of maximality merely because their function
names differ. Sage or cypari wrappers invoking the same PARI code also
share that critical dependency. Independence of the second coverage and
certificate route must be assessed from its actual algorithms.

PARI source distributions and older releases are publicly available
from the [official download/archive page](https://pari.math.u-bordeaux.fr/download.html).
No external dataset is required for the documented S3 call. This memo
uses neither an API payment nor an external computation of target fields.

##### Application, deductions and limits

Every irreducible cubic of signature(1,1) has Galois closure groupS3:
complex conjugation is a transposition on the three roots, while the
Galois action is transitive. Therefore restricting the reference route
to S3 omits no field under the proposed signature. This is an elementary
deduction, not a numerical `polgalois` observation. Each prospective
N=735,3675,6615,33075 is within the bound33075, so the independent
coefficient-box route covers every field that the reference calls could
legitimately return. It may represent the same field many times and may
contain fields of other discriminants; exact filtering and isomorphism
witnesses remain necessary.

The generator bound assumes only degree3, signature(1,1) and the
maximal-order discriminant bound. It assumes neither positivity nor
Diophantine primitivity. The implication from the Fermat equation to
these hypotheses is a separate root/reviewer argument and must retain
all signed, nonzero and primitive hypotheses and every indexed local
factor grouping. No conclusion about the actual number of cubic fields,
which ones pass the filters, quartic compatibility, irreducible septics,
or the Beal conjecture has been drawn in this source memo.

**Final source/bound verdict: GO.** No unresolved access or interpretation
gap blocks this exact bound or these PARI calls. This is a mathematical
coverage proof and source applicability memo, not acceptance of any
unexecuted enumeration or new evidence-level promotion. The bound was
durable and independently reviewable before target execution.

##### Bound source bytes

These hashes identify bytes, not mathematical truth. Files are repository
relative; UTC retrieval details are in the retained JSON records.

| File | SHA256 |
|---|---|
| `artifacts/m2/t189-cubic-factor-census-v1/live-sources/linowitz-voight-errata-2018.pdf` | `86fdafd1c6d896652fff3f088f9ab8b5a632972079668fa55ec05ae5617d3cc4` |
| `artifacts/m2/t189-cubic-factor-census-v1/live-sources/linowitz-voight-errata-2018.txt` | `1d12b436c20969518584f1d0861ef3c5b983e4ceede540ee8cf5b84a31603a8f` |
| `artifacts/m2/t189-cubic-factor-census-v1/live-sources/linowitz-voight-isospectral-2018.pdf` | `366da2c08912252f9bf7cd4768b0a9dbf4b8c4eac67f95d75237875a8709c164` |
| `artifacts/m2/t189-cubic-factor-census-v1/live-sources/linowitz-voight-isospectral-2018.txt` | `118c084ef9afed4e20cd60634b652a6464d8153622475055a2d7a48410831a46` |
| `artifacts/m2/t189-cubic-factor-census-v1/live-sources/pari-2.17.3-field-contracts.tex` | `573047c2dd60aed4aa67a4537abe04b4974fb3d2e423b1bf83049b75be0ef3f7` |
| `artifacts/m2/t189-cubic-factor-census-v1/live-sources/pari-galois-current.html` | `e2c40b8ce2703d1d1c4bcccdbd8c2170bb922b677d8e8179f8d8a2267db3c564` |
| `artifacts/m2/t189-cubic-factor-census-v1/live-sources/pari-installed-manual.json` | `284d1ea6716b2a51c93a48ca09cad5bda091a2e9525f4f11f793152b69d90170` |
| `artifacts/m2/t189-cubic-factor-census-v1/live-sources/pari-number-fields-current.html` | `d3453e6d804d9b1689fee929d14b9a412211188b35be12fc1c0465be3a9379f2` |
| `artifacts/m2/t189-cubic-factor-census-v1/live-sources/retrieval-v1.json` | `f5744b124958e5f72cb1f5a805379d2fd4bf2ca04a2ab6dbc2bd6f13f47cdad6` |
| `artifacts/m2/t189-cubic-factor-census-v1/live-sources/retrieval-v2.json` | `0e2b7f69d7ab0579219b113431b9c0c7a3755d5d2a48d9297fe31e1bdd6e775a` |
| `artifacts/m2/t189-cubic-factor-census-v1/live-sources/voight-research-metadata.html` | `90727b3dab348fc92f179c9bd7bdb86b15c65a1d70bd8316907899a7b073fbd7` |

<a id="s190"></a>

## 190. Quartic resolvent

Statements and finite conclusions

**C172.** There is NO cubic number field over Q with maximal-order discriminant
21 or189. This is a complete field statement: every positive-discriminant
cubic field is totally real and the proved generator bound covers all
such fields with discriminant at most189, without a monogenicity assumption.

For EVERY signed x,y,z in Z with xyz!=0, gcd(|x|,|y|,|z|)=1 and
x^5+y^3=z^7, let K=Q[T]/(15T^7-35T^6+21T^5-x^5/z^7). If
K=L x M with L,M number fields of degrees3,4, then L is one of the
two cubic fields in C170, and the following necessary conditions hold.

M has signature(0,2) and maximal-order discriminant25725=3*5^2*7^3.
Its etale cubic resolvent, defined by Galois action on the three pair
partitions of its four embeddings, is Q x Q(sqrt21). The normal closure
of M over Q has dihedral group D4 of order8 in its degree4 action.
M contains exactly one quadratic subfield, Q(sqrt(-35)), and the norm
of its relative discriminant ideal over this subfield is21.

At2, M is the unramified quartic field. At3 its local algebra is
Q3 x Q3 x Q3(sqrt21). At5 it is the product of two copies of the
ramified quadratic completion of Q(sqrt(-35)). At7 it is a totally
ramified quartic field. It is unramified at all other finite primes.
All statements concern maximal orders and etale algebras. In regrouping
whole local factors, repeated isomorphic factors retain separate indices.
The earlier necessary conditions105|y, z odd,5 not dividing z persist.

This is a universal working E1 theorem using the full accepted local
premises and a separately checked finite census. It does not assert
existence or uniqueness of a quartic partner, classify all relative
quadratic extensions, settle the irreducible-septic branch, classify
all(5,3,7) solutions, or prove or disprove the Beal conjecture.

**C173.** Among ALL429 monic integer cubics P=X^3+aX^2+bX+c with
|a|<=1,|b|<=5,|c|<=6, the full set for which Disc(P)/D is a
positive integer square for at least one D in{21,189} consists exactly
of X^3-X^2-5X and X^3+X^2-5X. Both have discriminant525,
the only match D=21,index5, and the sole integer root0. Both are
reducible, so there is no irreducible compatible polynomial in this box.

For all24 permutations of{0,1,2,3}, their explicit actions on the three
unordered pair partitions form a homomorphism to S3 (all576 products).
Its kernel consists of the identity and the three double transpositions.
The stabilizer of the partition{{0,2},{1,3}} has8 elements, its
point0 stabilizer has2 elements, and exactly one of its order4 subgroups
contains that point stabilizer, namely
{identity,(13),(02),(02)(13)}.

This E2 statement covers only the specified finite polynomial and
permutation computations. It does not include a universal generator
bound, a complete census of number fields, a local Galois theorem,
or the universal Fermat application, which are separate E1 arguments.

### Proof

#### T190 — etale resolvent, complete cubic census, and quadratic base

Working universal E1 proof. Acceptance requires the recorded canonical
certificate/checker and independent complete statement review.
The complete statement is statement.txt; finite scope is separate.

##### 1. Quantifiers and indexed complementary local factors

Let x,y,z be ANY signed integers, xyz!=0, gcd(|x|,|y|,|z|)=1,
x^5+y^3=z^7. Write g(T)=15T^7-35T^6+21T^5-x^5/z^7.
Assume Q[T]/(g)=L x M, where L and M are fields of degrees3 and4.
C170 already proves that this is the only nonfield possibility, and
that L is Q(cuberoot35) or Q(cuberoot175), with105|y, z odd,5 not
dividing z. Every whole local statement C74,C75,C77,C78,C79,C81
applies: the triple is primitive over every Z_p, and if two coordinates
were divisible by p then the equation would force all three divisible.

C74 gives K_R=R x C^3 and no ramification outside3,5,7. Since L has
signature(1,1), M has signature(0,2). The local factors of L are a
subset of the INDEXED factors of K: tensor the product decomposition and
use its primitive idempotents. Isomorphic local fields still occur as
separate factors. The complement is M_p. Maximal-order discriminants
multiply in a product, so local discriminant exponents add.

By C75 and C170, K_2=U1 x U2 x U4 and L_2=U1 x U2; hence M_2=U4.
Here Uj is the unramified degree j extension of Q_p, with p understood.
At5 C79's105|y row gives two indexed totally ramified quadratics and
one totally ramified cubic. L_5 is the cubic, so M_5 is the product
of the two quadratics, contributing maximal discriminant exponent2.
At7 C77/C78 give one totally ramified cubic and one totally ramified
quartic. L_7 is the cubic, and M_7 is the quartic with tame exponent3.

At3 use the following full indexed rows from C81. Write(degree;d3),
where d3 already includes the residue-degree factor in the local norm:

| Whole K_3, in indexed order | Cubic subset matching L | Quartic complement |
|---|---|---|
| (1;0),(1;0),(2;1),(3;3) | L35: {1,3} or {2,3} | Q3 x wild TR cubic, d3=3 |
| (1;0),(1;0),(2;1),(3;3) | L175: {4} | Q3^2 x TR quadratic, d3=1 |
| (1;0),(1;0),(2;1),(1;0),(2;1) | L35: {1,3},{1,5},{2,3},{2,5},{3,4},{4,5} | Q3^2 x TR quadratic, d3=1 |

The all-rational cubic subset {1,2,4} in the last row does not match
either accepted L. There are no other cubic subsets with the required
local profile. The first whole row has v3(h0)=1; the last row includes
both h0=0 and nonzero v3(h0)>=2, in EXACTLY C81's definitions.
No zero-constant case is deleted. These are necessary coarse matches;
they do not assert that all indexed alternatives occur globally.

Thus Disc(O_M) is positive and belongs to

    {3*5^2*7^3, 3^3*5^2*7^3}={25725,231525}.

The second possibility can occur only with L35 before further deduction.

##### 2. Canonical etale cubic resolvent

Let Omega be the four Q-embeddings of M in a fixed separable closure.
Let P be the three partitions of Omega into two unordered pairs.
The absolute Galois action on P defines a degree3 finite etale Q-algebra
R. Concretely, for each orbit choose one partition and take the field
fixed by its stabilizer; R is the product over these orbits. This
definition is independent up to Q-isomorphism and commutes with base
change: restriction to a local decomposition group gives the local
algebra. No power order of a chosen resolvent polynomial is assumed.
Disc(O_R) always means the product of the maximal-order discriminants.

Complex conjugation has no fixed point on Omega, since M is totally
complex: it is a double transposition. Every double transposition fixes
all three pair partitions. Thus R_R=R^3, so R is totally real and its
maximal discriminant is positive.

At2, M_2=U4. Inertia acts trivially and Frobenius is a4-cycle on Omega.
Its induced permutation on P is a transposition. Thus R_2=Q2 x U2.
At5, both quadratic factors of M_5 are totally and tamely ramified.
The splitting compositum remains tame. Tame inertia is procyclic, and
a generator swaps each quadratic pair, even when the two fields are
nonisomorphic. Its permutation on Omega is a double transposition.
It acts trivially on P, so R is unramified at5. At all other primes
outside3,7, all factors of M are unramified; their splitting fields
lie in the maximal unramified extension. Again inertia acts trivially
on P, and R is unramified.

At3, Section1 ALWAYS gives a rational factor of M_3. Fix its embedding
w0. The map from each of the other three embeddings w to the partition
{{w0,w}, Omega\{w0,w}} is equivariant for the full local Galois group,
including wild inertia. It is a bijection onto P. Therefore R_3 is
EXACTLY the remaining degree3 etale algebra: either the wild cubic
with maximal discriminant exponent3, or Q3 times the ramified quadratic
with exponent1. This is an isomorphism of local etale algebras, not an
inference from a tame inertia cycle or a nonmaximal polynomial order.

##### 3. Local7 splitting group and resolvent

Let E=M_7, totally ramified degree4 over Q7. For a uniformizer pi,
v7(pi)=1/4. The unit pi^4/7 has residue in F7*. Choose u in Z7*
lifting this residue. Then pi^4/(7u) is1 modulo the maximal ideal of E.
Simple-root Hensel in E, applied at1 with derivative4 a unit, gives
w congruent1 such that w^4=pi^4/(7u). Set beta=pi/w. Then beta^4=7u.
The polynomial X^4-7u is Eisenstein over Q7, so beta generates E.

Since -1 is nonsquare modulo7, Q7(i) is the unramified quadratic
extension. It has trivial intersection with totally ramified E. Hence
N=Q7(beta,i) has degree8; it contains all four distinct roots
beta,i*beta,-beta,-i*beta and is the splitting field. Over Q7(i),
X^4-7u remains Eisenstein, allowing r(beta)=i*beta, r(i)=i.
The nontrivial automorphism of Q7(i)/Q7 extends by s(beta)=beta,
s(i)=-i because E and Q7(i) are linearly disjoint. Thus

    r^4=s^2=1, s*r*s=r^(-1),

and these8 automorphisms give D4 in its transitive degree4 action.
The sum of the products within the pairs of a partition is respectively
0, 2i*beta^2, -2i*beta^2 for the three partitions. These values are
distinct and their association is Galois-equivariant. Consequently

    R_7 = Q7 x Q7(sqrt(-7u)),

whose maximal discriminant exponent is1 (a tame ramified quadratic).
Also, this local splitting group is a subgroup of the global normal
closure group G of M: complete that global splitting field at a prime
over7; its decomposition group is the local splitting-field group.

Combining Sections2--3 proves Disc(O_R) in{21,189}. This conclusion
applies to the etale algebra R; it has not been assumed to be a field.

##### 4. Complete generator bound BEFORE enumeration

Let F be a totally real cubic field with maximal discriminant D<=189.
Every cubic field with positive discriminant is totally real: the sign
is(-1)^r2 and a cubic has r2 equal to0 or1.
The image of O_F under its three real embeddings is a Euclidean lattice
of covolume sqrt(D). The vector1=(1,1,1) is primitive: a rational
algebraic integer is an integer, so the intersection with Q*1 is Z*1.
Project orthogonally modulo this vector. The rank2 projected lattice
has covolume sqrt(D/3). To see discreteness and the covolume, extend1
to a Z-basis of O_F and compare the3-dimensional volume with its
height sqrt3; the other two projected vectors form a lattice basis.

A planar lattice of area A has a nonzero vector of squared length at
most2A/sqrt3. Indeed take a shortest vector v, which is primitive,
extend it to a basis v,w, and subtract an integer multiple of v from w
so its parallel coordinate has absolute value at most||v||/2.
Since ||w||>=||v||, its perpendicular height is at least
sqrt3*||v||/2. Hence A>=sqrt3*||v||^2/2.

Lift such a shortest projected vector to alpha in O_F. Add an integer
so Tr(alpha) lies in{-1,0,1}; translation changes trace by3 and does
not change the projection. Thus

    T2(alpha)=sum_sigma sigma(alpha)^2
             <=1/3+(2/3)*sqrt(D)<=1/3+(2/3)*sqrt189<10.

The last strict inequality follows from4*189=756<29^2=841.
Nonzero projection means alpha is nonrational. Prime degree3 implies
Q(alpha)=F. Its monic integral minimal polynomial X^3+aX^2+bX+c
satisfies |a|<=1. Newton's identity gives2b=Tr(alpha)^2-T2(alpha),
so2|b|<11 and |b|<=5. AM-GM gives
|c|^2<= (T2(alpha)/3)^3<1000/27<49, so |c|<=6.

Thus EVERY such F occurs in the429-polynomial inclusive box
|a|<=1,|b|<=5,|c|<=6. This neither assumes nor proves O_F=Z[alpha].
An independent source specialist reviews this bound before target
enumeration; its primary Hunter cross-check is source-applicability.md.

##### 5. Finite census and the complete infinite consequence

For any generator alpha with monic polynomial P, the finite index
formula gives Disc(P)=Disc(O_F)*[O_F:Z[alpha]]^2. Hence every field
of discriminant21 or189 appears among box polynomials having a positive
integer square ratio Disc(P)/D for at least one of these two D.
Both matches must be retained if present:189/21=9.

The finite certificate enumerates all429 triples. PARI supplies exact
discriminants and irreducibility; the independent stdlib checker uses
Newton trace-Gram determinants and the integer-root criterion for monic
cubics. A cubic over Q is reducible exactly when it has an integer
root. When c!=0 every such root divides c; when c=0 the root0 is
retained and all other integer roots are checked as well. No numerical
root approximation is used. The checker scans the full Cauchy interval
[-B,B], B=1+max(|a|,|b|,|c|). If |t|>B, the leading term |t|^3
exceeds max(|a|,|b|,|c|)*(|t|^2+|t|+1), so such t cannot be a
root. This also covers zero constants without a divisor-of-zero step.
Exact-N nflist("S3",D,0) is a reference,
not the independent completeness argument. These nonsquare positive
discriminants force S3 for an irreducible cubic, and s=0 means all real.

The actual compatible list is exactly

    X^3-X^2-5X, X^3+X^2-5X.

Both have polynomial discriminant525=21*5^2, and both have the integer
root0. Neither has a positive-square ratio to189. There are no compatible
irreducible polynomials and hence no auxiliary field requiring a maximal
order certificate. Both exact-N PARI reference lists are empty. The
independent checker must reproduce all429 decisions and root witnesses
before acceptance. The universal coverage is Section4; a bare finite
absence would not suffice. Together these prove that NO cubic number
field has maximal-order discriminant21 or189.

##### 6. Consequences of the empty complete real cubic census

By Sections4--5 no totally real cubic FIELD has maximal discriminant21
or189. A degree3 etale algebra is either a cubic field,
Q times a quadratic field, or Q^3. R cannot be the first by the census,
or the last since Disc(Q^3)=1. Hence R=Q x F' with F' real quadratic.
An odd quadratic field discriminant is squarefree and1 modulo4.
Thus189, divisible by9, is impossible, while21 is fundamental and
determines F'=Q(sqrt21). Therefore

    R=Q x Q(sqrt21), Disc(O_R)=21.

Its local exponent at3 is1. By the exact local identification in
Section2, M_3 must be Q3^2 times a ramified quadratic (indeed the
quadratic Q3(sqrt21)). In particular Disc(O_M)=25725; the231525
alternative and both L35 wild-complement witnesses are excluded.

The action homomorphism S4 -> S3 on pair partitions has kernel
V4={1 and the three double transpositions}. Since R has Galois orbit
degrees1,2, the image of G is exactly C2 and fixes one partition.
Thus G is contained in its preimage, a subgroup of S4 of order8.
Section3 supplies a subgroup D4 of order8 already inside G. Therefore
G equals this order8 dihedral group, without requiring a classification
of all transitive subgroups of S4.

Choose labels with the fixed partition {{0,2},{1,3}}, r=(0123),
s=(13). The point stabilizer H of0 in G is{1,s}; M is its fixed
field in the global normal closure. A quadratic subfield of M
corresponds to an order4 subgroup of G containing H. The only one
is J={1,r^2,s,r^2*s}. For an explicit proof, the three order4
subgroups are <r>, <r^2,s>, <r^2,r*s>; only the middle contains s.
This list also follows by considering whether an order4 subgroup
contains r or r^3, and otherwise using the four reflections with
r^2. The finite certificate independently enumerates all subsets,
checks subgroup closure, and finds exactly this one overgroup.
Hence M has a UNIQUE quadratic subfield F. It need not be the
different quadratic factor F' of R.
Indeed s is a transposition on Omega, so it is not in the kernel V4
of the partition action; that other index2 subgroup defines F'.

##### 7. Identify the contained quadratic field

The tower discriminant formula for M/F/Q is

    Disc(O_M)=Disc(O_F)^2 * N_{F/Q}(d_{M/F}),

where d_{M/F} is the relative discriminant ideal and its norm is a
positive integer. Since Disc(O_M)=3*5^2*7^3, Disc(O_F) is odd,
is not divisible by3, and has no prime support outside5,7. It is an
odd fundamental quadratic discriminant, hence squarefree and1mod4.
Also7 MUST ramify in F: the embedding F into M and the fact that
M_7 is a totally ramified FIELD imply F_7 is a quadratic field (a
split algebra cannot embed in a field), of residue degree1.
Thus the only possible quadratic discriminants are -7 and -35.

At2, F_2 likewise embeds in the unramified quartic field M_2=U4.
It is the unique unramified quadratic subfield U2. For an odd quadratic
discriminant d,2 splits when d=1mod8 and is inert when d=5mod8.
One can read this directly from the integral polynomial
X^2-X+(1-d)/4 modulo2. Since -7=1mod8 and -35=5mod8, the
unramified inert case selects F=Q(sqrt(-35)). Finally,

    N_{F/Q}(d_{M/F})=25725/(-35)^2=21.

The rational factors of M_3 imply F_3 is split (compose the embedding
with a projection M_3->Q3); this agrees with -35=1mod3. At5 each
quadratic factor of M_5 receives an embedding from the ramified
quadratic F_5, so each is isomorphic to F_5. These consequences are
necessary conditions only. Classifying quadratic extensions over F
with relative discriminant norm21 is a separate, unexecuted obligation.

##### 8. Evidence boundary

This universal bound, local algebra argument, subgroup interpretation
and full signed Fermat implication are working E1 arguments. E2 covers
only the explicit finite polynomial and permutation certificate. No
enumeration of quartic fields, no existence of a Fermat realization,
no classification of irreducible septics, and no Beal verdict follow.
Independent review must check both the statement and these bridges,
not only accept a CAS group label, a hash, or the finite checker exit.

### Source applicability

#### T190 real cubic bound and source applicability

2026-09-27, /root/t188_sources. The complete bound below was written
and independently reviewed before target enumeration; its initial memo
SHA256 was ce4ccf13055268aa8548bae89c609f351c207088fe228432ccf11d8b0cb258e8.
This finalized memo adds live primary-source verification. This author
performed no target enumeration or controller mutation.

##### Complete elementary real cubic generator bound — GO

Let L/Q be any totally real cubic number field, O_L its maximal order,
and D its field discriminant, with 0<D<=189. There is an integral
generator alpha of L with monic minimal polynomial

    X^3+aX^2+bX+c, |a|<=1, |b|<=5, |c|<=6.

Thus the inclusive box of 3*11*13=429 coefficient triples covers every
such field, possibly repeatedly. This does not assume monogenicity of
O_L, nor bound the discriminant of an arbitrary defining polynomial.

Embed O_L in R^3 by its three real embeddings. Write Phi for this map,
e=Phi(1)=(1,1,1), and T2(u)=sum_i sigma_i(u)^2. Then ||e||^2=3,
<Phi(u),e>=Tr(u), and the lattice Phi(O_L) has covolume sqrt(D):
the Gram determinant of an integral basis is its discriminant.
The vector e is primitive because O_L intersect Q=Z; more explicitly,
Phi(O_L) intersect R*e=Z*e, since an element with all conjugates equal
has degree1 in characteristic0. Hence e extends to a lattice basis.
Orthogonal projection p onto e-perp therefore gives a genuine rank2
lattice Lambda with area sqrt(D)/sqrt(3). This follows by multiplying
the projected basis area by the perpendicular length ||e||; no dense
projection or nonintegral basis is used.

For completeness the planar Hermite bound has an elementary proof.
Choose a shortest nonzero vector u in any rank2 lattice. It is primitive,
so extends to a basis(u,v). Add an integral multiple of u to v to make
its component parallel to u have length at most ||u||/2. Minimality
gives ||v||>=||u||, so its perpendicular component has length at least
sqrt(3)*||u||/2. Consequently the area is at least
sqrt(3)*||u||^2/2, and the shortest squared length is at most
(2/sqrt(3))*area. This proves the upper bound gamma2<=2/sqrt(3)
needed here (the hexagonal lattice gives equality).

Lift a shortest nonzero vector of Lambda to beta in O_L. Subtract an
integer m so that alpha=beta-m has trace in{-1,0,1}. The projection
does not change. Pythagoras and the proved planar bound yield

    T2(alpha) <= Tr(alpha)^2/3 + (2/3)*sqrt(D)
              <= 1/3 + (2/3)*sqrt(189) < 10.

The last strict inequality is exact: 4*189=756<29^2=841.
Nonzero projection makes alpha nonrational. By the tower law its degree
divides the prime degree3, so Q(alpha)=L. This is where the prime-degree
hypothesis is essential; a quartic short element need not generate.

For the three conjugates alpha_i, set s1=sum alpha_i and
s2=sum alpha_i^2=T2(alpha). The integral coefficients satisfy a=-s1,
2b=s1^2-s2, and c=-product alpha_i. Therefore

    |a|<=1,
    2|b|<=1+T2(alpha)<11, hence |b|<=5,
    |c|^2<= (T2(alpha)/3)^3 <1000/27<49, hence |c|<=6.

The product inequality is arithmetic-geometric mean applied to the
three nonnegative squares; the final bounds use integral coefficients.
All endpoints of the proposed box are included. Coverage is proved
without any assumption about the actual output of enumeration.
Irreducibility and the maximal-order discriminant must still be checked.
In particular, polynomial discriminant ratios that are squares for both
21 and189 cannot decide the field discriminant by first-match labeling.

This is the degree3 case of Hunter's lattice bound, proved here in full.
Its only assumptions are total reality, degree3 and 0<D<=189; no
Diophantine positivity/primitivity, GRH, or external field table is used.
The Fermat reduction and any eventual census are separate obligations.

##### Primary sources: exact statements, versions and applicability

**Hunter cross-check.** John Voight, *Enumeration of totally real
number fields of bounded root discriminant*, ANTS VIII, LNCS5011
(Springer,2008),268–281. The [author's corrected manuscript](https://jvoight.github.io/articles/ANTS144-fixed-errata-052714.pdf),
**section2.1, Lemma3, physical PDF p3**, gives an integral alpha outside Z,
0<=Tr(alpha)<=n/2, with

    T2(alpha)<=Tr(alpha)^2/n+gamma_(n-1)*(|D|/n)^(1/(n-1)).

Remark4, PDF p4, includes gamma2^2=4/3 and warns that alpha may generate
a proper subfield in composite degree. Degree3 removes that obstruction.
The [errata dated27 May2014](https://jvoight.github.io/articles/ANTS144-errata.pdf)
concern relative enumeration on p9 and do not amend this lemma. This is
a published primary research paper quoting Hunter, with a corrected
author version; the complete special-case proof above is our coverage
argument. No GRH-conditional bound, field table, or software result from
the paper is used. Its implementation and tables are discussed in the
article; neither is required here.

**Canonical resolvent.** Max-Albert Knus and Jean-Pierre Tignol,
*Quartic exercises*, Int. J. Math. Math. Sci.2003(68),4263–4323,
DOI [10.1155/S0161171203203458](https://doi.org/10.1155/S0161171203203458).
We pin the [49-page author manuscript](https://www.math.uni-bielefeld.de/lag/man/106.pdf),
listed as2003 on [Knus's publication page](https://people.math.ethz.ch/~knus/publications.html).
It is undated internally; its numbering differs from the published
61-page version. All following locators refer to the pinned manuscript.
Example1.1, p3, defines the three pair partitions. Section2, pp7–8,
identifies finite etale algebras contravariantly with finite continuous
Galois sets. Theorem2.5, pp10–11, identifies the embeddings of R(E)
with the partition set of the embeddings of E. Section5.1, p38,
proves the canonical identification R({x} disjoint-union Y)=Y when x
is fixed. These statements allow arbitrary fields and etale products,
including the reducible local complement at3. We use that paragraph,
not Proposition5.3's narrower and unwarranted wording “cubic field”.
No code or external data is needed.

**Galois sets and Hensel.** The Stacks Project, maintained primary
reference, live snapshot27 September2026:
[Lemma58.2.2, tag03QR](https://stacks.math.columbia.edu/tag/03QR)
gives the equivalence between etale schemes over any field K and
continuous sets for Gal(Ksep/K); finite objects give the required
algebras. [Lemma10.153.3(1)–(2), tag04GG](https://stacks.math.columbia.edu/tag/04GG)
gives simple-residue-root lifting in a henselian local ring;
[Lemma10.153.9, tag04GM](https://stacks.math.columbia.edu/tag/04GM)
makes every complete local ring henselian. Apply them to O_E for a
finite extension E/Q7 and T^4-pi^4/(7u) at residue root1: derivative4
is a unit. Source code/history are publicly linked by the project;
tags plus retained HTML hashes identify the consulted statements.

**Local fields and quadratic integers.** J.S. Milne,
[*Algebraic Number Theory*, v3.08,19 July2020](https://www.jmilne.org/math/CourseNotes/ANT.pdf),
author's published-online course notes,166 PDF pages. Printed pages
are two less than physical PDF pages. Exact relevant locators:

- Introduction, p8, and Example2.41, p39: integral basis and discriminant
  of Q(sqrt d), squarefree d;
  it is {1,(1+sqrt d)/2} for d=1 mod4, otherwise {1,sqrt d}.
- Remark2.25, p34: discriminants change by the square of the index.
  Proposition2.40, pp39–40: field discriminant sign=(-1)^r2.
- Theorem3.35, pp60–61: prime ramification is equivalent to divisibility
  of the maximal discriminant, assuming the integral closure is free
  over the base Dedekind ring. Here the base is Z, so this holds.
- Theorem7.38, p123: finite separable extensions of a complete discretely
  valued field have a unique extended valuation and are complete.
- Proposition7.50, pp127–128, Example7.54, p129: unramified extensions
  correspond to residue extensions; over Qp they are unique and cyclic.
- Proposition7.55, pp129–130, Remark7.56, p130: total ramification is
  equivalent to an Eisenstein generator; a uniformizer generates the
  full valuation ring over the base valuation ring.
- Theorem7.58 and Corollary7.59, pp130–131: inertia fixes the maximal
  unramified subfield; tame inertia is cyclic for finite residue fields.
- Proposition8.2, p136: tensoring a finite separable extension with a
  completion yields the product of its completions.

These are unconditional characteristic0 applications with finite,
perfect residue fields. No number-field tables or code from these
notes are inputs. The live PDF was readable through the web tool;
a direct download returned HTTP406, so we reused the earlier pinned
v3.08 archive, as recorded in retrieval.json.

**Tower discriminants.** Brian Conrad,
[*Math248A: Transitivity of discriminants*](https://math.stanford.edu/~conrad/154Page/handouts/transdisc.pdf),
undated two-page author handout, live checked27 September2026.
The unnumbered formula on p1, proved on pp1–2, is

    d(A''/A)=d(A'/A)^[F'':F'] * Norm_(A'/A)(d(A''/A')).

Assumptions: A is Dedekind, F''/F'/Frac(A) is finite separable,
and A',A'' are the respective integral closures. The proof localizes
at primes before using bases; no global relative integral basis or
relative monogenicity is assumed. Take A=Z, A'=O_F, A''=O_M.
As ideals this gives |Disc(M)|=|Disc(F)|^2 Norm(d(M/F)); since M
has signature(0,2), its signed discriminant is positive as used in
proof section7. This is primary author exposition, not a journal
publication or external dataset.

**PARI reference contract.** The PARI Group's
[official nflist entry](https://pari.math.u-bordeaux.fr/dochtml/html/Galois_theory_and_class_field_theory.html#nflist)
was checked live. We also reuse the exact installed **PARI/GP2.17.3**
manual extraction and version record from T189. Its original
usersch3.tex hash is recorded in pari-installed-manual.json.
In the entry `nflist(G,{N},{s=-1},{F})`, positive integer N means
exact absolute field discriminant; s counts complex places. Thus
`nflist("S3",21,0)` and `nflist("S3",189,0)` use totally real
cubics and exact N, with G an actual PARI **t_STR**. Omitting N gives
examples; optional F imposes an unwanted additional restriction.
S3 computations are on the fly and require no nflistdata table.
The stated GRH caveat is explicitly for degree>3, so neither cubic
reference call is GRH-conditional. The retained nfbasis/nfdisc/nfinit
entries distinguish maximal discriminants from polynomial discriminants;
nfisincl/nfisisom require irreducible field inputs. These routines share
PARI dependencies and are not an independent completeness proof.
Official source releases are available from the
[PARI download archive](https://pari.math.u-bordeaux.fr/download.html).

##### Applications proved here or in the root proof, not quoted theorems

Restriction of a Galois action to a local decomposition group preserves
the partition construction. Thus the fixed-rational-embedding bijection
at3 is an isomorphism of actual etale algebras, including wild inertia;
it transfers their maximal orders and discriminants. It does not assert
equality between quartic and cubic polynomial discriminants.

At7 Hensel gives beta^4=7u. Eisenstein and total ramification imply
E=Q7(beta), disjoint from the unramified Q7(i). The explicit order8
automorphisms in proof section3 prove D4. The distinct, equivariant
partition values0,+/-2i*beta^2 give the actual local algebra
Q7 times Q7(sqrt(-7u)). Its uniformizer basis has discriminant -28u,
of valuation1. At5 a tame inertia generator swaps both ramified
quadratic pairs, so acts trivially on partitions even for nonisomorphic
factors. The remaining unramified and real-place deductions use the
explicit permutations and the preceding source contracts.

For squarefree d, computing the determinant of the trace pairing of
Milne's quadratic bases gives discriminant d if d=1mod4, otherwise4d.
Hence odd fundamental quadratic discriminants are squarefree and1mod4.
The integral polynomial X^2-X+(1-d)/4 distinguishes split/inert at2
by its reduction, with simple-root lifting in the split case. These
elementary deductions justify both uses in proof sections6–7.
For the cubic reference calls,21 and189 are nonsquares. The Vandermonde
square root of a cubic polynomial discriminant changes by permutation
sign, while the field discriminant differs by an index square. Thus a
cubic field of either discriminant has transitive group S3, not C3.

The source and bound hypotheses themselves require no Diophantine
positivity or primitivity. Their application retains EVERY signed,
nonzero primitive triple in statement.txt and the earlier accepted
indexed local premises. No assertion about the finite certificate's
correctness is supplied merely by a source citation. The full universal
conclusion remains E1 and requires the root proof and independent review.

**Source applicability verdict: GO.** No unresolved interpretation gap
blocks these uses. Publisher access for Knus–Tignol was unavailable in
the web tool; the complete primary author manuscript is accessible and
versioned separately, with all cited locators checked there. No journal
pagination is silently assigned to that manuscript. This note promotes
no evidence level and supplies no quartic census or Beal verdict.

The source applicability review binds the root's complete statement and
proof read on27 September2026:

- `statement.txt`: SHA256 `5a83ee3378462aedd579e8790d68e979fde76899eabb15b458296a2e1b230ff7`.
- `proof.md`: SHA256 `ac3602adf0c368eac9c48415e5764cea59f8baa032a310b6db072d7201b29765`.

These hashes identify the reviewed bytes, not mathematical truth.

##### Retained source bytes

Files below are relative to this package. Retrieval URLs, UTC timestamps,
HTTP metadata, and explicit reuse provenance are in live-sources/retrieval.json.
The .txt files are pdftotext -layout derivatives; PDFs remain authoritative.

| File | SHA256 |
|---|---|
| `live-sources/conrad-transitivity-discriminants.pdf` | `f80a3bd96a8321a83d54f16952441442b1a095b6747f03639b569fe6dc3d4e1f` |
| `live-sources/conrad-transitivity-discriminants.txt` | `21d9099e957716cf1c553926fd1f207c1ec83ce66cf7f13a97679b55016d1ca6` |
| `live-sources/knus-author-publications.html` | `42b0fb9e80908b0aab2c043b0b1ec4de8fbca22c31233800ce5c10f87b70a916` |
| `live-sources/knus-tignol-quartic-exercises-preprint.pdf` | `5efea9b105a2dc28165efa871f06aad08e6af9f6840456c06969ec969c221b8f` |
| `live-sources/knus-tignol-quartic-exercises-preprint.txt` | `ca9afe12feaad16411055444edc1959b104bfbd34324f5bc0ff37c10269216c6` |
| `live-sources/milne-ant-2020.pdf` | `24b83c789a89f25aebffb3cbe4ae5ca29edd0075acc072de093d140770630847` |
| `live-sources/milne-ant-2020.txt` | `1f72dd44459132a71dfeaaead20dcfc0ddf13decb750d1c0342672d37bbff47b` |
| `live-sources/pari-2.17.3-field-contracts.tex` | `573047c2dd60aed4aa67a4537abe04b4974fb3d2e423b1bf83049b75be0ef3f7` |
| `live-sources/pari-galois-current.html` | `e2c40b8ce2703d1d1c4bcccdbd8c2170bb922b677d8e8179f8d8a2267db3c564` |
| `live-sources/pari-installed-manual.json` | `284d1ea6716b2a51c93a48ca09cad5bda091a2e9525f4f11f793152b69d90170` |
| `live-sources/retrieval.json` | `eca901a45953fbe7be083e2db1a2dcebcfcd4ec812d35c5c024b9a68cdcbded3` |
| `live-sources/stacks-03QR.html` | `2e0b496c8a5dc42265bc9708acbc1d0913e28a6c43d34b8fe04c4d9d6e3c991d` |
| `live-sources/stacks-04GG.html` | `698f3f4e6ecebf42ea6760d2c51e2c5aed3d8f015c82c06ae7bcada879a389de` |
| `live-sources/stacks-04GM.html` | `c7bba989c27e8c1744fc62ced692baab7ba38a9eb9383b200b335f5d075d9c40` |
| `live-sources/voight-totally-real-2014.pdf` | `41f1fd96eeacb6e78766ba949fd721a0061ef3367c040e8d486905f7b331f8b6` |
| `live-sources/voight-totally-real-2014.txt` | `2238add3eb1a1cbc5689ff05468666942b697fea5e4f2950ac80526b421e497c` |
| `live-sources/voight-totally-real-errata-2014.pdf` | `7d7a34baed5587a774a14fd06d5723ea09a451936d6d1081779b745c5a6f6b65` |
| `live-sources/voight-totally-real-errata-2014.txt` | `dd5a4d76519e15e720f93067395211b682391f6bdb0c08ed3de9ef69d1944b04` |

<a id="s191"></a>

## 191. Quartic partner census

Statements and finite conclusions

**C174.** Let F=Q(sqrt(-35)), omega=(1+sqrt(-35))/2, with its specified
Q-structure. Among ALL quadratic FIELD extensions M/F whose relative
discriminant ideal has absolute norm21 and whose local algebras satisfy
M_(2)/F_(2) unramified quadratic FIELD, M_(5)=F_(5) x F_(5), and
M tensor Q3=Q3 x Q3 x Q3(sqrt21), there are exactly TWO
F-isomorphism classes: F(sqrt(omega+3)) and F(sqrt(4-omega)).
They are conjugate and Q-isomorphic, but not F-isomorphic.
At7 each is totally ramified quartic overQ7; outside3,5,7 it is
unramified overQ. Both have signature(0,2) and normal closure group D4(order8).

Thus there is exactly ONE Q-isomorphism class in this census, represented
by Q(theta), theta^4-theta^3+3theta^2+3theta+9=0, maximal-order
discriminant25725, with integral basis
(1,theta,1+theta-theta^2/3+theta^3/3,1-theta+theta^2).
Its unique quadratic subfield is Q(sqrt(-35)). In this representative
Omega=1+2theta-theta^2/3+theta^3/3 and Z=-1+theta^2/3-theta^3/3
satisfy Omega^2-Omega+9=0 and Z^2=3+Omega; the conjugate F-embedding
uses1-Omega with the sameZ.

Consequently, for EVERY signed x,y,z inZ withxyz!=0,
gcd(|x|,|y|,|z|)=1,x^5+y^3=z^7, if
Q[T]/(15T^7-35T^6+21T^5-x^5/z^7)=L x M with fielddegrees3,4,
then M is Q-isomorphic to the quartic field above, and L is either
Q(cuberoot35) or Q(cuberoot175), with105|y,z odd,5 not dividingz.
These give the complete NECESSARY product-algebra list for this branch,
not realization of either algebra by a Fermat solution.

This universal working E1 statement uses a proved complete squareclass
domain and separately checked finite certificates. It does not exclude
the(3,4) branch, classify irreducible septics or all(5,3,7) solutions,
or prove/disprove the Beal conjecture. Number-field existence is distinct
from existence of a Fermat solution.

**C176.** In the quadratic ring Z[omega],omega^2-omega+9=0, the EIGHT specified
radicands epsilon*(omega+3)*omega^e and their conjugates,
epsilon in{-1,+1},e in{0,1}, have the exact coefficient,norm and
local-residue records in the canonical certificate. Checking ALL12
unit residuesu modulo4 for EACH radicand gives96dyadic rows and16
admissible rows; each admissible row has trace1. Combined with the
specified unit-square residue tests at3 and5, exactlyomega+3 and4-omega
pass allthree filters. No other member of this fixed eight-element
domain passes them.

Their exact quartic models are both Z^4-7Z^2+21. The certificate gives
full-rank Omega,Z images into Q[T]/(T^4-T^3+3T^2+3T+9), identifying
both models with this degree4 field and conjugating the base embedding.
Writingt for the imageofT, the ordered basis
(1,t,1+t-t^2/3+t^3/3,1-t+t^2) is a unital multiplication-closed order
with trace discriminant25725. Exhaustive projective denominator checks
at EVERY square-dividing prime,5 and7 (156+400=556 directions), exclude
every integral enlargement and prove this order maximal. All specified
root-image and full-rank identities, including the source-model match,
hold exactly.

This finite E2 statement concerns only these explicit radicands,96rows,
one fixed quartic field/order and its exact certificates. It does not
include completeness over all quadratic extensions, universal local
interpretation, Q-isomorphism classification of all candidates, or the
Fermat implication; those are separate E1 arguments.

### Proof

#### T191 — complete quartic partner census

Working universal E1 proof; finite certificates have the separate scope
in finite-statement.txt. The squareclass and dyadic lemmas were written
and independently reviewed BEFORE target enumeration. Source locators
and the full pre-enumeration derivations are in source-applicability.md.
Acceptance requires the canonical checker and full independent review.

##### 1. Quadratic base and its ideal classes

Fix F=Q(sqrt(-35)), omega=(1+sqrt(-35))/2, kappa=omega+3.
We distinguish F-isomorphisms, which fix this specified base embedding,
from Q-isomorphisms. Write bar for conjugation on F.
The maximal order is O_F=Z[omega], omega^2-omega+9=0, Disc(F)=-35.
For integers a,b its norm form is

    N(a+b*omega)=a^2+a*b+9*b^2=(a+b/2)^2+35*b^2/4.

For b!=0 this exceeds3. Consequently O_F^*={+1,-1} and no integral
element has norm3. Minkowski's ideal-class bound in this imaginary
quadratic field is(2/pi)*sqrt35<4: pi>3 andsqrt35<6 suffice.
Every ideal class therefore has an integral representative of norm1,2
or3. The minimal polynomial modulo2 is irreducible, so2 is inert;
there is no norm2 ideal. Modulo3 it has simple roots0,1, giving

    p=(3,omega), q=(3,omega-1), p*q=(3).

Norm(omega)=9; omega lies in p but not q, so(omega)=p^2. A principal
p would have a generator of norm3, impossible. Thus Cl(F)=C2 with
nontrivial class[p]=[q]. The units and this ideal2-torsion both matter.

At7 the polynomial has a double root4. Since the ring is already the
maximal order, r=(7,omega-4) is the unique prime, Norm(r)=7,(7)=r^2.
Norm(kappa)=21 and its residues at p,q are0,1; it also vanishes at r.
Unique ideal factorization gives(kappa)=p*r,(barkappa)=q*r, and
(baromega)=q^2. These arguments use maximal ideals and exact norms,
not an unverified class-number computation or arbitrary power order.

##### 2. Complete eight-squareclass domain

Let M/F be ANY quadratic FIELD extension with relative discriminant
ideal of absolute norm21, and unramified completion above2. Every
quadratic extension in characteristic0 is F(sqrt(alpha)) for a class
alpha in F*/F*^2. The discriminant ideal is either p*r or q*r.
At an odd residue characteristic, the radicand has odd valuation
exactly when the quadratic extension is ramified. After removing an
even power of a uniformizer, odd valuation gives a tame Eisenstein
quadratic with discriminant exponent1; a unit with square residue
lifts to a square by Hensel, and a nonsquare residue gives an unramified
quadratic. At2 unramifiedness forces even valuation of alpha: otherwise
the valuation of sqrt(alpha) has denominator2. Thus odd valuations
occur exactly at{p,r} or{q,r}, with ALL other valuations even.

In the first orientation (alpha/kappa)=J^2 for a fractional ideal J.
Since Cl(F)=C2, J=(beta)*p^e for beta inF*,e in{0,1}. Taking squares
and using(omega)=p^2 leaves a unit epsilon=+1 or-1. Hence

    alpha = epsilon*kappa*omega^e * beta^2.

Conjugation gives the other orientation. EVERY M under consideration
is therefore represented by one of the eight squareclasses

    epsilon*kappa*omega^e or epsilon*barkappa*baromega^e,
    epsilon in{+1,-1}, e in{0,1}.

They are distinct over F. Orientations have different odd-valuation
support. A square equal to +/-omega would make p principal upon
taking ideals; the conjugate argument uses q. Finally -1 is not a
square: its square root would be an integral unit of O_F, whereas
both of its units have square1. This also separates the signs.
Each class defines a field, since its valuation at r is odd. Equivalently
its norm21*9^e is a nonsquare in Q, which a square in F cannot have.

No member of the domain has been omitted on the basis of a predicted
quartic model. The class-group contribution omega is indispensable.

##### 3. Exact necessary and sufficient local filters

All eight displayed radicands are integral, and units at the primes
over2 and5. Here 'unit' means local unit; they are not global units.
Their valuations at(p,q,r) are(1+2e,0,1) in the first orientation
and(0,1+2e,1) in the second. At every other odd prime they are units.
Thus the only remaining possible unwanted ramification is dyadic.

For K=F_(2), its ring O=Z2[omega] has residue field k=F4 and
uniformizer2. Given ANY alpha inO^*, enumerate the12 unitsu inO/4O.
For everyu withu^2=alpha mod4, compute

    c=(u^2-alpha)/4 mod2,
    t=Tr_(F4/F2)(c/ubar^2).

The extension K(sqrt(alpha)) is the unramified quadratic FIELD iff
such a u has t=1. The proof is elementary. The integral polynomial
Z^2-uZ+(u^2-alpha)/4 has discriminant alpha and defines the same
etale algebra. Its reduction has nonzero linear coefficient. Scaling
by ubar gives V^2+V+c/ubar^2, irreducible overF4 exactly when the
trace is1. Trace0 gives two simple roots and hence the split algebra.

For necessity, choose an integral generator y of the unramified
quadratic with residue outsideF4. Its trace t0 is a unit, since
ybar+ybar^4!=0. Its discriminant delta=t0^2-4N(y) is a unit in the
squareclass of alpha. Write alpha=v^2*delta; v is a unit. Then
u=v*t0 gives the required congruence and trace1. In the split case
take u=sqrt(alpha), obtaining trace0. Therefore the absence of any
admissible u characterizes a ramified quadratic in this unit domain.

Changing a lift u by4h does not change c modulo2. Changing alpha by8h
does not either. All admissible u have the same nonzero residue, and
if u'=u+2h the trace argument changes by
(hbar/ubar)+(hbar/ubar)^2, of trace0. Thus the finite mod4/mod8 test
is complete and independent of choices. Every candidate receives ALL
12 rows; trace0 is never accepted as the required unramified field.

For alpha=a+b*omega, the residue at the unramified prime above3 is
a+b modulo3 in the first orientation and a modulo3 in the second.
That completion splits iff this residue is1. The norm identity

    N(alpha)=21*9^e

proves the exact remaining local field: the product of the two Q3
components is21 times a rational square. If the unit component is a
square, the ramified component has squareclass21. Hence M_3 is
Q3^2 x Q3(sqrt21), with no extra unit ambiguity.

At5, omega maps to3 in its residue field F5. The radicand is locally
square iff a+3b modulo5 is1 or4, since2 is a unit and Hensel applies.
This is exactly the requirement M_5=F_5 x F_5. At7 its odd valuation
gives a ramified quadratic above the totally ramified quadratic F_7;
therefore M_7 is a totally ramified quartic. For candidates passing the
dyadic test, outside3,5,7 the absolute field M/Q is unramified. Since
F is imaginary, M has signature(0,2).

These filters are both necessary and sufficient for the stated local
conditions and relative discriminant norm21. At odd primes p andr the
relative discriminant exponent is1, at q it is0 (or withp,q reversed),
and the dyadic field condition makes that prime unramified. Thus the
relative discriminant ideal is exactly p*r orq*r, of norm21.

##### 4. Actual complete finite result

Producer and independent checker cover every squareclass and all96
dyadic unit rows. For each orientation the same sign/exponent decisions
occur, while the two coefficients and the ramified3 prime are conjugate:

| sign,e | first alpha[a,b] | conjugate alpha[a,b] | pass2 | pass3 | pass5 |
|---|---|---|---|---|---|
| -1,0 | [-3,-1] | [-4,1] | false | false | true |
| -1,1 | [9,-4] | [5,4] | true | false | false |
| +1,0 | [3,1] | [4,-1] | true | true | true |
| +1,1 | [-9,4] | [-5,-4] | false | true | false |

There are16 admissible dyadic rows, four for each of the four candidates
passing at2; their traces are1. All other candidates have no admissible
row. The only simultaneous survivors are kappa and barkappa. The
complete F-isomorphism census is therefore precisely

    F(sqrt(omega+3)), F(sqrt(4-omega)).

They are not F-isomorphic by the different odd-valuation supports.
The independent checker derives these decisions without importing PARI
or producer arithmetic. The finite certificate alone does not supply
Section2's universal coverage or Section3's local interpretation.

##### 5. Absolute fields, complete isomorphism grouping and orders

For alpha=a+b*omega, all eight candidates have b!=0. If z^2=alpha,
then omega=(z^2-a)/b, so z generates the degree4 field overQ and has
minimal polynomial

    P_alpha(Z)=Z^4-(2a+b)*Z^2+(a^2+a*b+9*b^2).

Conjugation changes(a,b) to(a+b,-b), leaving this polynomial unchanged.
The map fixing Z between the two presentations conjugates the embedded
F: it is a Q-isomorphism, not an F-isomorphism. In the surviving case
this model is Z^4-7Z^2+21.

For completeness of grouping by sign and exponent, do not apply the
Fermat-conditional C172 to arbitrary constructed fields. Each candidate
already contains F, so its Galois action preserves the two blocks from
the quadratic tower and lies in an order8 stabilizer insideS4. Its
completion at7 is totally ramified quartic. The generic local argument
from T190 applies to EVERY such Q7 field: rescale a uniformizer by
Hensel to beta^4=7u; adjoining i gives a splitting field of degree8
with rotation/reflection satisfying D4. This local group is a subgroup
of the global group, so the latter is D4. Label the four embeddings so
r=(0123),s=(13); their point0 stabilizer is H={1,s}. The order4
subgroups are <r>,<r^2,s>,<r^2,r*s>, and only the middle one contains
H. This list follows by whether a subgroup contains r orr^3; otherwise
its reflections must pair withr^2. Thus F is the unique quadratic
subfield. Any Q-isomorphism between candidates must restrict to identity
or conjugation on F. Section2's distinctness and the explicit conjugate
pairing therefore give COMPLETE Q-deduplication. Only one absolute
isomorphism class survives.

The certified representative is

    Q(theta), theta^4-theta^3+3theta^2+3theta+9=0,
    Disc(O_M)=25725,
    integral basis (1,theta,1+theta-theta^2/3+theta^3/3,
                    1-theta+theta^2).

Exact elements are

    Z=-1+theta^2/3-theta^3/3,
    Omega=1+2theta-theta^2/3+theta^3/3.

They satisfy Omega^2-Omega+9=0, Z^2=3+Omega, and both bases
(1,Z,Z^2,Z^3),(1,Omega,Z,Omega*Z) have full rank. For barkappa use
the same Z and replaceOmega by1-Omega. Thus every surviving relative
field, with its specified F-embedding, has an explicit isomorphism to
the representative. The polynomial predicted by source Proposition4.3
is verified by these identities after filtering, never used as a
field-list assumption.

The independent checker initially treats Q[T]/(g) merely as a dimension4
algebra. The Omega,Z identities identify it with the field F(sqrt(alpha)):
genuine nonsquareness follows independently from N(alpha)=21*9^e,
which has odd7-adic valuation. Thus irreducibility is certified without
trusting a CAS factorization. It checks the displayed integral basis
has full rank, contains1, has integral multiplication constants, and
has trace-pairing discriminant25725. Closure and Cayley--Hamilton make
this a genuine order. Here its basis determinant relative to the power
basis is -1/3, so the defining polynomial has discriminant
9*25725=231525 and its power order has index3. This is compatible
with C172's exclusion of MAXIMAL discriminant231525. Polynomial and
maximal discriminants are not interchangeable.

If the order were nonmaximal, for somep withp^2 dividing its discriminant
there would be an integral h/p outside it. Normalize the nonzero residue
h modulo p to a projective vector. Multiplying by an integer prime top
and adding an element of the order preserves integrality in both
directions by Bezout. Hence testing all projective vectors loses none.
The checker visits every156 vectors forp5 and400 forp7, testing all
four characteristic coefficients c_i(h) for divisibility byp^i. These
are equivalent to integrality of h/p. Every nonzero direction fails,
proving maximality. The algorithm derives all relevant primes from
the actual order discriminant, so an auxiliary prime cannot be omitted.

The tower formula agrees with the certified field discriminant:
(-35)^2*21=25725. This is an independent arithmetic consistency check,
not a replacement for the complete order certificate.

##### 6. Fermat application and evidence boundary

Take EVERY signed x,y,z inZ withxyz!=0,gcd(|x|,|y|,|z|)=1,
x^5+y^3=z^7. PutK=Q[T]/(15T^7-35T^6+21T^5-x^5/z^7).
If K=L x M with fields of degrees3,4, C172 supplies the unique
quadratic base F, relative discriminant norm21 and EVERY local
hypothesis used in Sections2--3. Therefore M is the unique absolute
field just certified. C170 supplies L=Q(cuberoot35) orQ(cuberoot175),
and105|y,z odd,5 not dividingz. These are the two possible product
algebras for the entire(3,4) branch; the degree7 field branch remains.

This proves existence and uniqueness of the specified NUMBER FIELD
class, not existence of a Fermat solution giving either product. It
does not exclude the(3,4) branch or classify irreducible septics. Full
squareclass coverage, local interpretation and Fermat implication remain
working E1; the exact8-class/96-row/order/image certificate has the
separate E2 scope. No Beal proof/disproof, E4/E5 or publication claim.

### Source applicability

#### T191 squareclass completeness and source applicability

2026-09-27 UTC, /root/t188_sources. The complete lemma section below
was written and independently reviewed before target filtering. This
finalized memo adds primary-source metadata and final proof bindings.
No candidate filter, field census, or controller mutation was performed
by this author.

##### Complete domain of eight F-squareclasses — GO

Put F=Q(sqrt(-35)), omega=(1+sqrt(-35))/2 and kappa=omega+3.
Let bar denote the nontrivial automorphism of F. Thus

    omega^2-omega+9=0, bar(omega)=1-omega, bar(kappa)=4-omega.

The standard quadratic integral-basis formula gives O_F=Z[omega]
and Disc(F)=-35. The norm of a+b*omega is a^2+a*b+9*b^2,
equal to (a+b/2)^2+35*b^2/4. For b!=0 this exceeds3.
Thus the only units are +/-1, and no algebraic integer has norm3.

Minkowski's bound for an imaginary quadratic ideal class is
(2/pi)*sqrt35<4: pi>3 and35<36 suffice. Every class has an integral
ideal representative of norm1,2 or3. Modulo2 the polynomial of omega
is X^2+X+1, irreducible, so2 is inert and there is no ideal of norm2.
Modulo3 it has the distinct roots0,1. Hence the only norm3 ideals are

    p=(3,omega), q=(3,omega-1), p*q=(3).

Since Norm(omega)=9, omega lies in p and not q, unique ideal
factorization gives (omega)=p^2. Neither p nor q is principal:
a generator would have absolute norm3. Consequently the class group
is exactly C2, represented by O_F and p, with [q]=[p].

At7 there is one prime r=(7,omega-4), with Norm(r)=7 and(7)=r^2.
Indeed the polynomial of omega modulo7 has the double root4, and
O_F is already the maximal order. Norm(kappa)=21; its residues at
p,q are0,1 respectively, and it vanishes at r. Thus the exact identities
are (kappa)=p*r and (bar(kappa))=q*r. The conjugate identity
(bar(omega))=q^2 follows as well.

Let M/F be ANY quadratic FIELD extension whose relative discriminant
ideal has absolute norm21 and whose completion over2 is unramified.
Write M=F(sqrt(alpha)) for alpha in F* modulo F*^2. Its discriminant
ideal must be either p*r or q*r. At odd residue characteristic,
a quadratic radicand has odd valuation exactly when the extension
is ramified; in that case the discriminant exponent is1. To see this,
remove an even valuation by a square. Odd valuation gives an Eisenstein
quadratic and tame ramification. For valuation0, a square residue lifts
by Hensel, while a nonsquare residue gives the unramified quadratic.
At2 unramifiedness forces the valuation of alpha to be even: odd
valuation would give ramification index2 from v(sqrt(alpha)).
Therefore the odd valuation support is exactly {p,r} or {q,r},
and valuations at ALL other primes are even.

In the first orientation, (alpha/kappa)=J^2 for a fractional ideal J.
Choose e in{0,1} with [J]=[p]^e and write J=(beta)*p^e, beta inF*.
Using p^2=(omega) gives

    alpha/kappa=epsilon*beta^2*omega^e, epsilon in{+1,-1}.

Conjugation gives the second orientation. Hence every extension under
consideration has one of the following EIGHT prospective squareclasses:

    epsilon*kappa*omega^e,
    epsilon*bar(kappa)*bar(omega)^e,
    epsilon in{+1,-1}, e in{0,1}.

They are pairwise distinct. Different orientations have different odd
valuation support. Within one orientation, a square equal to +/-omega
would make p principal by taking ideals, contradicting the norm argument.
Also -1 is not a square in F: any square root of a unit is an integral
unit, and the only units +/-1 have square1. The conjugate argument uses q.
Each listed radicand is nonsquare because its valuation at r is odd.
This proves domain completeness and distinctness before any local test;
it neither predicts nor forces how many survive the prescribed filters.

##### Complete dyadic test on 12 unit residues — GO

Let K=F_(2), the unramified quadratic extension of Q2. Its valuation
ring is O=Z2[omega], uniformizer2, residue field k=F4. For ANY integral
unit alpha inO, define the etale quadratic algebra K[T]/(T^2-alpha).
There are exactly12 units in O/4O: this ring has16 elements and its
maximal ideal2O/4O has4. For every such unit u with

    u^2=alpha mod4, put c=(u^2-alpha)/4 mod2 in k.

Then the algebra is the unramified nontrivial quadratic field exactly
when, for such a u,

    Tr_(k/F2)(c/ubar^2)=1.

Trace0 gives the split algebra. If there is no admissible u, the
quadratic field is ramified. These cases are complete and disjoint.

Proof: choose a lift u inO. The monic integral polynomial

    Z^2-u*Z+(u^2-alpha)/4

has discriminant alpha and defines the same etale K-algebra. Its
reduction is separable because ubar!=0. Substitute Z=ubar*V in the
reduction; the result is V^2+V+d with d=c/ubar^2. In F4 the image
of V->V^2+V is exactly the kernel of the trace to F2: both have two
elements, and trace(V^2+V)=0. Thus trace1 gives irreducible reduction
and the unramified quadratic field; trace0 gives two distinct roots,
which lift by Hensel and give the split algebra.

For completeness, in an unramified quadratic E/K choose an integral
y whose residue generates F16 over F4. Its trace t is a unit:
the residue trace is ybar+ybar^4, which vanishes exactly for ybar inF4.
Its norm n is integral, and its polynomial Z^2-t*Z+n has irreducible
separable reduction. Its discriminant delta=t^2-4n is a unit and
E=K(sqrt(delta)). If also E=K(sqrt(alpha)), equality of quadratic
squareclasses gives alpha=v^2*delta, and v is a unit because both
radicands have valuation0. Take u=v*t. It is admissible and the
previous irreducibility argument makes its trace test1. In the split
case alpha=v^2 for a unit v; choosing u=v gives c=0. This proves
that no unramified or split case is missed.

Changing the lift u by4h changes (u^2-alpha)/4 by2uh+4h^2,
zero modulo2. Changing alpha by8h also leaves c modulo2 unchanged.
Thus alpha mod8 and u mod4 suffice. Different admissible u must give
the same split/unramified answer because their polynomials define the
same etale algebra. The criterion is therefore independent of lifts
and choices. Checking all12 u for each of8 radicands gives96 rows,
without a candidate-specific shortcut or an unevaluated residue choice.

##### Exact odd local conditions and the norm shortcut — GO

For the first orientation alpha=epsilon*kappa*omega^e, the valuations
at p,q,r are respectively1+2e,0,1; for the conjugate orientation p
and q exchange roles. Norm(-1)=1, Norm(kappa)=21 and Norm(omega)=9,
so in BOTH orientations, for BOTH signs, the exact signed field norm is

    Norm_(F/Q)(alpha)=21*9^e>0.

Under F tensor Q3=Q3 x Q3 this norm is the product of the two local
components. If the component of valuation0 splits, it is a Q3 square.
The other component then has squareclass21, because9^e=(3^e)^2.
Thus its ramified quadratic is exactly Q3(sqrt21), not merely an
unspecified quadratic of discriminant exponent1.

For a+b*omega the residues at p,q are a,a+b modulo3. A unit in Q3
is a square exactly when that residue is1. At the prime over5,
omega has residue3; hence the residue is a+3b modulo5. Every listed
radicand is a unit there, and it is locally square exactly for residues
1 or4. These equivalences follow from simple-root Hensel with2 a unit.
At r, odd valuation gives a ramified quadratic over the already totally
ramified quadratic F_7/Q7, hence a totally ramified quartic overQ7.
At every other odd prime all listed radicands have even valuation and
give an unramified or split extension. No local filter has been executed
in proving these statements.

##### Applicability of the exact maximal-order certificate

Let A be any proposed full rank4 Z-lattice in a quartic number field,
containing1 and closed under multiplication. Integer multiplication
matrices and Cayley–Hamilton make every element integral, so A is an
order. Its discriminant is [O_M:A]^2*Disc(O_M). Thus only primes p
with p^2 dividing Disc(A) can divide its index in the maximal order.

If p divides the index, the finite group O_M/A has nonzero p-torsion:
there is theta=h/p in O_M outside A with h inA and h not inpA.
Conversely any such integral h/p proves nonmaximality. It is enough
to test one representative of each projective line in A/pA. Indeed
if h'=a*h+p*k with p not dividing a, integrality of h/p and h'/p
is equivalent, using a Bezout identity for a,p and integrality of A.
There are p^3+p^2+p+1 lines. The characteristic polynomial of h/p
has integer coefficients exactly when all four characteristic
coefficients c_i(h) are divisible by p^i. This is equivalent to
integrality: Cayley–Hamilton proves one implication, and the minimal
polynomial of an integral element proves the other.

Consequently exhaustive rejection of all such nonzero directions at
every relevant p proves maximality. For an order of discriminant25725,
the relevant primes are5,7 and the counts are156+400=556. If another
order discriminant arises, all of its relevant primes must be retained.
This is an algebraic completeness lemma, not a report of any executed
certificate or an assertion that a proposed basis passes.

##### Primary sources, exact versions and applicability

All sources below were freshly opened through the web tool on
27 September2026 UTC (28 September in Europe/Warsaw). Existing pinned
T190 bytes are reused, with copy times, URLs and hashes in
live-sources/retrieval.json; no large PDF was downloaded again.
The mathematical deductions above are our proofs, distinguished from
the following source-backed general statements.

**J.S. Milne**, [*Algebraic Number Theory*](https://www.jmilne.org/math/CourseNotes/ANT.pdf),
v3.08,19 July2020,166 PDF pages. This is the author's public course
reference, not a new journal research claim. Printed page numbers below
are two less than physical PDF page numbers.

- **Theorem4.3, p70; proof p81:** every ideal class of a number field
  of degree n and r2 complex places has an integral representative of
  norm at most (n!/n^n)*(4/pi)^r2*sqrt(abs(D)). It is unconditional;
  n=2,r2=1,D=-35 gives our bound<4.
- **Example2.41, p39:** the integral basis and discriminant of a
  quadratic field with squarefree radicand. It applies to -35=1mod4.
- **Theorem3.41, p62:** for B=A[alpha] equal to the integral closure,
  factoring alpha's monic minimal polynomial modulo a prime gives
  its prime ideals, residue degrees and multiplicities. Here O_F=Z[omega]
  is already proved maximal, so no index exception is omitted.
- **Proposition2.11, p29; Remark2.25, p34:** integrality over an
  integrally closed ring is characterized by the minimal polynomial;
  the discriminant of a finite-index sublattice changes by index squared.
- **Theorem7.38, p123; Proposition7.50, pp127–128; Example7.54, p129:**
  finite extensions of complete discretely valued fields are complete;
  unramified extensions correspond to residue extensions and, over a
  finite residue field, are unique of each degree.
- **Proposition7.55, pp129–130; Remark7.56, p130:** an Eisenstein
  generator gives total ramification; a uniformizer of a totally
  ramified local extension generates its valuation ring.

For the odd-prime assertion, reduce an odd radicand valuation to1:
alpha=pi*u. The uniformizer sqrt(pi*u) has full local integral basis
{1,sqrt(pi*u)} by Remark7.56, of discriminant4*pi*u. Since2 is a
unit, its valuation is exactly1. This supplies the discriminant claim
without relying on an unspecified wild/tame conductor formula.

**The Stacks Project**, primary maintained reference, consulted snapshot
27 September2026 UTC. [Lemma10.153.3(1)–(2), tag04GG](https://stacks.math.columbia.edu/tag/04GG)
identifies henselian local rings by lifting every simple residue root.
[Lemma10.153.9, tag04GM](https://stacks.math.columbia.edu/tag/04GM)
makes complete local rings henselian. Apply these to the valuation rings
of our finite local fields. At odd primes the derivative of T^2-alpha
at a nonzero residue root is a unit. At2 the transformed polynomial
has derivative congruent to ubar!=0, although T^2-alpha itself does not.
These hypotheses explain the different dyadic test. Stable tags and
retained HTML hashes identify the consulted statements; source history
and TeX are publicly linked by the Stacks Project.

No conditional analytic bound, GRH assumption, external class-group
table, source quartic database, or code output is used for completeness.
These sources require no Diophantine positivity or primitivity.
The application to the Fermat branch must separately retain all signed,
nonzero primitive hypotheses and the accepted C172 premises.

**Source/lemma applicability: GO.** The pre-target lemma section was
independently reviewed at initial memo SHA256
`cbd7818f874296b8783df775e13f56eff4d9947d997623797650d37d9c7911a0`.
There is no unresolved access or interpretation gap for these uses.
The eight-class and local completeness arguments and maximality lemma
do not constitute verification of the eventual finite certificate or
promotion of a claim. No target enumeration was performed by this author.

##### Final root-proof applicability and bindings

The final root proof was read in full, including its explicit order4
subgroup argument. Its generic D4 argument uses only that M contains
the quadratic field F and that M_7 is a totally ramified quartic.
The local uniformizer/Hensel argument in T190 proof section3 applies
to every such Q7-field. Thus the constructed fields do not need to be
assumed Fermat realizations to obtain uniqueness of their quadratic
subfield. Restricting a Q-isomorphism to that unique subfield permits
exactly identity or conjugation, as required by the root's grouping.
The reused T190 proof is
`artifacts/m2/t190-quartic-resolvent-v1/proof.md`, SHA256
`ac3602adf0c368eac9c48415e5764cea59f8baa032a310b6db072d7201b29765`.

The root's final tower-discriminant consistency check uses Brian Conrad,
[*Transitivity of discriminants*, pp1–2](https://math.stanford.edu/~conrad/154Page/handouts/transdisc.pdf),
the undated author handout live checked in T190 on27 September2026 UTC.
It applies to finite separable towers and integral closures of a
Dedekind base, here Z; it requires no relative power basis. The pinned
primary PDF is
`artifacts/m2/t190-quartic-resolvent-v1/live-sources/conrad-transitivity-discriminants.pdf`,
SHA256 `f80a3bd96a8321a83d54f16952441442b1a095b6747f03639b569fe6dc3d4e1f`.
That formula is not a replacement for the full maximal-order certificate.

**Final source applicability: GO**, bound to these exact new root files:

- `statement.txt`: SHA256 `3ba7439af38638be7367abadcdc9d2225594ec9d2637253280eb655d62df7afa`.
- `proof.md`: SHA256 `9209bf4d620d6dd19a26abb43a7b68007159cad5aa08d05df9b8130ef7d5da94`.
- `finite-statement.txt`: SHA256 `ab087978b52e0cafd47e29bcf13ae0e424113753f541d569da4dacba1a629f71`.

This binding checks the hypotheses and meaning of the source bridges.
It does not independently run or accept the root's numerical filter,
root-image identities, basis discriminant or denominator-prime tests.
Those are the separate finite checker and full-review obligations.
The final statement correctly separates field existence from Fermat
realization and the universal E1 arguments from finite E2 evidence.

##### Retained source bytes

Paths below are relative to this package. Hashes identify bytes, not
mathematical truth. The PDF is authoritative; its .txt is the pinned
pdftotext -layout derivative. Reuse provenance and live URLs are in
retrieval.json.

| File | SHA256 |
|---|---|
| `live-sources/milne-ant-2020.pdf` | `24b83c789a89f25aebffb3cbe4ae5ca29edd0075acc072de093d140770630847` |
| `live-sources/milne-ant-2020.txt` | `1f72dd44459132a71dfeaaead20dcfc0ddf13decb750d1c0342672d37bbff47b` |
| `live-sources/retrieval.json` | `1bff1e295dc3eab4ca176bc81b43e64569ac44e28ff142523dcbc7c999136fdf` |
| `live-sources/stacks-04GG.html` | `698f3f4e6ecebf42ea6760d2c51e2c5aed3d8f015c82c06ae7bcada879a389de` |
| `live-sources/stacks-04GM.html` | `c7bba989c27e8c1744fc62ced692baab7ba38a9eb9383b200b335f5d075d9c40` |

<a id="s192"></a>

## 192. Quartic generator transfer

Statements and finite conclusions

**C177.** Let delta^2=-35,F=Q(delta),kappa=(7+delta)/2,M=F(zeta),zeta^2=kappa,
and let tau fixF and sendzeta to-zeta. Set phi(T)=15T^7-35T^6+21T^5.
For EVERY u inM with[Q(u):Q]=4 andeta=phi(u) inQ minus{0,1}, put
v=tau(u),A=u+v,B=uv,H_n=(u^n-v^n)/(u-v),N=42H5-35H6.
Then u!=v,B!=0, and the coordinates

    X=A^2/B, Y=A*N/(delta*B^3)

give a well-defined affine point of
C/F:Y^2=X(X-4)h(X), h(X)=X^4-4X^3+6X^2+9.
Moreover X does not belong toQ, andY!=0. Define

    p=X^2-3X+1, q=X^2-4X+3, r=X^3-5X^2+6X-1,
    A_star=(35Xq-deltaY)/(30r),
    B_star=(35A_starq-21p)/(15r),
    S0=2, S1=A_star, S_n=A_star S_(n-1)-B_star S_(n-2), n=2,...,7,
    rho(X,Y)=(15S7-35S6+21S5)/2.

The polynomial r has no zero inF, so these rational expressions are
defined on EVERY affine C(F). On each generator image just defined,
A_star=A,B_star=B andrho(X,Y)=eta inQ. This does not assert thatrho
is rational on arbitrary C(F). At the legitimate affine curve points
(0,0),(4,0),rho equals2401/25 and1 respectively; neither belongs to
the quartic-generator image. NoF-point has h(X)=0 orr(X)=0.

Consequently, for EVERY signed x,y,z inZ withxyz!=0,
gcd(|x|,|y|,|z|)=1,x^5+y^3=z^7, if
Q[T]/(phi(T)-x^5/z^7)=L x M0 with fields ofdegrees3,4, then
transporting the imageofT inM0 along ANY Q-isomorphism M0 toM
produces a degree4u as above withrho(X,Y)=x^5/z^7. At the unique
primeP ofF above7, normalizedvP(7)=2, its coordinates are integral
and satisfy X=4modP andvP(Y)>=2. This local statement concerns actual
primitive Fermat images, not all generators withphi(u) rational.

This is a universal working E1 necessary-image theorem with a separately
checked finite coefficient certificate. It asserts no converse, complete
C(F) point list, projective extension ofrho at infinity/geometricr-roots,
Mordell-Weil basis, saturation, exclusion ofthe(3,4) branch, irreducible
septic classification, complete(5,3,7) solution list orBeal verdict.

**C178.** For the fixed polynomial data H_n(A,B) withH1=1,H2=A,
H_n=A H_(n-1)-B H_(n-2) throughn=7, D=15H7-35H6+21H5,
N=42H5-35H6,R=A^8-4A^6B+6A^4B^2+9B^4, and
p=X^2-3X+1,q=X^2-4X+3,r=X^3-5X^2+6X-1,
h=X^4-4X^3+6X^2+9,f=X(X-4)h, the canonical certificate records
the exact coefficients of all six polynomials H5,H6,H7,D,N,R and
all five polynomials p,q,r,h,f. Every fixed homogeneous-substitution,
Cassini, curve and inverse identity enumerated in schema.md holds by
exact coefficient equality, as do the three divided-difference formulas
forH5,H6,H7 andthephi difference formula withphi=15T^7-35T^6+21T^5.

In the exact quotient algebra Q(X)[W]/(W^2+35f), define
A_star=(35Xq-W)/(30r),B_star=(35A_starq-21p)/(15r),
S0=2,S1=A_star,S_n=A_star S_(n-1)-B_star S_(n-2),n=2,...,7,
rho=(15S7-35S6+21S5)/2. The three recorded quotient functions equal
these formulas exactly. Their inverse identities A_star^2=XB_star,
15B_star r-35A_starq+21p=0,W=35Xq-30A_star r all hold exactly.
The recordedrho components have numerator degrees16 and13 and common
monic denominatorr^7 of degree21 after rational-function reduction.

At(X,W)=(0,0), (A_star,B_star,rho)=(0,7/5,2401/25);
at(4,0), (A_star,B_star,rho)=(2,1,1). Also r(-1)=-13,r(1)=1.
The fixed specializationu=v=1 of the symmetric POLYNOMIAL expressions
gives A=2,B=1,H5=5,H6=6,X=4mod7 and
Z0=A*(6H5-5H6)/B^3=0mod7.

This finite E2 statement covers only these exact polynomial and
rational-function records and fixed identities/evaluations. Universal
field-degree, point-domain, denominator-specialization and primitive
Fermat/local-image reasoning are separate E1 arguments. It does not
claim a point enumeration, complete curve classification orBeal verdict.

### Proof

#### T192 — universal quartic-generator image, explicit rho and local7

2026-09-27 UTC. Root working argument, target E1. The accompanying
finite coefficient certificate is a separate E2 scope. Neither scope
classifies C(F), proves a Mordell-Weil basis, or excludes the (3,4) branch.

##### 1. Domain, automorphism and nonzero denominators

Fix delta^2=-35, F=Q(delta), kappa=(7+delta)/2 and M=F(zeta),
zeta^2=kappa. C174 identifies this degree4 field, proves that F is its
unique quadratic subfield, and provides explicit images in the absolute
model t^4-t^3+3t^2+3t+9. Namely delta=2*Omega-1,zeta=Z for its
specified Omega,Z. The nontrivial automorphism tau of M/F sends
zeta to -zeta and fixes delta. It is not conjugation of F/Q.

Let u be ANY element of M with [Q(u):Q]=4 and
phi(u)=eta in Q minus{0,1}, where phi(T)=15T^7-35T^6+21T^5.
Set v=tau(u). Then phi(v)=eta, u and v are nonzero, and u!=v:
zero has degree1, and an element fixed by tau lies in F, of degree<=2.
Consequently B=u*v is nonzero. The symmetric quantities

    A=u+v, B=u*v, H_n=(u^n-v^n)/(u-v)

belong to F. Polynomially H_n is sum_(j=0)^(n-1) u^(n-1-j)*v^j;
there is no valuation denominator in that expression. H1=1,H2=A and
H_n=A*H_(n-1)-B*H_(n-2). In particular

    H5=A^4-3A^2B+B^2,
    H6=A^5-4A^3B+3AB^2,
    H7=A^6-5A^4B+6A^2B^2-B^3.

Dividing phi(u)-phi(v)=0 by the already nonzero u-v yields
D=15H7-35H6+21H5=0. Put N=42H5-35H6 and
R=A^8-4A^6B+6A^4B^2+9B^4. The proposed affine coordinates are

    X=A^2/B, Y=A*N/(delta*B^3).

They are well-defined and belong to F. No division by A,H5 or D occurs.

##### 2. Exact symmetric identity and the curve

The displayed H polynomials satisfy coefficient identities

    H6^2-H5*H7=B^5,
    H6^2-36B^5=(A^2-4B)*R,
    N^2+35*(A^2-4B)*R=84*H5*D.                  (1)

The third follows by expanding N^2 and using the first two, and is
also checked coefficient by coefficient independently. This is the same
universal algebraic identity appearing in C84's proof, freshly certified
here; C84's different field domain and conditional point premise are
not imported. Since D=0 and delta^2=-35,

    Y^2=A^2*(A^2-4B)*R/B^6.

Let h(X)=X^4-4X^3+6X^2+9. Since R=B^4*h(A^2/B), this gives

    (X,Y) in C(F), C:Y^2=X*(X-4)*h(X).         (2)

The squarefree degree6 right side also gives the usual smooth genus2
projective model: h is irreducible in characteristic zero by C85, so
separable, and h(0)=9,h(4)=105 are nonzero. Nothing below uses a
projective extension of rho or a complete point set on that model.

##### 3. Inversion of A,B and the explicit rational function

Set p=X^2-3X+1,q=X^2-4X+3,r=X^3-5X^2+6X-1.
At our image, H5=B^2*p,H6=A*B^2*q,H7=B^3*r. Dividing D=0 by
B^2, which is nonzero, gives

    15*B*r-35*A*q+21*p=0.                     (3)

The exact polynomial identity

    A*N-35*A*H6+30*A*H7=2*A*D

and division by B^3 give

    delta*Y=35*X*q-30*A*r.                   (4)

The monic integer cubic r has no rational root: its only possible
rational roots are +/-1, and r(1)=1,r(-1)=-13. Thus it is irreducible
over Q. It has no root in F, since a root of degree3 cannot belong to
a degree2 extension. In particular r(X)!=0 at EVERY affine F-point.
We may solve (4) and then (3):

    A_star=(35*X*q-delta*Y)/(30*r),
    B_star=(35*A_star*q-21*p)/(15*r).

These are defined on all affine C(F), and A_star=A,B_star=B on actual
generator images. In the algebra Q(X)[W]/(W^2+35*X*(X-4)*h), put
W=delta*Y and define

    S0=2, S1=A_star,
    S_n=A_star*S_(n-1)-B_star*S_(n-2) for n=2,...,7,
    rho=(15*S7-35*S6+21*S5)/2.                (5)

Its only possible nonconstant denominator is a power of r; integers
are nonzero in F. On actual images S_n=u^n+v^n, by the elementary
recurrence for roots of T^2-A*T+B, including S0=2. Therefore
rho(X,Y)=(phi(u)+phi(v))/2=eta. This does not assert that rho is
rational over Q at every point of C(F).

Here is also its explicit reduced two-component form:

    rho(X,Y)=2401*P0(X)/(36450*r(X)^7)
             +343*delta*Y*P1(X)/(182250*r(X)^7).              (6)

The following lists are ASCENDING coefficient vectors, starting with
the constant coefficient, and so specify exact integer polynomials:

    P0=[-1458,-201204,-1177335,8979093,-19157391,11149083,
        26801496,-72342990,90920817,-74447873,43031379,-17950980,
        5381080,-1130376,157863,-13157,495]
    P1=[26244,756459,-1431027,-8657604,41713398,-84951846,
        104031246,-84376931,46890115,-17940350,4643213,-775906,
        75509,-3249].

The finite certificate gives both rational components, of numerator
degrees16,13 and denominator degree21. Independent exact quotient
arithmetic compares them with (5). Its additional identities
A_star^2=X*B_star and (3),(4) for the star functions are checks in
that quotient algebra, not an assertion of a converse on special points.

##### 4. Irrational X and all relevant affine exceptions

Suppose X belongs to Q. Then u/v satisfies
T^2+(2-X)*T+1=0 and has degree<=2 over Q. If its degree is1 it
already belongs to F; if its degree is2, uniqueness of the quadratic
subfield from C174 again puts it in F. Thus u^2=(u/v)*B lies in F.
Write u=a+b*zeta with a,b in F. Quartic generation forces b!=0.
The coefficient of zeta in u^2 is2ab, so a=0. Hence v=-u. But

    phi(u)-phi(-u)=6*u^5*(5*u^2+7)=0.

Since u!=0, u^2=-7/5 belongs to Q, making [Q(u):Q]<=2, a
contradiction. Thus X is not in Q for EVERY allowed quartic generator.
This explicitly checks the square's cross term, absent from the source.

In particular actual images never have X=0 or4. Directly, X=0 forces
A=0,v=-u and the same contradiction; X=4 makes (u-v)^2=0, which
contradicts u!=v. If h(X)=0 for X in F, C85's irreducibility of h
would give degree4 for X, again impossible in F. Hence actual images
also have Y!=0. The affine curve points (0,0) and (4,0) themselves
are legitimate, and rho is defined there: the exact star values are

    X=0: A_star=0,B_star=7/5,rho=2401/25;
    X=4: A_star=2,B_star=1,rho=1.

They are excluded from the GENERATOR image, not from C(F). No affine
F-point lies at r=0. Infinities and geometric roots of r are outside
this affine theorem; no value or extension of the map is asserted there.

##### 5. Actual primitive Fermat generators and local7

Take EVERY signed x,y,z in Z with xyz!=0,gcd(|x|,|y|,|z|)=1 and
x^5+y^3=z^7, conditional on K=Q[T]/(phi(T)-x^5/z^7)=L x M0
with field degrees3,4. The image u0 of T in M0 generates M0 over Q:
projection from the quotient is surjective. C174 gives a Q-isomorphism
M0 to our fixed M. Transport u0 to u; it has degree4 and satisfies
phi(u)=eta=x^5/z^7. This ratio is defined and nonzero; eta=1 would
force y=0, excluded. Thus Sections1--4 apply to every such solution
and every such transported generator, with no positivity restriction.

C174 also gives7|y and the unique totally ramified quartic completion
of M at7. Primitivity forces x,z to be7-adic units: divisibility of
either together with y would force all three. C77 Section3 applies
with s=v7(y)>=1 and delta0=1-eta of valuation3s. Its exact translated
polynomial is

    phi(1+S)-eta=delta0+35S^3+105S^4+126S^5+70S^6+15S^7.

The Newton polygon gives blocks of widths3,4, with root valuations
s-1/3 and1/4. The unique quartic completion is the degree4 block;
u generates it after base change, and v=tau(u) is another root in
the same completion. Consequently v7(u-1)=v7(v-1)=1/4, in the
normalization v7(7)=1. Both u and v reduce to1, and B is a unit.

Let P be the unique prime of F over7, normalized vP(7)=2, and m
the prime of the quartic completion. Then A reduces to2, B to1, so
X=A^2/B reduces to4. For Y use the original integral expressions,
NOT A_star,B_star, whose r(4)=7 denominator is not a local unit.
The polynomial Hn reduces to n, so H5=5,H6=6 in the residue field.
Define the symmetric element

    Z0=A*(6*H5-5*H6)/B^3 in F.

It is integral in M at m, and its residue is2*(6*5-5*6)=0. Hence
Z0 lies in F intersect m=P locally. Its F-valuation is an integer
at least1. Now N=7*(6H5-5H6) gives the exact identity

    Y=(7/delta)*Z0.                          (7)

Since delta^2=-35, vP(delta)=1, so vP(7/delta)=1. Therefore

    X=4 modulo P, vP(Y)>=2.                  (8)

This is a necessary condition for actual primitive Fermat images.
It is not asserted for arbitrary degree4 u merely satisfying phi(u)
rational. The source reverses the factor in (7); the argument uses the
correct identity and the extra vanishing of Z0, not a finite test of
unit parameters. C77 covers every s and every allowed unit coefficient.

##### 6. Verification boundary and source status

The direct E1 premises are C174 (field structure and Fermat conditions),
C85 (h irreducible), and C77 with its exact translated-root proof.
Three full claim snapshots and16 file pins identify those inputs.
The quotient generator and all specialization arguments above are part
of this new proof and require independent mathematical/scope review.

The finite certificate concerns only its fixed six AB polynomials,
five X polynomials, three pairs of rational functions, two affine
evaluations, two rational-root evaluations and one local residue record,
plus their explicitly listed coefficient identities. Sage uses H and
S recurrences; the independent stdlib checker reconstructs closed
binomial H/trace expressions and direct u,v divided differences.
Its coefficient equality proves those finite identities; it does not
replace nonzero-denominator, field-degree or universal local arguments.

Source section7 motivates this reduction and omits rho's coefficients.
Our reconstruction corrects its Lemma7.2 square cross term and odd-part
coefficient, and Lemma7.6's reciprocal local factor. Exact source version,
locators and applicability are in source-applicability.md. No source
rank bound, saturation, Mordell-Weil basis, point completeness or global
Fermat solution list is an accepted premise in T192.

### Source applicability

#### T192 — source and applicability audit

2026-09-27 UTC. Final source/applicability verdict: **GO with the explicit corrections below**.
This memo audits sources and the scope of existing premises. It does not run the
target identities, certify a list of points, or import a Mordell–Weil assertion.
The root-owned proof and both statements were read in full and are bound below.

##### 1. Primary source, current bytes, and publication status

Sander R. Dahmen and Samir Siksek, *On the generalized Fermat equation
x^5+y^3=z^7*, July 2024, 28-page author working paper. Stable author URL:
<https://few.vu.nl/~sdn249/GFE357.pdf>. The title page itself describes this as a
working paper. Its present author-hosted bytes were retrieved on
2026-09-27 at 22:35:08 UTC and are **identical** to the T103 archive:

`artifacts/m2/t103-putz-357-source-v1/GFE357.pdf`

SHA-256 `8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`,
235180 bytes. No duplicate PDF is retained. The server reports last modification
2024-07-31 21:59:34 GMT; the PDF identifies XeTeX output 2024.07.31:2350.
Printed page numbers equal the one-based PDF page numbers. The existing text
extraction has SHA-256
`117c35c170cdd473e235079ecf6f9cfc73fbb098acb45f0916de155035700f20`.

The web renderer returned 403 and ordinary full-body requests were truncated.
Four complete, disjoint HTTP 206 ranges reconstructed all 235180 bytes and
matched the archive byte for byte; `live-sources/GFE357-range-verification.json`
records the ranges, headers, timestamps, and digest. These access failures do
not leave a version-comparison gap. Page 23 and page 25 were also rendered from
those pinned bytes and visually inspected, so the errors below are present in
the typeset source, not merely its text extraction.

Live checks of [Dahmen's publication list](https://few.vu.nl/~sdn249/publications.html)
and [Siksek's publication list](https://samirsiksek.github.io/siksek.github.io/index.html)
did not establish a journal version, DOI, or replacement version of this paper.
The status used here is therefore the source's own July 2024 working-paper
status, not an assertion that no publication exists elsewhere. Retained HTML
and retrieval records identify exactly which author lists were checked.

##### 2. Exact locators and the necessary corrections

Use delta for the paper's theta, F for its K, and
H_n(U,V)=(U^n-V^n)/(U-V).

| Locator | Source content and scope used here |
|---|---|
| Section 7, printed p.22, equation (47) | Starting with a nonzero primitive signed integer Fermat solution in the (3,4) branch, choose an actual root u generating the quartic field, set v=tau(u), and obtain D: 15H_7-35H_6+21H_5=0. The initial field model is F=Q(delta), delta^2=-35, kappa=(7+delta)/2, M=F(sqrt(kappa)). |
| Section 7, printed p.23, first three displays | The model is C: Y^2=X(X-4)(X^4-4X^3+6X^2+9), with X=(U+V)^2/(UV) and Y=(U+V)(42H_5-35H_6)/(delta(UV)^3). The source specifies pi^*(rho)=phi(U) and the form rho=rho_1(X)+delta*Y*rho_2(X), with rho_i in Q(X), but omits the explicit rational functions. |
| Lemma 7.2, printed p.23 | Its intended conclusions are P=pi(u,v) in C(F), X(P) not in Q, and rho(P)=x^5/z^7 in Q. The printed proof needs the corrections immediately below. |
| Proposition 3.5(iii), printed pp.7–8, equation (15) and its next paragraph | For the local S2 branch, the polynomial translated by 1 has Newton slopes -r+1/3 and -1/4 with lengths 3 and 4. This corroborates the separately proved C77 root statement. |
| Lemma 7.6, printed p.25, proof through the first valuation conclusion | The actual quartic roots satisfy u,v=1 modulo the prime of M above 7, giving X=4 modulo the prime of F. The displayed factor multiplying Y is reversed. Only this initial local argument is relevant here. |

The following are **corrections justified by elementary algebra**, not claims
that the paper prints the corrected formulas:

1. In Lemma 7.2(i), the conclusion of the first proof paragraph is printed as
   P in D(F); it must be **P in C(F)**.
2. If u=a+b*sqrt(kappa), its square has cross term
   **2ab*sqrt(kappa)**, not 2ab*kappa. The corrected basis expansion gives
   ab=0 when u^2 is in F.
3. For phi(T)=15T^7-35T^6+21T^5, the correct expansion is

       phi(b*sqrt(kappa)) = -35*b^6*kappa^3
           + 3*b^5*kappa^2*(5*b^2*kappa+7)*sqrt(kappa).

   The source instead prints -21 in the rational term, outer factor 5 in the
   irrational term, and 3 inside its parenthesis. Consequently the correct
   vanishing equation is **5*b^2*kappa+7=0**, not 3*b^2*kappa+7=0.
   A cleaner proof for T192 uses
   phi(u)-phi(-u)=6*u^5*(5*u^2+7). If tau(u)=-u and phi(u) is rational,
   this forces u^2=-7/5, contradicting [Q(u):Q]=4. No unproved squareclass
   assertion about the erroneously printed equation is needed.
4. Put Z_0=(u+v)(6H_5(u,v)-5H_6(u,v))/(uv)^3. The definition of pi gives

       Y = (7/delta)*Z_0, equivalently (delta/7)*Y = Z_0.

   Lemma 7.6 prints (7/delta)*Y=Z_0. The corrected identity, together with
   v_P(Z_0)>=1 and v_P(7/delta)=1, yields v_P(Y)>=2 as intended.

There is no need here to accept the source's global genus or quotient
identification as an unverified premise: the root-owned proof and finite
certificate can verify the displayed curve identity and the pullback of the
new explicit rho directly. The source does not supply those omitted rho
coefficients, so their correctness must come from the T192 derivation.

##### 3. Applicability of the existing mathematical premises

These are pinned internal proof artifacts, not external publications.

**C174, T191 statement and proof.** The statement gives the unique Q-isomorphism
class of quartic fields in the specified Fermat (3,4) branch, represented by
M=F(sqrt(kappa)); it also gives its unique quadratic subfield F and total
ramification of degree 4 at 7. Its Fermat corollary has signed nonzero integers,
gcd(|x|,|y|,|z|)=1, and x^5+y^3=z^7, conditional on a field product of degrees
3 and 4. Transport the **actual image of T in the quartic factor** under a
Q-isomorphism to M. This preserves phi(u)=x^5/z^7 and Q(u)=M; it does not
replace u by sqrt(kappa). The unique quadratic subfield ensures that either
identification of the quadratic base lands in F. The model's involution tau
therefore applies to the transported root. No particular sign of delta is
needed beyond using the same sign consistently in kappa and pi.

**C77, T109 `statement-and-proof.md`, Section 3 (the S2 branch).** This proof
works over Z_7 with x,y,z nonzero, min(v_7(x),v_7(y),v_7(z))=0 and the same
equation. For r=v_7(y)>=1, x,z are units and d=1-eta=y^3/z^7 has valuation 3r.
It proves the exact translated polynomial

    phi(1+S)-eta = d+35S^3+105S^4+126S^5+70S^6+15S^7

has Newton vertices (0,3r),(3,1),(7,0). Its three-root block has root valuation
r-1/3, and its four-root block has root valuation 1/4. Both blocks are proved
irreducible by their slope denominators. Thus this premise controls the
**actual root coordinate u-1**, not just an isomorphism class of local fields.

For the T192 Fermat corollary, C174 gives 7|y and M tensor Q_7 a quartic field.
As Q[u]=M, tensoring the quotient presentation gives Q_7[u]=M tensor Q_7;
the transported u therefore belongs to the degree-4 root block. The unique
extended valuation is preserved by tau, so v_7(u-1)=v_7(v-1)=1/4.
If p is the prime of M and P that of F above 7, normalized valuations obey
v_p=4v_7 and v_P=2v_7. In particular u,v are units with residue 1. The
symmetric expression Z_0 lies in F; its residue is zero because
H_5(1,1)=5 and H_6(1,1)=6. Positive valuation in M therefore implies
Z_0 in P in F, justifying the corrected local argument above.

**C85, T113 `proof-and-certificate.md`, Section 1.** The polynomial
h=X^4-4X^3+6X^2+9 is proved irreducible over Q. Specifically,
g_0=X^4-2X^3+3 has Eisenstein shift
g_0(U+1)=U^4+2U^3-2U+2 at 2. For a root a of g_0, put t=a^2; the proof gives
h(X^2)=g_0(X)g_0(-X) and a=(-t^3+4t^2-3t)/6. Hence Q(t)=Q(a) has degree 4,
so h is irreducible. **Inference used in T192:** h has no root in the
quadratic field F. No class-number, maximal-order, rank, or point-classification
claim from T113 is needed for this inference.

The universal algebraic transfer itself assumes only u in this fixed M,
[Q(u):Q]=4 and phi(u)=eta in Q minus {0,1}. It has no positivity or primitivity
condition; those conditions belong to the separate signed Fermat corollary.
The source initially proves only that corollary's special case. The extension
to every such algebraic u, all denominator checks, exceptional affine points,
and the explicit rho are **T192 deductions**, to be proved in the root artifact.
They are not an imported source theorem. In particular, irreducibility of the
cubic r over Q implies no root in F by the tower degree argument; the complete
cubic root check belongs to the finite certificate.

##### 4. Exclusions, code availability, and remaining scope

The argument imports none of Lemmas 7.3–7.5, the Mordell–Weil sieve or rank
computations, the later finite-field exclusions in Lemma 7.6, or Lemma 7.7.
It does not use T112/C84's quadratic-generator domain or its rational-point
hypothesis. It does not exclude the (3,4) branch and has no GRH hypothesis.

The public [Putz repository](https://github.com/CPutz/etale-algebra-family),
checked live on 2026-09-27, documents a Magma package accompanying Putz's 2024
thesis and a `GFE/357.m` file for local algebras associated to the (3,5,7)
signature. Its README is retained solely as a code-availability locator.
It is not asserted to certify the paper's Section 7 computations, and no code
from it was executed or used as evidence. The paper's explicit rho remains
omitted in the checked current version.

The optional genus assertion in the root proof is an elementary inference:
C85 gives separability of h in characteristic zero, and h(0)=9, h(4)=105
ensure that X(X-4)h is squarefree of degree 6. The smooth double cover of P^1
is branched at these six geometric roots, with no ramification at infinity
because the degree is even. Riemann–Hurwitz gives 2g-2=-4+6, hence g=2.
This makes no assertion about extending rho at infinity or at geometric
roots of its denominator, and the transfer proof needs only the affine model.

There is no unresolved source-access or symbol-interpretation gap for this
scope. Final mathematical acceptance still requires the independently reviewed
T192 proof and exact finite checks. No source-only status promotes a claim.

##### 5. Artifact bindings

Existing mathematical inputs:

| Artifact | SHA-256 |
|---|---|
| `artifacts/m2/t109-7adic-two-factors-v1/statement-and-proof.md` | `dd34134d9bd0b6fb05e5cc68616d3229233442be1792b40193310aeae0c9daa0` |
| `artifacts/m2/t113-quartic-class-number-v1/proof-and-certificate.md` | `3e88ac4291c42ed22b850fe6b1529c8fbc2c50433e4dcf53bca3d3eb8980f3e5` |
| `artifacts/m2/t191-quartic-partner-census-v1/statement.txt` | `3ba7439af38638be7367abadcdc9d2225594ec9d2637253280eb655d62df7afa` |
| `artifacts/m2/t191-quartic-partner-census-v1/proof.md` | `9209bf4d620d6dd19a26abb43a7b68007159cad5aa08d05df9b8130ef7d5da94` |

The ten retained source/retrieval files are bound by
`live-sources/manifest.json`, SHA-256
`dae820ad46ca147bb4eefd511186dbe733f78bda752f757065a14d721f39d177`.
Its source list includes the exact author-page and README bytes, the successful
range comparison, the initial truncated retrieval record, and the two page
images. These digests identify inspected bytes; they do not prove the algebra.

Final T192 targets, read and bound on 2026-09-27 UTC:

| Artifact in this package | SHA-256 |
|---|---|
| `proof.md` | `e4607ff888ebb3eff1531d3c8161f7a543f2d0d7576732082f77f562849806db` |
| `statement.txt` | `96cf169476d3f9255298a2e02994b3cb6dda307ec9edb4974af4592c9a0d179e` |
| `finite-statement.txt` | `51afa57b5aa24c411545e4f61748e21c93fb7f17273f3c767914c1a85d70bb10` |

Applicability review: all corrected source formulas are used consistently;
the actual quotient generator remains distinguished from the convenient field
generator zeta; the local7 condition is restricted to the primitive Fermat
corollary; and C85 is used only where its irreducibility conclusion suffices.
The finite statement is confined to coefficient identities and specified
evaluations. There is no source-scope blocker for these exact targets.

<a id="s193"></a>

## 193. Quartic dyadic descent

Statements and finite conclusions

**C180.** In Q[pi]/(pi^4+2pi^3-2pi+2), with a=1+pi,rho=a^2, the exact
pi^9 ideal lattice generated by pi^9,...,pi^12 has absolute determinant512.
The512 vectors sum_(i=0)^8 bit_i(n) pi^i,0<=n<=511, are a complete
set of distinct representatives modulo that lattice. Exactly the256
odd codes are units. Their complete square image has codes

    1,17,37,117,181,229,449,465.

The resulting32 unit cosets, together with valuation parity, have the
six-bit class basis with canonical class codes3,5,7,9,13,513, where
class code512e+u uses paritye and the least unit-coset representativeu.
Every lattice, representative, unit-square row and class-coordinate
record in the canonical certificate is exact.

For h=X^4-4X^3+6X^2+9, f=X(X-4)h, the nine exact elements

    -1, a^2+a+1, pi, a, a-2, 1+a-a^3,
    7/(1+a-a^3)^2, a^2-a-1, 5/(a^2-a-1)

have class coordinates2,9,32,1,25,29,2,28,4. Their recorded integer
valuations equal v2 of their exact rational multiplication determinants,
and their normalized residues and coordinates match the full finite table.

For x=-57,-44,48, the exact f(x) values are respectively
39346691652,8660165184,10306308672. Their2-valuations are2,6,6
and normalized residues are all1mod8. The symbols(x-rho)/x have
valuations2,-8,-16, normalized unit codes421,353,373 and six-bit
coordinates23,2,24. Their span is exactly{0,2,13,15,21,23,24,26}.

Among ALL4096 binary combinations of the nine global and three local
symbols, exactly64 give the zero coordinate. Projecting these relation
masks to the low nine bits gives exactly64 distinct masks, with basis
1,24,42,64,130,258. Checking EVERY mask from0 through511 gives
membership exactly when e2=0,e3+e4+e5=0,e1+e5+e7+e8=0 overF2.
These are the entire finite relation and preimage sets, not samples.

The semantic counter-control has f(-1)=100 and
N(1+rho)=h(-1)=20, which is a nonzero rational nonsquare.
The recorded search uses113 proposals in the fixed434-proposal domain
and selects indices7,20,112; rejected proposals are not certified insoluble.

This E2 statement concerns ONLY the fixed exact rational algebra and
finite ring, square, symbol and binary tables, three rational-input
square tests and the explicit counter-control. The full number-field
squareclass domain, universal completed-field square criterion, actual
local Jacobian realization and completeness, descent kernel and support,
and rank consequence are separate E1 arguments. No finite point census,
full Selmer group, Fermat exclusion or Beal verdict is asserted here.

**C181.** Let h(X)=X^4-4X^3+6X^2+9, f(X)=X(X-4)h(X), and let C/Q
be the smooth projective genus2 curve Y^2=f(X), with its two rational
points I+,I- at infinity. Put J=Jac(C). For ANY root a of
g(T)=T^4-2T^3+3, set L=Q(a), rho=a^2, pi=a-1,
epsilon=a^2+a+1, b=1+a-a^3, d5=a^2-a-1.

For k=Q orQ2 let L_k=L tensor_Q k and A_k=k[T]/f=k x k x L_k.
The Poonen--Schaefer descent on EVERY J(k) has kernel EXACTLY2J(k).
Its image lies in H_k=ker(N:A_k*/(A_k*^2 k*) -> k*/k*^2).
This norm kernel H_k identifies with L_k*/L_k*^2 by
[d] -> [(1,N(d),d)]. Denote the normalized descent by Delta_k.
This identification imposes NO condition that N(d) be a square.

Let U={d inL*: ord_P(d) even for EVERY primeP notabove{2,3,5,7}}/L*^2.
Then EVERY Delta_Q(P), P inJ(Q), lies inU, and U has exactly512
classes, with ordered F2-basis

    g0,...,g8=(-1,epsilon,pi,a,a-2,b,7/b^2,d5,5/d5).

The field K=L_Q2 is a totally ramified quartic extension ofQ2,
with full ring of integers Z2[pi] and v_pi(2)=4. For EVERY q inK*,
q is a square iff n=v_pi(q) is even and q/pi^n reduces to a unit
square modulo pi^9. This test includes all negative valuations.

The ENTIRE local image V2=Delta_Q2(J(Q2)) has dimension3. It has
the following basis of actual local Jacobian symbols:

    [1+rho/57], [1+rho/44], [1-rho/48].

These arise from [P-I+] for local points with respective rational
abscissae -57,-44,48 and y inQ2 satisfying y^2=f(x). Every such
point is non-Weierstrass; either choice of y gives the same symbol.
Both J(Q)[2] and J(Q2)[2] have dimension1 overF2.

The FULL inverse image G2={d inU: loc2(d) inV2} has dimension6
and exactly64 classes. With mask bit i selecting gi, its basis is

    1,24,42,64,130,258,

equivalently the field classes of

    -1, a(a-2), epsilon*a*b, 7/b^2, epsilon*d5, epsilon*5/d5.

For EVERY nine-bit vector(e0,...,e8), its product belongs toG2 iff

    e2=0, e3+e4+e5=0, e1+e5+e7+e8=0 overF2.

Consequently J(Q)/2J(Q) injects intoG2 and rank J(Q)<=5.
This is an unconditional working E1 result for this fixed curve.
It does not identify G2 with the rational image or a complete Selmer
group, prove rank1, a Mordell--Weil basis or saturation, classify
C(Qsqrt(-35)), exclude a Fermat branch or prove/disprove Beal.

### Proof

#### T193 — global Kummer domain and complete dyadic image

C181 working proof. The canonical finite certificate is independently
checked; its exact finite table is the separate C180 E2 claim. The table
does not by itself prove the universal bridges established below.

##### 1. Objects and the exact descent map

Let h=X^4-4X^3+6X^2+9 and f=X(X-4)h. Let C be the smooth
projective curve over Q with affine model Y^2=f(X), and J its Jacobian.
C85 gives h irreducible with Disc(h)=2^8*3^5*7. Also h(0)=9 and
h(4)=105. The product discriminant identity gives

    Disc(f)=16*h(0)^2*h(4)^2*Disc(h)=2^12*3^11*5^2*7^3 !=0.

Thus there are six distinct finite branch points and the genus is2.
Since f is monic of even degree6, the two points I+,I- above infinity
are rational. In coordinates t=1/X,w=Y/X^3, they are t=0,w=+/-1;
the derivative with respect to w is nonzero there in characteristic0.

Write L=Q(a), g(a)=a^4-2a^3+3=0, rho=a^2. C85 identifies
h(rho)=0 and Q(rho)=L, with O_L=Z[a]. For k=Q orQ2, write
L_k=L tensor_Q k and A_k=k[T]/f=k x k x L_k, the coordinates
corresponding respectively to T=0,4,rho. The quartic L is distinct
from the quadratic Q(sqrt(-35)) used for C177's point domain.

Poonen--Schaefer [PS], Sections3--5, applies in characteristic0 with
covering prime2, the second roots of unity, squarefree degree6 and
unramified infinity. The hyperelliptic involution acts as -1 on J,
so its isogeny phi=1-zeta is multiplication by2. Rational I+ gives
a degree-one divisor and Pic^0(C_k)=J(k), by PS Proposition3.2.
Theorem11.3 applies because f has the odd-degree factor X. It makes

    delta_k: J(k)/2J(k) -> A_k*/(A_k*^2 k*)

injective. Proposition12.1 puts its image in the kernel H_k of the
norm to k*/k*^2. All assertions cover EVERY Jacobian class, not just
classes represented by rational-point differences.

There is a canonical group isomorphism

    L_k*/L_k*^2 -> H_k,   [d] -> [(1,N(d),d)].

Indeed a tuple(s,t,w) can be normalized by the diagonal scalar s^-1
to (1,t/s,d=w/s). Its norm class is (t/s)*N(d), since the original
norm changes by the sixth power s^-6. Hence t/s=N(d) modulo k*^2.
Changing the representative by (cu^2,cv^2,cz^2) changes d only by
(z/u)^2. Conversely equality of normalized tuples in the quotient
forces the diagonal scalar to be a square from the first coordinate,
and then the L-coordinate ratio is a square. This proves both
surjectivity and injectivity. There is NO condition N(d) in k*^2.
Let Delta_k denote delta_k followed by the inverse of this isomorphism.

##### 2. Full global support and nine independent squareclasses

Put S={2,3,5,7}, with the real place included when applying PS.
Outside S, f is integral, monic with unit discriminant, and residue
characteristic is odd. PS Proposition12.4 and its following remark
give good reduction and unramified descent at EVERY such prime.
Proposition12.5 describes this in the norm/scalar quotient: for any
normalized representative (1,N(d),d), an auxiliary fractional rational
ideal q makes all three prime-to-S component ideals squares.
The first component1 forces every outside-S exponent of q to be
even. Extension to a prime P of L multiplies that even exponent by
e(P/p), still even. The third component therefore forces ord_P(d)
even for EVERY P outside S. This argument allows fractional ideals,
all denominator valuations and all Jacobian classes.

Define U={d inL*: ord_P(d) even for allP notaboveS}/L*^2.
C85 gives class number1 and the complete prime factorizations

    (2)=P2^4, (3)=P30^3 P32, (5)=P5 Q5, (7)=P7^2 Q7.

The residue degrees, in this order, are1,1,1,1,3,1,2. With
pi=a-1, b=1+a-a^3, d5=a^2-a-1, their principal generators are

    P2=(pi), P30=(a), P32=(a-2),
    P5=(d5), Q5=(5/d5), P7=(b), Q7=(7/b^2).

The first, second, third, fourth and sixth identities are C85. The
other two follow by dividing the complete factorizations. Their
generators are integral because their principal fractional ideals
are integral; all denominators are nonzero by their nonzero norms.
C86 supplies ALL units, uniquely (-1)^s epsilon^n where
epsilon=a^2+a+1, s in{0,1}, n inZ. C87's full237 basis argument
extends by the two distinct prime parities at5.

More explicitly, for any d inU select its seven S-prime parity bits.
Remove the corresponding generators from d. The residual fractional
ideal has all exponents even, hence equals B^2; negative exponents
are retained. C85 makes B=(z). Removing z^2 leaves a unit, whose
class is exactly (-1)^s epsilon^t by C86. Conversely all these
products have even valuations outside S. Independence follows by
first comparing the seven prime parities; any square root of a unit
has zero valuation at every prime, hence is a unit, so C86 proves
the last two coordinates independent too. Therefore U has the
ordered basis

    g0,...,g8=(-1,epsilon,pi,a,a-2,b,7/b^2,d5,5/d5)

and dimension9, with exactly512 distinct masks. In particular
Delta_Q(J(Q)) is contained in U. C87's separate norm-square kernel
of16 classes is not this group and is not substituted for it.

A concrete counter-control to that mistaken restriction is the actual
rational point P=(-1,10): f(-1)=100. By Section4 its normalized
symbol is1+rho, with N(1+rho)=h(-1)=20, not a rational square.
Thus even the actual rational Jacobian image need not have square norm.

##### 3. Exact dyadic field and square test

C85 proves that pi=a-1 has Eisenstein polynomial

    G(Z)=Z^4+2Z^3-2Z+2

over Z2, hence K=L tensor Q2 is a degree4 totally ramified field
with residue fieldF2. Its entire ring of integers is
R=Z2[pi], with basis1,pi,pi^2,pi^3. Normalize v(pi)=1; v(2)=4.
For every nonzero sum c_i*pi^i with c_i inQ2,

    v(sum_i c_i*pi^i)=min_i (4v2(c_i)+i).

The nonzero summands have distinct residues modulo4 of their
valuations, so the minimum is unique and cannot cancel. Integral
elements are precisely those with every c_i inZ2. This is a
complete DVR, including all2-adic coefficients, not merely rational
coordinate samples. For rational field elements the independent
checker can instead use v2(N_K/Q2(d))=v(d), because residue degree1.

For EVERY unit u inR, the following test is necessary and sufficient:

    u is a square inK iff u modpi^9 is a unit square inR/(pi^9).

Necessity follows since any square root of a unit is a unit. For
sufficiency lift a residue root to v0 inR*. Then u/v0^2=1+e,
v(e)>=9. As v(4)=8, d=e/4 belongs to piR. The map z -> d-z^2
preserves piR and increases the valuation of every difference by
at least1, since z+w belongs to piR. Iteration is Cauchy in complete
R, converging to z+z^2=d. Then (1+2z)^2=1+4d=u/v0^2.
This elementary proof makes no invalid simple-root assumption at2.

For arbitrary q inK*, first compute n=v(q). A square requires n
even. If n is even, q is square iff the unit q/pi^n passes the
complete residue test. This treats negative valuations too. There
is no further quotient by rational scalars: that quotient was already
removed in Section1 using the first factor of A_k.

For the finite integral lattice put R0=Z[pi] inside the rational
quartic algebra. The lattice is the Z-span pi^9 R0, generated by
pi^9,...,pi^12; it is not an ideal of the rational field itself.
Its quotient agrees with R/(pi^9). Indeed the ideal matrix M is
integral with determinant of absolute value512; its adjugate gives
512 R0 subset pi^9 R0. Reducing2-adic coefficients modulo512 proves
surjectivity from R0. If an integer vector lies in M Z2^4, its
coordinates under M^-1 are rational numbers with power-of-two
denominators and are2-integral, so they are integers. This proves
the kernel is exactly M Z^4 without an unproved completion bridge.
The canonical finite certificate reconstructs this pi^9 ideal lattice,
the entire512-element quotient ring, its256 units and their square
images. Exact integral coordinates determine both multiplication and
all residues. Completeness of the ring follows also from the DVR
index[R:pi^9 R]=2^9. The producer and checker use different ring
representations and different valuation algorithms.

##### 4. Local divisors and the full-image dimension gate

PS Proposition5.1 kills EACH rational infinity point under the
(x-T) map. For an ordinary affine point P=(x,y) inC(Q2), y!=0,
the symbol of [P-I+] is

    Delta_2([P-I+])=[(x-rho)/x].

Here x!=0,4 and h(x)!=0 follow from y!=0. Existence of y must
be proved by exact2-adic square criteria; a guessed real point or
a norm-square statement is insufficient.

For q inQ2*, its square criterion is v2(q) even and normalized unit
u congruent1mod8. An odd square has that residue, proving necessity.
Conversely write u=1+8c and solve z+2z^2=c by contraction onZ2;
then u=(1+4z)^2. This includes negative valuations and signed inputs.

For a monic separable quadratic U=X^2+bX+c inZ[X], with gcd(U,f)=1,
suppose V belongs to Q2[X]/U and V^2=f modU. The graph y=V on
Spec(Q2[X]/U) defines a degree2 effective divisor E onC overQ2.
The support need not split into two individually rational points.
PS Section5's closed-point norm evaluation gives

    Delta_2([E-2I+])=[U(rho)/U(0)].

The product over its two abscissae has even degree, so the signs
cancel. The infinity baseline contributes the trivial symbol. The
gcd condition ensures all components nonzero, in particular U(0)!=0.

One exact sufficient quadratic witness is an invertible V0 inQ[X]/U
with f/V0^2=1+8c0 coefficientwise in the complete free order
R_U=Z2[X]/U. Solve z+2z^2=c0 by the contraction z -> c0-2z^2
onR_U. Then(1+4z)^2=1+8c0, giving V=V0(1+4z) with V^2=f.
This works for split or ramified quadratic supports as well. It is a
sufficient acceptance test for a proposal, not a completeness theorem
for all proposals. An exceptional Weierstrass symbol needs a separate
argument and is not inferred from the ordinary formulas.

C85 gives the factor degrees1,1,4 of f overQ and overQ2; local
irreducibility follows from the Eisenstein field and inverse generator
change between a andrho. PS Lemma12.9 has its required odd-degree
factor, so dim J(Q)[2]=dim J(Q2)[2]=3-2=1. Lemma12.10 at the
BASE fieldQ2, covering prime2 and genus2 gives

    #J(Q2)/2J(Q2)=|2|_2^(-2)*#J(Q2)[2]=4*2=8.

There is no good-reduction assumption in this size theorem. The
injective Delta_2 therefore has image V2 of dimension3.

Only THREE independently certified divisor symbols with independent
local squareclasses prove they span all V2. If the bounded search
finds fewer, the witness search is incomplete and a smaller span
cannot replace V2 when excluding global classes.

##### 5. Finite output and universal conclusion

The canonical run and independent checker certify the following exact
data. A ring code n means the residue
of sum_(i=0)^8 bit_i(n)*pi^i, not the integer n. The complete unit
square image has eight codes

    1,17,37,117,181,229,449,465.

The256 units give32 squareclasses. Including valuation parity gives64
local classes. A class code512e+u has valuation paritye and least unit
coset representativeu. The six-bit coordinate basis has class codes

    3,5,7,9,13,513.

In these independently reconstructible coordinates, the nine global
symbols have values

    2,9,32,1,25,29,2,28,4.

They span the full six-dimensional ambient local squareclass group.
The three certified rational-abscissa witnesses are:

| x | f(x) | v2(f(x)) | odd part modulo8 | symbol v_pi | unit code | coordinates |
|---|---:|---:|---:|---:|---:|---:|
| -57 | 39346691652 | 2 | 1 | 2 | 421 | 23 |
| -44 | 8660165184 | 6 | 1 | -8 | 353 | 2 |
| 48 | 10306308672 | 6 | 1 | -16 | 373 | 24 |

Every row gives an actual point(x,y) overQ2 and a class[P-I+], by
Section4. The sign choice of the square root is immaterial to the
symbol. These three squareclasses are independent; their span has
coordinates

    0,2,13,15,21,23,24,26.

It has dimension3, equal to the entire image dimension proved in
Section4, and therefore IS the entire V2. The bounded search reached
these rows after113 proposals among the prescribed434;17 proposals
supplied certified rational points. No quadratic proposal was needed.
Neither the count nor rejection of a proposal asserts point completeness
or local insolubility outside the accepted witnesses.

Enumerating all4096 binary combinations of the nine global and three
local symbols gives64 zero relations. Their projection to the low nine
bits gives exactly64 global masks, with increasing-greedy basis

    1,24,42,64,130,258.

Equivalently, writing e0,...,e8 for the bits in the fixed global basis,
G2 is exactly the subspace defined by

    e2=0,   e3+e4+e5=0,   e1+e5+e7+e8=0       (overF2).

The three equations are independent and each displayed basis mask
satisfies them. The six masks are independent, so they span precisely
that kernel. In field representatives a corresponding basis is

    -1, a(a-2), epsilon*a*b, 7/b^2, epsilon*d5, epsilon*5/d5.

All512 membership decisions are independently checked; these equations
are an equivalent description, not an assumed restriction. Consequently
dimG2=6. As a consistency check, a nine-dimensional domain mapping into
a six-dimensional local group and then imposing a three-dimensional
image can lose at most three dimensions. This one local condition could
not by itself produce dimG2 below6.

For every P inJ(Q), evaluation norms commute with base change;
equivalently PS Section13 diagram(23) applies, with rational I+
supplying a local degree-one class at every place. Thus

    loc2(Delta_Q(P))=Delta_2(P) inV2.

Combining Section2 with the COMPLETE V2 gives
Delta_Q(J(Q)) subset G2={u inU:loc2(u) inV2}.
Section1 injects J(Q)/2J(Q) into this space. Mordell--Weil finite
generation (Milne AVs Remark20.11) and dimJ(Q)[2]=1 give

    rank J(Q)+1 = dim J(Q)/2J(Q) <= dimG2.

Hence rank J(Q)<=dimG2-1=5. No converse or equality follows solely
from the dyadic preimage. G2 uses one local condition, and is not
claimed to equal a complete Selmer group or the rational image.

##### 6. Scope

This establishes a bounded rank-premise for the rational Jacobian of
the curve appearing in C177. It does not bound its quadratic twist
here, prove a Mordell--Weil basis or saturation, classify C over
Q(sqrt(-35)), exclude the(3,4) Fermat branch or give a Beal verdict.
Universal source and arithmetic bridges remain E1; independent exact
finite reconstruction supports only the separately stated E2 claim.

### Source applicability

#### T193 — descent source and domain applicability

2026-09-27 UTC. **Final source/domain applicability GO.** The source and
complete-domain argument below was recorded before the target witness search
and squareclass enumeration. This source author has run neither. The final
root proof and both statements were read in full; their bindings and the
scope of this source verdict are recorded in Section 7.

##### 1. Primary sources, versions, and exact locators

**PS:** Bjorn Poonen and Edward F. Schaefer, *Explicit descent for Jacobians
of cyclic covers of the projective line*, author manuscript dated
10 February 1997, 40 pages, [author PDF](https://math.mit.edu/~poonen/papers/descent.pdf).
Its first page identifies the final publication as *J. Reine Angew. Math.*
488 (1997), 141–188. Every page number below is the manuscript's printed
page, equal to its one-based PDF page, not the journal pagination.

The live author PDF was opened and retrieved on 2026-09-27 at 23:03:42 UTC.
All 424907 bytes match the existing archive
`artifacts/m2/t137-third-sextic-nontorsion-v1/scout-sources/poonen-schaefer-descent-1997.pdf`,
SHA-256 `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454`.
The PDF is reused, not duplicated. The server's last-modified date is
2008-07-06; this is hosting metadata, not the mathematical manuscript date.
`live-sources/ps1997-live-retrieval.json` retains URL, timestamp, headers,
size, digest, and byte-comparison result. The existing text extraction has
SHA-256 `4f4b474bb126bd1b74c8acfc5608de671af3868dee8846e1fbee41e810ce9cd3`.
Theorem 11.3 and Lemma 12.10 were also visually inspected on rendered
manuscript pages 23 and 29. The page images are retained only as locator
and typesetting checks, not as new versions of the source.

| Exact PS locator | Relevant source statement, paraphrased |
|---|---|
| Section 3, Proposition 3.2, p.5 | A rational divisor class of degree one makes Pic^0(C) -> J(k) an isomorphism. Proposition 3.1 on pp.4–5 gives the stronger statement for all Pic when the index is one. |
| Section 4, pp.6–7 | Work in characteristic different from p with the p-th roots of unity present, with a cyclic degree-p cover of P^1 unramified over infinity. For p-power-free f with d geometric roots, genus is (d-2)(p-1)/2; the operator phi acts on J as 1-zeta. |
| Section 5, pp.7–9, diagram (7), Proposition 5.1, equation (8) | Evaluation on divisors away from ramification and infinity induces a homomorphism Pic(C) -> A*/(A*^p k*); every rational divisor can be moved to such support. The full infinity fiber is killed. Each individual k-rational point above infinity is also killed, with a moving-divisor proof on p.9. |
| Theorem 11.3, p.23 | In the presence of a rational divisor class of degree one, the map on J(k)/phi J(k) has trivial kernel if f has a k-factor of degree prime to p. The theorem has another sufficient case and a nontrivial-kernel alternative, neither needed here. |
| Proposition 12.1, p.23 | The image of Pic^0 lies in the kernel of the weighted norm A*/(A*^p k*) -> k*/k*^p. For squarefree f the weighted norm is the ordinary etale-algebra norm. |
| Propositions 12.2–12.3, p.24 and beginning of p.25 | At a finite place of residue characteristic different from p, good reduction gives an unramified image; unramifiedness in the scalar quotient is characterized by a common scalar ideal making all component ideals p-th powers. |
| Proposition 12.4, p.25, and its following remark | The whole degree-zero image is unramified outside a set containing archimedean places, places above p, and bad reduction. Integral coefficients, unit leading coefficient, and nonvanishing discriminant modulo a place away from p suffice for good reduction there. |
| Proposition 12.5, p.25 | Outside such a set, the scalar-quotient unramified condition means that some fractional ideal of k multiplies every component ideal to have p-divisible valuations. This is a condition on every class, not just point differences. |
| Lemma 12.9, p.28 | If f has n distinct irreducible factors over k, one of degree prime to p, then dim_Fp J(k)[phi]=n-2. Applies to both local and global fields. |
| Lemma 12.10, p.29 | For a number-field completion k_v over Q_l, #J(k_v)/phi J(k_v)=|p|_v^(-g[k_v:Q_l]/(p-1)) #J(k_v)[phi], with the absolute value extending the usual one on Q. No good-reduction hypothesis appears. |
| Section 13, diagram (23), p.29 | The descent maps commute with localization when rational degree-one divisor classes exist globally and locally. |

**Hensel:** The Stacks Project, [Tag 04GM, Lemma 10.153.9](https://stacks.math.columbia.edu/tag/04GM)
says that a complete local ring is henselian;
[Tag 04GG, Lemma 10.153.3(1)–(2)](https://stacks.math.columbia.edu/tag/04GG)
gives lifting of a simple residue root for a polynomial over a henselian
local ring. Both primary pages were opened live on 2026-09-27. The
precise simple-root transformation needed in residue characteristic two is
proved below; no odd-residue-characteristic test is being applied at 2.
These are continuously maintained primary reference pages. Their exact
HTML bytes, fetched at 23:08:31 UTC, are retained with stable tag URLs
and retrieval metadata; no numbered print edition is asserted.

**Finite generation:** J. S. Milne, *Abelian Varieties*, corrected author
version 2 January 2022, [author PDF](https://www.jmilne.org/math/xnotes/AVs.pdf),
Remark 20.11, printed/PDF p.45, records finite generation of A(k) for an
abelian variety over a number field. Reuse the existing T161 archive
`artifacts/m2/t161-first-sextic-dyadic-image-v1/sources/milne-abelian-varieties-2022.pdf`,
SHA-256 `bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c`.
This is explicit archive reuse, not a claim of a fresh Milne download.
This corrected author version retains the numbering of Chapter V of
*Arithmetic Geometry* (Springer, 1986), pp.103–150; its own pagination
is the locator used here. Page 45 and the version title page were read
directly for this application.

##### 2. Full model and kernel hypotheses

Use C:Y^2=f(X), f=X(X-4)h, h=X^4-4X^3+6X^2+9, and J=Jac(C).
Here C means the smooth projective curve associated to the displayed
affine equation. Let L=Q(a), a^4-2a^3+3=0, and varrho=a^2. The field L
is the auxiliary quartic; it is not the quadratic field from T192.

C85 proves h irreducible over Q and varrho a generator of L with that
minimal polynomial. Characteristic zero makes h separable. Since h(0)=9
and h(4)=105, f is squarefree. It is monic of degree six, so its double
cover is unramified at infinity and has two rational points I_+, I_-
(in the chart z=1/X, w=Y/X^3, they have z=0,w=+/-1). PS Section 4 gives
genus two. These statements hold after base change to k=Q_2 as well.

For k=Q or Q_2, p=2, zeta=-1 belongs to k, and the PS operator is [2]
on J. The point I_+ is a rational degree-one divisor, so Proposition 3.2
identifies all of J(k) with rational degree-zero divisors modulo linear
equivalence. The factor X of f has odd degree. Thus Theorem 11.3 gives
exactly

    ker(delta_k:J(k) -> A_k*/(A_k*^2 k*)) = 2J(k),
    A_k=k[T]/f = k x k x L_k,  L_k=L tensor_Q k.

This is not merely a homomorphism on classes representable by known
rational points. The representability and moving-divisor results cover
every Jacobian class. No GRH, positivity, primitivity, Fermat equation,
or Mordell–Weil basis is among these descent hypotheses.

##### 3. Scalar normalization and the complete global domain

Proposition 12.1 places the image in

    H_k=ker(N:A_k*/(A_k*^2 k*) -> k*/k*^2).

The following identification is an elementary deduction, not a further
restriction on H_k:

    L_k*/L_k*^2 -> H_k, [d] -> [(1,N(d),d)].

Indeed, a tuple (s,t,w) has norm s*t*N(w). Dividing all coordinates by
s puts it in the form (1,t/s,w/s). With d=w/s, its norm-square condition
says t/s=N(d) modulo k*^2, because N(d)=N(w)/s^4. Multiplying by a
diagonal scalar or componentwise squares leaves [w/s] unchanged. This
proves a well-defined inverse and bijectivity. **There is no requirement
that N(d) itself be a square.** The displayed representative always has
total norm N(d)^2.

For the global support theorem take the full place set
S^+={infinity,2,3,5,7}; write S for its four finite primes. The elementary
discriminant product identity gives

    Disc(f)=16*h(0)^2*h(4)^2*Disc(h).

C85 gives Disc(h)=2^8*3^5*7. Thus every discriminant prime is in S.
The integral monic model and PS Proposition 12.4's remark imply good
reduction outside S^+. Proposition 12.4 therefore covers delta_Q of
**every** J(Q) class.

Apply Proposition 12.5 to its normalized representative (1,N(d),d).
The first component is the ground field itself and equals 1. Hence the
common scalar ideal must have even valuation at every rational prime
outside S. Extension to L multiplies those even valuations by ramification
indices, so they remain even. The third component condition therefore
forces every valuation of d outside the primes above S to be even.
The conclusion is precisely containment in

    U={d in L*: v_q(d) even for every q not above S}/L*^2.

The nine proposed global generators form a complete basis of U, before
enumeration. C85/C87 supply the five distinct primes above 2,3,7 with
respective principal generators

    a-1, a, a-2, b=1+a-a^3, 7/b^2.

C85 additionally gives (5)=p_5*q_5, with distinct residue degrees 1,3,
and (d_5)=p_5 for d_5=a^2-a-1. Thus (5/d_5)=q_5. Each of these seven
generators has valuation one at its named prime and zero at the other
six; fractional expressions here generate integral prime ideals.

For arbitrary d in U, remove its seven prime parities. The remaining
fractional ideal is a square. C85's class number one removes this square
ideal by the square of an element of L*. C86's complete unit theorem
then leaves (-1)^s*epsilon^t, epsilon=a^2+a+1, with s,t in {0,1}.
This proves coverage by

    (-1,epsilon,a-1,a,a-2,b,7/b^2,d_5,5/d_5).

For uniqueness, prime valuations first kill the seven prime bits.
If an element of L has square a unit, every valuation of that element
is zero, so it is itself a unit. C86's two independent unit squareclasses
then kill the last two bits. Consequently dim U=9 and #U=512.
Only C87's complete 2,3,7 domain argument is reused. Its norm-square
kernel and its earlier rational-point corollary are not premises here.

##### 4. Exact local dimension and valid witness symbols

C85 proves L tensor Q_2 is a totally ramified quartic field: the shift
of the minimal polynomial of a is Eisenstein at 2 and its full integer
ring is Z_2[a]. Since varrho generates L already over Q, tensoring that
generator presentation shows h remains irreducible over Q_2. Thus f
has exactly three factors, of degrees 1,1,4, over both Q and Q_2.
PS Lemma 12.9 gives dim J(Q)[2]=dim J(Q_2)[2]=1. Lemma 12.10, with
g=2, k_v=Q_2, p=2 and |2|_2=1/2, gives

    #J(Q_2)/2J(Q_2)=2^2*2=8, dimension 3.

The extension degree in that formula is [Q_2:Q_2]=1, not [L_2:Q_2]=4.
No good reduction at 2 is needed. The already proved kernel theorem
therefore makes the entire local descent image a three-dimensional
subspace of L_2*/L_2*^2.

The following formulas are deductions directly from PS Section 5 and
Proposition 5.1, with all support conditions stated:

* For P=(x,y) in C(k), y!=0, the affine point is away from ramification.
  Its unnormalized symbol is (x,x-4,x-varrho). Each individual rational
  infinity has trivial symbol, so the normalized symbol of [P-I_+] is
  **(x-varrho)/x**. A literal evaluation at infinity is not being made.
* Let U in k[X] be monic separable of degree two, gcd(U,f)=1. If an
  element V of k[X]/U satisfies V^2=f modulo U, its graph defines a
  k-rational effective degree-two divisor E. This includes irreducible
  U and non-rational individual support points. Products over the two
  geometric points, equivalently the etale-algebra norm, give U(T), so
  the normalized symbol of [E-2I_+] is **U(varrho)/U(0)**. The same
  symbol holds for [E-(I_++I_-)]; no equality of these two divisor
  classes is asserted. A square norm of f modulo U alone is insufficient
  to construct E: the actual square V in k[X]/U must be certified.
* More generally, closed points contribute the norm of x(P)-T from
  their residue field, with multiplicities. This is why the domain is
  not restricted to sums of individually k-rational points.

The ordinary displayed quotients cannot be used at a Weierstrass
point or when U shares a root with f. Any such proposed witness needs
an explicit moving-divisor or limiting calculation; none is silently
covered by the ordinary formulas. Neither infinity may be replaced by
a formal infinite x-coordinate. These conditions are mathematical
certificate gates for each accepted local witness.

The root draft's proposed sufficient square witness is valid without
assuming that Z_2[X]/U is a maximal order or a field. Given invertible
V_0 in Q_2[X]/U and f/V_0^2=1+8c_0 with c_0 in the finite free complete
order R_U=Z_2[X]/U, the map z -> c_0-2z^2 is a contraction in the
2-adic topology of R_U. Its fixed point satisfies z+2z^2=c_0; hence
(1+4z)^2=1+8c_0, and V=V_0(1+4z) is the required square root.
This is an elementary existence deduction for each certified proposal,
including split or ramified quadratic support. It is not a completeness
test for all possible local divisors, and it does not invoke a local-ring
Hensel statement on an order that might be a product.

Three independently certified local classes with independent symbols
necessarily span the entire local image, by its dimension three.
Fewer independent witnesses indicate an incomplete witness search.
They never justify shrinking the full local image.

##### 5. Ramified dyadic square criterion and rank implication

Let pi=a-1 and R=O_(L_2). C85 gives a complete DVR with residue F_2 and
v_pi(2)=4. Thus R/(pi^9) has 512 elements and 256 units. For a nonzero
element first remove an even valuation; odd valuation is an immediate
nonsquare. A remaining unit u is square in L_2 if and only if its
residue is a square of a unit modulo pi^9.

Proof of the sufficient direction, using the cited simple-root Hensel
theorem: if u/v^2=1+e with v a unit and v_pi(e)>=9, then e/4 lies in
pi R. The polynomial Z^2+Z-e/4 has simple residue root 0, so has a root
z in R. Consequently 1+e=(1+2z)^2. Necessity follows by reduction.
This uses 9>2v_pi(2)=8. PS Proposition 12.3's odd-residue-characteristic
criterion is not being applied at 2. The finite square table must use
the full integer ring and the pi-adic lattice, not an unramified model
or the nonmaximal varrho power order.

Let V_2 denote the proved full local image and
G_2={d in U:loc_2(d) in V_2}. PS localization compatibility and global
coverage place delta_Q(J(Q)) in G_2. Finite generation (Milne, loc. cit.)
and the elementary structure theorem for finitely generated abelian
groups give dim J(Q)/2J(Q)=rank J(Q)+dim J(Q)[2]=rank J(Q)+1.
The exact kernel therefore implies rank J(Q)<=dim G_2-1. The actual
dimension of G_2 is an output of the future finite certificate. No rank
one, full Selmer computation, saturation, or complete point list follows
from this source audit alone.

##### 6. Input bindings and status

These existing internal working proofs are not external publications:

| Accepted input artifact | SHA-256 |
|---|---|
| `artifacts/m2/t113-quartic-class-number-v1/proof-and-certificate.md` (C85) | `3e88ac4291c42ed22b850fe6b1529c8fbc2c50433e4dcf53bca3d3eb8980f3e5` |
| `artifacts/m2/t114-quartic-units-v1/proof-and-certificate.md` (C86) | `986c7e9dca38295d276b7662d723685ea37291575365ef14293653fd4756e866` |
| `artifacts/m2/t115-quartic-norm-kernel-v1/proof-and-certificate.md` (C87) | `2d7a26cb33ef6a725a5c805105d8dab3eb2bd81efb191a05b6c2b50cd5fbf9a4` |

Six retained retrieval/primary-page/image files and the three reused
source files are bound by `live-sources/manifest.json`, SHA-256
`870a033857b5ab1d70a4d9f8e07d4c0617aab0985b8df9b688c1b6b6b2bba060`.
All listed bytes were checked. The Stacks HTML digests are
`698f3f4e6ecebf42ea6760d2c51e2c5aed3d8f015c82c06ae7bcada879a389de`
(04GG) and
`c7bba989c27e8c1744fc62ced692baab7ba38a9eb9383b200b335f5d075d9c40`
(04GM). These bindings identify the evidence; they do not prove its
mathematical applicability.

Source/applicability verdict: no blocker for the stated pre-enumeration
domain, normalization, support theorem, local dimension, and valid-symbol
contract. Primary papers provide the general theorems; the model-specific
normalization and completeness arguments above are labelled deductions.
No source computation or external code/data package is a premise of these
steps. Numerical witness and preimage claims are supported separately by
the new independent finite certificates. Source-file bindings are complete.
This memo does not promote a claim.

##### 7. Final target bindings and source/scope verdict

The following final root-owned files were read in full on 2026-09-27 UTC:

| Artifact in this package | SHA-256 |
|---|---|
| `proof.md` | `97aa9810077d074674976239daa6fc1f0f889e883d0c28e7e49ca4a03feaff73` |
| `statement.txt` (C181 working universal statement) | `d22c44a188a54a3711e801f66e977499041c652af7ddfd45ee93b6ebb365712a` |
| `finite-statement.txt` (C180 fixed finite statement) | `26e7b2c3db81bbf1034db0596eb37c6cbe958a31302d0aa05de23a84ec64ced0` |
| `input-pins.json` | `d6482443cae802cae97d860637dda263ac8f865b5a955c31d72595ee0209cb25` |

All fourteen file bindings in the input-pins file were checked. Its three
accepted claim snapshots agree with the C85/C86/C87 scopes used above;
the proof artifacts, rather than a status label alone, supply the premises.

The final proof applies the exact kernel to every J(Q) and J(Q_2) class,
uses the complete nine-dimensional global domain, and uses three certified
ordinary local points only after proving the local image dimension three.
Its chosen abscissae -57,-44,48 avoid every forbidden support once their
nonzero square values are certified. The source's individual-infinity
clause therefore justifies all three actual witness symbols. No quadratic
or Weierstrass formula is needed for the final selected local witnesses.
The optional quadratic construction remains a valid witness-search method,
with the separately stated existence gate.

Given the independently checked finite preimage dimension six, the rank
conclusion is exactly rank J(Q)<=5. It is not rank five or rank one.
The proof's direct integral-lattice/completion argument and contraction
square-root proofs are self-contained deductions; they require no extra
unverified source comparison. Its concrete point (-1,10), whose normalized
symbol has nonsquare norm20, is consistent with the full norm/scalar target.

**Final source and scope verdict: GO, with no unresolved access,
interpretation, or applicability gap for these bound files.** This verdict
does not re-execute the finite arithmetic or replace its independent checker.
The separate `next-step-draft.md` is an unexecuted E0 proposal; its suggested
moving-divisor, odd-prime, and non-torsion arguments are not T193 premises
or conclusions.

<a id="s194"></a>

## 194. Quartic odd local descent

Statements and finite conclusions

**C182.** Let h(X)=X^4-4X^3+6X^2+9, f(X)=X(X-4)h(X), and let C/Q be
the smooth projective genus2 curve Y^2=f(X), with rational infinities
I+,I- labelled by Y/X^3=+1,-1. Put J=Jac(C). For ANY root a of
T^4-2T^3+3, set L=Q(a), rho=a^2, pi=a-1, epsilon=a^2+a+1,
b=1+a-a^3 and d5=a^2-a-1.

For k=Q,Q3,Q5 put L_k=L tensor_Q k, A_k=k x k x L_k and
H_k=ker(N:A_k*/(A_k*^2 k*) -> k*/k*^2). The normalized
Poonen--Schaefer map Delta_k on EVERY J(k), using the identification
[d] -> [(1,N(d),d)] of L_k*/L_k*^2 with H_k, has kernel EXACTLY
2J(k). There is NO additional condition that N(d) be square.

Let U={d in L*: every valuation outside ALL primes above{2,3,5,7}
is even}/L*^2, with its ordered basis

    g0,...,g8=(-1,epsilon,pi,a,a-2,b,7/b^2,d5,5/d5).

Use mask bit i for gi. Let G2 be the subgroup defined by
e2=0, e3+e4+e5=0, e1+e5+e7+e8=0 overF2; it has64 classes
and contains EVERY Delta_Q(J(Q)) by C181.

The two local algebras are L3=Q3 x E3, with E3 totally ramified
cubic and residue fields F3,F3, and L5=Q5 x E5, with E5 unramified
cubic and residue fields F5,F125. Use the uniformizers (a-2,a) at3
and (d5,5/d5) at5; the residue images of a are respectively(2,0)
and(3,t), with F125=F5[t]/(t^3+t^2+3t+4). For EVERY nonzero
element in each component, squarehood is equivalent to even normalized
valuation and square residue of the remaining unit, including negative
valuations. Record four bits in linear-valuation, linear-residue,
cubic-valuation, cubic-residue order, with residue bit1 for a nonsquare.

For p=3,5, both J(Qp)[2] and J(Qp)/2J(Qp) have dimension2.
The ENTIRE local images Vp=Delta_Qp(J(Qp)) have bases

    V3: [1+rho], [4-rho], with coordinates2,3;
    V5: [1+rho], [1+rho/64], with coordinates11,2.

Let D1=[(-1,10)-I+] and T=[(0,0)-(4,0)] in J(Q). The V3
basis symbols arise from D1,T, respectively. The second V5 symbol
arises from [P5-I+] for an actual P5 in C(Q5) with x=-64 and
y^2=f(-64)=77684840704. Either ordinate sign gives the same symbol.
The rational fixed symbols D1,T both have coordinate11 at5.

For e=0,4, let G_e=f/(X-e)-(X-e) and E_e be its degree5 graph
divisor Y=X-e, retaining multiplicities. Then
div(Y-(X-e))=W_e+E_e-3I+-3I-, where W_e=(e,0). This gives
Delta(W0-I+)=[rho/36]=1, Delta(W4-I+)=[(4-rho)/4], and
Delta(T)=[4-rho]. The class T has exact order2; D1 has infinite order.
The exact identities b*d5=a+2 and
1+rho=(-epsilon*d5)*(a-1)^2 identify Delta(D1) with mask131
and Delta(T) with mask177. Their norm squareclasses5 and105 are
independent overQ.

The FULL subgroup

    G235={d in G2:loc3(d) in V3 and loc5(d) in V5}

has EXACTLY the four masks0,50,131,177 and basis50,131. Each
individual odd-prime condition retains16 of the64 input masks.
Moreover Delta_Q(J(Q))=G235, and the classes of D1,T form a basis
of J(Q)/2J(Q). Since dim J(Q)[2]=1, rank J(Q)=1, unconditionally.

This is a working E1 result for the fixed rational Jacobian. The image
equality concerns Jacobian classes, not realization of every class by
a single curve point. It is not a full Selmer identification, an integral
Mordell--Weil basis or saturation result, a twist rank, a classification
of C(Qsqrt(-35)), a Fermat-branch exclusion, or a Beal verdict.

**C183.** In the exact algebra Q[a]/(a^4-2a^3+3), put rho=a^2,
epsilon=a^2+a+1, b=1+a-a^3 and d5=a^2-a-1.
For h=X^4-4X^3+6X^2+9, f=X(X-4)h, the two polynomials
G_e=f/(X-e)-(X-e) have ascending coefficient vectors

    G0=(-36,8,-24,22,-8,1), G4=(4,8,0,6,-4,1).

The certificate's exact rational Bezout pairs give gcd(G_e,f)=1.
Their values are G0(0)=-36,G0(rho)=-rho and
G4(0)=4,G4(rho)=4-rho. The normalized G0 value is(a/6)^2;
the ratio of the normalized G0/G4 values equals
(4-rho)*(a/(3*(4-rho)))^2. The exact identities

    f(-1)=100, N(1+rho)=20, N(4-rho)=105,
    b*d5=a+2, 1+rho=(-epsilon*d5)*(a-1)^2,
    4-rho=-(a-2)*b*d5

all hold, where N is the rational multiplication determinant.

For the four fixed finite residue models F3,F3,F5 and
F5[t]/(t^3+t^2+3t+4), EVERY nonzero square row is checked:
respectively2,2,4,124 rows, with square-image sizes1,1,2,62.
Use residue images of a equal to2,0,3,t and formal uniformizers
a-2,a,d5,5/d5 respectively. Every certificate localization row
q=u^n*A(a)/B(a), with integer n and integral four-vectors A,B,
is an exact rational-algebra identity. Both residues are nonzero,
and the recorded residue Abar/Bbar and square bit match the full tables.
This includes the declared negative-exponent and square-rescaling controls.

For the ordered nine elements
(-1,epsilon,a-1,a,a-2,b,7/b^2,d5,5/d5), the resulting four-bit
coordinates (valuation parity then unit nonsquare bit in each component)
are respectively

    at3: 10,0,8,6,1,0,0,8,2;
    at5: 0,10,2,2,8,2,10,1,4.

The fixed symbols1+rho and4-rho have coordinates2,3 at3 and
11,11 at5. The symbol1+rho/64 has coordinate2 at5, and
f(-64)=77684840704 has5-valuation0 and residue4.
The selected spans are exactly{0,1,2,3} at3 and{0,2,9,11} at5.
The fixed pair fills the first span; at5 the first search proposal
x=-64 supplies the second independent vector with1+rho.

For EVERY one of the64 masks in the pinned accepted G2 certificate,
the two membership decisions are checked, giving128 decisions.
Each prime retains16 masks; their entire intersection is
{0,50,131,177}, with basis{50,131} and dimension2. The field
identities above identify1+rho with mask131 up to the square(a-1)^2,
and4-rho with mask177 exactly. The complete used search prefix
consists of one rational proposal; no quadratic proposal is selected.

This E2 statement is ONLY the fixed finite rational-algebra, polynomial,
residue-table, symbol, control and binary computation. Actual completed
fields and local valuations, divisor realization, complete local images,
global coverage, rank and infinite order are separate universal E1
arguments. No finite point census, full Selmer group, Mordell--Weil basis,
Fermat exclusion or Beal verdict is asserted here.

### Proof

#### T194 — odd local descent and the rational rank interval

Working universal E1 proof, with the fixed arithmetic separately checked
in the canonical finite certificate. Sections1--5 prove the universal
bridge; Section6 applies the independently checked output. No dimension
for the intersection is assumed in the universal bridge.

##### 1. The actual descent maps and local dimensions

Let h=X^4-4X^3+6X^2+9, f=X(X-4)h, and let C/Q denote the smooth
projective curve Y^2=f(X). Write J=Jac(C), and I+,I- for the rational
infinity points with Y/X^3 approaching +1,-1. Fix ANY root a of
g=T^4-2T^3+3 and L=Q(a), rho=a^2. C85 identifies Q(rho)=L and
O_L=Z[a]. C181 proves the global descent, its full nine-bit domain U,
and the complete dyadic preimage G2 of dimension6/cardinality64.
These are accepted inputs, not deductions from an observed point list.

For k=Q3 or Q5, put L_k=L tensor_Q k and A_k=k[T]/f=k x k x L_k.
The source applicability memo checks PS1997 Sections3--5, Theorem11.3,
Proposition12.1 and Lemmas12.9--12.10 at each of these fields. Explicitly,
f is squarefree of degree6, the cover has genus2, k has characteristic0,
the covering prime is2, the operator1-(-1) is [2], and I+ supplies a
rational divisor of degree1. Thus the rational Picard degree-zero group
is ALL J(k). The factor X has odd degree. The PS map therefore has
kernel EXACTLY2J(k), including classes not generated by known points.

Its image lies in H_k=ker(N:A_k*/(A_k*^2 k*) -> k*/k*^2).
The isomorphism L_k*/L_k*^2 -> H_k is [d] -> [(1,N(d),d)]: dividing
a representative (s,t,w) by the scalar s gives d=w/s and forces only
[t/s]=[N(d)]. Changing representatives changes d by a square. No
condition that N(d) itself be square remains. Denote this normalized
map by Delta_k; it is compatible with localization of Delta_Q.

C85 proves the complete decompositions

    L tensor Q3 = Q3 x E3, E3/Q3 totally ramified cubic;
    L tensor Q5 = Q5 x E5, E5/Q5 unramified cubic.

At3, g mod3=X^3(X+1). The simple residue root2 lifts to c in Z3.
In g=(X-c)m, the monic cubic m has reduction X^3 and constant term
of3-valuation1, so it is Eisenstein; its full ring is Z3[a]. At5,
g mod5=(X-3)(X^3+X^2+3X+4), with the cubic irreducible and the
factors coprime, giving the linear and unramified cubic completions.
The generator identity for rho base-changes over each field, so h
has two irreducible factors of degrees1,3 at both primes. Consequently
f has exactly four irreducible factors of degrees1,1,1,3. PS Lemma12.9
gives dim J(k)[2]=4-2=2. Lemma12.10, with |2|_k=1, gives

    dim_F2 J(Qp)/2J(Qp)=2, p=3,5.

No good-reduction hypothesis is needed here. The exact kernel therefore
makes the ENTIRE local image Vp=Delta_Qp(J(Qp)) dimension2.

##### 2. Complete squareclass coordinates and exact localization

Order the two components as linear then cubic. At3 use uniformizers
u31=a-2 and u33=a; their residue maps send a to2 and0 in F3.
At5 use u51=d5=a^2-a-1 and u53=5/d5; the residue maps send a
to3 in F5 and t in F5[t]/(t^3+t^2+3t+4), respectively.
C85 proves (a-2),(a),(d5) are precisely their indicated prime ideals.
Since (5) is the product of the two distinct primes with exponent1,
(5/d5) is the other prime. Thus each displayed element has valuation1
at its own component and0 at the other. The residue degrees are
1,1,1,3; in particular the cubic at3 has residue F3, not F27.

For any component K and any q in K*, write q=u^n v with v a unit,
n the normalized integer valuation. Since the residue characteristic
is odd, q is square if and only if n is even and the residue of v
is square in the residue field. Necessity is immediate. For sufficiency,
lift a nonzero residue square root of v; T^2-v has unit derivative
at that root, so simple-root Hensel in the complete DVR supplies a
square root. This also proves the assertion for negative n.

The unit reduction is surjective, and its kernel1+m consists of squares
by the same argument. The residue multiplicative group has square subgroup
of index2: the square map has kernel{1,-1}. Thus each field has exactly
four squareclasses, parametrized by valuation parity and a residue-square
bit. Their product gives an exact four-bit model of L_p*/L_p*^2.
Use bit order (linear valuation, linear residue, cubic valuation, cubic
residue), with residue bit0 for a nonzero square and1 otherwise.
Each coordinate is additive under multiplication of squareclasses.

The finite computation uses no approximate root. For each supplied
q in L* and component uniformizer u it exhibits an exact identity

    q=u^n A(a)/B(a), n in Z, A,B in Z[T], deg A,deg B<4,

where both A(a) and B(a) have nonzero image in O_L/P. Embedding into
the completion, both are units. The identity therefore proves the
EXACT valuation n and the unit residue Abar/Bbar. Checking equality
in Q[T]/g and the two nonzero residue conditions is a full certificate;
it does not presuppose the producer's valuation algorithm. It handles
denominators, ramification and negative exponents without precision bounds.

The method can represent every global q at each component. After dividing
by u^n, clear negative valuation at the other prime using a power of its
principal generator, which is a unit at the chosen prime. The product is
integral at both primes over p. Since O_L=Z[a], its rational coefficients
are p-integral. Clearing the remaining denominator by an integer prime
to p then gives integral A and B, both units at the selected prime.
Only the finite identities actually used are required for the certificate.

##### 3. Moving the Weierstrass divisors and the lower bound

Let P1=(-1,10), D1=[P1-I+], We=(e,0) for e=0,4, and T=[W0-W4].
The exact point identity is f(-1)=100. PS Proposition5.1 kills each
individual rational infinity in its map on Pic(C); ordinary evaluation
therefore gives

    Delta(D1)=[1+rho].

The divisor of X/(X-4) is2W0-2W4: X-e has order2 at its simple
Weierstrass zero and a simple pole at each infinity. Thus2T=0.
To compute its symbol without applying an ordinary formula at a branch
point, set

    G_e(X)=f(X)/(X-e)-(X-e), e=0,4.

Each G_e is monic of degree5. It has no common root with f: at e
its value is f'(e), nonzero, and at a different root alpha of f its
value is -(alpha-e), also nonzero. Let E_e be the effective degree5
graph divisor given by G_e(X)=0 and Y=X-e, with all multiplicities.

We claim

    div(Y-(X-e))=W_e+E_e-3I+-3I-.

At W_e, Y is a local parameter and X-e has order2, so the zero of
Y-(X-e) has order1. At a root alpha of G_e, alpha-e is nonzero
and f(alpha)=(alpha-e)^2 is nonzero. The chosen graph point is
unramified for X, and the other factor Y+(X-e) is a unit there.
The identity

    (Y-(X-e))(Y+(X-e))=(X-e)G_e(X)

then gives exactly the multiplicity of alpha in G_e. It covers repeated
roots as well as distinct roots. At either infinity, with z=1/X and
w=Y/X^3, the function is z^-3(w-z^2+e*z^3); the last factor has
constant value+1 or-1, hence the pole order is3. This proves the divisor
identity and accounts for its entire support.

In J the exact relation is

    [W_e-I+]+[E_e-5I+]=3[I--I+].

The infinity correction must not be discarded in J. Its Delta image
is trivial, however, because both infinities are killed separately.
The good-support evaluation of E_e is (-1)^5 G_e(T) in the etale
algebra. The scalar sign cancels under normalization by the T=0
component. Inversion is trivial in a squareclass group. Consequently

    Delta([W_e-I+])=[G_e(rho)/G_e(0)].

Exact rational polynomial/field identities give

    G0(0)=-36, G0(rho)=-rho;
    G4(0)=4,   G4(rho)=4-rho.

Since rho/36=(a/6)^2, this yields

    Delta([W0-I+])=1,
    Delta([W4-I+])=[(4-rho)/4]=[4-rho],
    Delta(T)=[4-rho].

All arguments hold over Q and both local fields, and use no unproved
Mordell--Weil information. The exact norms are

    N_L/Q(1+rho)=h(-1)=20,
    N_L/Q(4-rho)=h(4)=105.

For explicit identification in U, reduction by a^4=2a^3-3 also gives

    b*d5=a+2,
    4-rho=-(a-2)*b*d5,
    1+rho=(-epsilon*d5)*(a-1)^2.

Thus Delta(D1) is mask131 and Delta(T) is mask177 in the original
nine-bit basis. The product of their representatives is mask50 modulo
squares. These identities are independently checked in the new finite
block; the class identifications do not rely on a norm-only guess.

Their rational squareclasses are independent: a square20^s*105^t
with s,t in{0,1} first forces t=0 by the3-valuation, then s=0 by
the5-valuation. Hence Delta(D1) and Delta(T) are independent. In
particular T has nonzero class modulo2 and exact order2 in J(Q).
Finite generation and C181's dim J(Q)[2]=1 now imply rank J(Q)>=1.
More explicitly, the finite torsion subgroup has quotient by2 of
dimension1, injecting into J(Q)/2J(Q), with nonzero class T spanning
it. The independent class D1 cannot be torsion. This proves that P1-I+
has infinite order, without a height or source rank computation.

##### 4. Full local images from actual divisors

At3 the above two global divisors already form a complete witness set.
The norm of Delta(D1) is20, a nonsquare3-adic unit, and the norm of
Delta(T) is105, of odd3-valuation. These two norm squareclasses are
independent in Q3*/Q3*^2. Since the norm of a square in L3 is square,
the two local symbols themselves are independent. Section1's exact
dimension2 therefore gives

    V3=span([1+rho],[4-rho]).

At5 first test these two already justified divisors. If their symbols
do not span dimension2, seek an additional actual divisor from the
fixed bounded witness domain. For an ordinary point with rational
abscissa x, require x not0,4, h(x) nonzero and f(x) a nonzero square
in Q5. The odd-prime criterion supplies a genuine ordinate in Q5.
Its class relative to I+ has symbol(x-rho)/x; either ordinate sign
gives the same symbol.

For a monic quadratic U in Z[X], require separability over Q5 and
gcd(U,f)=1. An actual square root V of f in Q5[X]/U gives a rational
effective degree2 graph divisor, whether U splits or is irreducible.
The class relative to2I+ has symbol U(rho)/U(0). A sufficient finite
test is a residue root V0 in (Z5[X]/U)/5 with V0^2=f and V0 a unit.
The ring Z5[X]/U is finite free and complete, even if it is a nonmaximal
order. Invertibility lifts from modulo5 by a geometric series;2V0 is
a unit. Newton iteration then converges to an actual square root.
A square norm alone is not such a witness, and failure of this sufficient
test does not certify insolubility. U(0) and U(rho) are nonzero by the
coprimality requirement.

At5 only TWO independently certified actual symbols prove the full V5,
using the dimension theorem. A smaller span or an exhausted search is
incomplete and may not be used to exclude global classes.

##### 5. Exact intersection and inference boundary

The finite certificate must give both four-bit localization maps on the
nine accepted basis elements of U, two actual independent symbols for
each Vp, and EVERY membership decision for all64 accepted G2 masks.
The squareclass homomorphisms make the coordinate of a mask the XOR
of its selected generator coordinates. The complete output defines

    G235={d in G2:loc3(d) in V3 and loc5(d) in V5}.

C181 covers every rational Jacobian class and proves its global exact
kernel. Localization compatibility and the full images V3,V5 therefore
inject J(Q)/2J(Q) into G235. If the actual finite dimension is d, the
universal conclusion is

    1 <= rank J(Q) <= d-1, and D1 has infinite order.

Only if d=2 does this give rank exactly1. No finite search is a point
census. The result does not assert a full Selmer computation, an integral
Mordell--Weil basis or saturation, a quadratic twist rank, completeness
of C(Qsqrt(-35)), a Fermat-branch exclusion or a Beal verdict.

##### 6. Fixed numerical output and exact rank conclusion

The canonical producer and independent checker both passed, with empty
stderr, from source checkpoint5608d54bf7c64608309dc58ae95e78a961e673ec.
The complete finite certificate is runs/canonical-v1/certificate.json;
its independent result is runs/canonical-v1/checked.json. In the four-bit
order of Section2, the nine global generator coordinates are

    p=3: 10,0,8,6,1,0,0,8,2;
    p=5: 0,10,2,2,8,2,10,1,4.

At3 D1,T have coordinates2,3, with full span{0,1,2,3}. At5 both
fixed divisors have coordinate11. The first rational search proposal
x=-64 satisfies f(x)=77684840704, of5-valuation0 and residue4.
It therefore gives an actual Q5 point and symbol1+rho/64, with
coordinate2. The two independent coordinates11,2 span{0,2,9,11};
by Section1 this is the ENTIRE V5. Only one search proposal was needed.
Positive/negative quadratic examples are separate adapter controls;
no quadratic search witness enters the image basis.

At each prime exactly16 of the64 G2 masks pass. The full intersection
is{0,50,131,177}, with basis50,131. These masks represent

    1, epsilon*(a-2)*b, -epsilon*d5, -(a-2)*b*d5.

All four are distinct by C181's complete independent nine-bit basis.
The upper-bound injection and the two independent rational classes D1,T
now force

    Delta_Q(J(Q))=G235,
    J(Q)/2J(Q)=span_F2(D1,T),
    rank J(Q)=1.

The equality is about Jacobian classes. It does not say every such class
comes from a single curve point, or that D1,T form an integral
Mordell--Weil basis. D1 has infinite order and T exact order2 as proved
in Section3. This rank equality uses both the complete local upper
bound and the independent rational lower bound; it is not a software
rank guess. The full exact statements are in statement.txt and
finite-statement.txt, with universal and finite scope separated.

### Source applicability

#### T194 — primary sources and odd-local descent applicability

2026-09-27 UTC source/domain audit, finalized 2026-09-28 UTC.
**Final source/domain applicability GO.** The source and complete-domain
argument below was written before the target table or witness search.
Its author has run neither. General source theorems and the deductions
for this curve are distinguished below. The frozen root proof and both
statements were read in full; Section 7 binds their final bytes and scope.

##### 1. Primary identities, versions and locators

**PS:** Bjorn Poonen and Edward F. Schaefer, *Explicit descent for
Jacobians of cyclic covers of the projective line*, author manuscript
dated **10 February 1997**, 40 pages,
[author PDF](https://math.mit.edu/~poonen/papers/descent.pdf).
Its cover identifies the published version as *J. Reine Angew. Math.*
**488 (1997), 141–188**. Locators below use printed manuscript pages,
equal to one-based PDF pages, rather than journal pagination.

The author URL was freshly opened and all **424907** bytes retrieved at
**2026-09-27 23:41:36 UTC**. They are byte-identical to the reused PDF
`artifacts/m2/t137-third-sextic-nontorsion-v1/scout-sources/poonen-schaefer-descent-1997.pdf`,
SHA-256 `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454`.
No duplicate PDF is stored. Retrieval headers, exact URL, timestamp,
size, digest and full-byte comparison are in `live-sources/ps1997-retrieval.json`.
The date in the mathematical document, not its HTTP last-modified header,
identifies the manuscript version. The already archived text extraction
is reused and the relevant sections were read directly.

| PS locator | Source statement used, paraphrased |
|---|---|
| Proposition 3.2, p.5 | A rational divisor class of degree one makes Pic^0(C) -> J(k) an isomorphism. |
| Section 4, pp.6–7 | The setting is a cyclic degree-p cover of P^1 over a field of characteristic different from p containing the p-th roots of unity, with infinity unramified. The operator on J is 1-zeta; the genus is (d-2)(p-1)/2 for d geometric branch roots. |
| Section 5, pp.7–9, diagram (7) and Proposition 5.1 | Evaluation on good divisors (support away from infinity and ramification) extends by linear equivalence to Pic(C), in the scalar quotient of the etale algebra. Each individual rational point above infinity is killed. The last statement is proved explicitly on p.9. Evaluation includes Galois orbits and multiplicities. |
| Theorem 11.3, p.23 | If a rational degree-one class exists and f has a factor of degree prime to p, the induced map on J(k)/phi J(k) has trivial kernel. The theorem's other sufficient case and nontrivial-kernel alternative are unnecessary here. |
| Proposition 12.1, p.23 | The degree-zero image has trivial weighted norm; for squarefree f this is the ordinary etale-algebra norm. |
| Lemma 12.9, p.28 | If f has n distinct irreducible factors over k, including one of degree prime to p, then dim_Fp J(k)[phi]=n-2. This applies to local and global fields. |
| Lemma 12.10, p.29 | For a number-field completion k_v above Q_l, #J(k_v)/phi J(k_v)=|p|_v^(-g[k_v:Q_l]/(p-1)) #J(k_v)[phi]. The absolute value extends the usual l-adic one. There is no good-reduction assumption. |
| Section 13, diagram (23), p.29 | Descent commutes with localization when rational degree-one divisor classes exist at all places; a global rational point supplies these classes here. |

**Hensel:** The Stacks Project,
[Tag 04GM, Lemma 10.153.9](https://stacks.math.columbia.edu/tag/04GM),
states that a complete local ring is henselian;
[Tag 04GG, Lemma 10.153.3(1)–(2)](https://stacks.math.columbia.edu/tag/04GG),
gives lifting of a simple residue root. Both primary pages were freshly
opened and retrieved on **2026-09-27 at 23:41:37–38 UTC**. They are
continuously maintained reference pages, not a numbered print edition.
Their HTML and retrieval metadata are retained. SHA-256 values are
`c7bba989c27e8c1744fc62ced692baab7ba38a9eb9383b200b335f5d075d9c40`
(04GM) and
`698f3f4e6ecebf42ea6760d2c51e2c5aed3d8f015c82c06ae7bcada879a389de`
(04GG).

**Finite generation:** J. S. Milne, *Abelian Varieties*, corrected author
version **2 January 2022**, [author PDF](https://www.jmilne.org/math/xnotes/AVs.pdf),
Remark **20.11**, printed/PDF **p.45**, states finite generation for an
abelian variety over a number field. Explicitly reuse the T161 PDF
`artifacts/m2/t161-first-sextic-dyadic-image-v1/sources/milne-abelian-varieties-2022.pdf`,
SHA-256 `bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c`.
Its title page and p.45 were read for T193; this is explicit archive
reuse, not a claim of a fresh Milne download. The author version retains
the numbering of Chapter V in *Arithmetic Geometry* (Springer, 1986),
pp.103–150; its own pagination supplies the locator here.

##### 2. Exact kernel, normalized target and full local dimension

The following are deductions from those theorems and accepted C85/C181.
Let h=X^4-4X^3+6X^2+9, f=X(X-4)h, and let C be its smooth projective
double cover, with J=Jac(C). Put L=Q(a), a^4-2a^3+3=0, rho=a^2.
C85 proves h separable and irreducible, h(0)=9, h(4)=105 and
Q(rho)=Q(a). Thus f is squarefree of degree six; its monic leading
coefficient gives two rational infinities I_+,I_- and genus two.
These facts persist over k=Q,Q_3,Q_5. The covering prime in PS is
**2**, distinct from the local residue prime 3 or 5; phi=[2].

Rational I_+ supplies degree one and X is an odd-degree factor.
Consequently PS applies to **every** J(k) class and gives

    ker(delta_k:J(k) -> A_k*/(A_k*^2 k*))=2J(k),
    A_k=k[T]/f = k x k x L_k,  L_k=L tensor_Q k.

The image lies in H_k=ker(N:A_k*/(A_k*^2 k*) -> k*/k*^2). The
elementary isomorphism used here and in C181 is

    L_k*/L_k*^2 -> H_k,  [d] -> [(1,N(d),d)].

Indeed divide a tuple (s,t,w) by its first coordinate, and put d=w/s.
The norm condition says t/s=N(d) modulo squares, since L_k has
dimension four. Changing the tuple by a scalar and component squares
changes d only by a square. Conversely the first normalized coordinate
forces any remaining scalar to be a square. This proves both directions.
There is **no extra norm-square condition on d and no remaining scalar
quotient**. Write Delta_k for this normalized map. It commutes with
localization, since the original map and the displayed normalization do.

Section 3 below gives exactly one linear and one cubic factor of h at
each of 3 and 5. Thus f has four factors, of degrees 1,1,1,3.
PS Lemma 12.9 gives dim J(Q_p)[2]=2, and Lemma 12.10 with |2|_p=1
gives **dim J(Q_p)/2J(Q_p)=2**, for p=3,5. Its base-field extension
degree is [Q_p:Q_p]=1, not the degree of the auxiliary cubic.
The full local image V_p therefore has dimension two. Two independent
actual divisor symbols fill V_p; an incomplete witness search cannot
justify substituting a smaller span. Bad reduction at 3 or 5 does not
invalidate this size theorem.

##### 3. Actual local fields and exact localization certificates

C85 Sections 3–5 prove the maximal order O_L=Z[a], the prime ideals
and their principal generators. In particular, the rho power order is
not used for residues. The local identifications can be read directly
from that proof and the following elementary completion argument.

At 3 the simple residue root 2 of g lifts to c in Z_3. Division gives
g=(X-c)m with m monic, m mod3=X^3 and m(0)=-3/c, so m is Eisenstein.
Also m(c)=g'(c) is a unit, and integral CRT gives

    O_L tensor Z_3 = Z_3 x Z_3[b],
    L_3=Q_3 x E_3,  [E_3:Q_3]=3,

where b is a root of m. C85's distinct-valuation proof shows Z_3[b]
is the full DVR, with uniformizer b and residue F_3. The first prime
P32=(a-2) has residue a -> 2 and uniformizer a-2; the second prime
P30=(a) has residue a -> 0 and uniformizer a. The cubic is totally
ramified, with v_E3(3)=3, not an unramified F_27 component.

At 5 the simple residue root 3 lifts similarly. The residual cubic
t^3+t^2+3t+4 is irreducible by C85. The remaining cubic factor m
over Z_5 is therefore irreducible, and integral CRT again splits off
Z_5. In B=Z_5[t]/m any element with nonzero reduction is a unit:
lift its inverse modulo 5 and invert 1+5z by its convergent geometric
series. Every nonzero element of B is 5^n times such a unit by taking
the minimum valuation of its three coefficients. Thus B is a DVR
with uniformizer 5, residue F_125 and fraction-field degree three;
it is the full integer ring and the cubic is unramified. Hence

    L_5=Q_5 x E_5,  [E_5:Q_5]=3,
    O_L/P5=F_5 (a -> 3),
    O_L/Q5=F_5[t]/(t^3+t^2+3t+4) (a -> t).

The global ideal identities P5=(d5), Q5=(5/d5), d5=a^2-a-1,
give component uniformizers d5 and 5/d5 respectively. Integrality of
5/d5 follows from its integral principal ideal. All four specified
uniformizers have valuation exactly one at their named prime. This
identifies genuine completions and their residue maps, not approximate
roots or arbitrary factor labels. The inverse formula for a in terms
of rho from C85 transports the same factors to h.

For any named prime P, let K be its field component, u its specified
uniformizer and R its complete DVR. An exact certificate

    q = u^n A(a)/B(a) in L,
    n in Z, A,B in Z[a], A modP != 0, B modP != 0

proves v_K(q)=n and the residue of q/u^n is Abar/Bbar in O_L/P.
Indeed the field embedding L -> K preserves the exact identity;
nonzero residues make A and B units in R. The named ideal generator
has valuation one there. This proof includes negative n, rational
denominators in q and arbitrary cancellation in its initial expression.
There is no precision cutoff and no inference from an approximately
zero value. The checker must verify the identity in the rational
quotient field and both nonzero residues independently.

In a complete DVR of residue characteristic 3 or 5, q is square iff
v(q) is even and the residue of its unit part is square. For sufficiency,
Hensel lifts a nonzero residue root of Z^2-unit; derivative 2Z is a
unit. Necessity follows from valuation and reduction. Each finite
residue field has odd order, and squaring on its multiplicative group
has kernel {+1,-1}, hence image of index two. Each component has two
independent squareclass bits, valuation parity and residue-square
character; their product gives exactly four ambient bits for L_p.
This applies unchanged to the ramified cubic at 3.

##### 4. Moving Weierstrass support and the rational lower bound

This section is an elementary deduction, not a rank assertion imported
from PS. Let W_e=(e,0), e=0,4, and

    G_e(X)=f(X)/(X-e)-(X-e).

It is monic of degree five. At e, G_e(e)=f'(e)!=0; at any other root
alpha of f it equals -(alpha-e)!=0. Thus gcd(G_e,f)=1. Let E_e be
the degree-five graph divisor of Y=X-e on G_e=0, with multiplicities.
Every point of E_e is away from ramification and infinity. The identity

    (Y-(X-e))(Y+(X-e))=(X-e)G_e(X)

shows that the other zeros, with their multiplicities, are E_e: there
Y+(X-e)=2(X-e) is a unit. At W_e, Y is a local parameter, X-e has
order two, and Y-(X-e) has order one. At either infinity Y has pole
order three and X-e has pole order one, so no leading cancellation
occurs. Therefore the exact divisor identity is

    div(Y-(X-e)) = W_e+E_e-3I_+-3I_-.

PS Section 5 permits repeated points in a good divisor. Its evaluation
on E_e is (-1)^5 G_e(T). Each individual infinity has trivial symbol
by Proposition 5.1. After normalizing the first coordinate, both the
common sign and inversion disappear in the squareclass group. Thus

    Delta([W_e-I_+]) = [G_e(rho)/G_e(0)],
    Delta([W_0-I_+]) = [rho/36] = 1,
    Delta([W_4-I_+]) = [(4-rho)/4].

The first equality is obtained by moving the divisor, not by evaluating
the ordinary formula at a forbidden branch point. Here rho=a^2 and
36 is a square. Consequently T=[W_0-W_4] has Delta(T)=[4-rho],
while div(X/(X-4))=2(W_0-W_4) proves 2T=0.

For D1=[(-1,10)-I_+], f(-1)=100 gives an ordinary rational point
and Delta(D1)=[1+rho]. The exact norm identities are

    N(1+rho)=h(-1)=20,  N(4-rho)=h(4)=105.

Their rational squareclasses are independent: 5, 105 and their product
21 are nonsquares. Hence Delta(D1), Delta(T) are independent in the
rational normalized target. Finite generation and the accepted
dim J(Q)[2]=1 give dim J(Q)/2J(Q)=rank J(Q)+1, and therefore rank>=1.
Moreover the torsion subgroup modulo 2 has dimension one, already
spanned by the nonzero image of T. Its map into J(Q)/2J(Q) is injective:
if 2Q is torsion, then Q is torsion. Independence proves D1 is non-torsion.
No Mordell–Weil basis or saturation premise is used.

At 3 the norm of D1 is a nonsquare unit (20 mod3=2), whereas the
norm of T has odd 3-adic valuation. The two norm classes, and hence
the two local symbols, are independent. This gives a complete V_3
witness pair once those exact identities are checked. No analogous
independence assumption about their images at 5 is justified by this
argument.

##### 5. Other witnesses, coverage and verdict

For an ordinary P=(x,y) over Q_p with y!=0, PS gives
Delta([P-I_+])=[(x-rho)/x]. Actual existence of a nonzero square root
of f(x) must be certified. For monic separable quadratic U with
gcd(U,f)=1, an actual V in Q_p[X]/U satisfying V^2=f defines a
degree-two graph divisor E, and Delta([E-2I_+])=[U(rho)/U(0)].
Closed points need not split over Q_p. Square norm alone is insufficient.

For a monic integral U, the finite free complete order R=Z_5[X]/U
admits the following sufficient witness test even if R is not local
or maximal. A solution V0 modulo5 to V0^2=f with 2V0 invertible
modulo5 lifts by Newton iteration in R. Invertibility lifts by the
geometric series argument, and each Newton step squares the error's
5-adic divisibility. Its limit is an actual V with V^2=f. If this
sufficient test fails, the proposal is skipped; local insolubility is
not inferred. Separability and gcd conditions remain separate gates.

Accepted C181/C180 give the full global containment in the 64-element
G2. Localization compatibility and complete V_3,V_5 then imply

    Delta_Q(J(Q)) subset G235
      ={d in G2: loc3(d) in V_3 and loc5(d) in V_5},
    1 <= rank J(Q) <= dim G235-1.

The dimension of G235 is an output, not a source hypothesis. Rank
equality one follows only if its entire independently checked finite
preimage has dimension two. No finite point search is being promoted
to point completeness or a universal local-image theorem without the
dimension gate. No Fermat primitivity, positivity, GRH, quadratic-twist
rank, external source-code execution or unpublished source rank claim
is required. No complete Selmer-group identification or Beal conclusion
is asserted.

**Pre-enumeration verdict: GO; no unresolved source access or applicability
gap in this domain and certificate contract.** The primary sources supply
general descent, Hensel and finite-generation theorems. The normalizations,
local ring arguments, localization certificate, moving divisor and rank
deductions above are explicit model-specific proofs. Source identities
and hashes do not replace the later independent finite checker. This
memo makes no claim promotion.

##### 6. Accepted input and retained-source bindings

The internal working proofs are not external publications. C85 supplies
the actual quartic arithmetic, C181 the universal global coverage and
dyadic image, and C180 its independently checked finite dyadic table.
Their relevant files were read and their SHA-256 bindings checked:

| Input artifact | SHA-256 |
|---|---|
| `artifacts/m2/t113-quartic-class-number-v1/proof-and-certificate.md` (C85) | `3e88ac4291c42ed22b850fe6b1529c8fbc2c50433e4dcf53bca3d3eb8980f3e5` |
| `artifacts/m2/t193-quartic-dyadic-descent-v1/proof.md` (C181) | `97aa9810077d074674976239daa6fc1f0f889e883d0c28e7e49ca4a03feaff73` |
| `artifacts/m2/t193-quartic-dyadic-descent-v1/statement.txt` (C181) | `d22c44a188a54a3711e801f66e977499041c652af7ddfd45ee93b6ebb365712a` |
| `artifacts/m2/t193-quartic-dyadic-descent-v1/finite-statement.txt` (C180) | `26e7b2c3db81bbf1034db0596eb37c6cbe958a31302d0aa05de23a84ec64ced0` |

`live-sources/manifest.json`, SHA-256
`210c9aa6670efac89bd2dc4e5c16d3664637ee8c6e7e661014c9b5520febc7ca`,
binds the five retained retrieval/HTML files and the three reused source
files. The PDF/text pair is one PS manuscript, not two independent
sources. Neither PS's numerical example nor external code or data is a
premise. The new finite arithmetic has its separate producer and checker;
this audit supplies the source applicability and universal bridges only.

##### 7. Final root bindings and source/scope verdict

The following frozen root-owned files were read on 2026-09-28 UTC.
The claim labels identify their intended universal and finite scopes;
this source review does not itself accept or promote either claim.

| Artifact in this package | SHA-256 |
|---|---|
| `proof.md` | `a95977608a353c89e46bb51ba7cfe4feae13a1b31926a4cc3ca91b04273fa737` |
| `statement.txt` (C182 universal target) | `7e24a54e5481055be969e047d8b3c7d05cb549e482903020de39dc2438812d57` |
| `finite-statement.txt` (C183 finite target) | `7d7399460f34e0ef44a018cf2de5fe7120e605516591456a4dd3647345211e6a` |
| `input-pins.json` | `377f5e69434cf3fc467357946c5c5b1d6bbfd607c21ae66ee11eb0e113f329b8` |

All 24 input file bindings and all five retained plus three reused
source-file bindings were verified. The three direct premise snapshots
are C85, C180 and C181; their mathematical statements match the uses
above. The draft next-step proposal is not among these premises.

The final proof retains the exact infinity correction in the Jacobian
relation and discards it only after applying the source's Picard map.
Thus its exceptional-support symbols use a valid moving divisor, with
all multiplicities accounted for. The completed-field identities and
residue-unit tests justify actual local valuations without approximate
roots, including the negative-exponent controls.

The final selected image witnesses need no quadratic construction:
at 3 they are the two actual rational divisors D1,T. At 5 they are
D1 and an ordinary local point with x=-64. Its nonzero value
f(-64)=77684840704 has valuation zero and square residue 4, so the
cited simple-root Hensel theorem gives the needed Q_5 ordinate. It
avoids every forbidden support, and each rational infinity has trivial
symbol. Together with their separately checked independent coordinates,
these are full images by the source dimension-two theorem.

Given the independently checked complete intersection
G235={0,50,131,177}, the upper bound is rank at most one. The two
independent rational symbols already proved in Section 4 supply rank
at least one. They therefore also fill the entire G235, so the proof's
stronger conclusions Delta_Q(J(Q))=G235 and the mod-2 basis D1,T
follow. The exact finite field identities locate these rational symbols
in masks 131 and 177; this identification is not inferred merely from
their norms. The result is **rank J(Q)=1**, D1 non-torsion and T of
exact order two. It is a statement about Jacobian classes, not the
realization of each class by a single curve point or an integral basis.

**Final source and scope verdict: GO, with no unresolved access,
interpretation or applicability gap for these bound files.** This audit
does not rerun the finite arithmetic or replace its independent checker.
No quadratic-twist rank, integral saturation, full Selmer identification,
C(F) point completeness, Fermat exclusion or Beal result is asserted.
The separate `next-step-draft.md`, including the proposed twist and its
local isomorphism at 3, remains an unexecuted E0 plan and supplies no
T194 premise or conclusion.

<a id="s195"></a>

## 195. Quartic twist descent

Statements and finite conclusions

**C184.** Let h=X^4-4X^3+6X^2+9, f=X(X-4)h, d=-35, and let C and C^d
be the smooth projective curves over Q with equations Y^2=f(X) and
Y^2=d f(X). Put J=Jac(C), J^d=Jac(C^d), F=Q(sqrt(-35)). For
ANY root a of T^4-2T^3+3, put L=Q(a), rho=a^2, pi=a-1,
epsilon=a^2+a+1, b=1+a-a^3 and d5=a^2-a-1.

For k=Q,Q2,Q3,Q5 put L_k=L tensor_Q k, A_k=k x k x L_k and
H_k=ker(N:A_k*/(A_k*^2 k*) -> k*/k*^2). The normalized
Poonen--Schaefer descent Delta^d_k on EVERY J^d(k), identifying
[u] with [(1,N(u),u)] in H_k, has kernel EXACTLY2J^d(k).
There is NO additional condition that N(u) be square. EVERY global
image lies in the complete dimension9 field-squareclass group

    U={u in L*: v_P(u) even for EVERY P notabove{2,3,5,7}}/L*^2,

with ordered basis g0,...,g8=(-1,epsilon,pi,a,a-2,b,7/b^2,d5,5/d5).
Bit i of a mask refers to gi; all512 masks are included.

Let W0=(0,0), W4=(4,0), and m be the full degree2 infinity fiber
on C^d. For e=0,4 let G_e^d=d f/(X-e)-(X-e) and let E_e^d be
its degree5 graph divisor Y=X-e, retaining all multiplicities. Then
div(Y-(X-e))=W_e+E_e^d-3m. The full Picard descent kills m;
the projected degree-one symbols are [d] for W0 and [4-rho] for
W4. These degree-one symbols are not asserted to lie in H_k.
Consequently T^d=[W0-W4] has exact order2 and symbol[d(4-rho)].
For every ordinary point (x,y) in C^d(k), y!=0, its class relative
to W0 has symbol[d(x-rho)/x]. For every monic separable quadratic
U0 coprime to f and actual square root V of d f in k[X]/U0, its
degree2 graph divisor E satisfies Delta^d_k([E-2W0])=[U0(rho)/U0(0)].

There are actual rational graph divisors E2,E3 defined by

    U2=X^2-3X+1, V2=35(X-1);
    U3=X^2-(963/281)X+336/281,
    V3=(1191750X+1265880)/78961.

Put A2=[E2-2W0], A3=[E3-2W0]. Both U_i are separable and
coprime to f, and V_i^2=d f modulo U_i. The symbols of T^d,A2,A3
are d(4-rho), U2(rho)/U2(0), U3(rho)/U3(0), respectively.

The local2-torsion dimensions at2,3,5 are1,2,2, and the full local
quotient/image dimensions are3,2,2. Use C181/C180's accepted six-bit
dyadic coordinates and C182/C183's four-bit odd coordinates (linear
valuation parity, linear unit nonsquare, cubic valuation parity, cubic
unit nonsquare). The three fixed classes have coordinates

    p2:(2,21,24), p3:(3,2,3), p5:(4,1,1).

The ENTIRE images Vp^d=Delta^d_Qp(J^d(Qp)) are

    V2^d=span(T^d,A2,A3)={0,2,13,15,21,23,24,26};
    V3^d=V3={0,1,2,3};
    V5^d=span(T^d,A2)={0,1,4,5}.

The middle equality follows on EVERY divisor class from the x-preserving
Q3 isomorphism (x,y)->(x,y/s), s^2=-35, and the complete accepted
image for C. The other two images are filled by actual rational classes;
no extra point search is needed. Their conditions on all512 masks retain
64,128,128 classes, respectively. Their FULL intersection is

    G235^d={u in U:locp(u) in Vp^d for p=2,3,5}
          ={0,50,195,241,322,368,385,435},

with basis50,195,322 and dimension3. The fixed rational symbols have
independent combined local coordinates4290,1173,1240. Hence
Delta^d_Q(J^d(Q))=G235^d; the classes T^d,A2,A3 form a basis of
J^d(Q)/2J^d(Q); and rank J^d(Q)=2, unconditionally. A2,A3 form
a Q-basis of J^d(Q) tensor Q, with no integral-basis assertion.

Over F, mu:C^d_F->C_F sends(x,y) to(x,y/sqrt(-35)). The invariant
and anti-invariant subgroups of J(F) are J(Q) and mu_*(J^d(Q)).
Their sum contains2J(F), and their intersection is killed by2. Thus
rank J(F)=rank J(Q)+rank J^d(Q)=1+2=3, using accepted C182.
The containment bounds the cokernel exponent by2, not its order by2.

This is a working universal E1 result for these fixed Jacobians. It
does not assert realization of every class by a single curve point,
an integral Mordell--Weil basis, saturation, an index bound, full Selmer
identification, mod2240 coverage, a complete C(F) point list, a Fermat
branch exclusion or a Beal verdict.

**C185.** In the exact rational algebra Q[a]/(a^4-2a^3+3), put rho=a^2,
d=-35, h=X^4-4X^3+6X^2+9, f=X(X-4)h. The two polynomials
G_e^d=d f/(X-e)-(X-e) have ascending coefficient vectors

    G0^d=(1260,-316,840,-770,280,-35),
    G4^d=(4,-316,0,-210,140,-35).

Their supplied rational Bezout pairs with f equal1. Their evaluations
are G0^d(0)=-36d, G0^d(rho)=-rho, G4^d(0)=4 and
G4^d(rho)=4-rho. The normalized G0 value is d*(a/(6d))^2;
the ratio of the normalized G0/G4 values is
d(4-rho)*(a/(3d(4-rho)))^2.

For U2=X^2-3X+1, V2=35(X-1), and
U3=X^2-(963/281)X+336/281,
V3=(1191750X+1265880)/78961, both remainders V_i^2-d f modulo
U_i vanish. Their discriminants are5 and549705/78961, and their
resultants with f are1225 and741821566551609600/492309163417681.
The supplied Bezout pairs give gcd(U_i,f)=1. The three exact
four-vectors for d(4-rho), U2(rho)/U2(0), U3(rho)/U3(0) are

    (-140,0,35,0), (-2,0,-3,2), (-169/112,0,-321/112,281/168),

with multiplication determinants157565625,245,2979972845/16859136.

Using the pinned accepted dyadic and odd squareclass tables and global
maps of C180/C183 as shared premises, the nine new fixed-symbol
certificates give coordinates (in T,A2,A3 order)

    p2:(2,21,24), p3:(3,2,3), p5:(4,1,1).

At2 the checker uses exact companion norms and reduction in the pi^9
ideal lattice, pi=a-1. At3/5 it checks each exact identity
q=u^n A(a)/B(a), for integer n and integer four-vectors A,B with
nonzero prescribed residues, and their square bits. Nonconstant square
rescaling and negative-valuation controls are included. Shared tables
are not claimed as new independent table computations.

The nine global coordinates are

    p2:2,9,32,1,25,29,2,28,4;
    p3:10,0,8,6,1,0,0,8,2;
    p5:0,10,2,2,8,2,10,1,4.

The selected spans are {0,2,13,15,21,23,24,26}, {0,1,2,3},
and{0,1,4,5}. Every one of512 masks is tested at all three primes,
giving1536 exact decisions and respectively64,128,128 retained masks.
The entire intersection is{0,50,195,241,322,368,385,435}, with
basis50,195,322 and dimension3. Packing the fixed local coordinates
in widths6,4,4 gives4290,1173,1240, of binary span dimension3.

Both new-image searches have empty prefixes because the fixed symbols
fill their prescribed target dimensions. Separate ordinary and relative
quadratic adapter controls exercise valid, repeated, branch and failed
sufficient-test cases. The incorrect ordinate336*V3 and V2+1 have
nonzero remainders and are explicit negative controls.

This E2 statement is ONLY the finite exact algebra, polynomial,
localization, shared-input and binary calculation. Its rank-field values
2 and3 are arithmetic outputs conditional on the separate universal
bridge. Actual completed fields, graph realization, full local images,
whole-Jacobian support, exact descent kernels and unconditional rank
claims belong to the separately reviewed E1 argument.

### Proof

#### T195 — twist descent and the rank over Q(sqrt(-35))

Working universal E1 proof. The new finite graph identities, local
witness coordinates and intersection are separate checking obligations.
No twist rank or intersection dimension is assumed.

##### 1. The curve, Picard map and exact descent kernel

Let h=X^4-4X^3+6X^2+9, f=X(X-4)h, d=-35, and let C^d/Q be
the smooth projective model Y^2=d f(X), with J^d=Jac(C^d).
Let a be ANY root of a^4-2a^3+3=0, L=Q(a), rho=a^2. C85 proves
h irreducible and squarefree and Q(rho)=L. Its values h(0)=9 and
h(4)=105 make f squarefree of degree6, hence C^d has genus2.
The two geometric infinities I+,I- are individually defined over
F=Q(sqrt(d)) and exchanged by Gal(F/Q); their sum m is the rational
degree2 fiber of the X map above infinity.
Write W0=(0,0), W4=(4,0), both rational branch points.

Over k=Q or Qp for p=2,3,5, the Poonen--Schaefer framework has
covering prime2, characteristic0, primitive root -1 and phi=[2] on
the Jacobian. The cover is unramified over infinity; a nonsquare leading
coefficient is allowed. W0 provides a rational divisor of degree1, so
PS Proposition3.2 identifies Pic^0(C^d) with EVERY J^d(k), not just
the subgroup generated by displayed points. Since X is an odd-degree
factor, PS Theorem11.3 gives exact kernel2J^d(k) for its descent map.
The relevant source hypotheses and locators are checked independently
in source-applicability.md.

Put L_k=L tensor k and A_k=k[T]/f=k x k x L_k, with the first
two factors evaluating T at0,4. The PS map on all Pic(C^d) has target
A_k*/(A_k*^2 k*). On this full target define the projection

    pr([(s,t,w)])=[w/s] in L_k*/L_k*^2.

It is well-defined: a scalar cancels and component squares give only
a square ratio. The projection is not asserted injective on the whole
Picard target. On degree zero, PS Proposition12.1 places the image in

    H_k=ker(N:A_k*/(A_k*^2 k*) -> k*/k*^2).

Restricted to H_k, pr is an isomorphism. Dividing by s gives (1,t/s,w/s),
and the norm condition forces [t/s]=[N(w/s)]. Conversely any nonzero
u gives the class of (1,N(u),u) in H_k; these constructions are inverse.
Denote pr composed with the Picard map by DeltaPic_k, and its restriction
to J^d(k) by Delta^d_k. The latter still has exact kernel2J^d(k).
There is no additional square-norm condition on u.

The distinction by degree matters. For a good point P the raw norm
of X(P)-T is f(X(P))=Y(P)^2/d. Thus a degree n Picard class has
raw norm squareclass [d]^(-n), with the same statement for closed-point
norms and multiplicities. A degree-one Picard symbol is not being
treated as an element of H_k. Only differences of equal degree enter
the Jacobian descent. These maps commute with localization.

##### 2. Full global support and local dimensions

Let S consist of the real place and the primes2,3,5,7. The polynomial
d f has integral coefficients and leading coefficient a unit away from
S. By the product discriminant formula,

    Disc(f)=16*h(0)^2*h(4)^2*Disc(h),
    Disc(d f)=d^10*Disc(f).

C85 gives Disc(h)=435456, supported only at2,3,7. Both displayed
discriminants are therefore units outside S. The PS good-reduction
criterion and Propositions12.2--12.5 apply to the ENTIRE Jacobian image,
which is unramified outside S in the scalar-quotient target.

Normalize any such image to (1,N(u),u). For a prime q outside S,
PS Proposition12.5 says there is a fractional Qq ideal c such that
multiplying every component ideal by c makes its valuation even. The
first component1 forces vq(c) even. In each component above q, its
valuation is the ramification index times that even integer; hence the
valuation of u there is even. This proves that every global image lies
in

    U={u in L*: ord_P(u) even for EVERY P notabove{2,3,5,7}}/L*^2.

The argument includes negative valuations and both primes above5.
C181 already proves the full field-arithmetic statement that U has
dimension9 and the ordered basis

    (-1,epsilon,pi,a,a-2,b,7/b^2,d5,5/d5),
    epsilon=a^2+a+1, pi=a-1, b=1+a-a^3, d5=a^2-a-1.

Thus ALL512 masks are the new global input. C181's64-class G2 and
C182's four-class G235 refer to different local images and are not
twist input domains. No extra norm-square kernel is used.

Multiplying the polynomial by d changes none of its irreducible factors.
Over Q and Q2 it has degrees1,1,4, so PS Lemma12.9 gives rational
and dyadic2-torsion dimension1. Over Q3 and Q5 the degrees are1,1,1,3,
so local2-torsion dimension2. W0 gives degree one at every place.
PS Lemma12.10, genus2, base field Qp, gives full quotient dimensions

    dim J^d(Q2)/2J^d(Q2)=3;
    dim J^d(Q3)/2J^d(Q3)=dim J^d(Q5)/2J^d(Q5)=2.

The exact descent kernel makes these the dimensions of the ENTIRE local
images Vp^d. This size theorem requires no good reduction at2,3,5.

##### 3. Moving branch support with the full infinity fiber

For e=0,4 set G_e^d=d f/(X-e)-(X-e). It has degree5 and leading
coefficient d. At e its value is d f'(e), nonzero; at any other root
alpha of f it equals -(alpha-e), also nonzero. Hence it is coprime
to f. Let E_e^d be the degree5 graph divisor on Y=X-e cut out by
the monic polynomial G_e^d/d, retaining all root multiplicities.

At W_e, Y is a local parameter and X-e has order2. Thus the zero
of Y-(X-e) has order1. At another graph point with abscissa alpha,
X-alpha is a local parameter and Y+(X-e) is a unit. The identity

    (Y-(X-e))(Y+(X-e))=(X-e)G_e^d(X)

gives exactly the multiplicity of its X coordinate in G_e^d. At either
geometric infinity use z=1/X, w=Y/X^3. The function is
z^-3(w-z^2+e z^3), whose final factor has constant value sqrt(d)
or -sqrt(d), nonzero. Thus its pole order is3 at each infinity, and

    div(Y-(X-e))=W_e+E_e^d-3m.

This is a rational divisor identity even when the infinities are not
individually rational. PS Proposition5.1 kills m itself. Evaluating the
good divisor E_e^d gives -(G_e^d(T)/d). The common sign and scalar
cancel under pr; inversion does not change a squareclass. Consequently

    DeltaPic_k(W_e)=[G_e^d(rho)/G_e^d(0)].

The exact evaluations are

    G0^d(0)=-36d, G0^d(rho)=-rho;
    G4^d(0)=4,    G4^d(rho)=4-rho.

Since rho/(36d)=d*(a/(6d))^2, the Picard symbols are

    DeltaPic_k(W0)=[d], DeltaPic_k(W4)=[4-rho].

These are evaluations on Picard classes of degree1, not independent
elements in the degree-zero norm kernel. Their quotient proves

    Delta^d_k(T^d)=[d(4-rho)], T^d=[W0-W4].

The ratio of the two normalized polynomial evaluations is exactly
d(4-rho)*(a/(3d(4-rho)))^2, a finite checkable identity. All
denominators are nonzero, since d!=0 and N(4-rho)=105.
Div(X/(X-4))=2W0-2W4 gives2T^d=0. Its symbol has norm
d^4*105, a nonsquare rational class, so T^d has exact order2 and
nonzero image modulo2. This agrees with torsion dimension1 from Section2.

For an ordinary point P=(x,y), y!=0, good evaluation and subtraction
of W0 give

    Delta^d_k([P-W0])=[d(x-rho)/x].

For a monic separable quadratic U coprime to f and a true square root
V of d f in k[X]/U, the degree2 graph divisor E is rational over k,
even if its support is not split. Subtracting2W0 cancels the square d^2:

    Delta^d_k([E-2W0])=[U(rho)/U(0)].

These formulas use an actual divisor, not merely a square norm.

##### 4. Rational proposals and sufficient local witnesses

The two proposed rational graph divisors have

    U2=X^2-3X+1, V2=35(X-1);
    U3=X^2-(963/281)X+336/281,
    V3=(1191750X+1265880)/78961.

This is the corrected visual transcription of GFE357 p.24. The closed
T194 E0 draft incorrectly multiplied V3 by336, which belongs only
to U3's constant. The error was caught before target enumeration;
the old draft is preserved and the incorrect graph is a negative control.
The source's asserted ranks, bases and index are not premises here.

For each Ui, the finite certificate must prove separability, gcd(Ui,f)=1
and Vi^2=d f modUi exactly. Then Ei is its degree2 graph and
Ai=[Ei-2W0] is an actual rational Jacobian class, with symbol
Ui(rho)/Ui(0). Also div(X)=2W0-m, so this baseline equals subtraction
of the full degree2 infinity fiber. Rational graph identities supply local divisors at every
place without imposing an integral denominator or residue-unit condition.

The local ambient arithmetic is unchanged. C181/C180 supply the full
dyadic squareclass test, quotient ring and global coordinate map;
C182/C183 supply the odd completed fields, square criterion, finite
residue tables and global maps. New witness symbols are evaluated by
new exact certificates, independently of the producer's algorithms.
At odd places q=u^n*A/B with nonzero unit residues proves the actual
valuation and residue. At2 the accepted pi^9 lattice and valuation
criterion apply to every nonzero field element, including negative
valuations. Pinned old square tables are shared premises, not newly
independent table evidence.

If the fixed local classes do not fill a full image, an ordinary
rational-abscissa proposal x is valid only when d f(x) is nonzero
and a square in Qp. At2 this means an even valuation and odd part
1mod8; at5 it means even valuation and square unit residue. These
criteria give an actual ordinate, hence the symbol in Section3.

For a quadratic proposal U monic integral over Zp, separable over Qp
and coprime to f, write R=Zp[X]/U and K=Qp[X]/U. R is finite free,
complete and separated, even if nonlocal, nonmaximal or with nonreduced
residue algebra. Suppose V0 is invertible in K and

    d f/V0^2=1+8c in R at p=2,
    d f/V0^2=1+5c in R at p=5.

At2 seek a root1+4z. The equation is z+2z^2=c, whose iteration
z -> c-2z^2 is a2-adic contraction on R. It converges to a solution,
giving (1+4z)^2=1+8c. At5, start at1 and use Newton for
Z^2-(1+5c); its derivative2Z stays a unit and the error valuation
doubles, so the complete-ring limit is a root. Multiplication by V0
in K gives an actual square root of d f, even if V0 is not an
integral unit. A finite rational polynomial identity and p-integrality
of c certify this sufficient test. A square norm alone does not.

The bounded search may miss a local point or root; failure only skips
its proposal. Only independent actual symbols numbering3 at2 or2
at5 prove an ENTIRE image, by Section2. A smaller span is incomplete
and cannot exclude global masks. All used proposals and the greedy stop
are independently checked; controls are not counted as search witnesses.

##### 5. Exact transfer at3

Here d=-35 has3-valuation0 and residue1. Simple-root Hensel lifts
the residue root1 of Z^2-d to s in Z3* with s^2=d. The map

    mu3:C^d -> C, (x,y) -> (x,y/s)

is a Q3 isomorphism preserving x and the complete branch algebra.
PS evaluates every good divisor using the factors x(P)-T, their
closed-point norms and multiplicities; these evaluations are identical
under mu3. Every divisor class has a rational good representative,
so the induced identity holds on ALL Pic^0 and commutes with the same
first-coordinate normalization. Therefore

    Delta^d_3=Delta_3 composed with (mu3)_*,
    V3^d=V3=span([1+rho],[4-rho]).

C182 proves the full original image and C183 its coordinates2,3
and span{0,1,2,3}. No new point-generation assumption is inserted.
Either sign of s works. The original W0-I+ has trivial symbol, and
d is a Q3 square, which also reconciles the ordinary basepoint formulas.
Apply this transferred image condition to ALL512 global masks.

##### 6. Complete finite intersection and rank inference

After both new local images are complete, let the exact finite output be

    G235^d={u in U: locp(u) in Vp^d for p=2,3,5}.

Each fixed global map is additive in squareclass coordinates. Thus every
one of the512 masks can be tested at all three primes by exact binary
arithmetic; all1536 decisions, the full intersection and a basis are
certificate obligations. No finite sample can substitute for this scope.
Sections1--2 and localization imply an injection

    J^d(Q)/2J^d(Q) -> G235^d.

Write bdim for the actual dimension of this upper group. Finite generation
and dim J^d(Q)[2]=1 give rank J^d(Q)<=bdim-1. Let sdim be a
proved dimension of a span of actual rational symbols. It can be
certified by the rank of their combined local coordinates, since any
global relation would give every local relation. Then

    sdim-1 <= rank J^d(Q) <= bdim-1.

This lower bound needs only finite independence, not complete localization
injectivity on U. If that sufficient independence test fails, no global
dependence conclusion follows. The nonzero T^d class gives sdim>=1.
If actual rational symbols span a subspace of dimension bdim, they fill
the upper group and Delta^d_Q(J^d(Q))=G235^d. Their independent classes
then give a basis modulo2. This still is not an integral MW basis or
saturation. Rank2 is concluded only if the certified bounds both equal2.

##### 7. Quadratic-field rank decomposition

Put F=Q(sqrt(d)), let sigma be its nontrivial automorphism, and use
mu:C^d_F -> C_F, (x,y)->(x,y/sqrt(d)). For any point P over the
algebraic closure, P+iota(P) is a fiber of the degree2 X map. All
these fibers are linearly equivalent. Summing this identity with the
coefficients of any degree-zero divisor proves iota_*=[-1] on J.
Consequently sigma(mu_*)=-mu_*.

The fixed subgroup of J(F) is J(Q). The anti-invariant subgroup is
exactly mu_*(J^d(Q)): one inclusion follows from the preceding identity;
for the other, if sigma(R)=-R, then mu_*^-1(R) is fixed by sigma,
hence rational over Q. For any R in J(F), R+sigma(R) is invariant
and R-sigma(R) anti-invariant, with sum2R. Thus the two rational
subgroups span J(F) after tensoring with Q. Their intersection is
killed by2, so their rational vector spaces form a direct sum. Finite
generation yields

    rank J(F)=rank J(Q)+rank J^d(Q)=1+rank J^d(Q),

where the final equality uses C182. Integrally their sum contains2J(F).
This bounds the quotient's exponent by2, not its cardinality by2.
No integral index, basis,2240-coset coverage, complete C(F) point list,
Fermat exclusion or Beal conclusion follows from this rank argument.

##### 8. The checked output and the resulting exact ranks

The new exact rational graph certificates verify both zero remainders
V_i^2-d f modulo U_i and Bezout identities for gcd(U_i,f)=1. Their
discriminants are5 and549705/78961, respectively. Their resultants
with f are1225 and741821566551609600/492309163417681, respectively.
Thus both graph divisors in Section4 exist over Q with the prescribed
support. The three field symbols in the ordered basis1,a,a^2,a^3 are

    T^d: (-140,0,35,0), norm157565625;
    A2:  (-2,0,-3,2), norm245;
    A3:  (-169/112,0,-321/112,281/168), norm2979972845/16859136.

The independently checked local coordinates of T^d,A2,A3, in that
order, are

    p=2: (2,21,24), in C181/C180's six-bit convention;
    p=3: (3,2,3),   in C182/C183's four-bit convention;
    p=5: (4,1,1),   in C182/C183's four-bit convention.

At2 all three fixed symbols are independent, so Section2 proves
V2^d is their span, with exactly{0,2,13,15,21,23,24,26}. At5
T^d,A2 have independent coordinates4,1, so V5^d is exactly
{0,1,4,5}. The transfer in Section5 gives V3^d={0,1,2,3}.
There are no search proposals: the fixed rational graphs already
fill both new images. Separate adapter controls are not additional
search witnesses.

On all512 global masks the respective conditions retain64,128,128
classes. All1536 decisions give the full intersection

    G235^d={0,50,195,241,322,368,385,435},
    basis(50,195,322), dimension3.

Packing the dyadic coordinate in the low six bits and the3- and5-adic
coordinates in the next four bits each gives the three columns
4290,1173,1240. Their binary span has dimension3. Section6 now
gives matching bounds2<=rank J^d(Q)<=2. Therefore

    rank J^d(Q)=2,
    Delta^d_Q(J^d(Q))=G235^d,
    (T^d,A2,A3) is a basis of J^d(Q)/2J^d(Q).

In particular A2,A3 are linearly independent modulo torsion over Q.
To see this without an integral-basis assertion, the image of the
finite torsion subgroup in J^d(Q)/2J^d(Q) has dimension1, and the
nonzero image of T^d spans it. A relation between the two free-part
images would yield one with coprime integer coefficients; reducing
modulo2 would contradict the displayed three-class basis. Since the
rank is2, A2,A3 form a Q-basis of J^d(Q) tensor Q. Finally Section7
and the accepted rank J(Q)=1 give

    rank J(Q(sqrt(-35)))=3.

These are unconditional working E1 deductions from the reviewed
universal descent and separate finite E2 arithmetic. The full image
equality concerns Jacobian classes, not realization by a single curve
point. No integral basis, saturation or finite-index bound is inferred.

### Source applicability

#### T195 — twist descent source and domain audit

2026-09-28 UTC. **Source/domain GO, including the final root-proof
applicability review.** The corrected graph proposal received GO before
enumeration. No twist table, witness search, preimage
filter or rank computation was run by this author. The initial A3
transcription issue was found by visual primary-source inspection and
reported before enumeration; the editable T195 preflight now has the
correct formula. The preserved T194 E0 draft is not a premise.

##### 1. Primary sources, versions and exact locators

**PS:** Bjorn Poonen and Edward F. Schaefer, *Explicit descent for
Jacobians of cyclic covers of the projective line*, author manuscript
dated **10 February 1997**, 40 pages,
[author PDF](https://math.mit.edu/~poonen/papers/descent.pdf).
The cover identifies publication in *J. Reine Angew. Math.* **488
(1997), 141–188**. All locators here use the manuscript's printed
pages, equal to its one-based PDF pages, not journal pagination.

The author URL was freshly opened and its full **424907 bytes** fetched
on **2026-09-28 at 00:17:32 UTC**. They match the existing T137 PDF
byte for byte, SHA-256
`0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454`.
The PDF is reused rather than duplicated. `live-sources/ps1997-retrieval.json`
retains the URL, time, headers, size and complete-byte comparison. The
server's 2008 last-modified value is hosting metadata, not the version date.

| Exact PS locator | Relevant source statement, paraphrased |
|---|---|
| Proposition 3.2, p.5 | A rational degree-one divisor class identifies Pic^0(C) with all J(k). |
| Section 4, pp.6–7 | The field has characteristic different from the covering prime p and contains its roots of unity; the cyclic cover is unramified at infinity. Its genus is (d-2)(p-1)/2 for d geometric branch roots. On J, phi acts as 1-zeta. |
| Section 5, pp.7–9, diagram (7) | Good-divisor evaluation extends to Pic(C) modulo component p-th powers and ground-field scalars. Good support avoids branch points and infinity; closed orbits and multiplicities are allowed, and every rational divisor can be moved to good support. The radical's leading scalar may be chosen freely. |
| Proposition 5.1, pp.8–9 | The complete infinity fiber m is killed on Pic(C), without a hypothesis that its individual points be rational. The additional individual-infinity clause requires rationality and is not used globally for the twist. |
| Theorem 11.3, p.23 | A rational degree-one class together with a factor of f of degree prime to p gives trivial kernel on J(k)/phi J(k). Other cases of the theorem are not needed. |
| Proposition 12.1, p.23 | The degree-zero image has trivial weighted norm; for squarefree f this is the ordinary etale-algebra norm. |
| Proposition 12.4 and its following remark, p.25 | The entire degree-zero image is unramified outside a set containing infinity, primes above p and bad reduction. Integral coefficients, unit leading coefficient and unit discriminant away from p suffice for good reduction. Monicity is unnecessary. |
| Proposition 12.5, p.25 | Outside that set, unramifiedness in the scalar quotient means a common fractional ground-field ideal makes every component ideal have p-divisible valuations. |
| Lemma 12.9, p.28 | With n distinct irreducible factors and one factor of degree prime to p, dim J(k)[phi]=n-2. |
| Lemma 12.10, p.29 | At a number-field completion k_v above Q_l, #J(k_v)/phi J(k_v)=|p|_v^(-g[k_v:Q_l]/(p-1)) #J(k_v)[phi]. No good-reduction hypothesis is imposed. |
| Section 13, diagram (23), p.29 | Descent commutes with localization if degree-one classes exist at all places. A rational point supplies them here. |

**DS:** Sander R. Dahmen and Samir Siksek, *On the generalized Fermat
equation x^5+y^3=z^7*, **July 2024, 28-page author working paper**,
[author PDF](https://few.vu.nl/~sdn249/GFE357.pdf). The title page
itself identifies working-paper status. We do not infer that no other
publication exists. The web renderer again returned 403, but four
complete direct HTTP 206 ranges freshly reconstructed all **235180
bytes** and matched the T103 archive exactly, SHA-256
`8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`.
`live-sources/GFE357-range-retrieval.json` records each range, response
header, timestamp and digest. No version-comparison gap remains.

DS Lemma **7.3**, printed **pp.23–24**, gives graph proposals D2 and
D3' and the isomorphism from the twist to C. Page 24 was newly rendered
from the pinned PDF and visually inspected; the retained page image is
an inspection aid, not a new source version. Page 23 was also visually
inspected through the pinned T192 image. The source's rational/twist
rank, integral basis and index assertions in this lemma, and Lemma 7.4's
2240-coset coverage on p.24, are **not premises**. References to Magma,
Stoll's point-search program and methods [24], [36]–[38] do not replace
exact graph identities or independence certificates. No external code
or data package is executed or trusted in this audit.

**Hensel:** The Stacks Project,
[04GM, Lemma 10.153.9](https://stacks.math.columbia.edu/tag/04GM),
gives henselianity of complete local rings;
[04GG, Lemma 10.153.3(1)–(2)](https://stacks.math.columbia.edu/tag/04GG),
gives simple residue-root lifting. Both primary pages were freshly
opened and retrieved at **00:17:33–34 UTC on 2026-09-28**. Their HTML
and metadata are retained. The stable tags identify continuously
maintained reference pages rather than numbered print editions.

**Finite generation:** Explicitly reuse J. S. Milne, *Abelian Varieties*,
corrected author version **2 January 2022**,
[author PDF](https://www.jmilne.org/math/xnotes/AVs.pdf), Remark
**20.11**, printed/PDF **p.45**. It states finite generation over a
number field and applies over both Q and F. The T161 PDF has SHA-256
`bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c`.
This is declared archive reuse, not a new Milne download. It retains
the numbering of Chapter V in *Arithmetic Geometry* (Springer, 1986),
pp.103–150; the corrected author's own pagination is used here.

##### 2. Exact transcription and an explicit baseline

Write theta=sqrt(-35), d=-35. DS uses C:Y^2=f(X) and its twist
C^d:Y^2=d f(X), with mu(X,Y)=(X,Y/theta). Page 23 gives

    D2: U2=X^2-3X+1, V2_on_C=(35X-35)/theta.

Page 24 gives, exactly,

    D3': U3=X^2-(963/281)X+336/281,
         V3_on_C=(1191750X+1265880)/(78961*theta).

Pulling the graphs back by mu therefore gives the corrected rational
proposals on C^d:

    V2=35(X-1),
    V3=(1191750X+1265880)/78961.

**There is no factor 336 multiplying V3.** The 336 is the numerator
of U3's constant term only. The extra factor in the preserved T194
E0 draft was a lab transcription error caused by reading the flattened
display; it is not a typographical error in DS. The source image
settles the issue independently of target arithmetic. The editable
T195 preflight was corrected before this domain verdict.

Define E_i directly as the graph Y=V_i on U_i=0 and define our class
A_i=[E_i-2W0], W0=(0,0). This gives an unambiguous rational degree-zero
baseline; it need not rely on an implicit Mumford convention in DS.
If a degree-two divisor is instead balanced against the full infinity
fiber m, the classes agree because div(X)=2W0-m. Exact separability,
coprimality with f and identities V_i^2=d f modulo U_i still require
the independent finite certificate. Their truth is not inferred from
the typeset proposal, nor does membership establish independence.

##### 3. Whole-Jacobian kernel and the degree-zero norm target

The remainder consists of explicit applicability deductions, using the
sources above and accepted C85/C181/C182. Let

    h=X^4-4X^3+6X^2+9, f=X(X-4)h,
    L=Q(a), a^4-2a^3+3=0, rho=a^2.

C85 proves h separable and irreducible and Q(rho)=L; h(0)=9 and
h(4)=105 give squarefreeness of f. Scaling by nonzero d preserves
the six geometric branch roots. The smooth projective C^d has genus
two. In z=1/X,w=Y/X^3 its infinity fiber has z=0 and w^2=d;
the derivative 2w is nonzero. Thus the cover is unramified there.
The two infinities are individually defined over F and form a rational
degree-two divisor m. Neither is rational over Q, since d is a negative
rational nonsquare. Only the full fiber's source clause is needed.

For k=Q,Q_2,Q_3,Q_5, W0 is a rational degree-one point. The covering
prime is 2, mu_2 is present, and the factor X has odd degree. PS
Proposition 3.2 and Theorem 11.3 therefore give a map on **every**
J^d(k), with kernel exactly 2J^d(k). This includes classes represented
by closed divisors rather than known rational-point differences.
The branch algebra is

    A_k=k[T]/f = k x k x L_k.

Choosing its monic radical does not discard the twist coefficient
from curve membership or from the ensuing point-symbol formula.
For the degree-zero image, Proposition 12.1 gives the norm kernel

    H_k=ker(N:A_k*/(A_k*^2 k*) -> k*/k*^2).

Normalize a tuple (s,t,w) by its first coordinate and set q=w/s.
Its norm condition gives [t/s]=[N(q)], since L_k has dimension four.
Changing representatives by a scalar and component squares changes q
only by a square; conversely the first normalized coordinate forces
any residual scalar to be a square. Hence

    L_k*/L_k*^2 -> H_k,  [q] -> [(1,N(q),q)]

is an isomorphism. There is no requirement that N(q) itself be square.
Call the resulting degree-zero map Delta^d_k. Projection (s,t,w)->w/s
also makes sense on the full Picard target, but that full target is
not being identified with H_k: Proposition 12.1 concerns degree zero.

##### 4. Moving support with the full infinity fiber

For e=0,4 put G^d_e=d f/(X-e)-(X-e). Its leading coefficient is d
and its degree is five. It has no common root with f: at e its value
is d f'(e)!=0, and at another root alpha it is -(alpha-e)!=0.
Let E^d_e be the graph divisor Y=X-e on G^d_e=0, with multiplicities.
Then

    div(Y-(X-e))=W_e+E^d_e-3m.

Indeed Y is a parameter at W_e, where X-e has order two. At any
other zero the factor Y+(X-e) is a unit, and
(Y-(X-e))(Y+(X-e))=(X-e)G^d_e gives the exact root multiplicity.
At each geometric infinity Y has pole order three and X-e order one.
Thus neither infinity permits cancellation; their sum is the rational
fiber m appearing in the displayed divisor.

Good-divisor evaluation uses the monic polynomial G^d_e/d and produces
(-1)^5 G^d_e(T)/d. Both its leading scalar and sign cancel under
first-coordinate normalization. PS Proposition 5.1 kills m; inversion
does not change a squareclass. Therefore the projected Picard symbols
are

    W0 -> [rho/(36d)]=[d],
    W4 -> [(4-rho)/4]=[4-rho],

where rho=a^2 and d and 1/d have the same squareclass. Passing to
degree-zero classes gives exactly

    T^d=[W0-W4] -> [d(4-rho)],
    [(x,y)-W0] -> [d(x-rho)/x],                 y!=0,
    [E-2W0]   -> [U(rho)/U(0)],               degree(E)=2.

The last line requires monic separable U, gcd(U,f)=1 and an actual
root V of d f in k[X]/U. The square of the W0 symbol is trivial.
Closed points and their norms are allowed; square norm of d f alone
is insufficient. No literal evaluation at a branch point or an
individual nonrational infinity was made. The identity
div(X/(X-4))=2(W0-W4) proves 2T^d=0; its norm squareclass is 105,
so once the displayed symbol identity is checked, it is nonzero and
T^d has exact order two.

##### 5. Complete global domain and local image dimensions

Use the PS place set S^+={infinity,2,3,5,7}. The known discriminant
of f is supported in its finite part; Disc(d f)=d^10 Disc(f) adds
no new primes. Away from S^+, d f is integral with unit leading
coefficient and unit discriminant. Proposition 12.4 and its remark
therefore apply to the whole J^d(Q) image, without monicity.

For a normalized representative (1,N(q),q), Proposition 12.5 says
a common fractional rational ideal makes all component ideals squares
outside S^+. Its first component forces every such rational exponent
to be even. Extension to L multiplies an even exponent by a ramification
index, still even; the third component therefore has even valuation at
every prime of L outside 2,3,5,7. This proves containment in the same
field-arithmetic domain

    U={q in L*: v_P(q) even for all P not above {2,3,5,7}}/L*^2.

Its full nine-dimensional basis and 512 distinct classes are the
accepted C181 arithmetic result, based on C85/C86's complete ideals
and units. The new whole-Jacobian containment was proved here; it does
not follow just from reusing L. Start with **all 512 classes**. The
original curve's 64-class G2 and four-class G235 use different local
Jacobians' images and are not the twist domain.

C85 gives factor degrees 1,1,4 for f over Q and Q_2, and 1,1,1,3
over Q_3,Q_5. Multiplying f by d does not change them. PS Lemma 12.9
therefore gives dim J^d(Q)[2]=1 and local 2-torsion dimensions 1,2,2.
Lemma 12.10, at the base fields Q_p with covering prime 2 and genus
two, gives local quotient/image dimensions **3,2,2** at **2,3,5**.
No good-reduction premise is required at these primes. The degree of
the auxiliary field is not the base-field degree in that formula.

The complete local squareclass rings, criteria and global localization
maps are arithmetic in L and transfer unchanged from C181/C180 and
C182/C183. Actual divisor symbols must fill the above image dimensions
before any proposed span may be used as the whole image. An incomplete
search is not evidence for a smaller image.

At 3, Z^2+35 has simple residue root 1. Hensel gives s in Z_3* with
s^2=d. The isomorphism mu_3(x,y)=(x,y/s) preserves x and the branch
algebra. It preserves PS evaluation on every good divisor, including
closed norms and multiplicities; moving extends this compatibility to
every degree-zero class. The normalization is the same. Consequently

    Delta^d_3=Delta_3 compose (mu_3)_*,
    V^d_3=V_3=span([1+rho],[4-rho]).

This is an equality in the original normalized coordinates and transfers
the entire accepted image. The original identity Delta([W0-I_+])=1
also confirms the agreement of point formulas. No new search at 3 is
needed. Images at 2 and 5 require new witnesses.

For a quadratic support order R=Z_p[X]/U, exact invertibility of V0
in the rational etale algebra and d f/V0^2=1+8c in R at 2 suffice:
solve t+2t^2=c by the contraction t->c-2t^2, then take V0(1+4t).
At 5 the relative condition d f/V0^2=1+5c suffices by Newton at 1.
These elementary complete-ring proofs allow nonmaximal orders and
nonreduced residue rings. V0 need not be a unit in R. This matters
at 5, where the raw d f has zero residue and the unit-root-only test
would not suffice. Both tests are sufficient witness filters only;
failure never proves insolubility of the proposal.

##### 6. Rank decomposition and exact inference boundary

The hyperelliptic involution acts by -1 on the Jacobian. A direct proof
avoids a new source assumption: geometrically, P+iota(P) is linearly
equivalent to the fiber m, also at branch points and infinity. For any
degree-zero divisor D, summing gives D+iota(D) linearly equivalent to
deg(D)m=0. This proves the action on every Jacobian class.

Over F let mu:C^d->C be (x,y)->(x,y/theta). Its conjugate satisfies
mu^sigma=iota compose mu, so mu(J^d(Q)) is the anti-invariant part
of J(F). Conversely an anti-invariant F-point pulls back to a Galois-
fixed point of J^d and is rational. The invariant part is J(Q).
For any R in J(F), R+sigma(R) is invariant and R-sigma(R) is
anti-invariant, and their sum is 2R. After tensoring with Q these
parts have zero intersection and span everything. Finite generation
over Q and F therefore gives

    rank J(F)=rank J(Q)+rank J^d(Q)=1+rank J^d(Q).

The integral subgroup contains 2J(F). This bounds its cokernel's
exponent by two, not its order by two. No integral saturation or source
index assertion enters the rank equality.

Once the new complete local images are known, localization and the
complete U containment place Delta^d_Q(J^d(Q)) in the full finite
preimage G^d_235. If its checked dimension is b and actual rational
divisor symbols have certified independent span dimension s, the
exact kernel and rational 2-torsion dimension one give

    s-1 <= rank J^d(Q) <= b-1.

Only actual matching dimensions give a rank equality and full rational
descent-image equality. DS's asserted twist rank two, its basis and
2240-coset sieve are not substitutes. No Fermat positivity/primitivity
or GRH hypothesis is used by this fixed-curve descent. No complete
Selmer identification, C(F) point classification or Beal conclusion
follows from this source audit.

**Source/domain verdict: GO for the corrected contract.** The sole
transcription issue was identified and the editable preflight corrected
before target enumeration. No further source access, interpretation or
applicability gap remains. The finite graph identities, new witness
coordinates, independence and full mask decisions are obligations
of the separate independent finite certificate, not new source facts.
This memo does not rerun that arithmetic or promote any claim. The final
root-file bindings and reviewed inference are recorded in Section 8.

##### 7. Pinned accepted inputs and source bytes

The accepted internal proofs are working project evidence, not external
publications. C85 supplies the actual quartic field/order/primes; C181
supplies the complete field-squareclass domain and the dyadic criterion;
C182 supplies the complete original V3, its universal interpretation and
rank J(Q)=1. The finite C180/C183 tables are explicitly reused premises,
not new independent arithmetic in this cycle.

| Accepted proof or statement | SHA-256 |
|---|---|
| `artifacts/m2/t113-quartic-class-number-v1/proof-and-certificate.md` | `3e88ac4291c42ed22b850fe6b1529c8fbc2c50433e4dcf53bca3d3eb8980f3e5` |
| `artifacts/m2/t193-quartic-dyadic-descent-v1/proof.md` | `97aa9810077d074674976239daa6fc1f0f889e883d0c28e7e49ca4a03feaff73` |
| `artifacts/m2/t193-quartic-dyadic-descent-v1/statement.txt` | `d22c44a188a54a3711e801f66e977499041c652af7ddfd45ee93b6ebb365712a` |
| `artifacts/m2/t193-quartic-dyadic-descent-v1/finite-statement.txt` | `26e7b2c3db81bbf1034db0596eb37c6cbe958a31302d0aa05de23a84ec64ced0` |
| `artifacts/m2/t194-quartic-odd-local-descent-v1/proof.md` | `a95977608a353c89e46bb51ba7cfe4feae13a1b31926a4cc3ca91b04273fa737` |
| `artifacts/m2/t194-quartic-odd-local-descent-v1/statement.txt` | `7e24a54e5481055be969e047d8b3c7d05cb549e482903020de39dc2438812d57` |
| `artifacts/m2/t194-quartic-odd-local-descent-v1/finite-statement.txt` | `7d7399460f34e0ef44a018cf2de5fe7120e605516591456a4dd3647345211e6a` |

All 35 file pins in `input-pins.json` were verified again with the final
root statements, and its five claim snapshots have the scopes just stated.

`live-sources/manifest.json`, SHA-256
`0eda762b98e61ee2e1a0c5f59a1eec0c19ee442727e120adfaed83a5f73a96a4`,
binds seven retained files and six reused files. Every listed digest was
checked. The new p.24 inspection image has SHA-256
`88db1367a468e6105cdcb69ae489bc6547c380f4a7f6d290a7be11ffef60cdde`.
The fresh Stacks page digests are
`698f3f4e6ecebf42ea6760d2c51e2c5aed3d8f015c82c06ae7bcada879a389de`
(04GG) and
`c7bba989c27e8c1744fc62ced692baab7ba38a9eb9383b200b335f5d075d9c40`
(04GM). PDF/text/image renditions of one paper are one source, not
independent sources. The manifest identifies bytes; the hypothesis
checks and explicit deductions above supply their applicability.

##### 8. Final root statements and applicability binding

Read the complete eight-section root proof and both exact statements on
2026-09-28 UTC. Their final numerical section gives complete local image
dimensions 3,2,2, the three independent rational classes T^d,A2,A3,
and the eight-class global intersection with basis 50,195,322. Those
are the specified outputs of the separate finite certificate, not facts
imported from DS. Conditional on those exact certificate assertions,
Sections 1–7 give equality of the rational descent image, rank J^d(Q)=2,
the stated mod-2 basis and rank J(F)=3. No additional source theorem or
unproved source rank, basis, saturation or index assertion is needed.

The further assertion that A2,A3 form a Q-basis after tensoring with Q
is justified. The finite torsion subgroup injects modulo 2 into J^d(Q)/2:
if 2Q is torsion then Q is torsion. Its image has dimension one, occupied
by the nonzero T^d. A relation between A2,A3 modulo torsion can be made
primitive in its integer coefficients; modulo 2 it would contradict the
three-class basis. Their independence and the independently deduced
rank two therefore give a rational vector-space basis, with no integral
basis or finite-index bound. The full infinity-fiber treatment and the
distinction between degree-one Picard symbols and the norm kernel remain
explicit in the final proof and statement.

| Final root file | SHA-256 |
|---|---|
| `proof.md` | `ff1191fe090befca138b4075a4ec537769122677eb3dc770b0c66a6d4184d08e` |
| `statement.txt` | `4a06c1fe465d907b20fb713ea203ee0db05319d30c5de10fc5d605416cdc1a3e` |
| `finite-statement.txt` | `ceb0d82ac9b01aaed155e1963813404464f219672ffdc90014c5d33e715a5777` |
| `input-pins.json` | `e0bb658180b0048b7f09482fa9b49b45d726e56457cc6db177428cd4d372a39a` |

The four paths are relative to this T195 package. The retained source
manifest remains the Section 7 digest, with all seven retained and six
reused source bindings verified. The associated `next-step-draft.md`
is an unexecuted E0 proposal concerning coverage modulo 64 over F; its
point and norm tests are not T195 premises or conclusions. This source
review makes no assertion about the canonical process outcome, controller
acceptance, mod-2240 coverage or the complete set of curve points.

<a id="s196"></a>

## 196. Quartic field mod64

Statements and finite conclusions

**C186.** Let d=-35, let theta be EITHER root of T^2+35, and put F=Q(theta).
Let C/F be the smooth projective curve
Y^2=f(X)=X(X-4)h(X), h=X^4-4X^3+6X^2+9, and J=Jac(C).
Let I+ be the rational infinity with Y/X^3=1, and W0=(0,0),
W4=(4,0). Let C^d/Q:Y^2=d f(X), J^d=Jac(C^d), and
mu:C^d_F->C_F send(x,y) to(x,y/theta).

Use the accepted actual rational classes on J^d

    T^d=[W0-W4], A2=[E2-2W0], A3=[E3-2W0],
    U2=X^2-3X+1, V2=35(X-1),
    U3=X^2-(963/281)X+336/281,
    V3=(1191750X+1265880)/78961,

where Ei is the degree2 graph Yi=Vi on Ui=0. Put

    P9=((theta+85)/30,(2303theta-595)/1350),
    T=mu_*(T^d)=[W0-W4], D3=[P9-I+],
    H=<T,mu_*(A2),mu_*(A3),D3> subset J(F).

Then P9 is an actual ordinary F-point of C. The class T has exact
order2. The four displayed classes form an F2-basis of the ENTIRE
group J(F)/2J(F), and FOR EVERY integer n>=1,

    J(F)=H+2^n J(F).

In particular, for EVERY R in J(F), there exist t in{0,1},
i,j,k in{0,...,63} and Q in J(F) with

    R=tT+i*mu_*(A2)+j*mu_*(A3)+kD3+64Q.

More precisely, for ANY root a of T^4-2T^3+3, let L=Q(a),
rho=a^2, epsilon=a^2+a+1, b=1+a-a^3,d5=a^2-a-1 and E=L(theta).
The field E has [E:L]=2,[E:F]=4, so h remains irreducible over F.
The normalized Poonen--Schaefer map Delta_F on EVERY J(F) has kernel
exactly2J(F), identifying E*/E*^2 with the degree-zero norm kernel
in (F x F x E)*/(squares*F*) by[q]->[(1,N_E/F(q),q)]. There
is NO extra condition that N_E/F(q) be square. Factor degrees1,1,4
give dim J(F)[2]=1; accepted rank J(F)=3 gives dim J(F)/2J(F)=4.

Restriction L*/L*^2 -> E*/E*^2 has kernel EXACTLY{1,[d]}. In
the complete independent U basis

    (g0,...,g8)=(-1,epsilon,a-1,a,a-2,b,7/b^2,d5,5/d5),

the class[d] has mask449, since d=(g0*g6*g7*g8)*b^2. Its
intersection with the accepted full rational twist image
Gtw={0,50,195,241,322,368,385,435} is trivial. Compatibility
Delta_F(mu_*(R))=res(Delta^d_Q(R)) holds for EVERY R in J^d(Q).
Hence the three twist basis classes remain independent modulo2 over F.

The point class D3 has symbol

    q9=(x9-rho)/x9=1-(85/242)*rho+(theta/242)*rho,
    N_E/L(q9)=1-(85/121)*rho+(15/121)*rho^2,
    N_L/Q(N_E/L(q9))=21*(1491/14641)^2,

with rational3-valuation3. Therefore[q9] lies outside the ENTIRE
restricted L-symbol image: every class from L has square relative norm
in L, and its rational norm is square. This supplies the fourth
independent class. The basis and subgroup-coverage assertions follow
on all Jacobian classes, not merely on classes of known curve points.

This is an unconditional working E1 result, with separate exact E2
arithmetic. It does not assert an integral Mordell--Weil basis, a bound
on [J(F):H], odd saturation, coverage modulo5/7/2240, a complete
C(F) point list, a Fermat-branch exclusion or a Beal verdict.

**C187.** Use the exact rational algebras
F=Q[theta]/(theta^2+35), L=Q[a]/(a^4-2a^3+3), and
E=L[theta]/(theta^2+35), with ordered E basis
(1,a,a^2,a^3,theta,a theta,a^2 theta,a^3 theta). Put rho=a^2,
d=-35 and f=X(X-4)(X^4-4X^3+6X^2+9). For either consistent
orientation theta or-theta, the following finite identities hold.

The accepted T195 certificate supplies precisely the eight masks
{0,50,195,241,322,368,385,435}, their basis50,195,322 and the
three fixed field symbols s0=d(4-rho), s1=U2(rho)/U2(0),
s2=U3(rho)/U3(0), with

    U2=X^2-3X+1, V2=35(X-1),
    U3=X^2-(963/281)X+336/281,
    V3=(1191750X+1265880)/78961.

For the accepted ordered elements
(-1,a^2+a+1,a-1,a,a-2,b,7/b^2,d5,5/d5),
b=1+a-a^3,d5=a^2-a-1, the product g0*g6*g7*g8 times b^2
equals d exactly, and its mask is449. All eight membership decisions
against{0,449} give the intersection{0}. The accepted input bytes are
bound shared premises, not newly independently reconstructed old tables.

Both transported ordinates V_i/theta satisfy (V_i/theta)^2=f modulo
U_i in F[X]. For x9=(theta+85)/30,y9=(2303theta-595)/1350,

    y9^2=f(x9)=-18527929/182250-(274057/182250)*theta.

Each of x9,y9,x9-4,x9-rho has the supplied exact multiplicative
inverse in E. The normalized element and its relative norm are

    q9=(x9-rho)/x9=1-(85/242)*rho+(theta/242)*rho,
    n9=q9*bar(q9)=1-(85/121)*rho+(15/121)*rho^2
       =(76-85a^2+30a^3)/121.

Conjugation fixes L and sends theta to-theta. Multiplication by n9
in the ordered L basis has columns

    (76,0,-85,30)/121, (-90,76,0,-25)/121,
    (75,-90,76,-50)/121, (150,75,-90,-24)/121.

Its determinant is46684701/214358881=21*(1491/14641)^2, with
3-valuation3, hence a rational nonsquare. The exact quadratic norms are
N_F/Q(x9)=121/15, N_F/Q(x9-4)=7/5 and N_F/Q(y9)=38269/375.
Both sides of the crosscheck

    N_L/Q(n9)*N_F/Q(x9)^5*N_F/Q(x9-4)=N_F/Q(y9)^2

equal1464516361/140625.

For EVERY one of16 bit patterns(e0,e1,e2,e3), the packet gives the
exact E-product s0^e0*s1^e1*s2^e2*q9^e3 and verifies its relative
norm equals (s0^e0*s1^e1*s2^e2)^2*n9^e3. Its rational norm has
squareclass1 for the eight patterns with e3=0 and squareclass21
for the eight with e3=1. All16 patterns, including0 and15, are checked.
Shifting y9 by1, conjugating x9 alone or omitting its denominator30
gives the recorded nonzero point remainders. The constant square4
has relative norm16 and rational norm65536 and is not a nonsquare
obstruction. A consistently conjugated full certificate is valid.

This E2 statement is ONLY the fixed exact algebra, support inverses,
accepted-input membership decisions, graph/point/norm identities and
sixteen-product calculation. Field irreducibility, whole-Jacobian PS
descent, restriction-kernel and norm interpretations, squareclass
independence, a full mod2 basis and coverage for all2^n belong to the
separately reviewed universal E1 argument. No524288-row enumeration,
integral-index bound, odd saturation or curve-point census is asserted.

### Proof

#### T196 — full quadratic-field mod2 basis and power-of-two coverage

Universal working E1 argument. Sections1--6 give the deductions and
their exact finite obligations; Section7 records the checked output
that discharges them. Canonical execution is bound in verification.md.
No source integral-basis, index or point-census assertion is a premise.

##### 1. The compositum is a field and the quotient has dimension four

Put d=-35, F=Q(theta) with theta^2=d, h=X^4-4X^3+6X^2+9,
f=X(X-4)h. Let C/F be the smooth projective curve Y^2=f(X),
J=Jac(C), and I+ its rational infinity with Y/X^3=1. Both
infinities are already rational on the original curve over Q.
Let a be ANY root of a^4-2a^3+3=0, L=Q(a), rho=a^2.
C85 gives [L:Q]=4, Q(rho)=L, and the irreducible polynomial h
of rho. Its squarefreeness and h(0)h(4)!=0 imply C has genus2.

The accepted decomposition L tensor Q5=Q5 x E5 from C182 supplies
a Q-algebra embedding L->Q5 (projection to the linear component is
injective because L is a field). If d were square in L, its image
would be square in Q5. But v5(d)=1, whereas squares have even
valuation. Thus d is nonsquare in L. It is also nonsquare in Q,
so [F:Q]=2. The compositum E=L(theta) is a field with [E:L]=2
and [E:Q]=8. Consequently [E:F]=4 and F(rho)=E. The degree4
polynomial h is therefore irreducible over F. This uses neither a
degree8 maximal order nor a new class group calculation.

Over F the characteristic is0, the covering prime is2, its roots
of unity are present, the degree-two cover is unramified at infinity,
and the rational point I+ supplies a divisor of degree1. The
hyperelliptic involution acts by minus one on degree-zero classes,
since P+iota(P) is a fiber of the X-map; thus the PS isogeny
phi=1-iota is [2]. PS
Proposition3.2 identifies Pic^0 with ALL J(F). The odd-degree factor
X satisfies Theorem11.3, so the descent has kernel exactly2J(F).
The branch polynomial has the three irreducible factors X,X-4,h;
PS Lemma12.9 therefore gives dim J(F)[2]=3-2=1. Finite generation
over F and accepted C184, rank J(F)=3, give

    dim_F2 J(F)/2J(F)=3+1=4.

This dimension concerns the entire rational Jacobian group, not just
the subgroup generated by a displayed list of divisors. The torsion
calculation specifies its2-part dimension and makes no assertion about
the full torsion order.

##### 2. Normalized descent and compatibility on every divisor class

The branch algebra over F is A_F=F x F x E, with first two
components evaluating X at0,4. By PS Proposition12.1 the degree-zero
image lies in

    K_F=ker(N:A_F*/(A_F*^2 F*) -> F*/F*^2).

Projection [(s,t,w)] -> [w/s] identifies this kernel with E*/E*^2:
after dividing by s, the norm condition is[t/s]=[N_E/F(w/s)],
and the inverse sends[q] to[(1,N_E/F(q),q)]. Scalar changes cancel
and component squares only change square representatives. There is NO
additional condition that N_E/F(q) be square. Write Delta_F for this
normalized descent on J(F); its kernel remains exactly2J(F).

Let C^d/Q:Y^2=d f(X), J^d=Jac(C^d), and
mu:C^d_F->C_F, (x,y)->(x,y/theta). It is an isomorphism preserving
the abscissa and the complete branch algebra. The normalized descent
Delta^d_Q of accepted C184 has target L*/L*^2 and exact kernel2.
For EVERY rational good divisor on C^d, its PS evaluation is a product
of x(P)-T with closed-point norms and multiplicities. Base extension
commutes with these norms: they are determinants of multiplication in
the finite support algebras. Applying mu changes no x coordinate and
no branch factor. Evaluation and division by the first component hence
commute with base extension and mu. Moving to good support, as in PS
Section5, extends the identity to EVERY degree-zero class:

    Delta_F(mu_*(R)) = res(Delta^d_Q(R)) for every R in J^d(Q),

where res:L*/L*^2->E*/E*^2 is the field-extension map. This is a
whole-Jacobian compatibility statement, not a check of several points.

The original infinity I+ is rational, so the individual-infinity
clause of PS Proposition5.1 applies. For an ordinary F-point P=(x,y),
y!=0, its class relative to I+ has symbol

    Delta_F([P-I+])=[(x-rho)/x].

All factors and denominators are invertible when y!=0. The full
infinity fiber and the twist's degree-one baseline were treated in C184;
they are not replaced by an individual nonrational twist infinity here.

##### 3. Restriction kernel and the three inherited classes

For any q in L*, if q is a square in E then

    q=(u+v theta)^2=u^2+d v^2+2uv theta

for u,v in L. The basis1,theta over L makes2uv=0; L is a field
of characteristic0, so u=0 or v=0. These alternatives give q=d v^2
or q=u^2. Conversely both such classes become squares in E. Since d
is nonsquare in L, the restriction kernel has exactly two classes:

    ker(res)={1,[d]}.

Use the complete U basis from C181, in its fixed order

    (g0,...,g8)=(-1,epsilon,a-1,a,a-2,b,7/b^2,d5,5/d5),
    epsilon=a^2+a+1, b=1+a-a^3, d5=a^2-a-1.

The finite identity d=(g0*g6*g7*g8)*b^2 places[d] at mask449.
The exact U coordinates are unique, since C181 proves the nine basis
classes independent. Accepted C184 gives the ENTIRE rational twist image

    Gtw={0,50,195,241,322,368,385,435}.

The finite certificate checks its full intersection with{0,449} is{0}.
It follows that res is injective on this entire subgroup. In particular
the three accepted basis classes T^d,A2,A3 of J^d(Q)/2J^d(Q)
remain independent after mu and base extension.

For specificity, T^d=[W0-W4] has exact order2. The rational graph
classes Ai=[Ei-2W0] have the accepted support/ordinate data

    U2=X^2-3X+1, V2=35(X-1),
    U3=X^2-(963/281)X+336/281,
    V3=(1191750X+1265880)/78961.

Their actual symbols are s0=d(4-rho), s1=U2(rho)/U2(0),
s2=U3(rho)/U3(0) in L*. C184 proves their global independence
and that they span Gtw; C185 certifies their exact representatives.
There is no need to infer their U masks from approximate recognition.
Write B0=mu_*(T^d)=T=[W0-W4], B1=mu_*(A2), B2=mu_*(A3).
By Section2 their three Delta_F symbols are the restricted s0,s1,s2.

##### 4. One new point and an obstruction by relative norm

The sole proposed new point and class are

    x9=(theta+85)/30, y9=(2303theta-595)/1350,
    P9=(x9,y9), D3=[P9-I+].

The finite certificate must verify y9^2=f(x9) in F and nonvanishing
of y9,x9,x9-4 and x9-rho (in their appropriate fields), with exact
inverses. Only after these checks is P9 an actual good point and its
normalized symbol the nonzero element q9=(x9-rho)/x9 of E.
The source supplies the proposal, not a substitute for these identities.

The nontrivial L-automorphism of E sends theta to-theta. Thus the
relative norm is N_E/L(w)=w*bar(w). The proposed finite identity is

    n9=N_E/L(q9)=1-(85/121)rho+(15/121)rho^2.

For any u in L*, its relative norm is u^2. If a class[q] in
E*/E*^2 belongs to the image of L*/L*^2, write q=u v^2 with
u in L*, v in E*. Then

    N_E/L(q)=u^2 N_E/L(v)^2

is square in L. Therefore a nonsquare relative norm separates[q]
from the ENTIRE restricted L-symbol image, not merely from three
chosen representatives. In particular, if N_L/Q(n9) is nonsquare
in Q, then n9 cannot be square in L, since a field norm sends a
square to a square. The finite rational determinant and nonsquare
certificate are essential here; a mere nonzero norm does not suffice.

For the fixed proposal the expected rational squareclass is21. An
exact identity N_L/Q(n9)=21*s^2 with nonzero rational s suffices:
v3(21*s^2) is odd, so this rational number is not a square.
The expected class is not an accepted input; a failed norm test
stops this independence argument. A further crosscheck follows from
the point equation and N_E/F(x9-rho)=h(x9):

    N_L/Q(n9)*N_F/Q(x9)^5*N_F/Q(x9-4)=N_F/Q(y9)^2.

This identity includes every denominator. It is checked separately
from the multiplication determinant used to obtain N_L/Q(n9).

##### 5. All sixteen patterns and full quotient coverage

Assume the exact checks in Sections3--4 pass. The first three classes
B0,B1,B2 are independent by restriction. Section4 separates the
symbol of D3 from the entire image of L-symbols, which contains their
span. Hence B0,B1,B2,D3 are four independent classes modulo2.
Section1 gives the full quotient dimension4, so they form its basis.

Equivalently, for every bit pattern e=(e0,e1,e2,e3) in{0,1}^4,
write s_e=s0^e0 s1^e1 s2^e2 q9^e3. When e3=0 and e!=0,
restriction injectivity says s_e is not a square in E. When e3=1,
its relative norm is

    (s0^e0 s1^e1 s2^e2)^2*n9,

which is not square in L. Thus s_e is not square in E either.
The identity pattern is the only square class. The sixteen exact
products/norms are finite checks of the displayed algebra; completeness
and nonsquareness use the universal restriction/norm arguments above.

Let H=<B0,B1,B2,D3> and G=J(F). The basis assertion means
G=H+2G. Given any R in G, choose h0 in H and R1 in G with
R=h0+2R1. Repeat this equation on R1,R2,... . For EVERY n>=1,

    R=h0+2h1+...+2^(n-1)h_(n-1)+2^n Rn.

The finite sum lies in H because H is a subgroup. This proves
G=H+2^n G for all n>=1, in particular G=H+64G. Both inclusions
are explicit: the reverse follows from H and2^n G being subgroups
of G. This covers every F-rational Jacobian class; no point-generation
or integral-basis hypothesis has been inserted.

##### 6. Conjugation, inherited evidence and scope

The statement permits either root theta. Applying the nontrivial
automorphism of F simultaneously to x9,y9 and mu transports every
point/divisor identity and the entire group equality. Relative norms
to L are unchanged. Conjugating mu changes its action by the
hyperelliptic involution, hence by minus one on the Jacobian; modulo2
the three inherited classes have the same symbols. A consistently
conjugated point packet is a genuine alternate certificate. Changing
only one theta coefficient is not this operation.

Direct previous evidence consists of C85 for L and rho, C181 for the
complete independent U basis, C182 for the actual Q5 embedding, C184
for rank J(F)=3 and the complete twist basis/image, and C185 for its
exact eight masks and representatives. PS and finite generation over F
are applied with their hypotheses independently reviewed in this task.
The old finite tables and claims are reused premises, not newly computed
independent arithmetic. No previous working rank theorem is strengthened
to a higher evidence level by this use.

The claim is the full mod2 basis and coverage at every2^n. It proves
neither an integral basis nor an index bound, and does not supply odd
saturation, mod5/7/2240 coverage, a finite curve-point census, a Fermat
branch exclusion or a Beal verdict. Failure of this fixed point or norm
proposal would invalidate this route, not prove that the underlying
curve or a source's broader theorem is false.

##### 7. Exact output and the completed implication

The new finite packet verifies both transported graph equations and
the exact point equation for P9, together with inverses for all four
specified support factors. In the basis1,theta of F its curve value is

    f(x9)=y9^2=-18527929/182250-(274057/182250)*theta.

The normalized symbol is

    q9=1-(85/242)*rho+(theta/242)*rho,

whose relative norm in the basis1,a,a^2,a^3 is

    n9=(76,0,-85,30)/121.

Its rational multiplication determinant gives

    N_L/Q(n9)=46684701/214358881=21*(1491/14641)^2,
    v3(N_L/Q(n9))=3.

The point-norm crosscheck gives N_F/Q(x9)=121/15,
N_F/Q(x9-4)=7/5 and N_F/Q(y9)=38269/375; both sides of
the identity in Section4 equal1464516361/140625.

All eight accepted masks meet{0,449} only in0. All sixteen symbol
products have the prescribed relative norms; the eight with last bit0
have rational norm squareclass1 and the eight with last bit1 have
class21. These are exact finite results, separately checked with the
independent companion/pair implementation and semantic controls.

Thus every finite gate used in Sections3--5 is met: the old three
symbols stay independent, and q9 lies outside the entire restricted
L-symbol image. The four actual classes T,mu(A2),mu(A3),D3 give
the whole J(F)/2J(F) basis. The induction proves, for EVERY n>=1,

    J(F)=<T,mu(A2),mu(A3),D3>+2^n J(F).

In particular every class modulo64 has a representative
tT+i*mu(A2)+j*mu(A3)+kD3, with t in{0,1} and i,j,k in
{0,...,63}: reduce integer coefficients modulo64, and use2T=0.
Only coverage is asserted; no enumeration of524288 representatives
is claimed as a finite computation. The universal conclusion remains
working E1 with the exact finite algebra separately at E2.

### Source applicability

#### T196 — source applicability over F and pre-execution domain

2026-09-28 UTC. **Final source/applicability GO.** The initial domain
GO was written before target execution. No new
point equation, relative norm, rational norm, mask filter or sixteen-product
calculation was run by this author. The fixed identities in the preflight
remain obligations of the separate exact certificate. The sources below
justify the universal map and the stated interpretation of those checks.

##### 1. Primary source identity and exact locators

**Poonen–Schaefer (PS):** Bjorn Poonen and Edward F. Schaefer,
*Explicit descent for Jacobians of cyclic covers of the projective line*,
author manuscript **10 February 1997**, 40 pages,
[author PDF](https://math.mit.edu/~poonen/papers/descent.pdf).
Its cover identifies the published version in *J. Reine Angew. Math.*
**488 (1997), 141–188**. Locators below are printed manuscript pages,
equal to one-based PDF pages; they are not journal page numbers.

| Locator | Source statement used, paraphrased |
|---|---|
| Proposition 3.2, p.5 | Period one gives Pic^0(C)=J(k). |
| Section 4, pp.6–7 | The covering prime differs from the characteristic; the field contains its roots of unity; the cover is unramified at infinity. |
| Section 5, pp.7–8, diagram (7) | Good-divisor products define the Picard map modulo powers and scalars; every rational divisor can be moved to good support. |
| Proposition 5.1, pp.8–9 | The full infinity fiber is killed; each individual rational infinity is also killed. |
| Theorem 11.3, p.23 | With a degree-one rational class and a factor of degree prime to the covering prime, the induced map on J(k)/phi J(k) is injective. |
| Proposition 12.1, p.23 | Degree-zero images have trivial weighted norm; squarefree branch polynomials give ordinary norm. |
| Lemma 12.9, p.28 | With n irreducible factors, one of degree prime to the covering prime, dim J(k)[phi]=n-2. |

**Dahmen–Siksek (DS):** Sander R. Dahmen and Samir Siksek,
*On the generalized Fermat equation x^5+y^3=z^7*, **July 2024**,
28-page author working paper,
[author PDF](https://few.vu.nl/~sdn249/GFE357.pdf).
The title page labels this version a working paper; no claim is made
about the nonexistence of another publication. Lemma **7.3**, pp.23–24,
gives the point defining D3; the displayed point list on **p.24** gives
the same point as P9. Fresh visual inspection of the typeset p.24 confirms

    P9=((theta+85)/30, (2303theta-595)/1350).

This is a source proposal, not a replacement for the new point-equation
certificate. Its sign must be conjugated consistently when theta changes.
The source's integral bases, torsion order ten, index-at-most-two argument,
halving relation and Lemma 7.4's mod-2240 assertion are not premises.
No source Magma or point-search code is run or treated as a certificate.

**Milne:** J. S. Milne, *Abelian Varieties*, corrected author version
**2 January 2022**, 49 pages,
[author PDF](https://www.jmilne.org/math/xnotes/AVs.pdf), Remark
**20.11**, printed/PDF **p.45**. It states finite generation of A(k)
for every abelian variety over any number field k, thus over Q and F.
This corrected version preserves numbering from Chapter V of
*Arithmetic Geometry* (Springer, 1986), pp.103–150. It is not a claim
that the torsion is rational or that displayed points generate integrally.

All three URLs were freshly checked live on **2026-09-28 UTC**.
PS and Milne returned HTTP 200 with complete bytes. The DS web renderer
returned an internal error, but four direct HTTP 206 ranges reconstructed
the complete PDF. All three byte sequences match the pinned archives
exactly; no duplicate PDF was stored. `live-sources/*retrieval.json`
records precise UTC timestamps, URLs, response headers, lengths and
complete-byte comparisons. There is no unresolved source-version gap.

##### 2. Applicability over F — explicit deductions

Use F=Q(theta), theta^2=d=-35, L=Q(a), a^4-2a^3+3=0,
rho=a^2, and E=L(theta). C85 gives L a Q_5 embedding and gives
Q(rho)=L. If d were a square in L it would be a square in Q_5,
contradicting its odd 5-valuation. Thus E is a field of degree two
over L and degree four over F. Since E=F(rho), the polynomial
h=X^4-4X^3+6X^2+9 remains irreducible over F. This argument does
not require a degree-eight integral basis or class group.

The original curve C/F has equation Y^2=X(X-4)h(X). Accepted
squarefreeness gives six distinct branch points and genus two. Its
infinity chart z=1/X,w=Y/X^3 has w=1 or -1 at z=0 and derivative
2w nonzero. Both infinities are individually F-rational and the cover
is unramified there. This is the original monic curve, not the twist
with nonrational individual infinities over Q.

Take covering prime 2 and k=F. Characteristic zero, the root of unity
-1, the rational degree-one point I_+, and the odd-degree branch factor
X verify every cited hypothesis. On the Jacobian, phi is [2] since
the hyperelliptic involution acts by -1. The PS map therefore has exact
kernel **2J(F) on every J(F)**. There is no restriction to classes
generated by known curve points.

The branch algebra is A=F x F x E, with first factors evaluating at
0 and 4. On the degree-zero norm kernel, normalization by the first
coordinate identifies the target with E*/E*^2:

    [q] <-> [(1,N_(E/F)(q),q)].

Indeed the norm condition uniquely fixes the second normalized
squareclass, and residual squares/scalars change q only by a square.
There is **no extra square-norm restriction on q**. This identification
concerns degree zero, not the full Picard target. Individual infinity
vanishing from PS 5.1 makes the symbol of an ordinary point class
[P-I_+] exactly [(x(P)-rho)/x(P)], after its nonbranch support is checked.

The factor degrees over F are 1,1,4, so PS 12.9 gives dim J(F)[2]=1.
Accepted C184 gives rank J(F)=3. Finite generation from Milne yields
dim J(F)/2J(F)=4. These implications use an accepted rank theorem,
not DS's asserted Mordell–Weil basis.

##### 3. Functoriality and the proposed separating norm

The isomorphism mu:C^d_F->C_F sends (x,y) to (x,y/theta).
It preserves x and the branch algebra. For every good divisor, PS's
geometric product of x(P)-T is identical under mu; this includes all
multiplicities. Closed-point norms commute with extension of the base
field, including splitting of closed points. Moving support then gives
compatibility on every degree-zero class. First-coordinate normalization
also commutes with extension. This is a direct deduction from the
definition, not an unsupported identification of abstract target groups.

For q in L*, comparison of the theta coefficient in (u+v theta)^2
gives 2uv=0. Thus the kernel of restriction L*/L*^2 -> E*/E*^2 is
exactly {1,[d]}. The exact identity assigning [d] mask 449 and its
nonmembership in the accepted eight-class Gtw are finite obligations.
Once checked, restriction is injective on that entire old image, so
T,mu(A2),mu(A3) remain independent over F.

For every q in L*, N_(E/L)(q)=q^2. Consequently any E-squareclass
coming from L has square relative norm in L. For the proposed q9,
a nonsquare rational N_(L/Q)(N_(E/L)(q9)) therefore excludes its
class from the entire L-image: the norm of an L-square is rational
square. This is a sufficient obstruction, not an equivalence asserting
that square rational norm implies square in L. The exact point equation,
q9, proposed n9, its rational norm and all denominators remain unchecked
by this source audit and must be certified independently.

Four independent symbols then fill the known four-dimensional quotient.
For any abelian group G and subgroup H, G=H+2G implies G=H+2^nG
for every integer n>=1: substitute the equality repeatedly and absorb
integer multiples of H. In particular it gives coverage modulo 64.
It gives no numerical integral-index bound and no coverage at 5 or 7.
Neither an integral basis nor the source's halving relation is required.

**Pre-execution verdict: GO.** The source hypotheses and universal
interpretation are complete. No GRH, positivity or primitivity hypothesis
enters this fixed-Jacobian statement. New target arithmetic, canonical
process verification and controller acceptance are separate obligations.
Final source-manifest and root-file bindings are recorded below.

##### 4. Retained source bindings

Fresh retrievals began at **00:52:45 UTC, 2026-09-28**. The source
manifest `live-sources/manifest.json`, SHA-256
`2f26656c0b807d4c2f8a70e45509cf4920044ac08e5affd5dbf61f98ec2868ac`,
binds three new retrieval records and six explicitly reused files:

| Reused file | SHA-256 |
|---|---|
| `artifacts/m2/t137-third-sextic-nontorsion-v1/scout-sources/poonen-schaefer-descent-1997.pdf` | `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454` |
| `artifacts/m2/t137-third-sextic-nontorsion-v1/scout-sources/poonen-schaefer-descent-1997.txt` | `4f4b474bb126bd1b74c8acfc5608de671af3868dee8846e1fbee41e810ce9cd3` |
| `artifacts/m2/t103-putz-357-source-v1/GFE357.pdf` | `8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6` |
| `artifacts/m2/t103-putz-357-source-v1/GFE357.txt` | `117c35c170cdd473e235079ecf6f9cfc73fbb098acb45f0916de155035700f20` |
| `artifacts/m2/t195-quartic-twist-descent-v1/live-sources/GFE357-page24.jpg` | `88db1367a468e6105cdcb69ae489bc6547c380f4a7f6d290a7be11ffef60cdde` |
| `artifacts/m2/t161-first-sextic-dyadic-image-v1/sources/milne-abelian-varieties-2022.pdf` | `bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c` |

The PDF, extracted text and inspection image of one work are one source,
not independent evidence. HTTP last-modified dates identify hosting
metadata; the manuscript dates above identify the cited versions. The
source audit uses no unavailable private code or data.

##### 5. Final statement and proof binding

Read all seven sections of the final root proof and both exact statements
on **2026-09-28 at 01:08 UTC**, and then read the final introductory
wording update. The numerical section records an actual ordinary P9,
its invertible support factors and a rational norm 21*(1491/14641)^2
with odd 3-valuation. It also records all eight old-mask decisions and
all sixteen product identities. These are separate finite-certificate
assertions; this author did not rerun their arithmetic. They supply
precisely the finite hypotheses of the source-backed argument: restriction
preserves the old three classes, and the relative norm places the fourth
outside the entire restricted L-image. The resulting four classes fill
the entire known four-dimensional J(F)/2J(F).

The stated coverage for every positive integer power of two, including
the explicit modulo-64 coefficient ranges, follows from the subgroup
induction and 2T=0. It is a universal deduction, not a claimed enumeration
of all coefficient combinations. No source integral basis, index bound,
odd saturation, torsion order ten or source mod-2240 result enters this
deduction. There is no remaining source interpretation or applicability
gap. The source verdict does not certify a canonical process exit or
perform controller acceptance.

| Final root file, relative to this package | SHA-256 |
|---|---|
| `proof.md` | `bc073f199a9ff8ee559a8d70000ef973551b2b4fa2b9dc8cce69f4f2af61dbca` |
| `statement.txt` | `39893a2e093d2efab9772f26814a62a947689477073d2849ca66dc8f4a109093` |
| `finite-statement.txt` | `13dbba283e9d4b82a3e73c034bb1c1e36091a4f9570260c4b68d59e52d80437d` |
| `input-pins.json` | `08203743bf7f81cfc90427a7d1f89188598b24f7651e49640a35317d8386b947` |

All **49 input file pins** were rechecked against their bytes. The five
accepted claim snapshots are C85, C181, C182, C184 and C185, with the
scopes identified in the proof; their historical finite evidence is
explicitly reused. All **three retained and six reused core source files**
match the unchanged Section 4 manifest.

The separate unexecuted `next-step-draft.md`, SHA-256
`be1c9b7ac451c7f7c5ed75e82684dd16b1d11026e96f3443743b5e68bd005a8a`,
proposes a fixed rational/twist torsion benchmark. Its additional Milne
Jacobian reference and `live-sources/scout-jacobian-retrieval.json` are
explicitly E0-only and are not core T196 proof sources. Its polynomial,
point counts, torsion conclusions and later odd-coverage obligations have
not been executed or promoted by this audit.

<a id="s197"></a>

## 197. Quartic torsion

Statements and finite conclusions

**C189.** In Z[X], with ascending coefficient vectors, set

    f=X(X-4)(X^4-4X^3+6X^2+9)=(0,-36,9,-24,22,-8,1),
    r=X^3-4X^2+3X=(0,3,-4,1).

Then f-r^2=-36X=(0,-36). Fix exactly the seven primes
P=(11,13,17,19,23,29,31) and the two coefficients c=1,-35.
For every pair(p,c), the supplied exact Fp[X] Bezout identity
A*(c f)+B*(c f)'=1 holds, with c nonzero modp and p odd.
There are fourteen such identities.

For these primes in order, the least nonsquares nu>=2 are
(2,2,3,2,5,2,3). Each satisfies nu^((p-1)/2)=-1 modp, and
Fp[t]/(t^2-nu) is the fixed quadratic field model. Field elements
are encoded a+p*b for a+b*t, with0<=a,b<p; degree1 uses b=0.

For EVERY p,c and degree m=1,2, ALL p^m abscissae have their exact
f(x),c f(x) and ordinate multiplicity#{y:y^2=c f(x)} in{0,1,2}
recorded and independently checked. There are28 full count records and
6828 abscissa rows. The number of solutions at infinity is exactly
#{w:w^2=c}. It is2 for the original curve over every field; for the
twist it is0 over F19,F23,F31 and2 over F11,F13,F17,F29, and
it is2 over every quadratic extension. Adding affine and infinity
counts gives the following exact proper curve counts and integer formula
values M=(N1^2+N2)/2-p:

    p    N1(c=1) N1(c=-35) N2(both) M(c=1) M(c=-35)
    11      14       14       126      150      150
    13      22       22       182      320      320
    17      15       15       289      240      240
    19      18       22       414      350      430
    23      28       20       542      640      448
    29      34       34       882      990      990
    31      40       24      1042     1290      778

All fourteen M are positive integers, with complete factorizations:

    c=1:  2*3*5^2, 2^6*5, 2^4*3*5, 2*5^2*7,
          2^7*5, 2*3^2*5*11, 2*3*5*43;
    c=-35:2*3*5^2, 2^6*5, 2^4*3*5, 2*5*43,
          2^6*7, 2*3^2*5*11, 2*389.

The complete odd prime unions are(3,5,7,11,43) and
(3,5,7,11,43,389), respectively. For EACH prime ell in each union,
the packet records v_ell(M(p)) at EVERY p!=ell and their minimum.
All11 decisions (75 eligible valuation entries, two excluded entries
at ell=p=11) are checked. The respective minima are(0,1,0,0,0)
and(0,0,0,0,0,0); the products of ell raised to these minima are
exactly5 and1. No p=ell entry is used in either product.

Independent controls include unrelated full direct(x,y) counts with
nonsquare leading coefficient, rational branch points, rejection of a
repeated-root model and of a zero leading coefficient, and a synthetic
case where mandatory residue-characteristic exclusion gives3 while the
unjustified all-prime minimum gives1. Reversing all28 complete abscissa
enumerations preserves the certificate and its results.

This E2 statement is ONLY the fixed exact polynomial data, good-reduction
identities, complete proper point counts, integer formula values,
factorizations and minimum products. Interpretation as Jacobian orders,
smooth relative Jacobians, torsion reduction, divisor orders, complete
torsion groups over Q or F and Galois transfer belong to the separately
reviewed universal E1 argument. No Jacobian additions, integral basis,
odd saturation/coverage, point census over Q/F or Fermat exclusion is
asserted by this finite statement.

**C190.** Let f=X(X-4)(X^4-4X^3+6X^2+9), d=-35, and let C/Q and C^d/Q
be the smooth projective genus2 curves Y^2=f(X) and Y^2=d f(X).
Put J=Jac(C), J^d=Jac(C^d), F=Q(theta), theta EITHER root of
T^2+35, and mu:C^d_F->C_F, (x,y)->(x,y/theta).
On C let I+,I- be the rational infinities with Y/X^3=+1,-1.
On each curve write W0=(0,0),W4=(4,0). Define actual classes

    T=[W0-W4] in J(Q), T^d=[W0-W4] in J^d(Q),
    R=[I- - I+] in J(Q), K=[W4-I+] in J(Q).

Then the ENTIRE torsion subgroups are

    J(Q)_tors=<T,R> isomorphic to Z/2 x Z/5,
    J^d(Q)_tors=<T^d> isomorphic to Z/2,
    J(F)_tors=<T,R> isomorphic to Z/2 x Z/5.

T and T^d have exact order2, R has exact order5, and

    [W0-I+]=3R, K=T+3R, 2K=R, 5K=T.

In particular K has exact order10 and generates both J(Q)_tors and
J(F)_tors. These statements quantify over EVERY torsion class of the
indicated groups, not just over a subgroup of known point differences.

More precisely, r=X^3-4X^2+3X satisfies f-r^2=-36X. On C,

    div(Y-r)=W0+2I+-3I-,
    div((Y-r)^2/X)=5(I+-I-).

Nonzero R follows from genus2, excluding a degree-one map to P1.
The accepted unique nonzero order2 class has a nonzero image modulo2
in each of J(Q),J^d(Q),J(F), so none has any higher2-primary torsion.

Write J_1=J and J_-35=J^d. For EVERY p in
P={11,13,17,19,23,29,31} and c in{1,-35}, gluing the affine
double-cover chart Y^2=c f(X) to its reciprocal infinity chart gives
a smooth proper genus2 model over Zp. Its relative Jacobian has
special fiber exactly Jac(C_c/Fp). If N1,N2 are the COMPLETE proper
curve counts over Fp,Fp^2, including1+chi(c) points at infinity,

    M_c(p)=#Jac(C_c/Fp)(Fp)=(N1^2+N2)/2-p.

For EVERY odd prime ell, prime-to-p reduction gives

    v_ell(#J_c(Q)_tors) <= min_{p in P,p!=ell} v_ell(M_c(p)).

All primes outside the complete factor union have zero bound. The exact
odd bounds from these fixed reductions are5 for c=1 and1 for c=-35.
Together with the displayed order5 witness these give the full rational
torsion groups. On the odd torsion of J(F), the complementary Galois
projectors(1+sigma)/2,(1-sigma)/2 identify the two summands with the
odd torsion of J(Q) and mu(J^d(Q)), respectively. This gives all odd
F-torsion; its2-primary subgroup is already<T> by the mod2 argument.

This unconditional universal result is working E1 with a separate finite
E2 certificate for the polynomial, good-reduction witnesses and full
counts/orders/minimum decisions. It does not assert an integral
Mordell--Weil basis, a numerical index bound, saturation, coverage
modulo5/7/2240, a complete C(F) point list, a Fermat-branch exclusion
or a Beal verdict. K is not silently identified with source D0 notation,
and no source torsion order, basis, index or halving relation is a premise.

### Proof

#### T197 — complete rational, twist and quadratic-field torsion

Universal working E1 argument. Sections1--6 give the deductions and
their exact finite obligations; Section7 records the checked output
that discharges them. Canonical execution is bound in verification.md.
Source integral bases, torsion assertions, index bounds and halving
relations are not premises.

##### 1. Fixed groups and the accepted2-primary information

Let f=X(X-4)(X^4-4X^3+6X^2+9), d=-35, C:Y^2=f(X),
C^d:Y^2=d f(X), J=Jac(C), J^d=Jac(C^d), F=Q(theta),theta^2=d.
Use the smooth projective genus2 curves. Their actual rational branch
points are W0=(0,0),W4=(4,0). The original curve has rational
infinities I+,I- labelled by Y/X^3=+1,-1. Write

    T=[W0-W4] in J(Q), T^d=[W0-W4] in J^d(Q),
    R=[I- - I+] in J(Q), mu(x,y)=(x,y/theta).

Finite generation over Q and F makes each torsion subgroup finite.
C182 gives rank J(Q)=1 and its full mod2 basis D1,T. C184 gives
rank J^d(Q)=2 and its full mod2 basis T^d,A2,A3. Consequently each
of these rational groups has one-dimensional2-torsion: for a finitely
generated abelian group, dim G/2G=rank(G)+dim G[2]. C186 gives
dim J(F)[2]=1 and includes T in its full mod2 basis. T,T^d have
exact order2, and their images modulo2 are nonzero in all three groups.

For any one of these groups, an order4 point would double to its unique
nonzero order2 point, contradicting that point's nonzero mod2 image.
Every point of order2^m for m>2 would yield an order4 point by
multiplication. Thus the ENTIRE2-primary torsion subgroup is exactly
<T> or<T^d>, of order2. This is not inferred merely from the order
of a displayed point. It uses uniqueness and its nonzero quotient image.

##### 2. Exact order five from an infinity-difference divisor

Set r=X^3-4X^2+3X. The new finite certificate must verify

    f-r^2=-36X.

Conditional on that identity, put g=Y-r, so g(Y+r)=-36X.
The functions X,Y and r have no finite poles. At W0 the branch is
simple, X has order2 and Y order1. Since r is divisible by X,
g has order1. Any finite zero of g has X=0 by the product identity;
the only such point is W0. At I-, the leading terms of Y and r
are respectively-X^3 and X^3, so g has pole order3. At I+,
Y+r has pole order3 with nonzero leading coefficient2, while X has
pole order1. Thus g has order2 there. These are every zero and pole:

    div(g)=W0+2I+ -3I-.

The X-map has div(X)=2W0-I+-I-. Therefore

    div(g^2/X)=5I+ -5I-,

which gives5R=0. If R were zero, a function with divisor I--I+
would have a single simple pole and define a degree-one map C->P1.
A degree-one map between smooth projective curves is birational, forcing
genus0, contrary to genus2. Thus R is nonzero and has exact order5.

The same principal divisor gives[W0-I+]=3R. For the explicitly
defined K=[W4-I+], this yields K=3R-T=3R+T, since2T=0.
Hence2K=R and5K=T, so K has exact order10. T and R generate
a direct product C2 x C5 because their orders are coprime. The
coordinates and baseline of K are explicit; no identification with a
source's even-degree Mumford notation is assumed.

##### 3. Good integral models and the actual reduction target

Fix P={11,13,17,19,23,29,31}. For each p and c in{1,d}, the
finite certificate verifies p prime and odd, c a p-adic unit, and
polynomials A,B in Fp[X] with A*(c f)+B*(c f)'=1. Thus the
degree6 branch polynomial is squarefree modulo p, of unit leading
coefficient. This is stronger than an unverified good-prime label.

Over Zp glue the affine double-cover chart Y^2=c f(X) to the
reciprocal chart t=1/X,w=Y/X^3, whose equation is

    w^2=c*t^6*f(1/t).

Each algebra is monic of degree2 in its ordinate and finite free over
its affine line. They glue to a finite flat degree2 cover of P1_Zp,
which is projective and flat over Zp. On the finite special fiber,
the Bezout identity excludes simultaneous vanishing of the two partial
derivatives. At infinity, t=0 gives w^2=c with2w invertible at every
geometric point. The generic fiber is the accepted smooth curve, and
the same criterion shows smoothness of the total family. Both fibers
are geometrically integral genus2 curves: a squarefree degree6 polynomial
has six simple geometric branch points and cannot be a rational square.
The rational section W0 is present over Zp.

Milne, Jacobian Varieties, Theorem8.1 and its following base-change
discussion give the relative Jacobian as an abelian scheme over Zp,
with generic fiber J or J^d and special fiber exactly Jac(C_Fp)
or Jac(C^d_Fp). Thus the finite group counted below is the actual
reduction target, not an unrelated group with the same equation. The
source-applicability memo must verify these family hypotheses and precise
locators; the existence of a smooth equation alone is not a substitute
for the relative-Jacobian identification.

##### 4. Proper curve counts determine the finite Jacobian orders

Let k=Fp and let C_c/k be either of those smooth genus2 special
fibers. For m=1,2, its affine point count over k_m is the sum over
EVERY x in k_m of the number of y with y^2=c f(x). In an odd
field this number is0,1 or2. The infinity chart contributes the number
of roots of w^2=c, namely1+chi_km(c). In particular the twist need
not have two k-infinities. These contributions define N1,N2 exactly.

A rational effective divisor of degree2 is either an unordered pair
of rational points, allowing repetition, or one closed point of degree2.
There are N1(N1+1)/2 divisors of the first kind and(N2-N1)/2
of the second. Hence Sym^2(C_c)(k) has(N1^2+N2)/2 elements.

The point W0 supplies degree1 and identifies Pic^2(k) with J_c(k).
It also removes the rational Picard obstruction: every rational Picard
point corresponds to an actual line bundle/divisor over k. For a degree2
line bundle L on a genus2 curve, Riemann--Roch gives

    h^0(L)=1+h^0(omega tensor L^-1).

The second bundle has degree0. It has a nonzero section precisely when
it is trivial, in which case h^0=1; otherwise h^0=0. Thus every
degree2 class has an effective divisor, the canonical class has a
two-dimensional section space, and every other class has dimension1.
The effective divisors in each class are the k-lines in this space.
Therefore the canonical fiber has p+1 points and every other fiber1.
Subtracting the sole excess p gives

    M_c(p)=#J_c(Fp)=(N1^2+N2)/2-p.

The finite certificate computes this integer from the full proper counts
and gives its complete prime factorization. The identification of that
integer with the finite Jacobian order is the universal argument here;
it is not supplied by a black-box Jacobian-order command.

##### 5. Prime-to-p torsion and every odd prime

Let A/Q be J or J^d and use its abelian scheme at a selected good p.
Properness extends every Qp-point to a Zp-section. An n-torsion point
extends into A[n], since its n-multiple and the zero section agree on
the generic point and A is separated. For n coprime to p,
the multiplication kernel A[n] is finite etale over Zp. The equality
locus of two sections of this finite etale scheme is open (unramified
diagonal) and closed (separated diagonal). Since Spec Zp is connected,
sections with equal reductions coincide. Reduction is therefore injective
on the n-torsion, and on the whole prime-to-p torsion subgroup.

For every odd prime ell, apply this with n a sufficiently large power
of ell and with each selected p!=ell. Lagrange's theorem gives

    v_ell(#A(Q)_tors) <= min_{p in P,p!=ell} v_ell(M_c(p)).

There is NO assertion of injectivity on p-primary torsion. P contains
seven distinct primes, so at least six usable primes remain for any
ell. All primes that can survive occur in the union of the complete
factorizations of the M_c(p). For an ell outside that union, a usable
M_c(p) has valuation0 and the displayed bound rules it out. Thus the
finite list of minimum decisions for the odd factor union yields a
complete odd-order bound, not merely a bound for tested torsion points.

Write B_odd and B^d_odd for the exact products of these minima. Their
proposed values5 and1 must be certified; they are not source inputs.
If B_odd=5 and B^d_odd=1, Section2 supplies the matching order5
subgroup on J(Q), and the twist has trivial odd torsion. With Section1,
this proves J(Q)_tors=<T,R>~C2 x C5 and J^d(Q)_tors=<T^d>~C2.
If the fixed bounds are larger, these exact conclusions are not licensed
by this route and the attempt must retain the actual partial upper bound.

##### 6. Entire torsion over F and scope

Let sigma be the nontrivial automorphism of F/Q. C184 identifies the
invariant subgroup of J(F) with J(Q) and the anti-invariant subgroup
with mu(J^d(Q)); this statement applies to all points, including torsion.
On the finite odd-order torsion subgroup, multiplication by2 is bijective,
and(1+sigma)/2,(1-sigma)/2 are complementary idempotents. Their images
are precisely the odd torsion of the invariant and anti-invariant groups.
With the rational conclusions in Section5 they are<R> and0. Hence
the ENTIRE odd torsion of J(F) is<R>. Section1 already proves its
entire2-primary torsion is<T>. Thus J(F)_tors=<T,R>~C2 x C5.

No finite-field count over F or search for F-rational torsion points is
needed for this corollary. The Galois splitting uses invertibility of2
ONLY on odd torsion, not on the integral Mordell--Weil group. Either
choice of theta gives the same conclusion; changing mu to its negative
does not change the anti-invariant subgroup.

Direct previous premises are C182,C184,C186, with their exact accepted
rank/mod2 and Galois-identification scopes. New point counts and the
polynomial identity form a separate finite E2 statement. Primary-source
theorems, divisor valuations, the Picard/Riemann--Roch bridge, torsion
specialization and the Galois argument remain universal working E1.
No earlier universal claim is promoted by reuse.

The result does not establish integral generators, saturation, a numerical
index bound, coverage modulo5/7/2240, all C(F) points, a Fermat-branch
exclusion or a Beal verdict. The finite group orders may support a later
bounded nondivisibility test, but no such test is executed in this task.

##### 7. Exact finite output and the completed torsion conclusion

The new packet independently verifies the integer coefficient vectors

    f=(0,-36,9,-24,22,-8,1), r=(0,3,-4,1), f-r^2=(0,-36).

It verifies all fourteen reduction Bezout identities. Over the seven
prime fields, the quadratic extensions use respective nonsquares
2,2,3,2,5,2,3. All28 proper count records include all6828 abscissae,
their exact polynomial values and numbers of ordinates. The outputs are:

| p | N1 original | N1 twist | N2 both | M original | M twist |
|---|---|---|---|---|---|
|11|14|14|126|150|150|
|13|22|22|182|320|320|
|17|15|15|289|240|240|
|19|18|22|414|350|430|
|23|28|20|542|640|448|
|29|34|34|882|990|990|
|31|40|24|1042|1290|778|

The original infinity counts are2 over both fields at every prime.
The twist has0 prime-field infinities at19,23,31 and2 at the other
four primes; it has2 over every quadratic extension. No infinity is
inserted merely because the degree is even.

The original odd factor union is{3,5,7,11,43}; its respective minimum
valuations, with p=ell excluded, are0,1,0,0,0. The twist odd union
is{3,5,7,11,43,389}, and every minimum is0. All11 decisions are
checked, including the two exclusions at ell=11. Thus the actual
complete odd bounds are B_odd=5 and B^d_odd=1.

Every finite gate in Sections2--5 is now met. The explicit R has
exact order5 and the original curve has no further odd torsion; the
twist has none. Each2-primary group is the accepted unique order2
subgroup with no higher2-power torsion. Therefore

    J(Q)_tors=<T,R>~C2 x C5,
    J^d(Q)_tors=<T^d>~C2,
    J(F)_tors=<T,R>~C2 x C5.

The last equality uses the full odd Galois splitting of Section6.
The explicitly based K=T+3R has order10, with2K=R,5K=T. These
are universal statements about all torsion points; the separate E2
claim concerns only the fixed exact polynomial/count/minimum data.

### Source applicability

#### T197 — primary sources and torsion-domain applicability

2026-09-28 UTC. **Pre-execution source/domain GO.** No new polynomial
identity, finite-field count, Jacobian order or torsion-bound calculation
was executed by this author. The seven-prime domain is fixed. The
polynomial, smooth-reduction certificates and complete counts remain
separate exact obligations; the deductions below explain their scope.

##### 1. Primary sources, versions and locators

**PS:** Bjorn Poonen and Edward F. Schaefer, *Explicit descent for
Jacobians of cyclic covers of the projective line*, **10 February 1997**
author manuscript, 40 pages,
[author PDF](https://math.mit.edu/~poonen/papers/descent.pdf).
The cover identifies publication in *J. Reine Angew. Math.* **488
(1997), 141–188**. The **remark following Proposition 12.4, p.25**
gives Jacobian good reduction when the branch polynomial is integral,
its leading coefficient is a unit, and the residue characteristic
divides neither the covering prime nor its discriminant. Printed
manuscript pages, not journal pagination, are used here.

**Milne AV:** J. S. Milne, *Abelian Varieties*, corrected author version
**2 January 2022**, 49 pages,
[author PDF](https://www.jmilne.org/math/xnotes/AVs.pdf).
**Proposition 20.7, p.44:** on an abelian scheme, multiplication by
nonzero n is finite flat; its kernel is finite etale when n is invertible
on the base. **Remark 20.11, p.45:** rational points of an abelian
variety over any number field form a finitely generated group. This
applies over Q and F. The corrected version keeps the numbering of
Chapter V of *Arithmetic Geometry* (Springer, 1986), pp.103–150.

**Milne JV:** J. S. Milne, *Jacobian Varieties*, corrected author version
**12 June 2021**, 50 pages,
[author PDF](https://www.jmilne.org/math/xnotes/JVs.pdf).
**Theorem 1.1, p.2**, identifies the Picard functor with the Jacobian
when the curve has a section. **Section 5 and Remark 5.6(c), p.19**,
identify an Abel-map fiber with the projective space of sections of
its divisor class. **Theorem 8.1, pp.27–28**, constructs the relative
Jacobian for a projective flat family of integral curves; the following
paragraph on **p.28** explicitly states compatibility with base change
and that a smooth family has an abelian scheme as its Jacobian. In
particular the special fiber is the Jacobian of the actual special curve.
This last compatibility is needed when identifying the reduction target
with the Jacobian whose order is computed below. The version preserves
numbering from Chapter VII of *Arithmetic Geometry* (Springer, 1986),
pp.167–212.

**Riemann–Roch and duality:** The Stacks Project,
[Lemma 53.5.2, tag 0BS6](https://stacks.math.columbia.edu/tag/0BS6),
applies to a proper Gorenstein scheme of pure dimension one over any
field. It gives the Euler-characteristic formula, the degree of the
invertible dualizing sheaf, and the duality of the relevant cohomology
dimensions. It does not require an algebraically closed field. A smooth
proper geometrically integral curve satisfies its hypotheses. This is
a rolling primary reference; the retrieved HTML pins its current bytes.

All three author PDFs were freshly opened and their complete bytes
retrieved at **01:25:27 UTC, 2026-09-28**, each with HTTP 200.
They match the existing archives exactly, so no PDF was duplicated.
The Stacks page was freshly opened and retrieved at **01:25:49 UTC**.
Precise timestamps, headers, sizes and digests are retained in
`live-sources/`. Hosting last-modified values are not manuscript dates.

##### 2. Smooth proper models and the correct reduction target

The following are explicit applicability deductions. Let A=Z_p for one
of the seven selected odd primes, c=1 or -35, and assume the finite
certificate verifies c is a unit and gcd(c f,(c f)')=1 modulo p.
Glue the charts

    A[X,Y]/(Y^2-c f(X)),
    A[t,w]/(w^2-c t^6 f(1/t))

by t=1/X and w=Y/X^3. Each chart is monic quadratic over its
chart of P^1_A, so the resulting map to P^1_A is finite locally
free of degree two. In particular the curve is projective and flat
over A. At an affine special point either 2Y is nonzero or the
squarefreeness certificate makes c f' nonzero. At infinity w^2=c,
so 2w is a unit. The same generic-fiber smoothness follows from the
accepted characteristic-zero squarefreeness. Thus the family is smooth.
Over an algebraic closure each fiber is integral: the degree-six
squarefree polynomial has simple zeros and hence is not a square in
the rational function field. Riemann–Hurwitz gives genus two.

This verifies every model hypothesis of Milne JV 8.1, including
projectivity, flatness and integral fibers. W0=(0,0) is a section,
also for the twist. Its relative Jacobian is an abelian scheme, and
base change identifies the special fiber with Jac(C_c/F_p). Therefore
the finite Jacobian order below is the order of the actual reduction
target, not merely an unrelated isomorphic abstract group. The PS
remark supplies the same good-reduction conclusion directly once
the integral/unit/discriminant conditions are verified.

The infinity contribution over an odd finite field k is the number
of roots of w^2=c, namely 1+chi_k(c). It is not always two for
the twist over F_p. Over F_(p^2), a nonzero element of F_p is
a square, so both infinities are rational there.

##### 3. Exact point counts determine the finite Jacobian order

Let k=F_p and write N1=#C_c(k), N2=#C_c(F_(p^2)), counting
the complete smooth projective curve. The rational effective degree-two
divisors comprise N1(N1+1)/2 unordered rational pairs with repetition
and (N2-N1)/2 degree-two closed points. Their total is
(N1^2+N2)/2. Frobenius-stable pairs are counted, not just pairs
of individually rational points.

There is no Picard rationality obstruction. The k-point W0 and
Milne JV 1.1 identify actual degree-zero line bundles with J_c(k).
Tensoring with O(2W0) identifies those with all degree-two line
bundles over k. For each such line bundle L, Riemann–Roch and
duality over k give

    h^0(L)=1+h^0(omega tensor L^(-1)).

Here omega has degree two and h^0(omega)=2. A degree-zero line
bundle has a nonzero section only when it is trivial: the section's
effective zero divisor has degree zero and is empty. Thus h^0(L)=2
only for L=omega, and h^0(L)=1 otherwise. Every L has a nonzero
k-rational section. Its effective divisors are its nonzero sections
modulo k*, so the canonical class contributes p+1 and every other
class contributes one. This is also the fiber statement of JV 5.6(c).
It follows, by subtracting the canonical fiber's excess p, that

    #J_c(F_p)=(N1^2+N2)/2-p.

This formula is an explicit deduction from complete curve counts and
the cited geometric theorems; it is not inferred from a black-box
Jacobian-order routine. All arithmetic values remain finite obligations.

##### 4. Prime-to-p torsion injection and complete upper bounds

Let n be any positive integer coprime to p. Properness extends a
Q_p-rational point of J_c to an A-section, and an n-torsion section
lies in the finite etale A-scheme J_c[n] by AV 20.7. If two such
sections have the same special point, their equality locus is open
(the diagonal of an etale scheme is open) and closed (it is separated).
Since Spec(A) is connected, that locus is the whole base. Hence
reduction is injective on J_c(Q_p)[n], and thus on rational n-torsion.
This is an elementary deduction from the quoted finite-etale theorem;
no injectivity on residue-characteristic torsion is asserted.

Finite generation makes each torsion group finite. For every odd
prime ell its full ell-primary subgroup therefore satisfies

    v_ell(#J_c(Q)_tors)
       <= min_{p in {11,13,17,19,23,29,31}, p!=ell}
                  v_ell(#J_c(F_p)).

The exclusion p=ell is essential. Complete factorizations of all
finite orders identify every potentially surviving odd prime. A prime
outside their union has zero bound, since at least one, in fact
several, allowed reduction primes differ from it. Thus the rule is a
bound for all odd torsion, not only for a sampled list of possible
torsion primes. The desired bounds 5 and 1 remain targets. A larger
bound from the fixed list would leave this contract incomplete.

##### 5. Divisor witness, two-primary torsion and transfer to F

The proposed identity f-r^2=-36X, r=X^3-4X^2+3X, is an exact
finite gate, not a source assumption. Conditional on that identity,
g=Y-r satisfies g(Y+r)=-36X. At W0 its order is one, because
Y is a parameter and X has order two. There is no other finite
zero. At I_- it has order -3. At I_+, Y+r has order -3, so
the product identity gives order 2 for g. Therefore

    div(g)=W0+2I_+-3I_-,
    div(g^2/X)=5(I_+-I_-).

This proves 5R=0 for R=[I_--I_+]. If R were zero, a function
with that divisor would give a degree-one map to P^1, contradicting
genus two. Hence R has exact order five. The same divisor gives
[W0-I_+]=3R and K=[W4-I_+]=T+3R, so 2K=R and 5K=T.
These are specified divisor classes; no source Mumford convention
or source halving relation is being imported.

Accepted C182, C184 and C186 give, for each group in the contract,
a unique nonzero order-two class whose image modulo two is nonzero.
An order-four point would double to that class and make its image
zero. Every higher 2-power point supplies an order-four point. Thus
the entire 2-primary subgroup has order two. This uses the full
accepted quotient statements, not only independence of a few points.

For F=Q(sqrt(-35)), its finite odd torsion group admits division by
two. The operators (1+sigma)/2 and (1-sigma)/2 split it as invariant
and anti-invariant torsion. Accepted C184 identifies the corresponding
full subgroups with J(Q) and mu(J^d(Q)); these identifications preserve
orders. Therefore the complete rational and twist odd-torsion results,
if their finite upper bounds pass, determine all odd torsion over F.
No degree-two-field torsion search or integral-index premise is used.

##### 6. Scope and preliminary verdict

**GO for the fixed T197 contract.** Every source hypothesis and the
finite-to-universal interpretation has been checked. There is no GRH,
positivity or primitivity assumption in this fixed-curve statement.
The exact identity and all fourteen good-reduction and order certificates
remain necessary; an upper bound alone does not prove the desired equality.
No target count or source rank/torsion assertion was used in this audit.

Dahmen–Siksek, *On the generalized Fermat equation x^5+y^3=z^7*,
July 2024 author working paper,
[author PDF](https://few.vu.nl/~sdn249/GFE357.pdf), Lemma 7.3,
pp.23–24, asserts torsion and bases. It is motivation only. No integral
basis, index, halving relation, mod-2240 coverage, complete point list
or source software output enters this proof. The exact target arithmetic
and final controller acceptance belong to separate checks. The initial
applicability audit above precedes target execution; final frozen-file
bindings and the completed-scope verdict are recorded in Section 8.

##### 7. Source byte bindings

`live-sources/manifest.json`, SHA-256
`0b9c1c40668f2faa78ba5b67acf25aa3f1955ee8a9c8b1aeae083220473e3cf1`,
binds **five retained files and seven reused files**. The retained files
are the three PDF retrieval records and the Stacks HTML/retrieval pair.
The principal source bindings are:

| Source bytes | SHA-256 |
|---|---|
| PS author PDF, reused T137 archive | `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454` |
| Milne AV corrected author PDF, reused T161 archive | `bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c` |
| Milne JV corrected author PDF, reused T137 archive | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| Stacks 0BS6 HTML, freshly retained | `d0448d68e8ea3fc82a219cafabe26de3c9596fe71ad75da3b4ae048e8586c05d` |
| DS working paper, reused T103 archive, motivation only | `8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6` |

The manifest records full paths, lengths and digests, including the
PS/JV text renditions. It also explicitly reuses the T196 full-range
DS comparison record from 00:52:45 UTC on the same date; no fresh DS
download in T197 is claimed. That motivation-only source is not needed
for a mathematical implication. A PDF and its text rendition are one
source, not independent evidence. No external source code or unpublished
data is required or executed by this audit.

##### 8. Final frozen-file applicability and bindings

**Final source/application GO for C190 and the separate finite C189
scope.** I read all seven sections of the final root proof and both
exact statements. The corrected universal statement properly says that
gluing the two charts gives one smooth proper model; neither affine
chart is called proper. This binds the corrected C190 text, not the
withdrawn preliminary C188 wording.

The final proof records all 28 complete proper counts, fourteen
good-reduction/order records and the full odd-prime minima. Their
reported bounds 5 and 1 discharge the previously prospective gates
in Sections 2–5. Together with the explicit order-five divisor and
accepted full mod-two information, the reviewed source deductions give
the entire rational and twist torsion, and the odd Galois projectors
give the entire torsion over F. The source scope covers all classes,
not only those displayed by the computation. No GRH or source software
result enters this inference.

All paths in the following table are relative to
`artifacts/m2/t197-quartic-torsion-v1/`:

| Final root artifact | SHA-256 |
|---|---|
| `proof.md` | `21bfbc6e029d888f2c6fb8bbca047ffc23ea4a51416c54eea539d6923df23912` |
| `statement.txt` — corrected C190 scope | `65f2685e1de7a70a912b3bfeae10a1c4ee0ec92d814f917c12724de0d865c2ee` |
| `finite-statement.txt` — C189 scope | `276ba76b17b4c4f3014c84aae2adf8d07e587571cea78f7079dd7a779d2f1c5e` |
| `input-pins.json` | `3c0e1446c86b349068e0965d1d1187471b720142c658bc78d97c140c58f7323f` |

I verified all **34 file digests** in the input pins, whose three
accepted premise snapshots are C182, C184 and C186, and all **12
source-file bindings** in the unchanged core manifest (five retained,
seven reused). Hash checks identify the reviewed bytes; they are not
the mathematical proof or an independent rerun of the target counts.
No target identity, count or group-order arithmetic was executed by
this source author. Producer/checker execution, canonical provenance
and controller acceptance remain in the root verification packet.

There is no unresolved primary-source access or interpretation gap for
this torsion proof. The separately owned `next-step-draft.md` and its
`live-sources/next-e0-*` records are an unexecuted E0 proposal only;
they neither change the core source manifest nor supply a T197 premise.

<a id="s198"></a>

## 198. Quartic odd coverage

Statements and finite conclusions

**C191.** Let f=X(X-4)(X^4-4X^3+6X^2+9), d=-35, and let C/Q and C^d/Q
be the smooth projective genus2 curves Y^2=f(X), Y^2=d*f(X),
with Jacobians J,J^d. Let F=Q(theta), where theta is EITHER root
of T^2+35, and mu:C^d_F->C_F send(x,y) to(x,y/theta).
On C label I+,I- by Y/X^3=+1,-1. Put W0=(0,0),W4=(4,0),
T=[W0-W4],R=[I--I+],D1=[(-1,10)-I+]. On the twist define
Ai=[Ei-2W0], where the actual degree2 graphs of Ei are

 U2=X^2-3X+1, V2=35(X-1),
 U3=X^2-(963/281)X+336/281,
 V3=(1191750X+1265880)/78961.

Then the ENTIRE quotient groups have the following bases over F_ell:

 J(Q)/5J(Q): (R,D1), dimension2;
 J(Q)/7J(Q): (D1), dimension1;
 J^d(Q)/5J^d(Q): (A2,A3), dimension2;
 J^d(Q)/7J^d(Q): (A2,A3), dimension2.

Thus every class in each group has a unique coefficient vector in
its indicated full quotient basis. This does not assert an integral
Mordell--Weil basis for any infinite group.

Let P9=((theta+85)/30,(2303theta-595)/1350),D3=[P9-I+], and
H*=<T,R,D1,mu_*(A2),mu_*(A3),D3> in J(F). Then

 J(F)=H*+5J(F)=H*+7J(F)=H*+2240J(F).

In particular FOR EVERY P in J(F), there exist h in H* and Q in J(F)
with P=h+2240Q. This uses the accepted full power-of-two coverage
and the actual invariant/anti-invariant subgroups; it assumes neither
an integral basis, a numerical index bound, nor a source halving relation.

More precisely, the reciprocal coordinates u=1/X,v=Y/X^3 with
g(u)=u^6*f(1/u)=1-8u+22u^2-24u^3+9u^4-36u^5 extend to
isomorphisms of the actual smooth proper models of C_c:Y^2=c*f(X)
and B_c:v^2=c*g(u), c in{1,d}, over Q and EVERY Z_q for q prime
with11<=q<=101. They induce the actual Jacobian isomorphisms and
commute with reduction. W0 maps to the unique infinity O, and the
transported divisor classes have canonical Mumford representatives

 D1: (u(u+1),9u-1), R:(u^2,4u-1),
 Ai: (a_i,b_i), a_i=u^2*U_i(1/u)/U_i(0),
                 b_i=u^3*V_i(1/u) mod a_i.

These retain the actual degree-zero baselines; repeated nonbranch
support is allowed and all rational graph denominators are units at
the selected q. The finite Jacobian orders are obtained from COMPLETE
proper counts N1,N2 by M_c(q)=(N1^2+N2)/2-q. For every one of
the21 projective coefficient directions in the four displayed bases,
the separate finite certificate supplies a q in this fixed domain with
ell|M_c(q) and a NONZERO class [M_c(q)/ell] red_q(phi_*(P_dir)).
This map kills ell*J_c(Q), so the witnesses rule out every nontrivial
coefficient relation in the ENTIRE global quotient. A zero image would
be inconclusive, and no converse divisibility test is asserted.

This unconditional universal conclusion is working E1 with a separate
finite E2 certificate for exact model/graph identities, new complete
counts, shared accepted old counts, finite group traces and21 nonzero
witnesses. No GRH, positivity or primitivity hypothesis is needed for
this fixed-Jacobian statement. No integral basis, numerical index,
complete C(F) point list, Fermat-branch exclusion or Beal verdict is
asserted. No source software result is a mathematical premise.

**C192.** Fix f=X(X-4)(X^4-4X^3+6X^2+9), c in{1,-35}, and exactly
Q={11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101}.
For these fixed data, the separate certificate verifies the following
finite exact identities, enumerations and polynomial operation traces.
The accepted T197/C189 count packet and T195/C184 exact graph inputs
are explicitly pinned shared inputs, not newly independent old results.

The exact identity u^6*f(1/u)=g(u)=1-8u+22u^2-24u^3+9u^4-36u^5
holds. The transported rational Mumford polynomials are
 D1:(u^2+u,9u-1), R:(u^2,4u-1),
 A2:(u^2-3u+1,70-175u),
 A3:(u^2-(321/112)u+281/336,(36185u-11435)/224).
All four satisfy a|(c*g-b^2), with c=1 for D1,R and c=-35 for Ai.
The original graphs are U2=X^2-3X+1,V2=35(X-1),
U3=X^2-(963/281)X+336/281,V3=(1191750X+1265880)/78961.
Their exact reciprocal reversals, polynomial quotient/remainder
identities, point images and tangent/baseline sums are checked.
All44 pairs(q,c) have explicit squarefreeness Bezout witnesses for c*g,
nonzero degree5 leading coefficient and inverses of all denominators
112,224,281,336,562,78961. No squarefree condition is placed on a.

Exactly15 new primes Q\{11,13,17,19,23,29,31} give60 complete
proper point enumerations on Y^2=c*f(X) over F_q and F_(q^2),
using147280 abscissae with exact square multiplicities. Each quadratic
field uses a checked nonsquare, exact arithmetic and complete coverage.
The infinity contribution is1+chi(c). N1,N2 and the finite integers
M=(N1^2+N2)/2-q have the following values (N2 agrees for both c):

 q  N1(c=1) N1(c=-35) N2  M(c=1) M(c=-35)
 37  41  35  1313  1460  1232
 41  37  47  1713  1500  1920
 43  37  51  1837  1560  2176
 47  47  47  2325  2220  2220
 53  50  58  2726  2560  2992
 59  55  65  3573  3240  3840
 61  66  58  3706  3970  3474
 67  70  66  4554  4660  4388
 71  78  78  5098  5520  5520
 73  76  76  5330  5480  5480
 79  85  85  6373  6720  6720
 83  91  91  6885  7500  7500
 89  82  98  7854  7200  8640
 97  108  108  9690  10580  10580
 101  102  102  10278  10240  10240

The14 accepted old integer order records are reused unchanged, giving
44 full order/factorization records in the new packet,30 newly derived.
The interpretation of these integers as actual Jacobian group orders
uses the separately reviewed proper-model/Picard/Riemann--Roch argument.

In exactly9 used prime/twist contexts,122 reduced canonical pair entries
and163 exact addition witnesses satisfy the composition gcd/Bezout,
both residue congruences, curve divisibility, all degree-reducing
identities and actual input/output links. The59 complete binary scalar
traces,10 order/ell projections and37 coefficient evaluations use the
fixed named generators and checked integers M. The complete projective
directions and first nonzero witness primes are:

 c ell ordered basis  vectors in order  first witness q in order
 1 5 (R,D1)  (1,0),(1,1),(1,2),(1,3),(1,4),(0,1)  13,13,13,13,19,13
 1 7 (D1)    (1)                                19
 -35 5 (A2,A3) (1,0),(1,1),(1,2),(1,3),(1,4),(0,1) 13,13,13,13,13,17
 -35 7 (A2,A3) (1,0),(1,1),(1,2),(1,3),(1,4),(1,5),(1,6),(0,1)
                                                      37,23,23,23,23,23,23,23

Every direction has a complete increasing search prefix in Q, with
ell|M exactly at its eligible primes, and the first nonzero canonical
pair for [M/ell] times that direction. All21 asserted nonzero pairs
differ from(1,0); the other16 computed direction images equal(1,0).
All finite operation traces, coefficients, orders, multipliers, pair
identities and direction links are included in the explicit packet.

This is solely the stated fixed finite result, supported at E2. It does
not itself assert any infinite quotient basis, integral basis or index,
J(F) coverage, complete C(F) point set, Fermat exclusion or Beal verdict.
Those universal deductions require the separate exact working argument.

### Proof

#### T198 — full odd quotients and mod2240 coverage

2026-09-28 UTC. Working universal argument. Sections1–7 were reviewed
before target execution; section8 records discharge of the finite gates. The
preflight fixed the falsifiers before this argument. Use the exact curves,
divisors, primes and accepted premise snapshots in preflight/input-pins.
This proof imports no integral basis, index or source halving relation.

##### 1. Accepted groups and exact target

Write C:Y^2=f(X), f=X(X-4)(X^4-4X^3+6X^2+9), J=Jac(C),
C^d:Y^2=d*f(X),d=-35,J^d=Jac(C^d),F=Q(theta),theta^2=-35,
mu(x,y)=(x,y/theta). C182 gives rank J(Q)=1; C184 gives rank
J^d(Q)=2, rank J(F)=3 and the actual Galois eigensubgroups.
C190 gives complete torsion J(Q)_tors=J(F)_tors=<T,R>~C2xC5,
J^d(Q)_tors=<T^d>~C2. Finite generation and these full torsion groups
give dimensions2,1,2,2 for J(Q)/5,J(Q)/7,J^d(Q)/5,J^d(Q)/7.

The new target bases are (R,D1),(D1),(A2,A3),(A2,A3), respectively,
with D1=[(-1,10)-I+],R=[I--I+],T=[W0-W4],Ai=[Ei-2W0]
as in the pinned exact graphs. The quotient notation always means the
entire group divided by its multiples. For H*=<T,R,D1,muA2,muA3,D3>,
the final target is J(F)=H*+2240J(F) on EVERY class.

##### 2. The actual proper reciprocal model

Put g(u)=u^6 f(1/u), with exact expanded coefficients

    g(u)=1-8u+22u^2-24u^3+9u^4-36u^5.

For c=1 or d, write C_c for Y^2=c*f(X) and B_c for v^2=c*g(u).
Over Q and each selected Z_q (q prime,11<=q<=101), the maps
u=1/X,v=Y/X^3 have inverse X=1/u,Y=v/u^3 where coordinates are
nonzero. They extend over the whole proper models. Namely the two
charts of C_c are (X,Y), equation Y^2=c*f(X), and (t,w), equation
w^2=c*t^6 f(1/t), glued by t=1/X,w=Y/X^3. The two charts of B_c
are (u,v) and (s,z), equation z^2=c*s^6 g(1/s), glued in the same
way. The polynomial identity identifies the C_c second chart with
the B_c first chart and the C_c first with the B_c second. Swapping
the charts gives inverse morphisms. Equivalently it is the weighted
projective coordinate swap (X:Y:Z)->(Z:Y:X), with weights1,3,1.

The monic quadratic equations make the glued cover finite flat over
P1, hence projective and flat over Z_q. The new certificate checks that
c and the degree-five leading coefficient are units, and checks
squarefreeness of c*g at every selected q. Since g(0)=1, reciprocal
roots identify all five nonzero roots of f with the roots of g;
the remaining root X=0 is simple because f'(0)=-36 is a unit.
Thus these certificates also prove squarefreeness of c*f. On the
affine B_c chart the Jacobian criterion then gives smoothness. At its
infinity s=0,z=0, the derivative with respect to s of z^2-c*f(s)
is -c*f'(0), a unit because f'(0)=-36 and q>=11,q not5,7.
Thus its unique infinity O is a smooth section. The C_c model is
isomorphic to it. Both geometric fibers are integral (the branch
function has simple zeros) and of genus two by the double cover.

The swap sends W0 to O, I+ to Q+=(0,1) and I- to Q-=(0,-1)
on B_1; the latter two labels are only used for c=1. This is an
actual model isomorphism over the local base, not merely an affine
birational substitution. It induces the actual Jacobian isomorphism
and commutes with special-fiber reduction and divisor classes.

Milne JV Theorem8.1 and the following base-change paragraph identify
the relative Jacobian of this smooth proper family, with section, as
an abelian scheme whose special fiber is Jac(B_c/F_q). Stoll Lemma4.20
then identifies the reduction homomorphism on J_c(Q) with reduction
of its divisors, compatible with the pointed Abel map. The relative
Picard description also handles closed-point graph divisors and their
special-fiber multiplicities; no split-support assumption is made.

##### 3. Divisor baselines and canonical representatives

On B_1, div(u)=Q++Q--2O, so [(Q+)-O]=-[(Q-)-O].
The image of (-1,10) is P*=(-1,-10). Consequently

    phi_*(D1)=[P*+Q--2O], phi_*(R)=[2Q--2O].

The checked Mumford pairs are

    D1:(a,b)=(u(u+1),9u-1),
    R :(a,b)=(u^2,4u-1).

The first graph interpolates the two distinct points P*,Q-. For the
second, u is a parameter at Q-, and differentiating v^2=g(u) there
gives v'=4. The length-two graph therefore represents 2Q-. Exact
graph divisibilities and these coordinate identities are finite gates.
R deliberately has repeated nonbranch support; rejecting squareful
a would reject a valid required class.

For each Ai use its accepted monic quadratic U_i(X), root graph V_i(X)
and actual degree-two divisor Ei on C^d. Since U_i(0)!=0, its support
avoids X=0. Reversal and rescaling give the monic polynomial

    a_i(u)=u^2 U_i(1/u)/U_i(0),
    b_i(u)=u^3 V_i(1/u) mod a_i(u).

Substitution in the graph ideal identifies phi(Ei) with the length-two
graph (a_i,v-b_i); its baseline is 2O because phi(W0)=O. All rational
coefficients, constants and denominators are verified and are integral
with the required units at every selected q. The monic graph algebras
are finite flat of rank two. Their closures are relative effective
divisors on the smooth curve, so reducing the pairs gives the actual
reduction of Ai, even if two support points coincide in the special
fiber. No squarefreeness of a_i at q is required.

For completeness, the graph ideal (a,v-b) is locally Cartier even at
coalescing support. Write c*g-b^2=a*w. At a support point where b
is nonzero in the residue field, v+b is a unit and the equation makes
(a,v-b)=(a). If b=0 there, smoothness gives (c*g)'=a'*w
a unit, so w is a unit and (a,v-b)=(v-b). These are nonzero
local equations on the smooth curve. Thus the monic finite-flat graph
is an effective relative Cartier divisor and specializes as claimed.

Stoll Corollary4.14 and Lemmas4.16-4.17 apply to every smooth odd-degree
hyperelliptic curve here over Q or F_q, in characteristic not2. They
give the unique canonical representative (a,b) of each Jacobian point:
a monic of degree at most2, deg b<deg a, and a dividing c*g-b^2.
Its class is [D-deg(a)O], where D is the graph divisor. Identity is
(1,0), negation is (a,-b mod a), and all multiplicities are retained.
There is no requirement that the odd polynomial c*g be monic; reduction
normalizes the new a by its leading coefficient. Smoothness and the
divisibility condition exclude doubled branch points automatically.

##### 4. Certified finite group operations

Stoll Theorem4.18 proves composition and reduction for these canonical
pairs. For inputs(a1,b1),(a2,b2), let e be the monic gcd of
a1,a2,b1+b2. An exact gcd witness consists of divisibilities and
h1*a1+h2*a2+h3*(b1+b2)=e. Set a=a1*a2/e^2. The composed b must
satisfy deg b<deg a, b=b1 modulo a1/e, b=b2 modulo a2/e, and
b^2=c*g modulo a. The theorem proves its uniqueness and identifies
the resulting divisor class with the sum, including repeated support
and cancellations. Identity inputs and the constant a=1 are included.

Whenever deg a>2, a reduction step has the exact identity
c*g-b^2=lambda*a*a_new, with lambda nonzero and a_new monic, and
b_new=-b modulo a_new. The degree strictly decreases. The principal
divisor of v-b proves that the new pair represents the same class.
Continue until deg a<=2; uniqueness then makes pair equality an exact
test of class equality. A canonical pair other than(1,0) is nonzero.

The p28 printed explicit numerator has a b2/b1 transcription error.
No correctness assertion is imported from that unchecked expression.
Any producer formula must pass the theorem's exact composition
conditions above. The independent checker verifies gcd certificates,
divisibilities, congruences, normalizations, every reduction step and
input/output links using separate polynomial arithmetic. The producer
crosschecks additions against native Sage Jacobian arithmetic. Scalar
traces must reconstruct their actual signed integer combinations of the
fixed named generators; a graph merely belonging to the curve is not
sufficient to identify the required group element.

##### 5. Complete proper counts and the finite orders

The old seven C189 count records are shared accepted finite evidence,
with actual Jacobian interpretation from C190. At the fifteen new
primes the packet enumerates all abscissae in F_q and F_(q^2) for each
c, counting exact square multiplicities and actual infinity points.
The chosen model must be explicit: the original even model has
1+chi(c) infinities, while the reciprocal odd model has one. The proved
proper isomorphism makes the complete counts equal between models.
No counts are reused across unrelated curves or fields.

For each new prime, with N1,N2 the complete proper counts, effective
rational degree-two divisors number N1(N1+1)/2+(N2-N1)/2. The rational
section O identifies Pic^2(F_q) with actual degree-two line bundles and
J(F_q). Riemann--Roch over F_q gives h0(L)=1 unless L is canonical,
when h0=2. Indeed the complementary degree-zero line bundle has a
section exactly when trivial. Thus the canonical fiber has q+1
effective representatives and every other class has one. Hence

    M_c(q)=#Jac(B_c/F_q)(F_q)=(N1^2+N2)/2-q.

This repeats the reviewed Picard/RR argument with every new model
hypothesis verified; it does not extend the finite scope of old C190
by relabelling its seven-prime list. The actual finite group therefore
has order M_c(q), and [M_c(q)] kills every element by Lagrange.

##### 6. Every nonzero direction and the full global quotients

Fix one of the four groups and ell in{5,7}. For any chosen good q
with ell dividing M_c(q), define on the entire rational Jacobian

    lambda_q(P)=[M_c(q)/ell] red_q(phi_*(P)).

It takes values in the ell-torsion of the actual finite Jacobian and
kills ell*J_c(Q): on ell*P it equals[M_c(q)]red_q(P)=0.
Thus it factors as an F_ell-linear map on the global quotient.
It need not detect every nonzero class. For example on C_ell x C_ell,
the analogous multiplier M/ell=ell is identically zero, although the
quotient by ell is the whole nonzero group.

For two proposed generators use the ell+1 projective directions
(1,t),t=0,...,ell-1, and(0,1); for D1 alone use(1). Every nonzero
coefficient vector is a nonzero scalar times one of these directions.
If the finite packet gives a nonzero lambda_q on each representative,
possibly at different q, it gives nonzero on every nonzero scalar
multiple, because the image is killed by ell. Changing coefficients
by multiples of ell has no effect. Thus no nontrivial coefficient
relation is zero in the entire global quotient.

There are precisely21 required directions across the four quotients.
All21 checked nonzero witnesses prove independence, and the known exact
dimensions2,1,2,2 then prove the claimed complete bases.
A missing direction within the fixed q<=101 domain leaves this
contract incomplete; zero results do not assert global divisibility.

##### 7. Full transfer to F and the modulus2240

Let G=J(F). By C184 the full invariant and anti-invariant subgroups
are J(Q) and mu(J^d(Q)); their sum contains2G. For ell=5 or7,
the four proved quotient bases imply that every element of that
sum lies in H*+ell*G. For any P in G write2P=h+ell*Q with h in H*.
Choose integers a,b with2a+ell*b=1. Then

    P=a*h+ell*(a*Q+b*P), so G=H*+ell*G.

This uses the containment2G, not a bound2 on the cardinality of the
eigensubgroup cokernel. Either theta root is permitted with consistent mu.

C186 gives G=H+64G for H=<T,muA2,muA3,D3>, a subgroup of H*.
Hence multiplication by64,5 and7 on G/H* is surjective. Their composite,
multiplication by2240, is surjective, giving G=H*+2240G for EVERY class.
No finite-index bound or integral generators are assumed or concluded.
The next point sieve needs this coverage but is not performed here.

##### 8. Discharged finite gates and complete conclusion

The separate finite statement records all44 good reciprocal models,
all60 new complete proper counts at15primes (147280 abscissae),
14 explicitly shared accepted old orders and30 new orders. The fixed
model, graph transport, actual baselines and all coefficient units pass.
The nine needed finite Jacobian contexts have122 canonical divisor
entries,163 addition witnesses,59 scalar traces,10 projections and
37 evaluations. Exactly21 are nonzero, one for every required projective
direction; the other16 are correctly treated as inconclusive zero tests.

The first nonzero primes are:

| Group and modulus | Directions in prescribed order | First witness primes |
|---|---|---|
| J/Q,5 | (1,0),(1,1),(1,2),(1,3),(1,4),(0,1) | 13,13,13,13,19,13 |
| J/Q,7 | (1) | 19 |
| Jtw/Q,5 | (1,0),(1,1),(1,2),(1,3),(1,4),(0,1) | 13,13,13,13,13,17 |
| Jtw/Q,7 | (1,0),...,(1,6),(0,1) | 37,23,23,23,23,23,23,23 |

Every searched prefix is checked in the fixed increasing prime list;
no successful witness is inferred from an ID label or a nonzero flag.
The checker verifies the actual canonical pair differs from(1,0),
including a mutation with a duplicate identity under a nonzero ID.
The packet also retains all exact resulting pairs and their trace links.
All four independence tests therefore succeed and the dimension argument
of section1 proves all four full bases. Sections6–7 prove the ENTIRE
J(F)=H*+2240J(F) statement, with the quantifiers of statement.txt.

The native producer complete pilot passed. The first checker pilot
failed with an operational KeyError in the old-count adapter before
producing any checked result. That immutable run belongs to failed P128.
The corrected adapter reads the pinned T197 jacobian_orders field;
P129 is the fresh attempt. Its pilot passed all arithmetic, nine
generic groups,38 rejected semantic mutations and one genuine valid
reordering of all60 complete abscissa tables. Source/mathematical logic
and the domain did not change. Canonical committed-source execution
and final full review are recorded separately in verification.md.
These operational histories do not change the exact mathematical scope.

### Source applicability

#### T198 — primary-source and model applicability

2026-09-28 UTC. **Source/domain GO.** The applicability argument was
written before target execution, with the new finite identities,
good-reduction certificates and nonzero witnesses left as separate gates.
The final completed-scope review and frozen-file bindings are in Section 7.
No new target coordinate, graph, count or Jacobian arithmetic was executed
by this author. The fixed prime domain is 11<=q<=101, q prime.

##### 1. Primary sources, versions and exact locators

Michael Stoll, *Arithmetic of Hyperelliptic Curves*, Bayreuth SS2019
author lecture notes, **screen version 8 July 2020, 16:23**, 46 pages,
[author PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf).
Definitions 2.1–2.2, pp.5–6, give the weighted-projective model and its
two affine charts over a field of characteristic not two. Corollary 4.14,
p.24, gives minimal effective representatives using a rational base point.
Definition 4.15 and Lemmas 4.16–4.17, pp.25–26, specialize to unique
reduced Mumford representatives for odd degree. Theorem 4.18, pp.26–27,
proves composition and reduction. Lemma 4.20, p.28, gives the reduction
homomorphism and its compatibility with the pointed Abel map. Section 4
does **not** assume a monic branch polynomial; the scalar lambda in the
reduction step explicitly accommodates a nonmonic polynomial. These are
author notes with proofs; no separate journal-publication claim is made.

J. S. Milne, *Jacobian Varieties*, corrected author version **12 June
2021**, 50 pages,
[author PDF](https://www.jmilne.org/math/xnotes/JVs.pdf).
Theorem 1.1, p.2, identifies the Picard functor in the presence of a
section. Theorem 8.1, pp.27–28, assumes a projective flat curve family
with integral fibers. Its following paragraph on p.28 states base-change
compatibility and the abelian-scheme conclusion for a smooth family.
The relative-effective-divisor discussion immediately after the theorem
gives the map from such divisors to the relative Picard functor.
The version preserves the numbering of Chapter VII, *Arithmetic Geometry*
(Springer, 1986), pp.167–212.

The Stacks Project, [Lemma 53.5.2, tag 0BS6](https://stacks.math.columbia.edu/tag/0BS6),
is Riemann–Roch and duality for a proper Gorenstein curve over any field;
algebraic closure is not assumed. This is a rolling primary reference.
J. S. Milne, *Abelian Varieties*, corrected **2 January 2022**, 49 pages,
[author PDF](https://www.jmilne.org/math/xnotes/AVs.pdf), Remark 20.11,
p.45, supplies finite generation over number fields. It preserves the
numbering of Chapter V of the same 1986 volume, pp.103–150.

All four sources were retrieved completely with HTTP 200 at
**01:59:46–47 UTC on 2026-09-28**. Their bytes match the existing
archives exactly. No PDF was duplicated. The retrieval records retain
URLs, timestamps, response headers, byte lengths and hashes. Source
version dates above come from the documents, not HTTP metadata.

##### 2. Proper model isomorphism and its reduction

The following is an applicability deduction, leaving the actual
coefficient identities as finite gates. Let A=Z_q, q odd, c a unit,
and let f be the accepted degree-six polynomial with f(0)=0. The
prescribed new Bezout certificate is for **c*g**, with
g(u)=u^6*f(1/u), degree five and unit leading coefficient. The exact
coefficient identities also give g(0)=1 and identify its leading
coefficient with f'(0). Thus every root of the squarefree reduction
of g is nonzero and corresponds by inversion to a simple nonzero root
of f. The remaining root zero of f is simple because f'(0) is a
unit. Consequently c*f also has squarefree reduction. This is a
derived implication; no separate new Bezout record for c*f is required.
Both generic and special fibers are geometrically integral genus-two
curves.

In P(1,3,1), the transformation

    [X:Y:Z] -> [Z:Y:X]

preserves the grading, is its own inverse, and interchanges the binary
forms Z^6*f(X/Z) and X^6*f(Z/X). On the overlap its equations
are u=1/X and v=Y/X^3. Equivalently, it simply exchanges the two
charts used to construct the smooth double cover of P^1_A. This is an
isomorphism of the **whole proper models over A**, not only of affine
opens. The chart algebras are monic quadratic over the two base charts,
so their gluing is projective and flat. Odd characteristic and binary
squarefreeness give smoothness. The old branch section W0 becomes the
unique odd-model infinity O. In the old original model, I+ and I-
become Q+=(0,1) and Q-=(0,-1).

Milne JV 8.1 therefore constructs abelian schemes for both model
descriptions, with the actual Jacobians as special fibers. The scheme
isomorphism induces the Picard/Jacobian isomorphism and commutes with
restriction to the special fiber. Thus every reduction performed on the
odd model is the reduction of the specified original Jacobian class.
This verifies the hypotheses behind Stoll 4.20 rather than invoking
an abstract isomorphism of finite groups.

Proper point counts agree under this isomorphism. The odd model has
**one** rational infinity over each finite field, even when c or its
leading coefficient is nonsquare. The original infinities move to
u=0, while its single point W0 moves to O. An old even-model count
cannot be reused as an affine odd-model count with the old infinity
contribution. Complete proper old counts may be reused unchanged.

##### 3. Actual divisor baselines and degree-two graphs

Write phi for the proper-model isomorphism. The correct transported
classes are

    D1 = [phi((-1,10))-O] - [Q+-O],
    R  = [Q--O] - [Q+-O],
    Ai = [phi(Ei)-2O].

No source halving or even-degree Mumford convention is involved.
The relation div(u)=Q++Q--2O implies [Q--O]=-[Q+-O], hence
R=[2Q--2O]. A repeated nonbranch point is allowed: a repeated first
Mumford polynomial is not automatically a singularity or a bad divisor.
In general position only a pair P+iota(P) is forbidden; repeated
nonbranch support is permitted, with the full ordinate congruence
modulo its multiplicity. A branch point can occur only once.

For a monic degree-two graph (U,V), assume every coefficient is in A,
U(0) is a unit, and U divides c*f-V^2 in A[X]. The algebra
A[X]/U is finite free of rank two, and X is invertible in it.
The coordinate swap gives the same finite algebra via u=X^(-1), with

    U*(u)=u^2*U(1/u)/U(0),
    V*(u)=u^3*V(1/u) mod U*(u).

The prescribed finite checks must verify all coefficients, inverses,
degree/monicity conditions and c*g-(V*)^2 divisibility. These formulas
therefore transport the degree-two divisor scheme, including its
multiplicities; they do not require its two points to be individually
rational or its reduction to be separable.

Here is a direct Cartier check, needed for specialization of the actual
line bundle. More generally, write F=c*g and F-V^2=U*W on a
smooth integral chart. The graph ideal is (U,v-V). At a graph point
where 2V is a unit, v+V is a unit and the ideal is generated by U.
At a graph point with residual V=0, squarefreeness of F and the
derivative identity imply U'*W=F' is a unit; hence W is a unit
and the graph ideal is generated by v-V. These local generators are
nonzerodivisors. Thus the finite flat graph is a relative effective
Cartier divisor. The same proof works on both fibers. It also explains
why repeated support at a branch point is impossible, while repeated
nonbranch support poses no problem.

Consequently O(Ei-2W0), transported as O(phi(Ei)-2O), is a
relative degree-zero line bundle. Its restriction is the graph line
bundle on the special curve, so Milne's relative Picard/base-change
map proves compatibility for the **rational degree-two divisor class**.
No appeal to specialization of two separately rational support points
is needed. The new denominator and graph certificates are indispensable
for applying this argument at every selected q.

##### 4. Correct group arithmetic, including the printed error

For a squarefree odd-degree F over a field of characteristic not two,
Stoll's unique reduced representative has a monic polynomial a of
degree at most the genus, deg(b)<deg(a), and a dividing F-b^2.
The identity is (1,0), and inversion negates b. These facts hold for
nonmonic F. Reduction must divide out the scalar leading coefficient
when making the next first polynomial monic; it must not silently
replace the curve by its monic rescaling.

For composition let e=gcd(a1,a2,b1+b2) be monic and
a=a1*a2/e^2. Theorem 4.18 characterizes b by its two residue
conditions modulo a1/e and a2/e and the full condition F=b^2
modulo a, then proves the reduction step. These conditions include
repeated support, doubling and cancellation, and are suitable for an
independent polynomial-witness checker.

The visually inspected p.28 explicit expression prints h2*a2*b2
as its second term. It should be **h2*a2*b1** in the candidate

    B=(h1*a1*b2+h2*a2*b1+h3*(b1*b2+F))/e,
    e=h1*a1+h2*a2+h3*(b1+b2).

The correction is an algebraic deduction, not an author-issued erratum.
For example, its numerator minus e*b1 is
h1*a1*(b2-b1)+h3*(F-b1^2), divisible by a1; the exchanged
identity holds for a2. Every candidate B must still pass all of
Theorem 4.18's residue and square congruences and exact divisions.
The proof/checker can use that theorem directly without relying on the
misprinted closed expression. A retained prior rendering of p.28 is
explicitly reused and bound to the live-identical PDF.

##### 5. Counts, quotient witnesses and complete scope

For any new selected q, the checked smooth proper genus-two model has
a rational section (W0 or O). The T197 Picard/Riemann–Roch argument
applies with the same hypotheses: all degree-two rational Picard classes
are actual line bundles; the canonical class has q+1 effective divisors
and every other degree-two class has one. Counting effective divisors
gives #J_c(F_q)=(N1^2+N2)/2-q. This is an inference from complete
proper counts, not an assertion based on a black-box order routine.
Each new q needs its own field, smoothness and complete-count evidence.

For ell=5 or 7 and a full order M divisible by ell, the group
homomorphism [M/ell] kills ell*J_c(F_q). A nonzero image of an
actual reduced class excludes global ell-divisibility. Its image is
killed by ell, so one nonzero coefficient representative per projective
direction covers all its nonzero F_ell multiples. The 21 prescribed
directions cover exactly the four intended independence tests. A zero
image is only inconclusive; the multiplier can kill a nonzero quotient
class. No converse or local-image completeness is asserted.

Accepted ranks and C190 torsion, with finite generation, give the whole
global quotient dimensions 2,1,2,2. If all 21 finite witnesses pass,
independence fills those quotients. Accepted C184 gives
2J(F) contained in J(Q)+mu(J^d(Q)); invertibility of 2 modulo
each odd ell transfers coverage to the enlarged H*. C186 gives
coverage modulo 64 for a subgroup of H*. Successively composing
the surjective multiplications on J(F)/H* gives coverage modulo
64*5*7. This does not require any integral-basis, index or halving claim.

There is no GRH, positivity or primitivity hypothesis in this
fixed-Jacobian contract. No source rank, basis or torsion computation,
external source code or unpublished data is imported. Source theorem
scope and model compatibility were **GO before target execution**.
Missing witnesses inside the fixed domain would not imply divisibility
or an open problem. The now-completed finite gates and resulting exact
scope are reviewed separately in Section 7.

##### 6. Retained source bindings

`live-sources/manifest.json`, SHA-256
`a2412956165b057699b8f02a8d5c5f9d6cd416a46dc32337165de8d83e714985`,
binds **four retained retrieval records and seven reused source files**.
All full paths, byte lengths and digests are in that manifest. The
principal bindings are:

| Source bytes | SHA-256 |
|---|---|
| Stoll screen-version PDF, T137 archive | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| Milne JV corrected author PDF, T137 archive | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| Milne AV corrected author PDF, T161 archive | `bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c` |
| Stacks 0BS6 HTML, T197 archive | `d0448d68e8ea3fc82a219cafabe26de3c9596fe71ad75da3b4ae048e8586c05d` |

The other reused files are the Stoll/JV text renditions and the prior
rendering of Stoll p.28. Their use does not create independent evidence.
No unpublished work was sent to an external search service. The needed
primary sources are accessible and their scopes are resolved; there is
no source-access blocker for this contract. This memo does not import
Cantor's inaccessible publisher PDF or any source software output.

##### 7. Final mathematical applicability and root-file bindings

**Final source/application GO for the complete C191 universal scope and
the separate C192 finite scope.** I read all eight sections of the final
root proof, both complete statements, the original preflight and the
separate operational retry addendum. The proper-model isomorphism, full
Cartier graph specialization, nonmonic group arithmetic, actual divisor
baselines and all-group reduction maps satisfy the source hypotheses.
The finite-to-global reasoning covers every nonzero coefficient direction
and then every class of the indicated quotient groups.

The reviewed proof records 44 good odd models, 60 new complete proper
counts, 14 shared accepted old orders, 30 new orders and all 21 required
nonzero witnesses. Its 16 zero tests remain inconclusive. These checked
finite results discharge the explicit gates; the dimension argument
therefore gives the four whole-quotient bases, and the reviewed Galois
and power-of-two arguments give J(F)=H*+2240J(F). No integral basis,
index, halving convention or source sieve assertion is used.

The original preflight bytes remain unchanged. The separate addendum
records the old-count-adapter KeyError and the fresh P129 retry; it
changes no mathematical domain, theorem hypothesis or source verdict.
The initial P128 record and pre-target domain review remain immutable.
This memo does not recast the failed run as checked evidence or assert
that retrospective controller registration preceded the retry. Canonical
execution and controller acceptance belong to the root verification packet.

All paths except the last below are relative to
`artifacts/m2/t198-quartic-odd-coverage-v1/`:

| Reviewed final artifact | SHA-256 |
|---|---|
| `proof.md` | `de66c83f403fede34007ea47b33bfcc3f0d9485a27fd5a4cbd948ca14be98c14` |
| `statement.txt` — C191 scope | `c5f9eadac0fbee47487a616cbc38d0d86cc9b3936840496ea210e89582d3ef17` |
| `finite-statement.txt` — C192 scope | `c393162954f3501a6dca2300c6f2b581233112c1a7b7dcd9af64a7ace6cf86e8` |
| `input-pins.json` | `ff4c982dd0f0e77eb11dd329c71ce70e920ee4f5db009e41782dc96f6441bf6a` |
| `retry-preflight.md` | `a01917742dacfe6693e4f2999fba8858519d7d88a360ef93f12e44f0da39856e` |
| `artifacts/m2/selection/T198-quartic-odd-coverage-preflight.md` | `5730de7b8c7685662f755333ff9983242cac80bf2f091ec21a8d6a50ea608346` |

All **47 input-file digests** and their five accepted claim snapshots
C182/C184/C186/C189/C190 were checked. All **11 core source bindings**
(four retained, seven reused) were checked, with the manifest in Section 6
unchanged. Hashes identify bytes, not their mathematical validity; the
source and universal argument above provide the applicability reasoning.
This author did not rerun the target counts or Jacobian operations.

The separate `next-step-draft.md` remains an unexecuted E0 relation
benchmark, to be selected only after full T198 acceptance. Its source
extras neither modify the core manifest nor contribute a T198 premise.
There is no unresolved source or model-applicability gap for the current
completed mathematical scope. This verdict does not itself promote a
controller claim or certify canonical execution.

