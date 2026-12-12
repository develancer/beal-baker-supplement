# T306 — smooth dyadic models and the actual FULL Selmer consequence

2026-10-04 UTC. Complete conditional working E1 argument. The finite
premise FP306 is prospective until BOTH complete positive model records
pass independent verification. No search outcome, transformation, local
reduction or new rank is asserted here. Incorporate all114 WHOLE accepted
statement AND scope rows and all937 pins bound in source-applicability.md.

## 0. Falsifiers and symbolic pilot, before the proof

1. In characteristic2 the equation itself must be retained in the chart
   ideal (h,h_u,h_v). Euler's homogeneous identity has coefficient4=0
   and does not recover h from the derivatives. For example
   F=X^3Y+Y^3Z+Z^3X has all three homogeneous derivatives zero at(1,1,1),
   but F(1,1,1)=1. This point is not on the curve. In fact F is smooth:
   a projective common derivative zero has every coordinate nonzero and
   X^3Y=Y^3Z=Z^3X, so F is nonzero. On the chart Z=1, writing
   h=u^3v+v^3+u and p=h_u=u^2v+1, the exact identity is
   1=u^6 h+(u^7+u^4v^2+u^2v+1)p. Cyclic permutation covers the other
   charts. This is an unrelated symbolic control, not a target model.
2. Put a=u^2+u+1 and h=a^2+va over F2. The equations h=h_u=h_v=0
   hold at v=0 and either F4 root of a, although h_v=a has no F2 root.
   Absence of F2-rational singular points does not certify geometric
   smoothness. A full polynomial unit identity does.
3. A singular matrix changes the generic object; det A must be nonzero.
   Conversely A need not be unimodular over Z2: diag(2,1,1) is an allowed
   generic projective change. Wrong transpose, scalar direction or own
   embedding invalidates the required polynomial identity or integrality.
4. For omega=(1+delta)/2, omega has valuation at least1 at omega=0 and
   is a unit at omega=1. Thus omega/2 is integral at the first place and
   nonintegral at the second. An abstract conjugacy does not license
   choosing the more favorable place. Exact coefficient cancellation
   must be checked; zero has no finite valuation.
5. Nonzero primitive reduction and all three charts are mandatory.
   Dropping a chart can hide a singular point at infinity. An empty
   chart is legitimate and can have a unit identity using h alone.
6. A singular special plane equation does not prove bad reduction of its
   Jacobian. A good special curve may also be hyperelliptic and admit no
   smooth plane quartic model in that integral presentation. Exhausting
   the selected matrix bank proves no global nonexistence of models.
7. A rank-three image cannot lie in a dimension-two local image. This
   excludes the WHOLE proposed fourspace only when it equals T0; it
   does not exclude every vector in it. Smaller spaces need not extend
   to any of the three recorded fourspaces.

The pilot here is these hand identities and implications. No actual
coefficient valuation, transformed quartic or target matrix rank is run.

## 1. Exact actual inputs and full finite premise

For EACH i=0,1 use the actual original-t C273 smooth geometrically integral
canonical plane quartic C_i:F_i=0 over its OWN K_i=Q(delta_i),delta_i^2=-7,
with its actual Jacobian J_i, original parameter map and rational W_i.
The complete15-term source is
artifacts/m2/t239-genus3-small-model-v1/runs/v8/checker-result/certificate.json,
models[i].equation, with its entire forward/inverse maps and smoothness
witnesses. The coefficient convention is an exact rational pair a+b*delta.
The source bytes and own orientation are fixed; no numerical equation is
substituted. The selected completions are model0p20 and model1p21, both Q2,
with the ORIGINAL omega=(1+delta)/2 having residues0 and1 respectively.
These are checked against the accepted T288 physical contraction records.

FP306 requires BOTH indexed records. For each it supplies an integer
3-by3 matrix A_i with det A_i!=0, an integer s_i, and the full exact
homogeneous polynomial

    H_i(X)=2^(s_i) F_i(A_i X),                         (1)

where coordinates are COLUMNS: old coordinates=A_i*new coordinates.
The equality is in K_i[X,Y,Z], not just modulo2 or at sampled points.
Negative s_i is allowed. Every coefficient of H_i must be integral at
the fixed own completion; its reduction h_i is nonzero. Zero coefficients
are distinguished from nonzero coefficients with finite signed valuations.
The reduction is homogeneous of degree4 and uses the SAME own embedding.

For each j=0,1,2 put the j-th projective coordinate equal to1, and order
the other two coordinates increasingly as u,v. If h_ij is the resulting
polynomial over F2, FP306 supplies three finite polynomials a_ij,b_ij,c_ij
whose exact product identity is

    a_ij*h_ij+b_ij*(h_ij)_u+c_ij*(h_ij)_v=1.          (2)

There are SIX identities, not one successful chart or one model. All
source coefficients, transformed coefficients, place associations and
identities are independently reconstructed or multiplied out; a native
pass flag is not the finite premise. Operational wire keys are defined
by the root-owned interface; statement-e2.txt records their mathematical
meaning without adding undisclosed output requirements.

## 2. Universal smooth-model certificate

Let R be a complete DVR with fraction field k and residue field F2.
Let F be a homogeneous quartic over k whose projective curve is smooth
and geometrically integral. For ANY A in GL3(k) and lambda in k*, suppose
H=lambda F(A X) belongs to R[X,Y,Z], has nonzero reduction h, and all
three reduced affine charts satisfy (2). Then

    calC=Proj(R[X,Y,Z]/(H))                           (3)

is a smooth projective curve over R, with geometrically integral fibres,
and generic fibre isomorphic to C:F=0 by [X]|->[A X].

First, the generic identification follows from det A and lambda being
nonzero. It is a projective linear isomorphism over k and identifies
the ACTUAL generic curves and their Jacobians. It is not required to
extend to an automorphism of projective space over R.

Second, primitivity makes (3) flat. On any standard affine chart the
nonzero reduction of its defining polynomial follows from homogeneity:
dehomogenization is injective on the homogeneous degree4 coefficient
space. If pi*f=H_chart*g in R[u,v], reduction modulo pi gives
0=h_chart*gbar in the domain F2[u,v]. Hence gbar=0; write g=pi*g1 and
cancel pi to obtain f=H_chart*g1. Thus the quotient has no pi-torsion.
A torsion-free module over a DVR is flat. This argument also allows a
constant nonzero reduced chart and never divides by a nonunit coefficient.

Third, the identities (2) persist over every extension of F2. They exclude
every geometric common zero of h,h_u,h_v in each affine chart. The
hypersurface Jacobian criterion therefore makes the entire special
fibre smooth. No inference from a finite rational-point census is used.
The three charts cover projective space, including all infinity points.

The nonzero homogeneous quartic defines a projective curve after every
algebraic residue extension. A repeated positive-degree factor would
give a nonsmooth component; two distinct positive-degree projective plane
components meet and give a nonsmooth intersection. Smoothness therefore
implies geometric integrality. Its genus is(4-1)(4-2)/2=3. The generic
fibre already has the same properties by hypothesis. Finite presentation,
flatness and geometrically smooth fibres imply that calC->Spec R is
smooth. It is projective, hence proper. All these assertions apply in
residue characteristic2; the equation h in (2) is essential.

Apply this lemma separately to (1) for i=0,1, R=Z2 and k=Q2. Every
original map on C_i is transported through the exact generic isomorphism;
in particular the original t remains the same morphism on the same
generic curve. This calculation does not relabel a fibre or change the
octad/bitangent field embeddings used by the older descent maps.

## 3. The actual Jacobian and its component group

The generic rational point A_i^(-1)W_i extends uniquely to a section of
calC_i over the DVR by properness. Thus the pointed Picard description
uses the SAME actual W_i, not a newly chosen point. Theorem8.1 and the
smooth-family discussion on pp27–28 of Milne, Jacobian Varieties,
corrected author version2021-06-12, give an abelian scheme

    calJ_i=Pic^0_(calC_i/Z2),                         (4)

whose formation commutes with base change and whose generic fibre is
the ACTUAL J_i over its own completion. This is the same source
application already justified in T243 and T267; no residue-odd
hypothesis enters it. An abelian scheme over a DVR is the Neron model
of its generic fibre. Its geometric special fibre is connected, so

    Phi_i=0.                                        (5)

In particular its component group over F4 and its marked torsion
specialization are zero. No separate regular-model graph, component
group calculation or torsion marking is necessary after (5). The proof
does not use a converse from good Jacobian reduction to a smooth plane
quartic model.

## 4. C391 and the SAME local image on ALL classes

Use the ENTIRE accepted C391 statement and scope. At each selected own
single8 place, calW_i=J_i(k)/2J_i(k) has obstruction kernel calW_i^0 of
dimension3. The actual complete bitangent scalar-square image is

    I_i=epsilon_i(calW_i^0).

C391 constructs the nonzero rational four-star torsion t_i and proves
the exact marked criterion

    dim I_i=2 iff tbar_i belongs to(tau-1)Phi_i(F4),
    dim I_i=3 otherwise.                             (6)

It excludes the alternate cohomological lift using the SAME P-W class.
Consequently (5) satisfies the first branch of (6), giving

    dim I_i=2                                       (7)

for EACH model. This is an actual image-dimension conclusion on ALL
calW_i^0, not a rank of a sampled boundary span. No single8 injection or
rank-two sample saturation is assumed. Neither image coordinates nor
a generating list for I_i is produced by this theorem.

Let Sel_i be the FULL usual all-place Sel2(J_i/K_i), T_i=Sel_i intersect
ker O_i, and T0_i its accepted injective image in the SAME eleven
coordinates. The accepted ALL-local comparison C377/C385/C386/C389 gives

    M_i(T0_i) subset I_i,                            (8)

where M_i is the COMPLETE original single8 map with physical factors
[0,2,6] and ONE common ground scalar quotient. Every class in T_i is
covered, not only global point classes or the boundary subgroup. The
coordinate change in (1) proves an intrinsic good-reduction statement
for this same Jacobian; it does not replace M_i or epsilon_i by maps
belonging to a different arithmetic model.

## 5. Exact accepted ranks and the whole-space exclusion

C388/C389 retain the prior bound1<=dim T0_i<=4. If dim T0_i=4, it equals
one of the THREE original spaces indexed20957,55131,77470, with packed
row bases shown below. Their single8 image columns and image_rank=3 are
literal accepted data, read separately in BOTH models from T299's whole
full-checker certificate. The exact locator is

    models[i].records[index].source_record.source_record.local_images

where records is selected by its original index, and local_images by
ground_label=p20 for model0, p21 for model1. Use image_rank, not the
possibly larger augmented_rank, and do not substitute the other place.

| Original index | Original four rows | Four single8 image columns | Rank |
| --- | --- | --- | --- |
|20957|[1656,164,698,576]|[0,2380273664,2159088550,11676942336]|3|
|55131|[1656,542,930,576]|[0,223415206,817433510,11676942336]|3|
|77470|[1656,774,280,576]|[0,3176731558,2953320448,11676942336]|3|

The same displayed rows occur in the two separately bound own-place
records. Their other-place ranks are not being asserted equal. These
are readings of prior exact evidence, not new rank computations, and
the whole source statements, fields, maps and certificate are retained.

If dim T0_i were4, its equal candidate H would satisfy M_i(H) subset I_i
by (8). The left side has dimension3 while (7) gives dimension2, a
contradiction. Hence, upon the ENTIRE FP306 finite premise,

    1<=dim T_i=dim T0_i<=3,
    4<=rank J_i(K_i)<=dim Sel_i=3+dim T0_i<=6           (9)

for BOTH own models. The lower bounds and direct-sum formula are the
unchanged accepted premises. No smaller-space extension property is
needed: the argument only considers a putative dimension-four T0.
It rejects each whole candidate as T0, not all of its individual vectors.
The accepted known line1656 and all its other-place associations remain.

## 6. Discovery bank and evidence limits

For a rank-three Z2-lattice L, intermediate lattices
2L strictly contained in L' strictly contained in L correspond exactly
to nonzero proper subspaces of L/2L=F2^3. There are seven lines and seven
planes. Choosing integer bases produces the14 prescribed children.
Ordered paths of lengths0,1,2,3 give1+14+196+2744=2955 possible paths
per model before deduplication. This describes only the selected finite
discovery bank. A path can be repeated or cached without changing the
mathematical validity of a positive identity (1)--(2).

An invertible exact candidate and BOTH complete certificates suffice;
no search-completeness theorem about all good models is required. A
one-model pilot, finite bank exhaustion or timeout does not establish
FP306 and proves neither bad reduction nor failure of the universal
smooth-model lemma. It changes no accepted bound. The statements here
are conditional until the full finite premise is supplied. FP302 and
FP304 keep their original unfulfilled numerical endpoints.

ALL114 inherited statements AND scopes remain whole: EVERY-S/full
Pic-H2-Brauer/cohomology/ideal-unit, absolute versus supported groups,
ALL local/global Kummer and FULL usual all-place Selmer, original maps
and EVERY fibre/extension, signed primitive nonzero inputs, ALL SIX
systems, BOTH norms of the SAME element, reverse-Fermat-FIRST, ANY
equipped/radical presentation, permitted signed/zero coordinates,
proper b6/BOTH traces, local7 branches with separate zero, SAME embedding
and EVERY height. S* remains complex plus EXACTLY five ground primes
above210 and ALL twelve octad primes. T264 retains
0<abs(z)<=200000 and0<abs(x^5)<2abs(z)^7. No arbitrary-extension bound,
exact rank, global realization, GRH, formal E3+, signature/Fermat
exclusion or Beal verdict follows. The finite certificate is separate
E2; the complete geometric and FULL-Selmer consequence is working E1.
