# T323: complete relative class arithmetic and its finite-precision meaning

Working E1 proof. The actual application below is conditional on the ENTIRE
FP323 certificate and its independent verification. No target arithmetic is
performed or presumed by this document. The complete 144 inherited statements
AND scopes in the bound accepted-inputs.json remain premises in their original
domains; the short source references below do not replace those full texts.
The whole ledger is 2342360 bytes, SHA256
`251503b82885072c719d0b3bc995d449478d6b0b5c889c282a67383443b553f3`.
The complete 4257-pin inventory is 863229 bytes, SHA256
`47532f5dd7b3b50a4de36e43b27c0629b04b5f84a955c424a69568661fa45923`.

## 0. Falsifiers before the argument

1. If W_D is intersected with itself, the result is W_D, not W_(2D).
   Divisor addition must add multiplicities even when supports coincide.
2. Over a DVR, diag(1,pi) has generic rank two and residue rank one.
   A modular kernel computation cannot recover the characteristic-zero kernel
   at unchanged precision without the exact-rank hypothesis. Likewise
   diag(1,pi^N) is indistinguishable modulo pi^N from diag(1,0).
3. Multiplying a primitive section by pi introduces a vertical zero divisor.
   A nonzero section over the fraction field alone is insufficient for the
   relative effective finite-flat output used here.
4. Two different effective divisors can be linearly equivalent. Equality of
   their section subspaces tests equality of divisors, not equality of their
   Jacobian classes. Conversely an arbitrary matrix with the right dimensions
   need not represent any effective divisor or Jacobian point.
5. Addflip represents the NEGATIVE of the sum. Replacing a node coefficient
   -(a+b) by a+b generally changes the terminal class.
6. The vanishing of a local class after reduction does not imply its vanishing
   over the local field. The formal kernel of good reduction is nontrivial.
   Even equality modulo pi^N would not prove an exact local equality.
7. A line satisfying ell(W)=0 only modulo pi^N need not contain the exact W.
   The actual line must be defined by an exact source-backed expression in W.
8. A unit leading monomial for the quartic is not automatic in a prescribed
   monomial order. Quotient bases require full relation matrices and unit
   minors, not division by a possibly nonunit leading coefficient.
9. The 43 rational special points at p=29 do not faithfully evaluate every
   section of degree 48: the generic evaluation bound would require more
   than 48 distinct points. This proof uses homogeneous coefficient quotients,
   not an unjustified mixture of medium- and large-model evaluation bounds.

The independent generic controls must exercise zero, inverse, doubling,
overlap, point=W, signed chain labels, primitive choices, and complete
product/colon computations. Passing those controls does not instantiate any
one of the sixteen actual graphs.

## 1. Universal relative setting

Let R be a DVR, with uniformizer pi, fraction field F, and residue field k.
Let C be a smooth projective R-scheme whose geometric fibres are integral
plane quartics. Thus both fibres are smooth genus-three curves. Write O_C(d)
for the restricted plane bundle; its fibre degree is 4d. Completeness of R
is needed only when interpreting the actual local points in the completion,
not for the algebraic module identities below. No characteristic restriction
is needed for those identities. In particular pi, not the integer 29, is the
uniformizer in the abstract argument. The actual application is R=Z_29.

An effective relative divisor here means an effective Cartier divisor finite
flat over R. Its degree includes every closed point and its multiplicity;
no splitting, transversality, separability of its support, or distinctness of
different divisors is assumed. A section of C/R is such a divisor of degree
one. Sums of relative effective divisors add their Cartier multiplicities.

Choose a primitive linear form ell whose restriction to each fibre is nonzero.
Let H=div_0(ell) on C, and put

    D0=2H,                  deg(D0)=8,
    L=O_C(3D0)=O_C(6),     deg(L)=24,
    V=H0(C,L),             rank(V)=22,
    V2=H0(C,2L),           rank(V2)=46.                    (1)

The equalities of invertible sheaves are specified by the original plane
embedding and ell. Since an integral quartic fibre has no line component,
H is a relative effective divisor of degree four, even if a line is tangent
or has repeated or nonsplit intersection points. Section 3 proves the
finite-flat assertion used here and for all residual divisors.

For every relative effective D of degree eight put

    W_D=H0(C,L(-D)) subset V,
    x_D=[D-D0] in Pic^0(C_F).                             (2)

The corresponding relative Picard class also exists. The module W_D has
rank fourteen and its reduction is the COMPLETE special-fibre space.
The class sign in (2) is used throughout, including the zero representative
W_D0. A rational point W removes the usual Picard obstruction if one wishes
to represent arbitrary F-rational Jacobian classes. This proof needs no
such additional assertion to follow the explicitly supplied divisor classes.

## 2. Complete RR modules and their reductions

For an invertible sheaf A on C of constant fibre degree a>4=2g-2,
Serre duality and RR on each geometric fibre give H1(A_s)=0 and
h0(A_s)=a-2. This statement descends to the original field. To justify the
relative module without a tacit precision hypothesis, proper coherent
cohomology is finite over R (Stacks 02O5). Multiplication by pi in the
flat sheaf A gives the exact sequence

    0 -> A --pi--> A -> A_k -> 0.

Its cohomology shows that multiplication by pi on H1(C,A) is surjective,
because H1(C_k,A_k)=0. Nakayama gives H1(C,A)=0. Consequently H0(C,A)
is finite torsion-free, hence free, and

    H0(C,A)/pi^e = H0(C_(R/pi^e), A_(R/pi^e))             (3)

for EVERY e>=1. Its rank is a-2. The equality follows also directly by
using pi^e in the same exact sequence. Flat generic base change follows
by localization, or the usual affine-cover computation of cohomology.

If a>=6=2g, A is generated by its complete global sections. On a geometric
fibre this follows from H1(A_s(-P))=0 for every geometric point P. Surjectivity
of the relative evaluation map follows at the special fibre by (3) and
Nakayama, and on the generic fibre by the same field argument. Thus this
is generation as an invertible sheaf, not just absence of rational basepoints.

For two invertible sheaves A,B with fibre degrees at least 7=2g+1,

    H0(C,A) tensor_R H0(C,B) -> H0(C,A tensor B)           (4)

is surjective. On an algebraic closure of the residue field this is
Khuri-Makdisi Lemma 2.2; complete section spaces commute with field
extension, and faithful flatness descends surjectivity to k. The same
argument covers an imperfect starting field: the source theorem is applied
OVER ITS ALGEBRAIC CLOSURE, not by an unsupported identification of Galois
invariant point sets. Then (3) and Nakayama prove (4) over R. This explains
why the relative argument is valid in arbitrary characteristic without
assuming reduced or split divisor support.

Whenever A(-E) has degree>4 and E is a relative effective divisor, the
inclusion H0(A(-E)) subset H0(A) has finite-free quotient. Indeed H1(A(-E))=0
and restriction gives that quotient as H0(E,A|E), which is finite locally
free over R. Thus these embedded modules are saturated/direct summands.
All such residual degrees in the arithmetic below exceed four.

For the coefficient model let F_C be the primitive homogeneous quartic.
The complete degree-d quotient is

    A_d=R[X,Y,Z]_d / F_C R[X,Y,Z]_(d-4).                  (5)

For d=4,6,12, the relation ranks are respectively 1,6,45, and the quotient
ranks are 14,22,46. Multiplication by F_C remains injective modulo pi,
because F_C mod pi is nonzero and k[X,Y,Z] is a domain. Thus its full
relation matrix has a unit maximal minor; elimination using that minor
gives a free complement. The standard plane hypersurface exact sequence,
with H1(P2_R,O(n))=0, identifies (5) with H0(C,O_C(d)). No monic-leading-
term assertion is used. Products are formed as full homogeneous products
and reduced in the complete quotient, with all source coefficients kept.

## 3. Primitive sections give relative residual divisors

Let A be an invertible sheaf as above and f in H0(C,A) reduce to a nonzero
section on C_k. If its fibre degree is a>=0 and its generic section is also
nonzero, its zero scheme Z(f) is an effective Cartier divisor with no
vertical component. More explicitly, in a local trivialization the
defining function is a nonzerodivisor, and its residue is a nonzerodivisor
on the integral special fibre. If pi*x=f*y, reduction modulo pi forces
y=pi*y1, whence x=f*y1. This proves that the local quotient by f has no
pi-torsion and hence is R-flat. Its fibres are zero-dimensional; properness
and quasi-finiteness give finiteness. It is therefore finite flat, of the
fibre degree a. The equivalent relative-Cartier/finite-flat criterion is
Stacks 0B9D.

In particular, if D1,D2 are relative effective degree-eight divisors, then
A=L(-D1-D2) has fibre degree eight. A primitive vector in the complete
free module H0(A) is nonzero after reduction by (3). Its zero scheme as a
section of A is a relative effective degree-eight divisor D3. Viewed as a
section of L its zero divisor is exactly

    div_0,L(f)=D1+D2+D3.                                 (6)

This is an equality of Cartier divisors, with additive multiplicities.
After using ell^6 to view f as a rational function it becomes

    div(f)=D1+D2+D3-3D0.                                 (7)

The rational function in (7) is the homogeneous sextic f divided by ell^6;
it is not a sextic polynomial regarded as an affine function without its
denominator. A first normalized basis row is a valid deterministic choice
of f if its unit pivot proves primitivity. No random-genericity assertion
or avoidance of prescribed support is needed for this coefficient model.

## 4. Relative Product and full Colon

Product(S,T) always means the R-span of ALL products of basis elements,
using the complete multiplication map. For a target submodule B subset V2
and a testing module T subset V, define

    Colon(T,B)={s in V: s*t belongs to B for EVERY t in T}. (8)

Testing a full basis of T is equivalent to testing every t. Its linear
constraints use the full quotient V2/B. If B is saturated, an integral
equation matrix with a complete independent row basis describes that
quotient. No early rank cutoff replaces omitted products or constraints.

The geometric reason for division is the following local sheaf statement.
If global sections of A(-E) generate that invertible sheaf, their local
coefficients after removing E generate the unit ideal. Requiring every
product with these sections to lie in the ideal of E+G therefore forces
the other factor to lie in the ideal of G. Conversely that divisibility
clearly suffices. This proves the full colon identity as an equality of
integral section modules, not merely after tensoring with F. On a field it
is Khuri-Makdisi Algorithm 2.3. Cartier ideals handle all multiplicities.

For D1,D2 of degree eight, (4) gives

    M=Product(W_D1,W_D2)=H0(2L-D1-D2), rank(M)=30.         (9)

The complete space V generates L. Applying (8) gives

    U=Colon(V,M)=H0(L-D1-D2), rank(U)=6.                  (10)

The whole constraint map on the rank22 ambient V has rank16 on both
generic and residue fibres. This is true also when D1=D2 or they meet.

Choose primitive f in U as in section 3. Multiplication gives the saturated
rank22 module

    fV=H0(2L-D1-D2-D3) subset V2.                        (11)

The line bundle L-D1-D2 has degree eight and is generated by U. Therefore

    W_D3=Colon(U,fV)=H0(L-D3), rank(W_D3)=14.             (12)

The final whole constraint map on V has rank8 on both fibres. These exact
ranks are RR consequences on ACTUAL divisor spaces. They are not guessed
from dimensions of matrices with no geometric provenance. Equations
(7),(9)-(12) prove the universal addflip rule

    x_D3= -x_D1-x_D2.                                    (13)

The fixed rank sequence is 14,14 ->30 ->6 ->22 ->14, with constraint
ranks16 and8. Every output is again an actual degree-eight relative
effective divisor, so the argument can be iterated without a new genericity
assumption. Zero and inverses use the fixed zero representative D0:
addflip(D,D0) represents -x_D. Ordinary addition is two addflips. Any fixed
signed graph labelled a0=0,a1=1 and a_s=-(a_left+a_right) therefore represents
a_s*x_D at EVERY node.

## 5. Complete point embedding without splitting the line divisor

Let W and P be ANY sections of C/R, and require that ell contain W
identically. A concrete exact construction normalizes a unit coordinate
w_j of W to one, chooses k!=j, and uses ell=X_k-w_k X_j. It is primitive,
vanishes identically at W, and is nonzero on every quartic fibre. Thus
D0 contains W and D=D0+P-W is a relative effective divisor of degree eight.
This remains true for P=W and for two distinct sections with the same
reduction: first subtract the effective section W from D0, then add P.

In the complete polynomial modules set

    w0=ell^2 A4=H0(L-D0),                   rank14,
    U_P=ker(ev_P:A6->R)=H0(L-P),             rank21,
    U_W=ker(ev_W:A6->R)=H0(L-W),             rank21.        (14)

An evaluation map uses a chosen unit trivialization of O_C(6) at its
section. Changing that trivialization scales the functional by a unit and
does not change its kernel. A primitive normalized projective point supplies
such a trivialization; at least one sixth-power coordinate evaluates to a
unit, so the evaluation is surjective even at coincident reductions.

The degrees in the product are 16 and23, hence (4) applies:

    B_P=Product(w0,U_P)=H0(2L-D0-P),         rank37.       (15)

As U_W generates L-W, the full relative colon lemma yields

    Colon(U_W,B_P)=H0(L-D0-P+W)=W_(D0+P-W), rank14.       (16)

Thus this exact construction represents [P-W], with a rank8 constraint
map. It does not require factoring H, resolving intersections, or selecting
individual points of its nonsplit support. If P=W, (16) gives w0 exactly.
The actual W and P must be the source-defined sections; checking only
their approximate curve equations would not identify those global classes.

## 6. No-loss integral linear algebra and the finite certificate

Here is the elementary form of Mascot Theorem 2.23 that is sufficient.
Let A:R^n->R^m be an EXACT integral matrix and suppose

    rank_F(A)=rank_k(A mod pi)=r.                         (17)

After row/column permutations let a unit r-by-r block be B, and write
A=[B C; D E]. The exact rank condition gives E=D B^-1 C. Hence the full
integral kernel is

    {(-B^-1 C*y,y): y in R^(n-r)}.                       (18)

Its displayed basis has an identity block and is saturated. The image is
also a direct summand, generated by the selected columns. Every operation
in (18) divides only by a unit. If the entries of A are known modulo pi^N,
the output is therefore the reduction of the EXACT integral kernel modulo
pi^N, for every N>=1, with no precision loss. This also proves independence
of arbitrary lifts of the recorded residues that come from the same exact
matrix. A matrix with correct residues but no certified exact rank is not
covered by this assertion.

For all operations in sections 4-5, the exact matrix is constructed from
actual integral sections. The complete RR identities on both fibres prove
(17). The recorded unit minor confirms the corresponding pivot chart and
allows the finite computation in R/pi^N. Quotient modules are free by
section 2. A chosen primitive f also lifts: use the same unit-pivot kernel
basis construction on the exact matrix, then choose the same normalized
row as in the finite record. It is an actual integral section, not an
arbitrary coefficient lift of an approximate solution. This gives an
induction from the exact point embeddings to every node of the graph.

The finite certificate must allow reconstruction of EVERY coefficient of
the full product maps and colon constraints, together with complete bases,
selected minors/unit inverses and containments. Deterministic reconstruction
from complete inputs is permitted; replacing the matrix by a favorable
submatrix is not. The checker independently reconstructs those maps. The
universal argument supplies the exact upper rank; the finite unit minors
and complete identities confirm that the selected realization follows it.

The endpoint is thus the reduction of an ACTUAL class in J(R), including
all of its digits modulo pi^N. It is not a reconstruction of its exact
coordinates over the global number field. Nor does a finite output
represent a unique point of J(R); it identifies the required congruence
class of the exact point fixed by the input divisor and signed graph.

## 7. Equality is a separate field operation

Over a field, let D,E be effective degree-eight divisors. Choose nonzero
f in W_D, with div_0,L(f)=D+D' and deg(D')=16. Since W_D generates L-D,
the full colon computation gives

    S={s in V: s W_D subset f W_E}=H0(L-D'-E).           (19)

This is the degree-zero space associated to D-E, under the trivialization
provided by f. It is nonzero exactly when D and E are linearly equivalent,
and then has dimension one. For any nonzero s in S,

    div(s/f)=E-D.                                        (20)

The conclusion uses proper geometric integrality: a nonzero section of a
degree-zero line bundle has zero divisor of degree zero and hence nowhere
vanishes. Its scalar ambiguity lies in the base field. This is the whole
field equality test, including both its positive principal-divisor witness
and its negative dimension-zero alternative, as in KM Algorithm 4.1.

FP323 applies (19) ONLY OVER k=F29, comparing each terminal effective
divisor with D0. The expected special equality dimension one is supported
independently by C280's group order39069, but is also computed and checked.
It does NOT imply that (19) has dimension one over Q29 or modulo29^8.
Indeed for the generally nonzero formal class 39069[P-W], the generic
degree-zero space can be zero even though the special one is one-dimensional.
The matrix of this equality test then violates (17). Nothing in this proof
applies the no-loss lemma to that rank-jumping equality computation.

## 8. Application to the exact four original labels

The actual inputs are EACH original C273 curve C_i over its OWN
K_i=Q(delta_i), delta_i^2=-7, and BOTH labelled embeddings at29. The finite
labels are

    (0,29,14), (0,29,15), (1,29,14), (1,29,15).           (21)

C280 supplies the actual smooth proper integral models at these places;
its source C279 retains the complete equations and smoothness witnesses.
C277 fixes the original W_i. C317/C403 fix the SAME ordered original
classes [P-W],[R-W],[v0-W],[v1-W]. The accepted T253/T254 sources identify
only the UNORDERED pair {v0,v1}={U,V}; no individual historical U/V label
is inferred. The four classes form the same subgroup after a simultaneous
permutation of the last two columns. The actual T323 order is literally
P,R,v0,v1 at BOTH places of a fixed model, with the source-recorded class
permutation under conjugation. No local reordering may change a column.

At a label r, the simple residue root delta_i=r has a unique lift in Z29:
the derivative 2r is a29-unit. All rational/K_i expressions must be evaluated
with enough extra root precision for any denominator removed in local
normalization. Original projective points are normalized by an ACTUAL
unit-coordinate chart, after clearing their common minimum valuation.
Their exact source identity on C_i and the exact expression for ell prove
that the modular data specialize the intended sections and line. Finite
checks of the normalized points, denominators, ell, quotient relations and
source conjugation are required but do not replace that identification.

Apply sections 1-6 with pi=29,N=8, and the fixed positive integer
m=39069. For every one of the sixteen label/class pairs, a complete signed
chain beginning with w0 and (16), ending with integer label +39069, has
terminal module representing modulo29^8 the ACTUAL local class

    39069[P_i-W_i], 39069[R_i-W_i],
    39069[v0_i-W_i], 39069[v1_i-W_i],                    (22)

as appropriate to its own label and column. The same global divisor is
used at both places. No conjugate label substitutes for an independently
computed and checked graph; whole conjugacy is an additional consistency
condition on equations, points, embeddings and all graph spaces.

C280 gives #Jbar_i(F29)=39069 at all four labels. Thus every class (22)
reduces to zero. The full field tests (19)-(20) independently verify all
sixteen reductions. The identity39069=29*1347+6 also shows that m is a
29-unit, although that fact is not needed for class multiplication itself.

The selected pilot is the ENTIRE label(0,29,14), ALL FOUR full chains at
N=8 and their final field equality tests. The full endpoint is ALL FOUR
labels/ALL SIXTEEN chains and retains that entire pilot projection. A
successful pilot, some successful chains, or a partial rank witness is
not the stated full application. No target result is asserted here.

## 9. Evidence boundary, inherited scope, and the next dependency

The finite identities, unit inverses, whole reconstructed matrices, graph
labels, field equality kernels and paired/projection comparisons are the
separate prospective E2 endpoint. The quantified module/divisor identities
and their interpretation as reductions of the exact local classes are this
working E1 theorem. Neither a hash nor agreement of two programs replaces
the mathematical source assumptions or the universal argument.

This application incorporates ALL144 complete inherited statement AND scope
rows bound by input.json. In particular original-model/own-field maps,
closed and signed divisors, all-place full Selmer and Kummer distinctions,
earlier finite ranges and conditional hypotheses are preserved verbatim in
that ledger. C403's rank4, finite odd indices and all2-power quotient
isomorphisms remain whole; C410's complete L9W and constant-times-cube
criterion remain whole; C417/C418's finite bank and exact descent criterion
remain whole; C419/C420's entire four-label prime67 census and unchanged
cyclic torsion bound remain whole; and C421's universal and actual A-E
statements remain whole. These reminders neither strengthen nor narrow
any inherited clause. Global torsion is still cyclic of unknown order1or3.

T144's earlier arithmetic, T316's complete L9W bases and T319's dyadic
section/jet calculations do not instantiate the present prime29 class
arithmetic. Their exact scopes remain unchanged. The new finite application
is all16 actual graphs; the no-loss argument is an application of the
stated source principles, not a claim to a new abstract group law.

The next required node is translated degree-three extraction with the
ACTUAL class identity [E'-E0]=39069D. Only then can C421's tiny-integral
formula supply all48 logarithm entries, BOTH6x4 logarithm matrices and all
TEN W/P/R/U/V paired local tests. No one of those numerical values, ranks,
Smith exponents, derivative tests or new uniqueness conclusions is proved
by FP323 alone. No rational-point covering/census, rational-t refinement,
torsion decision, exact odd index, E3+, signature exclusion or Beal verdict
follows. E4/E5 and any Beal proof/disproof announcement remain user gates.
