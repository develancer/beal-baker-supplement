# The first sextic and its specialization at 3

The section numbers below identify mathematical derivations and the matching finite certificates. Identifiers beginning with C are cross-references. The index gives their section numbers. Each computation is accompanied by the argument relating its finite output to the stated domain.

<a id="s154"></a>

## 154. Class1 local image

Statements and finite conclusions

**C133.** Fix theta with theta^2+theta+9=0 in E=Q(theta), and set phi(T)=15T^7-35T^6+21T^5. For every signed x,y,z in Z and r in Q with xyz!=0, gcd(|x|,|y|,|z|)=1, x^5+y^3=z^7 and phi(r)=x^5/z^7, put w=rz, A=z^2+wz-3w^2, B=-wz-w^2 and beta=A+Btheta. A rational pair(u,v)!=(0,0) with beta=(u+vtheta)^3 exists. Every such pair has w,u,v in Z, v!=0, gcd(|z|,|w|)=gcd(|u|,|v|)=1, z congruent to w and nonzero modulo3, u congruent to2 modulo3 and v congruent to1 modulo3. Put S=(z+w)^2+3w^2, X=u/v and Y=S/v^3. Then S>0, X and Y are nonzero rationals on Y^2=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057; v3(X)=v3(Y)=0 and (X,Y) is congruent to(2,1) modulo3. Also v5(S)=0 and v5(Y)=-3*v5(v) belongs to{0,-3,-6,...}, with vp(p)=1. Finally r is a3-adic unit congruent to1 modulo3, 3 does not divide x and 3 divides y. The conclusion is conditional on the stated rational root and asserts neither root existence nor root exclusion or emptiness of this locus on the first sextic.

### Proof

#### T154 — local restrictions on every first-class image

2026-09-20. Complete working argument for C133, target E1.
Direct accepted premises: C110 and C132. Their exact proof/index
bytes are identified in input-pins.json. No new external theorem is used.

##### Exact statement

Fix theta with theta^2+theta+9=0 in E=Q(theta), and set phi(T)=15T^7-35T^6+21T^5. For every signed x,y,z in Z and r in Q with xyz!=0, gcd(|x|,|y|,|z|)=1, x^5+y^3=z^7 and phi(r)=x^5/z^7, put w=rz, A=z^2+wz-3w^2, B=-wz-w^2 and beta=A+Btheta. A rational pair(u,v)!=(0,0) with beta=(u+vtheta)^3 exists. Every such pair has w,u,v in Z, v!=0, gcd(|z|,|w|)=gcd(|u|,|v|)=1, z congruent to w and nonzero modulo3, u congruent to2 modulo3 and v congruent to1 modulo3. Put S=(z+w)^2+3w^2, X=u/v and Y=S/v^3. Then S>0, X and Y are nonzero rationals on Y^2=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057; v3(X)=v3(Y)=0 and (X,Y) is congruent to(2,1) modulo3. Also v5(S)=0 and v5(Y)=-3*v5(v) belongs to{0,-3,-6,...}, with vp(p)=1. Finally r is a3-adic unit congruent to1 modulo3, 3 does not divide x and 3 divides y. The conclusion is conditional on the stated rational root and asserts neither root existence nor root exclusion or emptiness of this locus on the first sextic.

##### 1. Premise matching and the cheap pilot

The signed, nonzero, primitive Fermat/root hypotheses are exactly those
of C110 and C132. C110 gives r!=0,1, 3 not dividing z and
v3(r) in{-1,0,1}. C132 gives existence of a class1 representation
and, for EVERY rational representation beta=(u+vtheta)^3, gives

    w,u,v in Z, v!=0, gcd(|z|,|w|)=gcd(|u|,|v|)=1,
    A=z^2+wz-3w^2=u^3-27uv^2+9v^3,
    B=-w(z+w)=3u^2v-3uv^2-8v^3,                         (1)
    (S/v^3)^2=(u/v)^6-6(u/v)^5+69(u/v)^4
               -38(u/v)^3+6(u/v)^2-240(u/v)+1057.     (2)

Thus w=rz is nonzero, and because z is a3-unit and w is integral,

    v3(w)=v3(r) in{0,1}.                              (3)

In particular w is NOT zero modulo9. This follows from C110 and
integrality, not merely from coprimality of z,w. It is the essential
extra information at3.

The cheap pilot checks the two factors of B modulo3. If 3 divides v,
then 3 divides w(z+w). The z+w branch would force 3|u through A;
the w branch, using (3), makes B nonzero modulo9, whereas its cubic
expression in (1) is zero modulo9. The full universal argument is
given below. For the5-part the complete square residues, obtained from
0,1,2,3,4, are respectively0,1,4,4,1. Thus2 is not a square modulo5.
These exact hand calculations supply the pilot; no numerical search
or unrecorded computation is used.

##### 2. Exclude 3 dividing v

Fix any representation in the statement. Suppose 3|v. Coprimality of
u,v makes 3 not divide u. Reduction of the second equation (1) modulo3
gives w(z+w)=0, so at least one of w and z+w is divisible by3.

If 3|z+w, then w=-z modulo3. Reducing the first equation (1) gives

    u^3 = z^2+wz = z(z+w) = 0 modulo3,

which forces 3|u, a contradiction. Consequently 3 does not divide z+w
and 3|w. By (3), write w=3a with 3 not dividing a. Since z+w is a
3-unit, B=-3a(z+w) is divisible by3 but NOT by9.

On the other hand, writing v=3b in its exact cubic expression gives

    B=9u^2 b-27u b^2-216b^3,

which is divisible by9. This contradicts the preceding conclusion.
Both branches are exhausted, so 3 does not divide v. Equivalently, the
valuation contradiction is v3(B)=1 against v3(B)>=2; no valuation of
zero is treated as a finite integer.

##### 3. Determine every residue and the 3-adic image

Modulo3, the second identity (1) now reads

    -w(z+w)=v^3,

because -8=1 modulo3. Its right side is a unit, so both w and z+w are
3-units. C110 already makes z a3-unit. There are just two nonzero
residues modulo3. If the residues of z and w differed, their sum
would be zero, contrary to the unit property of z+w. Therefore

    z=w!=0 modulo3.

Every nonzero residue has square1 modulo3. Reducing both identities
(1) with this equality gives

    u^3=z^2+wz=2 modulo3,
    v^3=-w(z+w)=-2w^2=1 modulo3.

Cubing fixes every residue modulo3, so u=2 and v=1 modulo3.
In particular u and v are both nonzero integers. Also

    S=(z+w)^2+3w^2=1 modulo3.

The actual real integer S is strictly positive: it is a sum of
nonnegative squares with positive coefficient3, and z!=0 prevents
z+w and w from vanishing simultaneously. Thus S!=0, and v!=0 was
already known before defining X=u/v and Y=S/v^3. Now all three
numerator/denominator valuations are finite, and

    v3(X)=v3(u)-v3(v)=0,
    v3(Y)=v3(S)-3v3(v)=0,
    X=2/1=2 modulo3, Y=1/1^3=1 modulo3.

The rational residues are well-defined because their denominators are
3-units. Formula (2), inherited for every witness from C132, places
these nonzero rational X,Y on exactly the first sextic in the statement.
No sign choice is imposed: v and Y may be negative in the usual real
ordering, without changing any congruence or valuation argument.

##### 4. The norm form is a5-unit

The integers z,w are primitive by C132. Suppose 5|S. If 5|w, then
S=z^2 modulo5 forces 5|z, contradicting gcd(|z|,|w|)=1. Otherwise
w is invertible modulo5, and dividing S=0 by w^2 gives

    (z/w+1)^2=-3=2 modulo5.

The complete square residues listed in Section1 are{0,1,4}, so this is
impossible. Hence 5 does not divide S, and S!=0 gives v5(S)=0.
Since v is a nonzero integer, v5(v) is a finite nonnegative integer.
Applying the valuation to the exact class1 normalization yields

    v5(Y)=v5(S)-3v5(v)=-3v5(v) in{0,-3,-6,...}.

In particular v5(Y)<=0. This does not claim 5 does not divide v:
arbitrarily large powers of5 in v remain allowed by the conclusion.
The reasoning concerns the numerator norm form S, so possible
cancellation in a displayed fraction cannot alter the valuation identity.

##### 5. Consequences for the original solution and quantifiers

Because r=w/z with both entries 3-units and the same residue,
r is a3-adic unit and r=1 modulo3. Polynomial evaluation on 3-adic
integers commutes with reduction, so phi(r)=phi(1)=1 modulo3.
Thus x^5/z^7=1 modulo3. Since z is a3-unit, x is a3-unit too.
The equation gives y^3=z^7-x^5=0 modulo3, hence 3|y.

Every step began with an arbitrary class1 witness, and C132 supplies
at least one for every tuple satisfying the root hypothesis. No
existential-to-universal replacement is used. All signs are permitted.
The original rational u,v are proved integral by C132 before any
integer divisibility argument; no original rational denominator or
coordinate at infinity is silently discarded. C132 excludes v=0
for this particular Fermat image before (2) or any affine division.

##### 6. Falsifiers, boundaries and scope

The preflight fixed the falsifiers before proof. If the bound (3) is
dropped, the residue tuple(z,w,u,v)=(1,0,1,0) modulo9 satisfies both
coefficient congruences and the remaining primitive residue guards,
but has v=0 modulo3. Zero here denotes a residue class, not an assertion
that an actual integer v must vanish. Thus the omitted bound is material.
This is not an in-domain Fermat solution or a counterexample to C133.

Removing primitivity from the isolated5-adic norm assertion allows
z=w=5, where S=10^2+3*5^2=175 is divisible by5. This does not extend
that isolated fixture to the full Fermat/root hypotheses. The excluded
v=0 case would make both fractions undefined; u=0 and S=0 are ruled
out before their finite valuations are taken. Signed values, negative
rational valuations at5 and arbitrary coordinate heights are covered.

C133 gives necessary conditions for the actual first-class image.
It does not prove that the displayed locus has no rational points.
A later global theorem excluding all affine points satisfying these
local conditions would close this rational-root branch, but no such
theorem, first-sextic rank/basis/saturation/sieve computation or source
Lemma6.8 is assumed here. Other degree7/(3,4) branches also remain.

This is a complete E1 working argument relative to accepted C110/C132.
The independent semantic review checks this proof; it is not a second
independent proof of the universal accepted antecedents. There is no
E2/E3 promotion, formal-kernel claim, E4/E5 or Beal conclusion.

<a id="s155"></a>

## 155. First sextic normalization

Statements and finite conclusions

**C134.** Let f(X)=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057 over Q. Then f is squarefree, and the smooth projective completion C of Y^2=f(X) is geometrically integral of genus2. In the reciprocal chart t=1/X,s=Y/X^3 its equation is s^2=1-6t+69t^2-38t^3+6t^4-240t^5+1057t^6, and the complete infinity fiber consists of the two distinct rational smooth points I+=(0,1),I-=(0,-1). The set S*={I+,I-,(1/2,245/8),(1/2,-245/8),(3,65),(3,-65)} consists of six distinct rational points; f(1/2)=60025/64 and f(3)=4225. The displayed pairs(1/2,+/-245/2) instead have residual Y^2-f(X)=900375/64 and are not points on C. Set (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4). Each Ui is monic separable of degree2, deg(Vi)<2 and Ui divides f-Vi^2. Consequently the graph Ui(X)=0,Y=Vi(X) defines a rational effective degree2 divisor Ei, and with m=I++I- the class Di=[Ei-m] belongs to Jac(C)(Q). E3=(1/2,245/8)+(3,65). For every P in C(Qbar), including the infinity points, the degree-zero divisor identities [P-I+]=[P+I--m] and [P-I-]=[P+I+-m] hold in Pic^0(C_Qbar). In contrast P+I_opp-(I+-I-) has degree2 for either choice of I_opp, so the displayed difference baseline cannot represent that degree-zero class as written. These conclusions validate only the fixed geometric inputs and explicit convention; they assert neither that S*=C(Q), nor rank, independence, a basis, index, source coset coverage, a global valuation theorem or a Fermat/root exclusion.

### Proof

#### T155 — first-sextic points and degree-zero conventions

2026-09-20. Complete working argument for C134, target E1.
All polynomial and coordinate calculations are exact. The finite certificates
support the geometry below; they do not certify any global rank or sieve.

##### Exact statement

Let f(X)=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057 over Q. Then f is squarefree, and the smooth projective completion C of Y^2=f(X) is geometrically integral of genus2. In the reciprocal chart t=1/X,s=Y/X^3 its equation is s^2=1-6t+69t^2-38t^3+6t^4-240t^5+1057t^6, and the complete infinity fiber consists of the two distinct rational smooth points I+=(0,1),I-=(0,-1). The set S*={I+,I-,(1/2,245/8),(1/2,-245/8),(3,65),(3,-65)} consists of six distinct rational points; f(1/2)=60025/64 and f(3)=4225. The displayed pairs(1/2,+/-245/2) instead have residual Y^2-f(X)=900375/64 and are not points on C. Set (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4). Each Ui is monic separable of degree2, deg(Vi)<2 and Ui divides f-Vi^2. Consequently the graph Ui(X)=0,Y=Vi(X) defines a rational effective degree2 divisor Ei, and with m=I++I- the class Di=[Ei-m] belongs to Jac(C)(Q). E3=(1/2,245/8)+(3,65). For every P in C(Qbar), including the infinity points, the degree-zero divisor identities [P-I+]=[P+I--m] and [P-I-]=[P+I+-m] hold in Pic^0(C_Qbar). In contrast P+I_opp-(I+-I-) has degree2 for either choice of I_opp, so the displayed difference baseline cannot represent that degree-zero class as written. These conclusions validate only the fixed geometric inputs and explicit convention; they assert neither that S*=C(Q), nor rank, independence, a basis, index, source coset coverage, a global valuation theorem or a Fermat/root exclusion.

##### 1. Source identity and what is being tested

The independently checked source locators are equation(45), p19,
Lemma6.6, pp20-21, Lemma6.7, p21 and the proof of Lemma6.8, p22,
in the Dahmen-Siksek July2024 author working paper. Fresh author-URL
bytes on2026-09-20 match the archived PDF hash exactly; sources.md gives
retrieval/version limits and the source-standard references.
The model f and all three U,V pairs are transcribed without change.
The source's two printed half-abscissa points and its difference baseline
are inputs to test, not assumptions used to force a successful conclusion.

The development pilot derived the fixed fiber, all exact quotients and
a Bezout certificate. The independent checker reconstructs arithmetic
using Fraction polynomial operations instead of Sympy. Final run and
source bindings are indexed in verification.md. This text supplies the
universal smooth-completion, divisor and scope reasoning.

##### 2. Squarefreeness, the complete infinity fiber and genus

Put
 A=12X^4+36X^3+450X^2+2532X+14760,
 B=-2X^5-4X^4-105X^3-689X^2-3574X+693.
Exact coefficient multiplication gives

    A*f+B*f'=15435000.                                (1)

This nonzero constant proves gcd(f,f')=1 over Q and over Qbar. Thus f
has six distinct geometric roots. Its valuation at every such root is1,
so f is not a square in Qbar(X). Therefore Y^2-f is irreducible over
Qbar(X); the affine curve and its smooth completion are geometrically
integral, and projection by X has degree2.

The affine Jacobian criterion gives smoothness: a singular point would
have 2Y=0 and f'(X)=0 as well as Y^2=f(X), contradicting (1).
On X!=0 change coordinates by t=1/X,s=Y/X^3. Exact multiplication gives

    s^2=Fstar(t)=1-6t+69t^2-38t^3+6t^4-240t^5+1057t^6. (2)

The inverse on t!=0 is X=1/t,Y=s/t^3. Gluing these two double-cover
charts over the two standard charts of P1 produces a finite proper
cover of P1. The second chart is smooth away from t=0 by the first
chart, and at t=0 its only points are s=1 and s=-1. Both are smooth
because the derivative with respect to s is respectively2 and-2.
Thus this glued smooth curve is the projective completion; exactly two
points lie over infinity, and both are rational. The same derivative
also makes t a local parameter there, so infinity is unramified.

Over Qbar the map X:C->P1 is separable in characteristic0. At each
simple root a of f, the equation is Y^2=(X-a)g(X) with g(a)!=0.
Here Y is a uniformizer and X-a has valuation2, giving ramification
index2. At every other finite point Y!=0, X is unramified; infinity
was just checked. There are precisely six simple ramification points.
Riemann-Hurwitz therefore gives

    2g(C)-2=2*(-2)+6=2, so g(C)=2.

The standard bridge is Stacks Project Section53.12, tag0C1B, specifically
Lemma53.12.2 and the characteristic-zero/tame formula in the section.
Its hypotheses hold: smooth proper geometrically integral curves over
Qbar, a finite generically etale degree2 map, and the six verified
ramification indices. No unverified computational genus command is used.

##### 3. Printed points and the explicit corrected fiber

Substitution gives

    f(1/2)=60025/64=(245/8)^2, f(3)=4225=65^2.

Since these values are nonzero, the two rational ordinates in each
fixed fiber are exactly the displayed positive and negative roots.
Together with I+,I- this gives the six distinct points of S*.
No height search or assertion of all rational points is involved.

For the two printed ordinates +245/2 and-245/2, instead

    (245/2)^2-f(1/2)=900375/64 !=0.

Thus those two printed pairs are not on this model. We explicitly
replace their ordinates by +/-245/8 only in our newly defined S*.
We do not silently substitute S* into the source's global coset claim.
In particular this arithmetic does not certify that the author's sieve
used the corrected inputs or that the intended Lemma6.7 holds for S*.

##### 4. The three degree2 divisors under an explicit convention

For each source pair in the statement, f-V_i^2=U_i Q_i, where

    Q1=X^4-5X^3+(200/3)X^2+(46/3)X-1036/3,
    Q2=X^4-5X^3+90X^2-78X+2268,
    Q3=X^4-(5/2)X^3+(235/4)X^2+(1371/8)X+2629/8.

These are complete polynomial identities, not evaluations on a sample.
The discriminants of U1,U2,U3 are respectively35/3,105,25/4, all
nonzero. Their degree is2 and they are monic; the V_i degrees are
respectively1,0,1, hence below2.

Over Qbar let a,b be the two distinct roots of U_i. The quotient
identity gives f(a)=V_i(a)^2 and f(b)=V_i(b)^2, so

    E_i=(a,V_i(a))+(b,V_i(b))

is an effective degree2 divisor on C. Distinct X-coordinates ensure
distinct support. Rational coefficients make this divisor Galois
invariant, defining it over Q even when a and b are not rational.
Subtracting the rational divisor m=I++I-, of degree2, yields the
degree-zero rational divisor class D_i in Jac(C)(Q).
This explicitly fixes our interpretation of each Mumford pair.
It does not establish the convention used by any uninspected program.

For i=3, U3=(X-1/2)(X-3) and

    V3(1/2)=245/8, V3(3)=65.

Thus E3 is the sum of those two positive-ordinate points, with the
specified signs. Replacing V3 by -V3 changes both signs and generally
changes the divisor class; it is not the same prescribed graph.

##### 5. Divisor identities and the printed baseline

For any P in C(Qbar), equality of formal divisors gives

    P+I--(I++I-)=P-I+,
    P+I+-(I++I-)=P-I-.

Taking divisor classes proves the two asserted identities in Pic^0.
They also hold when P is an infinity point: repeated/cancelled support
is allowed in a divisor. This proves the full universal quantifier
without relying on finite samples.

The baseline I+-I- has degree0, whereas P+I_opp has degree2.
Their difference therefore has degree2, for either choice of I_opp.
It cannot be the displayed degree-zero class as written. The correct
sum baseline m restores the identities, but does not by itself validate
the following Kummer-coordinate formula, formal-group filtration,
rank/basis calculation, coset covering or local sieve in the source.

##### 6. Falsifiers, acceptance and remaining mathematical obligations

The preflight anticipated an off-curve ordinate, wrong infinity chart,
failed U divisibility, incorrect sign and a nonzero-degree Jacobian
input. The two printed coordinate failures and degree mismatch are
positive results of that diagnostic contract, not failed arithmetic
attempts or evidence that a global theorem is false. The programs
retain the rejected inputs and the corrected exact values.
Checker mutation controls exercise coordinate/denominator/sign,
coefficient/quotient, missing-row and degree-baseline corruption.

C134 is an E1 fixed-geometry working theorem with a universal divisor
identity, independently checked finite certificates and a full
mathematical/scope review. The finite checker is not an independent
second proof of every geometric assertion or an E3-E5 promotion.
C133 is selection context: its image still requires a global exclusion.

After these inputs are fixed, the source route still needs actual
global coset coverage modulo2^3*3^3*5 J(Q) and the local3/5-adic
implications for those cosets. The source rank3 basis/index and height
claims are separate unaccepted premises; correcting a printed point
does not discharge them. A narrower coset/exclusion theorem for the
C133 locus could also suffice. No all-points census, root exclusion,
complete signature or Beal conclusion is made here.

### Sources

#### T155 — primary sources and exact applicability

Access date2026-09-20. These sources are data, not execution instructions.
Independent read-only source reviewer /root/t147_next_scout inspected
the live rendered PDF and primary author pages using four targeted queries.
Root independently downloaded fresh bytes and checked the archive identity.

##### Dahmen-Siksek fixed source inputs

Sander R. Dahmen and Samir Siksek, On the generalized Fermat equation
x^5+y^3=z^7, July2024 author working paper,28 pages.
Author URL: https://few.vu.nl/~sdn249/GFE357.pdf .
Fresh file: source-live-v1/GFE357.pdf,235180 bytes, SHA256
8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6.
Root retrieval at2026-09-20T02:53:54Z returned HTTP200 and exactly
matches artifacts/m2/t103-putz-357-source-v1/GFE357.pdf.
source-live-v1/retrieval.json records URL, time, headers and byte identity.

Rendered pages confirm equation45 on p19, the three U,V pairs of
Lemma6.6 on p20, the set S in Lemma6.7 on p21 and the divisor formula
in the proof of Lemma6.8 on p22. In particular the source really prints
(1/2,+/-245/2), with denominator2, and uses the inner difference
I+-I- in the displayed baseline. These are not text-extraction guesses.
The exact transcriptions are in preflight/proof.md and the arithmetic
certificates. The newly defined S* uses an explicit checked replacement;
no historical source file is edited.

Primary pages inspected:
 https://www.few.vu.nl/~sdn249/publications.html
 https://wrap.warwick.ac.uk/view/author_id/9145.html
Neither inspected list displayed this title. The attempted personal
Siksek homepage/papers browser paths were inaccessible. This bounded
check establishes neither nonpublication nor absence of a superseding
version. No journal, DOI or later version was verified. The linked
working-paper copy and its exact bytes are the source under audit.

Lemma6.6 asserts torsion-free rank3 and a basis; Lemma6.7 asserts coset
coverage modulo2^3*3^3*5 J(Q); Lemma6.8 asserts a valuation dichotomy
for all affine rational points. Their computation-dependent assertions
remain unaccepted. The rank/index/height, sieve and formal-group inputs
must each be justified before any such assertion becomes a lab premise.
Correcting an input display is not verification of those computations.

##### Standard bridge for the genus computation

Stacks Project, Algebraic Curves, Section53.12 Riemann-Hurwitz,
tag0C1B: https://stacks.math.columbia.edu/tag/0C1B .
Primary HTML archived as source-live-v1/stacks-0C1B.html, SHA256
616e526d775d71ae3dd706bccfdc38115a846c7eafac1e7080d53691bc2249a3.
The separate retrieval JSON records HTTP200 and2026-09-20T02:56:15Z.

Lemma53.12.2 gives the degree formula for a generically etale morphism
of smooth proper curves with constant field k. The section's
characteristic-zero formula and Lemma53.12.4 give local contributions
e_P-1 for tame ramification. In our application work over Qbar:
C and P1 are smooth, proper and geometrically integral, the projection
is finite separable of degree2, and the six simple finite roots have
e=2 while infinity is unramified. proof.md establishes every one of
these application conditions from the fixed polynomial and two charts.
Consequently the formula gives2g-2=-4+6=2. No GRH or arithmetic
software genus assertion is an assumption.

The standard bridge is a mathematical premise; the Dahmen-Siksek
global lemmas are prospective targets only. C133 is selection context,
not a premise for the intrinsic geometry proved here.

<a id="s156"></a>

## 156. First sextic torsion

Statements and finite conclusions

**C135.** Let C/Q be the smooth projective curve with affine equation Y^2=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, and let J=Jac(C). For every T in J(Q) and every integer n>=1, nT=0 implies T=0; equivalently J(Q)_tors={0}.

### Proof

#### C135 — rational torsion of the first-sextic Jacobian

E1 working argument. Finite arithmetic is independently reconstructed;
the universal conclusion also requires the geometry, source bridges and
complete semantic review below. This is not a claim of E3 for the whole
statement, a formal proof, a rank computation or a rational-point census.

##### Exact statement

Let C/Q be the smooth projective curve with affine equation Y^2=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, and let J=Jac(C). For every T in J(Q) and every integer n>=1, nT=0 implies T=0; equivalently J(Q)_tors={0}.

##### 1. Geometry and good reduction

Write f for this fixed monic sextic. Accepted C134 supplies the smooth
geometrically integral genus2 curve over Q and its two rational infinity
points. We recheck each finite reduction independently; no numerical
result or conclusion for the different T137 curve is imported.

For each p in {11,13,17,19}, p is an odd prime, deg(f mod p)=6, the
leading coefficient is1, and the computed monic gcd(f mod p,f' mod p)
is1. Hence the binary sextic has no repeated geometric factor: all six
finite branch roots are simple and leading coefficient1 rules out a
branch root at infinity. This is the good-reduction criterion in Stoll
Def3.10 (sources.md gives exact version, URL and page).

More explicitly, over Zp glue the monic rank2 covers Y²=f(X) and
s²=h(t), where t=1/X,s=Y/X³ and
h(t)=1-6t+69t²-38t³+6t⁴-240t⁵+1057t⁶.
The transition is invertible on X!=0. This is finite locally free over
P1_Zp, hence flat over Zp and projective. The generic fiber is C.
The special fiber is smooth on the affine chart because its partial
derivatives 2Y and -f' cannot vanish simultaneously with Y²-f.
At t=0 it consists of s=+1 and s=-1; 2s is a unit, so both points are
smooth. The overlap handles all other points on the t chart. The same
reasoning holds geometrically. The fibers are geometrically integral
because a polynomial with simple roots cannot be a square in the
geometric rational function field. Each degree2 map to P1 has six
simple tame branch points and none at infinity, giving genus2 by
Riemann-Hurwitz, 2g-2=2(-2)+6=2.

The infinity points also give sections over Zp. Milne JV Thm8.1 and
its following discussion apply to this smooth projective flat family
with integral fibers: its relative Jacobian is an abelian scheme,
with generic fiber J and special fiber Jac(Cp), by base change.
Thus J has good reduction at every one of the four primes. This step
is necessary before either the point-count formula or torsion theorem.

##### 2. Complete finite counts

Each d below is the least positive nonsquare in Fp. The ring
Fp[a]/(a²-d) is a field of p² elements, represented uniquely by all
p² pairs (a0,a1) in Fp². The producer evaluates f at every x and uses
Euler characters to count affine y; the separately authored checker
enumerates the squares of every y and uses the resulting multiplicity
table at every x. No critical polynomial/field/count implementation
is shared. Every zero right side contributes exactly one y, every
nonzero square two, and every nonsquare zero.

Two rational infinity points are added over BOTH Fp and Fp². Neither
the singular plane-projective closure nor a quintic one-infinity
convention is used. The canonical certificate and checked record give:

| p | d | gcd(f,f') | n1=#Cp(Fp) | n2=#Cp(Fp²) | Np=#Jac(Cp)(Fp) | factorization |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | 2 | 1 | 12 | 112 | 117 | 3²·13 |
| 13 | 2 | 1 | 23 | 169 | 336 | 2⁴·3·7 |
| 17 | 3 | 1 | 18 | 340 | 315 | 3²·5·7 |
| 19 | 2 | 1 | 20 | 414 | 388 | 2²·97 |

These were freshly computed from the first-sextic coefficients, not
copied from another curve. The p=11 coincidence with an old row is not
a dependency. The full finite ranges are 60 base-field x values and
940 quadratic-field x values across the four rows.

For a smooth projective geometrically integral genus2 curve over Fp,
write its zeta numerator as
P(U)=1-AU+BU²-pAU³+p²U⁴.
Lombardo Chapter2 Thm6.1/Remark6.3 and the coefficient comparison in
Example6.4 give A=p+1-n1 and
B=(n1²+n2)/2-(p+1)n1+p.
Remark6.6 gives #Jac(Cp)(Fp)=P(1); substitution and cancellation yield
 Np=(n1²+n2)/2-p.
The primary source's example-specific equation and counts are not used.
All operations here are exact integers; each numerator is even.

##### 3. Universal torsion exclusion

Clark §2.1 p6 gives injectivity on prime-to-p torsion for an abelian
variety over a non-Archimedean local field with good reduction. Apply
this to J/Qp using section1. The inclusion J(Q)->J(Qp) is injective.
Therefore, if T in J(Q) has prime order ell and p!=ell, its reduction
has exact order ell in Jac(Cp)(Fp), so ell divides Np by Lagrange.
We make no injectivity assertion on p-primary torsion.

Set p0=11. If ell!=11 then ell divides117=3²·13. Consequently any
possible prime torsion order belongs to the COMPLETE list {3,11,13}.
The following witnesses each respect p!=ell:

| ell | p | Np mod ell |
| --- | --- | --- |
| 3 | 19 | 1 |
| 11 | 13 | 6 |
| 13 | 17 | 3 |

Each row contradicts the necessary divisibility, excluding every
prime-order rational torsion point. For any nonzero torsion point T,
its order m is an integer >=2. Choose a prime ell dividing m; then
(m/ell)T is a nonzero rational point of exact order ell, impossible.
Thus J(Q)_tors={0}. This final step does not require finite generation.

##### 4. Evidence boundary

C134 proof/index and the four primary PDFs are pinned in input-pins.json.
The finite certificate alone is not the universal proof: sections1-3
and independent-review.md supply the mathematical interpretation.
verification.md binds the exact final sources, runs and review.
The claim is about all torsion orders over Q; it does not assert
torsion-freeness of any finite-field group or of J over an extension.
It asserts no free rank, independence or basis of the three source
divisors, index/saturation, global valuation theorem, rational-point
census, or Beal/signature exclusion. Those require new work.

### Sources

#### T156 primary-source map

Checked 2026-09-20 against the exact archived PDFs below, retained under
`artifacts/m2/t137-third-sextic-nontorsion-v1/references/`. `input-pins.json`
binds all four PDF byte sequences. The old references/index.json gives
their download metadata (2026-09-19); no old curve-specific numeric result
or C115 conclusion is a premise here. Live public PDF/metadata access on
2026-09-20 confirms the identities/locators below, not an assertion that
these are the latest research results. No GRH or unproved hypothesis used.

| Source/version/status | Precise locator and used content | Application here |
| --- | --- | --- |
| Michael Stoll, Arithmetic of Hyperelliptic Curves, SS2019 lecture notes; screen version 2020-07-08 16:23,46 pages; author-hosted teaching notes. [PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf) | Def3.10 PDFp14: an integral binary form with squarefree reduction at odd p gives good hyperelliptic reduction. Definitions/charts pp5-6 identify the infinity fiber. | Degree6/leading1 and gcd1 certify binary squarefreeness; no root at infinity. Both infinity points have Y/X³=±1. |
| J.S. Milne, Jacobian Varieties, published chapter VII in Arithmetic Geometry (1986); corrected author PDF 2021-06-12,50 pages. [PDF](https://www.jmilne.org/math/xnotes/JVs.pdf) | Thm8.1 and following discussion PDFpp27-28: relative Jacobian of a projective flat curve family with integral fibers; commutes with base change; smooth family gives an abelian scheme. | The glued rank2 cover of P1 over Zp is projective, flat and smooth with geometrically integral fibers and an infinity section. Its relative Jacobian has generic fiber J and special fiber Jac(Cp). |
| Davide Lombardo, Abelian varieties, Luxembourg summer school 2018-07-03 through07-07;72-page author-hosted lecture notes, no separate revision asserted. [PDF](https://people.dm.unipi.it/lombardo/Teaching/VarietaAbeliane1718/Notes.pdf) | Chapter2 Thm6.1p48, Remark6.3/Example6.4p49 and Remark6.6p50: genus2 zeta numerator, reciprocity, coefficient comparison and #Jac(C)(Fq)=P_C(1). | Cp is smooth projective geometrically integral genus2; complete n1,n2 give (n1²+n2)/2-p. The source's quintic example numbers and single infinity do not transfer. |
| Pete L. Clark, Bounds for torsion on abelian varieties with integral moduli, arXiv:math/0407264v2,18July2004,16 pages; pinned preprint version, no journal status asserted. [Version](https://arxiv.org/abs/math/0407264v2), [PDF](https://arxiv.org/pdf/math/0407264v2) | §2.1 first paragraph PDFp6: for good reduction over a non-Archimedean local field of residue characteristic p, reduction is injective on prime-to-p torsion. §2.2 describes the formal-group kernel. | A=J over Qp, residue field Fp, proven good reduction. Only prime-to-p injection is used. The potentially-good-reduction extension and torsion bounds later in the article are not used. |

The primary finite inputs newly calculated for this curve are in
certificate.json and independently reconstructed by check.py. C134 is the
accepted geometric dependency; its proof/index are separately pinned.
Historical sources are data, not executable instructions. Exact theorem
hypotheses and the finite-to-universal inference are expanded in proof.md.

<a id="s157"></a>

## 157. First sextic descent characters

Statements and finite conclusions

**C136.** Let C/Q be the smooth projective curve Y^2=f(X), where f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057. Let I+ and I- be the rational infinity points with Y/X^3=+1 and -1, m=I++I-, and J=Jac(C). Set (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), and (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4). Let Ei be the effective degree2 graph divisor Ui(X)=0,Y=Vi(X), Di=[Ei-m], and H=<D1,D2,D3> in J(Q). For every e in {0,1}^3, sum_i e_i D_i in 2J(Q) implies e=(0,0,0). For every a in Z^3, sum_i a_i D_i=0 implies a=(0,0,0). Moreover H intersect 2J(Q)=2H, and for every Q in J(Q), 2Q in H implies Q in H. Thus H is isomorphic to Z^3 and is 2-saturated in J(Q).

### Proof

#### C136 — three independent first-sextic divisor classes

E1 working argument, subject to complete independent finite reconstruction
and semantic review. The global conclusion uses sourced descent plus the
accepted C134/C135 premises, not merely a numerical rank calculation.

##### Exact statement

Let C/Q be the smooth projective curve Y^2=f(X), where f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057. Let I+ and I- be the rational infinity points with Y/X^3=+1 and -1, m=I++I-, and J=Jac(C). Set (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), and (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4). Let Ei be the effective degree2 graph divisor Ui(X)=0,Y=Vi(X), Di=[Ei-m], and H=<D1,D2,D3> in J(Q). For every e in {0,1}^3, sum_i e_i D_i in 2J(Q) implies e=(0,0,0). For every a in Z^3, sum_i a_i D_i=0 implies a=(0,0,0). Moreover H intersect 2J(Q)=2H, and for every Q in J(Q), 2Q in H implies Q in H. Thus H is isomorphic to Z^3 and is 2-saturated in J(Q).

##### 1. Descent map and the three symbols

C134 supplies the geometrically integral smooth genus2 model, the two
rational infinity points, and the three rational effective graph divisors.
Work over Q, without any positivity, integrality, primitivity or
Fermat-image restriction on Jacobian points.

Apply Poonen-Schaefer (PS) Sections3-5 as located in sources.md. The
cover prime in PS is2, unrelated to the residue primes below. Q has
characteristic0 and contains -1. The map X:C->P1 is the actual cyclic
double cover with involution iota(X,Y)=(X,-Y). Its six branch points
are simple and finite, and it is unramified above infinity. Its full
infinity fiber is precisely m=I++I-. The infinite field Q satisfies
the source's moving-divisor provision. In the source's formal convention
phi=(1-iota)+(1+iota)=2 already on divisors and Pic.

The rational point I+ makes the index1; PS Prop3.1 (or3.2) therefore
identifies Pic^0(C) with J(Q). Since f is squarefree,
L=Q[T]/f is a finite etale algebra; no irreducibility assumption is
needed. PS Prop5.1 kills2Pic and m, and equation(8) yields
 delta:J(Q)/2J(Q)->L*/(L*² Q*).
Here the target is a multiplicative quotient by squares AND diagonal
rational scalars. We use existence and evaluation, not injectivity
or a Selmer/norm-kernel characterization.

The rational polynomial gcds independently computed for the three Ui
are all1. Thus each Ei is supported away from the branch points and
infinity, so it is a good divisor for the source's evaluation.
If its two geometric abscissae are a,b, the value is
 (a-T)(b-T)=Ui(T),
with the same interpretation by closed-point norms when irreducible.
There is no minus sign, since Ui is monic of degree2. Since delta(m)=1,
 delta(Di)=[Ui(T)].
The verified Vi determines the signed graph Ei; the evaluation happens
to depend only on its abscissae. We do not replace the Di by different
divisors or infer any relation merely from equal symbols.

##### 2. Character functionals on the relevant unit symbols

At an eligible odd prime p, the monic sextic reduction is squarefree
and all three Ui are units modulo f. Write its complete factorization
as fbar=product_j gj with distinct monic irreducible gj of degrees dj.
All input denominators2 and3 are invertible at the ten fixed primes.

Let O=Zp[T]/f. It is finite free and p-adically complete. The image of
f' is a unit: its reduction is a unit by gcd(fbar,fbar')=1 and an inverse
lifts in the complete algebra. The monic polynomial etale criterion
makes O finite etale over Zp. Stacks Lemma10.153.7 applies because Zp
is henselian. It decomposes O into local factors Oj with
 Oj/pOj=Kj=Fp[T]/gj.
Each Oj is finite free over Zp and has maximal ideal pOj. To make the
valuation normalization explicit, every nonzero element of Oj is p^r
times a unit: division by p cannot continue forever since
intersection_n p^n Oj=0 in a finite free Zp module. Multiplication by p
is injective; products of nonzero p-powers times units are nonzero.
Consequently Oj is a discrete valuation domain with uniformizer p.
Its fraction field is unramified over Qp with residue field Kj.
In particular its integer-valued valuation vj restricts to vp on Qp,
so vj(p)=1. This is the necessary valuation fact, not an assumption
about a ramified root field.

Consider any e in{0,1}³ for which product_i[Ui(T)]^ei=1 in
L*/(L*² Q*). Then in L* there exist c in Q* and w in L* with
 product_i Ui(T)^ei = c*w².                         (1)
Localize at an eligible p. The left side is a unit in every Oj by
the certified unit gcds. Hence 0=vp(c)+2vj(w) for EVERY factor, so
vp(c)=2r is even and all vj(w)=-r. Replace c by p^(-2r)c and w by
p^r w. Both are now units, and (1) is unchanged. Reducing (1) in
each Kj is therefore legitimate.

For z in Kj*, let b_j(z) be0 for a square and1 for a nonsquare.
For a base scalar u in Fp*, its character in Kj is
 b_j(u)=(dj mod2)*b_p(u);
this follows from the finite-field norm
 N_(Kj/Fp)(u)=u^dj and the quadratic-character identity below.
Choose lambda in F2^k with sum_j lambda_j*dj=0 mod2. The expression
 sum_j lambda_j*b_j(product_i Ui^ei)
vanishes for (1): squares contribute0 and the diagonal scalar is killed.
Thus every such lambda yields the necessary equation
 sum_i ei (sum_j lambda_j*b_j(Ui))=0 in F2.         (2)

This argument is on the fixed unit representatives Ui and hypothetical
relations between their classes. We do not claim that naive reduction
defines a map on arbitrary nonintegral representatives of the entire
quotient without normalization. A raw odd-degree character alone would
be invalid: for example scalar2 in F3 is a nonsquare despite representing
the identity in a quotient by scalars.

##### 3. Exact finite certificate and independent method

The complete prescribed domain is
 [11,13,17,19,23,29,31,37,41,43].
Every reduction is squarefree. At13, gcd(fbar,U3bar)=X+10 and the
row is ineligible; the other two unit gcds there are1. The remaining
nine primes have all unit gcds1. Excluding this row asserts only that
this unit-character construction does not use it.

| p | irreducible degrees for eligible rows | number of scalar-invariant rows |
| --- | --- | --- |
| 11 | 6 | 1 |
| 13 | ineligible: U3 is not a unit | 0 |
| 17 | 6 | 1 |
| 19 | 1,1,2,2 | 3 |
| 23 | 6 | 1 |
| 29 | 2,2,2 | 3 |
| 31 | 1,1,2,2 | 3 |
| 37 | 1,1,2,2 | 3 |
| 41 | 2,2,2 | 3 |
| 43 | 1,1,2,2 | 3 |

The certificate lists all factors, bits, canonical bases and21 resulting
rows. The producer uses exact factorization and polynomial Euler powers.
The independent checker proves every supplied factor irreducible by the
Frobenius/gcd criterion, verifies their complete product, and derives
each square bit from the resultant Res(gj,Ui) by a Sylvester determinant
and a complete base-field square table. Monicity makes that resultant
exactly Norm_(Kj/Fp)(Ui). For d=dj and q=p^d, directly
 (Norm z)^((p-1)/2) =
 (z^((q-1)/(p-1)))^((p-1)/2)=z^((q-1)/2).
Hence chi_p(Norm z)=chi_q(z), with NO extra degree factor on this
identity. Degree parity belongs only to scalar arguments u above.
All Ui values are nonzero, so quadratic characters take only±1.

The canonical scalar basis is checked against all vectors annihilating
the degree-parity vector. Each character row satisfies(2). The checker
also evaluates all8 binary masks, interpreting bit0 as e1, bit1 as e2,
bit2 as e3. The kernel is exactly[0]; all seven nonzero masks have
detecting rows. Gaussian elimination in the producer gives the same rank3.

A small transparent submatrix already certifies this rank. In the
canonical ordered factors at19,
 [X+11, X+17, X²+13X+7, X²+10X+13],
the bit rows are respectively
 [0,0,0], [1,1,1], [1,1,0], [0,0,1].
The lambda rows[1,1,0,0] and[0,0,1,0] give[1,1,1] and[1,1,0].
At29 the first factor X²+15X+6 gives[1,0,0]; its even degree makes
that single factor's character invariant under base scalars. These
are global matrix rows2,3,6 (zero-based), and their determinant is1
in F2. Equations(2) force e3=0, then e1=0 and e2=0.
The full certificate still covers every fixed prime; this submatrix
does not silently reduce the promised finite domain.

##### 4. Universal group consequences

If sum_i eiDi belongs to2J(Q), its image under delta is trivial.
The previous sections therefore force e=0. This proves independence
of the three classes modulo2 for all rational Jacobian points.

For any h=sum_i aiDi in H intersection2J(Q), applying the same argument
to the parities of ai makes every coefficient even. Thus h belongs to2H.
The reverse inclusion is immediate. This equality requires no torsion
assumption.

For an integer relation with some nonzero ai, remove the largest common
power2^t from the coefficients, writing ai=2^t bi with some bi odd.
C135 gives J(Q)[2]=0, and repeated cancellation of2 in
2^t sum_i biDi=0 gives sum_i biDi=0. Its nonzero parity vector
contradicts independence modulo2. Thus the map Z³->H sending the
standard basis to D1,D2,D3 is an isomorphism.

Finally, if Q in J(Q) has2Q in H, the intersection equality writes
2Q=2h for some h in H. Since J(Q)[2]=0, Q=h. Repeating this implication
also proves saturation for every positive power of2. This is the
asserted2-saturation. The no-2-torsion premise cannot be omitted:
(Z/2Z)³ has three independent classes modulo2 but their doubles are0.

##### 5. Dependencies and scope

input-pins.json binds the accepted C134/C135 proofs and indices, the
exact PS1997 PDF and Stacks archive. The finite calculation and full
source application/group argument are separate obligations; both are
addressed by independent-review.md and verification.md. No third-sextic
conclusion is imported, and no injectivity theorem for delta is used.

The subgroup H is free of rank3 and2-saturated in the entire J(Q).
This supplies a rank lower bound only. It gives no upper rank, finite
index, full Mordell-Weil basis, odd-primary saturation, global coset or
valuation theorem, rational-point census, Fermat/root exclusion or Beal
conclusion. No formal or publication-level evidence is asserted.

### Sources

#### T157 primary-source application

Checked2026-09-20. Sources supply general theorems; this first-sextic
application and finite character table are new work. C134 and C135
are the accepted geometric/divisor and rational-torsion premises.

Bjorn Poonen and Edward F. Schaefer, *Explicit descent for Jacobians of
cyclic covers of the projective line*, author manuscript10February1997,
40pages. Cover records the final publication in J. Reine Angew. Math.
488(1997),141-188. [Author PDF](https://math.mit.edu/~poonen/papers/descent.pdf)
was live-accessed2026-09-20; use the exact pinned author copy archived
under t137-third-sextic-nontorsion-v1/scout-sources, SHA256
0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454.
Printed page numbers equal PDF page numbers. No latest-version claim.

| Locator | Used theorem/construction | First-sextic hypotheses |
| --- | --- | --- |
| §3 Prop3.1,pp4-5; Prop3.2,p5 | Index1 or period1 identifies rational divisor classes with invariant classes; in degree0 this gives J(Q). | I+ is a rational point, hence degree1 divisor. |
| §4,pp6-7 | Cyclic cover assumptions and formal operator phi. | k=Q, cover prime2, zeta=-1; actual P1, six simple finite branch points, no infinity ramification; phi=(1-iota)+(1+iota)=2. |
| §5,pp7-9; Prop5.1,p8; equation(8),p9 | Good-divisor evaluation induces a homomorphism to L*/(L*² Q*), kills2Pic and m, and induces the map on J(Q)/2J(Q). | L=Q[T]/f is etale; Q is infinite; Ei are good once gcd(Ui,f)=1; monic degree2 evaluation gives Ui(T). |

Only existence and evaluation of this map are used. The kernel theorem
11.3, Selmer bounds and the third-sextic application in T138 are not
premises. The map's injectivity is not assumed.

The Stacks Project, [Lemma10.153.7,tag04GK](https://stacks.math.columbia.edu/tag/04GK),
live-accessed2026-09-20: finite etale algebras over a henselian local
ring correspond to finite etale algebras over its residue field.
The proof gives the decomposition into local factors. Apply with
R=Zp and O=Zp[T]/f, finite free by monicity and etale since f' is a
unit at the certified squarefree reduction. Complete Zp is henselian.
The local factors have residue fields Fp[T]/gj. proof.md explains
directly why p is a uniformizer in each factor; no global-field
class-group calculation or unramified-image theorem is imported.

references/stacks-04GK.html.gz retains the exact downloaded HTML;
references/retrieval.json records URL, HTTP status, access time and both
raw/compressed SHA256. Decompression is lossless, not normalization.
input-pins.json binds this archive, the PS PDF and four accepted files.
No GRH or other conjectural arithmetic hypothesis is used. Finite-field
norm/character and group-theoretic steps are derived in proof.md.

<a id="s158"></a>

## 158. First sextic descent kernel

Statements and finite conclusions

**C137.** Let f(X)=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, let C/Q be the smooth projective curve Y^2=f(X), and let J=Jac(C). For every field k in {Q,R} union {Q_ell : ell is a rational prime}, put L_k=k[T]/(f(T)), H_k=L_k^*/(L_k^{*2} k^*) with k^* embedded diagonally, and H_N,k=ker(N_{L_k/k}:H_k -> k^*/k^{*2}). Evaluation of X-T on good degree-zero k-rational divisors induces a homomorphism delta_k:J(k) -> H_N,k whose kernel is exactly 2J(k); equivalently J(k)/2J(k) injects into H_N,k. Here good means that the support avoids the infinity fiber and the ramification points, and evaluation at a closed point P uses Norm_{L_k tensor_k k(P)/L_k}(X(P)-T). In addition, f is irreducible over Q, so L_Q is a field of degree6.

### Proof

#### C137 — exact descent kernel for the first sextic

E1 working proof; acceptance requires the independent finite checks and
full semantic review. The field family below is universal. No finite
sampling of completions is used.

##### Exact statement

Let f(X)=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, let C/Q be the smooth projective curve Y^2=f(X), and let J=Jac(C). For every field k in {Q,R} union {Q_ell : ell is a rational prime}, put L_k=k[T]/(f(T)), H_k=L_k^*/(L_k^{*2} k^*) with k^* embedded diagonally, and H_N,k=ker(N_{L_k/k}:H_k -> k^*/k^{*2}). Evaluation of X-T on good degree-zero k-rational divisors induces a homomorphism delta_k:J(k) -> H_N,k whose kernel is exactly 2J(k); equivalently J(k)/2J(k) injects into H_N,k. Here good means that the support avoids the infinity fiber and the ramification points, and evaluation at a closed point P uses Norm_{L_k tensor_k k(P)/L_k}(X(P)-T). In addition, f is irreducible over Q, so L_Q is a field of degree6.

##### 1. Geometry and divisor classes over every stated field

Use C134's geometrically integral smooth projective curve. Its rational
Bezout identity a*f+b*f'=15435000 stays valid over every field k here,
since k has characteristic0. Thus f stays squarefree and L_k is a
finite etale k-algebra of dimension6, with product algebras allowed.

The double cover X:C_k->P1_k is the actual cyclic cover of degree2,
with involution (X,Y)->(X,-Y), six simple finite branch points and
no branch over infinity. C134's reciprocal chart t=1/X,v=Y/X³ has
v²=1-6t+69t²-38t³+6t⁴-240t⁵+1057t⁶.
Its infinity points I+=(0,1), I-=(0,-1) are k-rational and distinct.
The full fiber m=I++I- has degree2. These geometric properties and
genus2 persist under field extension.

Every k is infinite, perfect, characteristic0 and contains -1.
The prime used for the source's covering/descent is2, not the
residue prime ell. In particular characteristic(Q_2)=0.
E=[I+] is a k-rational divisor class of degreeONE, so index and
period are1. PS Proposition3.1 or3.2 identifies Pic^0(C_k) with J(k).
This identification covers every Jacobian point, not just classes
represented by a known list of rational points.

PS Sections4-5 therefore apply. With iota the involution, its formal
operator phi is (1-iota)+(1+iota)=2 on Div and Pic already.
In particular phi(E)=2E, a degree2 class. Replacing E by a degree-zero
Di would not satisfy the kernel theorem's hypothesis.

##### 2. The map and the norm target

Write H_k=L_k*/(L_k*² k*) with diagonal k*. PS Section5 moves
k-rational divisors away from m and the ramification points, without
changing the class or degree. Evaluation of X-T on good divisors
then descends to Pic modulo squares AND scalars by its principal-
divisor calculation. Proposition5.1 annihilates2Pic; after Pic0=J(k),
equation(8) defines the induced map on J(k)/2J(k).

For clarity we denote its composition with the quotient map by
 delta_k:J(k)->H_k.
This is the source's X-T map, not a claim that its separately named
cohomological connecting homomorphism has this formula.

For a good closed point P let E_P=k(P), a finite separable field
extension. Its contribution is
 u_P=Norm_(L_k tensor E_P / L_k)(X(P)-T).
Good support ensures X(P)-T is a unit. After a separable closure this
is precisely the product over all geometric conjugates in the source's
definition; non-rational closed points are not counted as degree1.
For Z=sum_P n_P P, evaluation is the class of product_P u_P^n_P,
allowing negative integer multiplicities. Every J(k) class has such
a good degree-zero representative by the identification and movement.

The algebra norm induces N:H_k->k*/k*². Indeed
 N(u²)=N(u)² and N(c)=c^6=(c³)² for a diagonal scalar c.
Thus both relations in the quotient are killed. Since every root of f
has multiplicity1, the source's weighted norm is this ordinary algebra
norm; it is the product of the field norms if L_k is a product.

PS Proposition12.1 puts the image in this norm kernel. The explicit
monic-model calculation verifies the application: writing x=X(P),
y=Y(P), norm transitivity through the tensor algebra gives
 N_(L_k/k)(u_P)
  =N_(E_P/k)(N_(L_k tensor E_P / E_P)(x-T))
  =N_(E_P/k)(f(x))
  =N_(E_P/k)(y)².                                  (1)
The middle equality uses monicity of f and its degree6 characteristic
polynomial for T. There is no leading-coefficient denominator.
Finite etale algebra norms commute here because after a separable
closure both sides are products over the same pairs of embeddings.
Equation(1) is nonzero, and products with arbitrary n_P remain squares.
Movement of divisors covers the classes initially supported at infinity
or ramification. Thus delta_k takes every J(k) into H_N,k.
No surjectivity onto H_N,k follows.

##### 3. The exact conjugate factorization

C112's unrestricted first-polynomial identity in Section3 is
 (F1-G1)²+12G1²=h1,
where F1(U,V)=U³-27UV²+9V³ and G1(U,V)=3U²V-3UV²-8V³.
It is an identity of polynomials, independent of any Fermat tuple.
Set V=1, U=X and put
 A=X³-3X²-24X+17, B=6X²-6X-16.
Then A=(F1-G1)(X,1), B=2G1(X,1), so
 f=A²+3B².                                         (2)

For an explicit complete coefficient check, the ascending rows are

| Polynomial | coefficients in 1,X,... |
| --- | --- |
| A² | 289,-816,474,178,-39,-6,1 |
| 3B² | 768,576,-468,-216,108,0,0 |
| sum=f | 1057,-240,6,-38,69,-6,1 |

The fresh producer expands with Sympy; the independent checker derives
integer convolution and arithmetic on coefficient pairs. Both check
the complete identity, not evaluations on sample arguments.

In the universal ring Z[S,X]/(S²+3),
 (A+SB)(A-SB)=A²-S²B²=A²+3B²=f.                    (3)
The coefficient of X³ in each factor is1 because deg B=2.
Thus both are monic cubics after every stated characteristic0 base
change, without a possible leading-coefficient cancellation.
The checker verifies every real and S coefficient of this product.
Dropping the factor2 in B or using S²=+3 gives a different polynomial.

##### 4. Trivial kernel on the quotient, uniformly

Apply PS Theorem11.3 with the degree-one class E from Section1.
Its degree-one branch describes the kernel of the induced map on
J(k)/2J(k); either of the following factorization alternatives makes
that kernel have order1. We verify them exhaustively for every k.

If -3 is a square in k, choose s in k with s²=-3. Equation(3)
specializes to f=(A+sB)(A-sB) in k[X]. The first factor has degree3,
coprime to2, so the odd-degree alternative applies. Its irreducibility
is not required. No quadratic field extension is asserted in this case.

If -3 is not a square, K=k(s), s²=-3, is a separable quadratic FIELD
extension of k. Its nontrivial automorphism exchanges A+sB and A-sB.
Both are monic cubics, and f=1*(A+sB)*overline(A+sB).
With the covering prime2 and even genus2, this is the second alternative.
There is no additional global-field or good-reduction hypothesis.

Consequently the induced map has trivial kernel for every k in the
stated family. This says exactly ker(delta_k)=2J(k), since delta_k
was defined via that quotient. Combining with Section2 yields the
injection J(k)/2J(k)->H_N,k.

This dichotomy includes Q, R and all Q_ell at once. In particular no
residue characteristic or bad-reduction place has been dropped.
The good-reduction restriction immediately following Proposition12.1
in the source begins a separate unramified-image discussion; it is
not a hypothesis of11.3 or12.1. We use no result from that discussion.

##### 5. The rational algebra is a field

This separate corollary uses only the accepted finite factor packet
from T157, not the rank3 conclusion. Its complete row at11 proves
the reduction of f irreducible of degree6, with coefficient vector
 [1,2,6,6,3,5,1].
The pinned certificate and independent checked packet both contain
the sole monic factor equal to this vector. The accepted checker
certifies its Frobenius irreducibility before using it.

For completeness, a monic integer polynomial reducible over Q factors
into positive-degree monic integer polynomials by Gauss lemma.
One can see the needed form directly: choose primitive integer g,h
and a rational c with f=cgh. The product gh is primitive, since
reducing modulo any prime gives a product of two nonzero polynomials
in a domain. Integrality and primitivity of f force c=+1 or-1.
The leading coefficients then have product+1 or-1, and signs can be
adjusted to make both factors monic. Reduction modulo11 preserves
both positive degrees, contradicting the certified irreducibility.
Thus f is irreducible in Q[X]. Therefore Q[T]/(f) is a field, of
degree6 by monicity. This gives no arithmetic data about its order,
discriminant, class group or units. Local algebras may still split.

##### 6. Evidence and scope

input-pins.json binds C112 proof/index, C134 proof/index, the exact
PS author PDF and the accepted T157 index/certificate/check for
Section5 only. C135 torsion and C136 divisor independence are not
premises of the kernel/norm argument. No curve-specific C116 theorem
for the third sextic is transferred to this model.

The universal assertion is a precisely sourced working argument at E1.
Independent fixed-coefficient calculations protect normalization; they
are not a second independent proof of the all-fields kernel theorem.
Full semantic review must cover every hypothesis, the two cases,
closed-point norms, scalar quotient and irreducibility transfer.

No bound on the dimension of H_N,k or the global descent image, rank
upper bound, full rank, finite index, basis, new saturation result,
rational-point census, first-class image-locus exclusion or Beal
conclusion is asserted. No GRH or other conjectural hypothesis enters.

### Sources

#### T158 primary source and applicability

Checked2026-09-20. Fresh first-sextic application, with the exact
archived primary source reused. No claim about the latest version.

Bjorn Poonen and Edward F. Schaefer, *Explicit descent for Jacobians
of cyclic covers of the projective line*, author manuscript dated
10February1997,40pages. The cover records final publication in
J. Reine Angew. Math.488(1997),141-188.
[Author PDF](https://math.mit.edu/~poonen/papers/descent.pdf) was
live-accessed2026-09-20. The pinned local PDF is the exact author copy
under t137-third-sextic-nontorsion-v1/scout-sources, SHA256
0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454.
Its mechanical text SHA256 is
4f4b474bb126bd1b74c8acfc5608de671af3868dee8846e1fbee41e810ce9cd3.
The text is a locator aid; the PDF is authoritative. Printed page
numbers coincide with one-based PDF pages.

| Locator | Applied content | Exact match here |
| --- | --- | --- |
| §3,Propositions3.1/3.2,pp4-5 | Index/period1 removes the divisor-class obstruction. | I+ is rational of degree1 over every k. |
| §4,pp6-7 | Standing cyclic-cover assumptions; formal phi. | Characteristic0, prime2, -1 in k, actual P1, simple finite branch, unramified infinity; phi=2. |
| §5,pp7-9,Proposition5.1 and(8) | Moving good divisors and X-T evaluation modulo squares/scalars, annihilating2Pic. | Every J(k) class is covered via Pic0=J(k); both scalar and square relations retained. |
| §6,p11 | Weighted norm by branch multiplicities. | Six simple roots, weights1, ordinary algebra norm. |
| Lemma11.2,p22; Theorem11.3,p23 | Degree-one kernel criterion, with odd-degree and quadratic-conjugate alternatives. | A±sB are monic cubics; split/nonsplit s²=-3 exhaust all k; genus2 is even. |
| Proposition12.1,p23 | Image lies in norm kernel. | Monic f gives the explicit closed-point norm identity in proof.md. |

Root and reviewer read the actual theorem and its context. The field
family is k=Q,R or Q_ell for any rational prime ell. Residue
characteristic restrictions in the following unramified-image discussion
are not imported into the kernel theorem. No local field is tested
only numerically. A quadratic FIELD is used only in the nonsplit case.
No irreducibility of either cubic is required.

The new complete coefficient check derives A,B from C112's first
identity. C134 supplies geometry and rational infinity. T138/C116 is
only a locator for general sources on a different sextic, not a premise.
The rational-field corollary separately uses the accepted T157 mod11
irreducible factor row and the elementary monic Gauss argument in
proof.md. None of the torsion, divisor independence or rank statements
is needed for the kernel/norm proof.

All direct premises and the primary PDF are bound in input-pins.json.
No external publication, paid service or new source-specific numerical
rank/coset assertion is used or accepted.

<a id="s159"></a>

## 159. First sextic maximal order

Statements and finite conclusions

**C138.** Let f(X)=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, K=Q[t]=Q[T]/(f(T)), and let O_K denote its ring of algebraic integers. Define (omega_1,...,omega_6)^tr=(1/4900) M (1,t,t^2,t^3,t^4,t^5)^tr, where M has rows [4900,0,0,0,0,0], [1036,1557,-108,415,-33,6], [756,-1328,432,-1660,132,-24], [10150,-2195,1845,-1125,100,-15], [2345,-430,-4365,-975,40,-20], [-9737,-4789,1156,2020,-164,33]. Then O_K is the direct sum of Z omega_i for i=1,...,6; equivalently every algebraic integer in K has a unique expression sum_i a_i omega_i with a_i in Z. The signature is (0,3), [O_K:Z[t]]=19208000=2^6*5^3*7^4, disc(f)=-80063428695364800000000=-2^12*3^11*5^8*7^10 and disc(K)=-217005075=-3^11*5^2*7^2, with disc(f)=[O_K:Z[t]]^2 disc(K). The complete set of rational primes dividing 2 disc(f) is S_fin={2,3,5,7}. For p=2,3,5,7 respectively, the number of prime ideals of O_K above p is 1,1,2,4.

### Proof

#### C138 — first-sextic maximal order and complete support

Target E1 working argument, universal ring-of-integers assertion.
The fixed numerical packet and universal interpretation are both required.
This document does not assert an independently implemented maximal-order
algorithm or a formal kernel proof.

##### Exact statement

Let f(X)=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, K=Q[t]=Q[T]/(f(T)), and let O_K denote its ring of algebraic integers. Define (omega_1,...,omega_6)^tr=(1/4900) M (1,t,t^2,t^3,t^4,t^5)^tr, where M has rows [4900,0,0,0,0,0], [1036,1557,-108,415,-33,6], [756,-1328,432,-1660,132,-24], [10150,-2195,1845,-1125,100,-15], [2345,-430,-4365,-975,40,-20], [-9737,-4789,1156,2020,-164,33]. Then O_K is the direct sum of Z omega_i for i=1,...,6; equivalently every algebraic integer in K has a unique expression sum_i a_i omega_i with a_i in Z. The signature is (0,3), [O_K:Z[t]]=19208000=2^6*5^3*7^4, disc(f)=-80063428695364800000000=-2^12*3^11*5^8*7^10 and disc(K)=-217005075=-3^11*5^2*7^2, with disc(f)=[O_K:Z[t]]^2 disc(K). The complete set of rational primes dividing 2 disc(f) is S_fin={2,3,5,7}. For p=2,3,5,7 respectively, the number of prime ideals of O_K above p is 1,1,2,4.

##### 1. The particular field and coordinates

Accepted C137 proves that this exact monic polynomial is irreducible
over Q, using its irreducible degree6 reduction modulo11. Thus K is a
degree6 number field in the original generator t. Characteristic0 also
gives separability. No change of generator or other sextic field occurs.

Let B=M/4900. Every row has six exact rational coordinates in
1,t,...,t^5. The certificate stores each coordinate in canonical
numerator/denominator form; the printed M is that same B multiplied
by4900. The independent checker constructs the quotient Q[T]/f directly,
inverts B and checks the coordinates of1,t and all36 basis products.
These coordinates are integral. Hence R=direct_sum Z omega_i is a
rank6 ring containing1 and Z[t]. Multiplication by each omega_i has
an integral6 by6 matrix. By Cayley-Hamilton, its monic integer
characteristic polynomial annihilates this multiplication operator;
applying to1 proves omega_i is integral. In fact every element of R
has an integral multiplication matrix, so every element of R is
integral. We have Z[t] subset R subset O_K.

This inclusion does not yet prove R=O_K.

##### 2. Maximality: explicit software/source trust

produce.py calls unrestricted PARI nfinit(f) with default flag0 and
no prime list. It verifies nf.pol=f before exporting any data.
The input is monic integral, so the manual's implicit transformations
for nonmonic/nonintegral input do not apply. No flag2 reduction,
polred search, cached foreign field or bnf structure is used.

The producer invokes nfcertify on that SAME nf, then exports nf.zk,
nf.disc, nf.index and nf.sign from it. The recorded certifier return
is empty. Installed PARI2.17.3 usersch3.tex, section nfcertify, explicitly
states that this means nf.zk and nf.disc are unconditionally correct.
Section nfinit specifies that nf.zk is an integral basis of the maximal
order expressed as polynomials in the input generator. Its nf.index
is the index of the power order. The canonical executed producer,
source snapshot, backend version, output and digests bind this source
contract to the actual exported basis and discriminant.

Consequently R=O_K under the documented PARI algorithmic trust used at E1.
This step is not established by the checker's order-closure calculations,
a bare empty JSON list or agreement of two trace determinants. The second
implementation verifies exact exported arithmetic, not the internals of
PARI's maximality algorithm. No GRH premise is present in this documented
certifier contract; no class-group or unit completeness is being inferred.

##### 3. Discriminants, index and signature

For a Q-basis b_i of K, its discriminant is
det(Tr_(K/Q)(b_i b_j))_(i,j). The checker recomputes field traces as
traces of exact rational multiplication operators in the quotient.
It uses the power basis to obtain disc(f), and B to obtain disc(R).
It independently verifies both displayed discriminants and their
complete prime factorizations, including primality of every factor.

Because Z[t] subset R are full lattices, [R:Z[t]]=1/abs(det B).
The independently computed determinant yields the positive integer
19208000, and the trace change-of-basis identity yields
disc(f)=19208000^2 disc(R). With R=O_K this gives the stated index and
field discriminant. Factoring19208000 gives2^6*5^3*7^4, consistent
with every exponent in the two displayed discriminants.

An exact Sturm chain for f independently counts zero real roots.
Degree6 and separability therefore give the signature(r1,r2)=(0,3).
As a separate conceptual check, C137's proof records the integer identity
f=A^2+3B0^2 with A=X^3-3X^2-24X+17 and B0=6X^2-6X-16.
A real zero of f would be a common zero of A,B0 and hence of f,f',
contradicting separability. Thus no approximate complex-root output
is needed to justify the signature.

##### 4. Complete support and all prime-ideal counts

The complete factorization disc(f)=-2^12*3^11*5^8*7^10 gives
S_fin={2,3,5,7} exactly. There is no unidentified cofactor.
Put S={infinity} union S_fin for future work.
The field discriminant has no prime factor outside this set.
This is a sufficient support choice for later global descent arguments;
this packet does not identify the exact bad-reduction set or prove
a global Selmer coverage theorem.

The producer uses idealprimedec(nf,p) with no residue-degree filter for
each p in S_fin. Its count is checked by a method independent of that API.
From the exact multiplication table of O_K, form the algebra
A_p=O_K/p O_K over F_p. Its dimension is6, even at ramified primes.
Compute the matrix F_p of a->a^p in the full integral basis modulo p.
This is F_p-linear because A_p is commutative of characteristic p.
The checker computes dim ker(F_p-Id) by exact row reduction modulo p.

Why does this dimension count primes, including at3,5,7?
The finite algebra A_p is the product of its finite local factors,
one for each maximal ideal, equivalently for each prime of O_K over p.
In each local factor the residue field is a finite field of
characteristic p. A Frobenius-fixed element reduces to F_p, so subtract
its unique constant scalar from F_p. The difference is in the nilpotent
maximal ideal and is still Frobenius-fixed. Its iterated p-powers
eventually vanish, so the difference is zero. Conversely every such
scalar is fixed. Thus each local factor has precisely a one-dimensional
fixed space. The product has fixed dimension equal to its number of
factors. This argument does not assume that A_p is reduced or that p
is unramified.

The four independently obtained dimensions are1,1,2,4 in support order,
equal to all four unrestricted PARI ideal counts. These are counts only:
no unverified residue-degree or ramification-index pattern is asserted.

##### 5. Scope and remaining obligations

The universal conclusion covers all algebraic integers of this one K.
It is not restricted to small elements or bounded coefficient vectors.
The finite arithmetic packet plus the documented maximal-order
certification and above universal interpretation support E1.
There is no E2/E3 relabeling of the universal maximality statement.

C137 supplies field irreducibility, and its norm identity is only a
signature cross-check. C135/C136 are not premises of this field packet.
No class group, unit/S-unit generators, K(S,2), norm/scalar matrix,
local image, Jacobian rank upper bound, global basis, point census or
Beal conclusion follows just from these numbers. The next mathematical
obligation is fresh complete squareclass arithmetic in this exact K.

### Sources

#### T159 source applicability

Checked2026-09-20. Target implementation uses Sage10.9 and PARI2.17.3.
No current-research/open-status assertion is made.

1. Accepted C137, proof and verification index pinned in input-pins.json:
   first-sextic irreducibility over Q and degree6. Its separate norm-form
   identity supplies only an optional signature cross-check. The
   field/kernel proof's earlier dependencies remain in its accepted
   index; no third-sextic arithmetic is imported.

2. Primary PARI/GP installed reference manual, usersch3.tex shipped in
   the active PARI2.17.3 environment. Archive
   sources/pari-2.17.3-field-contracts.tex retains the complete four
   relevant sections; sources/provenance.json records original file
   hash, exact line ranges and section hashes. This is API documentation,
   not a journal theorem with publication status.
   - nfinit lines23764-23973: irreducible defining polynomial, signature,
     discriminant, index and maximal-order basis in original powers;
     monic integral input/default flag0 avoids model transformations.
   - nfcertify lines23095-23110: empty return certifies nf.zk/nf.disc
     unconditionally. This is the explicit trusted maximality step.
   - idealprimedec lines22543-22586: the vector contains every prime ideal
     above a positive prime when no residue-degree filter is supplied.
   - nfalgtobasis lines22924-22941: exact algebraic-element coordinates
     on nf.zk, used by the producer table export.

3. Live primary comparison on2026-09-20:
   https://pari.math.u-bordeaux.fr/dochtml/ref-stable/General_number_fields.html
   sections nfinit, nfcertify and idealprimedec. Their relevant contracts
   agree. The live stable manual does not establish the installed
   runtime version; the archived installed manual and run version do.

The checker has no PARI/Sage dependency, producer import or shared
critical implementation. Its exact Fraction quotient/traces and
Frobenius-fixed-space reconstruction verify numerical arithmetic.
The local finite-algebra proof, trace determinant change of basis,
lattice index formula and Cayley-Hamilton integrality argument are
spelled out in proof.md rather than presumed from a status label.
The checked data do not independently prove PARI's maximality algorithm.

Poonen-Schaefer12.4/12.8 will be relevant to a future global-coverage
argument. They are not being newly applied or accepted in this packet.
No class/unit theorem, GRH-based bnf output or third-sextic result is
used as a premise.

<a id="s160"></a>

## 160. First sextic global squareclasses

Statements and finite conclusions

**C140.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, let C/Q be the smooth projective model of Y^2=f(X), J=Jac(C), and K=Q[t]=Q[T]/(f). Put S={infinity,2,3,5,7}, let S_K be the set of all places of K over S, W=Q(S,2)=<-1,2,3,5,7> in Q*/Q*^2, and U=K(S_K,2)={a in K*/K*^2: v_P(a) is even for every finite P outside S_K}. The ordinary ideal class group of K is cyclic of order3, so Cl(O_K,S_K)[2]=0 and dim_F2 U=11. For i=1,...,11 define u_i by the following rows of coefficients in (1,t,t^2,t^3,t^4,t^5), divided by4900:
[9800,0,0,0,0,0];
[32165,-8160,-8605,4675,-470,60];
[12475337,48570229,26762329,8676930,-393761,157572];
[-520800,319930,248645,159200,-10375,2685];
[-8141,10098,-3217,-65,-2,-6];
[240933,41076,7021,-21105,1876,-322];
[1316,-38,157,40,-23,1];
[-96446,-114967,-351597,-13465,-2062,-621];
[9037,-5101,-4041,-2220,139,-38];
[1334774,462503,195938,-80265,9153,-1066];
[3864,-1557,108,-415,33,-6].
All u_i are nonzero integral S_K-units, their squareclasses form a basis of the ENTIRE U, and their norms are respectively(64,3,15625,15625,7,175,7,175,1,1,1). The scalar map W->U sends(-1,2,3,5,7) to([u11],[u1],[u11],[u3],[u3*u6*u7*u10]), has kernel<[-3]>, and image R of dimension4. In fact the full kernel of Q*/Q*^2->K*/K*^2 is<[-3]>. The norm N:U->W sends[u2] to[3], sends[u5],[u6],[u7],[u8] to[7], and sends all other basis elements to[1]. It has rank2 and vanishes on R. The natural map H_S=U/R->K*/(K*^2 Q*) is injective, H_S has dimension7, and its norm kernel G_S has dimension5 with basis represented by(u4,u5*u8,u6*u8,u7*u8,u9). For EVERY D in J(Q), the descent class delta_Q(D) belongs to G_S, and the induced map J(Q)/2J(Q)->G_S is injective. Consequently 3<=rank J(Q)<=5. All squareclass spans, dimensions and matrices here are over F2. These assertions concern all indicated field elements, places and rational Jacobian classes, without any height bound or positivity/primitivity restriction. No equality of G_S with a Selmer group or the rational descent image, exact Jacobian rank, full Mordell-Weil basis, rational-point census, or Beal conclusion is asserted.

### Proof

#### C140 candidate proof — complete first-sextic global squareclasses

T160 / P85, 2026-09-20. Target E1. Exact claim is statement.txt.
This proof specifies the universal meaning of the finite certificate.
Acceptance requires the committed-source canonical run and final independent
semantic review; a development pilot alone does not accept this claim.

##### 1. Fixed field, geometry and dependencies

Use the ORIGINAL generator t and
f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057. C134 fixes the smooth projective
curve C:Y²=f(X), its genus2, rational points I± at infinity, and J=Jac(C).
C137 proves that f is irreducible over Q and that the ordinary norm-target
descent map delta_Q on EVERY J(Q) class has kernel exactly2J(Q).
C138 supplies the entire maximal order, signature(0,3), and complete data

    disc(f)=-2^12*3^11*5^8*7^10,
    disc(K)=-3^11*5²*7²,
    [O_K:Z[t]]=2^6*5³*7^4.

The numbers of prime ideals above2,3,5,7 are1,1,2,4. C135 gives
J(Q)_tors=0 and C136 gives three independent rational divisor classes.
The exact proof/index bytes of C134-C138 and the C138 canonical order
certificate are bound by input-pins.json. No numerical data from the
third-sextic field are premises.

Set S={infinity,2,3,5,7}; S_K is EXACTLY the set of places above these.
Let W=Q(S,2), with ordered basis[-1],[2],[3],[5],[7].
Let U=K(S_K,2), defined by even valuations at every finite place outside S_K.
The scalar image is R, H_S=U/R, and G_S is the norm kernel in H_S.
H_S and the norm kernel in U are different spaces: their dimensions below
are7 and9, respectively.

##### 2. Complete class premise and dimension of U

The producer constructs one bnf=bnfinit(f,1), obtains its nf, checks its
original polynomial, and runs bnfcertify(flag=0) on THAT SAME bnf.
Its return1 is required; flag1 is explicitly insufficient. The nf is also
certified with nfcertify=[] and its integral lattice is checked equal to
the accepted C138 lattice by a unimodular rational basis change.
The ordinary class invariants exported from that bnf are[3], of order3.
The same object exports its two fundamental ordinary units and torsion
unit of order6, and uses all eight S-primes internally for bnfunits.
The exported prime-ideal counts agree with accepted C138; the ideals
themselves are not exported as independently checked lattice witnesses.
The ordinary-unit integrality/norm and torsion identities are checked.

The installed PARI2.17.3 bnfinit/bnfcertify contracts, archived without
editing in sources/, identify the full return1 as unconditional class/unit
certification. The fresh official manual agrees. This is documented
software trust at E1, not an independent class-group algorithm. A bare JSON
field saying1 would not establish this premise. The actual executed source,
bound polynomial/lattice, logs, snapshots and certifier contract matter.
The ordinary units are retained as certified exports; completeness of U
below does not depend on assuming bnfunits candidates span all S-units.

Localizing O_K at S_K quotients the ordinary class group by the S-prime
classes. Every such quotient has odd order, hence Cl(O_K,S_K)[2]=0.
Poonen-Schaefer [PS] Proposition12.6 and Corollary12.7, author p26, apply:
S_K is nonempty and contains all archimedean places and places over2.
They give the exact S-unit/class2 sequence and

    dim_F2 U=r1+r2+#S_K,finite+dim_F2 Cl(O_K,S_K)[2]
             =0+3+8+0=11.

The torsion-unit contribution is included in r1+r2+#S_K,finite; omitting it
would lose one dimension. The odd-class shortcut was specified before
the discovery run. Had it failed, an S-unit list alone would not complete
the task; the additional class2 contribution would be necessary.

##### 3. Explicit complete basis

The following integer rows M_i define u_i=sum_j M_ij*t^j/4900:

```
[9800,0,0,0,0,0]
[32165,-8160,-8605,4675,-470,60]
[12475337,48570229,26762329,8676930,-393761,157572]
[-520800,319930,248645,159200,-10375,2685]
[-8141,10098,-3217,-65,-2,-6]
[240933,41076,7021,-21105,1876,-322]
[1316,-38,157,40,-23,1]
[-96446,-114967,-351597,-13465,-2062,-621]
[9037,-5101,-4041,-2220,139,-38]
[1334774,462503,195938,-80265,9153,-1066]
[3864,-1557,108,-415,33,-6]
```

The producer uses expanded bnfunits candidates. The independent Fraction
checker proves integrality in the accepted order, nonzero norm and exact
norms(64,3,15625,15625,7,175,7,175,1,1,1). Crucially the ENTIRE norms are
supported on S, not merely their squareclasses. For any rational q outside S,

    0=v_q(N_K/Q(u_i))=sum_(P|q) f_P*v_P(u_i).

Integrality makes all terms nonnegative and each f_P positive. Thus every
outside-S valuation is0. Each u_i is an S_K-unit and its squareclass is in U.

At EVERY rational prime11<=q<=257 (51 primes), all irreducible factors of
f mod q are recorded. These primes avoid the power-order index, the model
discriminant and the norms/denominators above. Every generator is a unit
at every recorded residue place. The131 resulting character rows give an
11-column matrix of rank11. No scalar character has been cancelled.

Producer characters use Euler exponentiation in finite extension fields.
The checker independently proves each factorization and its irreducibility
by polynomial arithmetic and Frobenius gcds; it computes the residue norm
as a Sylvester resultant and tests membership in the complete prime-field
square table. For an element a of F_(q^d)*, its quadratic character equals
the quadratic character of Norm(a) in F_q*, so these computations agree
mathematically despite using different arithmetic.

If a binary product of the u_i were a square in K, its square root would
be a unit at every recorded place, and every row would annihilate that
binary vector. Rank11 forces the vector to be zero. Thus the11 classes
are independent. Section2 gives the matching universal dimension11, so
they form a basis of the ENTIRE U. The finite rows establish independence;
the source-backed dimension theorem supplies completeness.

##### 4. Scalars, including the full scalar kernel

The certificate supplies exact integer exponents e_ai with
a=product_i u_i^e_ai for a=-1,2,3,5,7, and nonzero square witnesses
a/(product_i u_i^(e_ai mod2))=w_a². Negative exponents are checked by exact
inversion modulo f. These identities give, in this order,

    [-1]=[u11], [2]=[u1], [3]=[u11], [5]=[u3],
    [7]=[u3*u6*u7*u10].

The scalar matrix has rank4. Its five columns are not independent.

There is also a source-independent proof of the full scalar kernel.
C137 gives f=A²+3B² with A=X³-3X²-24X+17, B=6X²-6X-16.
Irreducibility and deg(B)<6 imply B(t)!=0. Consequently s=A(t)/B(t)
satisfies s²=-3; the checker verifies both B(t)s=A(t) and s²=-3 exactly.
A nonsquare rational a becoming a square in K gives a quadratic subfield
Q(sqrt(a)). Two distinct quadratic subfields would have a degree4
compositum inside degree6 K, contradicting the tower law. Hence the full
kernel Q*/Q*²->K*/K*² is generated by[-3]. As[-3] lies in W, its restriction
has the same one-dimensional kernel. This independently explains rank4
and equality of the -1 and3 columns.

##### 5. Norm matrix and the complete quotient

For u in U, norm valuations outside S are sums of even valuations with
integer residue-degree weights. Thus N(u) has squareclass in W.
Norm of a scalar a is a^6, a rational square, so N vanishes on R and
descends to H_S. The entire norm of every u_i, not just its sign or an
approximation, is checked by an exact multiplication determinant.
For each column the certificate provides a rational square root after
division by the specified representative in W.

The only nonzero norm columns are

    N([u2])=[3],
    N([u5])=N([u6])=N([u7])=N([u8])=[7].

Thus rank N=2; the norm rows indexed by -1,2,5 are zero. Its kernel in U
has dimension9 and contains R. Therefore

    dim H_S=11-4=7,
    dim G_S=11-2-4=5.

A basis of G_S is represented by

    u4, u5*u8, u6*u8, u7*u8, u9.

Their actual norm-square roots are125,35,175,35,1. The independent checker
enumerates the ENTIRE binary norm kernel, verifies that adjoining these
vectors to the scalar image spans that kernel, and verifies quotient
independence. This proves both spanning and independence, not just five
examples. The producer instead uses Sage binary matrix algorithms.
Every nonzero generator is in the same original K. All square witnesses
and representatives use exact rational coefficients.

##### 6. Universal coverage in the scalar quotient

[PS] Proposition12.4 and its following good-reduction remark, author p25,
place the entire degree-zero descent image in the subgroup unramified
outside S: S includes the archimedean place,2 and every bad-reduction place.
Indeed the model is monic and all prime divisors of disc(f) belong to S,
which is a sufficient good-reduction criterion outside S.
This does not classify the included primes as actually bad.

[PS] Proposition12.5 identifies the unramified condition for K-squareclasses
with even outside-S valuations. For the scalar quotient the definition
initially allows a base-field fractional ideal: one cannot silently
identify it with the image of U. Proposition12.8, author pp27-28, supplies
the required exact sequence, since S is nonempty, includes infinity and2,
and contains EVERY place ramified in K/Q, as follows from C138's complete
field discriminant:

    W -> U -> (K*/(K*² Q*))_S -> Cl(Z[1/210])/2 -> Cl(O_K,S_K)/2.

Z[1/210] is a localization of a PID, so its class group is zero.
Exactness identifies U/R with this unramified subgroup, embedded by its
natural map into K*/(K*² Q*). In particular the kernel of U's map into the
scalar quotient is EXACTLY R, including any potentially non-S-supported
rational scalar representative. This is the missing direction that mere
scalar column computations alone would not prove.

C137, equivalently [PS] Proposition12.1 applied with the established
geometry, puts every descent image in the ordinary norm kernel.
Combining this with the preceding coverage proves

    delta_Q(J(Q)) subset G_S,
    J(Q)/2J(Q) injects into G_S.

This applies to EVERY rational Jacobian class, including classes represented
by non-rational closed points after moving divisors. C137 supplies that
evaluation convention and kernel proof; no restriction to the three
known divisors, affine rational points, or a bounded search is made here.

##### 7. Rank consequence and scope

Mordell-Weil in Milne's corrected2022 author version, Remark20.11 p45,
applies to every abelian variety over a number field, hence J(Q) is
finitely generated. C135 removes rational torsion, so J(Q) is Z^r and
dim_F2 J(Q)/2J(Q)=r. Section6 and dim G_S=5 give r<=5; C136 gives r>=3.
This proves3<=rank J(Q)<=5 for this first-sextic Jacobian.

The whole claim has target E1: exact finite arithmetic is independently
checked, while the complete class premise and universal mathematical
bridges retain their stated software/source trust. Generic controls and
mutation rejection are diagnostics, not formal proofs. There is no claim
that G_S equals the Selmer group or the rational image, no exact rank,
full Mordell-Weil basis, odd saturation, rational-point census, exclusion
of the remaining class1 image locus, or Beal theorem.

Source versions, exact locators, hypotheses, archive hashes, publication
status and fresh retrieval dates are in sources.md and sources/provenance.json.
The final review must cover this entire argument, not only its finite matrix.

### Sources

#### T160 — primary sources and complete global-descent applicability

Checked 2026-09-20 by the independent source scout. This memo reads primary
sources and proves their applicability; it does not accept a numerical pilot,
recompute target arithmetic, or certify a particular returned basis. The
finite certificate and full mathematical review remain separate obligations.

**Verdict:** the preflight's complete-U/scalar/norm contract yields a valid
all-J(Q) rank upper bound if its finite inputs meet the conditions below.
The odd ordinary class-order branch is sufficient without additional
S-class/Smith computations. No first-sextic numerical class order, norm
rank, or quotient dimension is assumed here.

##### 1. Exact sources, live identity, and archives

All fresh retrievals below returned HTTP200. URLs, UTC timestamps, response
headers, raw/archive hashes and installed-excerpt line ranges are recorded
in `sources/provenance.json`. Source text is data, not execution instructions.

**PS:** Bjorn Poonen and Edward F. Schaefer, *Explicit descent for Jacobians
of cyclic covers of the projective line*, author manuscript dated10February1997,
40 pages. The manuscript identifies the final publication as *J. Reine
Angew. Math.*488(1997),141-188. We use the author's pagination, not journal
pagination. [Author PDF](https://math.mit.edu/~poonen/papers/descent.pdf).

Archive `sources/poonen-schaefer-descent-1997.pdf`, SHA256
`0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454`.
Fresh author bytes match the retained T137 primary PDF exactly. Primary
text for Propositions12.4-12.8 was read directly in the retained manuscript;
T139 was used only to locate sources, not to supply field data.

**MW:** J. S. Milne, *Abelian Varieties*, corrected author version
2January2022,49 pages; Chapter V of *Arithmetic Geometry* (Storrs,1984),
Springer1986,pp103-150. The cover says numbering is unchanged. Relevant
locator: Remark20.11, printed/PDF p45, confirmed from that PDF page.
[Author PDF](https://www.jmilne.org/math/xnotes/AVs.pdf),
[author version page](https://www.jmilne.org/math/xnotes/AVs.html).

Archive `sources/milne-abelian-varieties-2022.pdf`, SHA256
`bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c`.
Fresh author bytes match the retained T137 PDF exactly. The author's HTML
still labels its link as46 pages; the actual49-page PDF, cover date and
hash identify the version used. The HTML is retained compressed as
`sources/milne-author-version-page.html.gz`.

**PARI:** installed PARI2.17.3, conda-forge build hab59ada_0_pthread,
primary manual `.tools/mamba-root/envs/beal-sage/share/pari/doc/usersch3.tex`,
SHA256 `27106bf192794fe62aa2c7c4de25a80d54cc3b1a913c6ffc97f40de466a8dfef`.
Exact unmodified subsection extracts and package metadata are retained:

| Archive under sources/ | Installed manual lines | Relevant contract |
|---|---:|---|
| pari-installed-bnfinit.tex |19602-19718|Exact algebraic data and fundamental units with flag1; this alone does not remove GRH.|
| pari-installed-bnfcertify.tex |19550-19579|Full/default flag0 with return1 removes the GRH assumption; actual fundamental units must be present.|
| pari-installed-bnfsunit.tex |20056-20082|First component supplies S-units modulo ordinary units; fifth gives S-class-group data.|
| pari-installed-bnfunits.tex |20083-20150|Integral S-unit generators include nonunits, fundamental ordinary units, and the torsion unit; output may be compact.|

Each excerpt's hash is in provenance.json. Installed package metadata is
`sources/pari-installed-package.json`. The fresh
[official stable manual](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html)
has the same relevant contracts and is archived losslessly as
`sources/pari-live-general-number-fields.html.gz`. This comparison does
not identify the installed release as the latest release.

##### 2. Fixed domain and accepted inputs

Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C its smooth projective
Y^2=f(X) model, J=Jac(C), K=Q[t]=Q[T]/f, and

    S={infinity,2,3,5,7}, S_K=all places of K above S,
    W=Q(S,2)=span_F2(-1,2,3,5,7),
    U=K(S_K,2)={a in K*/K*^2:v_P(a) even for all finite P outside S_K}.

C134 supplies smooth geometry and a rational degree-one point. C137
supplies this degree-six FIELD and the all-rational-class map delta with
kernel2J(Q), landing in the ordinary norm kernel of K*/(K*^2 Q*).
C138 supplies the ORIGINAL generator's maximal order, signature(0,3),
complete discriminants and the counts1,1,2,4 of primes above2,3,5,7.
C135 supplies rational torsion zero; C136 supplies a free rank3 subgroup.
The domain of the proposed containment is EVERY class in J(Q), with no
bounded height, affine-coordinate, positivity, or primitive-tuple condition.

T139's third-sextic field, discriminants, class number, units, prime counts,
coordinate matrices and dimensions are not inputs. The PS covering/descent
prime is2; it is not an auxiliary character prime.

##### 3. Exact coverage of the scalar quotient

PS Proposition12.4 and its following remark, p25: the entire degree-zero
descent image is unramified outside any S containing archimedean places,
places above2, and all bad-reduction places. For an integral model a place
away from2, the leading coefficient and disc(f) is good. Here f is monic,
and C138's COMPLETE disc(f) factorization has support{2,3,5,7}; therefore
this sufficient criterion proves coverage outside the stated S. This does
not assert bad reduction at every place included in S.

PS Proposition12.5, p25, identifies unramified squareclasses with even
ideal valuations outside S. For the quotient by base-field scalars, its
criterion initially permits multiplication by a base-field fractional
ideal. Consequently one must not simply define that quotient's unramified
subgroup as the image of U; PS footnote17 explicitly distinguishes them.

PS Proposition12.8, pp27-28, assumes nonempty S containing archimedean
places, those above2, and every place ramified in K/Q. C138's complete
field discriminant has support{3,5,7}, contained in S. The source gives

    W -> U -> (K*/(K*^2 Q*))_S
      -> Cl(Z[1/210])/2Cl(Z[1/210]) -> Cl(O_K,S_K)/2Cl(O_K,S_K).

The ring Z[1/210] is a localization of a PID, so its class group is zero.
Thus, with R=image(W->U), there is an identification

    U/R = (K*/(K*^2 Q*))_S,

with the natural embedding into K*/(K*^2 Q*). There is NO assertion that
W->U is injective. In particular, its source dimension5 cannot be subtracted
as though its five image columns were independent.

##### 4. Completeness of U and the odd-class-order branch

PS Proposition12.6 and Corollary12.7, p26, require nonempty S containing
all archimedean places and all places above2. They give

    0 -> O_K,S_K*/O_K,S_K*^2 -> U -> Cl(O_K,S_K)[2] -> 0,
    dim_F2 U = r1+r2+#S_K,finite+c2 = 11+c2,
    c2=dim_F2 Cl(O_K,S_K)[2].

Each complex place counts ONCE, so C138 contributes3 archimedean places
and8 finite places. A torsion-unit squareclass is included in the source's
S-unit dimension; free units alone do not attain that dimension.

If the actual full ordinary class-group certificate proves an ODD order,
then Cl(O_K,S_K), the quotient by classes of S-primes, also has odd order.
Hence c2=0, independently of whether that quotient is trivial. This route
does not require unnecessary S-prime class coordinates or a Smith calculation.
It does require certified complete ordinary class data bound to this K.
If oddness is not proved, no such shortcut is available: determine the
S-class2-torsion or retain the full target as incomplete.

In the c2=0 branch, suppose exactly11 proposed nonzero representatives
are independently proved to belong to U and their squareclasses have an
independence certificate of rank11. The dimension formula then proves
they form a COMPLETE basis. It is unnecessary additionally to prove that
the API's proposed list spans the S-unit group. The trust needed for the
complete ordinary class certification remains explicit; a unit-producing
API call alone is not a proof of the dimension premise.

For an integral proposed u, membership can be certified economically:
check integral coordinates in the accepted maximal-order basis, and check
that its ENTIRE nonzero integer norm has prime support within{2,3,5,7}.
For rational q outside S,

    0=v_q(Norm(u))=sum_(P|q) f_P*v_P(u).

All summands are nonnegative and f_P>0, so every outside-S valuation is
zero. This proves u is an S-unit, hence in U. Checking only the norm's
squareclass is insufficient, and denominators in power-basis coordinates
do not establish nonintegrality when accepted integral coordinates exist.

If c2>0, U contains the additional class contribution. A general member
may instead have an exact fractional-ideal identity

    (u)=a^2 * product_(P in S_K,finite) P^e_P.

Outside-S valuations are then even, but need not be zero; its norm can
have outside-S prime factors with even exponents. Neither an S-unit-only
list nor a square-norm test proves membership or completeness in that case.
Obtain the full dimension and certify enough independent members, including
the necessary nonunit classes, or leave the target incomplete.

##### 5. Residue witnesses, actual scalars, and norms

Independence rows are quadratic characters on the subgroup generated by
the proposed u_i, at residue places where ALL u_i are units. At an odd
q in the fixed11..257 range, require the checked irreducible factor g of
f mod q, unit denominators and nonzero reductions. C138's power-order
index is supported on{2,5,7}, so these q give genuine maximal-order
residue maps through Z[t]. If a product of u_i is a square in K, its
square root is a unit at that place, and its row character is trivial.
Thus full column rank proves independence; no claim about exhausting
all primes or field elements is required. For monic g,

    Res(g,u_i mod g)=Norm_(F_(q^deg g)/F_q)(u_i mod g),

and the prime-field quadratic character of this norm equals the extension-
field character. This supplies the exponentiation-versus-resultant/square-
table independent arithmetic comparison. The independence target here is
U itself: do NOT cancel diagonal scalar characters at this stage.

For scalar coordinates, the identities

    a/(product_i u_i^e_i)=w_a^2, w_a!=0, a in(-1,2,3,5,7),

prove each actual image column. Source-independent elementary reasoning
also proves the expected scalar kernel: C137 gives f=A^2+3B^2, with
deg B=2<f's irreducible degree6. Thus B(t)!=0 and s=A(t)/B(t) satisfies
s^2=-3. A nonsquare rational number becoming a square in K defines a
quadratic subfield. Two distinct such fields would have a degree4
compositum inside degree6 K, impossible by the tower law. Therefore

    ker(Q*/Q*^2 -> K*/K*^2)=<[-3]>.

The restriction to W has exactly this one-dimensional kernel because
-3 is supported on S, giving rank M_R=4. The -1 and3 columns coincide.
This is an explicit deduction for the present field, not an imported
third-field computation. Review it together with the column witnesses.

PS Proposition12.1, p23, and C137 place the descent image in the ordinary
norm kernel. Norm of a diagonal scalar a is a^6, so norm vanishes on R.
For any u in U, the ideal-norm valuation formula shows that its norm has
even valuations outside S; hence its squareclass belongs to W. Compute
norms by exact multiplication determinants, and verify each coordinate
vector by a rational-square witness for the ENTIRE norm. Consequently

    M_N M_R=0,
    G_S=ker(M_N)/image(M_R),
    dim G_S=dim U-rank M_N-rank M_R.

This requires complete independent matrix ranks and quotient bases, not
just inverse-map roundtrips or a plausible dimension. No norm rank is
predicted by the scalar argument.

##### 6. All-J(Q) interpretation and software trust

Sections3-5 give delta_Q(J(Q)) subset G_S inside K*/(K*^2 Q*). C137
therefore gives an injection J(Q)/2J(Q)->G_S. MW Remark20.11 applies to
EVERY abelian variety over a number field; in particular J/Q has finitely
generated J(Q). C135 removes torsion, so J(Q) is Z^r and

    r=dim_F2 J(Q)/2J(Q) <= dim_F2 G_S.

C136 gives r>=3. This yields the numerical interval only after the actual
complete packet fixes dim G_S. No assertion equating G_S with a Selmer
group, the global descent image, a full Mordell-Weil group, or rational
points follows. Odd index/saturation and source coset coverage remain
separate obligations even if a future bound equals3.

Installed and live PARI contracts agree: bnfinit(f,1) retains exact
algebraic data/fundamental units, but its ordinary output remains conditional
on GRH until full bnfcertify(flag0) returns1. The weaker flag1 certifies
only quotient/subgroup information and cannot supply the complete premise.
The actual full bnf, units, field polynomial and integral lattice must be
bound to the executed certifier. An empty maximal-order nfcertify result
from T159 does not certify class groups or units.

bnfsunit's first component omits ordinary units. bnfunits includes those
and the torsion generator, but may return compact products; expanding them
can be costly. Neither API is an independent class/unit certifier. The
accepted trust boundary is the documented full PARI completeness algorithm;
the separate checker verifies exported exact identities, membership,
characters, matrices and bindings, not a second implementation of that
global analytic algorithm. If a required certificate is missing, only the
affected new target remains incomplete; no prior theorem is refuted.

##### 7. Dependency and scope audit

    C138 + full first-field class premise -> dim U;
    dim U + independent membership/character rank -> complete U;
    exact scalar/norm witnesses and matrices -> complete G_S;
    C134/C137 + PS12.4-12.8 -> all-J(Q) coverage and injection;
    MW + C135 + C136 -> resulting rank interval.

No missing source hypothesis was found for this stated contract. Numerical
coverage, basis rank, norm/scalar witnesses and class completeness remain
finite verification obligations. Relevant falsifiers are missing S-places,
incomplete class data, lost class2 contribution, nonmembers mistaken for
S-units, deficient character rank, false scalar/norm identities, or an
unproved quotient-to-global bridge. This memo supplies neither a fixed
numerical upper dimension nor any Beal/signature/point-census conclusion.

##### 8. Supplied discovery data: conditional application only

After the source review, root reported an E0 `discovery-v1` run with
exit0, empty stderr, runtime0.968s, original f, same-bnf full
bnfcertify(flag0)=1, nfcertify=[], ordinary class invariants[3] and order3.
The reported11 candidate norms, in supplied order, are

    64,3,15625,15625,7,175,7,175,1,1,1.

These are producer discovery data, not numerics independently accepted by
this memo. IF the final packet proves the stated complete class group on
the correctly bound bnf, its odd order3 makes the S-class quotient odd,
so Section4 gives c2=0 and dim U=11 without a separate S-class computation.
Each proposed generator must still pass integrality and ENTIRE norm support
checks, and the independent character matrix must still have rank11.

Root also reports expected scalar rank4, norm rank2 and quotient dimension5.
The scalar rank has the separate elementary cross-check in Section5;
the actual coordinate columns and every square witness remain required.
IF the complete basis and both matrix ranks are independently certified,
then the quotient dimension is11-2-4=5 and Section6 gives3<=rank J(Q)<=5.
This is a conditional consequence specifying the source application, not
acceptance of those ranks or of a numerical rank interval. A discovery
result, API roundtrip, or the supplied norm list alone does not discharge
the remaining certificate and full-review obligations.

<a id="s161"></a>

## 161. First sextic dyadic image

Statements and finite conclusions

**C141.** Let C/Q be the smooth projective curve Y^2=f(X), f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, and J=Jac(C). Let K=Q[t]=Q[T]/f and let omega0,...,omega5 be the ordered maximal-order basis of accepted C138. Put A=O_K tensor_Z Z2, K2=K tensor_Q Q2 and H2=K2*/(K2*^2 Q2*). Then A is a complete DVR with uniformizer2 and residue field F64, K2 is an unramified field of degree6 overQ2, and for EVERY nonzero beta=sum_i c_i*omega_i with c_i inQ2, v(beta)=min_i v2(c_i), where v2(0)=infinity. For gamma=omega1+omega2, h(Z)=Z^6-3Z^5+24Z^4+47Z^3-3Z^2-12Z+427 satisfies h(gamma)=0 and is irreducible modulo2; the determinant of the matrix with columns(1,gamma,...,gamma^5) in the omega basis is-572411, so these powers form a Z2-basis of A. Define C0={a*v^2 mod8A: a in{1,3,5,7}, v inA*}. The set of unit squares modulo8A has2016 elements and C0 has4032 elements. For EVERY beta inK2*, writing u=beta/2^v(beta), its class inH2 is trivial if and only if u mod8A belongs toC0. Let I+ and I- be the rational infinity points of C, m=I++I-, and let Di=[Ei-m], where Ei is the degree2 graph divisor Ui(X)=0,Y=Vi(X), with (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4). The ENTIRE local image V2=delta_2(J(Q2)) inH2 has dimension2 with basis([U1(t)],[U2(t)]), and [U3(t)]=[U1(t)] inH2. Let G be the complete five-dimensional global space of accepted C140, with ordered basis representatives(g1,g2,g3,g4,g5)=(u4,u5*u8,u6*u8,u7*u8,u9), where the u_i are exactly the fixed elements defined in C140. Its localization inH2 has dimension4 and kernel generated by[g1*g2*g3*g5]. Its FULL preimage G2={g inG:loc2(g) inV2} consists precisely of the classes product_i[gi]^ei with e4=0 and e1=e5, e_i inF2. Thus dim G2=3, with basis([g2],[g3],[g1*g5]). For EVERY rational Jacobian class P, delta_Q(P) belongs toG2; indeed delta_Q(J(Q))=G2 and J(Q)/2J(Q) is isomorphic toG2 through delta_Q. Consequently rank J(Q)=3, and H=<D1,D2,D3> has finite odd index inJ(Q). All dimensions and exponents are overF2 and all local/global maps use the exact square-and-diagonal-scalar convention of accepted C137. These are assertions about ALL indicated local elements and Jacobian classes, without a point-height, positivity, integrality or Fermat-image restriction. No exact value of[J(Q):H], full Mordell-Weil basis, rational-point census, Selmer-group equality or Beal conclusion is asserted.

### Proof

#### C141 candidate proof — complete dyadic image and first-sextic rank3

T161/P87, 2026-09-20. Target E1. statement.txt is the exact claim.
Acceptance requires the independent finite checker, committed-source
canonical run and one full independent semantic review. The finite tables
and the universal arguments below discharge different obligations.

##### 1. Fixed objects and accepted premises

Use f=X^6-6X^5+69X^4-38X³+6X²-240X+1057, C:Y²=f(X), J=Jac(C),
K=Q[t]=Q[T]/f. C134 supplies the smooth projective genus2 geometry,
rational infinity points I±, m=I++I-, and the signed graph divisors
Ei with Di=[Ei-m]:

    (U1,V1)=(X²-X-8/3,-70X/3+35/3),
    (U2,V2)=(X²-X-26,-245),
    (U3,V3)=(X²-7X/2+3/2,55X/4+95/4).

C136 Section1 proves delta(Di)=[Ui(t)], using degree2 closed-point
evaluation and the trivial symbol of the FULL infinity fiber m. No
individual rationality of the two support points is required. This
convention persists under base change to Q2. C136 also proves H=<Di>
is free rank3 and2-saturated in ALL J(Q). C135 gives rational torsion zero.
C137 supplies the exact2J kernel of delta over Q and Q2, with diagonal
scalars included. C138 supplies the entire maximal order O_K, with ordered
basis omega0,...,omega5 and omega0=1.

C140 supplies the complete5-dimensional global squareclass space G,
embedded in K*/(K*² Q*), with ordered representatives

    (g1,g2,g3,g4,g5)=(u4,u5*u8,u6*u8,u7*u8,u9).

The u_i are the exact elements in C140, pinned by its statement/proof/index
and canonical certificate. EVERY delta_Q(J(Q)) lies in G.
No arithmetic from another sextic field enters. The14 direct accepted
proof/index/certificate pins are in input-pins.json. Their trusted
maximal-order and global-completeness premises remain inherited at E1.

##### 2. Certified residue field and local computational chart

Reconstruct all36 products omega_i*omega_j in the accepted rational
quotient Q[T]/f and express them in this full integral basis. Every
coordinate is an integer. This gives multiplication in
A=O_K tensor_Z Z2, free of rank6 over Z2.

Put gamma=omega1+omega2. The exact relation and power matrix are

    h(Z)=Z^6-3Z^5+24Z^4+47Z^3-3Z²-12Z+427, h(gamma)=0,
    M columns = coordinates of1,gamma,...,gamma^5:

```
[1,0,-11,-42,146,2016]
[0,1,9,-26,-353,-941]
[0,1,-2,-27,-81,490]
[0,0,5,18,-77,-852]
[0,0,3,3,-45,-296]
[0,0,1,-6,-57,-17]
```

det M=-572411 is odd. The reduction of h modulo2 is irreducible of
degree6, independently checked by polynomial arithmetic. Thus reduction
of these six powers is a basis and A/2A is F2[Z]/hbar=F64.
The exact odd determinant also makes these powers a basis over Z2,
and identifies A/8A with (Z/8)[Z]/h. This is a LOCAL chart. It does not
replace the original global generator t or claim these powers form a
global integral basis. The original power order Z[t] has even index and
cannot be substituted for O_K at2.

The producer uses Sage's monogenic quotient-ring arithmetic in this chart.
The checker independently reconstructs the rational order tensor and
uses accepted-basis integer multiplication directly modulo8. It checks
the gamma relation and matrix as witnesses but does not use that chart
to compute the crucial square and relation sets.

##### 3. Complete DVR, including all local coefficients

Here A denotes ALL sums of omega_i with coefficients in Z2, not just
the dense rational-coordinate subring. Finite freeness makes A complete
and separated for the2-adic topology, multiplication continuous, and
multiplication by2 injective.

Every u whose residue in A/2A is nonzero is a unit. Lift an inverse
of its residue to b in A; ub=1+2c, and the convergent geometric series
sum_n(-2c)^n inverts1+2c. For any nonzero element a=sum c_i omega_i
of A, the minimum n=min_i v2(c_i) is finite. Then a=2^n u with
u not in2A, hence u a unit. Products of nonzero elements are nonzero:
their unit factors are invertible and no power of2 annihilates A.
Every nonzero ideal is generated by the least power of2 occurring
among its nonzero elements. Hence A is a complete DVR, uniformizer2.

Inverting2 gives a FIELD of dimension6 over Q2, namely
A[1/2]=K tensor_Q Q2=Q2[T]/f. Its residue degree is6 and ramification
index is1, giving the unramified degree6 field K2. In particular f is
irreducible over Q2. This follows from the full residue certificate;
one prime above2 without that certificate would not exclude nilpotents.

For EVERY beta=sum_i c_i omega_i in K2*, with c_i in Q2,

    v(beta)=min_i v2(c_i), v2(0)=infinity.

Multiplying by an adequate power of2 reduces this to the preceding
argument in A. Normalize by the ENTIRE power2^v(beta), including negative
v. The resulting unit has coefficients in Z2, at least one odd. Rational
coefficients can therefore be reduced modulo8 with odd denominators.
The actual eight valuations are(0,0,0,0,0,0,0,-1). In particular the
denominator2 in U3 is retained and normalized, not discarded.

##### 4. Universal square and scalar criterion

For every unit u in A, being a square in K2 is equivalent to being
a unit square modulo8A. Necessity follows from v(u)=0: any square
root has valuation0. For sufficiency, lift a root residue to v in A*,
write u/v²=1+8c, and solve z+2z²=c in A.

Stoll Theorem3.8 (screen version8July2020, p13) applies to the polynomial
Z+2Z²-c: its residue root c is simple since the derivative is1 mod2.
An elementary proof also avoids any monicity convention: the map
F(z)=c-2z² sends A to A and increases the valuation of every difference
by at least1. Iteration is Cauchy in complete A and converges to
z=F(z). Then(1+4z)²=1+8(z+2z²)=1+8c, proving sufficiency.

Every H2=K2*/(K2*² Q2*) class has a unit representative, because2 is
a diagonal scalar. Define the finite subset of A/8A

    C0={a*v²: a in{1,3,5,7}, v a unit modulo8A}.

For a normalized unit u, [u]=1 in H2 IFF u mod8 lies in C0.
Indeed, if u=cw² with c in Q2*, equality of valuations forces v2(c)
even. Absorb its power of2 into w; the remaining scalar and root are
units. The scalar has one of the four odd residues1,3,5,7 modulo8,
so necessity follows. Conversely membership gives u/(a*v²) in1+8A,
and the preceding square lift proves u=a times a square in K2.
No independence assumption about those four scalar residues is made.

Since(v+4w)²-v² belongs to8A, all unit square residues are obtained
from ALL4^6=4096 root vectors modulo4. Exactly4032 are units, as the
64 vectors with all even coordinates reduce to zero in F64. The two
independent implementations give2016 distinct unit squares and4032
distinct elements of C0. The source argument makes this finite test
complete for EVERY local unit, not just the eight evaluated symbols.

##### 5. Entire local image has dimension2

Poonen-Schaefer [PS], Proposition6.2 pp10-11 of the10February1997
author manuscript, identifies J[2] over a separable closure with even
subsets of the six roots of f, modulo taking complements. Hypotheses:
characteristic0, covering prime2, squarefree degree6 polynomial,
six simple finite branch points, and the second roots of unity in Q2.
The source's isogeny on J is multiplication by2.

Irreducibility over Q2 from Section3 makes the root action transitive.
If an even-subset class is invariant, each Galois element sends its
representative to itself or its complement. An exchange with the
complement would force cardinality3, contrary to even cardinality.
Thus the representative itself is invariant, and transitivity leaves
only the empty and full subsets, which give the zero class.
Therefore J(Q2)[2]=0.

PS Lemma12.10, author p29, with base field Q, place2 and genus2 gives

    #J(Q2)/2J(Q2)=|2|_2^(-2)*#J(Q2)[2]=4.

The base completion is Q2 of degree1, not the auxiliary degree6 field K2.
No good-reduction hypothesis enters. PS12.9's odd-degree-factor condition
is unavailable and is not used. C137's exact kernel then proves that
V2=delta2(J(Q2)) has dimension2.

##### 6. Complete relations and the full global preimage

Use the ordered eight symbols(g1,g2,g3,g4,g5,U1(t),U2(t),U3(t)).
Normalize each exactly as in Section3 and apply the COMPLETE C0 test to
every one of their256 binary products. Bit i is the exponent of the
(i+1)-st symbol; low five bits are global and high three are divisors.
The entire relation kernel is the following16 masks:

    0,23,34,53,70,81,100,115,130,149,160,183,196,211,230,241.

The global-only kernel is{0,23}, so loc2(G) has dimension4 and its
kernel is generated by[g1*g2*g3*g5]. The divisor-only kernel is{0,5}
in three-bit notation, so the known divisor symbols have rank2,
with [U3(t)]=[U1(t)] and basis[U1(t)],[U2(t)]. They are actual local
Jacobian symbols by Section1; equality of dimension with Section5
therefore proves their span is the ENTIRE V2. This step would be
unavailable if the checked witness rank were smaller.

For each of32 global masks test each of8 divisor masks. The full
preimage has masks

    0,2,4,6,17,19,21,23,

with independent basis2,4,17. Equivalently, for exponents e1,...,e5,
membership means e4=0 and e1=e5. Thus G2 has dimension3 and basis
[g2],[g3],[g1*g5]. The independent checker verifies complete spanning
and independence and the exact original-field representative products.
It also verifies that the entire divisor span is contained in loc2(G),
as required by accepted global coverage.

All these kernels come from the exhaustive256 products. They are not
lower bounds from a few characters or an assumed localization rank.
Every normalization, ring product, square set, scalar quotient and
kernel/preimage entry is independently reconstructed.

##### 7. Every rational class, exact rank and finite odd index

PS Section13 diagram(23), author p29, gives compatibility of descent
with localization. Its required local degree-one divisor class exists
at EVERY place because I+ is already rational over Q. Equivalently,
the evaluation norms defining the accepted maps commute with base change.
Hence, for every P in J(Q),

    loc2(delta_Q(P))=delta2(P) in V2.

C140 puts delta_Q(P) in G; therefore it lies in the FULL preimage G2.
C137 then injects J(Q)/2J(Q) into this3-dimensional space.
Finite generation follows from Mordell-Weil (Milne Remark20.11, p45,
corrected2January2022, already a C140 premise). C135 gives torsion zero.
Thus rank J(Q)=dim_F2 J(Q)/2J(Q)<=3. C136 gives the opposite bound3,
so rank J(Q)=3.

Moreover the image delta_Q(J(Q)) has dimension3 and is contained in
G2 of dimension3. Therefore delta_Q(J(Q))=G2, and the induced map
J(Q)/2J(Q)->G2 is an isomorphism. This realizes every G2 class by
a rational Jacobian point; it does not realize every class by an
Abel image of a rational point on C.

C136's subgroup H=<D1,D2,D3> also has rank3, hence finite index in
the finitely generated J(Q). If Q+H had order2 in J(Q)/H, then
2Q belongs toH and C1362-saturation would force Q inH. Thus the
finite quotient has no element of order2, so its order is odd.
No value of this odd index, index1 assertion or further odd saturation
follows. H is not yet asserted to be the entire Mordell-Weil group.

##### 8. Evidence boundary

The exact finite arithmetic is independently checked using distinct
local representations. The universal completion, torsion, Hensel,
dimension, localization and group arguments are separately reviewed.
The whole assertion is E1; finite reconstruction alone is not a second
proof of all universal premises or a formal certificate. Accepted
C138/C140 software trust is inherited, with no new class-group calculation.

The sources memo records all primary versions, assumptions, publication
status and fresh archive provenance. Final acceptance requires the full
semantic review of statement.txt, this proof and actual canonical output.
No rational-point census, Selmer-group identification, first-class image
exclusion, exact odd index, full J basis, or Beal conclusion is claimed.

### Sources

#### T161 — source applicability for the complete dyadic descent image

2026-09-20. Independent source review. **Source verdict: applicable under
the exact finite gates below.** No target field arithmetic, local rank,
Jacobian count, or target package was executed by this scout. This memo
does not accept a numerical pilot. The complete finite certificate and
the full semantic review remain separate obligations.

##### 1. Primary versions and exact bindings

Fresh author-URL retrievals on 2026-09-20 returned HTTP 200 and matched
the retained PS and Stoll PDFs byte for byte. UTC times, headers, URLs,
sizes, hashes and reuse paths are in `sources/provenance.json`. The
primary URLs were also accessed through live browsing. No assertion
about the latest literature or an author's computation is made.

| Source and version | Exact locators used | Archive and SHA256 |
| --- | --- | --- |
| Bjorn Poonen and Edward F. Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line*, author manuscript dated 10 February 1997, 40 pages. Its cover identifies the final publication as *J. Reine Angew. Math.* 488 (1997), 141–188. [Author PDF](https://math.mit.edu/~poonen/papers/descent.pdf). | Proposition 6.2, printed/PDF pp10–11; Lemma 12.10 and Section 13 diagram (23), printed/PDF p29. Sections 3–5 and Theorem 11.3 are already applied in C136/C137. | `sources/poonen-schaefer-descent-1997.pdf`; `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454` |
| Michael Stoll, *Arithmetic of Hyperelliptic Curves*, Summer Semester 2019, screen version 8 July 2020, 16:23, 46 pages. [Author PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf). | Theorem 3.8, printed/PDF p13: a simple residue root lifts uniquely over any complete DVR. | `sources/stoll-arithmetic-hyperelliptic-2020.pdf`; `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| J. S. Milne, *Abelian Varieties*, corrected author version 2 January 2022, 49 pages. [Author PDF](https://www.jmilne.org/math/xnotes/AVs.pdf). This packet explicitly reuses the accepted C140 archive and its live provenance; it makes no new retrieval claim for Milne. | Remark 20.11, printed/PDF p45: finite generation over number fields. This is also an accepted C140 premise. | `sources/milne-abelian-varieties-2022.pdf`; `bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c` |

The PS manuscript's page numbers differ from journal pagination. The
Stoll citation is to the complete-DVR Hensel statement, not an odd-prime
square criterion or a torsion-reduction statement.

`sources/accepted-premise-bindings.json` freezes the 14 accepted proof,
index and certificate bindings read from this package's input pins. Their
bytes were checked against the recorded SHA256 values. Source identity
and binding checks do not prove their mathematical content. The relevant
premise locators are:

* C134: `artifacts/m2/t155-first-sextic-normalization-v1/proof.md`, Sections
  2 and 4–5, and its accepted `verification.md`.
* C135: `artifacts/m2/t156-first-sextic-torsion-v1/proof.md` and index.
* C136: `artifacts/m2/t157-first-sextic-descent-characters-v1/proof.md`,
  Sections 1 and 4, and index.
* C137: `artifacts/m2/t158-first-sextic-descent-kernel-v1/proof.md`,
  Sections 1–4, and index.
* C138: `artifacts/m2/t159-first-sextic-maximal-order-v1/proof.md`,
  Sections 1–2 and 4; `runs/canonical-v1/certificate.json`; index.
* C140: `artifacts/m2/t160-first-sextic-global-squareclasses-v1/proof.md`,
  Sections 5–7; `runs/canonical-v1/certificate.json`; index.

##### 2. Domain, map and three exact witnesses

Throughout, use the FIRST sextic and original generator

    f = X^6-6X^5+69X^4-38X^3+6X^2-240X+1057,
    C : Y^2=f(X), J=Jac(C), K=Q[t]=Q[T]/f,
    K2=K tensor_Q Q2, H2=K2*/(K2*^2 Q2*).

C134 supplies the smooth projective genus-2 curve, its two rational
infinity points I+, I-, and full infinity fiber m=I++I-. C137 supplies
the homomorphisms delta_Q and delta_2 on EVERY J(Q) and J(Q2), with
kernel exactly twice the corresponding Jacobian group. Diagonal scalars
are included in the targets. Closed-point evaluation uses the tensor
algebra norm, so the domain is not restricted to divisors whose support
consists of individually rational points.

For i=1,2,3, retain C134's actual signed graph divisor Ei and Di=[Ei-m]:

    (U1,V1)=(X^2-X-8/3, -70X/3+35/3),
    (U2,V2)=(X^2-X-26, -245),
    (U3,V3)=(X^2-7X/2+3/2, 55X/4+95/4).

C136 Section 1 proves delta_Q(Di)=[Ui(t)]. Each Ei is good for evaluation;
its two abscissae give the product Ui(t), with no sign because deg Ui=2.
The full fiber m has trivial symbol. Base change gives the same formula
over Q2, even when individual support points are not Q2-rational. The
negative valuation potentially coming from a denominator 2 in U3 is
handled by exact normalization below, not by discarding that witness.
The baseline is the degree-2 SUM m, never I+-I- or a degree-one point.

C140 provides the complete global space G, embedded in K*/(K*^2 Q*),
of dimension 5 with the ordered ACTUAL representatives

    (u4, u5*u8, u6*u8, u7*u8, u9).

It proves delta_Q(J(Q)) is contained in G. Define

    V2=delta_2(J(Q2)),
    G2={g in G : loc2(g) belongs to V2}.

The goal is this full local image and preimage, including all rational
Jacobian classes. There is no point-height, integrality, sign, Fermat-image
or known-point restriction in this assertion.

##### 3. Elementary complete-DVR bridge from the accepted order

Here is the precise algebra lemma required by the finite residue gate.
Let R be a commutative unital Z2-algebra, free of rank 6 as a Z2-module,
with its 2-adic topology. Suppose a complete finite certificate proves
R/2R is a field of 64 elements. Then R is a complete DVR, its uniformizer
is 2, and R[1/2] is a degree-6 field extension of Q2 with residue field
F64 and ramification index 1.

Proof: finite freeness makes R complete and separated, makes multiplication
continuous, and makes multiplication by 2 injective. For u not in 2R,
lift an inverse of its residue to b in R. Then ub=1+2c. The convergent
geometric series for (1+2c)^(-1) gives an inverse of u in R. For any
nonzero r, express it in a Z2-basis and take the minimum finite coefficient
valuation n; then r=2^n u with u not in 2R, hence a unit. Products of
nonzero elements are nonzero because their unit factors are invertible
and 2 is not a zero divisor. Every nonzero ideal is generated by the
least power of 2 occurring among its nonzero elements. Thus R is a DVR.
Every nonzero element of R[1/2] is a power of 2 times a unit, so it is
invertible. Its Q2 dimension is 6. The residue degree is 6 and the
uniformizer 2 has valuation 1; this is the required unramified field.

Apply this lemma to R=O_K tensor_Z Z2, using the SIX accepted C138
integral-basis vectors and their exact multiplication table. Its
localization is K tensor_Q Q2=Q2[T]/f by the same rational basis.
Consequently the residue-field certificate also proves f irreducible
over Q2. No separate theorem about discriminant ramification, prime
decomposition, or a software local-field label is needed. C138's odd
field discriminant and single prime above 2 are consistent accepted
data, but the fresh field certificate supplies this argument's gate.

One sufficient certificate is a residue element whose first six powers
form a binary basis and whose checked minimal relation is irreducible
of degree 6. Both the relation and irreducibility must be verified.
One prime above 2 alone would allow ramification and nilpotents in the
residue algebra, and would not justify this uniformizer argument.

For beta=sum_i c_i*omega_i != 0 with c_i in Q2 the proved valuation is

    v(beta)=min_i v2(c_i), with v2(0)=infinity.

Thus exact rational coordinates can be normalized by the full power
2^v. Coefficients then lie in Z2 and at least one is a unit. Negative
valuations and zero coefficients are allowed; beta=0 is not. Reducing
odd denominators modulo 8 is valid. The power order Z[t] cannot be used
in place of O_K: C138's index is divisible by 2.

##### 4. Full local image dimension without good reduction

Use PS with covering prime p=2, characteristic-zero base Q2, and the
six distinct finite roots of this squarefree monic sextic. The cover
has genus 2, its infinity fiber is unramified, and Q2 contains the
required second roots of unity. On the Jacobian the source's isogeny
phi is multiplication by 2. Proposition 6.2 identifies the geometric
2-torsion with the even subsets of these six roots, modulo complements.

The field conclusion in Section 3 makes the root action transitive.
If an even-subset class is Galois invariant, every Galois element sends
its representative A either to A or to its complement. The latter
possibility would force |A|=6-|A|=3, contrary to even cardinality.
Thus A itself is invariant. Transitivity leaves only the empty and
full subsets, both representing zero. Hence J(Q2)[2]=0. This argument
does not assume a cyclic Galois group or a chosen Frobenius generator.

PS Lemma 12.10 applies with base number field Q, place 2, p=2 and g=2.
Its absolute value extends the usual 2-adic value, so |2|_2=1/2. It gives

    #J(Q2)/2J(Q2)=|2|_2^(-2) * #J(Q2)[2]=4.

C137's injection therefore proves dim_F2 V2=2. There is no good-reduction
assumption in this source lemma. PS Lemma 12.9 is NOT applicable: its
odd-degree-factor hypothesis fails for a single irreducible sextic.
Likewise an odd finite reduction order at 2, combined only with the usual
prime-to-residue-characteristic torsion injection, would not prove the
needed assertion about 2-torsion. No curve-count or model-at-2 theorem
is part of this route.

##### 5. Universal square/scalar criterion from a finite modulo-8 table

Let R be the complete DVR just proved and F=R[1/2]. For EVERY u in R*,

    u is a square in F  iff  u modulo 8R is a unit square.

A square root in F of a unit has valuation 0, giving necessity. For
sufficiency lift the certified root residue to v in R*. Write
u/v^2=1+8c with c in R. Apply Stoll Theorem 3.8 to
h(Z)=Z+2Z^2-c. Its reduction has the simple root c modulo 2, with
derivative 1 modulo 2. There is z in R with z+2z^2=c, and
(1+4z)^2=1+8c. Therefore u=(v(1+4z))^2. This proves completeness for
all local units, not merely tested elements. Stoll's theorem explicitly
allows any complete DVR and any residue characteristic.

Every F*/(F*^2 Q2*) class has a unit representative because 2 belongs
to the diagonal scalar group. For a normalized unit u, the exact zero
test is

    [u]=1  iff  u mod 8R lies in
    C0={a*v^2 mod 8R : a in {1,3,5,7}, v in R*}.

Indeed, if u=c*w^2 with c in Q2*, the equality of valuations implies
v2(c) is even. Absorb its power of 2 into w; this gives an odd rational
unit scalar and a unit root. Their reductions give membership in C0.
Conversely, membership gives u/(a*v^2)=1 mod 8R, and the preceding
Hensel argument lifts the remaining quotient to a square. All four
odd scalar residues must be allowed, whether or not their images are
independent. A unit-squares-only test would compute the wrong quotient.

Root squares modulo 8 depend only on roots modulo 4, since
(v+4w)^2-v^2 is in 8R. Thus all 4^6=4096 coordinate vectors modulo 4,
retaining exactly the units, give the COMPLETE root domain. No enumeration
of all 8^6 elements and no approximate 2-adic precision claim is required.

##### 6. From all finite relations to every rational Jacobian class

Normalize the five fixed G symbols and three fixed divisor symbols.
The C0 test on ALL 256 binary products gives the full kernel of their
map F2^8 -> H2. It determines all three local ranks (G, divisor, joint),
not merely a selected character lower bound. Let V_D be the span of
the three divisor symbols. They lie in V2 by Section 2.

Only a checked dim V_D=2, together with Section 4, proves V_D=V2.
If the rank is below 2, the witness gate is incomplete. The smaller
span cannot be substituted for the full local image when excluding
global classes. A rank above 2 signals an inconsistency.

When the rank is 2, testing every one of 32 global masks against all
8 divisor masks computes exactly G2. The complete relation kernel
proves subspace membership and independence of its exported basis.
The additional consistency check V_D subset loc2(G) must hold because
the divisors are rational and C140 covers every rational class.
No value for the global localization rank or dim G2 is assumed here.

PS Section 13, diagram (23), assumes a global characteristic-not-2
field containing the second roots of unity, and a local degree-one
divisor class at every place. Here Q satisfies the field hypotheses,
and I+ is already rational over Q, hence supplies these classes at
EVERY completion. The diagram gives

    loc2(delta_Q(P))=delta_2(P) for EVERY P in J(Q).

C140 gives delta_Q(P) in G; the right side lies in V2 by definition.
Thus delta_Q(J(Q)) subset G2. C137 makes J(Q)/2J(Q) inject into G2.
Finite generation (Milne Remark 20.11, also C140) and C135's torsion
zero identify its F2 dimension with rank J(Q); C136 gives rank at
least 3. The resulting universal statement is

    3 <= rank J(Q) <= dim_F2 G2.

If the checked dimension is 3, rank is exactly 3. Then C136's subgroup
H=<D1,D2,D3> has finite index: it has the same rank as the finitely
generated J(Q). C136's implication 2Q in H => Q in H says the finite
quotient J(Q)/H has no element of order 2; its order is therefore odd.
This is a conditional elementary consequence, not an assumed local
rank or an assertion of index 1, odd-primary saturation, a full basis,
coset coverage at odd moduli, or a rational-point census.

Under the SAME checked dimension-3 condition one also has the exact
equality delta_Q(J(Q))=G2: C137 identifies the image with J(Q)/2J(Q),
which has dimension 3 by finite generation, C135 and the proved rank.
It is already contained in the dimension-3 space G2, so containment
is equality. Equivalently, every class in G2 is the descent symbol of
some rational Jacobian point. This does not assert that every such
class comes from a rational point of C under a fixed Abel-Jacobi map.
No extra finite computation or additional source theorem is needed.

##### 7. Verification boundaries, overlap and downstream meaning

The elementary order and finite tables need exact independent reconstruction:
original f, accepted basis, integral multiplication, residue-field witness,
normalization, all unit roots and scalars, all relation masks, and all
global preimages. Source review cannot replace these tests. Conversely,
matching finite tables alone does not prove the universal DVR, torsion,
Hensel, local-dimension and localization arguments above.

Small falsifiers include a residue algebra that is not a field, a
nonmaximal basis, an even determinant in a proposed local basis change,
a zero symbol, missing odd scalar/root/mask, an invalid normalization,
the wrong infinity baseline, and divisor rank below the required 2.
The latter is inconclusive for full V2, not a global emptiness result.
A certified dim G2 above 3 is a valid bounded outcome; a dimension below
3 contradicts the accepted lower bound and needs diagnosis. A timeout
is incomplete. The preflight's fixed domains and stage budgets govern;
there is no automatic witness, prime or precision expansion.

Nearest semantic overlap is T143's completed dyadic image packet for
the DIFFERENT third sextic. Its local algebra had three quadratic
factors, with other symbols and local dimensions. Its general Hensel
and dimension-completeness ideas are relevant, but no field arithmetic,
local rank, generators or result is transferred. T157/C136 only proved
independence and saturation; T160/C140 only gave the complete global
ambient space and rank interval. This task's new obligation is the
complete local image and its full preimage in that accepted space.

Dependency graph:

    C138 + certified residue field -> complete DVR and Q2 irreducibility;
    irreducibility + C134 + PS6.2/12.10 + C137 -> dim V2=2;
    C134/C136 symbols + complete mod8 relations + divisor rank2 -> all V2;
    C140 + all relations + PS diagram23 -> every-J(Q) containment in G2;
    C135/C136 + finite generation -> rank bound;
    checked dim G2=3 + C136 saturation -> finite odd index of H;
    checked dim G2=3 + exact kernel/torsion/rank -> delta_Q(J(Q))=G2.

The packet can establish rank and finite odd index if its arithmetic
attains the stated dimension, but it does not establish the C133 image
locus is empty. Scores on a 1–5 scale: value 5, tractability 5,
verifiability 5, information gain 5, cost 2, epistemic risk 2. These
selection judgments are not mathematical evidence or probability claims.

<a id="s162"></a>

## 162. First sextic abel cover

Statements and finite conclusions

**C142.** Let C/Q be the smooth projective curve Y^2=f(X), where f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, and let J=Jac(C), K=Q[t]=Q[T]/f. Let I+ and I- be its rational infinity points with Y/X^3=+1 and -1, and set m=I++I-. For (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), let Ei be the degree-2 graph divisor Ui(X)=0,Y=Vi(X) and Di=[Ei-m]. Put A=X^3-3X^2-24X+17, B=6X^2-6X-16, j(P)=[P-I+], and use the descent maps delta_k of accepted C137 into (K tensor_Q k)^*/((K tensor_Q k)^{*2} k^*) with diagonal scalars. Then div_C(Y-A)=2E1-I+-3I- as Q-rational divisors (equivalently after base change to Qbar), so 2D1=[I--I+] in J(Q). For EVERY rational affine point P=(a,b) of C, delta_Q(j(P))=[a-t]; for BOTH infinity points the symbol is 1. The three classes [U1(t)],[U2(t)],[U3(t)] form a basis over F2 of the ENTIRE image delta_Q(J(Q)). For EVERY P in C(Q) there is a UNIQUE e=(e1,e2,e3) in {0,1}^3 such that j(P)-sum_i ei*Di belongs to 2J(Q); BOTH infinity points have e=(0,0,0). For EVERY a in Q, f(a) is a nonzero rational square if and only if there exist e in {0,1}^3, c in Q^* and w in K^* with a-t=c*product_i Ui(t)^ei*w^2. If this equality is soluble, its e is unique; c and w need not be unique, and the two affine ordinates have the same e. For any rational point, its one global label is compatible with localization at EVERY finite prime ell: delta_Qell(j(P)) is the class of product_i Ui(t)^ei in (K tensor_Q Qell)^*/((K tensor_Q Qell)^{*2} Qell^*). This asserts compatibility, not local uniqueness of e. All rational points and abscissae are unrestricted by positivity, integrality, height or Fermat-image conditions. No assertion that every label has a rational curve point, no local point-image computation, full Mordell-Weil basis, point census, Fermat-locus exclusion or Beal conclusion is made.

### Proof

#### C142 candidate proof — normalized Abel symbols and an exact point cover

T162/P88, 2026-09-20. Target E1. statement.txt is the exact claim.
The finite coefficient certificate and the universal source/divisor
arguments discharge different obligations. Acceptance requires actual
canonical verification and a full independent semantic review.

##### 1. Fixed model, field and accepted premises

Use exactly f,C,J,K,t,I±,m,Ei,Di,A,B,j in statement.txt.
C134 establishes a smooth projective geometrically integral genus-2
curve, the complete two-point infinity chart and the signed degree-2
graph divisors. In that chart z=1/X, s=Yz³, I±=(0,±1), and z is
a local parameter at both infinity points.

C135 proves rational torsion zero. C136 proves independence of the
three Di modulo 2J(Q), their symbols delta(Di)=[Ui(t)], and saturation.
C137 establishes that f is irreducible over Q, hence K is a degree-6
FIELD; it gives the exact kernel 2J(k), norm target and evaluation
convention for Q and all Q_ell. C141 proves rank J(Q)=3 and the complete
rational descent image. These accepted universal premises remain at E1.
Their proof/index pairs are explicitly pinned; dependencies are
mathematical premises, not consequences of their hashes.

Every Ui(t) is nonzero: Ui is a nonzero polynomial of degree 2, whereas
the minimal polynomial of t has degree 6. Similarly a-t is a unit for
EVERY rational a. Irreducibility also implies f(a) is never zero.
In particular no rational affine curve point is a ramification point.
There is no restriction to known points, primitive Fermat images or
a finite height range.

##### 2. Fixed identities and principal divisor

The complete coefficient checks yield

    f=A²+3B²,  B=6U1,  A-V1=(X-2)U1,
    (18-36X)A+(6X²-15X-134)B=2450,
    discr(U1)=35/3.

The Bezout identity proves that A and B have no common geometric root.
The nonzero discriminant makes the two roots of U1 simple. All three
identities f-Vi²=Ui*Qi are independently reconstructed as a check of the
fixed signed input data; C134 supplies their geometric interpretation.

In Q(C) the nonzero rational function Y-A satisfies

    (Y-A)(Y+A)=3B².

At a finite zero of Y-A we have Y=A and hence B=0. Conversely, at each
root alpha of B, A(alpha) is nonzero, and the point
(alpha,A(alpha)) is a zero of Y-A. Since B=6U1 and A=V1 modulo U1,
these two points are precisely E1, with its specified graph sign.
They are nonramified: 2Y=2A(alpha) is nonzero. Thus X-alpha is a local
parameter there. B has order 1, and Y+A has nonzero value 2A(alpha),
so Y-A has order exactly 2. This proves that the ENTIRE finite zero
divisor is 2E1. A polynomial expression in affine X,Y has no finite poles.

For the infinity chart define

    a(z)=1-3z-24z²+17z³,
    b(z)=6-6z-16z²,
    F(z)=1-6z+69z²-38z³+6z4-240z5+1057z6.

The exact reciprocal identities are
a=z³ A(1/z), b=z² B(1/z), F=z6 f(1/z), and

    (s-a)(s+a)=F-a²=3z² b².

At I+, s+a has value 2 and b has value 6, both units in the local
ring of the curve over Qbar. Thus ord_I+(s-a)=2. Since
Y-A=z^(-3)(s-a), its order at I+ is -1.
At I-, s-a has value -2, so its order is 0 and ord_I-(Y-A)=-3.
These are curve-parameter valuations in characteristic zero; they
are not valuations of the constants for a residue prime.

No other points lie outside the affine chart. Consequently

    div(Y-A)=2E1-I+-3I-.

All data are rational, so this is an equality of Q-rational divisors
as well as geometric divisors. Subtracting 2m gives

    2D1=[2E1-2I+-2I-]=[I--I+].

The sign depends on the original signed graph and infinity convention.
No sampled zero or pole computation substitutes for the argument.

##### 3. The degree-one source map and the Abel normalization

Let H_K=K*/(K*² Q*). PS Section 5 constructs the X-T map
Phi:Pic(C)->H_K by moving divisors away from infinity and ramification.
Its restriction to degree zero is the same map delta_Q used in C137,
as made explicit in PS equation (8). Pic0(C)=J(Q) because I+ is rational.
This extension to Pic(C) is needed to evaluate individual degree-one
points; a degree-one point is not itself a Jacobian class.

Apply PS Proposition 5.1, including its individual rational infinity
clause (10 February 1997 author manuscript, pp8–9). The covering prime
is 2, the base is the infinite characteristic-zero field Q containing
-1, f is squarefree of degree divisible by 2, all six branch points
are finite, and both points above infinity are rational and unramified.
No change of model or generator is made. These facts are in C134/C137;
sources.md checks the complete source contract and the map convention.

The proposition yields Phi([I+])=Phi([I-])=1 separately.
Knowing only Phi(m)=1 would not suffice for this normalization.
For an affine rational P=(a,b), the point is good by Section 1, so
the definition gives Phi([P])=[a-t]. Therefore

    delta_Q(j(P))=Phi([P-I+])=[a-t].

At either infinity, the two individual values give delta_Q(j(P))=1.
This is also consistent with j(I+)=0 and j(I-)=2D1 from Section 2.
The principal-divisor calculation is not used to assume the source's
individual-infinity assertion, and that assertion is not used to force
the principal-divisor sign.

##### 4. The entire simple basis and unique global labels

C141 and C135 give J(Q)/2J(Q) dimension 3. C136 says the three
classes Di are independent in this quotient. They therefore form a
basis of the ENTIRE quotient. C137 identifies it injectively with
delta_Q(J(Q)); the accepted evaluations give the basis

    [U1(t)], [U2(t)], [U3(t)].

This is an alternative simple basis for the complete C141 image.
No explicit conversion from the five C140 ambient generators is needed.
It also follows from the finite odd index, but no new saturation or
claim that H=<Di> is the entire Mordell-Weil group is required.

For every rational point P, the quotient class of j(P) has a UNIQUE
coordinate vector e in {0,1}³. Equivalently,

    j(P)-sum_i ei*Di belongs to 2J(Q).

Both infinity classes are in 2J(Q), so their coordinate vector is zero.
Put b_e=product_i Ui(t)^ei. The eight ordered labels are

| mask | e | b_e |
| --- | --- | --- |
| 0 | 000 | 1 |
| 1 | 100 | U1(t) |
| 2 | 010 | U2(t) |
| 3 | 110 | U1(t)U2(t) |
| 4 | 001 | U3(t) |
| 5 | 101 | U1(t)U3(t) |
| 6 | 011 | U2(t)U3(t) |
| 7 | 111 | U1(t)U2(t)U3(t) |

Here e is written in coordinate order (e1,e2,e3), with mask bit i
the exponent of Ui+1. The certificate contains every exact polynomial
product and its reduction modulo f; the independent checker verifies
all coefficients and all eight masks. Completeness and independence
of their squareclasses come from the preceding universal group argument,
not from distinct polynomial coefficient lists.

##### 5. Exact affine criterion, including its converse

If f(a)=b² for rational a and nonzero b, then P=(a,b) is a rational
affine curve point. Section 3 and its unique label from Section 4 give

    [a-t]=[b_e] in K*/(K*² Q*).

By the definition of that quotient this is exactly the existence of
c in Q* and w in K* with

    a-t=c*b_e*w².                                   (1)

The diagonal scalar is essential to the stated quotient; it is not
assumed to be positive, integral or a square.

Conversely suppose (1) holds for any rational a and some e,c,w.
C136 and C137 put each [Ui(t)] in the norm kernel. The norm on H_K is
well defined: square factors have square norm and diagonal scalars
have norm c^6. Hence N(Ui(t)) lies in Q*² for each i, and N(b_e)=r²
for some r in Q*. Taking norms of the EXACT equality (1), and using
monicity of the degree-6 minimal polynomial, gives

    f(a)=N(a-t)=c^6*N(b_e)*N(w)²=(c³*r*N(w))².

Every factor is nonzero. This is a nonzero rational square, so both
ordinates exist on the affine curve. This proves the stated equivalence
for EVERY rational a. The converse does not assert that each of the
eight individual conditions has a rational solution.

If two vectors e,e' occur in such equalities, division gives
[b_e]=[b_e']; basis independence forces e=e'. Neither scalar nor
square-root witness is asserted unique. Both ordinates over a have
the same formula [a-t], hence the same e. The full formal divisor
relation P+iota(P)~m would also give
j(iota(P))=-j(P)+2D1, consistently with this parity statement.

##### 6. One global label under every localization

For any finite rational prime ell, base change sends a global unit
of K to a unit in K tensor Q_ell: its global inverse maps to an inverse.
This remains true when the local algebra splits. Diagonal scalars and
squares map to diagonal scalars and squares.

The accepted evaluation maps commute with this base change, as in
C141's localization argument. Thus for every P in C(Q) its unique
GLOBAL e satisfies

    delta_Qell(j(P))=[b_e] in
    (K tensor Q_ell)*/((K tensor Q_ell)*² Q_ell*).

For affine P it follows directly by localizing (1); the infinity
classes are already doubles. The same e is used simultaneously at
all primes. No assertion of local uniqueness is made: distinct global
labels may merge after localization, as already happens in C141 at 2.

This theorem does not describe all points of C(Q_ell). In particular,
a local rational ramification point may have X-t a zero divisor in
the local algebra, so its raw evaluation cannot be inserted into a
future local solver without separate treatment. All global rational
affine points considered here avoid that boundary.

##### 7. Evidence and use

The fixed identities and complete eight-label arithmetic are reproduced
by independent Sage and stdlib Fraction implementations. The finite
checker does not prove the Picard-map statement, divisor valuations,
global basis, universal norm converse or simultaneous localization by
itself. Those are reviewed separately with the accepted premises and
primary source. The complete claim remains E1.

No rational-point census, assertion of all-label realization, full
Mordell-Weil basis, computed local 3/5 image, Fermat-locus exclusion,
Selmer equality or Beal result follows. The point-cover theorem supplies
a precise common-label input for a future bounded complete local test.

### Sources

#### T162 — individual infinity normalization and the eight-label criterion

2026-09-20. Independent primary-source/application review. **Verdict:
the proposed universal bridge has the required source hypotheses.** Its
finite identities, full divisor argument and final statement still require
the task's independent checks and semantic review. This scout performed
no target polynomial/field arithmetic, point search or package execution.

##### Primary identity, version and locators

Bjorn Poonen and Edward F. Schaefer, *Explicit descent for Jacobians of
cyclic covers of the projective line*, author manuscript dated 10 February
1997, 40 pages. Its cover identifies the final publication as *J. Reine
Angew. Math.* 488 (1997), 141–188. We use manuscript pagination.
[Primary author PDF](https://math.mit.edu/~poonen/papers/descent.pdf).

Live browsing and a fresh download were completed on 2026-09-20. The
download returned HTTP 200 and exactly matches the accepted T161 archive.
`sources/provenance.json` records UTC times, headers, URL, byte count,
identity and explicit reuse comparison. New archive:

    sources/poonen-schaefer-descent-1997.pdf
    SHA256 0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454

The exact source chain is Section 4, pp6–7 (cyclic cover and modulus);
Section 5, pp7–8 (good-divisor evaluation and its Picard extension);
diagram (7), p8; Proposition 5.1, last assertion on p8 and its proof
on p9 (individual rational infinity); equation (8), p9 (degree-zero
restriction). No current-publication or source-code correctness claim
is inferred from the source's availability.

In substance, Section 5 evaluates X-T on good divisors, and moving
divisors produces a homomorphism on Pic(C) into the quotient by pth
powers and base-field scalars. Proposition 5.1 kills each rational
infinity individually. Equation (8) is the induced degree-zero map
when Pic^0(C)=J(k). These statements refer to the same map.

##### Accepted premises and precise domain

`sources/accepted-premise-bindings.json` freezes ten proof/index records
for C134, C135, C136, C137 and C141. Their hashes bind the accepted bytes;
the root-owned `input-pins.json` is not modified by this scout.

| Premise | Exact semantic locator used |
| --- | --- |
| C134, T155 normalization | `artifacts/m2/t155-first-sextic-normalization-v1/proof.md`, Sections 2 and 4–5: smooth genus-2 curve, unramified rational infinities, signed graph Ei and full degree-2 baseline m. |
| C135, T156 torsion | `artifacts/m2/t156-first-sextic-torsion-v1/proof.md`: J(Q) has no rational torsion; also an inherited premise of C141. |
| C136, T157 characters | `artifacts/m2/t157-first-sextic-descent-characters-v1/proof.md`, Sections 1 and 4: delta(Di)=[Ui(t)] and independence of Di modulo 2J(Q). |
| C137, T158 kernel | `artifacts/m2/t158-first-sextic-descent-kernel-v1/proof.md`, Sections 1–4: this precise evaluation map, scalar quotient, norm target, kernel 2J and f=A^2+3B^2; Section 5: irreducibility over Q. |
| C141, T161 dyadic image | `artifacts/m2/t161-first-sextic-dyadic-image-v1/proof.md`, Section 7: rank 3 and rational descent image of dimension 3; accepted index SHA256 `5654fb2653419b44fa14aebf4e0624bd0d3395854d168edeba33c9eae9dfbb1a`. |

Use the ORIGINAL first sextic and generator:

    f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057,
    C:Y^2=f(X), J=Jac(C), K=Q[t]=Q[T]/f,
    A=X^3-3X^2-24X+17, B=6X^2-6X-16,
    m=I++I-, Di=[Ei-m], j(P)=[P-I+].

The signed graph data are

    (U1,V1)=(X^2-X-8/3,-70X/3+35/3),
    (U2,V2)=(X^2-X-26,-245),
    (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4).

The symbol target throughout is H=K*/(K*^2 Q*), with Q* embedded
diagonally. The new theorem concerns EVERY rational curve point and
EVERY rational abscissa, without positivity, primitivity, height or
Fermat-image restrictions. The eight conditions need not all have
rational curve points.

##### Individual infinities and the same degree-zero map

The PS covering prime is 2. Its base field here is Q, which is infinite,
has characteristic different from 2 and contains the second roots of
unity. C134 supplies a cyclic degree-2 cover of the actual P1, with
involution (X,Y)->(X,-Y), six simple finite branch points and no branch
at infinity. The squarefree radical polynomial can be chosen to be f
itself. Thus the source's etale algebra and its T are precisely our K
and original t; no change of coordinate, model, generator or twist occurs.

The monic leading coefficient gives both rational infinities, with
Y/X^3 equal to +1 or -1. Proposition 5.1 may be applied to EITHER
rational point separately. The proof selects the appropriate root of
the leading coefficient; it does not single out only one of them.
Denote the source homomorphism on Pic(C) by epsilon. It gives

    epsilon([I+])=epsilon([I-])=1 in H.

These are degree-ONE Picard classes, not elements of J(Q). C134's
rational point identifies Pic^0(C) with J(Q), as already applied in
C137. The accepted delta is exactly the restriction of epsilon to
that degree-zero part, equivalently equation (8) composed with the
quotient J(Q)->J(Q)/2J(Q). It is not a different cohomological map or
an unspecified descent isomorphism. For p=2 the source's formal
operator is (1-iota)+(1+iota)=2 on Pic already, as fixed in C137.

For affine P=(a,y) in C(Q), irreducibility from C137 implies f(a)!=0,
so y!=0. Such P is good: it is neither infinity nor a ramification
point. Therefore epsilon([P])=[a-t] and

    delta(j(P))=epsilon([P]-[I+])=[a-t].

For I+ this is the zero Jacobian class; for I- the same homomorphism
gives delta([I--I+])=1. This proves the formula without evaluating a
function at its pole or replacing an individual infinity by m. The
source assertion is in the scalar quotient H; it does not license
deleting Q* and claiming the same normalization in K*/K*^2.

##### Principal divisor: complete geometric application

This argument is conditional only on the task's fixed exact identities

    f=A^2+3B^2, B=6U1, A-V1=(X-2)U1,

the accepted squarefreeness/graph data, and the independently checked
reciprocal-chart identities. No new source theorem is needed beyond
the accepted smooth-curve geometry and elementary divisor orders.

Every finite zero of Y-A has B(X)=0. A and B cannot vanish together:
the displayed identity would give f=f'=0, contradicting C134. At a
root a of B, U1 is separable and Y=A(a)!=0, so X-a is a local
uniformizer. The factor Y+A is a unit there. Consequently
(Y-A)(Y+A)=3B^2 gives zero order exactly 2. The graph congruence
identifies these points with E1, including its specified Y signs.
Thus the full finite zero divisor is 2E1. A Bezout certificate for
gcd(A,B)=1 provides an additional exact check of the same premise.

At infinity use the uniformizer z=1/X and s=Yz^3 from C134. With
a(z)=z^3A(1/z), b(z)=z^2B(1/z), one has

    (s-a)(s+a)=3z^2 b(z)^2, a(0)=1, b(0)=6.

At I+, s+a has nonzero constant value, so ord_z(s-a)=2 and
ord_(I+)(Y-A)=-1. At I-, s-a has nonzero constant value, giving
ord_(I-)(Y-A)=-3. Constants such as 2, 3 and 6 are units for the
curve's local parameter over Qbar; these are not residue-characteristic
valuations of a chosen integral model. Polynomials in X,Y have no other
poles. Hence the complete divisor is

    div(Y-A)=2E1-I+-3I-.

All terms and the function are defined over Q. Subtracting 2m in the
principal relation gives 2D1=[I--I+] in J(Q), with this exact sign.
Neither the Picard normalization nor this divisor identity assumes
the other; the latter identifies an explicit known half of the
infinity difference.

##### Complete labels, uniqueness and the norm converse

C136 gives independence of the three Di in J(Q)/2J(Q). C137's exact
kernel transfers this to independence of [Ui(t)] in H. C141 gives
dimension 3 of the entire rational descent image, so these three
simple symbols are a basis of it. Equivalently one can use C141's
rank 3 together with C135 and finite generation. No conversion to
C141's computational G2 basis is necessary. Finite odd index or any
odd-primary saturation is not an additional premise for this step.

For e in F2^3 set b_e=product_i Ui(t)^ei. Each factor is nonzero by
irreducibility of f and deg Ui<6. For EVERY P in C(Q), there is a
unique e such that j(P)-sum_i eiDi belongs to 2J(Q). The two infinities
have e=0. For affine P=(a,y), equality of classes in H means EXACTLY
that there exist c in Q* and w in K* with

    a-t=c*b_e*w^2.                                      (1)

Both c and w are allowed to have denominators, and c may have either
sign. The class equality provides such witnesses; the theorem does
not prescribe a finite search for them. If two labels satisfied (1),
their ratio would make a nontrivial product of the Ui classes vanish,
contradicting independence. Only e is unique, not c or w.

For the converse, C137's ordinary norm target and C136's symbols give
N(Ui(t)) in Q*^2. This is a statement about their ACTUAL norms, since
norms of squares and of scalars (degree 6) are squares. Thus N(b_e)
is a nonzero rational square for every e. Taking norms in (1) gives

    f(a)=N(a-t)=c^6*N(b_e)*N(w)^2 in Q*^2.

Monicity and the original generator give N(a-t)=f(a), and the even
degree is essential to the scalar factor c^6. All terms are nonzero.
The rational square has its two rational ordinates, so this proves
the exact proposed equivalence for every a in Q. It does not prove
that all eight witness conditions have rational solutions, nor classify
their rational solutions.

Localizing (1) preserves its SAME global e at every finite prime,
with c and w embedded in Q_l and K tensor Q_l. Distinct global labels
may become equal locally; uniqueness is not claimed in the local
quotient. One may not choose unrelated labels separately at 3 and 5.

##### Limits, falsifiers and dependency meaning

No missing source hypothesis was found. Remaining gates are exact
coefficient/graph/reciprocal checks, complete pole and zero orders, and
review of the complete quantified argument. Source availability or eight
enumerated labels cannot replace these obligations.

Cheap falsifiers are a wrong A-V1 congruence, graph sign, reciprocal
factor z^2 or infinity sign. Semantic failures include replacing the
Picard map by an unrelated descent, evaluating directly at a pole,
omitting diagonal scalars, suppressing an affine rational branch case
without irreducibility, or inferring curve-point realization from the
complete Jacobian image. Both infinity cases and all rational abscissae
are covered. Local rational ramification points may exist and require
separate treatment in a later local-point solver; they are not part of
this all-Q theorem.

Nearest overlap: C134 fixed geometry and baseline, C136 gave the three
symbols, C137 gave the map/kernel/norm, and C141 gave the full rational
Jacobian image. This packet newly applies the individual-infinity clause
and turns that image into an exact rational-point covering criterion.
Its new divisor relation names the explicit half D1. It supplies no
point census, label elimination, odd-primary saturation, full Jacobian
basis, C133 locus exclusion or Beal conclusion.

Dependency graph:

    C134 + exact identities/valuation proof -> div(Y-A), 2D1=I--I+;
    C134/C137 + PS5.1/eq8 -> normalized Abel formula for all C(Q);
    C136/C137 + C141 dimension3 -> complete Ui basis and unique label;
    Abel formula + basis + C137 norm target -> both directions of (1);
    (1) + future complete local point tests -> shared-label constraints.

The preflight's fixed polynomial/eight-label domain and 60-second
producer/checker caps govern; a missing gate is incomplete, not a
rational-point obstruction. Selection scores 1–5 remain value 5,
tractability 5, verifiability 5, information gain 4, cost 1, epistemic
risk 2. These scores are judgments, not mathematical evidence.

<a id="s163"></a>

## 163. First sextic five parity

Statements and finite conclusions

**C143.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, K=Q[t]=Q[T]/f, O=O_K, C/Q the smooth projective curve Y^2=f(X), J=Jac(C), I+ its rational infinity with Y/X^3=1, and j(P)=[P-I+]. Use the integral basis (w0,...,w5) whose power-basis coefficient rows are M/4900, where M=[[4900,0,0,0,0,0],[1036,1557,-108,415,-33,6],[756,-1328,432,-1660,132,-24],[10150,-2195,1845,-1125,100,-15],[2345,-430,-4365,-975,40,-20],[-9737,-4789,1156,2020,-164,33]]. Define the Z-lattices P=<5w0,5w1,w0+4w1+w2,w0+w3,3w0+w4,2w1+w5> and Q=<5w0,5w1,3w0+2w1+w2,3w0+w3,4w0+w4,w1+w5>. Put U1=X^2-X-8/3, U2=X^2-X-26, U3=X^2-7X/2+3/2, L5=K tensor_Q Q5, H5=L5^*/(L5^{*2} Q5^*) with diagonal scalars, and V5=delta_5(J(Q5)) for the actual descent map of C137. Then P,Q are distinct prime ideals with O/P and O/Q both of order25, (5)=P^2 Q, and they are all primes above5. Thus L5=K_P x K_Q with local degrees4,2 and normalized integer valuations nu_P,nu_Q restricting to 2v5,v5 on Q5, where v5(5)=1. The exact valuations (nu_P(U1(t)),nu_P(U2(t)),nu_P(U3(t))) are (3,2,2). The homomorphism chi_P:H5->F2 given by chi_P([u])=nu_P(u_P) mod2 is well defined; dim_F2 V5=1, and chi_P restricted to V5 is an isomorphism. In V5 the class [U1(t)] is its nonzero generator and [U2(t)]=[U3(t)]=1. For EVERY affine (a,y) in C(Q5) with a*y!=0 and v5(y)<=0, delta_5(j(a,y))=[a-t]=1 in H5. For EVERY a in Q5 with v5(a)<0, there exist both nonzero ordinates y with y^2=f(a), v5(y)=3v5(a), and trivial Abel symbol. Define B_e=product_i Ui(t)^ei for e=(e1,e2,e3) in F2^3. The COMPLETE local allowed label set {e: there exists affine(a,y) in C(Q5), a*y!=0, v5(y) in{0,-3,-6,...}, delta_5(j(a,y))=[B_e]} equals {e:e1=0}, namely masks0,2,4,6 under mask=e1+2e2+4e3. Consequently EVERY rational affine point of C with a*y!=0 and v5(y)<=0 has e1=0 for its unique global C142 label, in particular every C133 Fermat-image point. This is a necessary global condition and an exact LOCAL label set; it does not assert rational realization of these four labels, a rational-point census, emptiness of the remaining Fermat locus, a full Mordell-Weil basis or a Beal conclusion.

### Proof

#### C143 — one local bit for every restricted first-sextic point

2026-09-20. Complete E1 working argument, with finite arithmetic subject
to the independent checker and full review. The exact complete
statement is statement.txt. Use the ORIGINAL C142 curve and field.

##### 1. Fixed ring and prime certificates

C138 supplies the entire ring of integers O of K=Q[t], its displayed
integral basis w0,...,w5, and the exact multiplication table. C137 makes
K a degree6 field. These are accepted premises, not consequences of
the new native ideal API. C141's gamma chart is merely a convenient
way for the producer to construct residue maps; the new checker
verifies the maps directly on all basis products.

In the w basis, the six columns of these matrices define P and Q:

    P = [5 0 1 1 3 0]       Q = [5 0 3 3 4 0]
        [0 5 4 0 0 2]           [0 5 2 0 0 1]
        [0 0 1 0 0 0]           [0 0 1 0 0 0]
        [0 0 0 1 0 0]           [0 0 0 1 0 0]
        [0 0 0 0 1 0]           [0 0 0 0 1 0]
        [0 0 0 0 0 1]           [0 0 0 0 0 1].

For P use F5[z]/(z²+3); for Q use F5[z]/(z²+2z+3).
The exact images of w0,...,w5, as ascending coefficient pairs, are

    P: (1,0),(3,3),(2,3),(4,0),(2,0),(4,4);
    Q: (1,0),(2,4),(3,2),(2,0),(1,0),(3,1).

Both quadratics have no root among all five residues, hence are
irreducible. Each displayed map sends1 to1 and respects all36 basis
products, so it is an O-algebra map modulo5. It is onto: its images
span the two-dimensional target over F5. The full kernel lattice is
exactly the reported six-column lattice, as certified by integral
span equality (equivalently containment and the same index25).
Thus P,Q are prime ideals of residue degree2, not just arbitrary
sublattices of index25. They are distinct: their integer lattices
differ. Concretely w0+4w1+w2 is in P; its Q image is (2,3), nonzero.

The finite certificate verifies all six full ideal powers P^0,...,P^5.
For every step, products of every pair of basis columns generate the
product ideal over Z; this follows by bilinearity from the fact that
the two lattices already are O-ideals. The independent checker computes
the FULL integer span, not only containment in a proposed lattice.
It verifies P^0=O, the supplied P^1=P and, finally,

    P² Q = 5O.                                            (1)

C138 identifies O with the ring of integers of a number field.
Milne ANT Theorem3.29 says this is Dedekind. Unique factorization of
nonzero ideals (Proposition3.6, Theorem3.7 and the surrounding definition)
therefore turns (1), together with distinct primality, into the
COMPLETE factorization of(5). There are no omitted primes. In
particular e(P/5)=2 and e(Q/5)=1. This does not infer ramification
from C138's earlier counts alone or from a producer's printed e-field.

##### 2. Exact valuations and their normalization over Q5

The three integral numerators and their w coordinates are

| class | numerator | denominator | w coordinates |
| --- | --- | --- | --- |
| U1 | 3t²−3t−8 | 3 | (−80,36,−15,33,9,3) |
| U2 | t²−t−26 | 1 | (−50,12,−5,11,3,1) |
| U3 | 2t²−7t+3 | 2 | (−40,4,−15,22,6,2) |

The checker reconstructs each numerator from the original rational
basis and polynomial coefficients. Exact membership in P^0,...,P^5
is respectively

    U1 numerator: true,true,true,true,false,false;
    U2 numerator: true,true,true,false,false,false;
    U3 numerator: true,true,true,false,false,false.

For a nonzero integral element of a Dedekind domain, membership in
P^n is equivalent to its normalized P-valuation being at least n.
The successive nonmembership proves equality, rather than a lower
bound. No precision extension or omitted higher-power test is needed.
The numerators are nonzero because their polynomials have degree2
and the minimal polynomial of t has degree6. The denominators2,3
are 5-units, hence P-units. Consequently

    (nu_P(U1(t)),nu_P(U2(t)),nu_P(U3(t))) = (3,2,2).        (2)

The number-field completions and their valuations are essential to
the later universal assertion. Milne ANT Proposition8.2 identifies

    L5=K tensor_Q Q5 = K_P x K_Q.

Completion preserves the residue degrees and ramification indices
(Lemma7.25 and the local extension results of Section7). The local
degree formula and normalized valuation restriction, Corollary7.42
and Remark7.43, give

    [K_P:Q5]=4, [K_Q:Q5]=2,
    nu_P(c)=2v5(c), nu_Q(c)=v5(c) for EVERY c in Q5*.     (3)

Here nu_P,nu_Q have value group Z; v5(5)=1. These formulas hold for
all local scalars, not just the embedded rational numbers. Formula(2)
uses the same valuations after completion. The algebra is a PRODUCT
of fields; no single-field assertion is imposed on L5.

For u=(u_P,u_Q) in L5*, the norm valuation is

    v5(N_(L5/Q5)(u))=2nu_P(u_P)+2nu_Q(u_Q).               (4)

The weights are RESIDUE degrees, both2, not local degrees4,2 or
ramification indices2,1. This is the local norm/normalized absolute
value formula in Milne Section7: for degree ef, multiplying the
extended valuation nu/e by ef gives f*nu. Norms multiply over the
two factors. The proof below uses its full integer valuation.

##### 3. The scalar-invariant character and the entire local Jacobian image

Define H5=L5*/(L5*² Q5*) with diagonal Q5*, exactly as in C137.
For [u] in H5 put

    chi_P([u])=nu_P(u_P) modulo2.                        (5)

Multiplication adds valuations. A square contributes an even integer;
a diagonal c in Q5* contributes 2v5(c) by(3), also even. Thus (5)
is well defined on the entire quotient, including nonintegral
representatives. It would not be well defined by the same argument
at the unramified prime Q with odd ramification.

Let V5=delta5(J(Q5)). C137 gives kernel(delta5)=2J(Q5).
We now compute its entire dimension, without good reduction.

Because f is the minimal polynomial of t and the two completed field
degrees are4,2, f has exactly two irreducible factors over Q5, of
degrees4 and2. It is squarefree in characteristic zero by C134/C137.
Its six geometric roots form precisely two Galois orbits of sizes4,2.

PS Proposition6.2 and the ensuing identification describe J[2] as
the even subsets of these six roots, modulo taking complements.
If the class of an even subset S is Galois invariant, every sigma
sends S either to S or to its complement. The latter alternative
would force |S|=6−|S|, hence |S|=3, contrary to evenness. Therefore
S itself must be invariant. Its possible subsets are exactly the
unions of the two orbits. Both orbits have even size, so all four
unions qualify. Quotienting by complements identifies them in two
pairs. It follows that

    #J(Q5)[2]=2,  dim_F2 J(Q5)[2]=1.                    (6)

This argument uses the even-subset model directly. PS Lemma12.9
has an odd-factor hypothesis, unavailable here, and is not applied.

In PS Lemma12.10 the covering prime is2, the residue prime is5,
phi=[2] and genus2. Since |2|5=1, its exact index formula yields

    #J(Q5)/2J(Q5)=#J(Q5)[2]=2.

The lemma has no good-reduction hypothesis. Combining it with the
exact C137 kernel proves dim_F2 V5=1. The accepted rational divisor
classes Di have symbols [Ui(t)] by C136, and localization of the
same evaluation map puts all three local symbols in V5.
By(2), their chi_P values are(1,0,0). Thus chi_P|V5 is nonzero,
hence an isomorphism to F2. In particular [U1(t)] is the nonzero
generator, whereas [U2(t)]=[U3(t)]=1. This identifies the WHOLE
local image, not just the span of a presumed local Mordell-Weil basis.

##### 4. Every restricted local point has trivial symbol

Fix an ARBITRARY affine (a,y) in C(Q5) with a*y!=0 and v5(y)<=0.
The characteristic polynomial of t is f, so monicity gives

    N_(L5/Q5)(a-t)=f(a)=y²!=0.                          (7)

Therefore a-t is a unit of the product algebra (each field component
is nonzero). The monic equation for t makes its component integral
at both primes. There are two exhaustive cases.

If v5(a)>=0, then a-t is integral at each prime, so
nu_P(a-t),nu_Q(a-t)>=0. Also f(a) is in Z5, implying v5(y)>=0.
Together with the imposed bound this gives v5(y)=0. Equations(4),(7)
then give a sum of two nonnegative terms,

    2nu_P(a-t)+2nu_Q(a-t)=0.

Hence each valuation is zero, in particular chi_P([a-t])=0.

If v5(a)<0, then nu_P(a)=2v5(a)<0 whereas nu_P(t)>=0.
Distinct valuations prevent cancellation, giving

    nu_P(a-t)=2v5(a),

an even integer. Again chi_P([a-t])=0. No enumeration of residue
disks, bounded denominators or integral lifts is used in either case.

To pass from this raw symbol to the actual Abel class, apply PS
Proposition5.1 and equation(8) over k=Q5. C134/C137 supply the
smooth cyclic double cover, rational infinities and characteristic-zero
hypotheses. The source map is first defined on Pic(C); its separate
individual-infinity clause kills I+. Since y!=0, the affine point
is unramified and has good support. Therefore its restriction to
degree zero, the actual accepted map, satisfies

    delta5(j(a,y))=[a-t].

This application covers local points themselves, not merely
localizations of rational points. The symbol is in V5, and chi_P|V5
is injective by Section3. Its zero character therefore implies

    delta5(j(a,y))=[a-t]=1 in H5.                       (8)

The implication is stronger than the mere parity condition and holds
for EVERY point in the stated local domain.

##### 5. Nonempty tail and the complete allowed label set

Let a be ANY element of Q5 with v5(a)<0 and put z=1/a in5Z5.
The reciprocal polynomial

    F(z)=1−6z+69z²−38z³+6z⁴−240z⁵+1057z⁶

satisfies f(a)=a^6 F(z) and F(z) in1+5Z5. For
G(W)=W²−F(z), the residue W=1 is a root modulo5 and G'(1)=2
is a5-unit. The simple-root Hensel theorem over the COMPLETE DVR
Z5 gives s in1+5Z5 with s²=F(z). Thus y=±a³s are both nonzero
ordinates, with

    v5(y)=3v5(a) in{−3,−6,...}.

They satisfy Section4, hence both have trivial symbol. This proves
the required existence for all negative-valuation abscissae. For
nonemptiness alone one could take a=1/5. It is a local point
construction, not an assertion that f(1/5) is a rational square.

For e in F2³, put B_e=product Ui(t)^ei. Its class lies in V5 and
chi_P([B_e])=e1 by(2). Since chi_P|V5 is an isomorphism,

    [B_e]=1 in H5  IFF  e1=0.                          (9)

Every point defining the local set in statement.txt has v5(y)<=0,
so its symbol is1 by(8). Thus its compatible labels must satisfy
e1=0. Conversely, for ANY such label, (9) says its local class
is1, and any one tail point from this section realizes that local
class. This proves the EXACT set

    {e : exists affine(a,y) in C(Q5), a*y!=0,
          v5(y) in{0,−3,−6,...}, delta5(j(a,y))=[B_e]}
      = {e:e1=0},

with masks0,2,4,6. The same local point can be compatible with
several global labels because they merge locally. We do not claim
local uniqueness or a rational point realizing each global label.

##### 6. Global consequence and evidence boundary

For every rational affine point with nonzero coordinates and
v5(y)<=0, C142 supplies its unique global label and compatibility
at EVERY finite prime. At5 this label must therefore satisfy e1=0.
C133 gives exactly such nonzero affine points for every class1
image under its signed primitive Fermat/rational-root hypotheses;
indeed it supplies the narrower values v5(y) in{0,−3,−6,...}.
Consequently all those images obey this newly certified parity
restriction. No extra sign, height, integrality or denominator bound
has been inserted.

The finite certificate uses a Sage/PARI reference and independent
ring-map, integer-lattice and valuation checks. The complete proof
additionally uses accepted E1 geometry/order/descent premises, newly
reviewed primary ideal/completion/torsion/index theorems, and this
all-point argument. Independent finite checking is not a second
proof of that complete universal chain; the full claim remains E1.
No GRH or additional conjecture is introduced here.

The nonzero row is meaningful progress: it discards the four odd
masks from the necessary global labels of the restricted locus.
The four remaining labels are an exact LOCAL compatibility set,
not a rational-point census or a proof of global realization.
No remaining-locus emptiness, complete Mordell-Weil basis or Beal
conclusion follows. The dyadic source data are used only to construct
the reference residue maps; no local5 conclusion is copied from them.

### Sources

#### T163 — primary sources and the local test at 5

Source applicability memo, 2026-09-20. This file records source verification
and conditional mathematical deductions. It performs no target arithmetic
and does not accept the new prime ideals or valuation row. Their exact
certificate, independent checker and semantic review remain separate gates.

##### 1. Fresh primary records and accepted inputs

All three author-hosted PDFs were retrieved successfully on 2026-09-20
between 06:37:34 and 06:37:36 UTC. Exact URLs, HTTP headers, byte counts,
timestamps and SHA-256 values are in `sources/provenance.json`.

* Poonen–Schaefer, *Explicit descent for Jacobians of cyclic covers of the
  projective line*, author manuscript dated 10 February 1997, 40 pages.
  Its cover identifies the publication as *J. Reine Angew. Math.* 488
  (1997), 141–188. Author URL:
  <https://math.mit.edu/~poonen/papers/descent.pdf>. Archived as
  `sources/poonen-schaefer-descent-1997.pdf`, SHA-256
  `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454`.
  Fresh bytes equal the accepted T162 archive. Below, PS page numbers are
  both manuscript printed pages and PDF pages, not journal pagination.
* J. S. Milne, *Algebraic Number Theory*, course notes, version 3.08,
  19 July 2020, 166 PDF pages, author URL
  <https://www.jmilne.org/math/CourseNotes/ANT.pdf>. Archived as
  `sources/milne-algebraic-number-theory-2020.pdf`, SHA-256
  `24b83c789a89f25aebffb3cbe4ae5ca29edd0075acc072de093d140770630847`.
  Printed and one-based PDF page numbers are distinguished below.
  The accompanying text extraction is a navigation aid; the PDF controls.
* Michael Stoll, *Arithmetic of Hyperelliptic Curves*, Summer Semester
  2019 course notes, screen version 8 July 2020, 16:23, 46 pages, author URL
  <https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf>.
  Archived as `sources/stoll-arithmetic-hyperelliptic-2020.pdf`, SHA-256
  `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a`.
  Fresh bytes equal the accepted T161 archive. Printed/PDF pages agree.

`sources/accepted-premise-bindings.json` binds the proof/index pairs for
C133, C136, C137, C138, C141 and C142, and the canonical certificates for
C138 and C141: fourteen existing files, checked against their retained
bytes. These bindings identify premises, rather than proving them.

Use the original polynomial

    f = X^6-6X^5+69X^4-38X^3+6X^2-240X+1057,
    K = Q[t] = Q[T]/(f),  C: Y^2=f(X),  J=Jac(C).

C137 supplies the degree-six field and exact descent kernel for Q and
every Q_ell. C138 supplies the actual maximal order O_K, not merely a
candidate order. C142 supplies the C134 infinity convention
I±: (1/X,Y/X^3)=(0,±1), j(P)=[P-I+], and the complete three-coordinate
global labels b_e=product Ui(t)^ei. The ordered polynomials are

    U1=X^2-X-8/3,  U2=X^2-X-26,  U3=X^2-7X/2+3/2.

C136 supplies delta(Di)=[Ui(t)]. C141 and C142 supply completeness of
the rational descent image in these labels. C133 supplies the actual
class-1 image restriction X*Y != 0 and v5(Y) in {0,-3,-6,...}.
No source assertion about the third sextic is transferred here.

##### 2. Prime ideals, valuations and completions

The NEW finite premise must prove that P,Q are distinct prime ideals of
the accepted O_K, both quotients have 25 elements, and

    (5)=P^2 Q.

An explicit residue-field quotient map must have the asserted ideal as
its kernel; ideal closure, index, distinctness and the full product
equality must be checked in the accepted integral basis. Prime counts
alone, a factorization in an uncertified suborder, or a discriminant
pattern do not supply this premise.

Milne Theorem 3.29 (printed p57/PDF p59) proves that the integral closure
of a Dedekind domain in a finite separable field extension is Dedekind.
Apply it to Z and K/Q. Proposition 3.6 (p48/PDF50) identifies its nonzero
prime localizations as DVRs; Theorem 3.7 (p49/PDF51) gives unique ideal
factorization. Example 3.26(c) (p56/PDF58) identifies the prime exponent
in a principal fractional ideal with the normalized discrete valuation.
Thus the certified equality gives e_P=2, e_Q=1, f_P=f_Q=2 and excludes
any additional prime above 5. For integral beta, membership in
P^n but not P^(n+1) certifies v_P(beta)=n. The denominators 3,1,2 of the
three Ui are 5-adic units and have valuation zero at P.

Milne Lemma 7.25 and its preceding paragraph (p116/PDF118) show that
completion preserves the value group, uniformizer and residue rings.
Theorem 7.38 (p123/PDF125) treats finite separable extensions of complete
discretely valued fields; Corollary 7.42 and Remark 7.43 (p124/PDF126)
give degree ef and the restriction of normalized valuations. Propositions
8.1–8.2 (p136/PDF138) identify the completion product and its irreducible
polynomial factors. Consequently the NEW prime premise implies

    K tensor Q5 = K_P x K_Q,
    [K_P:Q5]=4, [K_Q:Q5]=2,
    v_P(c)=2*v5(c) for EVERY c in Q5*.

In particular f has exactly two irreducible factors over Q5, of degrees
4 and 2. These are characteristic-zero factors, not reductions modulo 5.
The proof uses neither good reduction nor a separate quadratic-subfield
argument. Corollary 8.4 on the same page gives compatibility of norms
with this product. Combined with Theorem 7.38 and degree ef it gives
v5(N(beta))=sum_R f_R*v_R(beta_R); this also explains why an integral
element with unit norm is a unit in both components.

##### 3. Same descent map, including each infinity

Apply PS Proposition 5.1 (pp8–9), with covering prime 2, over the
infinite characteristic-zero field Q5. The field contains mu_2; the
accepted model is smooth, geometrically integral, and has six simple
finite branch points. Its two points above infinity are individually
Q5-rational and unramified. The original X coordinate and t are used.

PS Section 5 first defines a map on Pic(C); Proposition 5.1 kills EACH
rational infinity, not just their sum. Its degree-zero restriction is
equation (8), p9. The rational point I+ identifies Pic^0(C) with J(Q5),
and this restriction is the accepted C137 map. Thus for every affine
P=(a,y) in C(Q5) with y != 0,

    delta_5(j(P))=[a-t]
    in H5=(K tensor Q5)*/((K tensor Q5)*^2 Q5*).

The condition y != 0 ensures f(a) != 0, so a-t is invertible in the
entire product algebra. Raw evaluation at a local ramification point
would require separate treatment. C142's rational-point theorem alone
does not assert this formula for every local point; the present source
application supplies that quantifier. Its compatibility with global
labels is also PS diagram (23), p29, and is already part of C142.

##### 4. Exact local dimension without good reduction

PS Proposition 6.2 (pp10–11), specialized to p=2 and six simple roots,
identifies geometric J[2] with the even root subsets modulo complement.
The factor degrees 4 and 2 give precisely two Galois root orbits.
If an even subset represents an invariant class, a Galois element can
only send it to itself or its complement. The latter would require its
cardinality to be 3 and is impossible. Hence invariant classes are
unions of the two even orbits, modulo the full set. Therefore

    dim_F2 J(Q5)[2]=1.

This argument does not assume cyclic Galois action. It does not use an
odd-degree-factor criterion, since neither factor has odd degree.

PS Lemma 12.10 (p29) applies to a completion k_v of a number field and
the isogeny phi=1-zeta. Here k=Q, k_v=Q5, p=2, phi=[2], genus=2 and
|2|_5=1, so #J(Q5)/2J(Q5)=#J(Q5)[2]=2. The lemma has no good-reduction
hypothesis. Its base completion degree is [Q5:Q5]=1; the auxiliary
degrees 4 and 2 must not be substituted into that formula. The exact
C137 kernel now implies

    V5=delta_5(J(Q5)) has F2-dimension 1.

##### 5. Universal parity and the complete restricted label set

The NEW prime premise defines the linear character

    chi:H5 -> F2,  chi([beta])=v_P(beta_P) mod 2.

Squares change the valuation by an even number, and EVERY diagonal
c in Q5* changes it by 2*v5(c), so the character is well-defined on the
stated scalar quotient, including all local scalars.

For every affine (a,y) in C(Q5) with a*y != 0 and v5(y)<=0:

* If a is integral, a-t is integral in both completions. Since f(a)=y^2
  is integral and v5(y)<=0, y is a unit. The norm of a-t is f(a), a
  unit, so both component valuations are zero. Equivalently, the norm
  is the determinant on the finite free order tensor Z5, and the
  adjugate gives an integral inverse when that determinant is a unit.
* If v5(a)<0, t is integral and v_P(a)=2*v5(a)<0. The unequal-valuation
  rule gives v_P(a-t)=2*v5(a), which is even.

Thus chi(delta_5(j(P)))=0 for the entire stated locus, including the
C133 restriction. This implication is universal and does not enumerate
residue disks or assume a finite height bound.

Let lambda_i=v_P(Ui(t)) mod 2, certified by the NEW ideal-power tests.
The Ui are nonzero globally and in each local component, and their
classes lie in V5 as the localized Di. If lambda is nonzero, then chi
is nonzero on the one-dimensional V5 and therefore injective on V5.
The restricted point image is consequently contained in {0}.

For nonemptiness only scalar Hensel is needed. For ANY a in Q5 with
v5(a)<0, put z=1/a. Monicity and integrality of f imply
F(z)=z^6*f(1/z) belongs to 1+5 Z5. Stoll Theorem 3.8 (p13), for a
complete DVR and a simple residue root, applied to Z^2-F(z) at 1 gives
a unit s with s^2=F(z). Then y=a^3*s is nonzero, (a,y) lies on C(Q5),
and v5(y)=3*v5(a) is a negative multiple of 3. Its descent image is
zero by the preceding injectivity argument. No square-root computation
in the ramified product order is required.

Define L5 to be the vectors e in F2^3 for which there exists such an
affine local point with v5(y) in {0,-3,-6,...} and
delta_5(j(P)) equal to the localization of [b_e]. Conditional on
lambda != 0, the exact conclusion is

    restricted local point image = {0},
    L5 = { e in F2^3 : lambda dot e = 0 },  #L5=4.

The same tail point witnesses every label whose localization is zero.
This is local existence, not existence of rational points in those
global labels. Every actual class-1 rational image has the SAME global
label from C142 and must satisfy lambda dot e=0.

##### 6. Boundaries, dependencies and source verdict

Dependency graph:

    C138 + NEW prime certificate + Milne -> local degrees and chi
    local degrees + PS6.2/12.10 + C137 -> dim V5=1
    C136/C142 + NEW valuation row -> lambda
    C133 + PS5.1 + parity + scalar Hensel -> restricted image/L5

C141/C142 already settle the global mod-2 labels; this task adds their
complete restricted local test at 5. It neither re-proves their rank
bound nor transfers the dyadic calculation to a ramified odd prime.

The smallest arithmetic falsifiers are a failed prime/product witness,
a proposed valuation membership or nonmembership that is false, or a
zero lambda row. Failure of the prescribed prime or valuation gate is
an incomplete attempt, not a theorem about another prime pattern.
If lambda=0, this character gives no pruning; it does not imply that all
eight labels have identical local images. The local-dimension statement
still depends on the certified factor pattern. The y=0 boundary is
excluded explicitly; a=0 is outside the requested C133 locus; negative
v5(a) is covered uniformly rather than truncated.

Source verdict: the complete chain is available from fresh, identified
primary sources and the pinned accepted premises. No source blocker
remains. New finite prime and valuation inputs, their independent
verification, and review of the assembled universal argument remain
required. Neither a pilot row nor this memo accepts them.

The result would supply one additional necessary linear condition on
the global class-1 labels and their exact restricted local compatibility
at 5. It does not exclude the entire class-1 locus, prove a rational-point
census, establish any local statement at 3, or make a Beal claim.
On a five-point scale: mathematical value 5, tractability 4,
verifiability 5, information gain 4, cost 2, epistemic risk 2.

<a id="s164"></a>

## 164. First sextic seven image

Statements and finite conclusions

**C145.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057,
K=Q[t]=Q[T]/(f), O_K the full C138 order with its ordered basis
(w0,...,w5), C the smooth projective curve Y^2=f, J=Jac(C),
I+ the infinity with Y/X^3=+1, and j(P)=[P-I+].
Let U1=X^2-X-8/3, U2=X^2-X-26, U3=X^2-7X/2+3/2
be the C136/C142 signed-divisor symbols.

There are exactly four primes P1,P2,P3,P4 of O_K above7.
They are the kernels of the following maps O_K -> F7, listed by
the images of (w0,...,w5):
P1:(1,5,2,3,5,3), P2:(1,3,0,0,5,6),
P3:(1,5,6,2,1,2), P4:(1,3,0,0,1,4).
Their residue degrees are all1 and
(7)=P1*P2*P3^2*P4^2. Normalized valuations nu_j satisfy
nu_j(c)=e_j*v7(c) for every c in Q7*, e=(1,1,2,2).
The valuation vectors of U1(t),U2(t),U3(t) are respectively
(0,1,3,2), (0,1,2,5), (0,2,1,1).

Put L7=K tensor_Q Q7 and V7=delta7(J(Q7)) in
L7*/(L7*^2 Q7*), using the C137 normalized descent map.
The homomorphism chi7([beta])=[(nu_j(beta_j) mod2)_j]
to W7=F2^4/<(1,1,0,0)> is well defined and injective on V7.
V7 has dimension2 over F2. Encode a vector by sum(bit_j*2^(j-1))
and its W7 class by the minimum of the masks m and m XOR3.
Then chi7([U1]),chi7([U2]),chi7([U3]) are 5,9,12,
chi7(V7)={0,5,9,12}, and [U3]=[U1*U2] in V7.

For every affine (a,y) in C(Q7) with a*y!=0,
delta7(j(a,y))=[a-t], and the EXACT set of these local classes
is {1,[U3(t)]}; equivalently the EXACT character image is {0,12}.
The complete seven-disk classification is: a in1+7Z7 or3+7Z7
always has ordinates and image0; a in2+7Z7,5+7Z7,6+7Z7
has no ordinate; the punctured nonbranch point locus in0+7Z7
has image0 and is nonempty arbitrarily close to its Q7-rational root;
the corresponding locus in4+7Z7 has image12 and is nonempty
arbitrarily close to its Q7-rational root. The branch points y=0
are excluded. For every a with v7(a)<0, both ordinates exist
and the image is0. There is no restriction on v7(y).

For e=(e1,e2,e3) in F2^3, put b_e=product_i Ui(t)^ei.
There exists an affine (a,y) in C(Q7), a*y!=0, with
delta7(j(a,y))=[b_e] if and only if e1=e2.
In particular the exact such compatibility set among the C143
surviving global masks B={0,2,4,6} is S7={0,4}.
Consequently EVERY rational affine point (a,y) with a*y!=0
and v5(y)<=0 has C142 global label e1=e2=0.
Every C133 first-sextic image satisfies this necessary condition.
The two remaining labels are not asserted to have rational points;
no rational census, emptiness, or Beal conclusion is asserted.

### Proof

#### C145 — complete local-seven image and two surviving global labels

2026-09-20. Full E1 working proof. The exact assertion is statement.txt.
Finite data receive independent verification in check.py; the universal
source and complete-domain argument receives separate semantic review.
All ring and curve data refer to the ORIGINAL first sextic.

##### 1. Prime ideals in the complete order

C137 supplies the degree-six field K=Q[t] and C138 its entire ring of
integers O with ordered basis w0,...,w5. The new arithmetic does not
assume that the defining polynomial is locally monogenic at7, and
does not use the dyadic gamma chart.

The maps to F7 given by the following six basis images are unital,
surjective ring maps; the checker verifies all36 basis products.

| prime | images of w0,w1,w2,w3,w4,w5 |
| --- | --- |
| P1 | 1,5,2,3,5,3 |
| P2 | 1,3,0,0,5,6 |
| P3 | 1,5,6,2,1,2 |
| P4 | 1,3,0,0,1,4 |

The target field can equivalently be written F7[z]/(z). Each kernel
has a Z-basis consisting of 7w0 and wk-r_jk*w0 for k=1,...,5,
where r_jk is the displayed basis image. The certificate uses the
equivalent column HNF, with positive first-row residues -r_jk mod7.
The independent checker reconstructs the entire kernel lattice and
verifies its index7 and closure as an O-ideal. Distinct HNFs show
the four prime ideals are distinct.

It verifies the full ideal powers Pj^n, n=0,...,37, by multiplying
ALL pairs of basis columns and taking the full integer span, and
then verifies the equality of ideals

    P1 P2 P3^2 P4^2 = 7O.                                  (1)

Since O is the ring of integers of a number field, it is Dedekind
(Milne ANT Theorem3.29); unique factorization of nonzero ideals
(Theorem3.7, with Proposition3.6) proves this is the COMPLETE
factorization of7. Thus e=(1,1,2,2) and all residue degrees f_j=1.
Native prime-decomposition labels are not themselves the proof of
completeness or ramification.

Milne's completion results (Lemma7.25, Corollary7.42,
Remark7.43, Propositions8.1–8.2) give

    L7=K tensor Q7 = product_(j=1)^4 K_j,
    [K_j:Q7]=e_j f_j=(1,1,2,2)_j,
    nu_j(c)=e_j v7(c) for EVERY c in Q7*.                   (2)

Each nu_j is normalized to value group Z, with residue field F7.
The first two completed factors are Q7 itself; the other two have
degree2. These are complete discretely valued fields. The norm
formula (Milne Section7 and Corollary8.4), with residue-degree
weights, is

    v7(N_(L7/Q7)(beta))=sum_j f_j nu_j(beta_j).             (3)

Although every f_j happens to be1, keeping the weight explicit is
essential. It is not the ramification index or the local degree.

##### 2. Exact symbols and the quotient by ALL scalars

The integral numerators 3U1(t),U2(t),2U3(t) have respectively the
following O-basis coordinates, reconstructed directly from C138:

    (-80,36,-15,33,9,3),
    (-50,12,-5,11,3,1),
    (-40,4,-15,22,6,2).

The independent checker proves membership in each Pj^v and
nonmembership in Pj^(v+1). The exact valuation vectors are

    nu(U1)=(0,1,3,2),
    nu(U2)=(0,1,2,5),
    nu(U3)=(0,2,1,1).                                     (4)

Their denominators3,1,2 are7-units, so numerator and Ui valuations
are equal. The elements are nonzero since a polynomial of degree2
cannot be divisible by the irreducible degree-six minimal polynomial.

Let H7=L7*/(L7*² Q7*), with diagonal scalars as in C137, and define

    W7=F2^4/<(1,1,0,0)>,
    chi7([beta])=[(nu_j(beta_j) mod2)_j].                   (5)

Valuations are additive. Squares give zero parity; by(2) EVERY
diagonal scalar gives v7(c)*(1,1,0,0). Thus(5) is well defined on
the whole H7. Ignoring this scalar direction would give a false
test at the unramified primes.

Use bit j-1 for Pj; each quotient vector is represented by
min(m,m XOR3). Formula(4) yields the canonical Ui columns5,9,12.
The first two are independent and their sum is the third; their
span is {0,5,9,12}, of dimension2. All eight global-label images
are checked directly: masks0..7 map to0,5,9,12,12,9,5,0.

##### 3. Entire local Jacobian image and Abel normalization

Let V7=delta7(J(Q7)). C137 gives the exact kernel2J(Q7).
We compute its entire dimension, without assuming good reduction.

The completed factors correspond to the four irreducible factors
of f over Q7, of degrees1,1,2,2. Its six geometric roots form four
Galois orbits of those sizes. PS Proposition6.2 identifies J[2]
with even subsets of the roots modulo complement. For an invariant
class represented by an even subset S, every Galois element sends S
to S or its complement. Sending S to its complement would force
|S|=3, contrary to evenness. Thus invariant classes are represented
by unions of these four orbits.

The even-cardinality condition on the four orbit bits is the
nonzero equation x1+x2=0. Its solution space has dimension3.
Quotienting by the all-root subset (1,1,1,1), which is a nonzero
even subset, leaves dimension2. Hence dim_F2 J(Q7)[2]=2.
PS Lemma12.10, covering prime2, phi=[2], residue prime7 and
|2|7=1 gives #J(Q7)/2J(Q7)=#J(Q7)[2]=4. There is no
good-reduction hypothesis in this lemma. Together with C137,
this proves dim_F2 V7=2.

The three signed rational divisor classes Di have symbols Ui by
C136, and localization puts all these symbols in V7. Their character
span has dimension2 by Section2. Therefore chi7|V7 has rank2 and
is injective, chi7(V7)={0,5,9,12}, and

    [U3]=[U1 U2] in V7.                                   (6)

This dimension computation concerns the entire Jacobian image.
It does not say that every class of V7 comes from one curve point.

For ANY affine local P=(a,y) with y!=0, a-t is invertible in L7:
its norm is the monic characteristic-polynomial identity
N(a-t)=f(a)=y²!=0. Apply PS Proposition5.1 and equation(8) over
Q7 to the smooth double cover and the rational infinity I+.
The point has unramified support and the individual-infinity clause
kills I+, so the restriction to degree-zero divisors gives

    delta7(j(P))=[a-t].                                   (7)

This is the normalized C137/C142 map, now applied to arbitrary
Q7 points, not just localizations of rational points.

##### 4. Two complete-DVR disk lemmas

All components t_j are integral because t satisfies a monic
integral polynomial. Write D=c+7^n Z7. Integer c is never a root
of f by its rational irreducibility, so c-t_j and f(c) are nonzero.

Ordinary disk: suppose r_j=nu_j(c-t_j)<e_j*n for ALL j.
For any a in D, nu_j(a-c)>=e_j*n, hence

    (a-t_j)/(c-t_j)=1+(a-c)/(c-t_j) is in1+Pj.

It is a square in K_j: apply simple-root Hensel to Z²-u at1
over the complete DVR, since2 is a unit (Stoll Theorem3.8).
The component valuations are constantly r_j. Norming the component
squares proves f(a)/f(c) is a square in Q7. Consequently all a
in D have ordinates if f(c) is a Q7 square, and none do otherwise.
For a nonzero rational integer f(c), the exact test is even v7
and square unit residue in F7*, namely1,2,4. This test follows
again from Hensel after removing the even power of7. All realized
points in D have the same character, the quotient of (r_j mod2).
If c=0, excluding a=0 still leaves nonzero a in the disk.

One rational branch disk: suppose exactly one unresolved index j
has e_j=f_j=1 and nu_j(c-t_j)>=n, whereas r_i<e_i*n for
EVERY i!=j. Identify K_j=Q7 and write alpha=t_j in D.
It is a simple root of f. The other components never vanish on D.
Define the nonzero continuous factor

    g(a)=product_(i!=j) N_(K_i/Q7)(a-t_i),
    f(a)=(a-alpha)g(a),  d=g(c)!=0.

The ordinary component argument for i!=j shows g(a)/d is a
Q7 square throughout D and

    v7(g(a))=h=sum_(i!=j) f_i*r_i                       (8)

is constant. For any point with y!=0, equation f(a)=y² forces

    v7(a-alpha) = -h modulo2.                            (9)

All other valuation parities are fixed, so(9) determines ONE
character for the whole nonbranch point locus of D.

That character actually occurs arbitrarily close to alpha. For
every sufficiently large positive integer m take

    a_m=alpha+7^(2m)/d.
    f(a_m)=7^(2m)*g(a_m)/d.

The perturbation lies in7^n Z7 for all sufficiently large m,
and the last ratio is a nonzero square by the already proved
constant-squareclass property. Thus both nonzero ordinates exist.
The a_m are not alpha; they are also nonzero for m large since
alpha!=0 (f(0)=1057!=0). Their distance to alpha tends to zero.
This construction uses the FIXED d=g(c), with no circular choice
based on g(a_m), no finite root approximation, and no upper bound
on the varying valuation. The excluded branch point y=0 is not
silently counted. This proves both necessity and realization.

##### 5. Complete domain and actual seven-disk certificate

The checker reconstructs the integral partition as a complete
7-ary tree starting at Z7. Every split has exactly seven children;
no disk is missing or duplicated. A capped valuation37 is only
a lower bound, and cannot prove an ordinary strict inequality
since e_j*n<=36. Only exact valuations support those inequalities.
The actual certificate uses no capped valuation or unresolved leaf:
the root splits once into the seven disks c+7Z7.

| c | exact nu(c-t) | type / scalar square test | character of points |
| --- | --- | --- | --- |
| 0 | (1,0,0,0) | rational branch at P1 | 0 |
| 1 | (0,0,0,0) | v7(f(c))=0, unit2 square | 0 |
| 2 | (0,0,0,0) | valuation0, unit6 nonsquare | no points |
| 3 | (0,0,0,0) | valuation0, unit4 square | 0 |
| 4 | (0,1,1,1) | rational branch at P2 | 12 |
| 5 | (0,0,0,0) | valuation0, unit5 nonsquare | no points |
| 6 | (0,0,0,0) | valuation0, unit3 nonsquare | no points |

For c=0 the other norm valuations sum0, so the P1 parity in(9)
is0. For c=4 they sum2, so the P2 parity is0; the complete
parity vector is(0,0,1,1), mask12. At c=4 the ramified
coordinates have valuation1 strictly below e_i*n=2; they are
NOT additional unresolved branches. This strict inequality is a
necessary guard for the argument. The table covers all integral a
and both branch tails to unlimited precision.

For EVERY a with v7(a)<0, all t_j are integral, so

    nu_j(a-t_j)=e_j*v7(a).

Its parity vector is a scalar vector, giving character0 in W7.
Existence holds on the whole tail: put z=1/a in7Z7 and
F(z)=1-6z+69z²-38z³+6z⁴-240z⁵+1057z⁶. Then
f(a)=a^6 F(z), with F(z) in1+7Z7. Complete-DVR Hensel
gives a square root s of F(z); y=±a³s are both nonzero ordinates.
Together with the integral table this proves EXACTLY

    T7={chi7([a-t]): (a,y) in C(Q7), a*y!=0}={0,12}.      (10)

Neither a finite list of points nor a truncated root search is used
to infer this full-domain equality. In particular(10) does not
impose the local5 condition v5(y)<=0 at7.

##### 6. Full local labels and the global necessary condition

Every class in(10) lies in V7 by(7). Since chi7 is injective there,
the exact local Abel image of this domain is {1,[U3]}. Both classes
occur by Section5 and the branch realization lemma. For any global
label e, its local class [b_e] also lies in V7. Consequently

    exists local nonzero nonbranch point with class[b_e]
      IFF chi7([b_e]) in{0,12}
      IFF e1=e2.                                        (11)

The last equivalence follows from the eight checked label images.
The full local compatibility masks are{0,3,4,7}. Intersect with
C143's B={0,2,4,6}: the exact local7 compatibility set inside B
is S7={0,4}. Local classes may merge; no uniqueness of local labels
or rational realization of either global label is inferred.

Now let (a,y) be ANY rational affine point with a*y!=0 and
v5(y)<=0. C142 provides its unique global label, compatible with
EVERY finite completion. C143 forces e1=0. Applying(11) to the
same point over Q7 forces e1=e2, hence e1=e2=0.
Every C133 class1 image satisfies the nonzero and local5 hypotheses,
so the same necessary restriction applies to every such image.

##### 7. Evidence and limits

The new finite ring/ideal/valuation/partition computation is checked
independently with exact Fraction/SymPy arithmetic, including malformed
and mathematically corrupted data. The proof also depends on accepted
E1 geometry/order/descent premises, reviewed primary theorems and the
new complete disk and branch-tail arguments. Thus the ENTIRE assertion
is E1. Finite independent arithmetic does not turn the whole universal
chain into E3, and the source trust is explicit. No GRH or new
conjectural hypothesis is introduced.

This removes two of the four previously necessary global labels.
Neither remaining label is asserted to be globally realized in the
C133 locus. No rational-point census, exact Mordell-Weil basis,
emptiness, or Beal conclusion follows. The bounded task ends with
this complete local image, subject to its final independent review.

### Sources

#### T164 — source applications for the complete local-seven test

2026-09-20. Independent source and applicability memo. No target field,
valuation, rank, factorization or point computation was executed for
this memo. New prime, disk and image data remain conditional until the
producer, independent checker and full semantic review pass.

##### 1. Primary versions, fresh checks and accepted premises

The author-hosted PDFs were freshly opened with the web tool on
2026-09-20; their covers and relevant theorem locators were checked.
Fresh HTTP HEAD requests returned 200. Exact timestamps and headers
are in `sources/provenance.json`. The three local PDFs are verified
byte copies of the frozen T163 archives, whose full-body retrievals
were on the same date at 06:37 UTC. The present HEAD checks are not
described as new full-body digest comparisons or new publication dates.

| Primary source | Version and status | Archive SHA-256 |
| --- | --- | --- |
| [Poonen–Schaefer, Explicit descent for Jacobians of cyclic covers of the projective line](https://math.mit.edu/~poonen/papers/descent.pdf) | Author manuscript 10 February 1997, 40 pages; its cover identifies *J. Reine Angew. Math.* 488 (1997), 141–188. Manuscript pagination is used. | `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454` |
| [Milne, Algebraic Number Theory](https://www.jmilne.org/math/CourseNotes/ANT.pdf) | Author course notes, version 3.08, 19 July 2020, 166 PDF pages. | `24b83c789a89f25aebffb3cbe4ae5ca29edd0075acc072de093d140770630847` |
| [Stoll, Arithmetic of Hyperelliptic Curves](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf) | Summer Semester 2019 course notes; screen version 8 July 2020, 16:23, 46 pages. | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |

The filenames under `sources/` are respectively
`poonen-schaefer-descent-1997.pdf`,
`milne-algebraic-number-theory-2020.pdf`, and
`stoll-arithmetic-hyperelliptic-2020.pdf`. This verifies identified
sources and applicability, not any claim about the latest literature.

`sources/accepted-premise-bindings.json` binds thirteen existing files:
the accepted proof/index pairs C133, C136, C137, C138, C142 and C143,
and the C138 canonical order certificate. Their roles are:

* C133: every actual class-1 image is an affine point with nonzero
  coordinates; it imposes no assumed condition on v7(Y).
* C136: the normalized rational Di have symbols [Ui(t)].
* C137: K is the original degree-six field; the local descent map has
  exact kernel 2J(Q_ell), with its specified scalar quotient and norm.
* C138: the entire maximal order and integral basis, and four primes
  above 7. Their ramification and residue degrees are NEW here.
* C142: the original smooth genus-two model, inherited C134 infinity
  convention, complete global labels and compatibility under every
  localization. Its accepted proof contains its global rank inputs.
* C143: the remaining global labels satisfy epsilon1=0, masks 0,2,4,6.

There is no direct C141 input, gamma chart, primitive-element search,
new global-rank assertion or transferred third-sextic arithmetic.
The exact original model and symbols remain

    f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057,
    K=Q[t]=Q[T]/(f), C:Y^2=f(X), J=Jac(C),
    I±:(1/X,Y/X^3)=(0,±1), j(P)=[P-I+],
    U1=X^2-X-8/3, U2=X^2-X-26, U3=X^2-7X/2+3/2,
    b_epsilon=product_i Ui(t)^epsilon_i.

##### 2. Ideals, completions and the scalar quotient

Milne's printed/PDF page locators are as follows:

| Result | Printed / PDF page | Application |
| --- | --- | --- |
| Proposition 3.6; Theorem 3.7 | 48/50; 49/51 | DVR localizations of a Dedekind domain; unique factorization of nonzero ideals. |
| Example 3.26(c) | 56/58 | A prime exponent in a principal fractional ideal is its normalized discrete valuation; the following valuation discussion supplies the unequal-valuation rule. |
| Theorem 3.29 | 57/59 | Integral closure of a Dedekind domain in a finite separable fraction-field extension is Dedekind. Apply to Z and K/Q. |
| Factorization-in-extensions definitions and Theorem 3.34 | 59/61 | Ramification exponents, residue degrees and their degree sum. |
| Lemma 7.25 and preceding paragraph | 116/118 | Completion preserves residue rings, uniformizer and value group. |
| Theorem 7.38 | 123/125 | A finite separable extension of a complete discretely valued field is complete, with the stated norm/absolute-value formula. |
| Corollary 7.42; Remark 7.43 | 124/126 | Local degree ef and normalized valuation restriction. |
| Propositions 8.1–8.2; Corollary 8.4 | 136/138 | Completion factors, tensor-product decomposition and norm compatibility. |

The NEW finite input must prove four distinct prime ideals P_j in the
accepted O_K, their exact residue-field quotients of size 7^f_j, and

    7 O_K = product_(j=1..4) P_j^e_j.

Surjective field quotient maps with the full stated kernel lattices
prove primality; complete ideal products in the full order prove the
equality. Unique factorization then proves that no prime is missing.
For a nonzero integral beta, membership in P_j^r and nonmembership in
P_j^(r+1) proves its exact normalized valuation r. A truncated row
proves only the lower bound actually supported by its memberships.
The denominators 3,1,2 in the Ui have valuation zero above 7.

The sources give, for F_j=K_(P_j) and L7=K tensor Q7,

    L7=product_j F_j,   [F_j:Q7]=d_j=e_j*f_j,
    nu_j(c)=e_j*v7(c) for EVERY c in Q7*,
    v7(N_(L7/Q7)(beta))=sum_j f_j*nu_j(beta_j).

The last formula uses RESIDUE degrees f_j, not d_j or e_j. Indeed the
extended base absolute value of beta_j is 7^(-nu_j(beta_j)/e_j), and
Theorem 7.38 with degree e_j*f_j gives norm valuation f_j*nu_j(beta_j).
The product norm is the product of these local norms, also for local
elements that are not images of a global element. The determinant
definition of norm and base change give, for EVERY a in Q7,

    N_(L7/Q7)(a-t)=f(a).

The characteristic-zero irreducible factors of f over Q7 correspond to
these four fields and have degrees d_j. This assertion does not assume
that Z7[t] is the maximal order or that reduction of f modulo 7 is
squarefree. No good-reduction assertion is made.

Let ebar=(e_j mod 2)_j and W7=F2^4/<ebar>. Define

    chi7:L7*/(L7*^2 Q7*) -> W7,
    chi7([beta])=[(nu_j(beta_j) mod 2)_j].

Squares add an even vector; a diagonal scalar c adds v7(c)*ebar.
This proves well-definedness for ALL local scalars. An individual
odd-ramification valuation is not itself a character on this quotient.

##### 3. The actual local Abel map and its full Jacobian image

PS Proposition 5.1, pp8–9, applies over k=Q7 with covering prime 2.
The base is infinite and characteristic zero, contains mu_2, and the
accepted smooth cyclic cover has six simple finite branch points and
two individually rational unramified infinities. The original X and t
are retained. The proposition kills EACH rational infinity on Pic(C).
Its degree-zero restriction is equation (8), p9; the rational I+ makes
Pic^0(C)=J(Q7), consistent with the accepted C137 map. Hence

    delta7(j(a,y))=[a-t] whenever (a,y) in C(Q7) and y != 0.

Such a-t is invertible in every factor because f(a)=y^2 != 0. A local
ramification point with y=0 is outside this raw-evaluation domain.
This is a fresh all-local-point application, not an inference that
C142's theorem about rational points already has that local quantifier.
PS diagram (23), p29, and C142 give the same global label under
localization; independent local label choices are not substituted.

PS Proposition 6.2 and its ensuing identification, pp10–11, describe
J[2] as even subsets of the six roots modulo complement. Here there
are four Galois orbits, of positive sizes d_j summing to six. At least
one d_j is odd, since four positive even sizes would sum to at least
eight. An invariant class cannot have a Galois element exchange an
even subset with its complement: their equal sizes would have to be
three. Thus invariant classes come from orbit unions. Even cardinality
imposes one nonzero linear condition on four orbit indicators; the
full root set lies in that kernel and quotienting by it removes one
dimension. Therefore dim_F2 J(Q7)[2]=2. This is also consistent with
PS Lemma 12.9, p28, whose odd-factor hypothesis is available here.

PS Lemma 12.10, p29, applies with k=Q, k_v=Q7, genus 2, covering prime
2 and phi=[2]. Since |2|7=1, it identifies the orders of J(Q7)/2J(Q7)
and J(Q7)[2]. It requires no good reduction. C137's exact kernel gives

    V7=delta7(J(Q7)),  dim_F2 V7=2.

The degrees d_j are auxiliary field degrees, not the base degree in
that index formula. The three localized Ui lie in V7 by C136. Thus a
NEW character matrix of rank 2 proves chi7|V7 injective; rank greater
than 2 is impossible under the premises. Rank below 2 supplies no such
injectivity conclusion and cannot be disguised as full Abel coverage.

##### 4. Complete-DVR square lemma and ordinary leaves

Stoll Theorem 3.8, printed/PDF p13, states the simple-root lifting
theorem for ANY complete DVR. For every completed valuation ring R_j,
its residue characteristic is 7, so every element u in 1+maximal-ideal
is a square: apply the theorem to Z^2-u at the simple residue root 1,
whose derivative is the unit 2. Ramification is allowed. It follows
also that a nonzero q in Q7 is a square exactly when v7(q) is even and
the residue of its unit part is a nonzero square in F7.

Consider a certified disk D=c+7^n Z7 with c an integer and n>=0. Put
r_j=nu_j(c-t_j). These values are finite: the global field embedding
into every F_j is injective and C137 excludes a rational root c of f.
If r_j<e_j*n for EVERY j, then for every a in D,

    (a-t_j)/(c-t_j)=1+(a-c)/(c-t_j) in 1+maximal-ideal(R_j).

Each ratio is a square and has valuation zero. Every component
valuation is consequently r_j, and f(a)/f(c) is a square in Q7 by
taking norms. Thus the entire disk has ordinates if and only if f(c)
is a square in Q7, decidable by its exact valuation and unit residue.
If realized, it contributes exactly the class of (r_j mod 2) to W7.
If c=0, a different nonzero element of the same disk supplies a point;
deleting the single abscissa zero does not delete this disk's image.

##### 5. One rational branch leaf: necessity AND realization

This paragraph is a new elementary consequence of the cited sources,
not a quoted theorem and not evidence that a target disk passes it.
Its complete assumptions are: D=c+7^n Z7 as above; one index j has
e_j=f_j=1 and r_j>=n; every i!=j has r_i<e_i*n. Exact lower-bound
membership suffices for r_j>=n; all other strict inequalities require
the certified finite valuations. Two unresolved factors do not qualify.

Since [F_j:Q7]=1, its original generator t_j is a root alpha in Q7.
The membership r_j>=n says alpha lies in D. The strict other-factor
inequalities exclude every other branch root from the disk. Define

    g(a)=product_(i!=j) N_(F_i/Q7)(a-t_i).

This polynomial is nonzero at EVERY a in D, and
f(a)=(a-alpha)*g(a). Put d=g(c), a nonzero Q7 scalar. For each i!=j
and every a in D, the ratio (a-t_i)/(c-t_i) is a square by the ordinary
argument. Consequently g(a)/d is a square in Q7, and

    v7(d)=sum_(i!=j) f_i*r_i.

For every nonbranch point (a,y) above this disk, y^2=(a-alpha)*g(a)
forces

    v7(a-alpha) = -sum_(i!=j) f_i*r_i (mod 2).

All other component parities are fixed. This proves that such points
can contribute ONLY one vector to W7; it is not merely a necessary
test on a finite list of approximations.

For the reverse inclusion choose ANY sufficiently large integer m and
put

    h=7^(2m)/d,  a=alpha+h.

Then h is nonzero and v7(h)>=n, so a belongs to D and a!=alpha. Choose
m large enough also to avoid a=0; there is at most one such exceptional
choice. Because g(a)/d is a square,

    f(a)=7^(2m)*g(a)/d

is a nonzero square in Q7. Both ordinates therefore exist. Their
varying component has the stated parity, and m may grow arbitrarily,
which proves existence arbitrarily close to alpha. This proves the
single claimed image value and treats the WHOLE branch tail without
an explicit computation of alpha or an upper bound on v7(a-alpha).
It does not produce a point over Q. The actual ramification point
(alpha,0) remains excluded, as required by the target domain.

##### 6. Infinity tail, partition and meaning of the output

For every a with v7(a)<0, integrality of each t_i gives
nu_i(a-t_i)=e_i*v7(a). Its parity vector is a multiple of ebar, hence
chi7([a-t])=0. Monicity gives f(a)=a^6 F(1/a) with
F(1/a) in 1+7Z7. The scalar instance of Stoll's theorem supplies its
square root and both nonzero ordinates. This covers the entire
nonintegral tail and proves 0 belongs to the exact point image.

A checked finite 7-ary tree starts with Z7 and replaces each split
disk by ALL its disjoint seven children. Induction proves that its
leaves partition Z7. If every leaf has one of the two certificates
above, their realized character values, together with zero from the
infinity tail, are EXACTLY

    T7={chi7([a-t]) : (a,y) in C(Q7), a*y!=0}.

No full group law, good reduction, or finite-to-infinite sampling
inference enters this step. Any unresolved leaf at the prescribed
depth or node cap leaves the exact-image contract incomplete.

For B={0,2,4,6}, define S7={epsilon in B: chi7([b_epsilon]) in T7}.
This is precisely character compatibility. If the Ui character matrix
has rank 2, both a point's symbol and each b_epsilon lie in V7 and
chi7 is injective there; therefore character compatibility is equivalent
to equality of the FULL local descent classes. Only under that gate
does S7 become exact local Abel-label compatibility. Even then several
global labels may have the same local class, and no rational point
realizing a surviving label is asserted. Every actual C133 image must
use its single global C142 label in S7. The zero label survives.

##### 7. Source verdict and dependency boundaries

    C138 + NEW exact ideals -> completions, valuations and W7
    C137/C142 + PS5.1 -> every nonbranch local Abel symbol
    four factors + PS6.2/12.10 + C137 -> dimension of V7
    NEW complete disk tree + DVR Hensel/norm -> exact T7
    C136/C142/C143 + NEW character matrix -> S7 and rank-gated refinement

Source/input/scope verdict: GO for this proof route. Every needed
external result has an identified, freshly checked primary source;
the complete branch-tail deduction is supplied above. New ideal,
valuation, rank, tree and image assertions remain to be verified,
and the assembled universal proof still needs independent review.

Critical falsifiers include a scalar not removed by the quotient,
using local degrees instead of residue degrees in a norm valuation,
two unresolved components in a supposed branch leaf, a non-strict
ordinary inequality, a missing child disk, a false unit-square test,
rank above 2, or an output missing the realized zero character.

The nearest completed result C143 used the restricted local-five
ordinate condition to force a zero image. No such restriction is
available here. T164 instead computes the image of ALL nonbranch
affine local points by a complete disk/tail argument. C142 supplies
global labels but no local-seven point image. Neither success nor a
verified no-pruning result is a rational census, class-1 emptiness
theorem, odd-index/full-basis claim, local-three result or Beal result.
Source applicability has high verifiability; the principal new risk
is incomplete or incorrectly classified disk coverage, addressed by
the explicit universal leaf hypotheses and finite checker gates.
Assessment of the bounded mathematical route, on a five-point scale:
value 4, tractability 4, verifiability 5, information gain 4, cost 3,
epistemic risk 3. It supplies the next exact local constraint for the
common global label cover; it does not itself remove the zero label.

<a id="s165"></a>

## 165. Class1 zero label

Statements and finite conclusions

**C146.** Fix theta with theta^2+theta+9=0 and E=Q(theta), and put
phi(T)=15T^7-35T^6+21T^5. Let
f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057,
C/Q its smooth projective curve Y^2=f(X), J=Jac(C),
I+ its infinity with Y/X^3=+1, and j(P)=[P-I+].
Use the ordered global labels e in F2^3 of C142, associated to
U1=X^2-X-8/3, U2=X^2-X-26, U3=X^2-7X/2+3/2
and their specified signed divisor classes.

For EVERY signed x,y,z in Z and r in Q satisfying
xyz!=0, gcd(|x|,|y|,|z|)=1, x^5+y^3=z^7 and
phi(r)=x^5/z^7, set w=rz, A=z^2+wz-3w^2,
B=-w(z+w), beta=A+B*theta. At least one rational pair
(u,v)!=(0,0) with beta=(u+v*theta)^3 exists.
For EVERY such pair, w,u,v are integers, w!=z, u*v!=0,
and, with q=N_(E/Q)(u+v*theta)=u^2-u*v+9*v^2,
one has q in Z\{0}, y=(z-w)*q and
7 does not divide q*(z-w)*(u-4*v).

Put S=(z+w)^2+3*w^2, X=u/v and Y=S/v^3.
Then P=(X,Y) is a nonzero affine point of C(Q),
v5(Y)=-3*v5(v)<=0, and X is not in 4+7Z7.
More precisely, if 7 divides v then v7(X)=-v7(v)<0;
if 7 does not divide v then X belongs to Z7 and X mod7 is not4.
The normalized local symbol delta7(j(P)) is trivial.
The UNIQUE global C142 label of P is e=(0,0,0);
equivalently j(P) belongs to 2J(Q).
Thus every original tuple satisfying the rational-root hypothesis
has an associated first-sextic point with this property, and every
class1 witness gives such a point.

This is a necessary condition on the ACTUAL Fermat/root/class1 image.
It does not assert the same zero global label for all rational points
satisfying only the necessary 3/5-adic conditions of C133, nor assert
an original solution or root exists. It gives no rational-point census,
emptiness of the doubling locus, exclusion of the rational-root branch,
statement about the other factor branches, or Beal conclusion.

### Proof

#### C146 — every actual class-one image has global label zero

2026-09-20. Full E1 working argument. The exact statement is
statement.txt; the direct accepted proof/index bytes are in input-pins.json.
This is a proof composition with elementary exact algebra. No new
numerical target run, software arithmetic implementation or external
theorem is needed.

##### 1. Exact domain and accepted premises

Fix an ARBITRARY signed tuple x,y,z in Z and r in Q satisfying the
nonzero, primitive Fermat/root hypotheses of statement.txt, and then
an ARBITRARY rational class1 witness (u,v)!=(0,0). The notation
w=rz, A=z²+wz-3w², B=-w(z+w), theta²+theta+9=0 and
beta=A+Btheta is exactly the notation in C110/C132/C133.
In particular B is not its negative and the original Fermat y is
not the later curve ordinate Y.

The accepted hypotheses match as follows.

| Premise | Exact consequence used | Locator |
| --- | --- | --- |
| C110 | w!=z, beta!=0, 7 does not divide original y, and N(beta)=(-y/(w-z))³ | transfer-proof.md Sections1,2,4 |
| C132 | at least one class1 witness exists; EVERY such witness has w,u,v in Z, v!=0, primitive pairs, and the stated first-sextic map | proof.md exact statement and remaining-class section |
| C133 | u*v!=0, S=(z+w)²+3w²>0, X=u/v and Y=S/v³ are nonzero affine coordinates, v5(Y)=-3v5(v)<=0 | proof.md Sections1,3,4,5 |
| C142 | unique global label e, actual j(P)=[P-I+], labels compatible at every completion, e=000 iff j(P) in2J(Q) | proof.md Sections3–6 |
| C145 | e1=e2=0 for every nonzero rational affine point with v5(Y)<=0; complete local7 disk images; mask4 has character12, mask0 has character0 | proof.md Sections3–6 |

Every direct premise is accepted at E1. C143 is used inside accepted
C145; no local5 computation is repeated. C110's local factor-profile
and quadratic-order dependencies are inherited through its accepted
proof, not rediscovered. No rational-point census for this first curve
or choice of a full Mordell-Weil basis is assumed.

The every-witness integrality in C132 is essential: we do not infer
it for all witnesses merely because one integral witness exists.
Likewise, existence of a class1 witness is conditional on the original
tuple/root antecedent; it is not existence of an original solution.

##### 2. Cheap exact pilot and the quadratic norm

Conjugation in the fixed quadratic field is theta_bar=-1-theta,
so theta+theta_bar=-1 and theta*theta_bar=9. Direct multiplication
for arbitrary rational u,v gives

    (u+vtheta)(u+v theta_bar)
      =u²+uv(theta+theta_bar)+v² theta*theta_bar
      =u²-uv+9v².                                      (1)

Write this rational number as q. The exact coefficient pilot, in
the order u²,uv,v², is

    norm in(1):              (1,-1,9),
    (u-4v)²:                (1,-8,16),
    7v(u-v):                (0,7,-7),
    sum of the last two:    (1,-1,9).

Thus the second identity holds as a polynomial identity over Z:

    q=(u-4v)²+7v(u-v).                                  (2)

These displayed coefficient calculations are the cheap pilot and
universal algebra check, not a finite sampling argument. The independent
reviewer checks them separately; no program, residue sweep or numerical
precision is needed.

##### 3. Signed integer identity and the unit norm

C132 makes u,v,w integral before any integer divisibility is used.
Equation(1) therefore gives q in Z. The element gamma=u+vtheta is
nonzero: gamma³=beta and C110 gives beta!=0. Its conjugate is also
nonzero in the field E, so q=gamma*gamma_bar is nonzero.

Conjugation commutes with multiplication. Since beta=gamma³,

    N(beta)=gamma³*gamma_bar³=q³.

The exact accepted C110 norm identity, with w!=z already established,
therefore yields

    q³=(-y/(w-z))³.

Cubing is injective on Q, including negative values. For example,
a³=b³ implies (a-b)(a²+ab+b²)=0; the second factor equals
((2a+b)²+3b²)/4 and can vanish only when a=b=0.
Consequently

    q=-y/(w-z),      y=(z-w)q.                          (3)

No complex cube-root choice or positivity convention is involved.
All quantities in the product on the right are integers. C110 gives
7 not dividing the ORIGINAL y. If 7 divided either q or z-w,
it would divide y by(3). Therefore both q and z-w are 7-units.

Reducing the polynomial identity(2) modulo7 gives

    q=(u-4v)² modulo7.

Since q is a unit, u-4v is a unit as well. Equivalently, if
7 divided u-4v, the displayed square and q would both be zero
modulo7, a contradiction. Since7 is prime, their product is also
a unit:

    7 does not divide q(z-w)(u-4v).                     (4)

The three quantities q, S=(z+w)²+3w², and
N_(K/Q)(X-t)=Y² have different meanings. Equations(1)–(4)
use only the QUADRATIC norm q and the ORIGINAL y; no unit
condition on Y or on S at7 has been inserted.

##### 4. All denominator valuations and the excluded disk

The integers u,v are nonzero by C133, so all valuations used below
are finite. There are two exhaustive cases.

If 7 divides v, equation(1) gives q=u² modulo7. Since q is a
unit, 7 does not divide u. Hence v7(u)=0 and

    v7(X)=v7(u)-v7(v)=-v7(v)<0.                         (5)

This covers arbitrarily large positive v7(v). Such an X is not in
the integral disk4+7Z7. No bounded denominator argument is used.

If 7 does not divide v, then v is a unit of Z7 and X=u/v
belongs to Z7. If X were congruent to4 modulo7, multiplication
by the unit v would give u-4v=0 modulo7, contradicting(4).
Thus X is again outside4+7Z7.

These cases prove the precise local abscissa assertions in the
statement, including all rational presentations inherited from the
integral witness. Possible cancellation in the fraction cannot
change the exact valuation formula(5).

##### 5. Local zero and the SAME global label

C133 supplies a genuine point P=(X,Y) on the ORIGINAL first
sextic, with X*Y!=0. C145 can therefore be applied to this point
over Q7, and the raw Abel evaluation is defined.

In case(5), its entire nonintegral tail has trivial local symbol.
In the integral case, Section4 excludes the disk4+7Z7.
Disks2+7Z7,5+7Z7 and6+7Z7 have no curve ordinate by C145,
so a genuine point cannot lie there. The remaining possible disks
0+7Z7,1+7Z7 and3+7Z7 all have trivial symbol on their nonbranch
point loci. Here Y!=0 has already excluded the branch points.
Thus in every case

    delta7(j(P))=1.                                     (6)

Equation(6) ALONE would not imply zero global label. We first use
the other accepted part of C145. The point is rational, nonzero affine
and has v5(Y)<=0 by C133, so its UNIQUE C142 label satisfies
e1=e2=0. Only e=000 and e=001, masks0 and4, remain.

Localization preserves THIS SAME label by C142. Mask0 has local
character0; mask4, the class of U3, has nonzero character12.
Equation(6) has character0, so mask4 is impossible. Hence

    e=(0,0,0).                                         (7)

C142 defines the unique label by
j(P)-sum_i ei Di in2J(Q). Setting all ei to zero in that exact
criterion gives j(P) in2J(Q). The converse interpretation of zero
label also follows from uniqueness; it does not require an assumed
integral basis of the Mordell-Weil group.

The reasoning began with an arbitrary class1 witness, so(7) holds
for EVERY such witness. C132 supplies at least one whenever the
original tuple/root antecedent is met. This gives the asserted
conditional existence of an associated point satisfying the new
condition, without asserting an original tuple or root exists.

##### 6. Falsifiers, boundary controls and evidence limit

Omitting the unit-norm premise breaks the elementary residue
implication. Take u=4,v=1. Then q=16-4+9=21, u-4v=0,
and X=4 lies in the excluded disk. The isolated integer identity(3)
is compatible with z-w=1,y=21, or with z-w=-1,y=-21.
These are controls of the sign and unit argument ONLY; no beta
identity, Fermat equation or rational-root witness is asserted for
these numbers. They therefore expose the missing hypothesis
without pretending to refute the full theorem.

A second semantic falsifier concerns the local-to-global step.
The rational Jacobian class D1+D2+D3 has nonzero global label111,
because the C142 symbols are independent globally. Its localized
symbol at7 is nevertheless trivial: C145 gives [U3]=[U1 U2],
so [U1 U2 U3]=[U3]²=1. This is a class in J(Q), not an
assertion of a curve point of label111. It proves that an inference
from local zero to global zero without the two-label bound would
be invalid. Section5 explicitly uses that bound first.

The divisions by w-z and v occur only after the corresponding
nonzero premises. Integral divisibility follows only after C132
integrality. Signed y,z-w and v are allowed throughout. There is
no omitted infinite valuation of zero or finite height condition.
The same normalization and infinity baseline are used throughout.

This is a complete E1 working proof relative to accepted
C110/C132/C133/C142/C145. An independent semantic review of the
composition does not independently reprove every universal premise
and does not justify E3. No new external theorem, conjectural
hypothesis, formal-kernel assertion, or promotion to E4/E5 is used.

The new information is that every ACTUAL class1 image lies in the
normalized doubling locus. It does not put every rational point
satisfying only C133's necessary conditions in that locus. It does
not determine its rational points or prove it empty. The rational-root
antecedent and all other factor branches remain outside any claimed
exclusion. No Beal conclusion follows.

<a id="s166"></a>

## 166. Zero class model

Statements and finite conclusions

**C147.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057,
K=Q[t]=Q[T]/(f), C/Q its smooth projective curve Y^2=f(X),
J=Jac(C), I+ and I- its infinities with Y/X^3=+1 and -1,
and j(P)=[P-I+]. Use the ordered basis(1,t,...,t^5).
For EVERY W=(W0,...,W5) in Q^6 let h=sum Wi*t^i,
h^2=sum qi(W)*t^i, M(W) the multiplication matrix of h,
and n(W)=det M(W)=N_(K/Q)(h).
The certificate gives ALL coefficients of the six homogeneous
quadratic forms qi and of M(W) in this fixed basis.
Let Z be the projective subscheme of P^5_Q defined by q2=q3=q4=q5=0.
Put A=X^3-3X^2-24X+17, B=6X^2-6X-16, eta=A(t)/B(t).

For EVERY [W] in Z(Q), q0(W),q1(W) are not both zero,
h!=0 and n(W)!=0. The formulas
X=-q0/q1, Y=-n/q1^3 on q1!=0 and
z=-q1/q0, s=n/q0^3 on q0!=0
give compatible points on the affine and reciprocal charts of C,
where z=1/X, s=Y/X^3 on their overlap and
s^2=1-6z+69z^2-38z^3+6z^4-240z^5+1057z^6.
They are independent of the nonzero rational representative W.
They define a BIJECTION of sets
Z(Q) -> {P in C(Q): j(P) belongs to 2J(Q)}.
In particular each signed rational curve point in that locus
has exactly one rational projective preimage.
The entire rational fiber q1=0 is exactly {[1],[eta]};
these map to I+ and I- respectively.
Here [h] means the projective class of the coordinates of h in K.
Multiplication by eta defines a rational projective involution of Z,
and under this bijection it induces (X,Y)->(X,-Y) and I+<->I-.
Exactly eta^2=-3 and N_(K/Q)(eta)=27.

Consequently, for EVERY signed x,y,z0 in Z and r in Q with
x*y*z0!=0, gcd(|x|,|y|,|z0|)=1, x^5+y^3=z0^7 and
15r^7-35r^6+21r^5=x^5/z0^7, put w0=r*z0,
theta^2+theta+9=0 and
beta=(z0^2+w0*z0-3w0^2)-w0*(z0+w0)*theta.
For EVERY rational pair(u,v)!=(0,0) with beta=(u+v*theta)^3,
the actual C146 point
P=(u/v,((z0+w0)^2+3w0^2)/v^3)
has exactly one lift in Z(Q), with q0*q1!=0.
At least one such class1 witness exists conditionally on this
Fermat/root antecedent, by the accepted C146 theorem.

The rational-point assertion does not assert any geometric degree,
smoothness, connectedness or genus for Z, or identify a geometric
multiplication-by-two pullback. It gives no rational-point census,
affine emptiness, existence of an original solution/root,
rational-root-branch exclusion or Beal conclusion.

### Proof

#### C147 — an explicit signed rational model of the zero Abel class

2026-09-20. T166/P92. Complete working argument, target E1.
statement.txt gives the exact domain and conclusion. The fixed
coefficient certificate and this universal argument have distinct roles.

##### 1. Fixed objects and exact accepted premises

Use the original f,K,C,J,I± and j of statement.txt, without changing
the generator or infinity baseline. The direct accepted E1 premises are:

| Premise | Part used |
| --- | --- |
| C134 | The two stated charts cover C; their only points at infinity are I±=(0,±1). |
| C137 | f is irreducible over Q, so K is a FIELD of degree6. |
| C140, proof Section4 | The FULL kernel Q*/Q*² -> K*/K*² is generated by[-3]; eta=A(t)/B(t) squares to-3. |
| C142 | For every rational affine P=(X,Y), zero Abel label is equivalent to X-t=c*h², c inQ*,h inK*; both infinities have zero label. |
| C146 | Every actual signed primitive Fermat/root/class1 image is nonzero affine and has zero Abel label, with conditional witness existence. |

The proof/index pairs are pinned. The FULL scalar kernel is needed,
not merely its restriction to the S-supported rational scalars.
Only C140's elementary Section4 conclusion is used; no new class/unit
calculation, numerical rank, saturation or full Mordell-Weil basis
is assumed. C142 fixes j(P)=[P-I+], not a different divisor baseline.
C137 irreducibility implies f(X)!=0 for EVERY rational X, so every
rational affine curve point has nonzero ordinate.

The accepted scalar kernel also has a short explanatory proof.
The identity f=A²+3B² and deg B<6 give B(t)!=0 and eta²=-3.
A nonsquare rational number becoming a square in K yields a quadratic
subfield. Two distinct such quadratic subfields would have a degree4
compositum in a degree6 field, impossible by the tower law. Thus
Q(eta) is the only quadratic subfield. This explains why the complete
kernel, including scalars of arbitrary support, has exactly two classes.

##### 2. The complete finite algebra certificate

Let e_i=t^i for0<=i<6 and let M_i represent multiplication by e_i
in the ordered basis(1,t,...,t^5), acting on coordinate columns.
The certificate lists all216 entries of these six6-by6 matrices.
For the21 lexicographic pairs(a,b),0<=a<=b<6, the coefficient of
W_a W_b in qi is the i-th coordinate of e_a e_b times1 ifa=b
and times2 otherwise. Thus the six rows contain ALL126 coefficients,
including zeros. The four last rows are the explicit defining equations
of Z. This is a complete finite expression, not a list of tested points.

For ALL W overQ these definitions give

    h²=sum_i qi(W)e_i,
    M(W)=sum_i Wi M_i,
    M(W)²=sum_i qi(W) M_i.                              (1)

The producer constructs the rational quotient algebra in Sage and checks
the final matrix equality as a polynomial identity. The independent
checker reconstructs every product by reducing powers modulo the same
monic f and compares every coefficient. It imports no producer logic.
The norm is the determinant of the explicit multiplication matrix;
an expanded six-variable norm polynomial is unnecessary.

Let H(a,b)=det(aI+bM_1). The complete homogeneous identity is

    H(a,b)=a^6+6a^5b+69a^4b²+38a³b³+6a²b^4+240ab^5+1057b^6
          =b^6 f(-a/b) when b!=0.                       (2)

It is verified coefficientwise using the full univariate determinant
det(aI+M_1); homogeneity of the6-by6 determinant gives the displayed
two-variable polynomial, including its b=0 specialization. This is
also N(a+bt), by the definition of the multiplication representation.
Writing F(z)=z^6 f(1/z), the polynomial identity

    H(a,b)=a^6 F(-b/a) when a!=0                        (3)

has the complete reciprocal coefficient row in the certificate.

The exact vector of eta is

    (-1414,1557,-108,415,-33,6)/2450.

The certificate and checker verify B(t)eta=A(t), eta²=-3,
M_eta²=-3I and det M_eta=27. In particular eta is not rational,
since-3 is not a rational square. Its exact norm also follows from
the tower: N_(Q(eta)/Q)(eta)=3 and [K:Q(eta)]=3, so N_K/Q(eta)=27.
Both explanations fix the POSITIVE sign, not merely its square.

##### 3. Every rational projective point maps to the complete curve

Fix an ARBITRARY [W] in Z(Q) and choose a nonzero rational vector W.
Its associated h is nonzero because the six basis elements are
independent. Since K is a field, h is invertible, n=N(h)!=0, and
h² is nonzero. OnZ the defining equations give

    h²=q0+q1*t.                                        (4)

Thus q0 and q1 cannot vanish together. This argument is overQ, as
required; it does not pretend K tensor Qbar is still a field.

Taking determinants of(1), or norms of(4), gives the universal identity

    n²=H(q0,q1).                                       (5)

If q1!=0, set X=-q0/q1 and Y=-n/q1³. Equations(2),(5) give
Y²=f(X). This case includes q0=0; no division by q0 is made.
AlsoY!=0. Rewriting(4) gives

    X-t=(-1/q1)h².                                     (6)

By C142 this actual rational curve point has zero Abel label.

If q0!=0, set z=-q1/q0 and s=n/q0³. Equations(3),(5) give
s²=F(z), so this lies on the accepted reciprocal chart. When q1!=0
as well, direct signed simplification gives

    z=1/X,   s=Y/X³.

The two formulas therefore agree on their entire overlap. Ifq1=0,
(5) gives n²=q0^6, so z=0 and s=±1. By C134 these are exactly I±;
both have zero label by C142. No artificial affine formula is evaluated
at a zero denominator, and the complete curve is covered.

Replacing W by lambda W for any lambda inQ* replaces qi bylambda²qi
and n bylambda^6 n. Both charts are unchanged. This proves a
well-defined map of rational-point sets into the zero Abel locus.

##### 4. The involution and the exact ordinate sign

Multiplication by eta is an invertible rational linear map E=M_eta.
For ALL W, (eta*h)²=-3h² implies coefficientwise

    qi(EW)=-3qi(W) for every i,   n(EW)=27n(W).         (7)

The six quadratic identities are independently checked for every
coefficient; norm multiplicativity follows also from
M(eta*h)=M_eta M(h) and determinants. Consequently E preserves
the four defining equations and induces a projective automorphism
of Z. Since E²=-3I, its square is the identity projectively.

On the affine chart, X is unchanged and

    Y(EW)=-27n/(-3q1)³=-Y(W).

On the reciprocal chart, z is unchanged and

    s(EW)=27n/(-3q0)³=-s(W).

Thus it induces the hyperelliptic sign involution, including exchange
of the two infinity points. It is not the identity on rational
projective points: eta*h=lambda*h with rational lambda andh!=0
would force eta=lambda in the field, which is impossible.

This is a projective involution preserving the scheme equations.
It proves no dimension, smoothness, connectedness or degree forZ.

##### 5. Surjectivity for every signed rational point

Let P=(X,Y) be ANY rational affine point with j(P) in2J(Q).
C142 supplies c inQ*, h inK* with X-t=c*h².
Expand h in the fixed rational basis. Then

    q0=X/c, q1=-1/c, q2=q3=q4=q5=0,

so [h] is a rational point ofZ withq1!=0 and the correct X.
Norms show that its mapped ordinateY0 satisfies Y0²=f(X)=Y².
The field Q has characteristic zero andY!=0, hence Y0=Y orY0=-Y.
In the first case [h] maps toP; in the second case [eta*h] does,
by Section4. This argument covers both signs without choosing an
unjustified norm-square-root convention.

The rational boundary points [1] and[eta] have

    q(1)=(1,0,...,0), n(1)=1;
    q(eta)=(-3,0,...,0), n(eta)=27.

The reciprocal formula therefore sends them to(0,+1)=I+ and
(0,-1)=I-, respectively. Both are in the target by C142.
This proves surjectivity on the ENTIRE rational zero Abel locus,
not merely on its affine part or known points.

##### 6. Rational uniqueness and the entire infinity fiber

Suppose [h] and[h'] map to the same rational affine point.
Bothq1,q1' are nonzero, and(4) has the forms
h²=q1(t-X), h'²=q1'(t-X). Since t-X andh are nonzero,

    (h'/h)²=q1'/q1 inQ*.

The FULL scalar-kernel premise says this rational scalar is either
lambda² or-3lambda², for some lambda inQ*. In the field K,
the first case gives h'/h=±lambda, since(a-b)(a+b)=0
has no other possibilities. The second similarly gives
h'/h=±lambda*eta. Absorb the sign into lambda.
Thus [h']=[h] or[h']=[eta*h].
The latter changes the nonzero ordinate by sign, so it cannot
map to the SAME signed point. The rational affine fiber is unique.

Now take ANY rational [h] inZ withq1=0. Equation(4) says
h²=q0 inQ*, so the same full kernel gives h=±lambda or
h=±lambda*eta. Hence the entire rational boundary is exactly
{[1],[eta]}. They are distinct and their images are the distinct
infinities by Section5. The infinity fibers are therefore unique
as well. No affine point maps to infinity because itsq1 is nonzero.

Combining Sections3,5,6 proves the exact bijection of rational-point
SETS in statement.txt. This does not imply a birational or geometric
isomorphism: uniqueness used the scalar kernel of the specific field
K/Q and is a rational assertion, not a count of geometric fibers.

##### 7. Every actual image lifts and the evidence boundary

C146 has exactly the signed, nonzero, primitive Fermat/root/class1
domain repeated in statement.txt. Every such witness gives its
specified nonzero affine point P and j(P) in2J(Q). The bijection
therefore gives exactly one rational projective lift. Since P is
affine, q1!=0; since its X=u/v is nonzero, X=-q0/q1 givesq0!=0.
Conditional existence of at least one class1 witness is inherited
from C146. No original tuple or root is asserted to exist.

The development pilot checks all fixed forms/matrices, eta norm,
both boundary signs, rational rescaling and complete chart identities.
The independent checker supplies a different exact implementation and
semantic mutation controls. A missing coefficient, lost boundary,
wrong chart sign or insufficient scalar-kernel premise would break
a displayed step. Finite calculations alone do not establish the
surjectivity or uniqueness arguments of Sections5–6; those require
the full mathematical review.

The full result has target E1, with the accepted universal premises'
stated trust. No independent second proof of every premise, formal
kernel, E4/E5 or Beal announcement is claimed. There is no point
census, height search, affine-emptiness result or rational-root exclusion.
Properties such as geometric smoothness, genus, map degree or
identification with a geometric [2]-pullback remain separate obligations.

<a id="s167"></a>

## 167. First sextic three saturation

Statements and finite conclusions

**C148.** Let C/Q be the smooth projective curve Y^2=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, J=Jac(C), I+ and I- its infinity points with Y/X^3=+1 and -1, m=I++I-, and Di=[Ei-m], where Ei is the graph Ui=0,Y=Vi and (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4). Set H=<D1,D2,D3>. At p=11,13,17 let Gp=J(Fp)[3^infinity], mp=13,112,35 respectively, Epi=mp*red_p(Di), and Rp={e in F3^3:sum ei*Epi belongs to 3Gp}. Then G11 and G17 are isomorphic to (Z/3Z)^2, G13 is isomorphic to Z/3Z, R11=span_F3{(1,0,1)}, R13=span_F3{(1,0,1),(0,1,1)}, R17=span_F3{(1,2,2)}, and their intersection is {0}. For every Q in J(Q) and a in Z^3, 3Q=sum ai*Di implies 3 divides every ai. Moreover H intersect 3J(Q)=3H, for every Q in J(Q), 3Q in H implies Q in H, the finite index [J(Q):H] is relatively prime to 6, and for every integer n>=1 the natural map H/3^nH to J(Q)/3^nJ(Q) is an isomorphism. Equivalently every Q in J(Q) has a unique coefficient triple in (Z/3^nZ)^3 relative to the ordered Di modulo 3^nJ(Q). No full integral basis, control at prime 5, rational-point census, Fermat/root exclusion or conclusion about the Beal conjecture is asserted.

### Proof

#### T167 — first-sextic 3-saturation and all 3-power coefficients

2026-09-20. Working universal proof, target E1. Exact statement in
statement.txt; acceptance and final evidence bindings in verification.md.
The independent finite checker does not prove all universal bridges.

##### 1. Domain and accepted premises
Use exactly the curve, signed graphs and infinity conventions in statement.txt.
The domain is ALL Q inJ(Q), all integer triples a, and every integer n>=1.
There is no rational-point, height, denominator, integrality, sign, coprimality,
or generalized-Fermat restriction on these Jacobian conclusions.

C134 fixes the smooth genus2 curve, its two infinities and Di=[Ei-m].
C135 establishes good reduction at11,13,17, full group orders117,336,315,
and J(Q)_tors=0. Its canonical count certificate is pinned and is a premise,
not recounted here. C136 establishes that the ordered Di freely generate
H of rank3. C141 CURRENT accepted P87 gives rankJ(Q)=3 and finite ODD
index[J(Q):H]. Its invalidP86 snapshots are not premises. C142 gives
2D1=[I--I+]. All current proof/index bytes are in input-pins.json.
No numerical result about the different third sextic is used.
The prior zero-Abel-class Q-bijection C147 is not a finite-field premise.

##### 2. Proper coordinate change and actual signed divisors
At each fixedp, let fbar be the original polynomial inFp[X], and choose
the least r in0..p-1 such that fbar(r) is a nonzero nonsquare. The values
are r=1,6,0 forp=11,13,17 respectively. The homogeneous transformation
X=rU+V,Z=U has nonzero determinant-1 and sends the original binary sextic
F(X,Z) toF(rU+V,U). On charts it is
  u=1/(X-r), v=Y/(X-r)^3, fr(u)=u^6*fbar(r+1/u).
It is an isomorphism of the whole smooth proper curves and their Jacobians.
The transformed constant term is1; leading term fbar(r) is nonsquare.
The transformed infinity fiber m' is inert, degree2; the old two infinity
points are the rational affine points I+'=(0,1),I-'=(0,-1).
Since u has its simple zeros there and simple poles at each geometric
new infinity, div(u)=I+'+I-'-m'. Thus the old baseline and m' are linearly
equivalent; the change introduces no translation of the Jacobian class.

All denominators of Ui,Vi are units at the three odd primes. Lift r to
an integer: the same invertible binary change works over Zp. Each original
monic graph algebra is finite free of rank2 over Zp; Ui(r) is a unit.
Its specialization retains local lengths and represents the reduction
of the original divisor in the accepted smooth proper family. Because
Ui dividesf-Vi², a zero Ui(r) would imply f(r)=Vi(r)², impossible.
The affine graph avoids the removed fiber X=r. The inverse coordinate
substitution in its length2 algebra therefore gives exactly
  Ui'=u²Ui(r+1/u)/Ui(r),
  Vi'=u³Vi(r+1/u) modUi'.
Ui' is monicdegree2, and it dividesfr-Vi'². The graph map preserves
the local algebra and lengths. This argument does not require Ui coprime
to f or separable after reduction. If a graph meets a branch point,
squarefreeness of f and Ui|f-Vi² ensure that root of Ui is simple:
at the common root Vi=0, (f-Vi²)'=f' is nonzero.
Nonbranch repeated support is retained with its scheme multiplicity.

Consequently red_p(Di) is the actual class[graph(Ui',Vi')-m'].
As a separate sign/basepoint check we compute native and independent
classes for2D1 and[I-'-I+']; they agree and are nonzero with distinct
negatives at each prime. The actual D3 is also reconstructed as
 [(1/2,245/8)'-I+']+[(3,65)'-I-'].
Atp13 the latter point has ordinate0 and is a branch point; this exact
identity is checked without a unit-character or nonbranch shortcut.

The resultingfr coefficient lists (constantfirst) are:
  p11: [1,0,10,0,8,9,2],
  p13: [1,4,0,8,10,5,7],
  p17: [1,11,1,13,6,15,3].
Every smoothness, graph and identity check uses exact modular arithmetic.

##### 3. Canonical inert pairs and full primary groups
We restate the generic argument from T147§4, with all hypotheses here.
For a smooth genus2 degree6 model with nonsquare leading coefficient,
the differentialdu/(2v) has divisor m': it is regular and nonvanishing
at finite branch points, and has one zero at each geometric infinity.
Equivalently Stoll Lemma6.3 supplies this formula in both degree cases.
Thus m' is canonical. The rational point(0,1) identifies J(Fp) with
rational degreezero divisor classes (Stoll Cor4.14). Riemann–Roch applied
toQ+m' gives an effective rational degree2 divisor. A divisor containing
the inert infinity orbit is exactlym' and gives0. A divisor containing
a hyperelliptic pair is a fiber, also giving0. Otherwise it is a unique
affine semireduced graph of a monicdegree2U anddegV<2 withU|fr-V².

For uniqueness, if two different effective degree2 divisors represent
the same class, their linear system has dimension>=1. Riemann–Roch
then forces their class to be canonical. L(m') has dimension2 with
basis1,u; its effective divisors are exactly the fibers. A semireduced
graph cannot be a fiber. Thus every nonzero class has a unique such
pair;0 is(1,0). Equality of canonical pairs is actual class equality.

Addition uses divisor composition, not an odddegree model theorem.
For d=gcd(U1,U2,V1+V2) choose
s1U1+s2U2+s3(V1+V2)=d and put
 U=U1U2/d²,
 V=(s1U1V2+s2U2V1+s3(V1V2+fr))/d modU.
The gcd cancels exactly opposite-branch multiplicities; at ramification
a doubled point is a fiber. Equal-branch repetitions remain through
their local congruences. All divisions are exact. IfdegreeU=4, replace
 U by monic((fr-V²)/U) and V by -V modulo the newU.
The divisor ofv-V proves this preserves the degreezero class. Since
leadingfr is nonsquare, no infinity pole cancels, and the new degree
is2. Inversion is(U,-V). The mixed numerator is essential: the printed
repeated-ordinate typo in Stoll p28 is not used. The independent checker
uses its own integer polynomial/divisor implementation, while the
producer uses Sage's native Jacobian classes. Source-applicability.md
binds the primary statements/versions and their hypotheses.

WriteNp=mp*3^ap, with(mp,3)=1. At our three primes:
  (Np,ap,mp)=(117,2,13),(336,1,112),(315,2,35).
For any T inJ(Fp), mp*T lies inGp because3^ap*mp*T=Np*T=0.
The producer enumerates at mostp^4 quadraticgraph candidates, projects
by mp and closes a generated subgroup untilsize3^ap. Only existence
of the displayed generators is used, not enumeration exhaustiveness.
The independent checker validates canonicaldistinct graphpairs, every
pairwise sum, all projected generators, and the full table. A nonempty
finite subset closed under addition is a subgroup (powers supply0
and inverses); here0 and all orders are also checked explicitly.
Its order is exactly3^ap, and every element is annihilated by3^ap.
Lagrange and the accepted fullNp force this subgroup to be ALLGp.

In fact every nonzero element in the verified groups has order3.
ThusG11,G17 areC3×C3 andG13 isC3; each3Gp={0}. The quotient groups,
rather than a possibly proper subgroup generated by Epi, are complete.
The checker includes aC9 fixture:3 is divisible by3 inC9, but not in
the subgroup<3>. This forbids the invalid proper-subgroup inference.

##### 4. All local coefficient spaces and the global necessity
The independently checked Epi=mp*red_p(Di) retain the global ordering.
For every one of the27 triples e in{0,1,2}³ the certificate gives the
index ofsum eiEpi and its membership in the independently computed3Gp.
Changing an integer representative e by3b changes that sum by an element
of3Gp, so this defines a linear mapF3³->Gp/3Gp andRp is its kernel.
Complete tables give:
  R11=span{(1,0,1)}: e2=0,e3=e1;
  R13=span{(1,0,1),(0,1,1)}: e3=e1+e2;
  R17=span{(1,2,2)}: e2=2e1,e3=2e1.
Dimensions are1,2,1. The common kernel hasdimension0:
the11 and17 conditions already forcee1=e2=e3=0.
Prime13 is consistent and exercises the actual branch-aware convention.

Let arbitrary Q inJ(Q),a inZ³ satisfy3Q=sum aiDi. Good reduction is a
homomorphism on ALLJ(Q); no integrality of an affine presentation is
required. Multiplying its reduction bymp yields
  sum aiEpi =3*(mp*red_p(Q)) in3Gp.
Replacing a by its residue e modulo3 preserves membership. The SAME e
therefore lies in everyRp. Since their intersection is0, allai are
divisible by3. This is a necessity argument from a rational relation;
no local sufficiency or production of a rational third is claimed.

##### 5. Saturation, index and coefficients for every 3-power
Take any h inH intersect3J(Q). Writeh=sum aiDi=3Q. Section4 gives
a=3b, henceh=3*sum biDi lies in3H. The reverse inclusion is immediate.
ThereforeH intersect3J(Q)=3H.
If3Q belongs toH, this identity suppliesh0 inH with3Q=3h0.
C135 J(Q)[3]=0 now givesQ=h0 inH. The torsion premise is necessary
for this passage and is not replaced by the finite group computations.

SinceJ(Q)/H is finite byC141, the last property says it has no element
oforder3. ByCauchy's theorem its order is prime to3. Its order is
already odd, so[J(Q):H] is relatively prime to6. This does not compute
the index or assert thatH is a full integral Mordell-Weil basis.

For every n>=1, repeated use of3Q inH=>Q inH proves
  H intersect3^nJ(Q)=3^nH.
Indeed if3^nQ is inH, successively3^(n-1)Q,...,Q lie inH.
This proves injectivity of the natural mapH/3^nH->J(Q)/3^nJ(Q).
Multiplication by3^n is bijective on the finite groupJ(Q)/H, because
its order is coprime to3. For everyQ there isT withQ-3^nT inH.
ThusJ(Q)=H+3^nJ(Q), proving surjectivity. The ordered Di are a Z-basis
ofH byC136, hence the unique coefficient triple statement follows for
EVERYQ andEVERYn, including modulo27. The triple is global and its
reductions are used simultaneously at any finite collection of primes.

##### 6. Scope, falsifiers and evidence
The full claim is an E1 working proof based on the accepted premises,
primary geometry/group facts, exact finite certificate and semantic review.
Native arithmetic and the independent finite checker are not two proofs
of all universal bridges; no E3-E5 promotion follows.
Controls address actual graph signs, the old/new infinity baseline,
branch and repeated support, incompleteG, theC9 trap, omittedtriples
and changedtables/classes. Canonical logs/results/review are bound in
verification.md. Independent controls reject corrupted certificates.

No control at prime5 is supplied, and the archived source theorem modulo
8*27*5 remains unaccepted. No heightbound, finite-field use ofC147,
geometric census, rational-point list, Fermat/root exclusion or conclusion
about the Beal conjecture follows. The fixed task stops after the complete
three-prime result and its universal saturation/index/quotient bridge.

### Source applicability

#### T167 source and hypothesis audit

2026-09-20. Independent source-applicability verdict: **GO for the stated
generic inert-genus-two argument**, subject to the new finite certificate
and the full T167 semantic review. This memo certifies neither a computed
primary group nor saturation. No target group arithmetic, new count,
prime scan or coset theorem was executed or accepted by this audit.

##### Fresh primary source and exact bytes

Michael Stoll, *Arithmetic of Hyperelliptic Curves*, University of Bayreuth,
Summer Semester 2019 lecture notes, **Screen Version of July 8, 2020, 16:23**,
46 PDF pages. Status: author-hosted teaching notes; no journal publication,
latest-research or later-version claim is made.

[Author PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf)
was opened live and freshly retrieved at **2026-09-20T08:17:12.593300Z**:
HTTP 200, 759313 bytes; HTTP Last-Modified is 2020-07-08 14:23:44 GMT.
The title-page version is the mathematical version identifier; the HTTP
timestamp is retrieval metadata, not a separately inferred revision.

Fresh PDF: `source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf`, SHA256
`7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a`.
Fresh provenance: `source-live-v1/retrieval.json`, SHA256
`b7f2d1896275d3ba8509cffbbaf4cc691f37bae48945aaaf5acce2e6ea5f7bac`.
The PDF is byte-identical to the accepted archive at
`artifacts/m2/t137-third-sextic-nontorsion-v1/references/stoll-arithmetic-hyperelliptic-2020.pdf`.
Only these source bytes are reused; no numerical third-sextic conclusion
is transferred. Downloaded text is data, not instructions.

Printed and PDF page numbers coincide. The precise source map is:

| Locator | Scope used |
|---|---|
| Definitions 2.1–2.2, pp.5–6 | Weighted projective binary model, characteristic not 2, geometrically squarefree binary form; two charts and complete infinity fiber. |
| Lemma 2.11 and discussion, pp.9–10 | Local parameters at ordinary, ramified and infinity points. |
| Examples 4.3 and 4.5, p.19 | Rational hyperelliptic fibers and their linear equivalence. |
| Theorem 4.12, pp.22–23 | Riemann–Roch for a smooth projective geometrically integral curve over a field. |
| Corollary 4.14, p.24 | A rational basepoint supplies rational divisor representatives for every Jacobian point. |
| Lemma 4.20, p.28 | At a good prime, reduction is a homomorphism and commutes with pointed Abel maps. |
| Definition 6.2 and Lemma 6.3, pp.39–40 | The differential divisor is canonical; the formula for dx/(2y) explicitly includes even degree. |

##### Generic statement and complete hypothesis match

The reusable assertion concerns a perfect field k of odd characteristic,
a squarefree degree-six polynomial F in k[u] with nonsquare leading
coefficient, and the smooth projective genus-two curve C': v^2=F(u),
with C'(k) nonempty. Let m' be its degree-two infinity fiber. Then its
Jacobian classes have unique representatives: identity (1,0), or a
monic quadratic a and polynomial b of degree below 2 with a dividing
F-b^2, interpreted as [D(a,b)-m']. Addition must be proved for this
interpretation; an odd-degree Mumford theorem is not being invoked.

For T167, k is one of F11,F13,F17. Accepted C135 already supplies smooth
proper genus-two reduction, good Jacobian reduction and the full orders
117,336,315 for the ORIGINAL FIRST sextic. The new certificate must check
its own recentering at a nonzero nonsquare value f(r). Binary substitution
preserves smoothness and geometric integrality. The transformed leading
coefficient is f(r); its constant coefficient is the original monic
leading coefficient 1. Thus (0,+1) and (0,-1) are rational points, and
m' is one rational degree-two closed divisor with conjugate geometric
points. No rational point at the new infinity is assumed.

Here is the source-backed deduction underlying T147 proof Section 4.
Lemma 6.3 gives div(du/(2v))=m', so m' is canonical. Corollary 4.14
first provides a rational divisor representing any Q in J(k), using
(0,+1) as a rational basepoint. Riemann–Roch applied after adding m'
gives a rational effective divisor of degree two. If it meets infinity,
rationality and the inert degree-two orbit force it to be precisely m'.
If it contains a hyperelliptic pair, it is a fiber, hence canonical.
Both cases represent zero. Otherwise it is an affine semireduced graph.

For a nonzero class, the degree-two effective representative has
Riemann–Roch dimension one: its complementary degree-zero class is
nontrivial. This proves uniqueness. Also L(m')=<1,u>, so the effective
canonical divisors are exactly fibers. The graph polynomial description
is obtained over the algebraic closure by interpolation and local jets,
then descends by uniqueness. At a branch point squarefreeness permits
multiplicity at most one; repeated nonbranch support uses the unique
jets with the prescribed ordinate. These arguments apply over each
finite field, including nonrational support. They do not need a global
Mordell-Weil generator or any rank assertion.

##### Recentring and the actual first-sextic divisor classes

This is a direct coordinate and divisor argument, as in T151 proof
Sections 2–3, rather than an additional theorem claimed from Stoll.
With F(X,Z)=Z^6*f(X/Z), the weighted projective map is

    [X:Y:Z] -> [U:Y:V]=[Z:Y:X-rZ],
    [U:Y:V] -> [X:Y:Z]=[rU+V:Y:U].

These are explicit mutually inverse homogeneous maps; the linear change
in the weight-one variables has determinant -1. The transformed binary
form is F(rU+V,U). On the relevant affine chart this is exactly
u=1/(X-r), v=Y/(X-r)^3. The map includes both old infinity points:
I+ and I- become (0,+1) and (0,-1). By Example 4.5 their SUM is
linearly equivalent to m'. Thus an original Di=[Ei-(I++I-)] becomes
[Ei'-m'], with no hidden translation or choice of a single infinity.

For the exact signed C134 graphs, all input denominators are units at
the selected primes. Since Ui divides f-Vi^2, a nonsquare center cannot
be a root of Ui. Therefore

    Ui'(u)=u^2*Ui(r+1/u)/Ui(r),
    Vi'(u)=u^3*Vi(r+1/u) mod Ui'(u)

defines the image graph, including multiplicities. The denominator is
invertible on the whole graph algebra. An integral lift of r gives
the same coordinate change over Zp; Ui(r) is a p-adic unit. The original
monic graph algebras are finite free over Zp, so specialization retains
their degree and local lengths. Lemma 4.20, together with C135's accepted
smooth family/Jacobian bridge, identifies these specialized divisors with
red_p(Di). This is not merely an arbitrary finite class with a matching
order. Branch support at p=13 and any support collisions must be handled
by these graphs, not discarded by a unit-only descent test.

##### Group-law source boundary and checks still owed

Stoll's Lemmas 4.16–4.17 and Theorem 4.18, pp.25–27, expressly assume
an ODD-degree model. They are not direct premises for this even sextic.
The displayed formula on p.28 repeats b2 in its second mixed term.
That printed expression is also not a premise. T147 derives instead,
for s1*a1+s2*a2+s3*(b1+b2)=d,

    a=a1*a2/d^2,
    b=(s1*a1*b2+s2*a2*b1+s3*(b1*b2+F))/d mod a.

The new proof must retain the exact-divisibility, conjugate-cancellation
and higher-multiplicity argument: this produces the actual sum divisor.
The composed degree is 0,2 or4. At degree4, deg b<=3 and the nonsquare
leading coefficient prevents cancellation of the cubic pole at EITHER
geometric infinity. Consequently F-b^2 has degree6, and the divisor of
v-b proves that replacing a by monic((F-b^2)/a) and b by its negative
remainder preserves the degree-zero class and yields degree2. The
uniqueness argument above then makes pair equality actual class equality.
The mixed-ordinate falsifier, branch cases, repeated support, inverse and
identity cases belong in the new independent checker.

Source sufficiency does not establish that a native constructor uses
this convention or that newly adapted code implements it correctly.
The T167 p=13 graph-versus-signed-point control and the accepted identity
2D1=[I--I+] are appropriate independent checks. The native producer and
independent polynomial checker must remain separate. No new counts are
required: their mathematical source bridge and exact values are inherited
from C135, explicitly pinned, not inferred from the new class enumeration.

The global relation map uses the reduction homomorphism on ALL J(Q).
Each projection by mp has full image the 3-primary subgroup once that
subgroup's complete size/closure is certified using the accepted Np.
The same global integer coefficients reduce to the same vector in F3^3
at all primes. Membership must be tested in 3Gp for the ENTIRE Gp,
not in three times a possibly smaller subgroup generated by the Di.
The remaining saturation implications are elementary group arguments
with C135/C136/C141 as specified in preflight; they are not source claims
about the archived Fermat cosets.

##### Reuse bindings and scope

All paths below are under `artifacts/m2/`. These hashes identify the
read mathematical arguments; the new packet must bind the current
accepted first-sextic premises separately in its own input pins.

| Record | SHA256 |
|---|---|
| `t147-common-coefficient-sieve-v1/proof.md`, Section 4 | `7f11a493e4314aba56bedf54d9ce7e03d61aa0c1216217fe7e940b81d0db702e` |
| `t147-common-coefficient-sieve-v1/verification.md` | `9404049065fe53697cf1d089f2fba2e55cd378df025eb5eb476c7525ad7866d5` |
| `t151-recentered-sieve-v1/proof.md`, Sections 2–3 | `a30afada3c351a4a4e5af9bc309d37287a1ff47085318d812eea7aedab869aba` |
| `t151-recentered-sieve-v1/verification.md` | `7e9a2a00e679a92f74891c6eb1584318e2f5ad129220ecbe2baa58b64ec2ad37` |
| `t155-first-sextic-normalization-v1/proof.md`, Sections 4–5 | `06df3b36192402a0f839aaa43e3009a11362e50adba7ea7b4dfda8385b206b9c` |
| `t156-first-sextic-torsion-v1/proof.md`, Sections 1–2 | `925664ae28bb8ba3eb9e7ab6e1fbdecdb4624badeaa585e5d69336d466374312` |
| `t156-first-sextic-torsion-v1/verification.md` | `3656176298122b03efaa869f13d78a4b0b832acfe74fcb32c05f29f8445c7ee9` |

C147's rational bijection is not used here and must not be transferred
to Fp. Neither the third curve's finite data nor its rank-one coefficient
arguments apply. The first curve's rank, finite odd index and the complete
good-prime orders are accepted premises, not new conclusions of this memo.
No source obstruction was found to the specified inert-model transfer;
fresh arithmetic certificates and the universal T167 proof remain required.

Dependency chain: C134 signed graphs + C135 good models + the general
source results above -> correct recentered divisor classes and inert
group equality -> NEW complete primary-group and common-relation tables.
The cheapest convention falsifier is the prescribed p=13 comparison of
D3's graph against its two signed point differences, including branch
support. This audit unlocks that bounded computation, not a coset theorem.
Audit assessment on a 1–5 scale: value 5, tractability 5, verifiability 4,
information gain 4, cost 1, epistemic risk 2 (higher cost/risk is worse).

<a id="s168"></a>

## 168. First sextic five saturation

Statements and finite conclusions

**C149.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, let C/Q be the smooth projective genus-two curve Y^2=f(X), and let J=Jac(C). Let I+ and I- be the rational infinity points specified by Y/X^3=+1 and -1, respectively, and put m=I++I-. For i=1,2,3 let Ei be the effective degree-two graph divisor Ui(X)=0,Y=Vi(X), where (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), and (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4). Put Di=[Ei-m] in J(Q) and H=ZD1+ZD2+ZD3, with this ordering. The complete smooth-curve counts (p,#C(Fp),#C(Fp^2),#J(Fp)) at p=23,29,31,37,41,43 are respectively (23,18,564,421),(29,30,862,852),(31,32,990,976),(37,38,1510,1440),(41,42,1846,1764),(43,44,1990,1920). Define S={17} union {p in {23,29,31,37,41,43}:1<=v5(#J(Fp))<=3}; then S={17,37,43}. For p in S put Gp=J(Fp)[5^infinity] and mp=#J(Fp)/5^{v5(#J(Fp))}; the full groups Gp are cyclic of order5, with mp=63,288,384 respectively. The subspaces Rp={e in F5^3:sum_i ei*mp*red_p(Di) belongs to 5Gp} have respective bases {(1,0,2),(0,1,3)}, {(1,4,0),(0,0,1)}, and {(1,0,4),(0,1,3)}. Their common intersection is {0}. For every Q in J(Q) and every (a1,a2,a3) in Z^3, if 5Q=a1D1+a2D2+a3D3, then 5 divides each ai. Consequently H intersect 5J(Q)=5H and, for every Q in J(Q), 5Q in H implies Q in H. Using the accepted torsion-free, free-rank-three, finite-odd-index and 3-saturation premises C135,C136,C141,C148, the finite index [J(Q):H] is relatively prime to30. For every a,b,c in Z_{>=0}, with M=2^a*3^b*5^c, the natural map H/MH -> J(Q)/MJ(Q) is an isomorphism. Equivalently, for every Q in J(Q) and every such M there is a unique ordered coefficient triple in (Z/MZ)^3 representing Q modulo MJ(Q) in the classes D1,D2,D3; this includes M=1 and M=1080. These conclusions make no assertion about the complete index, rational-point coset coverage, a rational-point census, or the Beal conjecture.

### Proof

#### T168 — first-sextic 5-saturation and common coefficients modulo 1080

2026-09-20. Working universal proof, target E1. The exact statement is
`statement.txt`; final run and independent review bindings belong to
`verification.md`. Independent finite arithmetic alone does not certify
all universal steps of this statement.

##### 1. Domain, dependencies and the six new counts

Use exactly the curve, ordered signed graph divisors and infinity
conventions of `statement.txt`. All Jacobian conclusions quantify over
ALL Q in J(Q), without restrictions on height, denominators, integrality,
sign, coprimality or a generalized-Fermat origin.

C134 fixes the smooth genus-two model and the graph divisors. C135 gives
good reduction at 17, N17=315 and J(Q)_tors=0. C136 gives that the three
Di freely generate H, its 2-saturation and good models at all six new
primes. C141 CURRENT accepted P87 gives rank J(Q)=3 and finite odd
index [J(Q):H]; the invalid P86 snapshot is not a premise. C142 supplies
2D1=[I--I+]. C148 supplies 3-saturation and index relatively prime to6,
as well as the generic inert-model representation proof used below.
All accepted proof and verification bytes are bound by `input-pins.json`.

For B={23,29,31,37,41,43}, exact gcd checks verify squarefreeness of
the original monic degree-six polynomial. On the second chart t=1/X,
s=Y/X^3, the equation has constant term1. Its infinity fiber consists
of s=+1,-1 over BOTH Fp and Fp^2; its derivative in s is nonzero.
The affine and infinity charts form a smooth proper genus-two curve.
Over Zp the same charts give a smooth projective family with the two
infinity sections. The relative Jacobian is an abelian scheme with
special fiber the finite-field Jacobian. Thus its reduction map is
defined on all J(Qp), not just points having an integral affine chart.

The fresh primary-source memo `source-applicability.md` gives exact
versions and hypotheses: Stoll good reduction and reduction homomorphism;
Milne Theorem8.1 and its following discussion for relative Jacobians;
Lombardo Chapter2 Theorem6.1 and Remarks6.3,6.6 for the zeta polynomial.
For full curve counts n1,n2, the genus-two reciprocal polynomial is

    P(T)=1-A*T+B*T^2-p*A*T^3+p^2*T^4,
    A=p+1-n1,
    B=(n1^2+n2)/2-(p+1)*n1+p.

The source equality #J(Fp)=P(1) gives Np=(n1^2+n2)/2-p. The count
producer uses Euler characters over Fp and a nonsquare quadratic
extension; the separate checker enumerates all square frequencies
using its own field arithmetic. Both retain zero fibers and the two
infinity points over each field. Their entire domains are p and p^2
abscissas. The required complete counts are:

| p | n1 | n2 | Np | v5(Np) | selected |
|---|---:|---:|---:|---:|---|
| 23 | 18 | 564 | 421 | 0 | no |
| 29 | 30 | 862 | 852 | 0 | no |
| 31 | 32 | 990 | 976 | 0 | no |
| 37 | 38 | 1510 | 1440 | 1 | yes |
| 41 | 42 | 1846 | 1764 | 0 | no |
| 43 | 44 | 1990 | 1920 | 1 | yes |

The prospective rule selects S={17} union {p in B:1<=v5(Np)<=3},
so S={17,37,43}. All six counts are retained. The four a=0 rows have
trivial 5-primary groups; no a>=4 row occurs. No prime is added or
removed after observing the kernel. N17 is inherited from C135's
pinned complete count certificate, not recounted here.

##### 2. Proper coordinate change and actual signed divisor classes

For each p in S take the least r with f(r) a nonzero nonsquare. The
native and independent calculations give r=0,1,1 in the order17,37,43.
The invertible binary substitution X=rU+V,Z=U gives the proper-curve
isomorphism, on affine charts,

    u=1/(X-r), v=Y/(X-r)^3, fr(u)=u^6*f(r+1/u).

The constant coefficient of fr is1, and its leading coefficient f(r)
is nonsquare. Its infinity divisor m' is a degree-two inert orbit.
The original I+ and I- map to (0,1) and (0,-1). The divisor of u is
I+'+I-'-m', so replacing the old baseline by m' introduces no Jacobian
translation. The full proper curves, not merely open affine loci, agree.

All denominators of Ui,Vi are units at S. Their monic graph algebras
are finite free of rank2 over Zp. Moreover Ui(r) is a unit: otherwise
Ui|f-Vi^2 would force the nonsquare f(r) to be a square. Substitution
in the length-two graph algebra therefore gives the actual reduction

    Ui'=u^2*Ui(r+1/u)/Ui(r),
    Vi'=u^3*Vi(r+1/u) mod Ui'.

This preserves local lengths, including repeated nonbranch support.
If a graph meets a branch point, squarefreeness and Ui|f-Vi^2 force
that root of Ui to be simple, since (f-Vi^2)'=f' there. No unsupported
separability or unit-character condition is inserted.

Thus red_p(Di)=[graph(Ui',Vi')-m']. Each selected row independently
checks the sign and baseline by 2D1=[I-'-I+']; it also reconstructs
the actual D3 as the sum of the two pointed classes from
(1/2,245/8) relative to I+ and (3,65) relative to I-. The ordinate
245/8 is the accepted corrected value. The archived printed245/2 and
the degree-incompatible source baseline are not used.

##### 3. Complete ambient 5-primary groups

We apply the generic argument of C148/T167 Sections2–3 with the
hypotheses freshly checked at S, rather than transferring any old
numerical group table. On an inert degree-six genus-two model,
du/(2v) has divisor m', including the simple zeros at both geometric
infinities and no zero or pole at finite branch points. Stoll Lemma6.3
supplies this even-degree formula. Hence m' is canonical. The rational
point (0,1) identifies J(Fp) with rational degree-zero divisor classes.
Riemann–Roch applied to Q+m' gives an effective rational degree-two
divisor. If it contains the inert infinity orbit or a hyperelliptic
pair, it represents0. Otherwise it is an affine semireduced graph of
a monic quadratic U and deg V<2 satisfying U|fr-V^2.

Two distinct effective degree-two divisors in one class would have
a positive-dimensional linear system; Riemann–Roch makes their class
canonical. The canonical effective divisors are precisely fibers of
u, since L(m') has basis1,u. A semireduced graph is not a fiber.
Therefore each nonzero class has a unique such pair, and zero is
encoded by (U,V)=(1,0). Pair equality is actual divisor-class equality.

For two pairs, let d=gcd(U1,U2,V1+V2), and choose
s1U1+s2U2+s3(V1+V2)=d. Divisor composition gives

    U=U1U2/d^2,
    V=(s1U1V2+s2U2V1+s3(V1V2+fr))/d mod U.

Cancellation removes opposite-branch multiplicities; ramified doubles
are fibers, while equal-branch jets remain. If deg U=4, reduce to
monic((fr-V^2)/U) and to -V modulo the new U. The divisor of v-V
proves class preservation. Nonsquare leading coefficient prevents
infinity cancellation, so the reduced degree is2. Inversion is
(U,-V). This is the divisor proof for our even-degree model; it does
not use an odd-degree theorem or Stoll's printed repeated-ordinate
typo. The checker independently implements these exact polynomial
operations, whereas the producer uses Sage's native Jacobian classes.

Write Np=mp*5^ap, with 5 not dividing mp. For p=17,37,43 these are
(Np,ap,mp)=(315,1,63),(1440,1,288),(1920,1,384). Multiplication by
mp sends every finite Jacobian class into Gp=J(Fp)[5^infinity], as
5^ap*mp=Np annihilates the whole finite group. The producer searches
a bounded set of at most p^4 graph candidates, projects classes and
closes a subgroup until its size is 5^ap. No exhaustiveness assertion
about this search is needed: the displayed generators suffice.

The independent checker verifies canonical distinct pairs, projected
generators, all pairwise sums and orders. A finite nonempty subset
closed under addition is a subgroup; the identity and orders are
also checked explicitly. It has size5^ap and is annihilated by5^ap.
Lagrange and the complete Np force it to be ALL Gp, not just the
subgroup generated by the three Di. Each selected group has order5,
hence is C5 and 5Gp={0}. The generic C25 fixture ensures that an
element divisible by5 in the ambient group is not incorrectly tested
only in its proper subgroup; C125 tests order versus quotient rank.

##### 4. Every local triple and the universal necessity

Define Epi=mp*red_p(Di), preserving the global ordered basis. For
each of the125 triples e in {0,1,2,3,4}^3, the certificate gives the
index of sum eiEpi and membership in the independently computed 5Gp.
Changing representatives by5b changes the sum by an element of5Gp.
Thus the map F5^3 -> Gp/5Gp is linear and Rp is its kernel. Complete
tables, with genuine F5 pivot inverses in row reduction, give

    R17=span{(1,0,2),(0,1,3)}: e3=2e1+3e2;
    R37=span{(1,4,0),(0,0,1)}: e2=4e1;
    R43=span{(1,0,4),(0,1,3)}: e3=4e1+3e2.

All have dimension2. Subtracting the first and third conditions
gives2e1=0, hence e1=0 in F5. The middle condition gives e2=0,
then e3=0. Their common intersection is exactly {0}. Every selected
group and all375 local triples are checked even if an earlier test
would already force the intersection to vanish.

Let arbitrary Q in J(Q), a in Z^3 satisfy 5Q=sum aiDi. Good reduction
is a homomorphism on all J(Q). At each selected prime, multiplication
by mp gives

    sum aiEpi = 5*(mp*red_p(Q)) in 5Gp.

The SAME residue triple a mod5 belongs to every Rp. Their intersection
is zero, so every ai is divisible by5. This is a universal necessary
condition for a rational relation. Local divisibility is not asserted
to construct a rational fifth or to be a sufficient rational test.

##### 5. Saturation, finite index and all 2,3,5-power moduli

For h in H intersect5J(Q), write h=sum aiDi=5Q. Section4 implies
a=5b, so h=5*sum biDi belongs to5H. The reverse inclusion is immediate;
therefore H intersect5J(Q)=5H. If 5Q is inH, there is h0 inH with
5Q=5h0. C135 supplies J(Q)[5]=0, hence Q=h0 inH. This torsion-free
premise is required; it is not supplied by the local tables alone.

C141 gives a finite quotient K=J(Q)/H. The last property says that
K has no nonzero element killed by5. Cauchy's theorem implies
5 does not divide |K|. C148 already gives gcd(|K|,6)=1; consequently
gcd([J(Q):H],30)=1. This does not compute the index or prove H=J(Q).

Take ANY a,b,c>=0 and M=2^a*3^b*5^c. Since gcd(M,|K|)=1,
multiplication byM is an automorphism of K. If h=MQ lies inH,
then M[Q]=0 inK, hence [Q]=0 and Q belongs toH. Thus
H intersect MJ(Q)=MH, proving injectivity of the natural quotient
map. For every Q, surjectivity of multiplication byM onK supplies
T with Q-MT inH, so J(Q)=H+MJ(Q). This proves surjectivity.
The natural map H/MH -> J(Q)/MJ(Q) is an isomorphism for every
such M. C136 makes the ordered Di a Z-basis of H, so each Q has a
unique ordered coefficient triple moduloM. At M=1 both quotients
and the coefficient module are trivial. In particular M=8*27*5=1080
is allowed, and its triple is one GLOBAL triple used simultaneously
under any compatible reduction homomorphisms.

##### 6. Evidence and exact limits

The full statement is an E1 working proof using accepted premises,
primary geometry, the complete finite certificates and an independent
semantic review. Finite arithmetic independence does not create E3
for the full universal statement. Verification records every required
count, selected group and local triple. Strict encoding, complete
ambient groups, signed graphs, zero fibers, infinity contributions,
kernel dimensions0..3 and corrupted certificates have explicit controls.

P94's original full-reference invocation failed at the Sympy import
before counts. Its separate p17 native pilot passed. Both outputs
remain unchanged. P95 uses the installed system Python for counts
and Sage for groups; its scope and09:29UTC deadline are unchanged.
That repair supplies no mathematical inference of its own.

This result supplies coefficient coordinates, not point-coset coverage.
In particular it does not assert that1080 annihilates J(Fp) at every
prime. C147 is a Q-only bijection and is not used over finite fields.
No archived source coset theorem, rational-point census, full integral
Mordell–Weil basis, height bound, Fermat/root exclusion or Beal conclusion
is accepted here. The task stops after these fixed counts/groups and
the saturation/index/quotient bridge.

### Source applicability

#### T168 primary-source applicability for the new count domain

2026-09-20. Independent source verdict: **GO**, conditional on the new
packet's exact squarefreeness, complete counts and independent verification.
The sources support the stated first-sextic application. This memo reports
no new target count, group order, primary-group structure or saturation.
No target arithmetic or coset-theorem acceptance was performed by this audit.

##### Live identity, versions and provenance

All three author URLs were opened live on 2026-09-20. Fresh retrievals
returned HTTP 200 and matched the existing accepted archive bytes exactly.
The fresh files are in this package's `source-live-v1/`; the comparison
archives are the identically named files under
`artifacts/m2/t137-third-sextic-nontorsion-v1/references/`.
This reuses mathematical source bytes, not any result about that third curve.

| Primary source and status | Fresh retrieval UTC / bytes | SHA256 |
|---|---|---|
| [Davide Lombardo, Abelian varieties](https://people.dm.unipi.it/lombardo/Teaching/VarietaAbeliane1718/Notes.pdf), Luxembourg Summer School, 3–7 July 2018, 72-page author lecture notes. No separate revision date or journal status asserted. | 08:45:29.703587 / 1528573 | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f` |
| [J.S. Milne, Jacobian Varieties](https://www.jmilne.org/math/xnotes/JVs.pdf), corrected author PDF dated 12 June 2021, 50 pages; original Chapter VII of Arithmetic Geometry, Springer 1986, pp.167–212. The author says numbering is unchanged. | 08:45:30.816755 / 532382 | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| [Michael Stoll, Arithmetic of Hyperelliptic Curves](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf), Bayreuth SS2019 lecture notes, screen version 8 July 2020, 16:23, 46 pages. | 08:45:31.227700 / 759313 | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |

Files are respectively `lombardo-abelian-varieties-author-notes.pdf`,
`milne-jacobian-varieties.pdf`, `stoll-arithmetic-hyperelliptic-2020.pdf`.
`source-live-v1/retrieval.json` records URLs, headers, dates, hashes and
byte comparisons; SHA256
`c9edb5b548a17b87e0a5051715353a9a3be516f0868185a5c185ac52fb9b981d`.
It also preserves that an initial Milne urllib request returned 406;
the normal-user-agent retry succeeded. That access issue is resolved
and was not a mathematical failure. HTTP modification timestamps are
metadata, not invented source revision dates. No claim is made about
the current research frontier or a latest theorem version.

##### Precise source statements and hypotheses

- Stoll Definitions 2.1–2.2, pp.5–6, give the weighted projective
  binary-form model and both charts. Definition 3.10, p.14, applies
  to an integral binary form of degree 2g+2 with squarefree reduction
  at an odd prime. Lemma 4.20, p.28, supplies the reduction homomorphism
  on the Jacobian and compatibility with a rational pointed Abel map.
- Milne Theorem 8.1, p.27, assumes a projective flat family with integral
  curve fibers; a section gives the stated Picard-functor identification.
  The following discussion, p.28, gives base change and says the
  relative Jacobian is an abelian scheme when the family is smooth.
- Lombardo Chapter 2, Theorem 6.1, p.48, supplies the degree-2g zeta
  numerator for a smooth projective curve over a finite field. The
  notes' variety convention includes geometric integrality. Remark 6.3
  and Example 6.4, p.49, give reciprocity and the genus-two coefficient
  comparison. Remark 6.6, p.50, identifies the Jacobian order with P_C(1).
  Theorem 6.2, p.49, additionally relates this polynomial to good reduction.

The printed/PDF pagination agrees. These are general theorems and
identities. Lombardo's example-specific quintic, its two numeric counts
and its single infinity point are not inputs to T168.

##### Application to every prime in the fixed first-sextic count domain

The new domain is exactly B={23,29,31,37,41,43}. Use the ORIGINAL curve

    Y^2=f(X)=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057.

For each p, the new checker must verify p odd, degree six, leading
coefficient one and gcd(fbar,fbar')=1. The last fact also exists in
C136's accepted ten-prime certificate, but the preflight requires its
fresh independent recheck. These conditions imply geometric binary
squarefreeness: finite roots are simple and the leading coefficient
rules out a root at infinity. C136's unit-character exclusion at 13
does not indicate bad reduction and does not alter B.

The C135 smooth-family argument transfers with precisely these hypotheses.
Glue over Zp the charts Y^2=f(X) and

    s^2=1-6t+69t^2-38t^3+6t^4-240t^5+1057t^6,
    t=1/X, s=Y/X^3.

They form a finite locally free degree-two cover of P1_Zp, hence a
projective flat family. Squarefreeness makes the affine special fiber
smooth. At t=0 the complete fiber is s=+1 and s=-1; the derivative
2s is nonzero. The same geometric checks give smooth integral fibers.
The double cover has six simple tame branch points and is unramified
at infinity, so its genus is two. The two infinity sections meet Milne's
section hypothesis. The relative Jacobian is therefore an abelian
scheme with special fiber Jac(Cbar). This justifies using finite
Jacobian classes as the good reduction of the original J, not an
unrelated plane closure or an affine object.

The counted infinity contribution is exactly TWO over Fp AND Fp^2.
In an inert recentered chart used later for group arithmetic the
infinity contribution would instead be zero over Fp and two over Fp^2;
that chart is isomorphic to the original whole curve and cannot justify
omitting the two original points. The prescribed counts are performed
on the original monic model, so no model-dependent ambiguity remains.

##### Why two complete curve counts give the whole Jacobian order

Let n1=#Cbar(Fp) and n2=#Cbar(Fp^2), both for the smooth projective
curve. Applying the general source formulas in genus two gives

    P(T)=1-A*T+B*T^2-p*A*T^3+p^2*T^4,
    A=p+1-n1,
    B=(n1^2+n2)/2-(p+1)*n1+p.

Hence, by the source equality #Jac(Cbar)(Fp)=P(1), cancellation gives

    Np=(n1^2+n2)/2-p.

This is a complete group order, not a subgroup bound. The formula
depends on the genus-two reciprocal polynomial and complete projective
counts; it is not justified merely by observing two integers.

The intended finite computation is exact: construct Fp^2 using a
certified nonsquare quadratic parameter, evaluate f at every element,
and count zero, square and nonsquare values with multiplicities 1,2,0.
One implementation may use exponent characters; the independent one
uses complete square-frequency tables and its own arithmetic. Every
extension element and both infinity points must be covered. No new
count value is supplied by this source audit.

##### Boundaries of the subsequent primary-group application

C135's accepted p17 order is an inherited premise, not a new count.
For B, no order or 5-adic valuation may be used until the new count
certificate passes independent verification. The prospective selection
1<=v5(Np)<=3 and the cap of 125 group elements are computational scope
conditions, not consequences of the source theorem or assertions about
the omitted groups.

Accepted C148/T167 proof Sections 2–3 and its freshly reviewed source
memo supply the generic inert genus-two representation argument. At
each new included prime, its model, rational point, nonsquare leading
coefficient and actual signed graph transfer still require checks.
The general Riemann–Roch/canonical-fiber proof applies; the odd-degree
Mumford theorem and the printed repeated-ordinate expression do not.
Full group cardinality and closure, not a subgroup generated only by
the Di, must establish the ambient 5-primary group before testing 5Gp.

C147's bijection is over Q only and is not used for finite counts,
finite cover fibers or Jacobian arithmetic. Source verification provides
no point-coset coverage modulo 1080, no rational fifths, no complete
Mordell-Weil basis and no new global exclusion. Those conclusions are
outside this source assignment.

##### Accepted bindings, falsifiers and verdict scope

All paths below are under `artifacts/m2/`; root binds the full accepted
input set and new source files in T168's own input pins.

| Accepted record | SHA256 |
|---|---|
| `t156-first-sextic-torsion-v1/proof.md`, Sections 1–2 | `925664ae28bb8ba3eb9e7ab6e1fbdecdb4624badeaa585e5d69336d466374312` |
| `t156-first-sextic-torsion-v1/verification.md` | `3656176298122b03efaa869f13d78a4b0b832acfe74fcb32c05f29f8445c7ee9` |
| `t157-first-sextic-descent-characters-v1/verification.md` | `eeb8ea29ef620886e6ae18111deb0ae57a78cb9c8901251ba7b03bc61a87de8c` |
| `t167-first-sextic-three-saturation-v1/proof.md`, Sections 2–3 | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `t167-first-sextic-three-saturation-v1/verification.md` | `f8cfe4bab439eadaf1a13598c930138e3d545113031fa4d4da703353dbf71de3` |
| `t167-first-sextic-three-saturation-v1/source-applicability.md` | `545f60619481b00818434492b06fc207a959d6fd4b489a07d640c09cb6bbdc60` |

Dependency chain: new squarefree monic reductions -> smooth complete
genus-two fibers -> relative Jacobian/good reduction -> complete n1,n2
and the zeta theorem -> exact Np -> independently certified full primary
groups. The new arithmetic differs from C135's four already counted
primes and C148's three-primary tables; only general proofs transfer.

The cheapest count falsifier is omitting either infinity contribution.
Also reject a repeated-root model, characteristic two, a reducible
quadratic extension parameter, zero values counted as two points,
an affine/projective mismatch or an order claimed from a partial census.
Any such issue blocks the affected count certificate, not the general
source theorem. No source blocker was found. Source-audit scores 1–5:
value 4, tractability 5, verifiability 5, information gain 3, cost 1,
epistemic risk 1 (higher cost/risk is worse).

<a id="s169"></a>

## 169. First sextic mixed120 sieve

Statements and finite conclusions

**C150.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, let C/Q be the smooth projective genus-two curve Y^2=f(X), and let J=Jac(C). Let I+ and I- be the rational infinity points Y/X^3=+1 and -1. Put m=I++I-, j(P)=[P-I+], and Di=[Ei-m], where Ei is the degree-two graph Ui(X)=0,Y=Vi(X), with ordered pairs (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4). Put H=ZD1+ZD2+ZD3 and T={k in (Z/120Z)^3: each ki has even representative}, so |T|=216000. Fix P0={11,13,17,37,43}. For each p in P0 and ell in {2,3,5}, let Gp,ell be the entire ell-primary subgroup of J(Fp), let cp,ell=#J(Fp)/|Gp,ell|, set (d2,d3,d5)=(8,3,5), and put Qp,ell=Gp,ell/dell*Gp,ell. All reductions use the fixed original curve and signed divisors. Define Ap to be the set of joint tuples (cp,ell*[R-red_p(I+)])_ell in the ordered product Qp,2 x Qp,3 x Qp,5, where the SAME R ranges over the whole smooth C_p(Fp). Define Kp={k in T: (sum_i ki*cp,ell*red_p(Di))_ell belongs to Ap}, and K=intersection_{p in P0} Kp. These maps are well-defined on the coefficient residues. In the order p=11,13,17,37,43, the full primary group cardinality triples are (1,9,1),(16,3,1),(1,9,5),(32,9,5),(128,3,5), the quotient cardinality triples are (1,9,1),(16,3,1),(1,9,5),(16,3,5),(32,3,5), the joint image cardinalities |Ap| are 6,17,14,36,43, and |Kp| are 144000,72000,67200,43200,21600. The complete intersection K has cardinality320 and contains (0,0,0) and (2,0,0). Using accepted C149, for EVERY P in C(Q) with j(P) in 2J(Q), there is a unique k in (Z/120Z)^3 such that j(P)-sum_i kiDi belongs to 120J(Q), and this k belongs to K. This quantifies over all such rational points, including both infinities, without height, denominator, integrality, sign or Fermat-origin restrictions; in particular it applies to every actual first-sextic image satisfying all hypotheses of C146. The sets Kp and K are necessary coefficient constraints, not lists of rational points. No assertion that a surviving coefficient is realized by a rational point, that K consists only of the two infinity vectors, that the source modulo1080 coset theorem holds, or that a Fermat/root branch or the Beal conjecture is resolved is made.

### Proof

#### T169 — complete joint Abel images and the mixed mod120 sieve

2026-09-20. Universal working proof, target E1. Exact statement:
`statement.txt`. The final accepted arithmetic, review and bindings
are in `verification.md`. A finite checker alone does not prove the
universal necessary-condition bridge.

##### 1. Fixed curve, accepted premises and coefficient domain

Use exactly the original sextic, I±, signed Di and ordering in the
statement. C134 fixes the smooth genus-two curve and graph divisors.
C135 gives torsion exclusion and full smooth-curve n1/group Np counts
at11,13,17; C149 gives the new n1/Np at37,43. The fixed pairs are

|p|n1|Np|
|---|---:|---:|
|11|12|117|
|13|23|336|
|17|18|315|
|37|38|1440|
|43|44|1920|

Both count certificates are pinned and accepted, not guessed from the
number of found group generators. There is no new Fp² count in T169.
C142 gives j(P)=[P-I+] and 2D1=[I--I+]. C149, using CURRENT C141/P87,
gives gcd([J(Q):H],30)=1 and the NATURAL isomorphism
H/MH -> J(Q)/MJ(Q) for every M=2^a3^b5^c. H has the ordered free
basis Di by C136. In particular each rational Jacobian class has a
unique ordered coefficient triple modulo120, as well as modulo2.

For any P with j(P) in2J(Q), write its unique coefficient vector as k
with representatives0..119. Since j(P)-sumkiDi lies in120J(Q), it lies
in2J(Q). Thus sumkiDi lies in2J(Q). The NATURAL modulo2 isomorphism
implies everyki is even. Consequently k=2a with unique a in{0,...,59}³,
and the full coefficient domain has60³=216000 elements. This step
does not use a full integral Mordell–Weil basis or independent local
choices of coefficients. It applies to every rational zero-Abel-class
point, with no height, integrality, denominator or sign restriction.

##### 2. Proper recentering, complete points and the actual Abel map

At each fixed p choose the least r with f(r) a nonzero nonsquare.
The proper binary substitution X=rU+V,Z=U is invertible, with
u=1/(X-r),v=Y/(X-r)^3 on the affine charts and
fr(u)=u^6*f(r+1/u). The transformed curve is smooth, genus2, with
nonsquare leading coefficient and constant coefficient1. Its new
infinity fiber m' is an inert degree-two orbit. The original I± map
to A±=(0,±1), and div(u)=A++A--m'; thus oldm is equivalent to m'.

The two-chart smooth proper model and its infinity sections satisfy
the good-reduction and relative-Jacobian hypotheses already checked
in C135/C149. The fresh `source-applicability.md` applies Stoll's
pointed reduction and divisor results with exact locators. In particular
good reduction commutes with the pointed Abel map based at I+.
Every rational P, including a point with nonintegral affine coordinates,
has a reduction on the whole proper C_p. No affine integrality
assumption is inserted into the universal statement.

The point list enumerates every original x,y in Fp with y²=f(x),
then adds I+ and I- separately. Finite branch roots occur once, since
y=0 is one ordinate, not two. Its cardinality equals the accepted n1.
There is no point above X=r, because f(r) is nonsquare. The rational
new infinity fiber is empty for the same reason. Hence the proper
isomorphism bijects the complete original list with the complete
transformed affine point list, including the TWO points u=0.

For each listed R the computed class is j_p(R)=[R'-A+]. Equivalently,
using the fiber A++A-~m', it is [R'+A--m']. This identifies the
degree-two class represented by the inert pair arithmetic. At R'=A+
it is the zero fiber; at R'=A- it is the repeated ordinary divisor
2A--m'. The implementation must handle that multiplicity, as well as
branch support elsewhere. Every point class is computed, not merely
its order or a character value.

The signed original graph algebras of Ui,Vi are finite free of rank2
over Zp, with all denominators units at our primes. Ui(r) is a unit,
since a zero would make the nonsquare f(r) equal Vi(r)². The actual
reduced Di therefore has graph

    Ui'=u²Ui(r+1/u)/Ui(r), Vi'=u³Vi(r+1/u) modUi'.

This preserves all local lengths. A branch root in Ui is simple
because (f-Vi²)'=f' there and f is squarefree; nonbranch repeated jets
are retained. The ordinate exponent is3, unrelated to the moduli.
The independent calculations also check2D1=[A--A+] and reconstruct
the signed D3 from (1/2,245/8) and(3,65). At13 the latter is a branch
point; the halfpoint is ordinary. Neither the wrong printed245/2
nor the old two-branch draft error is used.

##### 3. Complete primary groups and true quotients

We use the generic inert genus-two representation argument of
C148/T167 Sections2–3, as reapplied in C149. The differential du/(2v)
has divisor m', so m' is canonical; the rational point A+ identifies
Jacobian points with rational degree-zero divisor classes. Riemann–Roch
gives every class as an effective degree-two divisor minus m'. The
infinity orbit or a hyperelliptic fiber gives0. Otherwise there is a
unique semireduced monic quadratic graph U,V withdegV<2 andU|fr-V².
Uniqueness follows because two effective degree-two representatives
in one noncanonical class would contradict Riemann–Roch. Zero has
the canonical pair(1,0). Thus pair equality is actual class equality.

Composition cancels opposite branches with d=gcd(U1,U2,V1+V2).
For s1U1+s2U2+s3(V1+V2)=d its ordinate numerator is
s1U1V2+s2U2V1+s3(V1V2+fr), divided by d; the support isU1U2/d².
Degree-four support reduces using the divisor of v-V to
monic((fr-V²)/U),-V modulo the new support. Nonsquare leading
coefficient prevents infinity cancellation. This is the accepted
even-degree divisor proof, not an odd-degree-only theorem or the
printed repeated-ordinate typo. The checker has its own implementation;
the producer uses Sage's native classes.

For ell in{2,3,5}, write Np=c*ell^a with ell not dividing c. Then
c maps every finite Jacobian element into its ell-primary subgroup G,
since ell^a*c=Np. The producer supplies distinct canonical classes
closed under every pairwise addition, annihilated by ell^a, with
cardinality exactlyell^a. Their closure gives a subgroup; full Np
and Lagrange make it the WHOLE primary group. The bounded generator
search uses Di/Abel seeds then at mostp^4 graph candidates, but no
surjectivity of these seeds or exhaustive generation search is assumed.
Only exact witness projections, complete closure and full size matter.
When a=0 the explicit group is{0} and the same reasoning applies.

Full primary orders, in ell order2,3,5, are
(1,9,1),(16,3,1),(1,9,5),(32,9,5),(128,3,5).
For each complete G compute dG from EVERY element, with d=8,3,5,
and partition G into all cosets. These are actual quotients G/dG.
In the same prime order the quotient sizes are
(1,9,1),(16,3,1),(1,9,5),(16,3,5),(32,3,5).
In particular dG is nontrivial for both the2- and3-parts at37 and
the2-part at43. Raw projected equality would impose false conditions.
No subgroup generated only by the Di substitutes for G or dG.

The cofactor need not be an idempotent projection. It is coprime to
ell, maps into the full primary part, and is used consistently on
both the curve class and each Di. These are exactly the properties
the necessary-condition proof needs.

##### 4. Complete joint images and all coefficient bits

For each original point R, record all three cosets of c_p,ell*j_p(R)
in the ordered quotients. Taking the set of these JOINT rows gives Ap.
Its size is respectively6,17,14,36,43. The same R supplies every
component; the product of separate projected point images could be
strictly larger, as {(0,0),(1,1)} versus the spurious tuple(0,1) shows.

The ordered projected divisor columns E_i=c*red_p(Di) are calculated
as actual classes. Each of the d³ coefficient images in G/dG is checked
for representatives0..d-1. This is well-defined on residues: changing
a coefficient by d changes the sum by dE_i in dG. Since each d divides120,
the resulting map on k modulo120 is well-defined.

Every k=2a, a in{0,...,59}³, is tested against the full joint Ap at
every fixed prime. The canonical bit index is3600a1+60a2+a3, with
least-significant-bit first within each byte. Each bitmap has27000
bytes, exactly216000 bits, with no unused tail bits. Both implementations
reconstruct every bit; cardinalities or digests alone are insufficient.
The complete bitmap intersection uses the SAME k at all five primes.

The resulting local cardinalities are144000,72000,67200,43200,21600,
and the complete intersection K has320 elements. The full sets, not
just these counts, are in the canonical certificate and independently
verified. The known vectors0 and2e1 survive: they represent j(I+)=0
and j(I-)=2D1. Their bit indices are0 and3600. Thus no empty-set
exclusion can be inferred. The result is not the two-vector outcome;
the remaining318 vectors must be retained.

##### 5. Universal necessary condition

Take ANY P in C(Q) with j(P) in2J(Q). Section1 gives its UNIQUE global
k modulo120, with k even and

    j(P)-sum_i kiDi =120Q for some Q in J(Q).

At each good p reduce this equality. Pointed compatibility makes
red_p(j(P))=[red_p(P)-red_p(I+)], using a point of the complete C_p(Fp)
list even if P specializes to an infinity or branch point. Multiply
by c_p,ell. Its right-hand side is120*c_p,ell*red_p(Q); the latter
projected class lies in the FULL Gp,ell. Since d_ell divides120,
the right-hand side belongs to d_ell*Gp,ell. Hence in each quotient

    sum_i ki*c_p,ell*red_p(Di)
       = c_p,ell*[red_p(P)-red_p(I+)].

All three equalities use the SAME red_p(P), so the coefficient tuple
lies in Ap. Consequently k belongs to Kp for each p and therefore
to their intersection K. No local-to-global sufficiency, lifting of
finite-field points, or finite-field form of C147 is required.

##### 6. Actual-image application and limits

C146 applies to every signed integral nonzero coprime tuple x,y,z
with x^5+y^3=z^7 and every rational r with
(15r^7-35r^6+21r^5)=x^5/z^7. Put w=rz, theta²+theta+9=0 and
beta=(z²+wz-3w²)-w(z+w)*theta. Every rational pair(u,v) not both zero
with beta=(u+vtheta)^3 in that accepted theorem yields
the rational curve point X=u/v, Y=((z+w)²+3w²)/v³. Its hypotheses
ensure uv is nonzero, and its conclusion is j(P) in2J(Q).
Thus Section5 applies to every such image. This does not extend that
image theorem to arbitrary points satisfying only its necessary local
conditions or to other signature/factor branches.

The full result is E1: a precise universal working proof with accepted
premises, primary source application, independent finite arithmetic and
full semantic review. Finite independence is not a second proof of all
universal statements and supplies no automatic E3–E5.

P96's first combined checker run failed at the wrong-arity mutation
wrapper after its complete verification function returned. Its partial
execution does not satisfy the full checker contract. P97 repairs that
operational wiring and adds a generic test, under the original scope
and09:57 deadline. The old failed output is preserved; no mathematical
claim is refuted or promoted by the operational repair itself.

K is a necessary coefficient set, not a list of rational points. A
surviving vector need not be realized by any rational point or Fermat
image. The computation excludes216000-320=215680 coefficient choices
for the zero-Abel locus, but proves no affine-point absence or original
tuple exclusion. It does not accept the archived modulo1080 coset
theorem, resolve the missing factor9, prove a full integral basis or
decide the Beal conjecture. The task stops at the fixed complete result
and this universal bridge.

### Source applicability

#### T169 — complete pointed images and mixed-primary source application

2026-09-20. Independent source verdict: **GO**, conditional on the new
complete finite certificates and their independent verification. This memo
checks the universal application and source conventions; it supplies no new
target arithmetic, survivor count, rational point or accepted coset theorem.
The domain is exactly the original first sextic and p in {11,13,17,37,43}.

##### Primary identity and precise locators

[Michael Stoll, Arithmetic of Hyperelliptic Curves](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf)
is the author's Bayreuth Summer Semester 2019 lecture notes, screen version
8 July 2020, 16:23; 46 pages. No journal status or current research-frontier
claim is inferred. Live web opening and fresh HTTP 200 retrieval on
2026-09-20 at 09:15:48.225822 UTC matched the accepted archive exactly:
759313 bytes, SHA256
`7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a`.
The fresh PDF and full URL/header/comparison record are in `source-live-v1/`.
The archive comparison reuses source bytes, not third-sextic results.
`source-live-v1/retrieval.json` SHA256 is
`989e2bfb63c27fc369e8640d6db03908b93358b19cf242e374895ef2628f69d4`.

Printed and PDF page numbers agree. Definitions 2.1–2.2, pp.5–6,
provide the weighted projective model; Definition 3.10, p.14, the
odd-prime squarefree good-reduction condition. Theorem 4.12, pp.22–23,
is general Riemann–Roch. Corollary 4.14, p.24, assumes a smooth
projective geometrically integral curve and a rational basepoint, and
gives rational effective representatives for Jacobian classes. Lemma
4.20, p.28, gives the good-reduction homomorphism and commuting pointed
Abel diagram. Example 4.5, p.19, identifies hyperelliptic fibers by
principal divisors. Lemma 6.3 and its proof, pp.39–40, give the canonical
differential divisor in both degree cases. The later odd-degree Mumford
theorems are not applied to degree six. The printed mixed-ordinate
expression on p.28 is not a premise; C148 supplies its independently
derived graph-composition formula.

##### Whole-curve recentering, including every infinity and branch point

C134 fixes the original smooth projective model C: Y²=f(X), with monic
squarefree degree-six f, the signed divisors Di=[Ei−m], m=I++I−, and
I±=(0,±1) in coordinates (1/X,Y/X³). C135 and C149 establish good
reduction and complete n1/Np at the five primes. No new extension-field
count is required or asserted. All denominators in the fixed Ui,Vi are
units at these primes.

For each p the new certificate must check that its chosen r has f(r)
a nonzero nonsquare. Let F(X,Z)=Z⁶f(X/Z). The invertible weighted
projective change

    [X:Y:Z] -> [U:Y:V]=[Z:Y:X−rZ],
    [U:Y:V] -> [rU+V:Y:U]

sends F to F(rU+V,U). It is an isomorphism of the complete smooth
curves. Its affine form is u=1/(X−r), v=Y/(X−r)³, with equation
v²=u⁶f(r+1/u). The leading coefficient is f(r); consequently the
new infinity fiber m' is an inert degree-two divisor with no Fp-point.
The constant coefficient is one. The two OLD infinities become
A+=(0,1) and A−=(0,−1), respectively. There is no omitted rational
point with original X=r, precisely because f(r) is nonsquare.
For u≠0 the inverse is X=r+1/u, Y=v/u³; u=0 consists exactly of A±.
Thus original affine points TOGETHER WITH BOTH old infinities map
bijectively onto ALL recentered affine Fp-points. Finite branch points
are retained by this isomorphism, without a nonbranch restriction.

The divisor identity div(u)=A++A−−m' gives the baseline relation.
Each original monic graph algebra is finite free of rank two over Zp;
Ui(r) is a unit, since Ui(r)=0 would force f(r)=Vi(r)². The coordinate
change therefore carries the actual graph divisor, preserving local
lengths, to

    Ui'=u²Ui(r+1/u)/Ui(r),
    Vi'=u³Vi(r+1/u) modulo Ui'.

It follows that red(Di)=[graph(Ui',Vi')−m'], without a translation.
This is C148's same signed-divisor argument, with each new specialization
checked. A reduced branch root has multiplicity one in Ui': the simple
root condition for f and Ui|f−Vi² force that fact. Nonbranch repeated
support remains valid and requires its full local congruence, not merely
values at distinct points.

##### Actual Abel classes and canonical representation

Stoll's pointed reduction is applied with P0=I+, not with the sum m.
For EVERY rational P, including points with p-adic denominators,

    red_p(j(P))=[red_p(P)−red_p(I+)].

After recentering the point row for R is therefore [R'−A+]. An equivalent
degree-two effective representation is [R'+A−−m'], by div(u). This
also explains the boundary rows: R'=A+ is the zero fiber; R'=A− has
repeated ordinary support and is not treated by distinct-point-only
interpolation. A branch R' is admissible. Proper reduction covers all
rational P; integrality in the original affine chart is not required.

C148 proof Sections 2–3 supplies the general inert genus-two argument:
m' is canonical, Riemann–Roch gives an effective degree-two representative,
and a nonzero class has a unique affine semireduced quadratic graph.
The rational point A+ satisfies the rational-divisor hypothesis. Fibers
represent zero; the canonical linear system and local multiplicities
give uniqueness and branch-aware composition. C149 reuses this argument
at its additional primes. T169 must certify the whole required primary
subgroup by its cardinality and closure, not only the subgroup generated
by the three divisor columns. No assertion that the full Jacobian has
exponent dividing 120 is needed.

The sign is fixed by accepted C142:

    div(Y−A)=2E1−I+−3I−,   2D1=[I−−I+].

Reducing this equality of Jacobian classes gives j(I−)=+2D1 at every
chosen prime, including primes at which a characteristic-zero local
divisor calculation should not be naively repeated. Thus coefficients
0 and (2,0,0) are mandatory controls. Also, directly from the fiber
relation, j(iota R)=2D1−j(R); this is a useful sign/basepoint check,
not a new numerical result.

##### Complete primary quotients and the SAME rational coefficient

For p fixed, put Gp,ell=J(Fp)[ell^infinity], c=Np/|Gp,ell|, and
dell=8,3,5 for ell=2,3,5. Multiplication by c kills the other primary
components and maps onto Gp,ell, since c is coprime to ell. It need
not be an idempotent projection. The target is the actual quotient
Gp,ell/dell Gp,ell. Even when the full primary exponent exceeds dell,
this quotient is annihilated by dell. Hence the coefficient table with
dell³ inputs is legitimate. Replacing this quotient by raw elements of
Gp,ell would generally be incorrect.

Accepted C149 gives the natural isomorphism H/120H -> J(Q)/120J(Q),
where the ORDERED Di form a basis of H. For every P with j(P) in 2J(Q),
there is a UNIQUE k in (Z/120)³ such that

    j(P)−sum_i ki Di is in 120J(Q).

Compatibility with the natural quotient modulo two, where H/2H also
maps isomorphically, implies that every ki is even. Thus k lies in the
preflight's exact set T of 216000 triples. For every selected p,ell,
reducing the displayed rational relation and multiplying by c gives

    c red(j(P))−sum_i ki c red(Di) in dell Gp,ell.

The curve row is ONE R=red_p(P) simultaneously in all three primary
components. The finite image A_p must consist of such joint row-tuples;
the Cartesian product of three separately attainable images is not the
specified A_p. The SAME global k is tested at all five primes. Therefore
every such rational P yields k in the computed intersection K. This
uses the accepted index-prime-to-30 theorem, not independent local
coefficients or an assumption that H is a full Mordell–Weil basis.
C146 applies this necessity to every actual class1 image.

Complete on-curve distinct rows with cardinality n1, plus the explicit
bijection above, certify the whole curve-point side. Complete primary
groups and cosets certify its quotient side. The source argument gives
no local-to-global sufficiency: a retained k need not arise from a
rational point. Even K consisting only of the two controls would give
only a modulo-120 necessity, not a rational-point census or a source
modulo-1080 assertion. C147's Q-only cover bijection is not used at Fp.

##### Current accepted bindings and falsifiers

All paths below are under `artifacts/m2/`. Root binds these semantic
inputs and the fresh source files in the new package's input pins.

| Input | SHA256 |
| --- | --- |
| `t156-first-sextic-torsion-v1/proof.md` | `925664ae28bb8ba3eb9e7ab6e1fbdecdb4624badeaa585e5d69336d466374312` |
| `t156-first-sextic-torsion-v1/verification.md` | `3656176298122b03efaa869f13d78a4b0b832acfe74fcb32c05f29f8445c7ee9` |
| `t162-first-sextic-abel-cover-v1/proof.md` | `9738d2393754e53680da29c46c3db9c3eba6cc7d1f36ee026d15fb291f0eb991` |
| `t162-first-sextic-abel-cover-v1/verification.md` | `e95f39ca196e32e8e89d55a4a175326159803b7d21a82a6c7106a96a3ff0404f` |
| `t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `t167-first-sextic-three-saturation-v1/verification.md` | `f8cfe4bab439eadaf1a13598c930138e3d545113031fa4d4da703353dbf71de3` |
| `t167-first-sextic-three-saturation-v1/source-applicability.md` | `545f60619481b00818434492b06fc207a959d6fd4b489a07d640c09cb6bbdc60` |
| `t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `t168-first-sextic-five-saturation-v1/verification.md` | `c3fecaae0b06d131311b2d708e05931d5288fe7b957dc9c6242a47c2d98c966b` |
| `t168-first-sextic-five-saturation-v1/runs/canonical-v2/counts.json` | `5fdc7820f750ba6cdcf5c1637d653d0aeeb78c4fdc7db004e256036caa75e344` |
| `t168-first-sextic-five-saturation-v1/source-applicability.md` | `c8116b4c6d9dc1b5bf1990825b52ad93e726fffb3dd2ec02117743722db136c6` |

Dependency graph: C134/C135/C149 good models and full orders -> current
C148/C149 canonical groups and actual divisor reductions -> new complete
pointed rows and full primary quotients; C142 sign + C149 natural global
coefficients -> same-point/same-coefficient necessity -> exact finite K.

The nearest completed work certified saturation from divisor relations;
T169 instead certifies all curve-point Abel images and their joint mixed
quotients. The generic group proofs transfer; the new point rows and K
do not. No archived source coset theorem is accepted by this audit.

Cheapest falsifiers are a missing old infinity, wrong Abel basepoint,
negative rather than positive 2D1 for I−, an omitted branch/repeated row,
or replacing a full primary group by the Di subgroup. Distinct complete
point rows, inherited n1, the two infinity controls and quotient coset
checks address these independently. A joint tuple assembled from different
curve points fails the contract even if every coordinate occurs somewhere.
An operational fault stops its attempt and permits a repaired attempt
inside the same scope; no automatic extra primes or modulus expansion.

Source-audit scores, 1–5: value 5, tractability 5, verifiability 5,
information gain 4, cost 1, epistemic risk 2 (higher cost/risk is worse).
There is no source blocker. The downstream finite result remains pending
its independent arithmetic and universal-proof review.

<a id="s170"></a>

## 170. First sextic new prime sieve

Statements and finite conclusions

**C151.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q the smooth projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- its rational infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let Di=[graph(Ui,Vi)-m] for the ordered pairs (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3. Let K150 be the exact accepted320-element even coefficient set modulo120 of C150, bound by its canonical certificate SHA256 d8eb1bd66ea321352b3624b7e6db62b5a9aa6b95b6f1af42d221ac3891bdf3c5 with bit index3600a1+60a2+a3 for k=2a, 0<=ai<60. Fix B={47,53,59,61,67,71}. At every p in B the displayed monic sextic has squarefree reduction, so its whole smooth projective curve and Jacobian have good reduction. The complete (p,#C(Fp),#C(Fp^2),#J(Fp)) records are (47,48,2380,2295),(53,54,2694,2752),(59,66,3400,3819),(61,62,3942,3832),(67,68,4366,4428),(71,72,5272,5157). Define S to consist exactly of these good primes for which5 divides Np=#J(Fp) and each ell^v_ell(Np)<=128 for ell=2,3,5; then S={47}. For every p in S let Gp,ell be the WHOLE ell-primary subgroup of J(Fp), cp,ell=Np/|Gp,ell|, (d2,d3,d5)=(8,3,5), and Qp,ell=Gp,ell/dell*Gp,ell. Let Ap consist of joint tuples (cp,ell*[R-red_p(I+)])_ell in the ordered product of these quotients, with the SAME R ranging over the complete smooth C_p(Fp). Define Lp={k in K150 : (sum_i ki*cp,ell*red_p(Di))_ell belongs to Ap}, and Knew=intersection_{p in S} Lp inside K150, with empty intersection interpreted as K150. At47 the primary cardinalities are(1,27,5), the quotient cardinalities are(1,9,5), and |A47|=27. The exact common Knew has216 vectors; it contains (0,0,0),(2,0,0),(0,24,72),(2,96,48). Using accepted C149 and C150, for EVERY P in C(Q) satisfying j(P) in2J(Q), its unique ordered k modulo120 with j(P)-sum_i kiDi in120J(Q) belongs to Knew. There is no height, denominator, integrality, sign or affine-point restriction. In particular every actual first-sextic image under ALL hypotheses of C146 satisfies this necessary coefficient condition. Retained coefficients are not asserted to be realized by rational points; no rational-point census, source modulo1080 coverage, full integral basis, Fermat/root exclusion or Beal resolution is asserted.

### Proof

#### T170 — fixed new-prime sieve and its universal necessary condition

2026-09-20. Full working-proof target E1. Exact statement:
`statement.txt`. Finite evidence is accepted only after the independent
checker and full semantic review bound in `verification.md`.

##### 1. Accepted domain and the new finite scope

Fix the original sextic, signed ordered Di, infinity points and Abel
map of the exact statement. C134 fixes the curve/divisors; C136 gives
the ordered free basis of H; C142 fixes j(P)=[P-I+] and2D1=[I--I+].
Accepted C149 gives gcd([J(Q):H],30)=1 and the NATURAL isomorphism
H/MH -> J(Q)/MJ(Q) for every M=2^a3^b5^c. In particular every Jacobian
class has unique ordered coefficients modulo120, and natural reduction
modulo2 shows that coefficients of any class in2J(Q) are all even.
CURRENT C141/P87, not invalidP86, is the inherited finite-index premise.

C150 supplies the exact320-element coefficient set K150 containing
every such curve-point class. Its bound canonical bitmap is decoded
in full by both new implementations. Bit index3600a1+60a2+a3 represents
k=2a,0<=ai<60, in27000 bytes with low bit first. Its certificate hash
is fixed in the statement and schema. A count of320 alone would not
identify the prior set. No part of the new computation assumes that
a retained coefficient is realized by a rational point.

The new count domain was fixed BEFORE target arithmetic to
B={47,53,59,61,67,71}. Its exact selection rule is5|Np and every full
2/3/5-primary order at most128, at primes where the displayed model
is smooth. This differs from C150 by new finite point data and from
C149 by using complete pointed images rather than divisibility kernels.
Neither an old numerical table nor C147's Q-only cover is transferred.

##### 2. Good models, complete counts and exact selection

For each p the monic gcd of fbar and fbar' is1. All p are odd and
the sextic retains degree six with leading coefficient one. The two
charts Y²=f(X) and s²=t^6 f(1/t) give the original proper family over Zp.
Squarefree finite roots ensure smoothness there; t=0 has the two smooth
sections s=±1. The double cover is geometrically integral and genus2.
The accepted C135/C149 relative-Jacobian argument therefore identifies
its special-fiber Jacobian with the good reduction of J. The current
source application gives the precise Stoll/Milne/Lombardo locators.

If a nonunit gcd had occurred, it would certify singular reduction
of the DISPLAYED model and exclusion from this packet only. It would
not prove intrinsic bad reduction for every alternative integral model.
Here all six rows pass, so every listed count concerns a smooth curve.

For each p, the least nonsquare d makes Fp[T]/(T²-d) a FIELD of p²
elements. Count every f-value over each complete field: a zero gives
one ordinate, a nonzero square two, a nonsquare none. Add TWO old
infinities over BOTH fields, since the original leading coefficient
is one. No new inert-chart infinity count is substituted here.

Write the genus-two zeta numerator as
P(T)=1-aT+bT²-paT³+p²T⁴. The accepted source theorem gives
a=p+1-n1 and b=(n1²+n2)/2-(p+1)n1+p. Evaluating at1 gives the WHOLE
Jacobian order Np=(n1²+n2)/2-p. The counts and exact factorizations are:

|p|n1|n2|Np|factorization|full primary orders2,3,5|
|---|---:|---:|---:|---|---|
|47|48|2380|2295|3³·5·17|(1,27,5)|
|53|54|2694|2752|2⁶·43|(64,1,1)|
|59|66|3400|3819|3·19·67|(1,3,1)|
|61|62|3942|3832|2³·479|(8,1,1)|
|67|68|4366|4428|2²·3³·41|(4,27,1)|
|71|72|5272|5157|3³·191|(1,27,1)|

Thus the prospective selection is exactly S={47}. All six records
remain part of the result. Ineligibility is a scope decision, not a
theorem that another prime could never supply useful information.
The full order27 at47 is permitted by the NEW cap; the old cap9 is
not imported. No group shape or order is inferred from found generators.

The count producer uses Euler characters, explicit field arithmetic
and Sympy gcd. The independent checker uses its own square-frequency
enumeration and polynomial gcd; it reconstructs every count again
in group mode. Count hashes bind input bytes, not their mathematical
meaning. Complete range coverage and these independent calculations
provide the new finite count evidence.

##### 3. Complete local group, quotients and pointed image

At47 the producer/checker validate the least r with f(r) nonsquare.
The invertible proper change u=1/(X-r),v=Y/(X-r)^3 gives a smooth
inert sextic with constant coefficient1. Old I± become A±=(0,±1);
div(u)=A++A--m' makes the old baseline equivalent to the new canonical
fiber. No Fp point lies above oldX=r or the new inert infinity fiber.
All original affine points together with BOTH old infinities therefore
biject with the complete transformed affine point set.

Signed graph algebras have unit denominators and are finite free of
rank2 over Zp. Ui(r) is a unit because its vanishing would make the
nonsquare f(r) equal Vi(r)². The actual transformed graph is
Ui'=u²Ui(r+1/u)/Ui(r), Vi'=u³Vi(r+1/u) modUi', preserving every local
length. Branch support is simple by squarefreeness; ordinary repeated
support retains its local congruence. The general accepted inert
representation proof C148/C150 identifies nonzero classes uniquely
with semireduced quadratic graphs and zero with(1,0), using the
canonical fiber and Riemann–Roch. The derived mixed Bézout composition
and degree-four reduction have their actual divisor meaning.

Every point row is the class [R'-A+]=[R'+A--m']. The zero fiber atA+
and repeated ordinary support atA- are handled explicitly. Signed
2D1=[I--I+] and the corrected D3 split through(1/2,245/8),(3,65) are
checked. Both infinities and any finite branch points stay in scope.
All48 point rows are computed, not only an order or character value.

For ell=2,3,5 the complete G has cardinalities1,27,5, with cofactors
2295,85,459. Distinct canonical classes, all-pairs closure and annihilation
by the prescribed primary order make a subgroup. Its size equals the
full primary part of the independently counted N47, hence it is the
WHOLE G. Di/Abel seeds or bounded graph search provide witnesses only.
Trivial G is explicit. The source/checker uses no index-zero assumption
for the neutral class in a sorted table.

Each dG is formed from EVERY element and all quotient cosets are
enumerated. Quotient cardinalities are1,9,5; in particular3G has size3
and cannot be discarded. The cofactor maps into G and is applied
consistently on both sides; it need not be an idempotent projection.
All755 addition-table entries and664 coefficient-map entries are checked.

The three quotient coordinates of each row come from the SAME curve
point. Their sorted unique set A47 has27 elements. A Cartesian product
of three separately attainable point images would be a different test.
Coefficient maps use representatives modulo8,3,5 respectively, since
their quotients are killed by these moduli; each divides120.

##### 4. Exact restricted coefficient set

For EVERY one of the320 vectors k in K150, evaluate the three projected
divisor sums and decide membership in A47. The resulting set L47,
and hence Knew, has216 vectors. The complete bitmap and decoded ordered
vector list are exported and independently compared. Every bit outside
K150 stays zero. Counts alone do not establish equality of these sets.

Known vectors0 and(2,0,0) survive because j(I+)=0 and j(I-)=2D1.
Both tracked extras(0,24,72) and(2,96,48) also survive; no theorem is
claimed about their rational realization. Thus this packet removes104
of the former320 possible classes while retaining214 beyond the two
infinity controls. It is not the two-vector outcome.

The general empty-selection branch starts the intersection at the
exact priorK, giving Knew=K150 when S is empty. It does not return an
empty set or the entire original216000-vector domain. That branch and
all primary cap/selection boundaries have generic controls even though
the target selection has one prime. The full target still requires
every one of the six count/classification rows.

##### 5. Universal necessity and actual-image application

Take ANY P in C(Q) with j(P) in2J(Q). Section1 gives its unique even
global coefficient k modulo120, k inK150, and a Q inJ(Q) with

    j(P)-sum_i kiDi=120Q.

At every selected good prime, proper pointed reduction gives
red(j(P))=[red(P)-red(I+)], including arbitrary affine denominators
and points specializing to infinity or branch support. Multiplication
by c gives a right-hand side120c*red(Q) in dG because c*red(Q) lies in
the FULL primary group and d divides120. In G/dG,

    sum_i ki*c*red(Di)=c*[red(P)-red(I+)].

All three coordinates use the SAME red(P), so the projected coefficient
tuple lies in Ap. The SAME global k works at every prime and was already
inK150. Therefore k lies inKnew. This is a one-way necessary condition;
finite-field witnesses need not lift to a common rational point.

C146 applies to every signed integral nonzero coprime x,y,z satisfying
x^5+y^3=z^7 and every rational r with
15r^7-35r^6+21r^5=x^5/z^7. Put w=rz, theta²+theta+9=0 and
beta=(z²+wz-3w²)-w(z+w)theta. For EVERY nonzero rational pair(u,v)
with beta=(u+vtheta)^3, its theorem ensures uv!=0 and gives
P=(u/v,((z+w)²+3w²)/v³) on C with j(P) in2J(Q). Thus the present
necessary condition applies under ALL these hypotheses. It is not
extended to arbitrary points satisfying only some local necessary tests.

##### 6. Trust boundary and stop

The full claim is E1: accepted universal premises, new exact finite
arithmetic, this working proof and an independent review of the entire
statement. The checker does not independently reprove all geometry,
saturation and source theorems, so finite independence alone is not E3.
No formal-kernel/local5 theorem, source1080 coverage, integral full
Mordell–Weil basis, rational-point census, original tuple exclusion or
Beal verdict follows. The new exact set and universal bridge reach
the fixed task stop after full checking/review, before10:28UTC.

### Source applicability

#### T170 — source application to the fixed new-prime packet

2026-09-20. Independent application verdict: **GO**, conditional on the
new exact finite classifications, counts and complete selected-prime
certificates. The preflight and schema have been read. No new-prime
arithmetic, factorization, point table or target result was executed or
inferred by this audit. This memo uses the currently accepted C149/C150
records, not the earlier native-pilot status.

##### Exact source reuse and locators

No new general source premise is needed. Reuse the following primary
bytes, already opened live and freshly retrieved earlier TODAY. Their
hashes were reread locally for this application; no new download or
claim about the current literature frontier is made.

| Primary source, version and source locators | Exact reused bytes / live provenance |
| --- | --- |
| [Davide Lombardo, Abelian varieties](https://people.dm.unipi.it/lombardo/Teaching/VarietaAbeliane1718/Notes.pdf), Luxembourg Summer School 3–7 July 2018, author lecture notes, 72 pages. Chapter2 Theorem6.1 p.48; Remark6.3 and Example6.4 p.49; Remark6.6 p.50. No separate revision date or journal status asserted. | `t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf`; SHA `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f`; HTTP200 at08:45:29.703587UTC. |
| [J.S. Milne, Jacobian Varieties](https://www.jmilne.org/math/xnotes/JVs.pdf), corrected author PDF 12 June2021; original Arithmetic Geometry, Springer1986, ChapterVII, pp.167–212. Theorem8.1 p.27 and following smooth-family/base-change discussion p.28. | `t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf`; SHA `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486`; HTTP200 at08:45:30.816755UTC. |
| [Michael Stoll, Arithmetic of Hyperelliptic Curves](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf), Bayreuth SS2019 lecture notes, screen version8 July2020,16:23,46 pages. Definitions2.1–2.2 pp.5–6 and3.10 p.14; Theorem4.12 pp.22–23, Corollary4.14 p.24, Lemma4.20 p.28; Example4.5 p.19 and Lemma6.3 pp.39–40. | `t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf`; SHA `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a`; HTTP200 at09:15:48.225822UTC. |

Paths in the table are under `artifacts/m2/`. T168's
`source-live-v1/retrieval.json` has SHA
`c9edb5b548a17b87e0a5051715353a9a3be516f0868185a5c185ac52fb9b981d`;
T169's corresponding record has SHA
`989e2bfb63c27fc369e8640d6db03908b93358b19cf242e374895ef2628f69d4`.
Both retain exact URLs, headers and accepted-archive byte comparisons.
Printed/PDF pagination agrees for the cited material.

The source contracts are unchanged: the zeta/order statements concern
smooth projective geometrically integral curves; the relative Jacobian
uses a projective flat integral-fiber family and its section; pointed
reduction requires good reduction and a rational basepoint. The general
Riemann–Roch/rational-divisor and canonical-fiber facts are used in both
degree cases. The odd-degree-only Mumford statements and printed mixed-
ordinate typo are not premises. Their applicability was checked in the
accepted C148–C150 general proofs, not inferred from a library API.

##### Classification and complete counts at every fixed prime

The new domain is EXACTLY B={47,53,59,61,67,71}, on the original
monic sextic of C150. At every p, independently compute the monic
gcd(fbar,fbar'). A unit gcd, odd characteristic and degree six with
leading coefficient one give six simple finite geometric branch roots.
The original two-chart family over Zp is the same one constructed in
C135: Y²=f(X), and s²=t⁶f(1/t) with t=1/X,s=Y/X³. It is finite flat
over P1, projective, geometrically integral and smooth. At t=0 the
points s=±1 are both smooth. The tame degree-two cover has genus two;
the two sections and Milne's result identify its relative Jacobian
with J and the correct finite special fiber. Thus these hypotheses
give GOOD REDUCTION of the original curve and Jacobian.

A nonconstant gcd means the DISPLAYED integral model has singular
reduction and is excluded from this packet. The schema's `good=false`
or shorthand "bad" classification should have exactly that meaning.
A gcd alone need not rule out every other good integral model of the
same Qp-curve. No intrinsic bad-reduction theorem, singular-model
Jacobian order or alternative-model classification is required here.

For each eligible good model the count ranges are the ENTIRE fields
Fp and Fp². Certify the nonsquare parameter making the quadratic
extension a field. Every zero f-value has one ordinate, every nonzero
square two, and every nonsquare none. Add TWO infinities over EACH
field, because the original leading coefficient is one and p is odd.
These counts are n1,n2 of the complete smooth projective curve.

C135/C149's general source calculation then applies with no numerical
transfer. If the zeta numerator is

    P(T)=1−aT+bT²−paT³+p²T⁴,
    a=p+1−n1,
    b=(n1²+n2)/2−(p+1)n1+p,

the source equality #J(Fp)=P(1) gives

    Np=(n1²+n2)/2−p.

This is the WHOLE group order. Full factorization and exact valuations
of Np determine primary sizes; found generators do not determine Np.
Neither the one-infinity quintic example in the source nor the later
inert chart's infinity count is substituted into this original-model
census.

Selection must be exactly

    S={p in B with unit gcd : 5|Np and
         2^v2(Np),3^v3(Np),5^v5(Np) are all at most128}.

Every nonselected good row retains its complete counts. The cap applies
to full group ORDERS, not exponents, generated subgroup sizes or quotient
sizes. No previous bound9 for the3-part or5 for the5-part survives as
a new assumption. Selection is a finite scope rule, not a theorem that
an omitted prime is useless. S may be empty.

##### New complete groups, point rows and quotients

At a selected p, the checker must validate the chosen nonsquare center
r, the invertible proper recentering, transformed equation and actual
signed graphs. C148/C150's argument applies without a new theorem:
u=1/(X−r),v=Y/(X−r)³ sends original I± to A±=(0,±1), and
div(u)=A++A−−m' for the new inert canonical infinity fiber m'.
No original rational point lies at X=r; no new infinity is Fp-rational.
Consequently ALL original affine points plus BOTH old infinities
biject onto ALL recentered affine points. The complete list must match
the newly certified n1.

The graph divisors transfer with their full local lengths, using the
unit Ui(r); denominators2,3 are units throughout B. Branch roots are
retained, and repeated ordinary support requires the local jet. The
pointed class is [R'−A+]=[R'+A−−m'], including the zero-fiber row at
A+ and repeated-support row at A−. Accepted C142 gives the positive
sign [I−−I+]=2D1; reduce that equality rather than inventing a new
basepoint. The corrected halfpoint and signed D3 are unchanged.

For ell=2,3,5 put g=ell^v_ell(Np), c=Np/g. A set of g distinct
canonical Jacobian classes, annihilated by g and closed under every
sum, is the WHOLE ell-primary subgroup G. This uses the full Np and
Lagrange; Di/Abel generators are witnesses, not a completeness claim.
The generic inert degree-two representation proves canonical equality
for these actual classes. Group order one is included.

Compute dG from every element and all cosets, where d=8,3,5 respectively.
These quotients are killed by d even if G has larger exponent. In
particular nontrivial3G and5G are permitted. Multiplication by c maps
onto G and kills the other primary parts; it need not be idempotent.
Apply it consistently to each Di AND each Abel point. One complete
curve point supplies the whole joint tuple in A_p. A Cartesian product
of separately attainable primary coordinates is not this set.

##### Universal bridge and the empty selection boundary

Take ANY P in C(Q) with j(P) in2J(Q). Accepted C149's natural
H/120H -> J(Q)/120J(Q) isomorphism gives its unique ordered even k,
and C150 puts this SAME k in the accepted320-element K150. Write
j(P)−sum kiDi=120Q. At each newly certified good p, proper pointed
reduction sends j(P) to [red(P)−red(I+)], with no affine-integrality,
height, sign or denominator assumption. Multiplication by each c
sends120red(Q) into dG. The resulting tuple is therefore the one
belonging to the SAME point red(P), and k passes the local test.
Intersecting these tests INSIDE K150 proves k inKnew.

If S is empty, the intersection over no additional conditions is
K150 itself, not the empty set or the original216000-element domain.
The entire accepted prior bitmap must be decoded; a count of320 does
not specify its elements. All output bits outside K150 stay zero.
The complete exact Knew is a completed result even if unchanged; an
omitted required group, row or decision is incomplete.

C146 applies this implication to EVERY actual class1 image under its
complete original signed primitive Fermat, rational-root and cubic-
witness assumptions. It does not assert that all points satisfying
only some necessary local conditions are such images. The two infinity
vectors0,(2,0,0) must survive. Retention gives no rational existence;
even a two-vector result would not prove affine-point absence. No
source1080 theorem, new saturation, full integral basis, C147 finite-
field transfer or Beal conclusion is involved.

##### Accepted mathematical bindings

All paths are under `artifacts/m2/`; the root's input pins should bind
the complete semantic dependency set. The following direct bindings
were checked locally for this audit.

| Accepted input | SHA256 |
| --- | --- |
| `t156-first-sextic-torsion-v1/proof.md` | `925664ae28bb8ba3eb9e7ab6e1fbdecdb4624badeaa585e5d69336d466374312` |
| `t156-first-sextic-torsion-v1/verification.md` | `3656176298122b03efaa869f13d78a4b0b832acfe74fcb32c05f29f8445c7ee9` |
| `t162-first-sextic-abel-cover-v1/proof.md` | `9738d2393754e53680da29c46c3db9c3eba6cc7d1f36ee026d15fb291f0eb991` |
| `t162-first-sextic-abel-cover-v1/verification.md` | `e95f39ca196e32e8e89d55a4a175326159803b7d21a82a6c7106a96a3ff0404f` |
| `t165-class1-zero-label-v1/proof.md` | `5f20fcdc7ad3ed4f64de06aa26363da8ee950cf53fdced1f74c9a9d25207eac7` |
| `t165-class1-zero-label-v1/verification.md` | `e9bb03e7bdc73ade625170dd0db6b480fa70802dc848570770009b03a1c317d4` |
| `t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `t167-first-sextic-three-saturation-v1/verification.md` | `f8cfe4bab439eadaf1a13598c930138e3d545113031fa4d4da703353dbf71de3` |
| `t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `t168-first-sextic-five-saturation-v1/verification.md` | `c3fecaae0b06d131311b2d708e05931d5288fe7b957dc9c6242a47c2d98c966b` |
| `t168-first-sextic-five-saturation-v1/source-applicability.md` | `c8116b4c6d9dc1b5bf1990825b52ad93e726fffb3dd2ec02117743722db136c6` |
| `t169-first-sextic-mixed120-sieve-v1/proof.md` | `e67e65adf1c0734a04235b1723cd0f5f2d733657c1b61ed8731060019718b34c` |
| `t169-first-sextic-mixed120-sieve-v1/verification.md` | `ecb06fb35b1ead151970146fc795957155e3b7e2af88dc182e008274e3397783` |
| `t169-first-sextic-mixed120-sieve-v1/source-applicability.md` | `285760cfdcdb373fe3fbd07e2b3ab03b0e630fe766d88fbc65cfa5ed41f68da3` |
| `t169-first-sextic-mixed120-sieve-v1/runs/canonical-v2/certificate.json` | `d8eb1bd66ea321352b3624b7e6db62b5a9aa6b95b6f1af42d221ac3891bdf3c5` |

Dependency graph: new unit gcd -> smooth genus2 good family -> complete
n1,n2 and zeta theorem -> full Np and exact selection -> whole primary
groups and pointed joint images; C149 common coefficients + C150 K150
-> universal Knew; C146 -> application to every actual class1 image.
Only new finite specializations extend C150. The same model/domain and
necessity theorem are retained; numerical tables do not transfer to a
new prime merely because the general proof does.

Smallest falsifiers: omit either infinity over either field; count a
branch ordinate twice; use a reducible quadratic extension; apply the
genus2 order formula to a singular row; accept a proper generated
subgroup; replace G/dG by G; mix different points or coefficients;
use the wrong prior bitmap; return an empty result for emptyS; or
exclude a known infinity. These block the affected arithmetic or
application claim, not the general source theorems. Operational faults
stop their attempt and permit a repaired attempt inside the fixed
scope/deadline. No automatic range or cap expansion follows.

Source-application scores1–5: value4, tractability5, verifiability5,
information gain3, cost1, epistemic risk1 (higher cost/risk is worse).
No source blocker is found, with the explicit displayed-model
classification boundary above. Final numerical and full E1 conclusions
remain subject to the new independent checker and semantic review.

<a id="s171"></a>

## 171. First sextic mod360 lifts

Statements and finite conclusions

**C152.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q the smooth projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- its rational infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let Di=[graph(Ui,Vi)-m] for the ordered pairs (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3. Let K151 be the exact accepted216-element even coefficient set modulo120 of C151, bound by canonical certificate SHA256 a25c785731ed990673d96ec42b2cf8b47dbe901247b2b08ba910aac8238830e9, in its increasing original bit order k_j. Let L={k+120z:k inK151,z in{0,1,2}^3}, using canonical coordinates0..359; |L|=5832 and its index is27j+9z1+3z2+z3. Fix R={37,47,67,71}. At every p inR, with accepted good reduction and full order Np, let Gp,ell be the WHOLE ell-primary subgroup of J(Fp), cp,ell=Np/|Gp,ell|, (d2,d3,d5)=(8,9,5), and Qp,ell=Gp,ell/(dell*Gp,ell). Let Ap be the joint tuples (cp,ell*[P0-red_p(I+)])_ell in the ordered product of these quotients with the SAME P0 ranging over the complete smooth C_p(Fp). Define Lp={k' inL:(sum_i k'i*cp,ell*red_p(Di))_ell inAp} and K360=intersection_{p inR}Lp. The complete records (p,n1,Np,primary sizes,quotient sizes,|Ap|,|Lp|) are (37,38,1440,(32,9,5),(16,9,5),37,1944),(47,48,2295,(1,27,5),(1,27,5),40,2412),(67,68,4428,(4,27,1),(4,27,1),52,4788),(71,72,5157,(1,27,1),(1,27,1),26,5652). K360 has620 vectors, contains (0,0,0) and (2,0,0), and its reduction modulo120 is exactly K151. Among ALL216 fibers of this projection,84 have2 lifts,92 have3 lifts,32 have4 lifts and8 have6 lifts. The lower bases (0,24,72) and (2,96,48) have respectively lift indices[8,16,18,21] and[0,14,17,19], where s=9z1+3z2+z3. Using accepted C149 and C151, for EVERY P inC(Q) with j(P) in2J(Q), its unique ordered coefficient k' modulo360 with j(P)-sum_i k'iDi in360J(Q) belongs to K360, with no height, denominator, integrality, sign or affine restriction. In particular EVERY actual first-sextic image under ALL hypotheses of C146 satisfies this necessary condition. The SAME higher vector is required at every prime; projection occurs only after intersection. No lower coefficient class is excluded by this packet, no retained vector is asserted to have a rational realization, and no rational-point census, full integral basis, source modulo1080 coset coverage, original Fermat/root exclusion or Beal resolution is asserted.

### Proof

#### T171 — all common mod360 lifts and universal necessity

2026-09-20. Full working-proof target E1. The exact statement is
statement.txt. Finite results below require the complete independent
checker and full semantic review recorded by the later verification
index. No E0 planning observation is a mathematical premise.

##### 1. Exact accepted coefficient domain

Use the original first sextic and ordered signed Di of C134/C151,
with m=I++I-, H=<D1,D2,D3>, j(P)=[P-I+]. C136 gives the ordered
free rank3 subgroup. Current C141/P87, C148 and C149 give its finite
index prime to30. Accepted C149 proves the NATURAL isomorphisms
H/MH -> J(Q)/MJ(Q) for EVERY M=2^a3^b5^c, including360,120 and2.
No integral full-basis assertion is used.

The diagram of inclusion-induced isomorphisms commutes with the
quotient maps from modulus360 to120 and to2. Indeed the same element
of H maps to the same element of J(Q), and 360H is contained in120H,
just as360J(Q) is contained in120J(Q). Thus the unique ordered
coefficient modulo120 of any class is the reduction of its unique
ordered coefficient modulo360. If the class is in2J(Q), its image
modulo2 is zero; the corresponding three coefficients are even.

C151 gives an exact216-element set K151 containing the coefficient
modulo120 of every j(P) in2J(Q). Its complete27000-byte bitmap and
ordered vector list are fixed by the accepted certificate digest in
the statement. Each even lower k has precisely27 distinct lifts
k+120z modulo360, with z in{0,1,2}³. These are canonical coordinates
0..359, all even. Distinct lower vectors have disjoint lift sets.
Consequently their full inverse image L has216*27=5832 elements.

Enumerate lower vectors in their accepted bit order k_j, and each z
lexicographically. Index27j+9z1+3z2+z3 is a bijection onto0..5831.
This is candidate order, not global lexicographic order in Z³.
The complete bitmap has729 bytes and no unused tail bits. Neither
a favorable choice of lifts nor a sample of lower vectors is used.

##### 2. Good reduction, orders and correct pointed geometry

The four primes R={37,47,67,71} were fixed prospectively. C150/C151
provide their accepted good original models and complete counts:

|p|n1=#C(Fp)|Np=#J(Fp)|whole primary orders2,3,5|
|---|---:|---:|---|
|37|38|1440|(32,9,5)|
|47|48|2295|(1,27,5)|
|67|68|4428|(4,27,1)|
|71|72|5157|(1,27,1)|

The count records concern the complete smooth proper genus-two curve,
including both original infinities. Their zeta-derived orders are
whole Jacobian orders. This packet binds those accepted inputs; it
does not repeat extension-field counts or infer orders from generators.
It checks complete new base-field point lists against accepted n1.

At each prime use the least r with f(r) nonsquare and the proper
invertible recentering u=1/(X-r),v=Y/(X-r)^3. The two old infinities
become A±=(0,±1). The new infinity fiber m' is inert, and
div(u)=A++A--m', so the original degree-two baseline transfers correctly.
No Fp point lies at oldX=r or at the new inert infinity. All original
affine points plus both infinities correspond to all recentered
affine points. This includes any finite branch or repeated support.

The signed graph transformation
Ui'=u²Ui(r+1/u)/Ui(r), Vi'=u³Vi(r+1/u) modUi' preserves local lengths.
Original denominators2,3 are units, and Ui(r) is a unit because
f(r)=Vi(r)² would otherwise contradict the nonsquare center. The
accepted inert Riemann–Roch/canonical-fiber proof C148/C150 gives
the actual divisor meaning and canonical equality of the quadratic
pairs, with zero represented by(1,0). The independent exact mixed
composition and reduction formulas retain that meaning.

The actual Abel class of a recentered point is
[R'-A+]=[R'+A--m']. This includes the zero fiber at A+ and ordinary
double support at A-. The signed relation2D1=[I--I+] is checked,
as is the corrected signed D3 split through(1/2,245/8),(3,65).
The original model, corrected half-ordinate and graph baseline are
not replaced by the printed mixed convention in the older source.
The total complete list has38+48+68+72=226 point rows.

##### 3. Whole primary groups and new joint quotients

For each ell=2,3,5, let G be the WHOLE ell-primary group and c=Np/|G|.
Multiplication by c kills other primary parts and maps into G. It
need not be idempotent, and is used consistently on Di and Abel points.
Complete canonical distinctness, all-pairs closure, annihilation by
the prescribed primary order and cardinality equal to its full part
of Np certify G. A subgroup merely generated by the observed Di would
not suffice. Identity is not assumed to have sorted index0.

At37/47 the exact accepted raw groups, tables and projected point/
divisor fields are reused. The native producer reconstructs their
elements in Sage and checks the resulting raw fields; the independent
checker checks the full finite rows. The new9G quotients and joint
images are separately rebuilt. The choice of generating witnesses is
not invariant and a valid inverse-witness alternative is allowed.

At67/71 new groups and pointed rows are constructed and independently
checked. The largest new primary order is27; inherited order32 at37
is accepted separately. Whole orders do not determine exponents.
The routine forms dG from EVERY element for d=(8,9,5) and enumerates
all cosets. It would handle a nontrivial9G if an order27 group had
exponent27. Actual resulting quotient cardinalities are:

|p|quotient sizes2,3,5|card(Ap)|card(Lp)|
|---|---|---:|---:|
|37|(16,9,5)|37|1944|
|47|(1,27,5)|40|2412|
|67|(4,27,1)|52|4788|
|71|(1,27,1)|26|5652|

In particular all actual9G are zero here, as a checked result rather
than a presumption from order alone. The nontrivial8G at37 remains.
All3362 addition-table entries and5464 coefficient-map entries are
checked. The maps have d³ entries for d8,9,5 and are valid because
G/dG is killed by d. Every d divides360.

Ap consists of the joint tuple of a SINGLE actual proper point, using
its three quotient coordinates. Refining the3-coordinate at37/47
does not permit it to be combined with another point's2/5 coordinates.
This same-point requirement remains valid even for trivial components.

##### 4. Complete common lifts, projection and fibers

For every k' inL, compute the tuple of projected divisor sums in each
prime's quotient product and test membership in its Ap. The full
intersection K360 has620 vectors. Both the full729-byte bitmap and
decoded candidate-ordered vector list are checked independently.
This excludes5212 higher coefficient choices from the full5832 domain.

Only AFTER intersecting all four complete lift sets do we project
modulo120 and list EVERY lower fiber. The result projects onto ALL
216 elements of K151, with the following complete distribution:

|fiber size|number of lower vectors|
|---:|---:|
|2|84|
|3|92|
|4|32|
|6|8|

These counts sum to216 fibers and620 lifts. No lower class is excluded
by this packet. The new information restricts the next3-adic digits.
For lower(0,24,72) the four indices s=9z1+3z2+z3 are8,16,18,21;
for lower(2,96,48) they are0,14,17,19. Neither diagnostic disappears.

Known exact coefficient vectors0,(2,0,0) modulo360 survive, from
j(I+)=0 and j(I-)=2D1. Their other lifts are not required to survive.
A retained higher vector is not asserted to have any rational point.
The general representation retains empty fibers if present, even
though every target fiber is nonempty. Projecting local sets first
would be invalid: two disjoint singleton higher fibers can have the
same nonempty lower projection. The generic fixture tests this error.

##### 5. Universal necessity and application to actual witnesses

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives its unique even
coefficient k' modulo360. Naturality identifies the lower coefficient
with the one accepted by C151, so k' inL. There is Q inJ(Q) such that

    j(P)-sum_i k'iDi=360Q.

At every p inR, the smooth proper model and good Jacobian give pointed
reduction red(j(P))=[red(P)-red(I+)]. This is defined for all rational
points, including arbitrary denominators and specialization to either
infinity or branch support. Multiply by c; then c*red(Q) lies inG,
so360c*red(Q) belongs to dG because d|360. Thus in every quotient

    sum_i k'i*c*red(Di)=c*[red(P)-red(I+)].

All three coordinates use the SAME red(P). The SAME global k', and
therefore SAME higher z relative to its lower k, works at every prime.
Hence k' inK360, proving the universal necessary condition. No local
finite-field witness is asserted to lift to a common rational point.

For clarity the C146 antecedent is unchanged: every signed nonzero
coprime integral x,y,z with x^5+y^3=z^7; every rational r with
15r^7-35r^6+21r^5=x^5/z^7; w=rz, theta²+theta+9=0 and
beta=(z²+wz-3w²)-w(z+w)theta; every nonzero rational pair(u,v)
satisfying beta=(u+vtheta)^3. C146 ensures uv!=0 and gives
P=(u/v,((z+w)²+3w²)/v³) onC with j(P) in2J(Q). Its coefficient
therefore satisfies the present necessary condition. Points obeying
only some local necessary tests are not asserted to be actual images.

##### 6. Evidence and fixed stop

The whole claim is E1: accepted universal premises, this working proof,
new independently checked finite arithmetic and independent semantic
review of the entire statement. Finite independence does not reprove
all geometry, saturation and primary-source premises and is not fullE3.
No source modulo1080 coset theorem, local5 formal-kernel assertion,
new saturation, full integral basis, point census, original-tuple
exclusion or Beal verdict follows. The fixed complete outcome reaches
the task stop after full checking/review, before10:55UTC.

### Source applicability

#### T171 — natural coefficient lifts and joint quotient images

2026-09-20. Independent source/application verdict: **GO**, conditional
on the new complete finite certificates and full semantic verification.
The preflight and schema have been read. No target arithmetic, group
construction, point execution or count rerun was performed for this
audit. C151 is now an accepted premise; its earlier native-only status
is not the status used here. The prior E0 observations about possible
lifting behavior are not mathematical premises of this new packet.

##### Exact primary reuse

The application needs no new general theorem. It uses these exact
author versions, already live-opened/retrieved on2026-09-20; no new
download or current-literature assertion is made.

* [Michael Stoll, Arithmetic of Hyperelliptic Curves](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf),
  Bayreuth SS2019 lecture notes, screen version8 July2020,16:23.
  Definitions2.1–2.2 pp.5–6; Theorem4.12 pp.22–23; Corollary4.14
  p.24; Lemma4.20 p.28; Example4.5 p.19 and Lemma6.3 pp.39–40.
  These are the proper model, general Riemann–Roch/rational-divisor,
  pointed reduction and canonical-fiber locators. Their hypotheses
  include smoothness, geometric integrality, a rational basepoint and,
  for reduction, good reduction. They are applied through the accepted
  even-degree argument, not the later odd-degree-only Mumford theorem.
* [Davide Lombardo, Abelian varieties](https://people.dm.unipi.it/lombardo/Teaching/VarietaAbeliane1718/Notes.pdf),
  Luxembourg Summer School3–7 July2018 author notes: Chapter2
  Theorem6.1 p.48, Remark6.3/Example6.4 p.49 and Remark6.6 p.50.
  These underlie the inherited smooth genus-two counts/order formula.
* [J.S. Milne, Jacobian Varieties](https://www.jmilne.org/math/xnotes/JVs.pdf),
  corrected author PDF12 June2021, originally Arithmetic Geometry,
  Springer1986, ChapterVII: Theorem8.1 p.27 and following discussion
  p.28 underlie the inherited relative Jacobian and base change.

Printed/PDF pages agree. No separate journal status is asserted for
the lecture notes. The exact reuse paths below are under `artifacts/m2/`:

| Source bytes | SHA256 / live provenance |
| --- | --- |
| `t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a`; HTTP200 at09:15:48.225822UTC |
| `t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf` | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f`; HTTP200 at08:45:29.703587UTC |
| `t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486`; HTTP200 at08:45:30.816755UTC |

T169's `source-live-v1/retrieval.json` has SHA
`989e2bfb63c27fc369e8640d6db03908b93358b19cf242e374895ef2628f69d4`;
T168's corresponding provenance has SHA
`c9edb5b548a17b87e0a5051715353a9a3be516f0868185a5c185ac52fb9b981d`.
Accepted source-applicability memos bind URLs, versions, source bytes
and the exact model hypotheses. The new application below does not
transfer a numerical value to an uncomputed prime.

##### The natural coefficient square and the complete lift domain

C149/T168 proof Section5 proves, for EVERY M supported on2,3,5, that
the map induced by inclusion H into J(Q),

    i_M:H/MH -> J(Q)/MJ(Q),

is an isomorphism. Its domain has the ordered basis Di from C136.
This is a NATURAL inclusion map, not an arbitrary chosen isomorphism
between finite groups. Since120 divides360, the square

    H/360H  --i_360-->  J(Q)/360J(Q)
       |                     |
       v                     v
    H/120H  --i_120-->  J(Q)/120J(Q)

commutes: both composites send the class of h to the class of that
same h modulo120J(Q). Uniqueness under i_120 therefore identifies the
reduction of the mod360 coefficient with the coefficient in C151.
Compatibility with the analogous square modulo2 makes it even whenever
the Jacobian class lies in2J(Q). No integral basis of the whole J(Q)
is asserted or needed.

For each canonical lower vector k in the accepted K151 there are
EXACTLY27 lifts, k+120z with z in{0,1,2}³. They are distinct modulo360,
and every lift occurs, by coordinatewise division with remainder.
All have even coordinates between0 and359. Thus the complete domain
has216*27=5832 elements. The schema's index27j+9z1+3z2+z3 is a
bijection with this domain, once j uses accepted lower-bit ordering.
Its729-byte bitmap has no unused tail bits. Neither the cardinality216
alone nor a partial list can replace the exact accepted prior bitmap.

##### Accepted raw inputs versus the new obligations

At37, C150 provides the accepted whole primary groups, raw addition
tables, divisor columns and point projections. At47, C151 provides
the same data. At BOTH primes the old3-quotient used3G; T171 uses9G.
The new dG, cosets, coefficient maps and joint image must therefore be
rebuilt. Raw field equality against the accepted rows fixes the original
curve, recentering, signs and point correspondence. Alternative valid
generating witnesses may be used: they do not change the actual group.

The refined3-coordinate of a point must be coupled to that SAME point's
retained2/5-coordinates. Taking a new3-witness together with a different
old witness changes the set being certified. Accepted old A_p alone
does not specify the refined image; the retained raw point rows do.

C151 supplies good reduction, n1 and full Np at67/71. Their respective
accepted n1 are68/72, orders4428/5157 and primary orders(4,27,1)/(1,27,1).
Those count statements require no rerun. The actual groups and complete
point rows at67/71 are NEW obligations, independently checked from the
original equation and these orders. No primary structure, exponent or
new group-generation result is supplied by this audit. Order27 alone
does not distinguish C27, C9 x C3 and C3³.

The general C148/C150 inert-divisor proof applies at each prime after
checking its actual nonsquare center and graph transformations. The
proper substitution u=1/(X-r),v=Y/(X-r)³ carries the original I± to
A±=(0,±1), and div(u)=A++A−−m' identifies the degree-two baselines.
There is no Fp-point at the removed X=r fiber or at the new inert
infinity. Thus both OLD infinities are part of the complete transformed
affine list. The pointed class is [R'−A+]=[R'+A−−m'], including the
zero fiber atA+ and repeated ordinary support atA−. Branch support and
local lengths remain in scope. Accepted C142 gives the positive sign
2D1=[I−−I+]. The printed mixed-ordinate typo and C147's Q-only cover
bijection are not finite-field premises.

For G=Gp,ell, with c=Np/|G|, complete canonical distinct classes,
full closure, correct annihilation and cardinality certify the WHOLE
primary group by the accepted full Np. A proper subgroup generated
only by the Di is insufficient. Compute dG from every group element
and all quotient cosets, with d=8,9,5. Each G/dG is killed by d,
so its coefficient map depends only on coefficients modulo d. This
remains true with nontrivial9G; raw projected equality is then wrong.
The cofactor c is coprime to ell, kills other primary parts and maps
onto G; it need not be an idempotent. It must be applied to BOTH
divisor columns and point classes.

##### One global lift, followed by projection

Take ANY P in C(Q) with j(P) in2J(Q). The natural square gives its
unique even coefficient k' modulo360, whose lower vector belongs to
K151; hence k' is in the complete candidate domain L. Write

    j(P)−sum_i k'i Di=360Q,   Q in J(Q).

At each good p in{37,47,67,71}, pointed proper reduction identifies
red(j(P)) with [red(P)−red(I+)]. It applies to ALL rational points,
including denominators and specialization to infinity or branch points.
Multiplying by c_p,ell puts the right side in dell Gp,ell, since every
dell divides360. Consequently the projected divisor sum equals the
joint row belonging to red_p(P). A point may differ between residue
primes, but within a prime it supplies every primary coordinate; the
ONE global k' works at all primes.

For a fixed lower k the exact survivor condition is

    exists z in{0,1,2}³ such that FOR EVERY p the joint test(k+120z) passes.

It is not "for every p there exists some z_p". Projection must follow
intersection of the lift sets. A minimal generic falsifier is the pair
of conditions z1=0 and z1=1: each has a lift, but they have no common
lift. Recording EVERY one of the216 fibers, including empty fibers,
makes this quantifier distinction explicit. The tracked lower vectors
(0,24,72),(2,96,48) have the same status as all other candidates.

Known actual mod360 coefficients0 and(2,0,0) must survive, by the two
infinities and C142. Other lifts of those lower vectors need not. A
smaller lower projection excludes old coefficient choices; unchanged
projection with fewer lifts restricts higher digits. Both, and an
unchanged full candidate set, are completed bounded outcomes if ALL
finite records are complete. Missing rows, lifts or fibers is incomplete.

C146 transfers this necessity to EVERY actual class1 image under its
FULL signed nonzero primitive Fermat, rational-root and cubic-witness
hypotheses. No rational realization follows from retention. No point
census, source1080 coset statement or original-tuple exclusion follows.
The natural coefficient theorem at1080 is already accepted, but its
existence does not give point-coset coverage at that modulus.

##### Current accepted bindings and scope limits

Paths below are under `artifacts/m2/`. Hashes were read locally for this
audit. Root's input pins bind these accepted mathematical inputs; hashes
identify bytes, while their accepted proofs supply the mathematical
meaning.

| Input | SHA256 |
| --- | --- |
| `t162-first-sextic-abel-cover-v1/proof.md` | `9738d2393754e53680da29c46c3db9c3eba6cc7d1f36ee026d15fb291f0eb991` |
| `t162-first-sextic-abel-cover-v1/verification.md` | `e95f39ca196e32e8e89d55a4a175326159803b7d21a82a6c7106a96a3ff0404f` |
| `t165-class1-zero-label-v1/proof.md` | `5f20fcdc7ad3ed4f64de06aa26363da8ee950cf53fdced1f74c9a9d25207eac7` |
| `t165-class1-zero-label-v1/verification.md` | `e9bb03e7bdc73ade625170dd0db6b480fa70802dc848570770009b03a1c317d4` |
| `t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `t167-first-sextic-three-saturation-v1/verification.md` | `f8cfe4bab439eadaf1a13598c930138e3d545113031fa4d4da703353dbf71de3` |
| `t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `t168-first-sextic-five-saturation-v1/verification.md` | `c3fecaae0b06d131311b2d708e05931d5288fe7b957dc9c6242a47c2d98c966b` |
| `t169-first-sextic-mixed120-sieve-v1/proof.md` | `e67e65adf1c0734a04235b1723cd0f5f2d733657c1b61ed8731060019718b34c` |
| `t169-first-sextic-mixed120-sieve-v1/verification.md` | `ecb06fb35b1ead151970146fc795957155e3b7e2af88dc182e008274e3397783` |
| `t169-first-sextic-mixed120-sieve-v1/source-applicability.md` | `285760cfdcdb373fe3fbd07e2b3ab03b0e630fe766d88fbc65cfa5ed41f68da3` |
| `t169-first-sextic-mixed120-sieve-v1/runs/canonical-v2/certificate.json` | `d8eb1bd66ea321352b3624b7e6db62b5a9aa6b95b6f1af42d221ac3891bdf3c5` |
| `t170-first-sextic-new-prime-sieve-v1/proof.md` | `757b4dde8300c96a38fd9aa76794d0c9a653357c81c78edc0842d542768497e1` |
| `t170-first-sextic-new-prime-sieve-v1/verification.md` | `95a3b1c18c427a7445f02fb8bdcca7f7cce53ae9397b252ae7c6e18d5b99ff9f` |
| `t170-first-sextic-new-prime-sieve-v1/source-applicability.md` | `a82dffeec54002dbee73fbdcb7563444fe1c89f874d0b6fe89a0b7b88e813ca0` |
| `t170-first-sextic-new-prime-sieve-v1/runs/canonical-v1/counts.json` | `b34b79af60da663313e3c2735cd9b9cfe89afa625690e1315c89cb42e48a9ff7` |
| `t170-first-sextic-new-prime-sieve-v1/runs/canonical-v1/certificate.json` | `a25c785731ed990673d96ec42b2cf8b47dbe901247b2b08ba910aac8238830e9` |

Dependency graph: C149 natural coefficients + accepted C151 lower set
-> complete5832-vector domain; accepted counts/good models + C148/C150
canonical pointed arithmetic -> inherited raw rows and NEW67/71 groups;
complete new joint quotients + common intersection -> K360 and all216
fibers; C146 -> application to all actual images. The new information
is refined same-point compatibility and previously uncomputed images,
not another count or a renamed source theorem.

Further falsifiers are omitted/duplicated candidates or empty fibers,
confusing candidate ordering with global lexicographic ordering,
source counts used on a different model, wrong Abel sign/basepoint,
omitted infinities/branches/jets, proper subgroups and raw equality
instead of quotient equality. Each blocks the affected application or
certificate. Operational failure stops only that attempt and permits
repair inside the fixed scope/deadline. No automatic extra prime,
modulus, height search, local5 premise or E4/E5 conclusion is authorized
by this memo.

Source-application scores1–5: value5, tractability5, verifiability5,
information gain4, cost1, epistemic risk2 (higher cost/risk is worse).
No source blocker is found. Numerical survivor/fiber results remain
entirely subject to the new arithmetic and full universal review.

<a id="s172"></a>

## 172. First sextic mod720 lifts

Statements and finite conclusions

**C153.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q the smooth projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- its rational infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let Di=[graph(Ui,Vi)-m] for the ordered pairs (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3. Let K360 be the exact accepted620-element set of C152, bound by canonical certificate SHA256 42c4604147a80356ec85c856bf290f10193ccf477b3386064fcd4263d9fa4f38, in its accepted candidate order k_j; let K151 be its ordered216-element reduction modulo120. Let L={k+360z:k inK360,z in{0,1}^3}, using canonical even coordinates0..719; |L|=4960 and index=8j+4z1+2z2+z3. Fix R={37,43,53}. At every p inR, with accepted good reduction and full order Np, let Gp,ell be the WHOLE ell-primary subgroup of J(Fp), cp,ell=Np/|Gp,ell|, (d2,d3,d5)=(16,9,5), and Qp,ell=Gp,ell/(dell*Gp,ell). Let Ap be the joint tuples (cp,ell*[P0-red_p(I+)])_ell in the ordered product of these quotients, with the SAME P0 ranging over the complete smooth C_p(Fp). Define Lp={k' inL:(sum_i k'i*cp,ell*red_p(Di))_ell inAp}, and K720=intersection_{p inR}Lp. The complete records (p,n1,Np,primary sizes,quotient sizes,|Ap|,|Lp|) are (37,38,1440,(32,9,5),(32,9,5),38,2480),(43,44,1920,(128,3,5),(64,3,5),43,2480),(53,54,2752,(64,1,1),(64,1,1),27,2208). At43 the subgroup16Gp,2 has size2. K720 has552 vectors and contains the exact vectors(0,0,0),(2,0,0) modulo720. Its reduction modulo360 has276 elements; among ALL620 parent fibers344 are empty and276 have2 lifts. Its reduction modulo120 has94 elements; among ALL216 aggregate fibers122 are empty,32 have4 lifts,40 have6 lifts,20 have8 lifts and2 have12 lifts. Aggregate counts count720 vectors, not nonempty360 fibers. The lower120 base(0,24,72) has parent indices[4,5,6,7] and candidate indices[32,35,45,46,48,51,57,58]; base(2,96,48) has parent indices[28,29,30,31] and candidate indices[224,227,237,238,244,247,249,250]. Using accepted C149 and C152, for EVERY P inC(Q) with j(P) in2J(Q), its unique ordered coefficient k' modulo720 satisfying j(P)-sum_i k'iDi in720J(Q) belongs to K720, and its lower coefficients belong to those exact276- and94-element projections, with no height, denominator, integrality, sign or affine restriction. In particular EVERY actual first-sextic image under ALL hypotheses of C146 satisfies these necessary conditions. The SAME higher vector is required at every prime; both projections occur only after intersection. Retention alone asserts no rational realization, and no rational-point census, full integral basis, source modulo1080 coset coverage, original Fermat/root exclusion or Beal resolution is asserted.

### Proof

#### T172 — complete binary lifts and universal necessity modulo 720

2026-09-20. Full working-proof target E1. Exact statement: statement.txt.
The numerical conclusions require independent finite verification and
the final whole-statement review recorded in verification.md. Native
results and E0 next-step planning alone are not accepted premises.

##### 1. Entire coefficient domain and natural maps

Use the original first sextic, signed ordered Di and j(P)=[P-I+] of
C134/C152. C136 gives H free on these three generators. Current
C141/P87, C148 and C149 give finite index prime to30. C149 supplies
the NATURAL inclusion-induced isomorphism H/MH -> J(Q)/MJ(Q) for
every M=2^a3^b5^c, in particular720,360,120,2. H is not asserted to
be the full integral Mordell-Weil group.

For N dividing M, both paths in the quotient square send the same
h inH to its class modulo NJ(Q), so the square commutes. Unique
ordered coefficients therefore agree under reduction720->360->120->2.
If j(P) is in2J(Q), its coefficient modulo2 is zero, and all higher
coordinates are even. Accepted C152 puts its modulo360 coefficient
in the exact620-element set K360 fixed by the statement's input hash.

Each canonical k inK360 has precisely eight canonical lifts k+360z
modulo720 with z in{0,1}³. Division with remainder proves uniqueness
and exhaustiveness. Different lower k give disjoint lift sets. Thus
the full inverse image L has620*8=4960 even triples in0..719.
Use the accepted C152 candidate order k_j, then lexicographic z;
index8j+4z1+2z2+z3 is bijective onto0..4959. The bitmap has620 bytes,
no unused tail bits, least-significant bit first. This ordering is
not global lexicographic order and cannot be replaced by sorting k.

##### 2. Good reduction and pointed geometry

The fixed primes are R={37,43,53}. Accepted C150/C152 supply the
good models, whole orders and raw rows at37/43. Accepted C151 supplies
the good model and full counts at53, including n2=2694 and
N53=(54²+2694)/2-53=2752. No extension-field count is repeated.

|p|n1=#C(Fp)|Np=#J(Fp)|whole primary orders2,3,5|
|---|---:|---:|---|
|37|38|1440|(32,9,5)|
|43|44|1920|(128,3,5)|
|53|54|2752|(64,1,1)|

These refer to the entire smooth proper genus-two curve and whole
Jacobian, not the subgroup observed from Di. At each p the actual
squarefreeness and full base-field point list are also checked.

At the least r with f(r) nonsquare, u=1/(X-r),v=Y/(X-r)^3 is an
invertible change of proper smooth model. The old infinities become
A±=(0,±1). The new infinity fiber m' is inert and
div(u)=A++A--m', preserving the old degree-two baseline m=I++I-.
No Fp point is lost at X=r or new infinity. Every original affine
point and both original infinities occur in the complete transformed
affine list; the three lists contain136 point rows in total.

The signed graph transformations
Ui'=u²Ui(r+1/u)/Ui(r), Vi'=u³Vi(r+1/u) modUi'
preserve lengths. Original denominators2,3 are units. A zero of Ui(r)
would force f(r)=Vi(r)², contradicting the chosen center. The accepted
inert Riemann-Roch/canonical-fiber argument of C148/C150 gives the
meaning and canonical equality of quadratic divisor representatives,
with(1,0) representing zero. Mixed and repeated support remain included.

The actual Abel class is [R'-A+]=[R'+A--m'], including the zero
case at A+ and ordinary double support at A-. The positive relation
2D1=[I--I+] and corrected D3 split through(1/2,245/8),(3,65) fix
the signs. No older printed ordinate/baseline error is imported.
The source memo binds primary versions and proper reduction hypotheses.

##### 3. Whole primary groups and refined joint images

For ell=2,3,5 let G be the WHOLE ell-primary group and c=Np/|G|.
Multiplication by c kills other primary parts and maps onto G. It
need not be idempotent; it is applied consistently to Di and points.
Canonical distinctness, all-pairs closure, annihilation and cardinality
equal to the full primary part of accepted Np certify G. Merely
generating a subgroup with the supplied Di would be insufficient.

At37 and43 the accepted raw geometry, whole groups, tables and actual
divisor/point projections must agree exactly. The native producer
reconstructs those classes in Sage; the independent checker verifies
every finite row. Quotient fields and joint images are rebuilt.
The choice of generating witnesses is not invariant; valid alternative
witnesses are allowed after their projections and full span are checked.

At53 the whole group of order64 and all54 pointed rows are new.
The new group cap64 is separate from the accepted order128 group
at43. No group exponent is inferred from its cardinality.

For(d2,d3,d5)=(16,9,5), compute dG from EVERY element and all quotient
cosets. The coefficient maps have d³ entries since G/dG is killed by d.
The identity need not have index0. The complete computation checks
21646 addition-table entries and14850 coefficient-map entries.

|p|quotient sizes2,3,5|dG sizes2,3,5|card(Ap)|card(Lp)|
|---|---|---|---:|---:|
|37|(32,9,5)|(1,1,1)|38|2480|
|43|(64,3,5)|(2,1,1)|43|2480|
|53|(64,1,1)|(1,1,1)|27|2208|

In particular16G at43 has size2. Raw group equality would impose the
wrong condition there. At53 the zero16G is a computed result, not
an assumption from order64. Ap uses a SINGLE complete proper point
for all its primary coordinates. Refining the2-coordinate at37/43
does not permit combining it with another point's3/5 coordinates.
The same definition applies at53 when two components are trivial.

##### 4. Common lifts and both complete projection levels

Test EVERY k' inL against every Ap and intersect on that SAME k'.
The exact K720 contains552 vectors, removing4408 of the4960
candidates. Both its complete620-byte bitmap and candidate-ordered
list are independently reconstructed.

Projection to modulo360 is performed AFTER intersection. Of all620
explicit fibers,344 are empty and276 have exactly2 lifts. Thus the
projection K360' has276 vectors, excluding344 earlier possibilities.
Empty records are retained. Known exact720 vectors0,(2,0,0) survive
by the two infinities; their other binary lifts need not.

For every one of the216 accepted modulo120 bases b, the aggregate
record contains all increasing parent indices j with nonempty fiber
and k_j mod120=b, and all increasing surviving candidate indices
8j+s over those parents. Its count is the number of720 vectors,
not the number of nonempty360 fibers. The complete distribution is:

|aggregate fiber size|number of modulo120 bases|
|---:|---:|
|0|122|
|4|32|
|6|40|
|8|20|
|12|2|

These records sum to216 bases and552 candidate vectors. The induced
modulo120 projection has94 elements, excluding122 of the earlier216.
Both tracked bases remain: (0,24,72) has parent indices[4,5,6,7]
and candidate indices[32,35,45,46,48,51,57,58]; (2,96,48) has parent
indices[28,29,30,31] and candidate indices[224,227,237,238,244,247,249,250].
Each has8 higher vectors. Retention alone asserts no rational realization.

Separate local existence of some binary vector is insufficient:
z1=0 and z1=1 are individually soluble but have empty common fiber.
Hence neither projection may precede the common higher-vector
intersection. Generic fixtures and target mutations check this issue,
as well as omitted empty fibers and aggregate count confusion.

##### 5. Universal necessity and actual-image application

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives its unique even
coefficient k' modulo720, whose reduction is in acceptedK360, so
k' inL. There is Q inJ(Q) with

    j(P)-sum_i k'iDi=720Q.

At every p inR, good proper pointed reduction gives
red(j(P))=[red(P)-red(I+)]. It is defined for all rational points,
including arbitrary denominators and specialization to infinity or
branch support. Multiply by c. Since c*red(Q) lies inG and d|720,
the right side lies in dG. Thus the coefficient tuple in each product
quotient is that of the SAME red(P). The SAME global k', hence the
SAME binary z relative to its lower coefficient, passes every prime.
Consequently k' inK720, its modulo360 reduction inK360', and its
modulo120 reduction in the exact94-element projection. This is a
necessary condition with no height, integrality, sign or affine bound.

For C146 retain EVERY signed nonzero coprime integral x,y,z with
x^5+y^3=z^7, EVERY rational r with
15r^7-35r^6+21r^5=x^5/z^7, w=rz, theta²+theta+9=0 and
beta=(z²+wz-3w²)-w(z+w)theta; EVERY rational pair(u,v) not both zero
with beta=(u+vtheta)^3. C146 gives uv!=0 and
P=(u/v,((z+w)²+3w²)/v³) on the original C with j(P) in2J(Q).
Every such actual image therefore satisfies the present condition.
Points satisfying only some local tests are not asserted to be images.

##### 6. Evidence boundary and fixed stop

The full claim is E1: accepted universal premises, this precise working
proof, new independent finite arithmetic and whole-statement semantic
review. Finite independence does not reprove all geometric/index/source
premises and is not fullE3. No new saturation, integral full basis,
source modulo1080 coset coverage, local5 formal-kernel theorem, rational
point census, original Fermat/root exclusion or Beal verdict follows.
The task stops on this complete contract or an exact incomplete outcome
at11:25UTC; no automatic prime/modulus expansion is allowed.

### Source applicability

#### T172 — natural binary lifts and complete joint quotients

2026-09-20. Independent source/premise verdict: **GO**, conditional on
complete new finite verification and review of the entire universal
statement. The current preflight/schema and accepted C152 proof/index
have been read. No target arithmetic, new group/point execution, count
rerun or new numerical conclusion was performed for this audit.

##### Reused primary versions and exact source inventory

The general source contracts are unchanged. Reuse the exact primary
versions live-checked and retrieved TODAY; no new download or claim
about the current literature frontier is needed.

* [Michael Stoll, Arithmetic of Hyperelliptic Curves](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf),
  Bayreuth SS2019 lecture notes, screen version8 July2020,16:23,
  46 pages: Definitions2.1–2.2 pp.5–6; Theorem4.12 pp.22–23 and
  Corollary4.14 p.24; Lemma4.20 p.28; Example4.5 p.19 and Lemma6.3
  pp.39–40. These supply the proper model, general rational-divisor/
  Riemann–Roch facts, pointed good reduction and canonical fiber.
* [Davide Lombardo, Abelian varieties](https://people.dm.unipi.it/lombardo/Teaching/VarietaAbeliane1718/Notes.pdf),
  Luxembourg Summer School3–7 July2018 author notes: Chapter2
  Theorem6.1 p.48, Remark6.3/Example6.4 p.49 and Remark6.6 p.50.
  These underlie the already accepted complete genus-two counts/order.
* [J.S. Milne, Jacobian Varieties](https://www.jmilne.org/math/xnotes/JVs.pdf),
  corrected author PDF12 June2021; original Arithmetic Geometry,
  Springer1986, ChapterVII: Theorem8.1 p.27 and following discussion
  p.28 underlie the accepted smooth relative Jacobian and base change.

Printed/PDF pagination agrees. The hypotheses are smooth projective
geometrically integral curves, a rational basepoint for pointed maps,
and good reduction for the reduction diagram. The accepted two-chart
families and infinity sections meet them. The even-degree representation
argument is C148/C150's general derivation; no odd-degree-only Mumford
theorem or printed mixed-ordinate typo is imported.

All source paths below are under `artifacts/m2/`; bytes were rehashed
locally for this audit. HTTP retrieval metadata is inherited explicitly.

| Reused file | SHA256 / provenance |
| --- | --- |
| `t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a`; HTTP200,2026-09-20 09:15:48.225822UTC |
| `t169-first-sextic-mixed120-sieve-v1/source-live-v1/retrieval.json` | `989e2bfb63c27fc369e8640d6db03908b93358b19cf242e374895ef2628f69d4` |
| `t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf` | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f`; HTTP200,2026-09-20 08:45:29.703587UTC |
| `t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486`; HTTP200,2026-09-20 08:45:30.816755UTC |
| `t168-first-sextic-five-saturation-v1/source-live-v1/retrieval.json` | `c9edb5b548a17b87e0a5051715353a9a3be516f0868185a5c185ac52fb9b981d` |

##### The natural coefficient tower

C149/T168 proof Section5 supplies the inclusion-induced isomorphism
i_M:H/MH -> J(Q)/MJ(Q) for EVERY M supported on2,3,5. Its ordered
coordinates are the accepted free basis Di of H, not an asserted
integral basis of the entire J(Q).

For N dividing M, the square consisting of i_M,i_N and the quotient
maps commutes: both paths send h inH to the class of that SAME h
modulo NJ(Q). Apply this successively to

    720 -> 360 -> 120 -> 2.

Uniqueness identifies the reduction of a mod720 coefficient with the
accepted coefficient at each lower level. If j(P) is in2J(Q), its
coefficient modulo2 is zero, so every higher coefficient is even.
C152 then puts the mod360 vector in its exact620-element set.

Each canonical k in that set has exactly eight distinct lifts
k+360z modulo720, z in{0,1}³. Division with remainder proves both
exhaustiveness and uniqueness. Distinct lower vectors have disjoint
lift sets. Thus the prescribed L is the ENTIRE4960-element inverse
image, with even coordinates0..719. The ordering is the accepted
C152 candidate ordering followed by binary z, not global lexicographic
ordering. Index8j+4z1+2z2+z3 is bijective; its bitmap has620 bytes and
no unused bits. Cardinalities alone do not identify the prior set.

##### Actual groups, full point images and the new quotients

At37 the accepted C152 raw group/point rows are premises; at43 they
come from C150 canonical-v2. Their precise raw geometry, groups,
addition tables and divisor/point projections must match the accepted
inputs. New quotient fields, coefficient maps and joint images must
be rebuilt. A different valid generating witness is allowed; the
choice of generators does not define the actual group.

At53, C151 supplies the accepted good original model and complete
counts n1=54,n2=2694,N53=2752, with whole primary orders(64,1,1).
The new obligations are the WHOLE2-primary group and ALL54 pointed
rows, with trivial3/5 components. No primary structure, exponent,
quotient cardinality or survivor count at53 is asserted here.

The C148/C150/C152 proper recentering argument applies after its
actual finite hypotheses are checked. The invertible substitution
u=1/(X-r),v=Y/(X-r)³ at a certified nonsquare center sends I± to
A±=(0,±1). Its new infinity fiber m' is inert and
div(u)=A++A−−m'. No rational point occurs at the removed X=r fiber
or the new infinity. Hence ALL original affine points plus BOTH old
infinities biject onto the complete transformed affine list.

The signed graph transformation preserves local lengths; original
denominators are units and Ui(r) is a unit by the nonsquare condition.
Finite branches and ordinary repeated support are included. The Abel
class is [R'−A+]=[R'+A−−m'], including the zero fiber atA+ and double
ordinary support atA−. Accepted C142 fixes the positive relation
2D1=[I−−I+]. Neither C147's Q-only cover nor an affine-integrality
restriction is introduced.

For ell=2,3,5, put G=J(Fp)[ell^infinity] and c=Np/|G|. The full
accepted Np, canonical distinctness, closure, correct annihilation and
full cardinality certify G. A proper subgroup generated by the Di is
insufficient. The map[c] kills other primary parts and maps onto G;
it need not be idempotent. Use it on both point classes and Di.

Compute dell G from EVERY element and all quotient cosets, with
(d2,d3,d5)=(16,9,5). These quotients are killed by dell, so the
coefficient maps have well-defined domains modulo dell. Whole group
order does not determine exponent; nontrivial16G is allowed. Inherited
groups retain their accepted sizes, independently of the new-size cap.
Raw equality in G cannot replace equality in G/dell G.

At37/43 the refined2-coordinate must come from the SAME complete
point as its3/5-coordinates. At53 the same definition applies even
with two trivial components. A product of separately attainable
coordinates is not the required joint Abel image.

##### Universal necessity and simultaneous fibers

Take ANY P in C(Q) with j(P) in2J(Q). The natural tower gives its
unique even k' inL and some Q inJ(Q) such that

    j(P)−sum_i k'iDi=720Q.

At each good prime in{37,43,53}, proper pointed reduction gives
red(j(P))=[red(P)−red(I+)], including arbitrary denominators and
specialization to infinity or a branch. Multiply by c_p,ell. Because
dell divides720 and c_p,ell*red(Q) lies in the WHOLE primary G,
the difference lies in dell G. Thus the tuple of coefficient sums
is the row of the SAME red_p(P). This ONE global k' passes every
prime, giving the proposed universal K720 necessity.

For a fixed lower vector, the logical condition is EXISTS a binary
z such that ALL prime tests pass. It is not a separate existential
z_p at each prime. Intersect the complete lift sets BEFORE taking
any lower projection. Two requirements z1=0 and z1=1 are the smallest
generic warning: separately soluble, jointly impossible.

All620 mod360 fibers and all216 mod120 aggregate fibers must be
present, even if empty. Aggregate counts count surviving mod720
candidates, not merely nonempty mod360 fibers; their sum is the total
survivor count. The two tracked mod120 vectors receive no special
existence status. The exact actual mod720 vectors0,(2,0,0) must survive
by I±; their other lifts need not.

For the C146 application retain its FULL domain: signed nonzero
coprime integers x,y,z with x^5+y^3=z^7; rational r with
15r^7−35r^6+21r^5=x^5/z^7; w=rz, theta²+theta+9=0 and
beta=(z²+wz−3w²)−w(z+w)theta; EVERY rational pair(u,v) not both zero
with beta=(u+vtheta)³. C146 ensures uv!=0 and gives
P=(u/v,((z+w)²+3w²)/v³) on this original C with j(P) in2J(Q).
The same necessity therefore applies to every such image. Arbitrary
points satisfying only some local necessary conditions are not thereby
asserted to be actual images.

##### Current accepted binding inventory

All paths are under `artifacts/m2/`; these exact bytes were rehashed.
The root's pins bind the full accepted dependency set. The source
inventory above is separate from mathematical acceptance.

| Accepted input | SHA256 |
| --- | --- |
| `t162-first-sextic-abel-cover-v1/proof.md` | `9738d2393754e53680da29c46c3db9c3eba6cc7d1f36ee026d15fb291f0eb991` |
| `t162-first-sextic-abel-cover-v1/verification.md` | `e95f39ca196e32e8e89d55a4a175326159803b7d21a82a6c7106a96a3ff0404f` |
| `t165-class1-zero-label-v1/proof.md` | `5f20fcdc7ad3ed4f64de06aa26363da8ee950cf53fdced1f74c9a9d25207eac7` |
| `t165-class1-zero-label-v1/verification.md` | `e9bb03e7bdc73ade625170dd0db6b480fa70802dc848570770009b03a1c317d4` |
| `t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `t167-first-sextic-three-saturation-v1/verification.md` | `f8cfe4bab439eadaf1a13598c930138e3d545113031fa4d4da703353dbf71de3` |
| `t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `t168-first-sextic-five-saturation-v1/verification.md` | `c3fecaae0b06d131311b2d708e05931d5288fe7b957dc9c6242a47c2d98c966b` |
| `t169-first-sextic-mixed120-sieve-v1/proof.md` | `e67e65adf1c0734a04235b1723cd0f5f2d733657c1b61ed8731060019718b34c` |
| `t169-first-sextic-mixed120-sieve-v1/verification.md` | `ecb06fb35b1ead151970146fc795957155e3b7e2af88dc182e008274e3397783` |
| `t169-first-sextic-mixed120-sieve-v1/runs/canonical-v2/certificate.json` | `d8eb1bd66ea321352b3624b7e6db62b5a9aa6b95b6f1af42d221ac3891bdf3c5` |
| `t170-first-sextic-new-prime-sieve-v1/proof.md` | `757b4dde8300c96a38fd9aa76794d0c9a653357c81c78edc0842d542768497e1` |
| `t170-first-sextic-new-prime-sieve-v1/verification.md` | `95a3b1c18c427a7445f02fb8bdcca7f7cce53ae9397b252ae7c6e18d5b99ff9f` |
| `t170-first-sextic-new-prime-sieve-v1/runs/canonical-v1/counts.json` | `b34b79af60da663313e3c2735cd9b9cfe89afa625690e1315c89cb42e48a9ff7` |
| `t171-first-sextic-mod360-lifts-v1/proof.md` | `0a5acf471f073758b5f7ef2c42eca4f6573fa3592408f537703055a8f02955fd` |
| `t171-first-sextic-mod360-lifts-v1/verification.md` | `c483f6aecd9cb9d2e5d1951ae53362885e1a5a8c5ba0d81c434251417632b838` |
| `t171-first-sextic-mod360-lifts-v1/source-applicability.md` | `81eedbb7d8314cb5b6799bd827583c0da3b1497b281fb377735cf01d118638fd` |
| `t171-first-sextic-mod360-lifts-v1/runs/canonical-v1/certificate.json` | `42c4604147a80356ec85c856bf290f10193ccf477b3386064fcd4263d9fa4f38` |

Dependency graph: C149 natural coefficient tower + C152 exact prior
set -> complete4960 binary lifts; accepted good models/counts +
C148/C150/C152 divisor proof -> inherited37/43 raw rows and NEW53
groups/points; new full joint quotients + simultaneous intersection
-> K720 and complete lower fibers; C146 -> every actual-image case.
The new arithmetic extends the2-primary point information. The proof
mechanism overlaps C152 and does not create a new general theorem.

Main falsifiers are omitted/duplicate lifts or empty fibers, wrong
accepted ordering, early projection, different local digits or primary
point witnesses, raw equality instead of quotient equality, a proper
generated subgroup, a sign/basepoint error or missing infinity/branch/
repeated support. Unchanged full domain or unchanged lower projection
can be a completed bounded outcome; missing required records cannot.
Operational failure stops only its attempt and permits a repaired
attempt within the fixed scope/deadline.

Full E1 needs the accepted universal premises, new independent finite
arithmetic and review of the ENTIRE argument. A finite checker does
not independently reprove all geometry/index premises and is not full
E3. No retained vector is thereby realized. No full integral basis,
source1080 point-coset theorem, local5 whole-quotient/formal-kernel
claim, rational-point census, original-tuple exclusion or Beal verdict
is imported. Source/application scores1–5: value5, tractability5,
verifiability5, information4, cost1, epistemic risk2; higher cost/risk
is worse. No source blocker was found.

<a id="s173"></a>

## 173. First sextic new prime720 sieve

Statements and finite conclusions

**C154.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q the smooth projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- the rational infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let Di=[graph(Ui,Vi)-m] in the ordered signed pairs (U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245), (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3. Let K153 be the exact accepted552-element coefficient set modulo720, bound by C153 canonical certificate SHA256 b633e7cdcb71694afb2abc227b03a0ce31a1797408119f0c37eb8257932efe47, in its accepted candidate order; retain its original620 modulo360 parents and216 modulo120 bases. Fix B={73,79,83,89,97,101,103,107}. Every displayed monic sextic reduction at p inB is squarefree. The complete records (p,n1=#C(Fp),n2=#C(Fp^2),Np=#J(Fp),whole primary sizes2,3,5) are (73,89,5401,6588,(4,27,1)),(79,75,6109,5788,(4,1,1)),(83,84,7060,6975,(1,9,25)),(89,96,7780,8409,(1,3,1)),(97,98,9316,9363,(1,3,1)),(101,114,10144,11469,(1,3,1)),(103,104,10798,10704,(16,3,1)),(107,132,11472,14341,(1,1,1)); each n1 and n2 includes both original infinities and Np=(n1^2+n2)/2-p. Therefore the EXACT selected set S={p inB:5 divides Np and each2/3/5 primary order<=128} is {83}. For p inS let Gp,ell be the WHOLE ell-primary subgroup of J(Fp), cp,ell=Np/|Gp,ell|, (d2,d3,d5)=(16,9,5), and Qp,ell=Gp,ell/(dell*Gp,ell). Let Ap consist of the joint tuples (cp,ell*[R-red_p(I+)])_ell in the ordered product of these quotients, using the SAME R over all C_p(Fp). At83 the quotient sizes are(1,9,5), the subgroup dG sizes are(1,1,5), and |A83|=36. Define Knew={k inK153:(sum_i ki*cp,ell*red_p(Di))_ell lies inAp for EVERY p inS}. Its exact cardinality is496, excluding56 prior720 vectors, and it contains(0,0,0),(2,0,0). Its modulo360 projection has248 vectors, excluding28 of C153's276; among ALL620 inherited parent fibers372 are empty and248 have2 lifts. Its modulo120 projection has86 vectors, excluding8 of C153's94; among ALL216 aggregate fibers130 are empty,32 have4 lifts,36 have6,16 have8 and2 have12. Aggregate counts count720 vectors, not nonempty360 fibers. Compact decisions use all552 accepted indices; the recovered620-byte bitmap and aggregate indices use the ORIGINAL4960 domain8j+4z1+2z2+z3. The lower120 base(0,24,72) retains parent indices[4,5,6,7] and original candidate indices[32,35,45,46,48,51,57,58]; base(2,96,48) retains[28,29,30,31] and[224,227,237,238,244,247,249,250]. Using accepted C149 and C153, for EVERY P inC(Q) with j(P) in2J(Q), its unique natural ordered coefficient k modulo720 belongs to Knew, and its reductions belong to these exact248- and86-element projections, with no height, denominator, integrality, sign or affine restriction. In particular EVERY actual first-sextic image under ALL hypotheses of C146 satisfies these necessary conditions. The SAME point supplies primary components and the SAME coefficient passes all selected primes; both projections are formed only after intersection. Retention alone asserts no rational realization; no full integral basis, source modulo1080 coset coverage, new local5 formal-kernel theorem, rational-point census, original Fermat/root exclusion or Beal resolution is asserted.

### Proof

#### T173 — new-prime necessary conditions at modulus 720

2026-09-20. Full working-proof target E1. Exact statement: statement.txt.
Numerical claims require complete independent count/group checking and
the final whole-statement review recorded in verification.md. Native
reference results or E0 next-step proposals alone are not accepted.

##### 1. Exact global prior and coefficient indexing

Keep the original first sextic, signed ordered Di, I±, m and j(P)
of C134/C153. C136 gives H free on these generators. Current C141/P87,
C148 and C149 give finite index coprime to30 and the NATURAL inclusion
isomorphism H/MH -> J(Q)/MJ(Q) for every M=2^a3^b5^c.
The maps commute under reduction of the modulus: both routes send
the same h inH to its lower quotient class. H need not equal J(Q).

C153 therefore places the unique even modulo720 coefficient of EVERY
P inC(Q) with j(P) in2J(Q) in its exact552-vector set K153.
The accepted certificate supplies the620 earlier parents k_j modulo360
and216 earlier bases modulo120, together with the620-byte bitmap
on all4960 triples k_j+360z, z in{0,1}³. Decode every bit in the
accepted order8j+4z1+2z2+z3 to obtain the552 vectors. They are not
globally lexicographically ordered. Their compact indices0..551 and
original indices0..4959 are different domains.

This task tests each of those552 vectors with no new lifts. It returns
a69-byte compact bitmap and its recovered620-byte original bitmap.
The injection is derived from the ENTIRE accepted bitmap, preserving
the increasing original indices; it is not inferred from the new
survivor count. Fibers use original indices, including every empty
record among620 parents and216 aggregates.

##### 2. Complete new counts and fixed selection

The fixed set before arithmetic is
B={73,79,83,89,97,101,103,107}. At each p, the exact monic
gcd(fbar,fbar') is1. Since p is odd and fbar is monic squarefree
of degree6, the two affine charts give a smooth proper genus-two
model with both rational infinity sections. No singular model is
used for a Jacobian order assertion.

Choose the least positive nonsquare d modulo p. Then t²−d is
irreducible and pairs a+bt, a,b inFp, enumerate Fp² exactly.
For each abscissa in each field, a zero ordinate square contributes
one point, a nonzero square two and a nonsquare none. Add BOTH
original infinities over BOTH fields. The producer uses exact Euler
characters; the independent checker builds its own complete square
frequency tables, also checking zeros and the extension arithmetic.

Write s1=sum alpha_i and s2=sum alpha_i² for the four Frobenius
roots. The genus-two zeta identities give n1=p+1−s1,
n2=p²+1−s2, a2=(s1²−s2)/2 and
N=1−s1+a2−p*s1+p²=(n1²+n2)/2−p.
These apply to the WHOLE Jacobian of each smooth proper reduction.
Exact source hypotheses/locators are bound in source-applicability.md.

|p|n1|n2|N|factorization ofN|whole primary sizes2,3,5|selected|
|---|---:|---:|---:|---|---|---|
|73|89|5401|6588|2²*3³*61|(4,27,1)|no|
|79|75|6109|5788|2²*1447|(4,1,1)|no|
|83|84|7060|6975|3²*5²*31|(1,9,25)|yes|
|89|96|7780|8409|3*2803|(1,3,1)|no|
|97|98|9316|9363|3*3121|(1,3,1)|no|
|101|114|10144|11469|3*3823|(1,3,1)|no|
|103|104|10798|10704|2⁴*3*223|(16,3,1)|no|
|107|132|11472|14341|14341|(1,1,1)|no|

All8 rows are retained, including ineligible ones. Selection was fixed
as good-model p with5|N and EACH whole2/3/5 primary order<=128;
thus S={83}. No favorable survivor count or exponent was predicted.
The contract also covers emptyS, which would keep allK153.

##### 3. New proper point image and whole groups at83

At the least r with f(r) nonsquare, u=1/(X−r),v=Y/(X−r)³ is an
invertible proper change to an inert even-degree model. The old
infinities become A±=(0,±1); the new infinity fiber m' is inert and
div(u)=A++A−−m', preserving the original baseline m=I++I−.
There is no Fp point at the removed old fiber or at the new infinity.
The full transformed affine list therefore contains ALL84 proper points.

The graph substitutions
Ui'=u²Ui(r+1/u)/Ui(r), Vi'=u³Vi(r+1/u) modUi'
preserve lengths, signs and divisor classes. Denominators2,3 are units;
Ui(r) cannot vanish because that would force f(r)=Vi(r)².
The accepted inert Riemann–Roch/canonical-fiber argument in C148
identifies canonical quadratic pairs with actual Jacobian classes.
Ordinary repeated support and branch support remain included.

The actual Abel class is [R'−A+]=[R'+A−−m']; the A+ case is zero
and the A− case includes double support. The positive relation
2D1=[I−−I+] and corrected D3 split at(1/2,245/8),(3,65) fix the signs.
No old printed ordinate error, odd-degree-only representation theorem
or unproved C147 finite-field transfer is imported.

For each ell=2,3,5 let G be the WHOLE primary subgroup and c=N/|G|.
Multiplication by c kills the other primary parts and maps ontoG;
it need not be idempotent. It is applied consistently to points and Di.
Distinct canonical classes, all-pairs closure, annihilation and
cardinality equal to the full primary part of6975 certify completeness.
Generation by only the observed Di would be insufficient.

|ell|whole size|c|d|size ofdG|quotient size|
|---|---:|---:|---:|---:|---:|
|2|1|6975|16|1|1|
|3|9|775|9|1|9|
|5|25|279|5|5|5|

Every dG element and every coset is computed from the entire group.
In particular5G has5 elements. Replacing quotient equality with raw
group equality would be incorrect. No exponent is inferred from order25.
The independent finite check covers all707 group-table entries and
4950 coefficient-map entries(16³+9³+5³), including trivial components.

The joint image A83 has36 tuples. Each tuple uses the SAME one of
the84 points for all primary coordinates. It is not the product
of three independently selected point images.

##### 4. Exact common coefficient set and every lower fiber

For each selected p retain exactly those k inK153 whose coefficient
tuple lies inAp. Intersect on the SAME global k, initialized to the
entire552-vector prior. The complete outcome is496 vectors, removing56.
At S={83} the sole local set equals the common set; the code and
generic fixtures also address multiple incompatible local conditions
and empty selection.

Only AFTER intersection recover original4960 bits and form fibers.
The modulo360 projection has248 elements versus C153's276;
of all620 inherited parents,372 are empty and248 have2 surviving
lifts. The modulo120 projection has86 elements versus C153's94:

|number of720 survivors|number of inherited120 bases|
|---:|---:|
|0|130|
|4|32|
|6|36|
|8|16|
|12|2|

All216 records are present and their weighted count is496. Aggregate
counts count720 vectors, not the number of nonempty360 parents.
The base(0,24,72) retains parent indices[4,5,6,7] and original
candidate indices[32,35,45,46,48,51,57,58]; base(2,96,48) retains
parents[28,29,30,31] and[224,227,237,238,244,247,249,250].
Both retain8 vectors. Exact known720 vectors0,(2,0,0) survive;
their other lifts need not. No retained vector is asserted realizable.

##### 5. Universal necessity and full actual-image application

For ANY P inC(Q) with j(P) in2J(Q), Section1 gives its unique natural
even coefficient k inK153 and some Q inJ(Q) with

    j(P)−sum_i kiDi=720Q.

At every selected good prime proper pointed reduction is defined for
all rational points, regardless of affine denominators or specialization
to infinity or branch support. It sends j(P) to[red(P)−red(I+)].
After multiplication by c the right side belongs to dG, since
c*red(Q) lies inG and d divides720. Hence the coefficient tuple is
that of the SAME red(P) in all three components. The SAME k passes
every selected prime. Therefore k belongs toKnew and its lower
coefficients belong to the exact248- and86-element projections.
There is no height, denominator, integrality, sign or affine bound.

For the C146 application retain EVERY signed nonzero coprime integral
x,y,z with x^5+y³=z⁷; EVERY rational r with
15r⁷−35r⁶+21r⁵=x^5/z⁷; w=rz; theta²+theta+9=0;
beta=(z²+wz−3w²)−w(z+w)theta; EVERY rational pair(u,v) not both
zero with beta=(u+vtheta)³. Accepted C146 gives uv!=0 and the actual
point P=(u/v,((z+w)²+3w²)/v³) onC with j(P) in2J(Q).
Every such image satisfies this new necessary condition.
Points meeting only selected local conditions are not thereby images.

##### 6. Evidence and fixed stop

The entire claim targetsE1: accepted universal premises, this working
proof, new exact independently checked finite arithmetic and a review
of the WHOLE statement. Finite independence does not reprove the
whole accepted universal chain and is not fullE3. No integral full
basis, source1080 coset coverage, new local5 formal-kernel theorem,
rational-point census, original tuple/root exclusion or Beal verdict
follows. Stop after the complete fixed contract, or record the exact
incomplete outcome at12:00UTC; no automatic scope expansion.

### Source applicability

#### T173 — new-prime counts and common coefficients modulo 720

2026-09-20. Independent source/application verdict: **GO conditional on
the complete new finite checks and review of the universal statement**.
The current preflight/schema and accepted C153 index were read. This
audit performed no new count, group, point-image or target-search
arithmetic. No eligibility, primary structure or pruning is predicted.

##### Exact primary sources and reuse

Reuse the following author versions, retrieved and live-checked earlier
TODAY. Their local bytes were rehashed for this audit. This is explicit
reuse of those dated verifications, not a new download or a claim about
the current literature frontier. Printed/PDF page numbering agrees.

* [Michael Stoll, Arithmetic of Hyperelliptic Curves](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf),
  Bayreuth Summer Semester 2019 lecture notes, screen version
  8 July 2020, 16:23, 46 pages. Definitions 2.1–2.2, pp.5–6 give the
  weighted projective model; Definition 3.10, p.14 the good-model
  criterion; Example 4.5, p.19 the hyperelliptic fiber relation;
  Theorem 4.8, p.21 the pointed Abel map; Theorem 4.12, pp.22–23 and
  Corollary 4.14, p.24 general Riemann–Roch/rational-divisor facts;
  Lemma 4.20, p.28 the good-reduction homomorphism and commuting
  pointed diagram; Lemma 6.3, pp.39–40 the canonical fiber.
  Fresh retrieval: HTTP 200, 2026-09-20 09:15:48.225822 UTC,
  759313 bytes, identical to the previously bound archive.
* [Davide Lombardo, Abelian varieties](https://people.dm.unipi.it/lombardo/Teaching/VarietaAbeliane1718/Notes.pdf),
  author lecture notes for the Luxembourg Summer School, 3–7 July
  2018, 72 pages; no separate revision date or journal status asserted.
  Chapter 2, Theorem 6.1, p.48, Remark 6.3/Example 6.4, p.49, and
  Remark 6.6, p.50 give the curve zeta polynomial, coefficient
  reciprocity/comparison and the Jacobian order at T=1. Fresh
  retrieval: HTTP 200, 2026-09-20 08:45:29.703587 UTC, 1528573 bytes.
* [J.S. Milne, Jacobian Varieties](https://www.jmilne.org/math/xnotes/JVs.pdf),
  corrected author PDF dated 12 June 2021, 50 pages; originally
  Chapter VII, Arithmetic Geometry, Springer 1986, pp.167–212.
  Theorem 8.1, p.27 and the following discussion, p.28 concern the
  relative Picard/Jacobian and base change for projective flat curve
  families with integral fibers, and smooth families in particular.
  Fresh retrieval: HTTP 200, 2026-09-20 08:45:30.816755 UTC,
  532382 bytes. The retained metadata records the initial HTTP 406
  and successful user-agent retry; this is an access event only.

The Stoll Riemann–Roch application assumes a smooth projective
geometrically integral curve and a rational basepoint for rational
divisor representatives. Pointed reduction additionally assumes good
reduction. These are checked below, rather than inferred from a finite
list of classes. The odd-degree-only Mumford statements on pp.25–27
are not applied to this sextic. The printed mixed-ordinate expression
on p.28 is not a premise: C148 supplies the separately derived generic
even-degree law. Source examples and their numerical orders are not
target data.

##### New finite hypotheses and complete counts

The fixed original curve is Y²=f(X),

    f=X^6−6X^5+69X^4−38X^3+6X²−240X+1057,

with the accepted signed Di and reciprocal infinity sections
I±:(t,s)=(0,±1), where t=1/X and s=Y/X³. EVERY prime in the new
domain B={73,79,83,89,97,101,103,107} receives its own exact
classification. No count or group row at these eight primes is an
accepted input. C135 and C150–C153 concern earlier prime domains.

For an odd p in B, monic gcd(fbar,fbar')=1 proves that the affine
special fiber is smooth. The reciprocal chart

    s²=1−6t+69t²−38t³+6t^4−240t^5+1057t^6

has two smooth infinity points, since 2s is a unit there. The glued
finite flat double cover of P¹ over Z_p is projective and flat; its
fibers are geometrically integral because the squarefree polynomial
has simple geometric zeros and is not a square in the rational
function field. The six simple tame branch points give genus two.
The sections I± and this smooth family meet the Stoll/Milne hypotheses,
so the special Jacobian and proper pointed reduction are applicable.
A nonconstant gcd excludes this displayed model; it does not prove
intrinsic bad reduction under every possible model. Such a row is
excluded without claiming a smooth-curve order for it.

For EVERY good row, enumerate all affine x over F_p and F_(p²), with
zero/square/nonsquare ordinate fibers of sizes 1/2/0. The chosen
quadratic extension must be certified by a nonsquare defining value.
Add BOTH original infinities over BOTH fields. Write the complete
counts n1 and n2. The genus-two zeta polynomial has the form

    P(T)=1−aT+bT²−paT³+p²T^4,
    a=p+1−n1,
    b=(n1²+n2)/2−(p+1)n1+p.

The cited coefficient identities and #J(F_p)=P(1) give exactly
N=(n1²+n2)/2−p. The formula requires complete projective counts;
one-infinity or transformed-affine-only counting is insufficient.

Certify the integer factorization of N and retain all good rows,
including ineligible ones. Selection is EXACTLY

    S={good p in B: 5|N and ell^v_ell(N)<=128 for ell=2,3,5}.

The cap concerns each WHOLE primary order, not exponent, quotient
order or the subgroup generated by Di. Empty S is permitted. No
favorable group structure is assumed from divisibility alone.

##### Actual divisor classes, points and joint quotients

For a selected p the accepted C148/C150 generic construction applies
only after its new finite hypotheses are checked. Choose a certified
center r with f(r) a nonzero nonsquare. The weighted projective change

    [X:Y:Z] -> [U:Y:V]=[Z:Y:X−rZ]

has inverse [X:Y:Z]=[rU+V:Y:U]. In affine coordinates it is
u=1/(X−r), v=Y/(X−r)³, with equation v²=u^6 f(r+1/u).
The new infinity fiber m' is inert, whereas the old infinities become
A±=(0,±1). There was no rational point over X=r. Consequently ALL
original affine points together with BOTH original infinities map
bijectively to all transformed affine points. A failure to certify
the chosen center leaves the required row incomplete.

The fiber identity div(u)=A++A−−m' identifies the original degree-two
baseline with m'. All original graph denominators are units at B.
The condition Ui(r)!=0 follows from Ui|f−Vi² and the nonsquare
choice of f(r). Thus the actual signed graph transform is

    Ui'=u²Ui(r+1/u)/Ui(r),
    Vi'=u³Vi(r+1/u) modulo Ui'.

This preserves graph lengths, including ordinary repeated support;
branch support must also be handled by the exact divisor rules.
The original distinguished ordinate is 245/8, not the printed 245/2.
The actual Abel class is [R'−A+]=[R'+A−−m'], including the zero
fiber at A+ and the double ordinary divisor at A−. Accepted C142 fixes
the POSITIVE relation 2D1=[I−−I+]. It can be reduced as a Jacobian
class identity; no unreviewed finite-field transfer from C147 is used.

For ell=2,3,5 let G=J(F_p)[ell^infinity], g=ell^v_ell(N), and c=N/g.
Use the accepted even-degree canonical representation and group law.
Distinctness, closure, annihilation and cardinality g, together with
the complete N, certify the WHOLE primary group. Di generation alone
does not. Multiplication by c kills the other primary parts and maps
onto G; it need not be an idempotent projection.

Build dG from EVERY group element and form every quotient coset, for
(d2,d3,d5)=(16,9,5). These quotients are killed by d, so coefficient
maps modulo d are well-defined. Equality in G cannot replace equality
in G/dG. The joint image A_p consists of tuples obtained from the
SAME proper point R in all three components, with basepoint red(I+).
A Cartesian product of separately attainable primary coordinates
would weaken the intended condition. No old raw group fields at
another prime can be imported into these new rows.

##### Universal statement and exact inherited domain

C149 gives the inclusion-induced isomorphism H/MH -> J(Q)/MJ(Q)
for every M supported on 2,3,5, in the ordered free basis D1,D2,D3 of
H. For ANY P in C(Q) with j(P)=[P−I+] in 2J(Q), its unique natural
coefficient k modulo 720 is even and C153 places it in K153. Hence
there is Q in J(Q) with

    j(P)−sum_i kiDi=720Q.

At every selected good p, proper pointed reduction sends j(P) to
[red(P)−red(I+)], even with arbitrary denominators or specialization
to infinity or a branch. Multiplying by c puts the right side in
dG because d|720 and c*red(Q) is in the whole primary G. Thus the
tuple belonging to ONE global k lies in A_p for EVERY selected p;
the witness within each p is the SAME red(P) across its components.
Different primes need not share a finite point. This proves necessity
of the proposed intersection, not local-global sufficiency.

The only coefficient domain is the exact accepted 552-vector K153,
decoded in its accepted order from the canonical C153 bitmap. There
are no new lifts. The compact bitmap has 69 bytes; its indices must
not be confused with C153's original 4960-candidate indices. Recover
the surviving subset in that original 620-byte domain, retaining
indices 8j+4z1+2z2+z3. Return ALL 620 mod360 fibers and ALL 216
aggregate mod120 fibers, including empty ones; aggregate counts count
720 vectors, not nonempty mod360 parents. Intersect before projecting.
The exact vectors 0 and (2,0,0) must survive by I±; their other lifts
and the two tracked extra lower residues have no guaranteed survival.
Empty S gives Knew=K153. Complete unchanged output is a successful
bounded no-pruning result; a missing required row is incomplete.

For the C146 application keep its FULL quantified antecedent: signed
nonzero coprime integers x,y,z with x^5+y³=z^7; rational r satisfying
15r^7−35r^6+21r^5=x^5/z^7; w=rz, theta²+theta+9=0,
beta=(z²+wz−3w²)−w(z+w)theta; and EVERY rational pair (u,v), not
both zero, satisfying beta=(u+vtheta)³. C146 ensures uv!=0 and gives
P=(u/v,((z+w)²+3w²)/v³) on this fixed C with j(P) in 2J(Q).
The same necessary intersection therefore covers every such image.
Arbitrary points satisfying only necessary local conditions are not
thereby asserted to be actual images.

##### Explicit binding inventory

**Path base for EVERY row below:** repository root
`/home/piotr/Projekty/Beal/beal-codex-orchestrator`.
Every displayed path is a FULL repository-relative path. The current
C153 acceptance index and canonical certificate match the task's
specified digests. Root's input pins supply the full accepted dependency
closure; source provenance and mathematical acceptance remain distinct.

| File relative to the explicit repository base | SHA256 |
| --- | --- |
| `artifacts/m2/t156-first-sextic-torsion-v1/proof.md` | `925664ae28bb8ba3eb9e7ab6e1fbdecdb4624badeaa585e5d69336d466374312` |
| `artifacts/m2/t162-first-sextic-abel-cover-v1/proof.md` | `9738d2393754e53680da29c46c3db9c3eba6cc7d1f36ee026d15fb291f0eb991` |
| `artifacts/m2/t165-class1-zero-label-v1/proof.md` | `5f20fcdc7ad3ed4f64de06aa26363da8ee950cf53fdced1f74c9a9d25207eac7` |
| `artifacts/m2/t165-class1-zero-label-v1/verification.md` | `e9bb03e7bdc73ade625170dd0db6b480fa70802dc848570770009b03a1c317d4` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/verification.md` | `f8cfe4bab439eadaf1a13598c930138e3d545113031fa4d4da703353dbf71de3` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/verification.md` | `c3fecaae0b06d131311b2d708e05931d5288fe7b957dc9c6242a47c2d98c966b` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-applicability.md` | `c8116b4c6d9dc1b5bf1990825b52ad93e726fffb3dd2ec02117743722db136c6` |
| `artifacts/m2/t172-first-sextic-mod720-lifts-v1/proof.md` | `10292826e8af988568de595cab608183cfd587ed5723cd1b7d8796602c32f8bc` |
| `artifacts/m2/t172-first-sextic-mod720-lifts-v1/verification.md` | `d1e261ab733ce15727414a82baec204af8ba45ed668cb518fba82a23fdb5670f` |
| `artifacts/m2/t172-first-sextic-mod720-lifts-v1/source-applicability.md` | `a8ab946f81303c20ef26844d8d9703d79f6fbf805308fe7157dbd91acfe90853` |
| `artifacts/m2/t172-first-sextic-mod720-lifts-v1/runs/canonical-v1/certificate.json` | `b633e7cdcb71694afb2abc227b03a0ce31a1797408119f0c37eb8257932efe47` |
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/retrieval.json` | `989e2bfb63c27fc369e8640d6db03908b93358b19cf242e374895ef2628f69d4` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf` | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/retrieval.json` | `c9edb5b548a17b87e0a5051715353a9a3be516f0868185a5c185ac52fb9b981d` |

##### Dependency graph, differences and falsification boundaries

Primary good-model/count theorems + new eight-prime checks -> complete
new N and exact S. C148 generic divisor law + new whole groups and
all proper points -> complete new joint A_p. C149 natural coefficient
isomorphism + accepted C153 exact K153 + those A_p -> Knew and all
inherited fibers. C146 -> the full actual-image application above.
The downstream information is an exact necessary subset at the SAME
modulus, with complete lower projections; realization remains open.

[§187](#s187) gives the final necessary global cosets.
[§188](#s188) eliminates their compatibility with the required disc
over 3 by specialization to the regular model.

Nearest overlap: T170 used this count/new-prime method on a disjoint
six-prime domain at modulus 120; T172 established K153 at modulus 720
using 37/43/53. This task supplies entirely new local rows at fixed B,
not a new general count or coset theorem. It neither repeats the old
finite domains nor replaces their accepted intersection.

Smallest concrete tests include the p=73 count pilot with two infinity
contributions in BOTH fields; an exact cap-boundary/empty-selection
fixture; and the smallest selected complete group/point row. A tuple
whose primary coordinates come from different points must fail unless
some one point realizes the entire tuple. Coherent mutations removing
an infinity, using a proper generated subgroup, confusing G with G/dG,
changing the basepoint sign, swapping compact/original indices, or
dropping an empty fiber must be rejected. The known exact infinity
vectors are compulsory boundary controls, not a prescribed pruning
answer. Primary exponents exceeding d are legitimate and require the
proper quotient.

The fixed pilots/bounds and 12:00 UTC deadline are those in the
preflight. No added prime, modulus, cap or height range follows from
no pruning. An operational failure stops its attempt only; a fresh
repaired attempt may run within the same scope/deadline. A route/task
stop requires the applicable substantive blocker rule, not one API
failure.

Full E1 requires new independent finite verification plus semantic
review of the ENTIRE universal argument with its accepted premises.
A finite checker does not independently reprove the geometric/index
premises and is not full E3. H is not asserted to be an integral basis
of J(Q). No source1080 point-coset coverage, local5 whole-quotient or
formal-kernel premise, C147 finite-field bijection, point census,
original-root exclusion or Beal verdict is imported. No source blocker
was found; every new finite hypothesis remains to be certified.
Scores 1–5: value 4, tractability 5, verifiability 5, information gain 4,
cost 3, epistemic risk 2; higher cost/risk is worse.

<a id="s174"></a>

## 174. First sextic local5 quotient mutation repair

Statements and finite conclusions

**C155.** Let C/Q5 be the smooth projective genus-two curve with affine equation Y^2=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, let J=Jac(C), and let mathcal J/Z5 be the Neron model of J with special fiber mathcal J_s. Define J^1(Q5)=ker(J(Q5)=mathcal J(Z5)->mathcal J_s(F5)). For EVERY Q in J(Q5), 360Q belongs to J^1(Q5). The quantifier ranges over the whole local Jacobian, without membership-in-H, rational-coordinate, integrality, height or point-image restrictions. No complete restricted local point image, explicit quotient presentation, rational-point census, original Fermat exclusion or Beal resolution is asserted.

### Proof

#### C155 — whole local quotient at 5

The proof combines the geometric component order with the connected
special fibre obtained by tame descent.

##### 1. Statement and inputs

Let C/Q5 be the smooth projective genus-two curve with affine equation

    Y² = f(X) = X^6−6X^5+69X^4−38X³+6X²−240X+1057.

Let J=Jac(C), let 𝒥/Z5 be its Néron model, and write G=𝒥_s for
its special fibre. Define

    J¹(Q5)=ker(J(Q5)=𝒥(Z5) → G(F5)).

For every Q∈J(Q5), we prove 360Q∈J¹(Q5). The original smooth
projective model, including its rational infinities I± (Y/X³=±1),
is established in [§155](#s155) (C134). An infinity supplies a
section for the regular-model comparison. The discriminant in §2
also checks smoothness of the same sextic.

- Over the strict henselization at 5, Liu's Theorem 1(IV), p. 204,
  identifies the geometric stable fibre as `C000` under the
  positive valuation conditions checked in §2. Proposition 2(iv),
  p. 216, computes its three node thicknesses in the valuation
  normalized on the stable field. [Courbes stables de genre 2 et leur schéma de modules](https://www.math.u-bordeaux.fr/~qliu/articles/genre2.pdf)
- For a smooth genus-two curve over a henselian DVR with algebraically
  closed residue field of characteristic different from 2, the
  invariants are normalized by Liu's §§2–4. Proposition 4.2.2(a)
  supplies tameness for type `C000` at residue characteristic 5.
  Proposition 4.2.1(c) and Theorem 2, p. 143, determine the
  ramified-infinity case, stable extension, and inertia action.
  Table 2.3, pp. 159–160, gives the geometric component group in
  this tame case. Errata items 1 and 8 concern the adjacent
  branch (b) and the thickness labels. The equal thicknesses in
  §2 give the same order with either label convention. [Modèles minimaux des courbes de genre deux](https://www.math.u-bordeaux.fr/~qliu/articles/mini_reg_model.pdf) · [Author's errata](https://www.math.u-bordeaux.fr/~qliu/articles/errata-g2-3.pdf)
- Over a henselian DVR with algebraically closed residue field,
  Raynaud's comparison identifies the connected Néron special
  fibre with the identity Picard scheme of the regular curve
  fibre when the component multiplicities have gcd 1. Section 3
  applies it after resolving the nodes, where the fibre is reduced.
  [Lorenzini, §1.1 and Theorem 1.3(1), pp. 146–148](https://www.numdam.org/article/CM_1990__73_2_145_0.pdf)
- For a tame Galois extension, Edixhoven's Theorem 4.2 identifies
  the Néron model by fixed descent. Theorem 5.3 and Remark 5.4(1)
  give the special-fibre filtration over a totally ramified
  Galois extension of degree `n` prime to the residue
  characteristic, with the `n`th roots of unity in the base.
  Here `n=2`, the residue characteristic is 5, and μ₂
  is in the base. [Néron models and tame ramification, pp. 296–300](https://www.numdam.org/item/CM_1992__81_3_291_0.pdf)
- Section 5 uses the torus character lattice and the structure of
  connected commutative affine groups over the perfect field
  `F5`. [Milne, Algebraic Groups, Theorem 12.23, Remark 12.26, and Corollaries 16.15 and 16.24](https://www.jmilne.org/math/Books/iAG2017.pdf)

##### 2. Independent classification arithmetic

Use v=v5, v(5)=1. Apply geometric classification after strict
henselization of Z5; this unramified change preserves these
valuations. The residue characteristic is5. Write a0,...,a6 for
descending sextic coefficients, with a0=1.

The independent checker reconstructs the printed Liu projective
formulas using rational arithmetic, computes the discriminant by a
Sylvester determinant, and computes the affine invariants from the
derivatives at −a1/(6a0). It imports neither PARI nor the native
producer. The resulting exact entries are:

| Invariant | Value | v5 |
| --- | ---: | ---: |
| J2 | −24255 | 1 |
| J4 | −137757375 | 3 |
| J6 | −1002590071875 | 5 |
| J8 | 1335181956609375 | 6 |
| J10 | −19546735521329296875 | 8 |
| I12 | −37161295783110714083203125 | 8 |
| A5 | −29160 | 1 |
| B2 | 8442 | 0 |

Here disc(f)=2^12 J10=−80063428695364800000000≠0,
4J8=J2J6−J4², and
I12=−8J4³+9J2J4J6−27J6²−J2²J8.
All denominators in the selected branch are nonzero.

For i=2,3,4,5 the valuations of J_{2i}/J2^i are respectively
(1,2,2,3), all strictly positive. Liu1993 Theorem1(IV), printed204,
therefore gives stable fibre C000: two P¹ meeting at three distinct
ordinary nodes. That theorem writes I2=J2/12; since12 is a 5-unit,
these are precisely its valuation conditions. The stable extension
is tame by Liu1994 Proposition4.2.2(a), printed143, since5≠3.

Put T=J2^6, the auxiliary J12 of Liu1994 §4.2; T is not I12.
For Proposition4.2.1(c) the two valuations are

    v(a0^6 T/B2^9)=6,
    v(A5^12 T^5/B2^60)=42.

Both are strictly positive. The checker also evaluates the two
other branches: their valuation pairs are (−6,6) and (−6,−42),
respectively, so neither alternative is selected. We are in the
ramified-infinity case with singular inverse image. The restored
ramification qualification in erratum1 is respected.

Theorem2 on the same printed143 page now gives

    v(T/B2^6)/12 = 1/2,   v(T/B2^9)/12 = 1/2,
    n=2, r=q=1.

Thus the minimal stable extension of the strictly henselian field
is totally ramified quadratic and Galois. In the source's stable
coordinates the generator acts as τ(v)=−v+c, τ(z)=−z. In particular
its action on the quotient P¹ is nonidentity. No change to a
different quadratic twist has been made.

The normalized valuation on the stable field is v_L=2v. Hence

    l=v_L(J10/J2^5)=6,
    b=v_L(I12/J2^6)=4,
    m=v_L(J4/J2²)=2.

Liu1993 Proposition2(iv), printed216, gives

    d1=min(l/3,b/2,m)=2,
    d2=min((l−d1)/2,b−d1)=2,
    d3=l−d1−d2=2.

The factor2 in v_L is essential. Now apply Liu1994 Table2.3,
printed159–160, at n=2 and rbar=qbar=1. Its e1 is the repeated
node thickness and e2 the remaining thickness. Author erratum8
interchanges e1,e2 in the two indicated rows. The corrected row
gives type II_{e2/2−e1} and cyclic component order 2e2+e1.
Here e1=e2=2, so the CURRENT geometric component group is

    Φ(overline F5) ≅ Z/6Z.                         (1)

This is a direct application of the corrected component theorem,
not a component count on the stable theta graph. It does not assert
that all six components are rational over F5. The independent result
agrees with the PARI discovery label II{1-2} and entry[6]; that label
is not used to derive any of the above arithmetic or predicates.

##### 3. Stable Picard torus and its inertia action

Let C_st be the stable special fibre over overline F5. Its
normalization consists of two P¹. A multidegree-zero line bundle
is trivial on each normalization component; its data are the three
nonzero gluing constants modulo a common change of trivialization.
Thus Pic⁰(C_st) is a two-dimensional torus with character lattice

    X = {(x0,x1,x2)∈Z³ : x0+x1+x2=0}.

For use of the regular-model comparison, first resolve the stable
total-space nodes, whose completed equations have thickness2.
Resolving xy=π² inserts a rational curve. This subdivides each graph
edge. A degree-zero line bundle on an inserted P¹ is trivial; changes
of its trivialization remove intermediate gluing constants. Pullback
therefore identifies the two Picard tori. This description is natural
for automorphisms, hence is inertia equivariant. The resolved model
is regular with reduced special fibre (multiplicities all1).
Lorenzini Theorem1.3, under its henselian/algebraically-closed-residue
hypotheses, now identifies this torus with the identity component of
the stable-extension Néron special fibre. We have not applied a
regular-model theorem to the unresolved total space.

The three nodes form an invariant set of distinct points on the
hyperelliptic quotient P¹. The nontrivial involution v↦−v+c in
characteristic5 has only two fixed points on P¹. Its permutation of
these three nodes is therefore a transposition with one fixed node.
Orient all graph edges from the first component to the second.
The induced action on X is that transposition if the vertices are
fixed, and its negative if the vertices are exchanged. On X⊗Q both
actions have eigenvalues +1,−1. The fixed identity-component torus
therefore has dimension1. This conclusion allows a node at infinity
and does not require the entire fixed-point torus to be connected.

The actual case(c) also determines the sign: the source's reduced
polynomial has degree4, so the two components are z=±h(v), where
h is quadratic with two distinct finite roots; the third node is at
infinity. Since h(−v+c)=h(v), while τ(z)=−z, τ swaps components and
the finite nodes. This is the negative transposition checked by the
exact chain-matrix calculation. The rank1 deduction above would
also hold with the other sign.

##### 4. The CURRENT connected special fibre

Work over the strict henselization of Z5. The stable extension has
degree2, prime to5, and μ2 is already in the base. Edixhoven1992
Theorem4.2 identifies the current Néron model by tame fixed descent;
Theorem5.3, printed299, gives its special-fibre filtration. For n=2,
the degree-zero quotient is the fixed stable Néron special fibre
and the kernel F¹ is a connected vector group (Remark5.4(1)).
Passing to identity components, the quotient is the identity
component of the fixed stable torus from Section3. Any fixed
components away from the identity do not change this assertion.

Consequently the current connected group over overline F5 is an
extension of a dimension1 torus by a connected vector group. It is
affine, so has no abelian quotient. Since its dimension is dimJ=2,
the vector group has dimension1. Geometric Chevalley dimensions
are therefore

    (a,t,u)=(0,1,1).                               (2)

These are dimensions of the current special fibre, not the stable
toric rank2. They hold over F5 as geometric dimensions. No native
conductor formula or conductor value enters this deduction.

##### 5. Whole local quotient and annihilation

Set G0=G⁰. It is smooth, connected, commutative and affine over
the perfect field F5. Milne, Algebraic Groups, corrected author PDF,
Corollary16.15 p.329 gives G0=T0×U, with dimT0=dimU=1 by (2).
Corollary16.24 p.331 splits the smooth connected unipotent part;
in dimension1, U≅Ga. Thus |U(F5)|=5.

The character lattice of T0 has rank1, so Frobenius acts on Z as
+1 or −1 (Milne Theorem12.23 and Remark12.26, p.240). The first
case is Gm with4 rational points. In the second case it is the norm
one torus for F25/F5: the norm from the cyclic group F25* has kernel
of order (25−1)/(5−1)=6. Hence

    |G0(F5)| is 20 or 30.                          (3)

Let B be the image of J(Q5)=𝒥(Z5) in G(F5), and put
B0=B∩G0(F5). The equality on the left follows from the Néron
mapping property on Spec(Z5). B is finite. By (3), |B0| divides20
or30. The component morphism induces an injection

    B/B0 → Φ(F5) ⊆ Φ(overline F5).

By (1), |B/B0| divides6. Thus |B|=|B0|·|B/B0| divides120 or180,
and in either case divides360. Lagrange's theorem gives 360b=0
for every b∈B. By the definition of J¹, this proves

    for EVERY Q∈J(Q5), 360Q∈J¹(Q5).

No surjectivity of reduction is needed. In particular this argument
does not assume rationality of geometric components, a split torus,
or equality of B0 with G0(F5). Both rational infinities and every
nonintegral local class are covered by the same universal quantifier.

The same conclusion holds with720 in place of360. We have not
determined the exact rational quotient, its group law, the images
of Di, or the complete restricted image of C(Q5). The theorem by
itself excludes no Fermat solution and makes no Beal-conjecture claim.
Its acceptance level is E1, not a Lean kernel-checked universal proof.

<a id="s175"></a>

## 175. First sextic local5 disks

Statements and finite conclusions

**C156.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057 and let C/Q be
its smooth projective genus-two curve Y^2=f(X), with rational infinities
I+ and I- given by Y/X^3=+1 and -1. Put J=Jac(C), m=I++I-,
j(P)=[P-I+]. Let Di=[graph(Ui,Vi)-m] for the ordered signed pairs
(U1,V1)=(X^2-X-8/3,-70X/3+35/3),
(U2,V2)=(X^2-X-26,-245), and
(U3,V3)=(X^2-7X/2+3/2,55X/4+95/4).
Use their base changes over Q5 and v5 normalized by v5(5)=1.
Let N be the Neron model of J/Q5, J1=ker(J(Q5)=N(Z5)->N_s(F5)),
B=J(Q5)/J1, rho:J(Q5)->B, and di=rho(Di).
Let s be the unique element of Z5 with s^2=849 and s=2 mod5,
P0=(1,s), and b=rho(j(P0)). Define
L={(a,y) in C(Q5) affine: a*y!=0 and v5(y)<=0}.

The complete set of unit affine residue pairs (r,t) in F5 x F5*
with t^2=f(r) is {(1,2),(1,3)}. For EVERY P=(a,y) in L:
if v5(a)>=0, then a=1 mod5 and y is a unit; rho(j(P))=b when
y=2 mod5 and rho(j(P))=2d1-b when y=3 mod5.
If v5(a)<0, put Z=1/a and W=y/a^3. Then Z in 5Z5, W is a unit
with W=+1 or -1 mod5; rho(j(P)) is respectively 0 or 2d1.
Both affine residue disks and both negative-valuation tails are nonempty.
More precisely, for EVERY nonzero Z in 5Z5 and EACH sign epsilon in
{+1,-1} there is a unique W in Z5 with W^2=Z^6 f(1/Z) and
W=epsilon mod5; (a,y)=(1/Z,W/Z^3) lies in L and has the stated image.
Consequently the EXACT restricted image is
rho(j(L))={0,2d1,b,2d1-b}.
The displayed representatives need not give distinct elements of B.

The homomorphism eta:(Z/720Z)^3->B defined by
eta(k1,k2,k3)=k1*d1+k2*d2+k3*d3 is well defined. For EVERY Q in J(Q),
if k is its unique natural ordered coefficient modulo720 with
Q-sum_i ki*Di in 720J(Q), then eta(k)=rho(Q viewed in J(Q5)).
Thus EVERY rational point P in L has eta(k(j(P))) in the displayed set.

In particular fix theta^2+theta+9=0, E=Q(theta),
phi(T)=15T^7-35T^6+21T^5. For EVERY signed x,y,z in Z and r in Q
with xyz!=0, gcd(|x|,|y|,|z|)=1, x^5+y^3=z^7 and
phi(r)=x^5/z^7, put w=rz, A=z^2+wz-3w^2, B0=-w(z+w),
beta=A+B0*theta. For EVERY rational pair (u,v)!=(0,0) satisfying
beta=(u+v*theta)^3 (at least one exists by C133), let
S=(z+w)^2+3w^2 and P=(u/v,S/v^3).
This is a well-defined rational point of L with j(P) in 2J(Q).
Its unique coefficient k modulo720 belongs to the exact accepted
C154 set K496 (certificate SHA256
0c2920bf3f0fea0a43cab9677e3db566f89d5ec81053b709ff2237ef65f0040b)
and also satisfies eta(k) in {0,2d1,b,2d1-b}.

This is a source-backed universal local-image lemma and symbolic
necessary coefficient condition. It asserts neither distinctness nor
coordinates of these local classes, no numerical pruning of K496,
no integral full Mordell-Weil basis, rational-point census, existence
or exclusion of a Fermat/root tuple, or Beal conclusion.

### Proof

#### T175 — complete restricted local5 image

This proves the exact `statement.txt` at E1, using the accepted premises
and primary sources listed in `input-pins.json` and `source-review.md`.
The five-row certificate is a finite arithmetic component of this proof;
it cannot by itself prove the statement about all Q5 points.

##### 1. Curve, Abel map and actual reduction quotient

C134 establishes that the displayed original sextic is squarefree and
defines a smooth projective geometrically integral curve of genus2,
with both rational infinities I±. This remains true after base change
from Q to Q5. Write R=Z5, K=Q5, k=F5. The reciprocal equation is

    W^2=F(Z)=1-6Z+69Z^2-38Z^3+6Z^4-240Z^5+1057Z^6,
    Z=1/X, W=Y/X^3.

The Abel map j:C_K->J_K, P |-> [P-I+], is a morphism over K,
by Stoll2020 p21 following Definition4.9. Its hypotheses are exactly
the smooth projective absolutely irreducible curve and K-rational
basepoint just specified. There is no good-reduction hypothesis.

Let N/R be the Neron model of J_K. The Neron mapping property
(Edixhoven1992 §1 p291) says that for every smooth R-scheme U,
restriction Hom_R(U,N)->Hom_K(U_K,J_K) is bijective. In particular
N(R)=J(K). Define J1 and B using this ACTUAL reduction map, as in
the statement. Two R-sections whose N-images have the same special
point have the same class in B, by the definition of its kernel.
This uses no assertion that reduction surjects onto N_s(k).

Consider the finite-type R-schemes

    U=Spec R[X,Y,Y^{-1}]/(Y^2-f(X)),
    V=Spec R[Z,W,W^{-1}]/(W^2-F(Z)).

They are smooth over R: the partial derivatives 2Y and 2W are
invertible on them (equivalently these are standard etale hypersurface
charts over A1_R). Their generic fibers map into C_K, so j restricts
to morphisms on U_K and V_K. Neron mapping extends these to U->N
and V->N. Thus every two R-points in the same residue class of
either chart have the same rho(j(P)). Uniqueness ensures compatibility
on their common smooth open, although the coverage argument below
does not require any assertion about the rest of an integral model.
In particular the singularity of the full special fiber creates no gap.

##### 2. The complete finite rows

The exact producer evaluates f by integer Horner arithmetic; the
independent checker uses integer powers and separately enumerates all
nonzero residues. The resulting complete table is

| r in F5 | f(r) mod5 | t in F5* with t^2=f(r) |
|---|---|---|
|0|2|none|
|1|4|2,3|
|2|3|none|
|3|0|none|
|4|2|none|

The zero root at r=3 is correctly excluded because Y must be a unit.
Also f(1)=849, F(0)=1 and the derivatives at W=+1,-1 are2,3 mod5.
No incomplete sampling or p-adic rounding enters these computations.

Since R is a complete local ring, it is henselian (Stacks04GM).
Simple-root lifting applies by Stacks04GG(2). Hence T^2-849 has a
root s in R with s=2 mod5, and its other root -s has residue3.
Such a prescribed-residue root is unique: if s' has the same residue,
(s'-s)(s'+s)=0 and s'+s is a unit. Thus s'=s. Both (1,s) and
(1,-s) are actual affine points in L and sections of U.

Let P=(a,y) be ANY point of L with v5(a)>=0. The polynomial f has
integral coefficients, so 2v5(y)=v5(f(a))>=0; y is nonzero. Combined
with v5(y)<=0 this gives v5(y)=0. Thus P is an R-section of U.
The complete table forces a=1 mod5 and y=2 or3 mod5. In particular
the entire possibility v5(a)>0, not just the single value a=0, has
been considered and ruled out for this part of L. Constancy on the
two smooth residue classes proves that their images equal those of
(1,s) and (1,-s), independent of the chosen lift.

##### 3. Both unbounded tails and reverse inclusion

For ANY P=(a,y) in L with v5(a)<0, set Z=1/a, W=y/a^3. Then
Z is nonzero in 5R and W^2=F(Z)=1 mod5. Consequently W is a unit
with residue+1 or-1, and P extends to an R-section of V. The infinity
sections (0,+1) and (0,-1) are also in V(R). Constancy on residues
therefore identifies rho(j(P)) respectively with rho(j(I+))=0 or
rho(j(I-)). This argument includes every negative valuation of a,
with no denominator cutoff.

Conversely fix ANY nonzero Z in5R and either epsilon=+1 or-1.
The polynomial T^2-F(Z) has simple root epsilon mod5, so Hensel
provides W inR with that residue and equation. Uniqueness follows
from the same unit-sum factorization as in §2. Put a=1/Z and
y=W/Z^3. These are nonzero, satisfy y^2=f(a), and
v5(y)=-3v5(Z)<0. They give actual affine points of L in EACH of
the two tail classes. The points I± themselves are representatives,
not members of literal L; the preceding construction is what proves
reverse inclusion for their classes. Together with (1,±s) this gives
equality of the restricted image with the four represented classes.

##### 4. Signed divisor identity and compact expression

Use precisely the signed Di of the statement. C142 proves, by a
rational divisor identity on the original curve,

    [I--I+]=2D1.

This identity base changes to K. For an affine point P=(a,y) with
y!=0, the divisor of X-a on C_K is

    P+iota(P)-I+-I-,       iota(a,y)=(a,-y).

The zeros are simple because y!=0 and the poles are the two simple
infinities of the even-degree model. Thus j(P)+j(iota(P))=2D1.
Applying this to P0=(1,s) and then rho gives the images b and
2d1-b. The two tails give0 and2d1, proving the stated exact set.
We assert no injectivity of the four labels and no order for b.
No Q-only covering theorem, in particular C147, has been transferred
to local points.

##### 5. Natural coefficient transfer and actual Fermat images

C155 says360 kills ALL of B, without an H-membership restriction.
Hence720 kills B and the formula eta(k)=sum ki*di is independent
of integer representatives of every k in(Z/720Z)^3.

C149 proves the NATURAL isomorphism H/720H -> J(Q)/720J(Q),
where H has ordered free basis D1,D2,D3; it does not identify H
with J(Q). Consequently for every Q in J(Q), its unique coefficient
k has integer representatives such that Q-sum ki*Di=720Q' for some
Q' in J(Q). After localization to K, applying rho kills the right
side by C155. This proves rho(Q)=eta(k) for every Q, and in
particular the necessary condition for all rational P lying in L.

Finally impose ALL signed x,y,z,r,theta,beta and cubic-witness
hypotheses stated in `statement.txt`. C133 guarantees a witness,
and for EVERY such witness gives v!=0, nonzero X=u/v and Y=S/v^3,
P in C(Q), and v5(Y)=-3v5(v)<=0. Thus P belongs to L. C146,
under these same original hypotheses, supplies j(P) in2J(Q).
C154 then puts its natural mod720 coefficient k in the exact K496
bound to that accepted certificate. The argument above adds
eta(k) in{0,2d1,b,2d1-b} for this SAME k and SAME point P.

This is a symbolic local condition. Without computing eta and the
classes b,di in a certified quotient representation it performs no
numerical deletion from K496. The previously accepted C143 trivial
2-descent symbol on all L is consistent with this result but does
not identify B and supplies no additional pruning here. No local
point or retained coefficient is claimed to be globally realized.

### Source review

#### T175 independent source review

Reviewer: /root/t175_review. Checked 2026-09-27, 15:34 UTC.
Scope: the three source gates for the prospective restricted local image
proof. This document makes no target residue enumeration or quotient
coordinate computation. Full statement and proof review follows separately.

##### Primary sources and precise use

1. Bas Edixhoven, *Néron models and tame ramification*, Compositio
   Mathematica **81** (1992), 291–306, published article; received
   24 September 1990, accepted 25 April 1991. At §1, printed p291
   (PDF page 2), the defining mapping property is stated for a DVR D,
   its fraction field K, an abelian variety A/K, and every smooth
   D-scheme T. Restriction of morphisms to the generic fiber is bijective.
   Thus an actual generic-fiber morphism T_K→A extends uniquely to T
   into the Néron model. This statement does not require A to have good
   reduction or T to be proper. The later tame-ramification hypotheses
   in the paper are irrelevant to this defining property.
   [Primary PDF](https://www.numdam.org/item/CM_1992__81_3_291_0.pdf).
   SHA256 `5ddfbee91284ef888d97106ff89c5f8f156377373b7af68942a5cf4453abd6cc`.

2. Michael Stoll, *Arithmetic of hyperelliptic curves*, author-hosted
   course notes, screen version dated 8 July 2020, printed p21
   (PDF page 21), paragraph after Definition 4.9. For a smooth,
   projective, absolutely irreducible curve C over a field k and
   P0∈C(k), the map P↦[P−P0] to its Jacobian is a morphism of
   varieties. In particular the statement applies with k=Q5 and the
   rational basepoint I+; no integral-model or good-reduction premise
   is present. The morphism assertion is stated, not proved, in these
   lecture notes. The accepted C134 supplies the curve hypotheses.
   [Author PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf).
   SHA256 `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a`.

3. The Stacks Project, [Lemma 10.153.9, tag 04GM](https://stacks.math.columbia.edu/tag/04GM),
   says a complete local ring is henselian. [Lemma 10.153.3,
   tag 04GG](https://stacks.math.columbia.edu/tag/04GG), equivalence
   (1)⇔(2), gives lifting of every residue root for which the
   derivative has nonzero residue. Apply to Z5 and T²−c for an
   integral c, with root residue s≠0. The derivative is 2s≠0 in F5.
   These are continuously maintained primary reference pages; the
   downloaded versions are fixed below, inspected 2026-09-27.
   SHA256 04GM `c7bba989c27e8c1744fc62ced692baab7ba38a9eb9383b200b335f5d075d9c40`;
   SHA256 04GG `698f3f4e6ecebf42ea6760d2c51e2c5aed3d8f015c82c06ae7bcada879a389de`.
   No uniqueness statement is needed from those cited lemmas: if two
   square roots have the same nonzero residue, their sum is a unit;
   factoring the difference of their squares proves they are equal.

The independently retrieved bytes of all four documents exactly match
those already archived in T174/T169. Current copies and per-request
HTTP status, timestamp, size and hash are in `live-sources/` and its
`retrieval.json`. Every response was HTTP 200. No unpublished curve
or research result was transmitted in a query.

##### Hypothesis audit and necessary distinctions

The finite-type sources D(Y) in Y²=f(X), and D(W) in W²=F(Z),
are smooth over Z5: their relevant Jacobian entries 2Y and 2W are
units. Their generic fibers are open charts on the accepted smooth
curve. Composing the chart inclusions with the Abel morphism is
therefore a morphism to J, so the Néron mapping property applies.
If two Z5 sections reduce to the same F5 point of a source, their
images under the extended morphism reduce to the same Néron point.
Their difference belongs to the actual first reduction kernel.
This proves constancy in B on the relevant disks. It does not identify
B with the special fiber of the singular hyperelliptic model.

The model as a whole need not be smooth; no such premise is used.
No proper model, surjectivity of reduction, integral full Mordell–Weil
basis, or rational realization of all local lifts is needed here.
The infinity representatives are not members of the affine set L;
the reverse inclusion must explicitly produce affine tail points.
The two square-root branches must both be retained. Their images may
coincide with each other or other labels; distinctness is not supplied
by these sources. C155 annihilation and the natural map in C149 are
separate accepted inputs needed only for the coefficient bridge.

Source gate verdict: **GO**, subject to the complete proof observing
these precise hypotheses and distinctions.

<a id="s176"></a>

## 176. First sextic primes73 103 sieve

Statements and finite conclusions

**C157.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q its smooth
projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- the rational
infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+].
Use the ordered signed classes Di=[graph(Ui,Vi)-m], where
(U1,V1)=(X^2-X-8/3,-70X/3+35/3), (U2,V2)=(X^2-X-26,-245),
and (U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3.
Let K154 be the exact accepted496-element mod720 coefficient set
bound to C154 canonical certificate SHA256
0c2920bf3f0fea0a43cab9677e3db566f89d5ec81053b709ff2237ef65f0040b,
in its accepted order. Preserve its original620 mod360 parents and
216 mod120 bases and their4960 binary-lift positions.

Fix p in{73,103}, with accepted smooth proper reductions and
(p,#C(Fp),#C(Fp^2),Np=#J(Fp))=(73,89,5401,6588),(103,104,10798,10704).
For ell in{2,3,5}, let Gp,ell be the WHOLE ell-primary subgroup of
J(Fp), cp,ell=Np/|Gp,ell|, (d2,d3,d5)=(16,9,5), and
Qp,ell=Gp,ell/(dell*Gp,ell). The whole primary sizes and cofactors
are respectively(4,27,1),(1647,244,6588) at73 and
(16,3,1),(669,3568,10704) at103. Every displayed dell*Gp,ell is
trivial, so the quotient sizes are respectively(4,27,1) and(16,3,1).
Let Ap be the set of joint tuples (cp,ell*[R-red_p(I+)])_ell
in the ordered product of these quotients, as the SAME point R ranges
over ALL C_p(Fp), including both original infinities.
The exact cardinalities are |A73|=59 and |A103|=41.

For p=73,103 put Kp={k inK154:(sum_i ki*cp,ell*red_p(Di))_ell inAp}.
Then |K73|=364 and K103=K154. Thus the EXACT common set
Knew=K73 intersect K103 has364 elements, removing132 of the496 inputs.
It contains(0,0,0) and(2,0,0). Its projection modulo360 has182
elements, removing66 of C154's248; among ALL620 original parent
fibers438 are empty and182 have2 surviving binary lifts. Its
projection modulo120 has78 elements, removing8 of C154's86;
among ALL216 original aggregate fibers138 are empty,12 have2
surviving720 vectors,28 have4 and38 have6. Aggregate counts count
720 vectors, not nonempty360 fibers. Compact decisions use all496
positions in62 bytes; expansion uses the ORIGINAL4960 positions
8j+4z1+2z2+z3 in620 bytes.
The lower120 base(0,24,72) retains parent indices[4,5,6] and
original candidate indices[32,35,45,46,48,51]; base(2,96,48) retains
parents[28,30,31] and candidates[224,227,244,247,249,250].

For EVERY P inC(Q) with j(P) in2J(Q), its unique NATURAL ordered
coefficient k modulo720 (so j(P)-sum_i kiDi in720J(Q)) belongs to
Knew and its reductions belong to these exact182- and78-element
projections. This has no height, denominator, integrality, sign or
affine restriction. Within each prime the SAME proper point supplies
all primary components, and the SAME k passes both primes before
either lower projection is formed.

In particular fix theta^2+theta+9=0 and E=Q(theta). For EVERY signed
x,y,z inZ and r inQ with xyz!=0, gcd(|x|,|y|,|z|)=1,
x^5+y^3=z^7 and15r^7-35r^6+21r^5=x^5/z^7, put w=rz and
beta=(z^2+wz-3w^2)-w(z+w)*theta. For EVERY rational(u,v)!=(0,0)
with beta=(u+v*theta)^3, accepted C146 gives uv!=0 and
P=(u/v,((z+w)^2+3w^2)/v^3) inC(Q) with j(P) in2J(Q).
Every such actual first-sextic image satisfies the preceding conditions.

Retention asserts no rational realization. No full integral basis,
source modulo1080 coset coverage, bad-prime quotient coordinates,
rational-point census, original Fermat/root exclusion or Beal
resolution is asserted. C155/C156 are not needed for this independent
good-prime necessary condition. The full universal claim has evidence E1.

### Proof

#### T176 — fixed good-prime images for the current mod720 set

Full working-proof target E1. The exact statement is statement.txt;
its finite values require the completed independent checker. This proof
establishes the universal bridge and explains every finite obligation.
Sources and their precise hypotheses are in source-applicability.md;
current accepted statements and exact files are bound in input-pins.json.

##### 1. Natural coordinates and the exact input set

Keep the original smooth projective first sextic, signed ordered Di,
I± and j(P)=[P-I+] of C134/C142/C149. C136 establishes that H is
free on D1,D2,D3. C149 supplies the NATURAL isomorphism
H/720H -> J(Q)/720J(Q). Thus every Q in J(Q) has a unique ordered
coefficient modulo720, and an integer representative k satisfies
Q-sum kiDi in720J(Q). No equality H=J(Q) is assumed.

By accepted C154, every P inC(Q) with j(P) in2J(Q) has its coefficient
in the exact496-element set K154. This task has no new coefficient
lifts. The fixed input is identified by the C154 canonical certificate
SHA2560c2920bf3f0fea0a43cab9677e3db566f89d5ec81053b709ff2237ef65f0040b.

The inherited original domain has4960 positions: for each of620
ordered parents k_j modulo360, take k_j+360z, z in{0,1}³, in order
8j+4z1+2z2+z3. The620-byte C154 lift_K_hex bitmap recovers the496
input vectors in increasing original index order. The independently
checked loader compares every recovered vector to C154 K_vectors.
C154 K_hex itself is an OLD552-domain bitmap and is not reused as
a496-domain bitmask. New local and common masks are62 bytes.
All620 parents and216 older modulo120 bases are retained, even when
their C154 fiber is already empty; the248/86 projections are not
substituted for these original domains.

##### 2. Good proper geometry and signed divisor arithmetic

C154 already proves squarefreeness of the original monic sextic at
p73 and103 and the complete counts/orders
(p,n1,n2,N)=(73,89,5401,6588),(103,104,10798,10704).
Since the characteristic is odd, the two affine charts yield a
smooth proper genus-two model with both original infinity sections.
These counts, including both infinities over both fields, are accepted
inputs; the present task does not claim a new point-count theorem.

At each fixed p the certificate chooses a nonzero nonsquare value f(r)
and independently verifies it. The invertible binary change
u=1/(X-r),v=Y/(X-r)^3 gives fr(u)=u^6 f(r+1/u), with nonzero
nonsquare leading coefficient. It is a smooth inert even-degree model.
The original infinities become A±=(0,±1). There is no original Fp
point at X=r and no new Fp point at infinity. Thus complete affine
enumeration on the new chart covers all89 or104 PROPER curve points.
The transformation and the original lists, including both infinities,
are independently reconstructed for every point.

Let m' be the degree-two inert infinity fiber. The divisor identity
div(u)=A++A--m' makes the transformed original baseline m equivalent
to m'. Transform each original graph using
Ui'=u²Ui(r+1/u)/Ui(r) and Vi'=u³Vi(r+1/u) moduloUi'.
The denominators2,3 are units and Ui(r)!=0, since a zero would force
f(r)=Vi(r)². This preserves graph lengths, signs and divisor classes,
including repeated and branch support. The actual pointed class is
[R'-A+]=[R'+A--m']; A+ gives zero and A- gives repeated support.
Fresh signed checks verify2D1=[I--I+] and the correct D3 split at
(1/2,245/8),(3,65), preserving the original ordinate conventions.

The canonical inert representation and composition argument in C148
applies to every such smooth inert sextic: Riemann–Roch and the
canonical divisor m' represent every nonzero class uniquely as a
monic quadratic graph, with(1,0) the identity. The independent
polynomial/divisor arithmetic includes cancellation and jets. It is
not an odd-degree-only representation theorem or an unproved local
transfer of the Q-only C147 cover. All present representations and
group operations are checked independently of the native Sage engine.

##### 3. Entire primary groups, actual quotients and joint images

For each ell in2,3,5 and fixed p, let g=ell^v_ell(N), c=N/g and
G=J(Fp)[ell^infinity]. Since c kills the other primary parts and is
prime toell, multiplication byc maps J(Fp) ontoG. It is not assumed
idempotent and is used consistently on both Di and pointed classes.
Accepted whole primary orders are(4,27,1) and(16,3,1).

The certificate supplies distinct canonical classes, generation
witnesses, exact orders, ALL addition-table entries, annihilation
and closure, with cardinalityg. Every class lies inG, so this size
proves the enumerated subgroup is the WHOLE G. Observed generation
by Di alone is not used to infer completeness. The finite search
permits extra point/divisor sources if needed.

For d=(16,9,5), enumerate dG from every element ofG and partitionG
into all cosets. Check every coefficient-map entry for residues
in(Z/dZ)^3 against the exact group law and quotient. No exponent
is inferred from group order. In particular whether9G vanishes at73
is decided by its complete finite computation. Trivial primary groups
are explicitly retained. For every proper point R compute all three
classes c[R-red(I+)] modulo dG and collect the JOINT tuple A_p.
The same R supplies every component; separate coordinate images
and their Cartesian product would describe a different condition.

These independent checks cover all193 proper points, all1012 group
table entries and all9900 coefficient-map entries. The finite results,
quotient sizes and image cardinalities are those in statement.txt and
the complete canonical certificate, rather than predicted values.

##### 4. Common coefficients and complete inherited fibers

For each fixed prime, the local62-byte bitmap records every one of
the496 input decisions: retain k exactly when its joint coefficient
tuple belongs to A_p. Intersect the two masks on the SAME coefficient.
Only after this intersection form the common vector list, expand
to the original4960 positions, and project to modulo360 and120.
Thus no independent choices of lifts can accidentally pass different
primes. The generic controls include this logical boundary.

All620 parent records give exactly their retained binary lift indices.
All216 aggregate records give the nonempty parent indices and ALL
original4960 candidate indices above that base. Aggregate counts count
720 vectors, not nonempty parent fibers. The expanded bitmap is a
subset of the accepted C154 bitmap. The two tracked120 bases and
known720 vectors0,(2,0,0) provide signed/index consistency checks;
their other lifts need not survive. The independent checker rebuilds
both complete fiber systems and both projections from every decision.

##### 5. Universal necessity and actual signed Fermat images

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives its unique
natural k inK154 and Q inJ(Q) such that j(P)-sumkiDi=720Q.
Good pointed reduction is defined for every rational point of the
proper curve, including arbitrary denominators and specialization to
infinity or branch support. By the source-backed Jacobian/base-change
compatibility, it sends j(P) to[red(P)-red(I+)]. After applyingc,
the right side is720c*red(Q), with c*red(Q) inG. Since d divides720,
this error lies indG. Hence each coefficient tuple equals the tuple
of the SAME red(P) inA_p. The SAME k passes both primes and belongs
to the exact common Knew, with its lower coefficients in the recorded
projections. No height, sign, denominator or affine restriction occurs.

For the actual-image application retain EVERY signed x,y,z inZ with
xyz!=0, gcd(|x|,|y|,|z|)=1, x^5+y³=z⁷; every r inQ with
15r⁷-35r⁶+21r⁵=x^5/z⁷; w=rz; theta²+theta+9=0;
beta=(z²+wz-3w²)-w(z+w)theta; and EVERY rational(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 gives nonzero uv and the actual point
P=(u/v,((z+w)²+3w²)/v³) onC with j(P) in2J(Q). Each such point
satisfies the new necessary condition under precisely these hypotheses.
No assertion reverses this implication.

The whole claim is E1: a source-backed universal working argument,
accepted premises, exact new independently checked finite arithmetic
and independent full semantic review. Finite independence alone is
not fullE3. C155/C156 are unnecessary for this good-prime deduction.
No full integral basis, source1080 coverage, rational-point census,
original Fermat/root exclusion, or Beal conclusion follows.

### Source applicability

#### T176 source and applicability review

Independent reviewer `/root/t175_review`, 2026-09-27, 15:48 UTC.
**GO**, conditional on fresh complete group, proper-point, quotient and
coefficient verification, followed by review of the entire new statement.
This source audit performs no target arithmetic and predicts no pruning.

##### Precise reuse and source hypotheses

The fixed domain is p∈{73,103}, M=720 and the accepted C154 K496.
C154 already establishes smoothness of both displayed reductions and
complete proper counts/orders:

|p|#C(Fp)|#J(Fp)|whole 2/3/5-primary sizes|
|---|---:|---:|---|
|73|89|6588|4,27,1|
|103|104|10704|16,3,1|

These are accepted inputs, not new target recounts. C154 computed new
joint groups/images only at83; it did not compute the present 73/103
images. The old count-selection rule requiring5|N does not forbid this
separate, prospectively fixed task at two different primes.

The primary editions used by the accepted geometric arguments are:

- Michael Stoll, *Arithmetic of hyperelliptic curves*, author-hosted
  lecture notes, screen version8 July2020, 46pages. Definitions2.1–2.2,
  pp5–6 give the binary projective model; Theorem4.12, pp22–23 supplies
  Riemann–Roch; Corollary4.14, p24 supplies rational divisor representatives
  with a rational basepoint; Lemma4.20, p28 gives good pointed reduction;
  Lemma6.3, pp39–40 gives the canonical differential divisor, explicitly
  including even degree. The Abel-morphism statement is the paragraph
  after Definition4.9 on p21, not the existence theorem alone.
  [Author PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf).
  This identical edition was live-verified earlier today at15:34UTC;
  the stable archived bytes below are reused, without a new PDF copy.
- J.S. Milne, *Jacobian Varieties*, corrected author PDF12 June2021,
  originally ChapterVII of *Arithmetic Geometry* (Springer1986),
  Theorem8.1 and its discussion, pp27–28. A projective flat curve family
  with integral fibers has the relative Jacobian; for a smooth family it
  is an abelian scheme and commutes with base change. A section removes
  the stated representability qualification for the Picard functor.
  [Author PDF](https://www.jmilne.org/math/xnotes/JVs.pdf).
  Reuse the archived source verified2026-09-20; I inspected the exact
  relevant pages again. This is not a latest-literature assertion.

The odd-degree-only Mumford statements and the repeated-ordinate typo
on Stoll p28 are not premises. C148/T167 proof §§2–3 independently gives
the required generic even-degree divisor argument and corrected law.
No new Frobenius/count theorem is needed because C154 supplies N.

##### Why the generic geometry applies at both new primes

Accepted squarefreeness, odd characteristic and both infinity sections
give a smooth proper genus-two family over Zp. Proper pointed reduction
therefore handles every global point, including arbitrary denominators,
specialization to infinity and branch support. It sends j(P) to
[red(P)-red(I+)] as a group homomorphism, not merely an affine formula.

At each prime the fresh certificate must choose and certify r with f(r)
a nonzero nonsquare. The invertible binary change X=rU+V,Z=U gives
u=1/(X-r), v=Y/(X-r)^3 and fr(u)=u^6 f(r+1/u). Its new infinity
fiber m' is inert; the original infinities become A±=(0,±1).
No original rational point has X=r and no transformed rational point
lies at infinity. Thus the complete transformed affine lists represent
all89 and104 proper points. The identity div(u)=A++A−−m' preserves
the degree-two baseline. The actual Abel class is [R'+A−−m'], with
identity at A+ and repeated nonbranch support at A−.

The Di graph denominators2,3 are units. Ui(r) is a unit because
Ui|f−Vi² and f(r) is nonsquare. Graph transformation preserves local
lengths, including repeated or branch support; the signed positive
relation2D1=[I−−I+] and corrected D3 split provide convention checks.
The canonical inert-pair argument requires only the newly certified
squarefree sextic, nonsquare leading coefficient and rational A+.
Riemann–Roch and div(du/(2v))=m' then give identity(1,0) or a unique
monic quadratic graph for every nonzero class. C148's divisor composition,
including cancellation and jets, applies in these odd characteristics.
All new native outputs still require independent polynomial checking.

##### Whole groups, joint image and global necessity

For each ell let g=ell^v_ell(N), c=N/g and G=J(Fp)[ell^infinity].
Canonical distinctness, closure, annihilation and exactly g elements
certify the whole group using the accepted full N. The subgroup generated
by Di alone is insufficient. Multiplication by c maps onto G and kills
other primary parts; it need not be idempotent. Use it consistently on
both Di and pointed classes.

For d=(16,9,5), construct dG from every element and all its cosets.
Order27 at73 does not decide the exponent or 9G: this is a new finite
obligation. The 5-primary groups are trivial but remain represented.
Construct A_p from the SAME proper R in all three primary components.
A Cartesian product of unrelated component images is not A_p.

C149's natural inclusion isomorphism supplies one global coefficient k
mod720 with j(P)-sum kiDi=720Q. At either good prime c*red(Q)∈G and
d|720, so the error is in dG. Thus the SAME k belongs to both local
preimages; within each prime the SAME red(P) supplies all components.
C154 already places every rational doubling-locus point in K496.
Intersect the496 decisions before forming lower projections. Preserve
all620 original mod360 parents and216 mod120 bases, including empties;
compact positions in K496 differ from the original4960 lift positions.
Known vectors0 and(2,0,0) must survive by the rational infinities.
Retention makes no local-global sufficiency or realization claim.

The C146 application must keep signed x,y,z∈Z with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x^5+y³=z^7; r∈Q with
15r^7−35r^6+21r^5=x^5/z^7; w=rz; theta²+theta+9=0;
beta=(z²+wz−3w²)−w(z+w)theta; and EVERY rational(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 provides nonzero uv, the actual point
P=(u/v,((z+w)²+3w²)/v³), and j(P)∈2J(Q). Merely satisfying some
necessary local conditions is not enough to claim an actual image.

C155/C156 and the bad-prime local5 image are not premises for this
independent good-prime condition. No Q-only C147 cover transfers to Fp.
No new modulus, integral full basis, point census, Fermat exclusion,
source1080 assertion or Beal conclusion follows. Complete no-pruning
output is a successful finite result; omitted required rows are incomplete.

##### Read input bindings

Paths are relative to the repository root. The C154 acceptance index
below pins both its canonical count file and its exact K496 certificate;
the new packet must additionally pin all current accepted premises it uses.
Hashes identify these bytes and do not prove the mathematical bridges.

|Repository-relative input|SHA256|
|---|---|
| `artifacts/m2/t173-first-sextic-new-prime720-sieve-v1/verification.md` | `e680e6643bf527f046baa8564b7e5f55a752b3b928a1581a97188f3e841fbb0c` |
| `artifacts/m2/t173-first-sextic-new-prime720-sieve-v1/source-applicability.md` | `1f401bfc1b5e86d5bacc9a5c445fa3aa2a29360c1913a701f1b85070963824a9` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t165-class1-zero-label-v1/statement.txt` | `306fe8dff0976b8410ad438b8841c0f6d0cac08ad91e1e82c5ed392ca65f0d98` |
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |

<a id="s177"></a>

## 177. First sextic primes109 151 sieve

Statements and finite conclusions

**C158.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q its smooth
projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- its
rational infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+].
Let Di=[graph(Ui,Vi)-m] for the ordered signed pairs
(U1,V1)=(X^2-X-8/3,-70X/3+35/3),
(U2,V2)=(X^2-X-26,-245),
(U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3.
Let K157 be the exact accepted364-element coefficient set modulo720
bound by C157 certificate SHA256
4509fc1a8367f0e4c04236b7881fa195259543766757ffdb813c335055e2215c.
Retain ALL its original620 modulo360 parents and216 modulo120 bases.

Fix B={109,113,127,131,137,139,149,151}. Every displayed monic
sextic reduction at p inB is squarefree. The complete records
(p,n1=#C(Fp),n2=#C(Fp^2),N=#J(Fp),whole2/3/5 primary sizes) are
(109,121,11785,13104,(16,9,1)),
(113,144,12696,16603,(1,1,1)),
(127,128,16246,16188,(4,3,1)),
(131,132,16900,17031,(1,3,1)),
(137,162,18852,22411,(1,1,1)),
(139,140,19782,19552,(32,1,1)),
(149,150,22504,22353,(1,3,1)),
(151,147,22525,21916,(4,1,1)).
Both original infinities enter n1 and n2; N=(n1^2+n2)/2-p.
The EXACT selected set S={good p inB:each whole2/3/5 primary
order<=128 and(9 divides N or5 divides N)} is {109}.

For p inS and ell=2,3,5 let Gp,ell be the WHOLE ell-primary
subgroup of J(Fp), cp,ell=N/|Gp,ell|, d=(16,9,5), and
Qp,ell=Gp,ell/(dell*Gp,ell). Let Ap be the joint tuples
(cp,ell*[R-red_p(I+)])_ell in these ordered quotients as R ranges
over ALL proper C_p(Fp), using the SAME R across all components.
At109 the whole orders are(16,9,1), cofactors(819,1456,13104),
dG sizes(1,1,1), quotient sizes(16,9,1), and |A109|=93.
Define Knew={k inK157:(sum_i ki*cp,ell*red_p(Di))_ell is inAp
for EVERY p inS}. Then |Knew|=340, excluding24 prior720 vectors,
and Knew contains(0,0,0),(2,0,0).

Its modulo360 projection has170 vectors, excluding12 of C157's182;
among ALL620 parent fibers450 are empty and170 have2 lifts.
Its modulo120 projection has72 vectors, excluding6 of C157's78;
among ALL216 aggregate fibers144 are empty,12 have2 lifts,
22 have4 lifts and38 have6 lifts. Aggregate counts count720 vectors.
Every compact decision uses the364 ordered input indices in46bytes
with FOUR zero high padding bits. Expanded indices belong to the
ORIGINAL4960 domain8j+4z1+2z2+z3 and its620-byte bitmap.
The120 base(0,24,72) retains parent indices[4,5,6] and original
candidate indices[32,35,45,46,48,51]; base(2,96,48) retains
[28,30,31] and[224,227,244,247,249,250], respectively.

Using C149 and C157, for EVERY P inC(Q) with j(P) in2J(Q),
its unique NATURAL ordered coefficient k modulo720 belongs toKnew.
Its reductions lie in the exact170- and72-element projection sets.
There is no height, denominator, sign, integrality or affine restriction.
The SAME point supplies every primary component, and the SAME k
passes every selected prime; intersection precedes both projections.

In particular, fix theta^2+theta+9=0 and E=Q(theta). For EVERY
signed x,y,z inZ and r inQ with xyz!=0, gcd(|x|,|y|,|z|)=1,
x^5+y^3=z^7 and15r^7-35r^6+21r^5=x^5/z^7, put w=rz and
beta=(z^2+wz-3w^2)-w(z+w)*theta. For EVERY rational pair
(u,v)!=(0,0) with beta=(u+v*theta)^3, accepted C146 gives uv!=0
and P=(u/v,((z+w)^2+3w^2)/v^3) inC(Q) with j(P) in2J(Q).
Every such ACTUAL image therefore satisfies the same necessary
coefficient conditions under these FULL hypotheses.

Retention asserts no rational realization. No full integral basis,
source modulo1080 coset coverage, new local5 theorem, rational-point
census, original Fermat/root exclusion or Beal resolution is asserted.

### Proof

#### T177 — fixed new good-prime conditions on all natural coefficients

Full working-proof target E1. The exact numerical statement is
statement.txt; its finite assertions require the completed canonical
independent checker. This argument establishes the universal implication.
Exact source versions, pages and hypotheses are in source-applicability.md.
Accepted premise statements and file digests are in input-pins.json.

##### 1. Natural coordinates and complete input

Use C134's smooth projective original sextic, C142's signed ordered Di,
I±, m=I++I- and j(P)=[P-I+]. C136 makes H free on D1,D2,D3.
C149 gives the NATURAL inclusion-induced isomorphism
H/720H -> J(Q)/720J(Q), not an assumption that H=J(Q).
Thus every Q inJ(Q) has a unique ordered coefficient modulo720.
By C157 every rational P with j(P) in2J(Q) has this coefficient in
the accepted364-element set, whose certificate SHA256 is
4509fc1a8367f0e4c04236b7881fa195259543766757ffdb813c335055e2215c.

There are no new lifts. The original4960 domain consists of
k_j+360z over620 ordered parents, z in{0,1}³, with index
8j+4z1+2z2+z3. C157's620-byte lift_K_hex decodes exactly its364
K_vectors in increasing original index order. Its K_hex instead
belongs to the previous496-input domain. New masks have46bytes and
FOUR zero high padding bits. Every620 original parent and216 older
base is retained; current projections182/78 do not replace them.

##### 2. Complete counts and good proper reduction

Fix B={109,113,127,131,137,139,149,151}. Each p receives its own
exact primality and derivative-gcd check. For an odd good p, the
original monic squarefree sextic is smooth in the affine chart.
The reciprocal chart t=1/X,s=Y/X³ has constant term1 at t=0 and
two smooth points s=±1, since2s is a unit. These charts form a
projective flat double cover of P¹ over Z_p with geometrically
integral smooth fibers. Six simple tame branch points give genus2.
The sections I± and relative Jacobian therefore meet the Stoll/Milne
good-model, base-change and pointed-reduction hypotheses. A nonconstant
gcd would mark only this displayed model ineligible; it is retained
without asserting an intrinsic bad-reduction classification.

For every good p, the producer enumerates all x and quadratic
characters over Fp and Fp². Independently, the checker enumerates
square multiplicities in both fields, using a certified nonsquare
quadratic extension. Both add the TWO original proper infinities.
Let n1,n2 be the resulting complete curve counts. The genus-two zeta
polynomial is P(T)=1-aT+bT²-paT³+p²T⁴, with
a=p+1-n1 and b=(n1²+n2)/2-(p+1)n1+p. Lombardo's cited zeta
identities give #J(Fp)=P(1)=(n1²+n2)/2-p. Thus the exact integer
N and its prime factorization certify every whole primary order.

The fixed selection is S={good p inB:each2/3/5 primary order<=128
and(9|N or5|N)}. Every ineligible row remains in the record. The cap
is on full group order, not exponent or generated-subgroup size.
The full selected set is computed without predicting group structure.
EmptyS is allowed and retains all364 inputs.

##### 3. Actual signed divisors and whole primary groups

For each selected prime certify a center r with f(r) a nonzero
nonsquare. The binary projective change underlying
u=1/(X-r),v=Y/(X-r)³ gives fr=u⁶f(r+1/u), a smooth even-degree
model with inert infinity fiber m'. The original infinities become
A±=(0,±1). No rational point lies over X=r or over the new infinity,
so complete transformed affine enumeration covers every original
proper point, including the two original infinities.

The identity div(u)=A++A--m' identifies the old baseline with m'.
The signed graph transforms are Ui'=u²Ui(r+1/u)/Ui(r) and
Vi'=u³Vi(r+1/u) moduloUi'. Since Ui divides f-Vi², a zero Ui(r)
would contradict nonsquare f(r). All original denominators are units.
The transform preserves graph lengths and signs, including repeated
and branch support. The actual pointed class is
[R'-A+]=[R'+A--m']. A+ represents zero, A- involves repeated support.
Each row checks the signed identity2D1=[I--I+] and the D3 split at
(1/2,245/8),(3,65), preserving the corrected ordinate conventions.

C148's generic inert canonical representation and composition proof
applies after these hypotheses: Riemann–Roch with canonical divisor
m' gives a unique monic quadratic graph for every nonzero class,
and(1,0) for zero. Independent polynomial/divisor arithmetic covers
cancellation and jets. This is not an odd-degree-only Mumford theorem
or an unproved transfer of the rational C147 cover to finite fields.

For each ell=2,3,5 let g=ell^v_ell(N), c=N/g, G=J(Fp)[ell^infinity].
Multiplication byc kills all other primary parts and is invertible
onG; it maps ontoG but need not be idempotent. The certificate lists
distinct canonical classes inG, exact generation witnesses, orders,
annihilation and ALL addition-table entries. Closure and cardinalityg
then prove this is the WHOLE primary subgroup. A subgroup generated
by the displayed Di alone is insufficient; other sources are allowed.

For d=(16,9,5), form dG from EVERY element and all quotient cosets.
Check every coefficient-map entry against the group law and quotient.
No exponent is inferred from order. Trivial groups and nontrivial dG
are both retained. For EVERY proper point R, take the three classes
c_ell[R-red(I+)] modulo d_ellG_ell and collect their JOINT tuple Ap.
The SAME R supplies every component, so separate component images
and their Cartesian product cannot replace Ap.

##### 4. Exact common decisions and every inherited fiber

Each selected row records all364 local decisions. Its tuple for k
uses the residues modulo16,9,5 because the respective quotients are
killed by these integers. Intersect all selected masks on the SAME
k; only then form Knew and its modulo360/120 projections. All364
optimized decisions are compared against independent scalar reference.
The mask padding must be zero. Expand each retained bit to its
original4960 position, with no new candidate or reordered input.

All620 parent records retain their binary lift indices, including
empty fibers. All216 aggregates retain nonempty parent indices and
ALL original candidate indices above each base; aggregate counts count
720 vectors, not parent fibers. The independent checker reconstructs
every fiber and both projections. Tracked120 bases(0,24,72),(2,96,48)
are reported without a prescribed answer. Known720 vectors0,(2,0,0)
must survive, as they are actual I± coefficients; other lifts need not.

##### 5. Universal necessity and the full actual-image application

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives its unique
natural k inK157 and Q inJ(Q) with j(P)-sum_i kiDi=720Q.
At every selected good prime, proper pointed reduction is defined
for P regardless of denominators or specialization to infinity/branch.
The source-backed Jacobian compatibility sends j(P) to
[red(P)-red(I+)]. Multiplying the equality byc gives error
720c*red(Q). Since c*red(Q) belongs toG and d divides720, this
error lies indG. Hence the coefficient tuple equals the tuple of
the SAME red(P) inAp. The SAME global k passes EVERY selected prime,
so it is inKnew, and its reductions lie in the recorded lower
projection sets.
No height, denominator, sign, integrality or affine restriction occurs.
This is necessity and supplies no local-global sufficiency.

For the C146 application take EVERY signed x,y,z inZ with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x^5+y³=z⁷; EVERY rational r with
15r⁷-35r⁶+21r⁵=x^5/z⁷; w=rz; theta²+theta+9=0;
beta=(z²+wz-3w²)-w(z+w)theta; and EVERY rational pair(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 supplies uv!=0 and the actual point
P=(u/v,((z+w)²+3w²)/v³) onC with j(P) in2J(Q). Therefore every
such image satisfies the new necessary condition. Merely satisfying
some necessary local conditions does not make a point an actual image.

The whole claim is E1: accepted premises, source-backed universal
argument, exact independent finite checks and full semantic review.
Finite independence alone does not give the whole universal claimE3.
C155/C156 are not premises. No full integral basis, rational
realization/census, source1080 coverage, Fermat/root exclusion or Beal
conclusion is asserted.

### Source applicability

#### T177 independent source applicability

Reviewer `/root/t175_review`, 2026-09-27. Read the prospective preflight.
**GO**, conditional on all new exact finite data and review of the whole
universal statement. No target count, group arithmetic or sieve was run
by this source audit. The selected set and pruning outcome are unknown.
No future T177 canonical file is cited as if it already existed.

##### Fixed source editions and count identity

Use Davide Lombardo, *Abelian varieties*, author lecture notes for the
Luxembourg Summer School, 3–7 July2018, 72pages. No later revision or
journal-publication claim is made. [Author PDF](https://people.dm.unipi.it/lombardo/Teaching/VarietaAbeliane1718/Notes.pdf).
I inspected Chapter2, Theorem6.1, p48; Theorem6.2, Remark6.3 and
Example6.4, p49; Remark6.6, p50. The hypotheses are a smooth projective
curve over a finite field, with genus2 here, and the good reduction
bridge when identifying the special Jacobian of the global curve.
For complete proper counts n1,n2 the reciprocal zeta polynomial is

    P(T)=1-a*T+b*T²-p*a*T³+p²*T4,
    a=p+1-n1, b=(n1²+n2)/2-(p+1)n1+p.

Remark6.6 gives #Jac(C)(Fp)=P(1), hence

    N=(n1²+n2)/2-p.

This is an unconditional exact identity, not an approximation or an
inference from a few observed group elements. The archived author PDF
was retrieved HTTP200 on2026-09-20 and is explicitly hash-bound below.
The example's numerical data and its single odd-degree infinity point
are not transferred to our even-degree sextic.

For geometry, reuse the actual editions already inspected in T173/T176:

- Michael Stoll, *Arithmetic of hyperelliptic curves*, author lecture
  notes, screen version8 July2020,46pages; [author PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf).
  Definitions2.1–2.2, pp5–6: proper binary model; paragraph after
  Definition4.9, p21: actual Abel morphism; Theorem4.12, pp22–23 and
  Corollary4.14, p24: Riemann–Roch and rational divisor representatives;
  Lemma4.20, p28: good pointed reduction; Lemma6.3, pp39–40: canonical
  differential divisor, including even degree. The identical edition
  is byte-identical to the archived2026-09-20 retrieval; reuse those
  exact source bytes and provenance rather than infer a newer edition.
- J.S. Milne, *Jacobian Varieties*, corrected author PDF12 June2021,
  originally ChapterVII, *Arithmetic Geometry* (Springer1986);
  [author PDF](https://www.jmilne.org/math/xnotes/JVs.pdf), Theorem8.1
  and discussion, pp27–28: relative Jacobian, base change, and the
  abelian scheme for a smooth family. A section supplies the required
  Picard identification. Reuse the exact archived edition retrieved
  HTTP200 on2026-09-20, not a claim about current research literature.

The archival retrieval record and all three primary PDFs are bound
below. No new download or literature-status claim is necessary for
this application of the fixed editions.

##### New finite hypotheses and exact selection

Every p in B={109,113,127,131,137,139,149,151} must receive an exact
primality/gcd classification. For odd p, monicity and gcd(fbar,fbar')=1
make the affine model smooth. In the reciprocal chart W²=Z6 f(1/Z),
Z=0 gives W=±1 and unit derivative2W. The glued finite double cover
of P1 is smooth and proper with geometrically integral genus-two fibers
and the two infinity sections. This meets the Stoll/Milne hypotheses.
A singular displayed row remains ineligible; it is not a theorem of
intrinsic bad reduction under every possible alternative model.

For each good row count every affine abscissa over Fp and Fp², with
ordinate multiplicities1,2,0 for zero, nonzero square, nonsquare.
The chosen quadratic extension must have a certified nonsquare defining
parameter. Add BOTH original infinity points over BOTH fields. Only
then does the count identity give the whole Jacobian order. Factor N
exactly and retain every classified row, including unselected ones.
No count at this eight-prime domain is supplied by C157.

The prospective selector is EXACTLY

    good && (all whole2/3/5-primary orders <=128) && (9|N or5|N).

Neither the old5|N-only condition nor a cap on observed subgroup,
exponent or quotient replaces this predicate. If S is empty, all364
input vectors remain; this is a complete no-pruning result. If a
required selected row is missing, the contract is incomplete.

##### Groups, actual point images and universal implication

At each selected p, certify a center r with f(r) a nonzero nonsquare.
The invertible proper binary change gives u=1/(X-r),v=Y/(X-r)^3
and an inert degree-six model. The old infinities become A±=(0,±1)
and div(u)=A++A−−m', where m' is the inert new infinity fiber.
No rational point is lost at the removed fiber or new infinity. The
new finite point list must cover all n1 proper points.

C148 proof §§2–3 gives the generic even-degree canonical representation
and divisor composition from Riemann–Roch and the canonical fiber m'.
Its hypotheses hold after the new center/smoothness checks. The transformed
signed graph algebras preserve lengths, including repeated ordinary and
branch support; denominators2,3 and Ui(r) are units. The actual Abel
class is [R'+A−−m'], retaining zero at A+ and repeated support at A−.
The positive2D1 infinity relation and corrected signed D3 split are
convention checks. No odd-degree-only representation theorem, printed
mixed-ordinate typo, or Q-only C147 finite-field transfer is used.

For ell∈{2,3,5}, c=N/ell^v_ell(N) maps onto the whole primary G.
Actual canonical distinct classes, complete closure, annihilation and
the full known primary cardinality establish completeness; Di generation
alone does not. Compute all dG and quotient cosets, d=(16,9,5), without
inferring exponent from order. Each Ap tuple must arise from the SAME
proper point in all components; separate coordinate attainability is
insufficient. Native and independent arithmetic must remain distinct.

C149's natural quotient and C157 provide, for EVERY rational doubling-
locus point, one global k∈K364 with j(P)-sum kiDi=720Q. Proper pointed
reduction and c*red(Q)∈G put this error in dG because d|720. Thus the
SAME k passes every selected prime, using the SAME red(P) within each
prime. This argument covers all rational denominators, heights, signs
and projective locations; it is not extrapolation from the finite table.

The new364-position compact masks have46bytes with FOUR zero upper
padding bits. C157's old compact mask is on496 positions; decode its
accepted original4960-position lift bitmap instead and match K_vectors.
Intersect before projecting, preserve all620/216 inherited records and
original candidate indices, and retain empty fibers. Aggregate counts
count720 vectors, not occupied parents. Known0,(2,0,0) must survive.

The C146 application keeps signed x,y,z∈Z with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x5+y3=z7; r∈Q with
15r7−35r6+21r5=x5/z7; w=rz; theta²+theta+9=0;
beta=(z²+wz−3w²)−w(z+w)theta; and EVERY rational(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 gives uv!=0 and the actual curve point
(u/v,((z+w)²+3w²)/v³) with Abel class in2J(Q). Necessary local
conditions alone do not identify such an image.

C155/C156 are not dependencies of this good-prime argument. No retained
coefficient is asserted rationally realized; no full integral basis,
source1080 coverage, census, Fermat/root exclusion or Beal conclusion
follows. Full E1 requires both complete new finite verification and
semantic review of the full theorem; finite independence alone is not E3.

##### Exact source and prior-proof bindings

Paths are relative to the repository root. The C157 index binds its
accepted K364 certificate. These hashes identify read source bytes;
their existence is not mathematical evidence without the arguments.

|Repository-relative file|SHA256|
|---|---|
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf` | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/retrieval.json` | `c9edb5b548a17b87e0a5051715353a9a3be516f0868185a5c185ac52fb9b981d` |
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t173-first-sextic-new-prime720-sieve-v1/source-applicability.md` | `1f401bfc1b5e86d5bacc9a5c445fa3aa2a29360c1913a701f1b85070963824a9` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t165-class1-zero-label-v1/statement.txt` | `306fe8dff0976b8410ad438b8841c0f6d0cac08ad91e1e82c5ed392ca65f0d98` |
| `artifacts/m2/t176-first-sextic-primes73-103-sieve-v1/verification.md` | `06f65dce691733b56b8801e85fa7197d9776ba84a76bba2f502ae0cbab1e92ea` |

<a id="s178"></a>

## 178. First sextic prime139 sieve

Statements and finite conclusions

**C159.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q its smooth
projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- the rational
infinities with Y/X^3=+1 and -1, m=I++I-, j(P)=[P-I+]. Let
Di=[graph(Ui,Vi)-m] for the ordered signed pairs
(U1,V1)=(X^2-X-8/3,-70X/3+35/3),
(U2,V2)=(X^2-X-26,-245),
(U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3.
Let K158 be the exact accepted340-element coefficient set modulo720,
bound by C158 certificate SHA256
19871c5c44fdb4437093578f70c14f813dd74882390230f188488d29ed7bf02a,
retaining all original620 mod360 parents and216 mod120 bases.

At p139 the accepted good displayed model has140 proper points over
Fp,19782 overFp^2 and N=#J(Fp)=19552. Put Gell=J(Fp)[ell^infinity]
for ell=2,3,5, cell=N/|Gell| and d=(16,9,5). The WHOLE primary
orders are(32,1,1), cofactors(611,19552,19552), actual dG sizes
(1,1,1) and quotient sizes(32,1,1). Let A139 be the joint image
of ALL proper R inC_p(Fp), consisting of the tuples
(cell*[R-red(I+)])_ell modulo dell*Gell with the SAME R across
all components. Then |A139|=31.

Under G2/(16G2)=G2, the first component ofA139 contains ALL2G2,
which has8 elements. Consequently for EVERY k in(Z/720Z)^3 with
each coordinate even, its tuple(sum_i ki*cell*red(Di))_ell lies
inA139. This concerns passing the139 condition only; arbitrary even
k is not thereby asserted to lie inK158 or have a rational realization.

Define Knew={k inK158:(sum_i ki*cell*red(Di))_ell belongs toA139}.
Then Knew=K158: all340 inputs are retained. Its projections have
170 elements modulo360 and72 modulo120. All620 parent fibers have
histogram{0:450,2:170}; all216 aggregate fibers have histogram
{0:144,2:12,4:22,6:38}, counting720 vectors. The known coefficients
(0,0,0),(2,0,0) survive. The120 base(0,24,72) retains parent
indices[4,5,6] and original candidate indices[32,35,45,46,48,51];
base(2,96,48) retains[28,30,31] and[224,227,244,247,249,250].
New340-bit masks occupy43bytes with four zero high padding bits;
expanded indices use the original4960 domain8j+4z1+2z2+z3.

For EVERY P inC(Q) with j(P) in2J(Q), its unique NATURAL C149
ordered coefficient k modulo720 lies inKnew and its reductions lie
in the stated170- and72-element projections. There is no height,
denominator, integrality, sign or affine restriction. No equality
H=J(Q) or local spanning byDi is assumed.

In particular, fix theta^2+theta+9=0 and E=Q(theta). For EVERY
signed x,y,z inZ and r inQ with xyz!=0,gcd(|x|,|y|,|z|)=1,
x^5+y^3=z^7 and15r^7-35r^6+21r^5=x^5/z^7, put w=rz,
beta=(z^2+wz-3w^2)-w(z+w)*theta. For EVERY rational(u,v)!=(0,0)
with beta=(u+v*theta)^3, C146 gives uv!=0 and
P=(u/v,((z+w)^2+3w^2)/v^3) inC(Q) with j(P) in2J(Q).
Every such ACTUAL image satisfies the stated necessary condition
under these FULL hypotheses.

This is an exact non-pruning condition with its universal explanation.
It asserts no rational realization/census, full integral basis,
source1080 coverage, local5 coordinates, Fermat/root exclusion or
Beal conclusion.

### Proof

#### T178 — the full139 condition on every rational doubling-locus point

Working-proof target E1. statement.txt gives the exact conclusion and
finite result. input-pins.json binds accepted C134,C136,C142,C146,
C148,C149,C158; source-applicability.md gives the primary hypotheses.
The universal deduction below is separate from finite enumeration.

##### 1. Exact natural input

Keep the original smooth projective genus2 curve Y²=f(X), the signed
ordered Di and I±, m=I++I-, j(P)=[P-I+] ofC134/C142/C149.
C136 makes H free onD1,D2,D3; C149 gives the NATURAL isomorphism
H/720H -> J(Q)/720J(Q). Every J(Q) class therefore has a unique
ordered coefficient modulo720, without an assumption H=J(Q).
C158 places the coefficient of EVERY P with j(P) in2J(Q) inK340.

Its certificate19871c5c44fdb4437093578f70c14f813dd74882390230f188488d29ed7bf02a
binds the input. Decode the620-byte original4960-domain lift bitmap
above all620 mod360 parents, index8j+4z1+2z2+z3, to recover the340
ordered K_vectors. The old compact K_hex uses364 input positions.
The NEW43-byte340 masks have four zero high padding bits. Retain all
216 older mod120 bases, including fibers already empty inC158.

##### 2. Actual proper geometry and signed classes

C158 certifies squarefree displayed reduction at139, complete proper
n1=140 and n2=19782, N=#J(F139)=19552, and whole primary orders
(32,1,1). These accepted counts already include BOTH original infinity
points over both fields. This task computes new groups and point images,
not new counts;139 is mandatory without the old9-or5 selection rule.

Odd characteristic, squarefree monic sextic, and reciprocal infinity
equation s²=1-6t+69t²-38t³+6t⁴-240t⁵+1057t⁶ give a smooth
proper pointed genus2 family over Z139. At t=0 the two sections have
unit derivative2s. The relative Jacobian and good pointed reduction
satisfy the cited Stoll/Milne hypotheses for all rational points.

Choose a verified nonzero nonsquare f(r). The invertible proper binary
change underlying u=1/(X-r),v=Y/(X-r)³ gives the smooth inert model
v²=u⁶f(r+1/u). No rational point lies over the old center or the new
infinity; the old infinities become A±=(0,±1). Enumerating all original
affine points and both original infinities gives all140 proper points.
The two enumerations and their images are reconstructed independently.

Writing m' for the new inert infinity fiber, div(u)=A++A--m' equates
the old and new degree2 baselines. The transformed signed graphs are
Ui'=u²Ui(r+1/u)/Ui(r), Vi'=u³Vi(r+1/u) moduloUi'. All original
denominators are units. Ui(r)!=0 because Ui|f-Vi² and f(r) is
nonsquare. This preserves graph lengths/classes including repeated
and branch support. The actual Abel class is[R'-A+]=[R'+A--m'].
Explicit checks preserve2D1=[I--I+] and the D3 split at the corrected
points(1/2,245/8),(3,65). Both infinity signs and repeated support
are retained, not replaced by an affine subset or a changed basepoint.

C148's generic even-degree construction, proved from Riemann–Roch
with canonical divisor m', gives each nonzero class a unique monic
quadratic graph and represents zero by(1,0). Its exact composition
handles cancellation and jets. The independent polynomial/divisor
engine implements this law separately from Sage. No odd-degree-only
Mumford assertion or rational-only C147 cover is transferred.

##### 3. Whole groups, actual quotients and the complete image

For ell2,3,5 put G=J(F139)[ell^infinity], g=ell^v_ell(N), c=N/g.
Multiplication byc kills the other primary parts and is invertible
onG, so maps ontoG; it need not be idempotent. The cofactors are
(611,19552,19552). The certificate gives distinct canonical classes,
generation witnesses, exact orders, annihilation and every addition.
Closure and cardinalityg prove the classes form the WHOLE primary
group, regardless of whether Di alone generate it. Both trivial
components are retained. The E0 branch-orbit group prediction is
unnecessary and is not a premise of this argument.

For d=(16,9,5) form dG from EVERY element and partitionG into its
actual cosets. Check every coefficient-map entry in(Z/dZ)³ against
the full law. No exponent is inferred from group order, and no
global saturation statement is used to infer local spanning byDi.
For ALL140 proper points R form the joint tuple
(c_ell*[R-red(I+)])_ell modulo d_ellG_ell. The SAME R supplies all
components; the image A139 consists exactly of these joint tuples.

For every one of the340 ordered inputs retain k precisely when its
joint coefficient tuple belongs toA139. Independent scalar reference
checks every optimized decision. Expand the correctly padded mask to
the original4960 positions; then form both lower projections. Every
one of620 parent fibers and216 aggregates remains, including empty
ones. Aggregates count720 vectors, not nonempty parent fibers. Known
0,(2,0,0) must survive byI±; other inputs have no prescribed outcome.
The exact tracked bases and original indices are reported. An unchanged
set is a valid complete outcome and is not evidence of realization.

The full canonical table gives2G element indices
[2,13,14,15,16,19,20,23]; applying its actual coset map gives exactly
the same eight labels. Every tuple(a,0,0) for these labels occurs inA139;
the only absent joint tuple in the32-element quotient is(31,0,0).
The bound doubling-containment.json records these direct finite
consequences, independently reviewed against the complete certificate.
Therefore EVERY even integer coefficient vector passes the139 condition:
writing ki=2hi, its2-primary sum is2*sum_i hi*c*red(Di), in2G.
No generation ofG byDi or search over additional coefficients is used.
This corollary concerns passing139 only; an arbitrary even triple is
not asserted to belong toK158 or to be realized by a rational point.
All340 accepted inputs are even, explaining Knew=K158 without hiding
or skipping their independently checked individual decisions/fibers.

##### 4. Universal necessity and full actual-image hypotheses

For ANY rational P with j(P) in2J(Q), §1 supplies unique natural
k inK340 and Q inJ(Q) such that j(P)-sumkiDi=720Q. Proper pointed
reduction at139 sends j(P) to[red(P)-red(I+)], including arbitrary
denominators and specialization to infinity or branch points. Applyc
to this equality. Since c*red(Q) is inG and d divides720, its error
720c*red(Q) is indG. Thus the coefficient tuple equals the tuple of
the SAME red(P) inA139. Consequently k is in the computed subset
and its reductions lie in the computed projection sets. There is no
height, denominator, integrality, sign or affine restriction, and no
claim of local-global sufficiency.

In the C146 application retain EVERY signed x,y,z inZ with xyz!=0,
gcd(|x|,|y|,|z|)=1,x^5+y³=z⁷; EVERY r inQ satisfying
15r⁷-35r⁶+21r⁵=x^5/z⁷; w=rz, theta²+theta+9=0;
beta=(z²+wz-3w²)-w(z+w)theta; and EVERY rational(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 gives uv!=0 and the actual point
(u/v,((z+w)²+3w²)/v³) onC with Abel class in2J(Q). Therefore
every such image satisfies this same necessary condition. Merely
satisfying selected local restrictions does not identify an actual image.

Full E1 requires this universal argument, accepted premises, all exact
finite checks and independent semantic GO. Finite independence alone
is not fullE3. C155/C156 are not dependencies. No integral full basis,
source1080 coverage, rational realization/census, original Fermat/root
exclusion or Beal conclusion is asserted.

### Source applicability

#### math_verdict

**GO for source applicability, conditional on the new complete finite
certificate and final universal-proof review.** Reviewer
`/root/t175_review`, 2026-09-27 UTC. I read the fixed T178 preflight and
accepted C158 statement/index and count row. C158 is supported E1 and
its current controller statement matches the archived statement.
No target count, group computation or sieve was run by this review.

C158 already proves squarefreeness at139 and the proper counts
`n1=140, n2=19782, N=19552=2^5*13*47`, including both infinities over
both fields. Thus the whole primary orders are `(32,1,1)`. These are
accepted premises, not new T178 counts. Prime139 was excluded only by
T177's selector; that does not prohibit this prospectively mandatory
singleton condition. Its group structure, actual `16G`, point image
and pruning outcome remain to be certified. The E0 branch-orbit
prediction is unnecessary and must not substitute for these checks.

Reuse the fixed primary editions inspected in T173/T176/T177:

- Michael Stoll, *Arithmetic of hyperelliptic curves*, author screen
  edition 8 July2020,46pages: Definitions2.1–2.2, pp5–6; Abel morphism
  after Definition4.9, p21; Theorem4.12, pp22–23; Corollary4.14, p24;
  Lemma4.20, p28; Lemma6.3, pp39–40. These supply the proper binary
  model, actual pointed morphism, Riemann–Roch, divisor representatives,
  good pointed reduction and even-degree canonical differential.
- J.S. Milne, *Jacobian Varieties*, corrected author edition
  12 June2021, originally the1986 *Arithmetic Geometry* chapter:
  Theorem8.1 and following discussion, pp27–28, for the relative
  Jacobian, base change and the abelian scheme of a smooth family.

The exact primary PDFs and T177's retrieval/version record are bound
below. Their official URLs are recorded in that source memo. The
archived retrieval was HTTP200 on2026-09-20. This is reuse of fixed
editions, with no new download or claim about latest literature.

The original monic squarefree sextic at the odd prime139 and the
reciprocal infinity chart with derivative `2s` a unit give a smooth
proper genus-two family over Z139 with both infinity sections. These
satisfy the pointed reduction and relative Jacobian hypotheses. All
rational points and all global Jacobian classes reduce, regardless of
affine denominators or specialization to infinity or a branch point.

The new nonsquare center must be checked. Its proper coordinate change
gives the inert even-degree model, with `A±=(0,±1)` and
`div(u)=A++A--m'`. The denominator primes2,3 are units at139, while
`Ui(r)!=0` follows from `Ui|f-Vi^2` and nonsquare `f(r)`. Thus graph
algebras preserve signs and lengths, including repeated and branch
support. The actual Abel class is `[R'+A--m']`, not an unpointed graph
class. C148 proof §§2–3 supplies the generic canonical representation
and composition proof from Riemann–Roch; no Q-only C147 statement or
odd-degree-only arithmetic theorem is transferred. Retain the C142
positive infinity relation and corrected D3 ordinate convention.

For each whole primary group, the cofactor `(611,19552,19552)` maps
onto it but need not be idempotent. Canonical distinct classes,
annihilation, full closure and known cardinality must establish
completeness; Di generation alone cannot. Compute actual `dG` for
`d=(16,9,5)` over every group element, retaining the trivial3/5
components. Do not infer exponent from order32. Every joint tuple
must use the same one of all140 proper points, including both old
infinities. The finite certificate must test every current coefficient.

C149's natural inclusion-induced quotient isomorphism and C158 supply
one global coefficient `k in K340` and
`j(P)-sum(ki*Di)=720Q` for every rational doubling-locus point. Reducing
this relation properly and multiplying by the cofactor puts the error
in `dG`, since `c*red(Q)` lies in the whole primary group and `d|720`.
This proves necessity without `H=J(Q)` or `Q in H`. The same reduced
point gives all components, and projection follows the exact condition.

#### scope_verdict

**GO.** Use C158's620-byte original4960-position bitmap to recover all
340 inputs in increasing original-index order; its compact K_hex still
has364 positions. The new340-position masks have43bytes and four zero
high bits. Retain every original620 parent and216 aggregate fiber,
including empty fibers and the tracked original indices. No new lift
domain, selector or target count is authorized. Unchanged340 is a
complete possible outcome.

The C146 application must retain signed integral `x,y,z`, `xyz!=0`,
`gcd(|x|,|y|,|z|)=1`, `x^5+y^3=z^7`, rational r satisfying
`15r^7-35r^6+21r^5=x^5/z^7`, `w=rz`, `theta^2+theta+9=0`,
`beta=(z^2+wz-3w^2)-w(z+w)*theta`, and every rational nonzero pair
with `beta=(u+v*theta)^3`. C146 then supplies `uv!=0` and the actual
point `(u/v,((z+w)^2+3w^2)/v^3)` in the doubling locus. Necessary
local conditions alone do not establish actual-image membership.
C155/C156 and the E0 structure prediction are not dependencies.
No realization, full integral basis, census, Fermat/root exclusion or
Beal conclusion follows. Full E1 still requires semantic review of the
complete final statement, not merely independent finite arithmetic.

#### operational_notes

No source blocker. The following repository-relative bindings identify
the actual primary bytes, accepted arguments and prior finite input.
T177's source memo binds the archival retrieval record; C158's index
binds its exact statement, proof and independent count verification.
No future T178 canonical file is presumed to exist.

| File | SHA256 |
|---|---|
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/source-applicability.md` | `c9b315005fc583aff4aed5452499289547677b4576ca37fa7d03b0aa80385431` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t165-class1-zero-label-v1/statement.txt` | `306fe8dff0976b8410ad438b8841c0f6d0cac08ad91e1e82c5ed392ca65f0d98` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/verification.md` | `f59a1d063732737b25353dd66985c90f8fb7d764b8618044d098e38c1ae6901c` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/runs/canonical-v1/counts.json` | `5ac6a5e8d9a1e2bc07bf5f1b860e9760962b19e420328cb7a65b6071a2d35d6b` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/runs/canonical-v1/certificate.json` | `19871c5c44fdb4437093578f70c14f813dd74882390230f188488d29ed7bf02a` |

<a id="s179"></a>

## 179. First sextic primes157 239 sieve

Statements and finite conclusions

**C160.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q its smooth
projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- the rational
infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let
Di=[graph(Ui,Vi)-m] for the ordered signed pairs
(U1,V1)=(X^2-X-8/3,-70X/3+35/3),
(U2,V2)=(X^2-X-26,-245),
(U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3.
Let K159 be the exact accepted 340-element coefficient set modulo720,
bound by C159 certificate SHA256
aa39e97cc7dadc35ef66540010c9e83a2fe9db9bc5e8a5646b6ddb99bfc86ad5,
with all original620 mod360 parents and216 mod120 bases retained.

For EVERY p in B=[157,163,167,173,179,181,191,193,197,199,211,223,
227,229,233,239], the displayed reduction is good. The complete proper
counts n1=#C(Fp), n2=#C(Fp^2), Jacobian order N=(n1^2+n2)/2-p and
WHOLE 2/3/5-primary orders are exactly the following rows
(p,n1,n2,N;whole_primary_orders):
(157,158,24028,24339;1,3,1)
(163,164,26254,26412;4,3,1)
(167,168,28108,27999;1,27,1)
(173,174,30550,30240;32,27,5)
(179,180,32704,32373;1,27,1)
(181,182,33270,33016;8,1,1)
(191,192,36646,36564;4,3,1)
(193,194,37990,37620;4,9,5)
(197,198,39204,39007;1,1,1)
(199,200,40182,39892;4,1,1)
(211,229,44389,48204;4,9,1)
(223,224,49852,49791;1,3,1)
(227,228,52420,51975;1,27,25)
(229,230,53262,52852;4,1,1)
(233,204,54456,47803;1,1,1)
(239,240,57478,57300;4,3,25)
The fixed selector good AND each whole primary order<=128 AND
(9|N OR 5|N) selects EXACTLY S=[167,173,179,193,211,227,239].

For each p in S and ell=2,3,5, put Gell=J(Fp)[ell^infinity],
cell=N/|Gell| and d=(16,9,5). Let Ap be the joint image of ALL
proper R in C_p(Fp), consisting of (cell*[R-red(I+)])_ell modulo
dell*Gell, using the SAME R across all three components. The actual
cofactors, actual dG sizes, quotient sizes, joint-image cardinalities
and numbers of K159 coefficients passing EACH individual condition
are exactly:
p=167: c=(27999, 1037, 27999), |dG|=(1, 1, 1), |G/dG|=(1, 27, 1), |Ap|=27, local_survivors=340.
p=173: c=(945, 1120, 6048), |dG|=(1, 1, 1), |G/dG|=(32, 27, 5), |Ap|=168, local_survivors=16.
p=179: c=(32373, 1199, 32373), |dG|=(1, 1, 1), |G/dG|=(1, 27, 1), |Ap|=27, local_survivors=340.
p=193: c=(9405, 4180, 7524), |dG|=(1, 1, 1), |G/dG|=(4, 9, 5), |Ap|=106, local_survivors=176.
p=211: c=(12051, 5356, 48204), |dG|=(1, 1, 1), |G/dG|=(4, 9, 1), |Ap|=34, local_survivors=244.
p=227: c=(51975, 1925, 2079), |dG|=(1, 1, 5), |G/dG|=(1, 27, 5), |Ap|=103, local_survivors=228.
p=239: c=(14325, 19100, 2292), |dG|=(1, 1, 1), |G/dG|=(4, 3, 25), |Ap|=166, local_survivors=176.
These certify entire primary groups, including trivial components;
no Di-spanning or cofactor-idempotence assumption is made.

Define K160={k in K159: for EVERY p in S the tuple
(sum_i ki*cell*red(Di))_ell belongs to Ap}. Then K160 consists
of EXACTLY these16 vectors modulo720, in original-index order:
(0, 0, 0)
(0, 360, 360)
(480, 0, 240)
(480, 360, 600)
(360, 180, 540)
(360, 540, 180)
(120, 180, 60)
(120, 540, 420)
(2, 0, 0)
(2, 360, 360)
(242, 0, 480)
(242, 360, 120)
(362, 180, 540)
(362, 540, 180)
(602, 180, 300)
(602, 540, 660)
It equals the p173 restriction of K159; the other six selected
conditions retain every one of these16 vectors. Its mod360
projection has8 elements and its mod120 projection is exactly
{(0,0,0),(0,60,60),(2,0,0),(2,60,60)}. All620 parent fibers are
retained, with histogram{0:612,2:8}. All216 aggregate fibers are
retained, with histogram{0:212,4:4}, counting720 vectors.
Both tracked bases(0,24,72),(2,96,48) have EMPTY fibers, with no
retained parent or original candidate indices. Both actual infinity
coefficients(0,0,0),(2,0,0) survive. All340 local/common decisions
use43-byte masks with four zero high padding bits; expanded indices
remain in the original4960 domain8j+4z1+2z2+z3.

For EVERY P in C(Q) with j(P) in 2J(Q), its unique NATURAL C149
ordered coefficient k modulo720 belongs to K160, and its reductions
belong to the stated8- and4-element projection sets. This covers
all heights, denominators, signs and projective specializations;
H=J(Q) is not assumed.

In particular, fix theta^2+theta+9=0 and E=Q(theta). For EVERY
signed x,y,z in Z and r in Q with xyz!=0,gcd(|x|,|y|,|z|)=1,
x^5+y^3=z^7 and15r^7-35r^6+21r^5=x^5/z^7, put w=rz and
beta=(z^2+wz-3w^2)-w(z+w)*theta. For EVERY rational(u,v)!=(0,0)
with beta=(u+v*theta)^3, C146 gives uv!=0 and the ACTUAL point
P=(u/v,((z+w)^2+3w^2)/v^3) in C(Q) with j(P) in 2J(Q).
Every such actual image satisfies the stated necessary condition
under these FULL hypotheses.

No rational realization/census, full integral basis, source1080
coverage, local5 coordinates, Fermat/root exclusion or Beal conclusion
is asserted. Counts at rejected primes do not assert computed groups
or point images there. The full universal result has working level E1.

### Proof

#### T179 — fixed new good-prime conditions on all natural coefficients

Full working-proof target E1. The exact numerical statement is
statement.txt; its finite assertions require the completed canonical
independent checker. This argument establishes the universal implication.
Exact source versions, pages and hypotheses are in source-applicability.md.
Accepted premise statements and file digests are in input-pins.json.

##### 1. Natural coordinates and complete input

Use C134's smooth projective original sextic, C142's signed ordered Di,
I±, m=I++I- and j(P)=[P-I+]. C136 makes H free on D1,D2,D3.
C149 gives the NATURAL inclusion-induced isomorphism
H/720H -> J(Q)/720J(Q), not an assumption that H=J(Q).
Thus every Q inJ(Q) has a unique ordered coefficient modulo720.
By C159 every rational P with j(P) in2J(Q) has this coefficient in
the accepted340-element set, whose certificate SHA256 is
aa39e97cc7dadc35ef66540010c9e83a2fe9db9bc5e8a5646b6ddb99bfc86ad5.

There are no new lifts. The original4960 domain consists of
k_j+360z over620 ordered parents, z in{0,1}³, with index
8j+4z1+2z2+z3. C159's620-byte lift_K_hex decodes exactly its340
K_vectors in increasing original index order. Its compact K_hex also
uses340 positions, but original lift_K_hex fixes the inherited indices.
New masks have43bytes and
FOUR zero high padding bits. Every620 original parent and216 older
base is retained; current projections170/72 do not replace them.

##### 2. Complete counts and good proper reduction

Fix B={157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239}.
Each p receives its own
exact primality and derivative-gcd check. For an odd good p, the
original monic squarefree sextic is smooth in the affine chart.
The reciprocal chart t=1/X,s=Y/X³ has constant term1 at t=0 and
two smooth points s=±1, since2s is a unit. These charts form a
projective flat double cover of P¹ over Z_p with geometrically
integral smooth fibers. Six simple tame branch points give genus2.
The sections I± and relative Jacobian therefore meet the Stoll/Milne
good-model, base-change and pointed-reduction hypotheses. A nonconstant
gcd would mark only this displayed model ineligible; it is retained
without asserting an intrinsic bad-reduction classification.

For every good p, the producer enumerates all x and quadratic
characters over Fp and Fp². Independently, the checker enumerates
square multiplicities in both fields, using a certified nonsquare
quadratic extension. Both add the TWO original proper infinities.
Let n1,n2 be the resulting complete curve counts. The genus-two zeta
polynomial is P(T)=1-aT+bT²-paT³+p²T⁴, with
a=p+1-n1 and b=(n1²+n2)/2-(p+1)n1+p. Lombardo's cited zeta
identities give #J(Fp)=P(1)=(n1²+n2)/2-p. Thus the exact integer
N and its prime factorization certify every whole primary order.

The fixed selection is S={good p inB:each2/3/5 primary order<=128
and(9|N or5|N)}. Every ineligible row remains in the record. The cap
is on full group order, not exponent or generated-subgroup size.
The full selected set is computed without predicting group structure.
EmptyS is allowed and retains all340 inputs.

##### 3. Actual signed divisors and whole primary groups

For each selected prime certify a center r with f(r) a nonzero
nonsquare. The binary projective change underlying
u=1/(X-r),v=Y/(X-r)³ gives fr=u⁶f(r+1/u), a smooth even-degree
model with inert infinity fiber m'. The original infinities become
A±=(0,±1). No rational point lies over X=r or over the new infinity,
so complete transformed affine enumeration covers every original
proper point, including the two original infinities.

The identity div(u)=A++A--m' identifies the old baseline with m'.
The signed graph transforms are Ui'=u²Ui(r+1/u)/Ui(r) and
Vi'=u³Vi(r+1/u) moduloUi'. Since Ui divides f-Vi², a zero Ui(r)
would contradict nonsquare f(r). All original denominators are units.
The transform preserves graph lengths and signs, including repeated
and branch support. The actual pointed class is
[R'-A+]=[R'+A--m']. A+ represents zero, A- involves repeated support.
Each row checks the signed identity2D1=[I--I+] and the D3 split at
(1/2,245/8),(3,65), preserving the corrected ordinate conventions.

C148's generic inert canonical representation and composition proof
applies after these hypotheses: Riemann–Roch with canonical divisor
m' gives a unique monic quadratic graph for every nonzero class,
and(1,0) for zero. Independent polynomial/divisor arithmetic covers
cancellation and jets. This is not an odd-degree-only Mumford theorem
or an unproved transfer of the rational C147 cover to finite fields.

For each ell=2,3,5 let g=ell^v_ell(N), c=N/g, G=J(Fp)[ell^infinity].
Multiplication byc kills all other primary parts and is invertible
onG; it maps ontoG but need not be idempotent. The certificate lists
distinct canonical classes inG, exact generation witnesses, orders,
annihilation and ALL addition-table entries. Closure and cardinalityg
then prove this is the WHOLE primary subgroup. A subgroup generated
by the displayed Di alone is insufficient; other sources are allowed.

For d=(16,9,5), form dG from EVERY element and all quotient cosets.
Check every coefficient-map entry against the group law and quotient.
No exponent is inferred from order. Trivial groups and nontrivial dG
are both retained. For EVERY proper point R, take the three classes
c_ell[R-red(I+)] modulo d_ellG_ell and collect their JOINT tuple Ap.
The SAME R supplies every component, so separate component images
and their Cartesian product cannot replace Ap.

##### 4. Exact common decisions and every inherited fiber

Each selected row records all340 local decisions. Its tuple for k
uses the residues modulo16,9,5 because the respective quotients are
killed by these integers. Intersect all selected masks on the SAME
k; only then form Knew and its modulo360/120 projections. All340
optimized decisions are compared against independent scalar reference.
The mask padding must be zero. Expand each retained bit to its
original4960 position, with no new candidate or reordered input.

All620 parent records retain their binary lift indices, including
empty fibers. All216 aggregates retain nonempty parent indices and
ALL original candidate indices above each base; aggregate counts count
720 vectors, not parent fibers. The independent checker reconstructs
every fiber and both projections. Tracked120 bases(0,24,72),(2,96,48)
are reported without a prescribed answer. Known720 vectors0,(2,0,0)
must survive, as they are actual I± coefficients; other lifts need not.

##### 5. Universal necessity and the full actual-image application

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives its unique
natural k inK159 and Q inJ(Q) with j(P)-sum_i kiDi=720Q.
At every selected good prime, proper pointed reduction is defined
for P regardless of denominators or specialization to infinity/branch.
The source-backed Jacobian compatibility sends j(P) to
[red(P)-red(I+)]. Multiplying the equality byc gives error
720c*red(Q). Since c*red(Q) belongs toG and d divides720, this
error lies indG. Hence the coefficient tuple equals the tuple of
the SAME red(P) inAp. The SAME global k passes EVERY selected prime,
so it is inKnew, and its reductions lie in the recorded lower
projection sets.
No height, denominator, sign, integrality or affine restriction occurs.
This is necessity and supplies no local-global sufficiency.

For the C146 application take EVERY signed x,y,z inZ with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x^5+y³=z⁷; EVERY rational r with
15r⁷-35r⁶+21r⁵=x^5/z⁷; w=rz; theta²+theta+9=0;
beta=(z²+wz-3w²)-w(z+w)theta; and EVERY rational pair(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 supplies uv!=0 and the actual point
P=(u/v,((z+w)²+3w²)/v³) onC with j(P) in2J(Q). Therefore every
such image satisfies the new necessary condition. Merely satisfying
some necessary local conditions does not make a point an actual image.

The whole claim is E1: accepted premises, source-backed universal
argument, exact independent finite checks and full semantic review.
Finite independence alone does not give the whole universal claimE3.
C155/C156 are not premises. No full integral basis, rational
realization/census, source1080 coverage, Fermat/root exclusion or Beal
conclusion is asserted.

### Source applicability

#### math_verdict

**GO for source applicability, conditional on complete new finite
verification and final statement/proof review.** Independent reviewer
`/root/t175_review`, 2026-09-27 UTC. I read the prospective T179
preflight and current accepted C159 statement/index. C159 is supported
E1, its controller statement matches the archived statement, and its
canonical certificate supplies the exact340-element input. No target
count, group computation or sieve was run by this source review.

The source arguments are not restricted to primes at most151. They
apply to a smooth projective genus-two curve over a finite field and
to a smooth proper pointed model over the relevant local integers.
Every new prime must independently meet those hypotheses. No older
numerical count, group table or prime139 non-pruning explanation may
be transferred to this new domain.

Reuse the exact primary editions already inspected in T173/T176/T177:

- Davide Lombardo, *Abelian varieties*, author notes for the Luxembourg
  Summer School3–7 July2018,72pages. Chapter2, Theorem6.1 p48,
  Theorem6.2/Remark6.3/Example6.4 p49, and Remark6.6 p50 give the
  reciprocal zeta polynomial, its count coefficients and
  `#Jac(C)(Fp)=P(1)`. With complete proper counts n1,n2 and genus2,
  `P(T)=1-aT+bT^2-paT^3+p^2T^4`, where `a=p+1-n1` and
  `b=(n1^2+n2)/2-(p+1)n1+p`. Consequently
  `N=(n1^2+n2)/2-p`, exactly and unconditionally. No single infinity
  from an odd-degree example is transferred to this monic sextic.
- Michael Stoll, *Arithmetic of hyperelliptic curves*, author screen
  version8 July2020,46pages. Definitions2.1–2.2 pp5–6 give the proper
  binary model; the paragraph after Definition4.9 p21 gives the actual
  Abel morphism; Theorem4.12 pp22–23 and Corollary4.14 p24 give the
  Riemann–Roch/divisor facts; Lemma4.20 p28 gives good pointed
  reduction; Lemma6.3 pp39–40 includes the even-degree canonical
  differential. C148 supplies the corrected composition argument,
  without the printed repeated-ordinate typo or an odd-degree theorem.
- J.S. Milne, *Jacobian Varieties*, corrected author PDF12 June2021,
  originally the1986 *Arithmetic Geometry* chapter. Theorem8.1 and
  discussion pp27–28 supply the relative Jacobian, base change and
  the abelian scheme of a smooth family with the required section.

Actual PDFs are hash-bound below. Their official URLs, fixed versions
and archived HTTP200 retrieval on2026-09-20 are recorded in T177's
bound source memo and its retrieval record. These are fixed editions,
not claims about the latest literature; no duplicate download is needed.

For every p in the fixed16-element B, require exact primality and
`gcd(fbar,fbar')`. For a good odd row the squarefree affine model is
smooth, while the reciprocal chart has infinity sections s=±1 and
unit derivative2s. The glued finite double cover is a smooth proper
genus-two family. Both original infinities are rational over Fp and
Fp² and must enter both complete counts. The quadratic extension
requires a certified nonsquare defining parameter. A singular displayed
row remains ineligible; this makes no assertion about intrinsic bad
reduction under every possible model. The new selector is exactly
good, each whole2/3/5-primary order at most128, and `9|N or 5|N`.
Factorization and whole orders must be exact. Every rejected row remains;
every selected row is mandatory; empty selection retains all340 inputs.

At every selected prime, independently verify a nonsquare center and
the proper recentering to an inert even-degree model. The old infinities
become A± and `div(u)=A++A--m'`. Denominators2,3 are units throughout
B, and `Ui(r)!=0` follows from `Ui|f-Vi^2` and nonsquare f(r).
Graph transformations preserve scheme lengths, repeated support and
branch cases. The actual point class is `[R'-A+]=[R'+A--m']`;
both signed infinities, the positive C142 relation and corrected D3
split must be retained. C148 proof §§2–3 is generic in the odd field:
Riemann–Roch with canonical fiber m' gives unique canonical pairs
and the divisor composition law. The new adapters must explicitly
replace old domain wrappers, rather than reuse an old prime whitelist.

The whole primary groups require actual distinct canonical classes,
annihilation, complete closure and the cardinalities proved by counts.
Generation by Di alone is insufficient. Cofactors `N/|G|` map onto
G but need not be idempotent. Compute all actual dG and quotient
cosets for d=(16,9,5), including trivial components, without inferring
exponent or quotient order from cardinality. Every joint tuple must
come from the same proper point across components. The special
prime139 fact that its image contains2G gives no such assertion at
any newly selected prime.

C149 and C159 give every rational doubling-locus point one natural
coefficient k inK340 and `j(P)-sum ki*Di=720Q`, with Q inJ(Q).
Proper pointed reduction and multiplication by each primary cofactor
put the error in dG since `c*red(Q)` belongs to G and d divides720.
The same global coefficient must pass every selected prime, and the
same reduced point supplies each prime's joint tuple. This is a
separate universal argument, covering arbitrary heights, denominators,
signs and projective points; finite enumeration alone does not prove it.

#### scope_verdict

**GO.** Fix exactly
`[157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239]`,
M720, d16/9/5 and the accepted C159 input. Decode the620-byte bitmap
in the original4960 domain and match all340 ordered vectors. New
masks have43bytes with four zero high bits. Intersect on the same
coefficient before projecting; keep every original620 parent and216
aggregate fiber, empty fibers and tracked original indices included.
No pruning or selected-prime outcome is assumed prospectively.

The actual-image application must retain all C146 antecedents: signed
integral x,y,z with xyz!=0 and absolute gcd1; `x^5+y^3=z^7`;
rational r with `15r^7-35r^6+21r^5=x^5/z^7`; w=rz;
`theta^2+theta+9=0`; `beta=(z^2+wz-3w^2)-w(z+w)*theta`; and
every nonzero rational pair with `beta=(u+v*theta)^3`. C146 then
provides uv!=0 and the actual point
`(u/v,((z+w)^2+3w^2)/v^3)` in the doubling locus. Necessary local
conditions are not enough to identify an actual image. C155/C156
are not premises. No integral full basis, rational realization/census,
source1080 coverage, Fermat/root exclusion or Beal conclusion follows.
The full E1 target still requires the complete mathematical review.

#### operational_notes

No source blocker was found. These repository-relative bindings cover
actual primary bytes and the generic accepted arguments. The prior
index binds the exact accepted input statement/proof/review. No future
T179 canonical output is cited as if it existed.

| File | SHA256 |
|---|---|
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf` | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f` |
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/source-applicability.md` | `c9b315005fc583aff4aed5452499289547677b4576ca37fa7d03b0aa80385431` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t165-class1-zero-label-v1/statement.txt` | `306fe8dff0976b8410ad438b8841c0f6d0cac08ad91e1e82c5ed392ca65f0d98` |
| `artifacts/m2/t178-first-sextic-prime139-sieve-v1/verification.md` | `3442d84f198f76b39052479a071df12bbed48c8e0b98cb85c8096d2fffca9951` |
| `artifacts/m2/t178-first-sextic-prime139-sieve-v1/runs/canonical-v1/certificate.json` | `aa39e97cc7dadc35ef66540010c9e83a2fe9db9bc5e8a5646b6ddb99bfc86ad5` |

<a id="s180"></a>

## 180. First sextic primes241 337 sieve

Statements and finite conclusions

**C161.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q its smooth
projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- the rational
infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let
Di=[graph(Ui,Vi)-m] for the ordered signed pairs
(U1,V1)=(X^2-X-8/3,-70X/3+35/3),
(U2,V2)=(X^2-X-26,-245),
(U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3.
Let K160 be the exact accepted16-element coefficient set modulo720,
bound by C160 certificate SHA256
2c8f6101780ca70d076200acabc78dde53e5328d8709fd5e2acc6ecc6d31ac33,
with all original620 mod360 parents and216 mod120 bases retained.

For EVERY p in B=[241,251,257,263,269,271,277,281,283,293,307,311,
313,317,331,337], the displayed reduction is good. The complete proper
counts n1=#C(Fp), n2=#C(Fp^2), Jacobian order N=(n1^2+n2)/2-p and
WHOLE 2/3/5-primary orders are exactly the following rows
(p,n1,n2,N;whole_primary_orders):
(241,242,58182,58132;4,1,1)
(251,282,63400,71211;1,3,1)
(257,258,66628,66339;1,729,1)
(263,264,69696,69433;1,1,1)
(269,294,72400,79149;1,3,1)
(271,272,73926,73684;4,1,1)
(277,278,77638,77184;128,9,1)
(281,282,78736,78849;1,9,1)
(283,335,79789,95724;4,9,1)
(293,294,85222,85536;32,243,1)
(307,311,94861,95484;4,3,1)
(311,312,96100,96411;1,3,1)
(313,314,98596,98283;1,3,1)
(317,318,99246,99868;4,1,1)
(331,370,110164,123201;1,729,1)
(337,338,114718,114144;32,3,1)
The fixed selector good AND each whole primary order<=128 AND
(9|N OR 5|N) selects EXACTLY S=[277,281,283].

For each p in S and ell=2,3,5, put Gell=J(Fp)[ell^infinity],
cell=N/|Gell| and d=(16,9,5). Let Ap be the joint image of ALL
proper R in C_p(Fp), consisting of (cell*[R-red(I+)])_ell modulo
dell*Gell, using the SAME R across all three components. The actual
cofactors, actual dG sizes, quotient sizes, joint-image cardinalities
and numbers of K160 coefficients passing EACH individual condition
are exactly:
p=277: c=(603, 8576, 77184), |dG|=(4, 1, 1), |G/dG|=(32, 9, 1), |Ap|=160, local_survivors=8.
p=281: c=(78849, 8761, 78849), |dG|=(1, 1, 1), |G/dG|=(1, 9, 1), |Ap|=9, local_survivors=16.
p=283: c=(23931, 10636, 95724), |dG|=(1, 1, 1), |G/dG|=(4, 9, 1), |Ap|=36, local_survivors=16.
These certify entire primary groups, including trivial components;
no Di-spanning or cofactor-idempotence assumption is made. In
particular the whole2-primary group at277 has order128 while its
ACTUAL subgroup16G has order4 and its quotient has order32.

Define K161={k in K160: for EVERY p in S the tuple
(sum_i ki*cell*red(Di))_ell belongs to Ap}. Then K161 consists
of EXACTLY these8 vectors modulo720, in original-index order:
(0, 0, 0)
(0, 360, 360)
(360, 180, 540)
(360, 540, 180)
(2, 0, 0)
(2, 360, 360)
(362, 180, 540)
(362, 540, 180)
It equals the p277 restriction of K160; the other two selected
conditions retain every one of the16 input vectors. Its mod360
projection is exactly {(0,0,0),(0,180,180),(2,0,0),(2,180,180)}.
Its mod120 projection is exactly
{(0,0,0),(0,60,60),(2,0,0),(2,60,60)}. All620 parent fibers are
retained, with histogram{0:616,2:4}. All216 aggregate fibers are
retained, with histogram{0:212,2:4}, counting720 vectors.
Both tracked bases(0,24,72),(2,96,48) have EMPTY fibers, with no
retained parent or original candidate indices. Both actual infinity
coefficients(0,0,0),(2,0,0) survive. All16 local/common decisions
use exactly TWO bytes with NO padding; bit15 is real. Expanded
indices remain in the original4960 domain8j+4z1+2z2+z3.

For EVERY P in C(Q) with j(P) in 2J(Q), its unique NATURAL C149
ordered coefficient k modulo720 belongs to K161, and its reductions
belong to the stated4- and4-element projection sets. This covers
all heights, denominators, signs and projective specializations;
H=J(Q) is not assumed.

In particular, fix theta^2+theta+9=0 and E=Q(theta). For EVERY
signed x,y,z in Z and r in Q with xyz!=0,gcd(|x|,|y|,|z|)=1,
x^5+y^3=z^7 and15r^7-35r^6+21r^5=x^5/z^7, put w=rz and
beta=(z^2+wz-3w^2)-w(z+w)*theta. For EVERY rational(u,v)!=(0,0)
with beta=(u+v*theta)^3, C146 gives uv!=0 and the ACTUAL point
P=(u/v,((z+w)^2+3w^2)/v^3) in C(Q) with j(P) in 2J(Q).
Every such actual image satisfies the stated necessary condition
under these FULL hypotheses.

No rational realization/census, full integral basis, source1080
coverage, local5 coordinates, Fermat/root exclusion or Beal conclusion
is asserted. Counts at rejected primes do not assert computed groups
or point images there. The full universal result has working level E1.

### Proof

#### T180 — fixed new good-prime conditions on all natural coefficients

Full working-proof target E1. The exact numerical statement is
statement.txt; its finite assertions require the completed canonical
independent checker. This argument establishes the universal implication.
Exact source versions, pages and hypotheses are in source-applicability.md.
Accepted premise statements and file digests are in input-pins.json.

##### 1. Natural coordinates and complete input

Use C134's smooth projective original sextic, C142's signed ordered Di,
I±, m=I++I- and j(P)=[P-I+]. C136 makes H free on D1,D2,D3.
C149 gives the NATURAL inclusion-induced isomorphism
H/720H -> J(Q)/720J(Q), not an assumption that H=J(Q).
Thus every Q inJ(Q) has a unique ordered coefficient modulo720.
By C160 every rational P with j(P) in2J(Q) has this coefficient in
the accepted16-element set, whose certificate SHA256 is
2c8f6101780ca70d076200acabc78dde53e5328d8709fd5e2acc6ecc6d31ac33.

There are no new lifts. The original4960 domain consists of
k_j+360z over620 ordered parents, z in{0,1}³, with index
8j+4z1+2z2+z3. C160's620-byte lift_K_hex decodes exactly its16
K_vectors in increasing original index order. Its compact K_hex still
uses the OLD340-input domain. New compact masks have exactly TWO
bytes and NO padding bits; the final0x80 bit is candidate15.
Every620 original parent and216 older
base is retained; current projections8/4 do not replace them.

##### 2. Complete counts and good proper reduction

Fix B={241,251,257,263,269,271,277,281,283,293,307,311,313,317,331,337}.
Each p receives its own exact primality and derivative-gcd check. For an odd good p, the
original monic squarefree sextic is smooth in the affine chart.
The reciprocal chart t=1/X,s=Y/X³ has constant term1 at t=0 and
two smooth points s=±1, since2s is a unit. These charts form a
projective flat double cover of P¹ over Z_p with geometrically
integral smooth fibers. Six simple tame branch points give genus2.
The sections I± and relative Jacobian therefore meet the Stoll/Milne
good-model, base-change and pointed-reduction hypotheses. A nonconstant
gcd would mark only this displayed model ineligible; it is retained
without asserting an intrinsic bad-reduction classification.

For every good p, the producer enumerates all x and quadratic
characters over Fp and Fp². Independently, the checker enumerates
square multiplicities in both fields, using a certified nonsquare
quadratic extension. Both add the TWO original proper infinities.
Let n1,n2 be the resulting complete curve counts. The genus-two zeta
polynomial is P(T)=1-aT+bT²-paT³+p²T⁴, with
a=p+1-n1 and b=(n1²+n2)/2-(p+1)n1+p. Lombardo's cited zeta
identities give #J(Fp)=P(1)=(n1²+n2)/2-p. Thus the exact integer
N and its prime factorization certify every whole primary order.

The fixed selection is S={good p inB:each2/3/5 primary order<=128
and(9|N or5|N)}. Every ineligible row remains in the record. The cap
is on full group order, not exponent or generated-subgroup size.
The full selected set is computed without predicting group structure.
EmptyS is allowed and retains all16 inputs.

##### 3. Actual signed divisors and whole primary groups

For each selected prime certify a center r with f(r) a nonzero
nonsquare. The binary projective change underlying
u=1/(X-r),v=Y/(X-r)³ gives fr=u⁶f(r+1/u), a smooth even-degree
model with inert infinity fiber m'. The original infinities become
A±=(0,±1). No rational point lies over X=r or over the new infinity,
so complete transformed affine enumeration covers every original
proper point, including the two original infinities.

The identity div(u)=A++A--m' identifies the old baseline with m'.
The signed graph transforms are Ui'=u²Ui(r+1/u)/Ui(r) and
Vi'=u³Vi(r+1/u) moduloUi'. Since Ui divides f-Vi², a zero Ui(r)
would contradict nonsquare f(r). All original denominators are units.
The transform preserves graph lengths and signs, including repeated
and branch support. The actual pointed class is
[R'-A+]=[R'+A--m']. A+ represents zero, A- involves repeated support.
Each row checks the signed identity2D1=[I--I+] and the D3 split at
(1/2,245/8),(3,65), preserving the corrected ordinate conventions.

C148's generic inert canonical representation and composition proof
applies after these hypotheses: Riemann–Roch with canonical divisor
m' gives a unique monic quadratic graph for every nonzero class,
and(1,0) for zero. Independent polynomial/divisor arithmetic covers
cancellation and jets. This is not an odd-degree-only Mumford theorem
or an unproved transfer of the rational C147 cover to finite fields.

For each ell=2,3,5 let g=ell^v_ell(N), c=N/g, G=J(Fp)[ell^infinity].
Multiplication byc kills all other primary parts and is invertible
onG; it maps ontoG but need not be idempotent. The certificate lists
distinct canonical classes inG, exact generation witnesses, orders,
annihilation and ALL addition-table entries. Closure and cardinalityg
then prove this is the WHOLE primary subgroup. A subgroup generated
by the displayed Di alone is insufficient; other sources are allowed.

For d=(16,9,5), form dG from EVERY element and all quotient cosets.
Check every coefficient-map entry against the group law and quotient.
No exponent is inferred from order. Trivial groups and nontrivial dG
are both retained. For EVERY proper point R, take the three classes
c_ell[R-red(I+)] modulo d_ellG_ell and collect their JOINT tuple Ap.
The SAME R supplies every component, so separate component images
and their Cartesian product cannot replace Ap.

##### 4. Exact common decisions and every inherited fiber

Each selected row records all16 local decisions. Its tuple for k
uses the residues modulo16,9,5 because the respective quotients are
killed by these integers. Intersect all selected masks on the SAME
k; only then form Knew and its modulo360/120 projections. All16
optimized decisions are compared against independent scalar reference.
Both bytes consist entirely of real candidate bits; require the exact
two-byte length. Expand each retained bit to its original4960 position, with no new candidate or reordered input.

All620 parent records retain their binary lift indices, including
empty fibers. All216 aggregates retain nonempty parent indices and
ALL original candidate indices above each base; aggregate counts count
720 vectors, not parent fibers. The independent checker reconstructs
every fiber and both projections. Tracked120 bases(0,24,72),(2,96,48)
are reported without a prescribed answer. Known720 vectors0,(2,0,0)
must survive, as they are actual I± coefficients; other lifts need not.

##### 5. Universal necessity and the full actual-image application

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives its unique
natural k inK160 and Q inJ(Q) with j(P)-sum_i kiDi=720Q.
At every selected good prime, proper pointed reduction is defined
for P regardless of denominators or specialization to infinity/branch.
The source-backed Jacobian compatibility sends j(P) to
[red(P)-red(I+)]. Multiplying the equality byc gives error
720c*red(Q). Since c*red(Q) belongs toG and d divides720, this
error lies indG. Hence the coefficient tuple equals the tuple of
the SAME red(P) inAp. The SAME global k passes EVERY selected prime,
so it is inKnew, and its reductions lie in the recorded lower
projection sets.
No height, denominator, sign, integrality or affine restriction occurs.
This is necessity and supplies no local-global sufficiency.

For the C146 application take EVERY signed x,y,z inZ with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x^5+y³=z⁷; EVERY rational r with
15r⁷-35r⁶+21r⁵=x^5/z⁷; w=rz; theta²+theta+9=0;
beta=(z²+wz-3w²)-w(z+w)theta; and EVERY rational pair(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 supplies uv!=0 and the actual point
P=(u/v,((z+w)²+3w²)/v³) onC with j(P) in2J(Q). Therefore every
such image satisfies the new necessary condition. Merely satisfying
some necessary local conditions does not make a point an actual image.

The whole claim is E1: accepted premises, source-backed universal
argument, exact independent finite checks and full semantic review.
Finite independence alone does not give the whole universal claimE3.
C155/C156 are not premises. No full integral basis, rational
realization/census, source1080 coverage, Fermat/root exclusion or Beal
conclusion is asserted.

### Source applicability

#### math_verdict

**GO for source applicability, conditional on complete new finite
verification and final statement/proof review.** Reviewer
`/root/t175_review`, 2026-09-27 UTC. I read the T180 preflight and
accepted C160 statement/index. C160 is supported E1, with an exact
current statement match, and supplies the complete 16-element input.
No target count, group computation or sieve was run by this review.

The primary theorems are generic for smooth projective genus-two curves
over finite fields and smooth proper pointed local models. There is
no p<=239 restriction. Fresh primality and derivative-gcd classification
is required at every prime in the new fixed domain. Earlier C140
factorizations at241/251/257 do not supply the full new Fp/Fp² counts
or point images, and no numerical result is imported from them.

Reuse these previously inspected fixed primary editions:

- Davide Lombardo, *Abelian varieties*, author notes for the Luxembourg
  Summer School, 3–7 July2018, 72 pages: Chapter2, Theorem6.1 p48,
  Theorem6.2/Remark6.3/Example6.4 p49 and Remark6.6 p50. The
  reciprocal polynomial is `P(T)=1-aT+bT²-paT³+p²T⁴`, with
  `a=p+1-n1` and `b=(n1²+n2)/2-(p+1)n1+p`. The source identity
  `#Jac(C)(Fp)=P(1)` therefore gives `N=(n1²+n2)/2-p` exactly.
  Its inputs must be complete proper counts; no single infinity from
  an odd-degree example is transferred to this monic sextic.
- Michael Stoll, *Arithmetic of hyperelliptic curves*, author screen
  edition 8 July2020, 46 pages: Definitions2.1–2.2 pp5–6; the Abel
  morphism after Definition4.9 p21; Theorem4.12 pp22–23;
  Corollary4.14 p24; Lemma4.20 p28; Lemma6.3 pp39–40. These supply
  the proper model, actual pointed morphism, Riemann–Roch, divisor
  representatives, good reduction and even-degree canonical differential.
- J.S. Milne, *Jacobian Varieties*, corrected author PDF 12 June2021,
  originally the1986 *Arithmetic Geometry* chapter: Theorem8.1 and
  discussion pp27–28, for the relative Jacobian, base change and
  abelian scheme of a smooth family with a section.

The actual PDFs are bound below. T177's bound source memo records
their official URLs, fixed editions and archived HTTP200 retrieval on
2026-09-20. This reuses inspected source bytes, without a new download
or a claim about latest literature.

At every good odd prime, squarefreeness of the monic sextic and the
reciprocal chart with s=±1 and unit derivative2s give a smooth proper
genus-two family with both infinity sections. Both points must enter
both finite-field counts. The quadratic extension requires a certified
nonsquare parameter. Every displayed singular row remains ineligible,
without asserting intrinsic bad reduction for every model. The exact
selector is good, each whole2/3/5-primary order<=128, and `9|N or5|N`.
Keep all rejected rows and every selected group row. Empty selection
retains all16 inputs.

For each selected prime the nonsquare recentering must be verified.
Its proper isomorphism loses no rational point; old infinities become
A± and `div(u)=A++A--m'`. Denominators2,3 are units in this domain,
and `Ui(r)!=0` follows from `Ui|f-Vi²` and nonsquare f(r). Graph
algebras preserve signs and lengths, including repeated and branch
support. The actual Abel class is `[R'-A+]=[R'+A--m']`. Retain
the positive C142 infinity relation and corrected D3 split. C148
proof §§2–3 is the generic inert even-degree representation/composition
argument from Riemann–Roch; it does not transfer a Q-only C147 claim
or an odd-degree theorem. New code must use explicit domain wrappers.

Whole primary completeness requires canonical distinctness, annihilation,
full closure and cardinalities established by the new counts. The Di
need not span locally. Cofactors map onto primary groups without an
idempotence assumption. Compute all actual dG and cosets for d=(16,9,5),
including trivial components; order alone does not determine exponent
or dG. Every joint tuple must use the same proper point across
components. Neither prime139's all-even result nor prime173's previous
pruning determines any new point image.

The universal deduction remains C149's natural quotient isomorphism
plus C160's input restriction. For each rational doubling-locus point,
one global k inK16 satisfies `j(P)-sum kiDi=720Q` with Q inJ(Q).
Proper pointed reduction followed by a primary cofactor puts the error
in dG because `c*red(Q)` is in the whole primary group and d divides720.
The same reduced point supplies all components, and the same k must
pass all selected primes before projection. This covers all heights,
denominators, signs and projective specializations without H=J(Q).

#### scope_verdict

**GO.** Fix B exactly as
`[241,251,257,263,269,271,277,281,283,293,307,311,313,317,331,337]`,
M720 and accepted C160 K16. Decode the original4960-position bitmap
and match all16 ordered vectors. C160's compact mask still belongs
to the old340-input domain. The new compact masks are exactly two
bytes with no padding: bit15, the high bit of the second byte, is a
real decision. Boundary controls must preserve that bit and reject
obsolete lengths or a wrong decision, not reject it as padding.
Retain all620 original parents and216 aggregate fibers, including
empties and tracked original indices. No pruning is predicted.

The C146 application retains signed integral x,y,z, nonzero product,
absolute gcd1, `x^5+y^3=z^7`, rational r with
`15r^7-35r^6+21r^5=x^5/z^7`, w=rz, `theta²+theta+9=0`,
`beta=(z²+wz-3w²)-w(z+w)*theta`, and every nonzero rational pair
with `beta=(u+v*theta)^3`. C146 gives uv!=0 and the actual point
`(u/v,((z+w)²+3w²)/v³)` in the doubling locus. Necessary local
conditions do not replace actual-image membership. C155/C156 and
future planning deductions are not premises. No integral full basis,
rational realization/census, source1080 coverage, Fermat/root exclusion
or Beal conclusion follows. Full E1 still needs the complete review.

#### operational_notes

No source blocker. The following repository-relative bindings identify
the actual primary editions, generic proof dependencies and accepted
input. The prior index binds its exact statement/proof/review; the
T177 source memo binds archival retrieval. No future T180 canonical
file is cited as existing evidence.

| File | SHA256 |
|---|---|
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf` | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f` |
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/source-applicability.md` | `c9b315005fc583aff4aed5452499289547677b4576ca37fa7d03b0aa80385431` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t165-class1-zero-label-v1/statement.txt` | `306fe8dff0976b8410ad438b8841c0f6d0cac08ad91e1e82c5ed392ca65f0d98` |
| `artifacts/m2/t179-first-sextic-primes157-239-sieve-v1/verification.md` | `7c6e92f50d30d1899f6a2ba18b9f7e050f1c4dd400736fdd3ffaada75f79d4dd` |
| `artifacts/m2/t179-first-sextic-primes157-239-sieve-v1/runs/canonical-v1/certificate.json` | `2c8f6101780ca70d076200acabc78dde53e5328d8709fd5e2acc6ecc6d31ac33` |

<a id="s181"></a>

## 181. First sextic prime337 sieve

Statements and finite conclusions

**C162.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q its smooth
projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- the rational
infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let
Di=[graph(Ui,Vi)-m] for the ordered signed pairs
(U1,V1)=(X^2-X-8/3,-70X/3+35/3),
(U2,V2)=(X^2-X-26,-245),
(U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3.
Let K161 be the exact accepted8-element coefficient set modulo720,
bound by C161 certificate SHA256
54ecc7a7b33135942a685bad6c17c2b28f2d26652f1c84200e8d52c2a4b96129,
with all original620 mod360 parents and216 mod120 bases retained.

Fix p=337. The accepted C161 proper counts n1=338,n2=114718,
good displayed reduction and exact Jacobian order
N=114144=2^5*3*29*41 are premises, bound by count packet SHA256
38b858807eaa8f46100c30e41cfc319f111518267987c153a5741d57acd8ee29.
The historical selected=false under T180's nine-or-five rule is
preserved; this new task explicitly fixes the singleton{337}.

For ell=2,3,5 let Gell=J(F337)[ell^infinity], cell=N/|Gell|,
and d=(16,9,5). These WHOLE primary groups have orders(32,3,1),
cofactors(3567,38048,114144), actual dG orders(1,1,1) and
quotient orders(32,3,1). Let A337 be the joint image of ALL338
proper R in C_337(F337), consisting of
(cell*[R-red(I+)])_ell modulo dell*Gell, using the SAME R in
all components. Its cardinality is EXACTLY88. The full groups,
actual quotients, all1034 addition entries and4950 coefficient-map
entries are certified; neither local Di-spanning nor cofactor
idempotence is assumed. Both original infinities and all branch
and repeated support cases are retained.

Define K162={k in K161:(sum_i ki*cell*red(Di))_ell belongs to A337}.
Then K162=K161, consisting of EXACTLY these8 vectors modulo720,
in original-index order:
(0, 0, 0)
(0, 360, 360)
(360, 180, 540)
(360, 540, 180)
(2, 0, 0)
(2, 360, 360)
(362, 180, 540)
(362, 540, 180)
Thus the337 condition retains all8 input coefficients. This is a
statement on the accepted input, with no assertion about all even
coefficient triples. Its mod360 projection is exactly
{(0,0,0),(0,180,180),(2,0,0),(2,180,180)}; its mod120 projection
is exactly {(0,0,0),(0,60,60),(2,0,0),(2,60,60)}.
All620 parent fibers remain, with histogram{0:616,2:4}. All216
aggregate fibers remain, with histogram{0:212,2:4}, counting720
vectors. Both tracked bases(0,24,72),(2,96,48) have EMPTY fibers,
with no retained parent or original candidate indices. Both actual
infinity coefficients(0,0,0),(2,0,0) survive. The8 local/common
decisions use exactly ONE byte with NO padding; high0x80 is real
candidate7. Expanded indices remain in the original4960 domain
8j+4z1+2z2+z3. The current compact bitmap is exactlyff.

For EVERY P in C(Q) with j(P) in 2J(Q), its unique NATURAL C149
ordered coefficient k modulo720 belongs to K162, and its reductions
belong to the stated4- and4-element projection sets. This covers
all heights, denominators, signs and projective specializations;
H=J(Q) is not assumed.

In particular, fix theta^2+theta+9=0 and E=Q(theta). For EVERY
signed x,y,z in Z and r in Q with xyz!=0,gcd(|x|,|y|,|z|)=1,
x^5+y^3=z^7 and15r^7-35r^6+21r^5=x^5/z^7, put w=rz and
beta=(z^2+wz-3w^2)-w(z+w)*theta. For EVERY rational(u,v)!=(0,0)
with beta=(u+v*theta)^3, C146 gives uv!=0 and the ACTUAL point
P=(u/v,((z+w)^2+3w^2)/v^3) in C(Q) with j(P) in 2J(Q).
Every such actual image satisfies the stated necessary condition
under these FULL hypotheses.

No rational realization/census, full integral basis, source1080
coverage, local5 coordinates, Fermat/root exclusion or Beal conclusion
is asserted. No337 result about all even coefficients is asserted. The full universal result has working level E1.

### Proof

#### T181 — the explicit337 good-prime condition on all natural coefficients

Full working-proof target E1. The exact numerical statement is
statement.txt; its finite assertions require the completed canonical
independent checker. This argument establishes the universal implication.
Exact source versions, pages and hypotheses are in source-applicability.md.
Accepted premise statements and file digests are in input-pins.json.

##### 1. Natural coordinates and complete input

Use C134's smooth projective original sextic, C142's signed ordered Di,
I±, m=I++I- and j(P)=[P-I+]. C136 makes H free on D1,D2,D3.
C149 gives the NATURAL inclusion-induced isomorphism
H/720H -> J(Q)/720J(Q), not an assumption that H=J(Q).
Thus every Q inJ(Q) has a unique ordered coefficient modulo720.
By C161 every rational P with j(P) in2J(Q) has this coefficient in
the accepted8-element set, whose certificate SHA256 is
54ecc7a7b33135942a685bad6c17c2b28f2d26652f1c84200e8d52c2a4b96129.

There are no new lifts. The original4960 domain consists of
k_j+360z over620 ordered parents, z in{0,1}³, with index
8j+4z1+2z2+z3. C161's620-byte lift_K_hex decodes exactly its8
K_vectors in increasing original index order. Its compact K_hex still
uses the OLD16-input domain. New compact masks have exactly ONE
byte and NO padding bits; the final0x80 bit is candidate7.
Every620 original parent and216 older
base is retained; current projections4/4 do not replace them.

##### 2. Accepted counts and good proper reduction

Fix the SINGLE prime337 explicitly. C161 supplies exact primality,
derivative gcd1, n1=338,n2=114718 and N=114144=2^5*3*29*41.
Its count packet SHA256 is
38b858807eaa8f46100c30e41cfc319f111518267987c153a5741d57acd8ee29.
Both proper infinity points enter both counts. The accepted zeta
identity N=(n1²+n2)/2-p gives this order and whole2/3/5-primary
orders32,3,1. These are accepted count premises, not a new survey.

The prior selected=false label refers to T180's nine-or-five rule
and remains unchanged. This task's explicit domain is{337}; its
whole-group bound32 records the actual known maximum. No prior
selector is reinterpreted, and no139 all-even result is transferred.

At this odd good prime, the monic squarefree sextic is smooth in
the affine chart. The reciprocal chart t=1/X,s=Y/X³ has constant
term1 at t=0 and two smooth sections s=±1, since2s is a unit.
These charts form a projective flat double cover of P¹ over Z_337
with geometrically integral smooth fibers. Six simple tame branch
points give genus2. The sections and relative Jacobian meet the
Stoll/Milne good-model, base-change and pointed-reduction hypotheses.
The independent geometry checker verifies the original gcd and every
proper F337 point, including both infinity sections, against n1.

##### 3. Actual signed divisors and whole primary groups

For each selected prime certify a center r with f(r) a nonzero
nonsquare. The binary projective change underlying
u=1/(X-r),v=Y/(X-r)³ gives fr=u⁶f(r+1/u), a smooth even-degree
model with inert infinity fiber m'. The original infinities become
A±=(0,±1). No rational point lies over X=r or over the new infinity,
so complete transformed affine enumeration covers every original
proper point, including the two original infinities.

The identity div(u)=A++A--m' identifies the old baseline with m'.
The signed graph transforms are Ui'=u²Ui(r+1/u)/Ui(r) and
Vi'=u³Vi(r+1/u) moduloUi'. Since Ui divides f-Vi², a zero Ui(r)
would contradict nonsquare f(r). All original denominators are units.
The transform preserves graph lengths and signs, including repeated
and branch support. The actual pointed class is
[R'-A+]=[R'+A--m']. A+ represents zero, A- involves repeated support.
Each row checks the signed identity2D1=[I--I+] and the D3 split at
(1/2,245/8),(3,65), preserving the corrected ordinate conventions.

C148's generic inert canonical representation and composition proof
applies after these hypotheses: Riemann–Roch with canonical divisor
m' gives a unique monic quadratic graph for every nonzero class,
and(1,0) for zero. Independent polynomial/divisor arithmetic covers
cancellation and jets. This is not an odd-degree-only Mumford theorem
or an unproved transfer of the rational C147 cover to finite fields.

For each ell=2,3,5 let g=ell^v_ell(N), c=N/g, G=J(Fp)[ell^infinity].
Multiplication byc kills all other primary parts and is invertible
onG; it maps ontoG but need not be idempotent. The certificate lists
distinct canonical classes inG, exact generation witnesses, orders,
annihilation and ALL addition-table entries. Closure and cardinalityg
then prove this is the WHOLE primary subgroup. A subgroup generated
by the displayed Di alone is insufficient; other sources are allowed.

For d=(16,9,5), form dG from EVERY element and all quotient cosets.
Check every coefficient-map entry against the group law and quotient.
No exponent is inferred from order. Trivial groups and nontrivial dG
are both retained. For EVERY proper point R, take the three classes
c_ell[R-red(I+)] modulo d_ellG_ell and collect their JOINT tuple Ap.
The SAME R supplies every component, so separate component images
and their Cartesian product cannot replace Ap.

##### 4. Exact common decisions and every inherited fiber

Each selected row records all8 local decisions. Its tuple for k
uses the residues modulo16,9,5 because the respective quotients are
killed by these integers. Intersect all selected masks on the SAME
k; only then form Knew and its modulo360/120 projections. All8
optimized decisions are compared against independent scalar reference.
The byte consists entirely of real candidate bits; require the exact
one-byte length. Expand each retained bit to its original4960 position, with no new candidate or reordered input.

All620 parent records retain their binary lift indices, including
empty fibers. All216 aggregates retain nonempty parent indices and
ALL original candidate indices above each base; aggregate counts count
720 vectors, not parent fibers. The independent checker reconstructs
every fiber and both projections. Tracked120 bases(0,24,72),(2,96,48)
are reported without a prescribed answer. Known720 vectors0,(2,0,0)
must survive, as they are actual I± coefficients; other lifts need not.

##### 5. Universal necessity and the full actual-image application

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives its unique
natural k inK161 and Q inJ(Q) with j(P)-sum_i kiDi=720Q.
At every selected good prime, proper pointed reduction is defined
for P regardless of denominators or specialization to infinity/branch.
The source-backed Jacobian compatibility sends j(P) to
[red(P)-red(I+)]. Multiplying the equality byc gives error
720c*red(Q). Since c*red(Q) belongs toG and d divides720, this
error lies indG. Hence the coefficient tuple equals the tuple of
the SAME red(P) inAp. The SAME global k passes EVERY selected prime,
so it is inKnew, and its reductions lie in the recorded lower
projection sets.
No height, denominator, sign, integrality or affine restriction occurs.
This is necessity and supplies no local-global sufficiency.

For the C146 application take EVERY signed x,y,z inZ with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x^5+y³=z⁷; EVERY rational r with
15r⁷-35r⁶+21r⁵=x^5/z⁷; w=rz; theta²+theta+9=0;
beta=(z²+wz-3w²)-w(z+w)theta; and EVERY rational pair(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 supplies uv!=0 and the actual point
P=(u/v,((z+w)²+3w²)/v³) onC with j(P) in2J(Q). Therefore every
such image satisfies the new necessary condition. Merely satisfying
some necessary local conditions does not make a point an actual image.

The whole claim is E1: accepted premises, source-backed universal
argument, exact independent finite checks and full semantic review.
Finite independence alone does not give the whole universal claimE3.
C155/C156 are not premises. No full integral basis, rational
realization/census, source1080 coverage, Fermat/root exclusion or Beal
conclusion is asserted.

### Source applicability

#### math_verdict

**GO for source applicability, conditional on complete finite verification
and final statement/proof review.** Independent reviewer `/root/t175_review`,
2026-09-27 UTC. I read the T181 preflight and the accepted C161 index,
count row and eight-vector certificate. No target arithmetic was run.

This contract fixes p=337 explicitly. C161 already supplies the good row
`n1=338,n2=114718,N=114144`, factorization `2^5*3*29*41`, and whole
primary orders `(32,3,1)`. Its historical `selected=false` is correct
under T180's nine-or-five selector and remains unchanged. That selector
is not a hypothesis of the good-prime necessity argument. No fresh
count survey or prediction of the point image is needed or imported.

The applicable primary editions are the same inspected archived bytes:

- Davide Lombardo, *Abelian varieties*, Luxembourg Summer School author
  notes, 3–7 July2018, 72 pages: Chapter2, Theorem6.1 p48;
  Theorem6.2/Remark6.3/Example6.4 p49; Remark6.6 p50. For genus two,
  `P(T)=1-aT+bT²-paT³+p²T⁴`, `a=p+1-n1`,
  `b=(n1²+n2)/2-(p+1)n1+p`, and `#Jac(Fp)=P(1)` give
  `N=(n1²+n2)/2-p`. The accepted counts are proper counts with both
  infinity points in Fp and Fp²; no odd-degree one-infinity convention
  is transferred. Here this justifies the inherited count dependency.
- Michael Stoll, *Arithmetic of hyperelliptic curves*, author screen
  edition 8 July2020, 46 pages: Definitions2.1–2.2 pp5–6; the Abel
  morphism after Definition4.9 p21; Theorem4.12 pp22–23;
  Corollary4.14 p24; Lemma4.20 p28; Lemma6.3 pp39–40. These provide
  the proper model, actual pointed morphism, Riemann–Roch, rational
  divisor representatives, good reduction and even-degree differential.
- J.S. Milne, *Jacobian Varieties*, corrected author PDF 12 June2021,
  originally the1986 *Arithmetic Geometry* chapter: Theorem8.1 and
  discussion pp27–28, for the relative Jacobian, base change and
  abelian scheme of a smooth family with a section.

The T177 source memo bound below records the official URLs, fixed
editions and archived HTTP200 retrieval dated2026-09-20. No new download
or assertion about latest literature is made. None of these results has
a prime upper bound that excludes337.

The accepted derivative gcd1, odd characteristic and monic sextic give
smoothness on the affine chart. At both reciprocal infinity sections
the derivative in the ordinate is2s with s=±1, hence a unit. This
provides the required smooth proper pointed model and reduction of the
actual Abel morphism. All rational points specialize, including points
with denominators, branch specializations and either infinity label.

The new finite certificate must verify its nonsquare recentering and
proper coordinate isomorphism. Old infinities map to A±;
`div(u)=A++A--m'` gives the signed Abel class
`[R'-A+]=[R'+A--m']`. The displayed graph denominators2,3 are units
at337. Since `Ui|f-Vi²`, a center with nonsquare f(r) cannot satisfy
Ui(r)=0. Graph algebra transformation preserves multiplicity and signs,
including repeated or branch support. Retain C142's positive relation
`2D1=[I--I+]` and corrected D3 split. C148's proof §§2–3 is the
generic inert even-degree Riemann–Roch/composition argument, not a
transfer of a Q-only or odd-degree representation statement.

Whole primary completeness requires canonical distinctness, annihilation,
full closure and the accepted cardinalities32,3,1. Local generation by
the Di is not assumed. Cofactors N/g map onto whole primary groups;
they need not be idempotent. Compute actual dG and its cosets for
d=(16,9,5), retaining trivial components. A whole order32 alone does
not determine16G. Every joint tuple must use one and the same proper
point in all components, covering all338 points.

C149 supplies the natural isomorphism H/720H -> J(Q)/720J(Q),
while C161 supplies the eight-element restriction for every rational
doubling-locus point. For its unique ordered k, write
`j(P)-sum kiDi=720Q` with Q inJ(Q). Proper reduction followed by a
primary cofactor gives an error in dG, since c*red(Q) lies in the
whole primary group and d divides720. The same reduced point supplies
all components. This establishes necessity with no H=J(Q), local
Di-spanning, finite-group exponent720 or bounded-height assumption.

#### scope_verdict

**GO.** Keep the original curve, ordered signed divisors, M720 and
d=(16,9,5). Decode C161's eight ordered survivors from its original
4960-position `lift_K_hex`, and compare its eight vectors. Its compact
mask belongs to its OLD16-input domain (`domain_size=16,K_count=8`).
The NEW masks contain exactly eight bits in ONE byte, with NO padding;
0x80 is the real decision for candidate7. Require the corresponding
last-bit and obsolete-length controls. Preserve original indices and
all620 original parent fibers and216 aggregate fibers, including empties,
the two tracked bases and actual infinity coefficients0,(2,0,0).

The C146 application retains every antecedent: signed integral x,y,z,
xyz!=0, gcd(|x|,|y|,|z|)=1, `x^5+y^3=z^7`; rational r satisfying
`15r^7-35r^6+21r^5=x^5/z^7`; w=rz, theta²+theta+9=0,
`beta=(z²+wz-3w²)-w(z+w)*theta`; and every rational pair
(u,v)!=(0,0) satisfying `beta=(u+v*theta)^3`. C146 then gives
uv!=0 and the actual point `(u/v,((z+w)²+3w²)/v³)` in the doubling
locus. Necessary residue membership does not establish realization.

No139 all-even coverage, local5 result, C155/C156, or E0 structural
prediction is a premise. No full integral basis, rational-point census,
source1080 coverage, Fermat/root exclusion or Beal conclusion is claimed.
An unchanged eight-element output is a valid outcome. Full E1 remains
conditional on the complete final statement, proof and finite evidence.

#### operational_notes

No source blocker. Repository-relative bindings below identify the
actual editions, generic proof dependencies and accepted count/domain
input. The accepted C161 index binds its statement, proof, input pins
and full independent review. No future T181 canonical file is cited
as existing evidence.

| File | SHA256 |
|---|---|
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf` | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f` |
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/source-applicability.md` | `c9b315005fc583aff4aed5452499289547677b4576ca37fa7d03b0aa80385431` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t180-first-sextic-primes241-337-sieve-v1/verification.md` | `859579dbf0feb101d3ab0f0c9e8bbd2bbb9cd942550e488744821ed2bbdac826` |
| `artifacts/m2/t180-first-sextic-primes241-337-sieve-v1/runs/canonical-v1/counts.json` | `38b858807eaa8f46100c30e41cfc319f111518267987c153a5741d57acd8ee29` |
| `artifacts/m2/t180-first-sextic-primes241-337-sieve-v1/runs/canonical-v1/certificate.json` | `54ecc7a7b33135942a685bad6c17c2b28f2d26652f1c84200e8d52c2a4b96129` |

<a id="s182"></a>

## 182. First sextic prime293 sieve

Statements and finite conclusions

**C163.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q its smooth
projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- the rational
infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let
Di=[graph(Ui,Vi)-m] for the ordered signed pairs
(U1,V1)=(X^2-X-8/3,-70X/3+35/3),
(U2,V2)=(X^2-X-26,-245),
(U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3.
Let K162 be the exact accepted8-element coefficient set modulo720,
bound by C162 certificate SHA256
7725d61053c241d5b6331ae9b3e4fc1ab799454831ce4a3f439f8d5ac93ea38f,
with all original620 mod360 parents and216 mod120 bases retained.

Fix p=293. The accepted C161 proper counts n1=294,n2=85222,
good displayed reduction and exact Jacobian order
N=85536=2^5*3^5*11 are premises, bound by count packet SHA256
38b858807eaa8f46100c30e41cfc319f111518267987c153a5741d57acd8ee29.
The historical selected=false under T180's whole-primary cap128 is
preserved; this new task explicitly fixes the singleton{293}, with a NEW prospective whole-primary cap243.

For ell=2,3,5 let Gell=J(F293)[ell^infinity], cell=N/|Gell|,
and d=(16,9,5). These WHOLE primary groups have orders(32,243,1),
cofactors(2673,352,85536), actual dG orders(1,9,1) and
quotient orders(32,27,1). Let A293 be the joint image of ALL294
proper R in C_293(F293), consisting of
(cell*[R-red(I+)])_ell modulo dell*Gell, using the SAME R in
all components. Its cardinality is EXACTLY245. The full groups,
actual quotients, all60074 addition entries and4950 coefficient-map
entries are certified; neither local Di-spanning nor cofactor
idempotence is assumed. Both original infinities and all branch
and repeated support cases are retained.

Define K163={k in K162:(sum_i ki*cell*red(Di))_ell belongs to A293}.
Then K163=K162, consisting of EXACTLY these8 vectors modulo720,
in original-index order:
(0, 0, 0)
(0, 360, 360)
(360, 180, 540)
(360, 540, 180)
(2, 0, 0)
(2, 360, 360)
(362, 180, 540)
(362, 540, 180)
Thus the293 condition retains all8 input coefficients. This is a
statement on the accepted input, with no assertion about all even
coefficient triples. Its mod360 projection is exactly
{(0,0,0),(0,180,180),(2,0,0),(2,180,180)}; its mod120 projection
is exactly {(0,0,0),(0,60,60),(2,0,0),(2,60,60)}.
All620 parent fibers remain, with histogram{0:616,2:4}. All216
aggregate fibers remain, with histogram{0:212,2:4}, counting720
vectors. Both tracked bases(0,24,72),(2,96,48) have EMPTY fibers,
with no retained parent or original candidate indices. Both actual
infinity coefficients(0,0,0),(2,0,0) survive. The8 local/common
decisions use exactly ONE byte with NO padding; high0x80 is real
candidate7. Expanded indices remain in the original4960 domain
8j+4z1+2z2+z3. The current compact bitmap is exactlyff.

For EVERY P in C(Q) with j(P) in 2J(Q), its unique NATURAL C149
ordered coefficient k modulo720 belongs to K163, and its reductions
belong to the stated4- and4-element projection sets. This covers
all heights, denominators, signs and projective specializations;
H=J(Q) is not assumed.

In particular, fix theta^2+theta+9=0 and E=Q(theta). For EVERY
signed x,y,z in Z and r in Q with xyz!=0,gcd(|x|,|y|,|z|)=1,
x^5+y^3=z^7 and15r^7-35r^6+21r^5=x^5/z^7, put w=rz and
beta=(z^2+wz-3w^2)-w(z+w)*theta. For EVERY rational(u,v)!=(0,0)
with beta=(u+v*theta)^3, C146 gives uv!=0 and the ACTUAL point
P=(u/v,((z+w)^2+3w^2)/v^3) in C(Q) with j(P) in 2J(Q).
Every such actual image satisfies the stated necessary condition
under these FULL hypotheses.

No rational realization/census, full integral basis, source1080
coverage, local5 coordinates, Fermat/root exclusion or Beal conclusion
is asserted. No293 result about all even coefficients is asserted. The full universal result has working level E1.

### Proof

#### T182 — the explicit293 good-prime condition on all natural coefficients

Full working-proof target E1. The exact numerical statement is
statement.txt; its finite assertions require the completed canonical
independent checker. This argument establishes the universal implication.
Exact source versions, pages and hypotheses are in source-applicability.md.
Accepted premise statements and file digests are in input-pins.json.

##### 1. Natural coordinates and complete input

Use C134's smooth projective original sextic, C142's signed ordered Di,
I±, m=I++I- and j(P)=[P-I+]. C136 makes H free on D1,D2,D3.
C149 gives the NATURAL inclusion-induced isomorphism
H/720H -> J(Q)/720J(Q), not an assumption that H=J(Q).
Thus every Q inJ(Q) has a unique ordered coefficient modulo720.
By C162 every rational P with j(P) in2J(Q) has this coefficient in
the accepted8-element set, whose certificate SHA256 is
7725d61053c241d5b6331ae9b3e4fc1ab799454831ce4a3f439f8d5ac93ea38f.

There are no new lifts. The original4960 domain consists of
k_j+360z over620 ordered parents, z in{0,1}³, with index
8j+4z1+2z2+z3. C162's620-byte lift_K_hex decodes exactly its8
K_vectors in increasing original index order. Its compact K_hex still
uses8 real input positions without padding. New compact masks have exactly ONE
byte and NO padding bits; the final0x80 bit is candidate7.
Every620 original parent and216 older
base is retained; current projections4/4 do not replace them.

##### 2. Accepted counts and good proper reduction

Fix the SINGLE prime293 explicitly. C161 supplies exact primality,
derivative gcd1, n1=294,n2=85222 and N=85536=2^5*3^5*11.
Its count packet SHA256 is
38b858807eaa8f46100c30e41cfc319f111518267987c153a5741d57acd8ee29.
Both proper infinity points enter both counts. The accepted zeta
identity N=(n1²+n2)/2-p gives this order and whole2/3/5-primary
orders32,243,1. These are accepted count premises, not a new survey.

The prior selected=false label refers to T180's whole-primary cap128
and remains unchanged. This task's explicit domain is{293}; its NEW prospective
whole-group bound243 records the actual known maximum. Both native and independent task-local primary routines explicitly permit243;
no frozen globals or prior sources change. No prior
selector is reinterpreted, and no139 all-even result is transferred.

At this odd good prime, the monic squarefree sextic is smooth in
the affine chart. The reciprocal chart t=1/X,s=Y/X³ has constant
term1 at t=0 and two smooth sections s=±1, since2s is a unit.
These charts form a projective flat double cover of P¹ over Z_293
with geometrically integral smooth fibers. Six simple tame branch
points give genus2. The sections and relative Jacobian meet the
Stoll/Milne good-model, base-change and pointed-reduction hypotheses.
The independent geometry checker verifies the original gcd and every
proper F293 point, including both infinity sections, against n1.

##### 3. Actual signed divisors and whole primary groups

For each selected prime certify a center r with f(r) a nonzero
nonsquare. The binary projective change underlying
u=1/(X-r),v=Y/(X-r)³ gives fr=u⁶f(r+1/u), a smooth even-degree
model with inert infinity fiber m'. The original infinities become
A±=(0,±1). No rational point lies over X=r or over the new infinity,
so complete transformed affine enumeration covers every original
proper point, including the two original infinities.

The identity div(u)=A++A--m' identifies the old baseline with m'.
The signed graph transforms are Ui'=u²Ui(r+1/u)/Ui(r) and
Vi'=u³Vi(r+1/u) moduloUi'. Since Ui divides f-Vi², a zero Ui(r)
would contradict nonsquare f(r). All original denominators are units.
The transform preserves graph lengths and signs, including repeated
and branch support. The actual pointed class is
[R'-A+]=[R'+A--m']. A+ represents zero, A- involves repeated support.
Each row checks the signed identity2D1=[I--I+] and the D3 split at
(1/2,245/8),(3,65), preserving the corrected ordinate conventions.

C148's generic inert canonical representation and composition proof
applies after these hypotheses: Riemann–Roch with canonical divisor
m' gives a unique monic quadratic graph for every nonzero class,
and(1,0) for zero. Independent polynomial/divisor arithmetic covers
cancellation and jets. This is not an odd-degree-only Mumford theorem
or an unproved transfer of the rational C147 cover to finite fields.

For each ell=2,3,5 let g=ell^v_ell(N), c=N/g, G=J(Fp)[ell^infinity].
Multiplication byc kills all other primary parts and is invertible
onG; it maps ontoG but need not be idempotent. The certificate lists
distinct canonical classes inG, exact generation witnesses, orders,
annihilation and ALL addition-table entries. Closure and cardinalityg
then prove this is the WHOLE primary subgroup. A subgroup generated
by the displayed Di alone is insufficient; other sources are allowed.

For d=(16,9,5), form dG from EVERY element and all quotient cosets.
Check every coefficient-map entry against the group law and quotient.
No exponent is inferred from order. Trivial groups and nontrivial dG
are both retained. For EVERY proper point R, take the three classes
c_ell[R-red(I+)] modulo d_ellG_ell and collect their JOINT tuple Ap.
The SAME R supplies every component, so separate component images
and their Cartesian product cannot replace Ap.

##### 4. Exact common decisions and every inherited fiber

Each selected row records all8 local decisions. Its tuple for k
uses the residues modulo16,9,5 because the respective quotients are
killed by these integers. Intersect all selected masks on the SAME
k; only then form Knew and its modulo360/120 projections. All8
optimized decisions are compared against independent scalar reference.
The byte consists entirely of real candidate bits; require the exact
one-byte length. Expand each retained bit to its original4960 position, with no new candidate or reordered input.

All620 parent records retain their binary lift indices, including
empty fibers. All216 aggregates retain nonempty parent indices and
ALL original candidate indices above each base; aggregate counts count
720 vectors, not parent fibers. The independent checker reconstructs
every fiber and both projections. Tracked120 bases(0,24,72),(2,96,48)
are reported without a prescribed answer. Known720 vectors0,(2,0,0)
must survive, as they are actual I± coefficients; other lifts need not.

##### 5. Universal necessity and the full actual-image application

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives its unique
natural k inK162 and Q inJ(Q) with j(P)-sum_i kiDi=720Q.
At every selected good prime, proper pointed reduction is defined
for P regardless of denominators or specialization to infinity/branch.
The source-backed Jacobian compatibility sends j(P) to
[red(P)-red(I+)]. Multiplying the equality byc gives error
720c*red(Q). Since c*red(Q) belongs toG and d divides720, this
error lies indG. Hence the coefficient tuple equals the tuple of
the SAME red(P) inAp. The SAME global k passes EVERY selected prime,
so it is inKnew, and its reductions lie in the recorded lower
projection sets.
No height, denominator, sign, integrality or affine restriction occurs.
This is necessity and supplies no local-global sufficiency.

For the C146 application take EVERY signed x,y,z inZ with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x^5+y³=z⁷; EVERY rational r with
15r⁷-35r⁶+21r⁵=x^5/z⁷; w=rz; theta²+theta+9=0;
beta=(z²+wz-3w²)-w(z+w)theta; and EVERY rational pair(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 supplies uv!=0 and the actual point
P=(u/v,((z+w)²+3w²)/v³) onC with j(P) in2J(Q). Therefore every
such image satisfies the new necessary condition. Merely satisfying
some necessary local conditions does not make a point an actual image.

The whole claim is E1: accepted premises, source-backed universal
argument, exact independent finite checks and full semantic review.
Finite independence alone does not give the whole universal claimE3.
C155/C156 are not premises. No full integral basis, rational
realization/census, source1080 coverage, Fermat/root exclusion or Beal
conclusion is asserted.

### Source applicability

#### math_verdict

**GO for source applicability, conditional on the new complete finite
check and final statement/proof review.** Independent reviewer
`/root/t175_review`, 2026-09-27 UTC. I read the T182 preflight,
accepted C161 count row and accepted C162 input/index. No target
count, group arithmetic or sieve was run by this review.

The explicitly fixed prime is293. C161 supplies good displayed reduction,
`n1=294,n2=85222,N=85536=2^5*3^5*11` and whole primary orders
32,243,1. Its historical `selected=false` remains correct under T180's
whole-order cap128. The new task explicitly permits the whole order243;
it neither reinterprets that selector nor performs a new count survey.
C162 supplies the complete ordered eight-element input modulo720.

The inspected fixed primary editions apply without a bound of128 on
group cardinality or an upper bound on the prime:

- Davide Lombardo, *Abelian varieties*, Luxembourg Summer School author
  notes, 3–7 July2018, 72 pages: Chapter2, Theorem6.1 p48;
  Theorem6.2/Remark6.3/Example6.4 p49; Remark6.6 p50. The genus-two
  reciprocal polynomial and `#Jac(Fp)=P(1)` give
  `N=(n1²+n2)/2-p` for COMPLETE proper counts. This explains the
  inherited count dependency. Both infinity points are included in
  Fp and Fp², without importing an odd-degree one-infinity convention.
- Michael Stoll, *Arithmetic of hyperelliptic curves*, author screen
  edition 8 July2020, 46 pages: Definitions2.1–2.2 pp5–6; the Abel
  morphism after Definition4.9 p21; Theorem4.12 pp22–23;
  Corollary4.14 p24; Lemma4.20 p28; Lemma6.3 pp39–40. These provide
  the proper model, actual pointed morphism, Riemann–Roch, rational
  divisor representatives, good reduction and even-degree differential.
- J.S. Milne, *Jacobian Varieties*, corrected author PDF 12 June2021,
  originally the1986 *Arithmetic Geometry* chapter: Theorem8.1 and
  discussion pp27–28, for the relative Jacobian, base change and
  abelian scheme of a smooth family with a section.

The actual PDF bytes are bound below. The bound T177 source memo records
official URLs, fixed editions and archived HTTP200 retrieval dated
2026-09-20. This is reuse of inspected primary sources, with no new
download or assertion about current literature status.

At293, the accepted derivative gcd1 and odd characteristic make the
affine monic sextic smooth. On the reciprocal chart, its two sections
s=±1 have unit derivative2s. The resulting smooth proper pointed
genus-two family satisfies the source hypotheses. Reduction of the
actual Abel morphism covers all heights, denominators, signs and branch
or infinity specializations; it is not restricted to integral affine
coordinates.

The finite certificate must verify nonsquare recentering and the full
proper isomorphism. The old infinities map to A±, with
`div(u)=A++A--m'`, so `[R'-A+]=[R'+A--m']` is the signed Abel class.
All original denominators2,3 are units at293, and Ui(r) cannot vanish
when f(r) is nonsquare because Ui divides f-Vi². Graph transformation
preserves lengths and signs, including repeated and branch support.
Retain C142's positive relation `2D1=[I--I+]` and the corrected D3
split. C148 proof §§2–3 is the generic inert even-degree canonical
representation/composition argument from Riemann–Roch, not a transfer
of a Q-only or odd-degree statement.

Whole-group completeness requires distinct canonical classes, annihilation,
full closure and cardinalities32,243,1 supplied by the count. The Di need
not span locally. Cofactors N/g map onto the primary groups without
being idempotent. Actual dG and quotient cosets for d=(16,9,5) must
be calculated from every element. In particular, whole order243 does
not determine9G: abstract C243 and C27×C9 have image sizes27 and3,
and quotient sizes9 and81 respectively. These are generic controls,
not predictions for this Jacobian. The new243 bounds must reach every
native and independent primary arithmetic/cache route; the old128
guard cannot be bypassed by reporting a smaller generated subgroup.
All294 proper points must supply SAME-point joint tuples across the
three components, including the trivial component.

C149 gives the natural inclusion-induced isomorphism
H/720H -> J(Q)/720J(Q), while C162 gives every rational doubling-locus
point's eight-element input restriction. For its unique ordered k,
`j(P)-sum kiDi=720Q` with Q inJ(Q). Proper pointed reduction followed
by a primary cofactor gives error720c*red(Q) in dG, since c*red(Q)
lies in the whole primary group and d divides720. Thus the same reduced
point provides the joint tuple. This needs no H=J(Q), local Di-spanning,
cyclicity, or annihilation of the entire finite group by720. In
particular the larger3-primary order does not invalidate this argument.

#### scope_verdict

**GO.** Fix only293, M720, d=(16,9,5), original ordered signed Di
and the accepted C162 eight-vector set. No293 point-image conclusion
is imported from prior337 or139 results, or from E0 planning. Pruning
and an unchanged output are both legitimate outcomes.

Decode the original4960-position `lift_K_hex` of620 bytes, and compare
all eight ordered vectors and original indices. C162's compact domain
is already8, and both old and new masks have ONE byte with NO padding.
High0x80 is real candidate7. Keep explicit boundary and wrong-length
controls. Preserve all620 parent fibers and216 aggregates, empties,
tracked bases and both actual infinity coefficients0,(2,0,0).

The C146 application must keep every antecedent: signed integral x,y,z,
xyz!=0, gcd(|x|,|y|,|z|)=1, `x^5+y^3=z^7`; rational r with
`15r^7-35r^6+21r^5=x^5/z^7`; w=rz, theta²+theta+9=0,
`beta=(z²+wz-3w²)-w(z+w)*theta`; and EVERY rational pair
(u,v)!=(0,0) with `beta=(u+v*theta)^3`. C146 supplies uv!=0,
the ACTUAL point `(u/v,((z+w)²+3w²)/v³)` in C(Q), and its Abel
image in2J(Q). Merely meeting some necessary local conditions does
not establish actual-image membership.

Premises are C134,C136,C142,C146,C148,C149,C161(counts),C162(input).
C155/C156 and E0 predictions are not premises. There is no full
integral basis, rational realization/census, source1080 coverage,
Fermat/root exclusion or Beal conclusion. This source GO is not a
premature final mathematical verdict or evidence promotion.

#### operational_notes

No source blocker. The prospective cap243 requires new bounded local
adapters in each independent arithmetic path, without changing frozen
sources or globals. The final review must inspect those adaptations
and the complete canonical check. No future canonical file is cited
as existing evidence. Repository-relative source and input bindings:

| File | SHA256 |
|---|---|
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf` | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f` |
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/source-applicability.md` | `c9b315005fc583aff4aed5452499289547677b4576ca37fa7d03b0aa80385431` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t180-first-sextic-primes241-337-sieve-v1/runs/canonical-v1/counts.json` | `38b858807eaa8f46100c30e41cfc319f111518267987c153a5741d57acd8ee29` |
| `artifacts/m2/t181-first-sextic-prime337-sieve-v1/verification.md` | `46cfedd3e08cd14c7969eb2573f780deb02d1dfc39c2643b04ffd4ff0e33e863` |
| `artifacts/m2/t181-first-sextic-prime337-sieve-v1/runs/canonical-v1/certificate.json` | `7725d61053c241d5b6331ae9b3e4fc1ab799454831ce4a3f439f8d5ac93ea38f` |

<a id="s183"></a>

## 183. First sextic primes347 433 sieve

Statements and finite conclusions

**C164.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q its smooth
projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- the rational
infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let
Di=[graph(Ui,Vi)-m] for the ordered signed pairs
(U1,V1)=(X^2-X-8/3,-70X/3+35/3),
(U2,V2)=(X^2-X-26,-245),
(U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3.
Let K163 be the accepted8-element coefficient set modulo720, bound by
C163 certificate SHA256
fe949a27f035a73ccea6e40add0ab9f4bc4a9bbc25372d085c465e1564cebf21,
with all original620 mod360 parents and216 mod120 bases retained.

Fix B={347,349,353,359,367,373,379,383,389,397,401,409,419,421,431,433}.
EVERY p in B is prime and the original monic sextic has gcd(f,f')=1
modulo p, so its displayed proper model has good reduction. The complete
proper counts n1=#C(Fp),n2=#C(Fp^2), including BOTH infinities, exact
N=#J(Fp)=(n1^2+n2)/2-p, prime factorization and WHOLE2/3/5 orders are:

p | n1 | n2 | N | factorization | whole orders | selected
347 | 348 | 119022 | 119716 | 2^2*173^2 | (4, 1, 1) | False
349 | 350 | 122022 | 121912 | 2^3*7^2*311 | (8, 1, 1) | True
353 | 354 | 125374 | 124992 | 2^6*3^2*7*31 | (64, 9, 1) | True
359 | 360 | 130294 | 129588 | 2^2*3*10799 | (4, 3, 1) | False
367 | 359 | 135397 | 131772 | 2^2*3*79*139 | (4, 3, 1) | False
373 | 374 | 140614 | 139872 | 2^5*3*31*47 | (32, 3, 1) | True
379 | 405 | 143509 | 153388 | 2^2*31*1237 | (4, 1, 1) | False
383 | 384 | 148060 | 147375 | 3^2*5^3*131 | (1, 9, 125) | False
389 | 390 | 152584 | 151953 | 3*50651 | (1, 3, 1) | False
397 | 422 | 158212 | 167751 | 3^4*19*109 | (1, 81, 1) | False
401 | 402 | 162310 | 161556 | 2^2*3*13463 | (4, 3, 1) | False
409 | 410 | 168702 | 167992 | 2^3*11*23*83 | (8, 1, 1) | True
419 | 438 | 175048 | 183027 | 3*13^2*19^2 | (1, 3, 1) | False
421 | 420 | 178924 | 177241 | 421^2 | (1, 1, 1) | False
431 | 432 | 186136 | 185949 | 3^3*71*97 | (1, 27, 1) | False
433 | 494 | 187156 | 215163 | 3^3*13*613 | (1, 27, 1) | False

The NEW prospective selection rule is exactly good AND each whole
2/3/5 primary order<=243 AND whole2 order>4. Thus S={349,353,373,409}.
Older selectors/labels are unchanged. All twelve rejected rows here
have whole2<=4. In K163={0,2e1}+<v>,v=(360,180,540), every coordinate
of v is divisible by4,9,5. At any good prime with whole2<=4 its tuple
vanishes in G2/16G2 x G3/9G3 x G5/5G5. Hence every such input tuple
is the actual I+ or I- tuple, by 2D1=[I--I+]. This observation concerns
whole2 exclusions; no general irrelevance of a group-size-cap exclusion
is asserted. Whole2>4 alone predicts no elimination.

For p in S and ell=2,3,5 let Gp,ell=J(Fp)[ell^infinity],
cp,ell=N/|Gp,ell| and d=(16,9,5). Let Ap be the joint image of ALL
proper R in C_p(Fp), consisting of
(cp,ell*[R-red(I+)])_ell modulo d_ell*Gp,ell, using the SAME R
in every component. The exact full-group and joint-image results are:

p | proper points | whole orders | cofactors | actual dG orders | quotient orders | #Ap | retained inputs
349 | 350 | (8, 1, 1) | (15239, 121912, 121912) | (1, 1, 1) | (8, 1, 1) | 8 | 8
353 | 354 | (64, 9, 1) | (1953, 13888, 124992) | (1, 1, 1) | (64, 9, 1) | 274 | 8
373 | 374 | (32, 3, 1) | (4371, 46624, 139872) | (1, 1, 1) | (32, 3, 1) | 92 | 8
409 | 410 | (8, 1, 1) | (20999, 167992, 167992) | (1, 1, 1) | (8, 1, 1) | 8 | 8

These results cover all 1488 proper points, 5344 addition-table
entries and 19800 coefficient-map entries. Whole groups and actual
quotients, original signed graphs, both infinities, branch and repeated
support cases are retained. Local Di-spanning, cyclicity, exponent from
order, and cofactor idempotence are not assumed.

Define K164={k in K163: for EVERY p in S,
(sum_i ki*cp,ell*red(Di))_ell modulo d_ell*Gp,ell belongs to Ap}.
Intersection uses the SAME coefficient across ALL selected primes.
Then K164=K163, consisting of EXACTLY these8 vectors modulo720,
in original-index order:
(0, 0, 0)
(0, 360, 360)
(360, 180, 540)
(360, 540, 180)
(2, 0, 0)
(2, 360, 360)
(362, 180, 540)
(362, 540, 180)
Every one of the four selected conditions retains all8 inputs. This
statement does not assert that all even coefficient triples pass.
Its mod360 projection is exactly
{(0,0,0),(0,180,180),(2,0,0),(2,180,180)}; its mod120 projection is
exactly {(0,0,0),(0,60,60),(2,0,0),(2,60,60)}.
All620 parent fibers remain with histogram{0:616,2:4}; all216 aggregate
fibers remain with histogram{0:212,2:4}, counting720 vectors.
Both tracked bases(0,24,72),(2,96,48) have EMPTY fibers, with no retained
parent or original candidate indices. Actual infinity coefficients
(0,0,0),(2,0,0) survive. All8 local/common decisions use exactly ONE byte
with NO padding; high0x80 is real candidate7. Expanded indices retain
the original4960 domain8j+4z1+2z2+z3. The common compact bitmap is ff.

For EVERY P in C(Q) with j(P) in2J(Q), its unique NATURAL C149 ordered
coefficient k modulo720 belongs to K164, and its reductions belong to
the stated4- and4-element projection sets. This covers all heights,
denominators, signs and projective specializations. H=J(Q) is not assumed.

In particular, fix theta^2+theta+9=0 and E=Q(theta). For EVERY signed
x,y,z in Z and r in Q with xyz!=0,gcd(|x|,|y|,|z|)=1,x^5+y^3=z^7
and15r^7-35r^6+21r^5=x^5/z^7, put w=rz and
beta=(z^2+wz-3w^2)-w(z+w)*theta. For EVERY rational(u,v)!=(0,0)
with beta=(u+v*theta)^3, C146 gives uv!=0 and the ACTUAL point
P=(u/v,((z+w)^2+3w^2)/v^3) in C(Q) with j(P) in2J(Q).
Every such actual image satisfies this necessary condition under these
FULL hypotheses.

No rational realization/census, full integral basis, source1080 coverage,
local5 coordinates, Fermat/root exclusion or Beal conclusion is asserted.
The full universal result has working level E1 after complete finite
verification and independent semantic review.

### Proof

#### T183 — fixed new good-prime conditions on all natural coefficients

Full working-proof target E1. The exact numerical statement is
statement.txt; its finite assertions require the completed canonical
independent checker. This argument establishes the universal implication.
Exact source versions, pages and hypotheses are in source-applicability.md.
Accepted premise statements and file digests are in input-pins.json.

##### 1. Natural coordinates and complete input

Use C134's smooth projective original sextic, C142's signed ordered Di,
I±, m=I++I- and j(P)=[P-I+]. C136 makes H free on D1,D2,D3.
C149 gives the NATURAL inclusion-induced isomorphism
H/720H -> J(Q)/720J(Q), not an assumption that H=J(Q).
Thus every Q inJ(Q) has a unique ordered coefficient modulo720.
By C163 every rational P with j(P) in2J(Q) has this coefficient in
the accepted8-element set, whose certificate SHA256 is
fe949a27f035a73ccea6e40add0ab9f4bc4a9bbc25372d085c465e1564cebf21.

There are no new lifts. The original4960 domain consists of
k_j+360z over620 ordered parents, z in{0,1}³, with index
8j+4z1+2z2+z3. C163's620-byte lift_K_hex decodes exactly its8
K_vectors in increasing original index order. Its compact K_hex still
uses8 real input positions. New compact masks have exactly ONE
byte and NO padding bits; the final0x80 bit is candidate7.
Every620 original parent and216 older
base is retained; current projections4/4 do not replace them.

##### 2. Complete counts and good proper reduction

Fix B={347,349,353,359,367,373,379,383,389,397,401,409,419,421,431,433}.
Each p receives its own exact primality and derivative-gcd check. For an odd good p, the
original monic squarefree sextic is smooth in the affine chart.
The reciprocal chart t=1/X,s=Y/X³ has constant term1 at t=0 and
two smooth points s=±1, since2s is a unit. These charts form a
projective flat double cover of P¹ over Z_p with geometrically
integral smooth fibers. Six simple tame branch points give genus2.
The sections I± and relative Jacobian therefore meet the Stoll/Milne
good-model, base-change and pointed-reduction hypotheses. A nonconstant
gcd would mark only this displayed model ineligible; it is retained
without asserting an intrinsic bad-reduction classification.

For every good p, the producer enumerates all x and quadratic
characters over Fp and Fp². Independently, the checker enumerates
square multiplicities in both fields, using a certified nonsquare
quadratic extension. Both add the TWO original proper infinities.
Let n1,n2 be the resulting complete curve counts. The genus-two zeta
polynomial is P(T)=1-aT+bT²-paT³+p²T⁴, with
a=p+1-n1 and b=(n1²+n2)/2-(p+1)n1+p. Lombardo's cited zeta
identities give #J(Fp)=P(1)=(n1²+n2)/2-p. Thus the exact integer
N and its prime factorization certify every whole primary order.

The fixed selection is S={good p inB:each2/3/5 primary order<=243
and whole2 order>4}. Every ineligible row remains in the record. The cap
is on full group order, not exponent or generated-subgroup size.
The full selected set is computed without predicting group structure.
EmptyS is allowed and retains all8 inputs.
For the choice of selector note K163={0,2e1}+<v>,v=(360,180,540).
Coordinates ofv are divisible4 and vanish modulo9 and5. If whole2 order<=4,
Lagrange makes its2-component zero, and the other quotient components also
vanish. Every input then has one actual infinity tuple. This explains the
necessary-potential threshold; it predicts neither exponent nor elimination
when whole2>4. The new243 cap concerns implementation size only; both
separate primary routes explicitly support it. Previous selectors are unchanged.

##### 3. Actual signed divisors and whole primary groups

For each selected prime certify a center r with f(r) a nonzero
nonsquare. The binary projective change underlying
u=1/(X-r),v=Y/(X-r)³ gives fr=u⁶f(r+1/u), a smooth even-degree
model with inert infinity fiber m'. The original infinities become
A±=(0,±1). No rational point lies over X=r or over the new infinity,
so complete transformed affine enumeration covers every original
proper point, including the two original infinities.

The identity div(u)=A++A--m' identifies the old baseline with m'.
The signed graph transforms are Ui'=u²Ui(r+1/u)/Ui(r) and
Vi'=u³Vi(r+1/u) moduloUi'. Since Ui divides f-Vi², a zero Ui(r)
would contradict nonsquare f(r). All original denominators are units.
The transform preserves graph lengths and signs, including repeated
and branch support. The actual pointed class is
[R'-A+]=[R'+A--m']. A+ represents zero, A- involves repeated support.
Each row checks the signed identity2D1=[I--I+] and the D3 split at
(1/2,245/8),(3,65), preserving the corrected ordinate conventions.

C148's generic inert canonical representation and composition proof
applies after these hypotheses: Riemann–Roch with canonical divisor
m' gives a unique monic quadratic graph for every nonzero class,
and(1,0) for zero. Independent polynomial/divisor arithmetic covers
cancellation and jets. This is not an odd-degree-only Mumford theorem
or an unproved transfer of the rational C147 cover to finite fields.

For each ell=2,3,5 let g=ell^v_ell(N), c=N/g, G=J(Fp)[ell^infinity].
Multiplication byc kills all other primary parts and is invertible
onG; it maps ontoG but need not be idempotent. The certificate lists
distinct canonical classes inG, exact generation witnesses, orders,
annihilation and ALL addition-table entries. Closure and cardinalityg
then prove this is the WHOLE primary subgroup. A subgroup generated
by the displayed Di alone is insufficient; other sources are allowed.

For d=(16,9,5), form dG from EVERY element and all quotient cosets.
Check every coefficient-map entry against the group law and quotient.
No exponent is inferred from order. Trivial groups and nontrivial dG
are both retained. For EVERY proper point R, take the three classes
c_ell[R-red(I+)] modulo d_ellG_ell and collect their JOINT tuple Ap.
The SAME R supplies every component, so separate component images
and their Cartesian product cannot replace Ap.

##### 4. Exact common decisions and every inherited fiber

Each selected row records all8 local decisions. Its tuple for k
uses the residues modulo16,9,5 because the respective quotients are
killed by these integers. Intersect all selected masks on the SAME
k; only then form Knew and its modulo360/120 projections. All8
optimized decisions are compared against independent scalar reference.
The byte consists entirely of real candidate bits; require the exact
one-byte length. Expand each retained bit to its original4960 position, with no new candidate or reordered input.

All620 parent records retain their binary lift indices, including
empty fibers. All216 aggregates retain nonempty parent indices and
ALL original candidate indices above each base; aggregate counts count
720 vectors, not parent fibers. The independent checker reconstructs
every fiber and both projections. Tracked120 bases(0,24,72),(2,96,48)
are reported without a prescribed answer. Known720 vectors0,(2,0,0)
must survive, as they are actual I± coefficients; other lifts need not.

##### 5. Universal necessity and the full actual-image application

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives its unique
natural k inK163 and Q inJ(Q) with j(P)-sum_i kiDi=720Q.
At every selected good prime, proper pointed reduction is defined
for P regardless of denominators or specialization to infinity/branch.
The source-backed Jacobian compatibility sends j(P) to
[red(P)-red(I+)]. Multiplying the equality byc gives error
720c*red(Q). Since c*red(Q) belongs toG and d divides720, this
error lies indG. Hence the coefficient tuple equals the tuple of
the SAME red(P) inAp. The SAME global k passes EVERY selected prime,
so it is inKnew, and its reductions lie in the recorded lower
projection sets.
No height, denominator, sign, integrality or affine restriction occurs.
This is necessity and supplies no local-global sufficiency.

For the C146 application take EVERY signed x,y,z inZ with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x^5+y³=z⁷; EVERY rational r with
15r⁷-35r⁶+21r⁵=x^5/z⁷; w=rz; theta²+theta+9=0;
beta=(z²+wz-3w²)-w(z+w)theta; and EVERY rational pair(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 supplies uv!=0 and the actual point
P=(u/v,((z+w)²+3w²)/v³) onC with j(P) in2J(Q). Therefore every
such image satisfies the new necessary condition. Merely satisfying
some necessary local conditions does not make a point an actual image.

The whole claim is E1: accepted premises, source-backed universal
argument, exact independent finite checks and full semantic review.
Finite independence alone does not give the whole universal claimE3.
C155/C156 are not premises. No full integral basis, rational
realization/census, source1080 coverage, Fermat/root exclusion or Beal
conclusion is asserted.

### Source applicability

#### math_verdict

**GO for source applicability, conditional on complete fresh finite
verification and final statement/proof review.** Independent reviewer
`/root/t175_review`, 2026-09-27 UTC. I read the fresh T183 preflight
and accepted C163 input/index. No target arithmetic was run.

The inspected fixed primary editions support the new count and reduction
arguments without an upper bound433 on the prime or128 on group size:

- Davide Lombardo, *Abelian varieties*, Luxembourg Summer School author
  notes, 3–7 July2018, 72 pages: Chapter2, Theorem6.1 p48;
  Theorem6.2/Remark6.3/Example6.4 p49; Remark6.6 p50. For genus two,
  `P(T)=1-aT+bT²-paT³+p²T⁴`, `a=p+1-n1`,
  `b=(n1²+n2)/2-(p+1)n1+p` and `#Jac(Fp)=P(1)` imply
  `N=(n1²+n2)/2-p`. Both inputs must be complete PROPER counts.
- Michael Stoll, *Arithmetic of hyperelliptic curves*, author screen
  edition 8 July2020, 46 pages: Definitions2.1–2.2 pp5–6; the Abel
  morphism after Definition4.9 p21; Theorem4.12 pp22–23;
  Corollary4.14 p24; Lemma4.20 p28; Lemma6.3 pp39–40. These supply
  the proper model, pointed morphism, Riemann–Roch, divisor representatives,
  good reduction and even-degree differential.
- J.S. Milne, *Jacobian Varieties*, corrected author PDF 12 June2021,
  originally the1986 *Arithmetic Geometry* chapter: Theorem8.1 and
  discussion pp27–28, for the relative Jacobian, base change and
  abelian scheme of a smooth family with a section.

Exact PDFs are bound below. The bound T177 source memo identifies their
official URLs, editions and archived HTTP200 retrieval dated2026-09-20.
This reuses inspected primary bytes without a fresh download or a claim
about current literature status.

All sixteen displayed reductions require fresh primality and derivative-gcd
classification. At each good odd prime, squarefreeness of the monic sextic
and the reciprocal sections s=±1 with unit derivative2s give a smooth
proper pointed genus-two model. Include BOTH infinities in Fp and Fp².
The quadratic extension must use a verified nonsquare parameter; square,
nonsquare and zero fibers need their correct multiplicities. Singular
displayed rows remain excluded without claiming intrinsic bad reduction
for every possible model. No accepted C161 count row supplies these new
counts. The exact fresh N and its factorization determine whole primary
orders, not merely a subgroup observed in later generation.

The prospective selector is exactly good AND each whole2/3/5 order<=243
AND whole2>4. Its stated relevance to this input is sound. Every accepted
k has the form epsilon*e1+n*v modulo720, with epsilon in{0,2},
v=(360,180,540), and n in{0,1,2,3}. Every coordinate of v is divisible
by4,9 and5. At a good prime with whole2 order<=4, Lagrange's theorem
makes4 annihilate that whole group. The v contribution is therefore zero
in the2 quotient and in the quotients by9G and5G. The joint tuple of k
equals that of epsilon*e1 in ALL components simultaneously. C142's
positive relation2D1=[I--I+] identifies these two tuples with the SAME
proper point I+ for epsilon0 or I- for epsilon2. Thus all eight inputs
pass there. This argument needs no all-even theorem or separate choices
of points. Whole2>4 only indicates possible information; it predicts no
pruning. A bound exclusion is a scope decision, and complete verification
of the chosen S does not require computing images at rejected primes.

At every selected prime verify nonsquare recentering as a proper
isomorphism. Old infinities map to A± and `div(u)=A++A--m'`, so
`[R'-A+]=[R'+A--m']` is the actual signed Abel class. Denominators2,3
are units in this domain, and Ui(r) cannot vanish when f(r) is nonsquare
because Ui divides f-Vi². Graph transformation preserves multiplicities
and signs, including repeated/branch support. Retain C142's positive
infinity relation and corrected D3 split. C148 proof §§2–3 gives the
generic inert even-degree canonical representation/composition argument;
it is neither a Q-only C147 transfer nor an odd-degree-only theorem.

Whole groups require canonical distinctness, annihilation, full closure
and the cardinalities from the fresh counts. Local Di-spanning is not
assumed. Cofactors N/g map onto primary groups without idempotence.
Compute actual dG/cosets from every element for d=(16,9,5); whole
order alone determines neither exponent nor dG. The separately pinned
T182 cap243 paths retain their independent arithmetic and must not mutate
frozen globals or send new large groups through T173's old128 guards.
Every joint tuple must use one SAME proper point across all components.
Every input must use the SAME coefficient across all selected primes.

C149's natural H/720H -> J(Q)/720J(Q) isomorphism gives a unique
ordered k for every rational Abel class, and C163 restricts a rational
doubling-locus point to the eight inputs. Write
`j(P)-sum kiDi=720Q` with Q inJ(Q). Proper pointed reduction sends
j(P) to `[red(P)-red(I+)]`. After a primary cofactor, the error lies
in dG because c*red(Q) is in the whole group and d divides720.
Thus the same reduced point witnesses each joint condition. This covers
all heights, denominators, signs and branch/infinity specializations,
without H=J(Q), cyclicity, local generation or finite exponent720.

#### scope_verdict

**GO.** Fix exactly
`[347,349,353,359,367,373,379,383,389,397,401,409,419,421,431,433]`,
the original ordered signed Di, M720, d=(16,9,5), and accepted C163 K8.
All sixteen rows and every prime selected by the new rule must remain.
Empty S is valid and preserves all eight inputs; other outcomes are
not predicted. Fresh counts are part of this task, not an imported
C161 premise or a reinterpretation of an older selection rule.

Decode the original4960-position620-byte lift bitmap and compare all
eight ordered vectors and original indices. Current and new compact
masks each have ONE byte and eight REAL bits; high0x80 is candidate7,
not padding. Retain all620 original parents and216 aggregate fibers,
including empties, tracked bases and actual infinity coefficients0,(2,0,0).
Intersection precedes projection, and aggregate counts count720 vectors.

The C146 application keeps EVERY signed integral x,y,z with xyz!=0,
gcd(|x|,|y|,|z|)=1 and `x^5+y^3=z^7`; EVERY rational r with
`15r^7-35r^6+21r^5=x^5/z^7`; w=rz, theta²+theta+9=0,
`beta=(z²+wz-3w²)-w(z+w)*theta`; and EVERY rational pair
(u,v)!=(0,0) with `beta=(u+v*theta)^3`. C146 gives uv!=0, the
actual point `(u/v,((z+w)²+3w²)/v³)` in C(Q), and its Abel image
in2J(Q). Necessary local conditions do not establish actual membership.

Premises are C134,C136,C142,C146,C148,C149,C163. No C155/C156 or
E0 higher-lift planning result is a necessary premise. There is no full
integral basis, rational realization/census, source1080 coverage,
Fermat/root exclusion or Beal conclusion. Final full E1 review remains
pending the exact statement, proof and completed finite evidence.

#### operational_notes

No source blocker. The eight repository-relative bindings below identify
the primary editions, generic mathematical dependencies and accepted
input. The C163 index binds its exact statement/proof and the separate
cap243 arithmetic paths. No future T183 canonical file is cited as
existing evidence.

| File | SHA256 |
|---|---|
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf` | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f` |
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/source-applicability.md` | `c9b315005fc583aff4aed5452499289547677b4576ca37fa7d03b0aa80385431` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t182-first-sextic-prime293-sieve-v1/verification.md` | `2286849a07a7286644ebe6719d93d0401237442f52e821110bd13062303f6853` |
| `artifacts/m2/t182-first-sextic-prime293-sieve-v1/runs/canonical-v1/certificate.json` | `fe949a27f035a73ccea6e40add0ab9f4bc4a9bbc25372d085c465e1564cebf21` |

<a id="s184"></a>

## 184. First sextic primes439 541 sieve

Statements and finite conclusions

**C165.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q its smooth
projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- the rational
infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let
Di=[graph(Ui,Vi)-m] for the ordered signed pairs
(U1,V1)=(X^2-X-8/3,-70X/3+35/3),
(U2,V2)=(X^2-X-26,-245),
(U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3.
Let K164 be the accepted8-element coefficient set modulo720, bound by
C164 certificate SHA256
c20dbe6d868010f5ecb5da72924a979e1cdc09b3bfdb85b4d44b035758ff2a86,
with all original620 mod360 parents and216 mod120 bases retained.

Fix B={439,443,449,457,461,463,467,479,487,491,499,503,509,521,523,541}.
EVERY p in B is prime and gcd(f,f')=1 modulo p. Its displayed proper
model therefore has good reduction. Complete proper counts n1=#C(Fp),
n2=#C(Fp^2), including BOTH infinities, exact
N=#J(Fp)=(n1^2+n2)/2-p, factorization and WHOLE2/3/5 orders are:

p | n1 | n2 | N | factorization | whole orders | selected
439 | 440 | 194094 | 193408 | 2^7*1511 | (128, 1, 1) | True
443 | 480 | 196704 | 213109 | 13^3*97 | (1, 1, 1) | False
449 | 450 | 203302 | 202452 | 2^2*3*16871 | (4, 3, 1) | False
457 | 458 | 209110 | 208980 | 2^2*3^5*5*43 | (4, 243, 5) | False
461 | 432 | 212500 | 199101 | 3*7*19*499 | (1, 3, 1) | False
463 | 464 | 216190 | 215280 | 2^4*3^2*5*13*23 | (16, 9, 5) | True
467 | 468 | 219940 | 219015 | 3^2*5*31*157 | (1, 9, 5) | False
479 | 462 | 228808 | 220647 | 3*7^2*19*79 | (1, 3, 1) | False
487 | 488 | 237070 | 237120 | 2^6*3*5*13*19 | (64, 3, 5) | True
491 | 492 | 243040 | 242061 | 3*80687 | (1, 3, 1) | False
499 | 525 | 248629 | 261628 | 2^2*65407 | (4, 1, 1) | False
503 | 504 | 252430 | 252720 | 2^4*3^5*5*13 | (16, 243, 5) | True
509 | 546 | 259360 | 278229 | 3*7*13249 | (1, 3, 1) | False
521 | 516 | 270436 | 267825 | 3*5^2*3571 | (1, 3, 25) | False
523 | 539 | 274501 | 281988 | 2^2*3^3*7*373 | (4, 27, 1) | False
541 | 549 | 291649 | 295984 | 2^4*13*1423 | (16, 1, 1) | True

The NEW prospective selector is exactly good AND each whole2/3/5
primary order<=243 AND whole2 order>4. Thus S={439,463,487,503,541}.
Older selectors/labels are unchanged. All11 rejected rows in this batch
have whole2<=4. In K164={0,2e1}+<v>,v=(360,180,540), every coordinate
of v is divisible4,9,5. At a good prime with whole2<=4 its tuple
vanishes in G2/16G2 x G3/9G3 x G5/5G5, so every input tuple is the
actual I+ or I- tuple by2D1=[I--I+]. This concerns whole2 exclusions,
not general irrelevance of cap exclusions. Whole2>4 predicts no pruning.

For p in S and ell=2,3,5 let Gp,ell=J(Fp)[ell^infinity],
cp,ell=N/|Gp,ell| and d=(16,9,5). Let Ap be the joint image of ALL
proper R in C_p(Fp), consisting of
(cp,ell*[R-red(I+)])_ell modulo d_ell*Gp,ell, with the SAME R
in every component. The exact full-group and joint-image results are:

p | proper points | whole orders | cofactors | actual dG orders | quotient orders | #Ap | retained inputs
439 | 440 | (128, 1, 1) | (1511, 193408, 193408) | (1, 1, 1) | (128, 1, 1) | 123 | 8
463 | 464 | (16, 9, 5) | (13455, 23920, 43056) | (1, 1, 1) | (16, 9, 5) | 336 | 8
487 | 488 | (64, 3, 5) | (3705, 79040, 47424) | (1, 1, 1) | (64, 3, 5) | 352 | 4
503 | 504 | (16, 243, 5) | (15795, 1040, 50544) | (1, 3, 1) | (16, 81, 5) | 484 | 8
541 | 549 | (16, 1, 1) | (18499, 295984, 295984) | (1, 1, 1) | (16, 1, 1) | 16 | 8

All 2445 proper points, 80466 addition-table entries and 24750
coefficient-map entries are covered. Whole groups and actual quotients,
original signed graphs, both infinities, branch and repeated support
are retained. In particular9G at503 has order3 and is not discarded.
Local Di-spanning, cyclicity, exponent from order and cofactor
idempotence are not assumed.

Define K165={k in K164: for EVERY p in S,
(sum_i ki*cp,ell*red(Di))_ell modulo d_ell*Gp,ell belongs to Ap}.
Intersection uses the SAME coefficient across all selected primes.
Then K165 consists of EXACTLY these4 vectors modulo720, in original-index order:
(0, 0, 0)
(0, 360, 360)
(2, 0, 0)
(2, 360, 360)
The487 condition alone gives this exact common subset on the accepted
8 inputs; each other selected prime retains all8. No all-even assertion
is made. The mod360 and mod120 projections each equal
{(0,0,0),(2,0,0)}, of cardinality2.
All620 parent fibers remain with histogram{0: 618, 2: 2}; all216 aggregates
remain with histogram{0: 214, 2: 2}, counting720 vectors. Both tracked bases
(0,24,72),(2,96,48) have EMPTY fibers, without retained parent or original
candidate indices. Actual infinity coefficients0,(2,0,0) survive.
The current local/common masks still index all8 INPUT positions: one byte,
eight real bits and NO padding; high0x80 is real input7. The common mask
is33, selecting input indices0,1,4,5. Its four OUTPUT vectors do not
change that mask domain. Expanded indices retain the original4960 domain
8j+4z1+2z2+z3 and all620 bytes.

For EVERY P in C(Q) with j(P) in2J(Q), its unique NATURAL C149 ordered
coefficient k modulo720 belongs to K165, and its reductions belong to
the stated2- and2-element projection sets. This covers all heights,
denominators, signs and projective specializations; H=J(Q) is not assumed.

In particular, fix theta^2+theta+9=0 and E=Q(theta). For EVERY signed
x,y,z in Z and r in Q with xyz!=0,gcd(|x|,|y|,|z|)=1,x^5+y^3=z^7
and15r^7-35r^6+21r^5=x^5/z^7, put w=rz and
beta=(z^2+wz-3w^2)-w(z+w)*theta. For EVERY rational(u,v)!=(0,0)
with beta=(u+v*theta)^3, C146 gives uv!=0 and the ACTUAL point
P=(u/v,((z+w)^2+3w^2)/v^3) in C(Q) with j(P) in2J(Q).
Every such actual image satisfies this necessary condition under these
FULL hypotheses.

No rational realization/census, full integral basis, source1080 coverage,
local5 coordinates, Fermat/root exclusion or Beal conclusion is asserted.
The full universal result has working level E1 after complete finite
verification and independent semantic review.

### Proof

#### T184 — fixed new good-prime conditions on all natural coefficients

Full working-proof target E1. The exact numerical statement is
statement.txt; its finite assertions require the completed canonical
independent checker. This argument establishes the universal implication.
Exact source versions, pages and hypotheses are in source-applicability.md.
Accepted premise statements and file digests are in input-pins.json.

##### 1. Natural coordinates and complete input

Use C134's smooth projective original sextic, C142's signed ordered Di,
I±, m=I++I- and j(P)=[P-I+]. C136 makes H free on D1,D2,D3.
C149 gives the NATURAL inclusion-induced isomorphism
H/720H -> J(Q)/720J(Q), not an assumption that H=J(Q).
Thus every Q inJ(Q) has a unique ordered coefficient modulo720.
By C164 every rational P with j(P) in2J(Q) has this coefficient in
the accepted8-element set, whose certificate SHA256 is
c20dbe6d868010f5ecb5da72924a979e1cdc09b3bfdb85b4d44b035758ff2a86.

There are no new lifts. The original4960 domain consists of
k_j+360z over620 ordered parents, z in{0,1}³, with index
8j+4z1+2z2+z3. C164's620-byte lift_K_hex decodes exactly its8
K_vectors in increasing original index order. Its compact K_hex still
uses8 real input positions. New compact masks have exactly ONE
byte and NO padding bits; the final0x80 bit is candidate7.
Every620 original parent and216 older
base is retained; current projections4/4 do not replace them.

##### 2. Complete counts and good proper reduction

Fix B={439,443,449,457,461,463,467,479,487,491,499,503,509,521,523,541}.
Each p receives its own exact primality and derivative-gcd check. For an odd good p, the
original monic squarefree sextic is smooth in the affine chart.
The reciprocal chart t=1/X,s=Y/X³ has constant term1 at t=0 and
two smooth points s=±1, since2s is a unit. These charts form a
projective flat double cover of P¹ over Z_p with geometrically
integral smooth fibers. Six simple tame branch points give genus2.
The sections I± and relative Jacobian therefore meet the Stoll/Milne
good-model, base-change and pointed-reduction hypotheses. A nonconstant
gcd would mark only this displayed model ineligible; it is retained
without asserting an intrinsic bad-reduction classification.

For every good p, the producer enumerates all x and quadratic
characters over Fp and Fp². Independently, the checker enumerates
square multiplicities in both fields, using a certified nonsquare
quadratic extension. Both add the TWO original proper infinities.
Let n1,n2 be the resulting complete curve counts. The genus-two zeta
polynomial is P(T)=1-aT+bT²-paT³+p²T⁴, with
a=p+1-n1 and b=(n1²+n2)/2-(p+1)n1+p. Lombardo's cited zeta
identities give #J(Fp)=P(1)=(n1²+n2)/2-p. Thus the exact integer
N and its prime factorization certify every whole primary order.

The fixed selection is S={good p inB:each2/3/5 primary order<=243
and whole2 order>4}. Every ineligible row remains in the record. The cap
is on full group order, not exponent or generated-subgroup size.
The full selected set is computed without predicting group structure.
EmptyS is allowed and retains all8 inputs.
For the choice of selector note K164={0,2e1}+<v>,v=(360,180,540).
Coordinates ofv are divisible4 and vanish modulo9 and5. If whole2 order<=4,
Lagrange makes its2-component zero, and the other quotient components also
vanish. Every input then has one actual infinity tuple. This explains the
necessary-potential threshold; it predicts neither exponent nor elimination
when whole2>4. The new243 cap concerns implementation size only; both
separate primary routes explicitly support it. Previous selectors are unchanged.

##### 3. Actual signed divisors and whole primary groups

For each selected prime certify a center r with f(r) a nonzero
nonsquare. The binary projective change underlying
u=1/(X-r),v=Y/(X-r)³ gives fr=u⁶f(r+1/u), a smooth even-degree
model with inert infinity fiber m'. The original infinities become
A±=(0,±1). No rational point lies over X=r or over the new infinity,
so complete transformed affine enumeration covers every original
proper point, including the two original infinities.

The identity div(u)=A++A--m' identifies the old baseline with m'.
The signed graph transforms are Ui'=u²Ui(r+1/u)/Ui(r) and
Vi'=u³Vi(r+1/u) moduloUi'. Since Ui divides f-Vi², a zero Ui(r)
would contradict nonsquare f(r). All original denominators are units.
The transform preserves graph lengths and signs, including repeated
and branch support. The actual pointed class is
[R'-A+]=[R'+A--m']. A+ represents zero, A- involves repeated support.
Each row checks the signed identity2D1=[I--I+] and the D3 split at
(1/2,245/8),(3,65), preserving the corrected ordinate conventions.

C148's generic inert canonical representation and composition proof
applies after these hypotheses: Riemann–Roch with canonical divisor
m' gives a unique monic quadratic graph for every nonzero class,
and(1,0) for zero. Independent polynomial/divisor arithmetic covers
cancellation and jets. This is not an odd-degree-only Mumford theorem
or an unproved transfer of the rational C147 cover to finite fields.

For each ell=2,3,5 let g=ell^v_ell(N), c=N/g, G=J(Fp)[ell^infinity].
Multiplication byc kills all other primary parts and is invertible
onG; it maps ontoG but need not be idempotent. The certificate lists
distinct canonical classes inG, exact generation witnesses, orders,
annihilation and ALL addition-table entries. Closure and cardinalityg
then prove this is the WHOLE primary subgroup. A subgroup generated
by the displayed Di alone is insufficient; other sources are allowed.

For d=(16,9,5), form dG from EVERY element and all quotient cosets.
Check every coefficient-map entry against the group law and quotient.
No exponent is inferred from order. Trivial groups and nontrivial dG
are both retained. For EVERY proper point R, take the three classes
c_ell[R-red(I+)] modulo d_ellG_ell and collect their JOINT tuple Ap.
The SAME R supplies every component, so separate component images
and their Cartesian product cannot replace Ap.

##### 4. Exact common decisions and every inherited fiber

Each selected row records all8 local decisions. Its tuple for k
uses the residues modulo16,9,5 because the respective quotients are
killed by these integers. Intersect all selected masks on the SAME
k; only then form Knew and its modulo360/120 projections. All8
optimized decisions are compared against independent scalar reference.
The byte consists entirely of real candidate bits; require the exact
one-byte length. Expand each retained bit to its original4960 position, with no new candidate or reordered input.

All620 parent records retain their binary lift indices, including
empty fibers. All216 aggregates retain nonempty parent indices and
ALL original candidate indices above each base; aggregate counts count
720 vectors, not parent fibers. The independent checker reconstructs
every fiber and both projections. Tracked120 bases(0,24,72),(2,96,48)
are reported without a prescribed answer. Known720 vectors0,(2,0,0)
must survive, as they are actual I± coefficients; other lifts need not.

##### 5. Universal necessity and the full actual-image application

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives its unique
natural k inK164 and Q inJ(Q) with j(P)-sum_i kiDi=720Q.
At every selected good prime, proper pointed reduction is defined
for P regardless of denominators or specialization to infinity/branch.
The source-backed Jacobian compatibility sends j(P) to
[red(P)-red(I+)]. Multiplying the equality byc gives error
720c*red(Q). Since c*red(Q) belongs toG and d divides720, this
error lies indG. Hence the coefficient tuple equals the tuple of
the SAME red(P) inAp. The SAME global k passes EVERY selected prime,
so it is inKnew, and its reductions lie in the recorded lower
projection sets.
No height, denominator, sign, integrality or affine restriction occurs.
This is necessity and supplies no local-global sufficiency.

For the C146 application take EVERY signed x,y,z inZ with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x^5+y³=z⁷; EVERY rational r with
15r⁷-35r⁶+21r⁵=x^5/z⁷; w=rz; theta²+theta+9=0;
beta=(z²+wz-3w²)-w(z+w)theta; and EVERY rational pair(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 supplies uv!=0 and the actual point
P=(u/v,((z+w)²+3w²)/v³) onC with j(P) in2J(Q). Therefore every
such image satisfies the new necessary condition. Merely satisfying
some necessary local conditions does not make a point an actual image.

The whole claim is E1: accepted premises, source-backed universal
argument, exact independent finite checks and full semantic review.
Finite independence alone does not give the whole universal claimE3.
C155/C156 are not premises. No full integral basis, rational
realization/census, source1080 coverage, Fermat/root exclusion or Beal
conclusion is asserted.

### Source applicability

#### math_verdict

**GO for source applicability, conditional on complete fresh finite
verification and final statement/proof review.** Independent reviewer
`/root/t175_review`, 2026-09-27 UTC. I read the T184 preflight and
accepted C164 index/input. No target arithmetic was run.

The fixed primary editions already inspected apply without a prime541
cutoff or the old128 implementation bound:

- Davide Lombardo, *Abelian varieties*, Luxembourg Summer School author
  notes, 3–7 July2018, 72 pages: Chapter2, Theorem6.1 p48;
  Theorem6.2/Remark6.3/Example6.4 p49; Remark6.6 p50. The genus-two
  reciprocal polynomial `P(T)=1-aT+bT²-paT³+p²T⁴`, with
  `a=p+1-n1`, `b=(n1²+n2)/2-(p+1)n1+p`, and
  `#Jac(Fp)=P(1)` gives `N=(n1²+n2)/2-p` from COMPLETE proper counts.
- Michael Stoll, *Arithmetic of hyperelliptic curves*, author screen
  edition 8 July2020, 46 pages: Definitions2.1–2.2 pp5–6; the Abel
  morphism after Definition4.9 p21; Theorem4.12 pp22–23;
  Corollary4.14 p24; Lemma4.20 p28; Lemma6.3 pp39–40. These provide
  the proper model, pointed morphism, Riemann–Roch, divisor representatives,
  good reduction and even-degree differential.
- J.S. Milne, *Jacobian Varieties*, corrected author PDF 12 June2021,
  originally the1986 *Arithmetic Geometry* chapter: Theorem8.1 and
  discussion pp27–28, for the relative Jacobian, base change and
  abelian scheme of a smooth family with a section.

The actual PDFs are bound below. The bound T177 source memo records
their official URLs, fixed editions and archived HTTP200 retrieval on
2026-09-20. No new download or latest-literature claim is made.

Each new prime requires fresh exact primality and original derivative-gcd
classification. At a good odd prime, the squarefree monic sextic and
reciprocal sections s=±1 with unit derivative2s give a smooth proper
pointed genus-two model. Both infinities enter the Fp and Fp² counts.
The extension parameter must be nonsquare; zero, square and nonsquare
affine fibers must receive multiplicities1,2,0. Singular displayed rows
remain explicitly excluded without claiming intrinsic bad reduction
under every model. No earlier count supplies a new row. Exact N and
factorization give whole primary orders, not observed subgroup sizes.

The prospective selector remains good AND each whole2/3/5 order<=243
AND whole2>4. Its relevance to the current input is justified by
K8={0,2e1}+<v>, v=(360,180,540), with coordinates divisible4,9,5.
If whole2<=4, Lagrange makes the v contribution zero in the2 group;
the other contributions vanish modulo9G and5G. Every input tuple then
equals that of epsilon*e1, epsilon in{0,2}. The positive C142 relation
2D1=[I--I+] identifies it with the SAME I+ or I- in all components.
Thus exclusions by whole2<=4 cannot prune this input. This proves no
general irrelevance of primes above cap243, and whole2>4 predicts no
pruning. Empty selection is valid and retains the full eight inputs.

For every selected prime, verify nonsquare recentering as a proper
isomorphism. Old infinities become A± and `div(u)=A++A--m'`, giving
the actual Abel class `[R'-A+]=[R'+A--m']`. Original denominators2,3
are units, and Ui(r) cannot vanish because Ui divides f-Vi² while
f(r) is nonsquare. Graph transformations preserve lengths and signs,
including repeated and branch support. Keep C142's positive infinity
relation and corrected D3 split. C148 proof §§2–3 is the generic inert
even-degree Riemann–Roch representation/composition argument; neither a
Q-only C147 transfer nor an odd-degree-only theorem supplies this step.

Whole groups require canonical distinctness, annihilation, complete
closure and the fresh cardinalities. Cofactors N/g map onto primary
groups without idempotence. Actual dG and cosets for d=(16,9,5) must
be computed from EVERY group element; exponent, cyclicity and local
Di-spanning are not assumed. Separately pinned T182 cap243 paths may
be reused without changing frozen globals or sending new groups through
the old128 guards. Every joint tuple uses one SAME proper point across
components; intersection uses the SAME coefficient across all primes.

C149 supplies the NATURAL H/720H -> J(Q)/720J(Q) isomorphism, while
C164 supplies every rational doubling-locus point's eight-element input
restriction. For its unique ordered k, write
`j(P)-sum kiDi=720Q` with Q inJ(Q). Proper pointed reduction sends
j(P) to `[red(P)-red(I+)]`. A primary cofactor puts the error in
dG since c*red(Q) is in the whole group and d divides720. The same
red(P) supplies all joint components. This covers all heights,
denominators, signs and branch/infinity specializations, without H=J(Q)
or annihilation of the entire finite Jacobian by720.

#### scope_verdict

**GO.** Fix exactly
`[439,443,449,457,461,463,467,479,487,491,499,503,509,521,523,541]`,
the original ordered signed Di, M720, d=(16,9,5) and accepted C164 K8.
Retain every classified row and every selected prime. Fresh counts are
this task's result, not an imported earlier count premise. Historical
selection labels and frozen packages remain unchanged.

Decode the original4960-position620-byte lift bitmap and check all eight
ordered vectors and original indices. Both prior and new compact masks
contain ONE byte with eight REAL bits and no padding; high0x80 is
candidate7. Preserve all620 original parents and216 aggregate fibers,
including empties, tracked bases and infinity coefficients0,(2,0,0).
Intersect before projection; aggregate counts count720 vectors.

The actual-image application keeps EVERY signed integral x,y,z with
xyz!=0, gcd(|x|,|y|,|z|)=1 and `x^5+y^3=z^7`; EVERY rational r
with `15r^7-35r^6+21r^5=x^5/z^7`; w=rz, theta²+theta+9=0 and
`beta=(z²+wz-3w²)-w(z+w)*theta`; and EVERY rational pair
(u,v)!=(0,0) with `beta=(u+v*theta)^3`. C146 supplies uv!=0,
the ACTUAL point `(u/v,((z+w)²+3w²)/v³)` in C(Q), and its Abel
image in2J(Q). Necessary local conditions do not establish membership.

Direct premises are C134,C136,C142,C146,C148,C149,C164. C155/C156,
conditional old61/181 deductions and E0 higher-lift planning are not
necessary premises. No full integral basis, rational realization/census,
source1080 coverage, Fermat/root exclusion or Beal conclusion follows.
The final full E1 verdict awaits the exact statement, proof and terminal
finite evidence; this source GO is not that final verdict.

#### operational_notes

No source blocker. The eight bindings below identify the actual primary
editions, generic dependencies and accepted input. The C164 index binds
its exact statement, proof and reviewed arithmetic provenance. No future
T184 canonical file is cited as existing evidence. Paths are relative
to the repository root.

| File | SHA256 |
|---|---|
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf` | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f` |
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/source-applicability.md` | `c9b315005fc583aff4aed5452499289547677b4576ca37fa7d03b0aa80385431` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t183-first-sextic-primes347-433-sieve-v1/verification.md` | `724f605217be37c32da53a358ebbc2c4a4df3c64995080f04cab2a2327606782` |
| `artifacts/m2/t183-first-sextic-primes347-433-sieve-v1/runs/canonical-v1/certificate.json` | `c20dbe6d868010f5ecb5da72924a979e1cdc09b3bfdb85b4d44b035758ff2a86` |

<a id="s185"></a>

## 185. First sextic primes547 641 sieve

Statements and finite conclusions

**C166.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q its smooth
projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- the rational
infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let
Di=[graph(Ui,Vi)-m] for the ordered signed pairs
(U1,V1)=(X^2-X-8/3,-70X/3+35/3),
(U2,V2)=(X^2-X-26,-245),
(U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3.
Let K165 be the accepted4-element coefficient set modulo720, bound by
C165 certificate SHA256
f6f1577dd8ab678438a4d85a5231d50eb2062bce7ec82bc483688312f8c2d51b,
with all original620 mod360 parents and216 mod120 bases retained.

Fix B={547,557,563,569,571,577,587,593,599,601,607,613,617,619,631,641}.
EVERY p in B is prime and gcd(f,f')=1 modulo p. Its displayed proper
model therefore has good reduction. Complete proper counts n1=#C(Fp),
n2=#C(Fp^2), including BOTH infinities, exact
N=#J(Fp)=(n1^2+n2)/2-p, factorization and WHOLE2/3/5 orders are:

p | n1 | n2 | N | factorization | whole orders | selected
547 | 548 | 300046 | 299628 | 2^2*3^2*7*29*41 | (4, 9, 1) | False
557 | 570 | 311316 | 317551 | 13^2*1879 | (1, 1, 1) | False
563 | 564 | 318340 | 317655 | 3^3*5*13*181 | (1, 27, 5) | False
569 | 570 | 325888 | 324825 | 3*5^2*61*71 | (1, 3, 25) | False
571 | 598 | 327988 | 342225 | 3^4*5^2*13^2 | (1, 81, 25) | False
577 | 578 | 330916 | 331923 | 3*110641 | (1, 3, 1) | False
587 | 588 | 346630 | 345600 | 2^9*3^3*5^2 | (512, 27, 25) | False
593 | 594 | 353374 | 352512 | 2^8*3^4*17 | (256, 81, 1) | False
599 | 600 | 360904 | 359853 | 3*13*9227 | (1, 3, 1) | False
601 | 602 | 363222 | 362212 | 2^2*83*1091 | (4, 1, 1) | False
607 | 608 | 368926 | 368688 | 2^4*3*7681 | (16, 3, 1) | True
613 | 614 | 376870 | 376320 | 2^9*3*5*7^2 | (512, 3, 5) | False
617 | 660 | 381336 | 407851 | 37*73*151 | (1, 1, 1) | False
619 | 620 | 384462 | 383812 | 2^2*11^2*13*61 | (4, 1, 1) | False
631 | 645 | 397069 | 405916 | 2^2*7^2*19*109 | (4, 1, 1) | False
641 | 642 | 413350 | 412116 | 2^2*3*61*563 | (4, 3, 1) | False

The NEW prospective selector is exactly good AND each whole2/3/5
primary order<=243 AND whole2 order>8. Thus S={607}. Older selectors
and classifications remain unchanged. Twelve rejected rows have
whole2<=8. In K165={0,2e1}+<w>,w=(0,360,360), every coordinate ofw
is divisible8,9,5. At a good prime with whole2<=8 its tuple vanishes
in G2/16G2 x G3/9G3 x G5/5G5 by Lagrange and divisibility, so each
input has the actual I+ or I- tuple by2D1=[I--I+].
The other THREE rejected rows are cap exclusions:587 withwhole2=512,
593 withwhole2=256 and613 withwhole2=512. No redundancy, whole-group
structure or point-image condition at those three is established here.
Whole2>8 predicts no pruning or exponent.

For p in S and ell=2,3,5 let Gp,ell=J(Fp)[ell^infinity],
cp,ell=N/|Gp,ell| and d=(16,9,5). Let Ap be the joint image of ALL
proper R in C_p(Fp), consisting of
(cp,ell*[R-red(I+)])_ell modulo d_ell*Gp,ell, with the SAME R
in every component. The exact full-group and joint-image results are:

p | proper points | whole orders | cofactors | actual dG orders | quotient orders | #Ap | retained inputs
607 | 608 | (16, 3, 1) | (23043, 122896, 368688) | (1, 1, 1) | (16, 3, 1) | 48 | 4

All 608 proper points, 266 addition-table entries and 4950
coefficient-map entries are covered. Whole groups and actual quotients,
original signed graphs, both infinities, branch and repeated support
are retained. Local Di-spanning, cyclicity, exponent from order and
cofactor idempotence are not assumed.

Define K166={k in K165: for EVERY p in S,
(sum_i ki*cp,ell*red(Di))_ell modulo d_ell*Gp,ell belongs to Ap}.
Intersection uses the SAME coefficient across all selected primes.
Then K166=K165 consists of EXACTLY these4 vectors modulo720,
in original-index order:
(0, 0, 0)
(0, 360, 360)
(2, 0, 0)
(2, 360, 360)
The607 condition retains all four inputs. The mod360 and mod120
projections each equal{(0,0,0),(2,0,0)}, of cardinality2.
All620 parent fibers remain with histogram{0:618,2:2}; all216 aggregates
remain with histogram{0:214,2:2}, counting720 vectors. Both tracked bases
(0,24,72),(2,96,48) have EMPTY fibers, without retained parent or original
candidate indices. Actual infinity coefficients0,(2,0,0) survive.

The PRIOR C165 packet keeps its INPUT domain8 and compact33 with OUTPUT4.
Its original4960-position620-byte bitmap supplies the ordered NEW four
inputs. The NEW common/local masks have domain4, one byte, full0f and
last real bit08; all FOUR high padding bits are zero. Compact0f is the
new common mask. Expanded indices retain the original4960 domain
8j+4z1+2z2+z3 and all620 bytes.

For the proper hyperelliptic involution iota, P+iota(P)~m and
2D1=[I--I+] give j(iota(P))=2D1-j(P), also at branch/infinity points.
Consequently each complete local condition on K165 and their intersection
is invariant under k->2e1-k. Since2w=0 modulo720, it exchanges the two
members within each of the pairs{0,2e1} and{w,2e1+w}. With actual infinity inputs retained, such an
intersection has size2 or4. This consequence is not used in place of the
four computed decisions and asserts no rational realization.

For EVERY P in C(Q) with j(P) in2J(Q), its unique NATURAL C149 ordered
coefficient k modulo720 belongs to K166, and its reductions belong to
the stated2- and2-element projection sets. This covers all heights,
denominators, signs and projective specializations; H=J(Q) is not assumed.

In particular, fix theta^2+theta+9=0 and E=Q(theta). For EVERY signed
x,y,z in Z and r in Q with xyz!=0,gcd(|x|,|y|,|z|)=1,x^5+y^3=z^7
and15r^7-35r^6+21r^5=x^5/z^7, put w=rz and
beta=(z^2+wz-3w^2)-w(z+w)*theta. For EVERY rational(u,v)!=(0,0)
with beta=(u+v*theta)^3, C146 gives uv!=0 and the ACTUAL point
P=(u/v,((z+w)^2+3w^2)/v^3) in C(Q) with j(P) in2J(Q).
Every such actual image satisfies this necessary condition under these
FULL hypotheses.

No rational realization/census, full integral basis, source1080 coverage,
local5 coordinates, Fermat/root exclusion or Beal conclusion is asserted.
The full universal result has working level E1 after complete finite
verification and independent semantic review.

### Proof

#### T185 — fixed new good-prime conditions on all natural coefficients

Full working-proof target E1. The exact numerical statement is
statement.txt; its finite assertions require the completed canonical
independent checker. This argument establishes the universal implication.
Exact source versions, pages and hypotheses are in source-applicability.md.
Accepted premise statements and file digests are in input-pins.json.

##### 1. Natural coordinates and complete input

Use C134's smooth projective original sextic, C142's signed ordered Di,
I±, m=I++I- and j(P)=[P-I+]. C136 makes H free on D1,D2,D3.
C149 gives the NATURAL inclusion-induced isomorphism
H/720H -> J(Q)/720J(Q), not an assumption that H=J(Q).
Thus every Q inJ(Q) has a unique ordered coefficient modulo720.
By C165 every rational P with j(P) in2J(Q) has this coefficient in
the accepted4-element set, whose certificate SHA256 is
f6f1577dd8ab678438a4d85a5231d50eb2062bce7ec82bc483688312f8c2d51b.

There are no new lifts. The original4960 domain consists of
k_j+360z over620 ordered parents, z in{0,1}³, with index
8j+4z1+2z2+z3. C165's620-byte lift_K_hex decodes exactly its4
K_vectors in increasing original index order. The PRIOR compact K_hex=33 still
uses8 real INPUT positions, whereas its OUTPUT count is4. The NEW
compact domain has4 real bits in ONE byte: full0f and lastreal08.
All FOUR upper padding bits must be zero. They are rejected separately.
Every620 original parent and216 older
base is retained; current projections2/2 do not replace them.

##### 2. Complete counts and good proper reduction

Fix B={547,557,563,569,571,577,587,593,599,601,607,613,617,619,631,641}.
Each p receives its own exact primality and derivative-gcd check. For an odd good p, the
original monic squarefree sextic is smooth in the affine chart.
The reciprocal chart t=1/X,s=Y/X³ has constant term1 at t=0 and
two smooth points s=±1, since2s is a unit. These charts form a
projective flat double cover of P¹ over Z_p with geometrically
integral smooth fibers. Six simple tame branch points give genus2.
The sections I± and relative Jacobian therefore meet the Stoll/Milne
good-model, base-change and pointed-reduction hypotheses. A nonconstant
gcd would mark only this displayed model ineligible; it is retained
without asserting an intrinsic bad-reduction classification.

For every good p, the producer enumerates all x and quadratic
characters over Fp and Fp². Independently, the checker enumerates
square multiplicities in both fields, using a certified nonsquare
quadratic extension. Both add the TWO original proper infinities.
Let n1,n2 be the resulting complete curve counts. The genus-two zeta
polynomial is P(T)=1-aT+bT²-paT³+p²T⁴, with
a=p+1-n1 and b=(n1²+n2)/2-(p+1)n1+p. Lombardo's cited zeta
identities give #J(Fp)=P(1)=(n1²+n2)/2-p. Thus the exact integer
N and its prime factorization certify every whole primary order.

The fixed selection is S={good p inB:each2/3/5 primary order<=243
and whole2 order>8}. Every ineligible row remains in the record. The cap
is on full group order, not exponent or generated-subgroup size.
The full selected set is computed without predicting group structure.
EmptyS is allowed and retains all4 inputs.
For the choice of selector note K165={0,2e1}+<w>,w=(0,360,360).
Coordinates ofw are divisible8 and vanish modulo9 and5. If whole2 order<=8,
Lagrange makes its2-component zero, and the other quotient components also
vanish. Every input then has one actual infinity tuple. This explains the
necessary-potential threshold; it predicts neither exponent nor elimination
when whole2>8. The new243 cap concerns implementation size only; both
separate primary routes explicitly support it. Previous selectors are unchanged.

##### 3. Actual signed divisors and whole primary groups

For each selected prime certify a center r with f(r) a nonzero
nonsquare. The binary projective change underlying
u=1/(X-r),v=Y/(X-r)³ gives fr=u⁶f(r+1/u), a smooth even-degree
model with inert infinity fiber m'. The original infinities become
A±=(0,±1). No rational point lies over X=r or over the new infinity,
so complete transformed affine enumeration covers every original
proper point, including the two original infinities.

The identity div(u)=A++A--m' identifies the old baseline with m'.
The signed graph transforms are Ui'=u²Ui(r+1/u)/Ui(r) and
Vi'=u³Vi(r+1/u) moduloUi'. Since Ui divides f-Vi², a zero Ui(r)
would contradict nonsquare f(r). All original denominators are units.
The transform preserves graph lengths and signs, including repeated
and branch support. The actual pointed class is
[R'-A+]=[R'+A--m']. A+ represents zero, A- involves repeated support.
Each row checks the signed identity2D1=[I--I+] and the D3 split at
(1/2,245/8),(3,65), preserving the corrected ordinate conventions.

C148's generic inert canonical representation and composition proof
applies after these hypotheses: Riemann–Roch with canonical divisor
m' gives a unique monic quadratic graph for every nonzero class,
and(1,0) for zero. Independent polynomial/divisor arithmetic covers
cancellation and jets. This is not an odd-degree-only Mumford theorem
or an unproved transfer of the rational C147 cover to finite fields.

For each ell=2,3,5 let g=ell^v_ell(N), c=N/g, G=J(Fp)[ell^infinity].
Multiplication byc kills all other primary parts and is invertible
onG; it maps ontoG but need not be idempotent. The certificate lists
distinct canonical classes inG, exact generation witnesses, orders,
annihilation and ALL addition-table entries. Closure and cardinalityg
then prove this is the WHOLE primary subgroup. A subgroup generated
by the displayed Di alone is insufficient; other sources are allowed.

For d=(16,9,5), form dG from EVERY element and all quotient cosets.
Check every coefficient-map entry against the group law and quotient.
No exponent is inferred from order. Trivial groups and nontrivial dG
are both retained. For EVERY proper point R, take the three classes
c_ell[R-red(I+)] modulo d_ellG_ell and collect their JOINT tuple Ap.
The SAME R supplies every component, so separate component images
and their Cartesian product cannot replace Ap.

##### 4. Exact common decisions and every inherited fiber

Each selected row records all4 local decisions. Its tuple for k
uses the residues modulo16,9,5 because the respective quotients are
killed by these integers. Intersect all selected masks on the SAME
k; only then form Knew and its modulo360/120 projections. All4
optimized decisions are compared against independent scalar reference.
Require the exact one-byte length and all four high padding bits zero;
bit08 is actual input3. The prior8-input packet remains distinct. Expand each retained bit to its original4960 position, with no new candidate or reordered input.

All620 parent records retain their binary lift indices, including
empty fibers. All216 aggregates retain nonempty parent indices and
ALL original candidate indices above each base; aggregate counts count
720 vectors, not parent fibers. The independent checker reconstructs
every fiber and both projections. Tracked120 bases(0,24,72),(2,96,48)
are reported without a prescribed answer. Known720 vectors0,(2,0,0)
must survive, as they are actual I± coefficients; other lifts need not.

The hyperelliptic fiber relation P+iota(P)~m holds also at branch
and infinity points. Therefore j(iota(P))=2D1-j(P), using the signed
identity2D1=[I--I+]. Each COMPLETE proper-point joint image is stable
under t ->2*tuple(D1)-t. Hence each exact local condition on K165 and
their intersection are invariant under k ->2e1-k. Since2w=0 modulo720,
the two pairs are{0,2e1} and{w,2e1+w}. With the actual infinity pair
retained, the new result has4 or2 elements, never3. This is a consistency
consequence, not a substitute for all four computed decisions, and
supplies neither realization nor a rational-point census.

##### 5. Universal necessity and the full actual-image application

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives its unique
natural k inK165 and Q inJ(Q) with j(P)-sum_i kiDi=720Q.
At every selected good prime, proper pointed reduction is defined
for P regardless of denominators or specialization to infinity/branch.
The source-backed Jacobian compatibility sends j(P) to
[red(P)-red(I+)]. Multiplying the equality byc gives error
720c*red(Q). Since c*red(Q) belongs toG and d divides720, this
error lies indG. Hence the coefficient tuple equals the tuple of
the SAME red(P) inAp. The SAME global k passes EVERY selected prime,
so it is inKnew, and its reductions lie in the recorded lower
projection sets.
No height, denominator, sign, integrality or affine restriction occurs.
This is necessity and supplies no local-global sufficiency.

For the C146 application take EVERY signed x,y,z inZ with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x^5+y³=z⁷; EVERY rational r with
15r⁷-35r⁶+21r⁵=x^5/z⁷; w=rz; theta²+theta+9=0;
beta=(z²+wz-3w²)-w(z+w)theta; and EVERY rational pair(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 supplies uv!=0 and the actual point
P=(u/v,((z+w)²+3w²)/v³) onC with j(P) in2J(Q). Therefore every
such image satisfies the new necessary condition. Merely satisfying
some necessary local conditions does not make a point an actual image.

The whole claim is E1: accepted premises, source-backed universal
argument, exact independent finite checks and full semantic review.
Finite independence alone does not give the whole universal claimE3.
C155/C156 are not premises. No full integral basis, rational
realization/census, source1080 coverage, Fermat/root exclusion or Beal
conclusion is asserted.

### Source applicability

#### math_verdict

**GO for source applicability, conditional on complete fresh finite
verification and final statement/proof review.** Independent reviewer
`/root/t175_review`, 2026-09-27 UTC. I read the T185 preflight and the
accepted C165 statement, proof/index and input. No target arithmetic
was run for this review.

The fixed primary editions already inspected have no prime641 cutoff
or implementation group-size bound:

- Davide Lombardo, *Abelian varieties*, Luxembourg Summer School author
  notes, 3–7 July2018, 72 pages: Chapter2, Theorem6.1 p48;
  Theorem6.2/Remark6.3/Example6.4 p49; Remark6.6 p50. For genus two,
  the reciprocal polynomial `P(T)=1-aT+bT²-paT³+p²T⁴`, with
  `a=p+1-n1`, `b=(n1²+n2)/2-(p+1)n1+p`, and `#Jac(Fp)=P(1)`
  give `N=(n1²+n2)/2-p` from COMPLETE proper counts.
- Michael Stoll, *Arithmetic of hyperelliptic curves*, author screen
  edition 8 July2020, 46 pages: Definitions2.1–2.2 pp5–6; the Abel
  morphism after Definition4.9 p21; Theorem4.12 pp22–23;
  Corollary4.14 p24; Lemma4.20 p28; Lemma6.3 pp39–40. These supply
  the proper model, actual pointed morphism, Riemann–Roch, divisor
  representatives, good reduction and even-degree differential.
- J.S. Milne, *Jacobian Varieties*, corrected author PDF 12 June2021,
  originally the1986 *Arithmetic Geometry* chapter: Theorem8.1 and
  discussion pp27–28, for the relative Jacobian, base change and
  abelian scheme of a smooth family with a section.

The actual PDFs are bound below. The T177 source memo records official
URLs, fixed editions and archived HTTP200 retrieval on 2026-09-20.
This reuses inspected sources; it makes no latest-literature assertion.

Each new prime needs fresh exact primality and original derivative-gcd
classification. At a good odd prime the squarefree monic sextic and
reciprocal infinity sections s=±1, with unit derivative2s, give a smooth
proper pointed genus-two model. Both infinities enter both Fp and Fp²
counts. A nonsquare extension parameter and fiber multiplicities1,2,0
for zero, nonzero square and nonsquare values are required. A singular
displayed row stays excluded without a claim about every possible
model. Exact N and factorization give WHOLE primary orders. Earlier
counts do not supply any new row.

The prospective selector is good AND each whole2/3/5 order<=243 AND
whole2>8. Accepted C165 gives K4={0,2e1}+<w>, w=(0,360,360),
with w of order2 modulo720 and every coordinate divisible8,9,5.
If whole2<=8, its order is1,2,4 or8, so Lagrange kills the w
contribution to the2 group. Its other contributions vanish modulo9G
and5G. All four input tuples therefore equal epsilon*e1's tuple,
epsilon in{0,2}. The positive C142 relation2D1=[I--I+] supplies
the SAME actual I+ or I- witness in all three components. This
proves redundancy of the whole2<=8 exclusion for this input; it does
not prove general irrelevance of cap exclusions or higher odd lifts.
Whole2>8 predicts no pruning; empty selection legitimately retains4.

The additional involution assertion has an elementary proper-divisor
proof. For affine P, `P+iota(P)~m` is the divisor of X-X(P), with
multiplicity2 at a branch point. For P=I± the equality of effective
divisors is immediate. Thus on the entire proper curve
`j(iota(P))=[I--I+]-j(P)=2D1-j(P)`; this remains valid after good
reduction. Multiplying by each actual cofactor and quotienting sends
the SAME point witness to its involution in all components. Since
d divides720, the coefficient map is defined modulo720. Hence each
exact local condition is invariant under k ->2e1-k. This exchanges
0 with2e1 and w with2e1+w, without a fixed input. Their intersection
is also invariant and contains both actual infinity coefficients.
Consequently its size is2 or4, never3. No rational realization of
w or2e1+w, subgroup spanning, or extra finite group structure is used.

For every selected prime, nonsquare recentering must be checked as a
proper isomorphism. Old infinities become A± and
`div(u)=A++A--m'`, so `[R'-A+]=[R'+A--m']`. Original graph
denominators2,3 are units; Ui(r) cannot vanish because Ui divides
f-Vi² and f(r) is nonsquare. Transformed graph algebras preserve
lengths and signs, including repeated and branch support. Keep the
positive C142 infinity relation and corrected D3 split. C148 proof
§§2–3 gives the generic inert even-degree Riemann–Roch representation
and composition proof. It does not use the Q-only C147 conclusion or
an odd-degree-only composition theorem. Zero is represented separately.

Canonical distinctness, annihilation, complete closure and the exact
fresh cardinalities must certify WHOLE primary groups. Cofactors N/g
map onto these groups but need not be idempotent. Actual dG and cosets,
d=(16,9,5), use EVERY element; there is no cyclicity, exponent or local
Di-spanning assumption. The separately pinned T182 cap243 paths may
be reused without frozen-global mutation or old128 target guards.
All joint tuples use one SAME proper point across components, and
intersection uses the SAME coefficient across all selected primes.

C136 gives the ordered free basis of H. C149 supplies the NATURAL
H/720H -> J(Q)/720J(Q) isomorphism; C165 supplies the four-element
input restriction for EVERY rational P with j(P) in2J(Q). For its
unique k, `j(P)-sum kiDi=720Q` with Q inJ(Q), not necessarily H.
Smooth proper pointed reduction sends j(P) to[red(P)-red(I+)].
After a primary cofactor the error lies in dG, since c*red(Q) is in
the whole group and d divides720. It need not vanish before taking
that quotient. The SAME red(P) gives all joint components. This
covers all heights, denominators, signs, branch and infinity cases,
without H=J(Q) or exponent720 for the finite Jacobian.

#### scope_verdict

**GO.** The exact batch is
`[547,557,563,569,571,577,587,593,599,601,607,613,617,619,631,641]`.
Keep the original ordered signed Di, M720, d=(16,9,5), all classified
rows and every prospectively selected prime. The seven direct accepted
premises are C134,C136,C142,C146,C148,C149,C165. Fresh counts belong
to this task, not an imported count premise. Historical selector labels
and frozen packages are unchanged.

C165's prior compact33 has INPUT domain8 and OUTPUT4. Decode its
original4960-position620-byte bitmap to obtain the ordered NEW input
`(0,0,0),(0,360,360),(2,0,0),(2,360,360)`. Never reinterpret prior33
as domain4 or change its recorded domain_size8. New compact masks
have domain4, full0f, last real08 and all FOUR high padding bits zero.
Preserve all620 original parents and216 aggregate fibers including
empties, tracked bases and both infinity coefficients. Intersection
precedes projection, and aggregate counts count720 vectors.

The actual-image application preserves EVERY signed integral x,y,z
with xyz!=0, gcd(|x|,|y|,|z|)=1 and `x^5+y^3=z^7`; EVERY rational
r with `15r^7-35r^6+21r^5=x^5/z^7`; w=rz, theta²+theta+9=0 and
`beta=(z²+wz-3w²)-w(z+w)*theta`; and EVERY rational pair
(u,v)!=(0,0) with `beta=(u+v*theta)^3`. Nonzero z makes the root
equation meaningful. C146 supplies uv!=0 before the actual point
`(u/v,((z+w)²+3w²)/v³)` is used, supplies membership in C(Q), and
puts its Abel class in2J(Q). Necessary local conditions alone do not
establish any of these actual-image conclusions.

C155/C156, earlier conditional61/181 arguments and E0 higher-lift
planning are not necessary premises. The divisor proof above establishes
the involution assertion within this task rather than borrowing an E0
conclusion. No full integral basis, rational realization/census,
source1080 coverage, Fermat/root exclusion or Beal conclusion follows.
Final full E1 review awaits the exact statement/proof and terminal
finite evidence; this source GO does not preapprove those results.

#### operational_notes

No preflight or source blocker. The eight bindings below identify the
exact primary editions, generic dependencies and accepted input. The
C165 index binds its exact statement, proof and reviewed arithmetic.
No future T185 canonical file is cited as existing evidence. Paths are
relative to the repository root.

| File | SHA256 |
|---|---|
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf` | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f` |
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/source-applicability.md` | `c9b315005fc583aff4aed5452499289547677b4576ca37fa7d03b0aa80385431` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t184-first-sextic-primes439-541-sieve-v1/verification.md` | `0ed5f219ba7d7158abe00b7bfb5915ef9b4b624e58e6986b88780e64d08b939f` |
| `artifacts/m2/t184-first-sextic-primes439-541-sieve-v1/runs/canonical-v1/certificate.json` | `f6f1577dd8ab678438a4d85a5231d50eb2062bce7ec82bc483688312f8c2d51b` |

<a id="s186"></a>

## 186. First sextic prime593 sieve

Statements and finite conclusions

**C167.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q its smooth
projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- the rational
infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let
Di=[graph(Ui,Vi)-m] for the ordered signed pairs
(U1,V1)=(X^2-X-8/3,-70X/3+35/3),
(U2,V2)=(X^2-X-26,-245),
(U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3.
Let K166 be the exact accepted FOUR-element coefficient set modulo720,
bound by C166 certificate SHA256
e4bdfd623a54f23c0d7d997a605ee5a26f601f8d2daadff949373621eee3addd,
with all original620 mod360 parents and216 mod120 bases retained.

Fix p=593. The accepted C166 proper counts n1=594,n2=353374,
good displayed reduction and exact Jacobian order
N=352512=2^8*3^4*17 are premises, bound by count packet SHA256
f1536c69e2ebf30b2e3f4bbced563f8e6e85a51ae350daf8ffc295cbd7a990a7.
The historical selected=false under T185's whole-primary cap243 is
preserved; this new task explicitly fixes the singleton{593}, with a
NEW prospective whole-primary cap256.

For ell=2,3,5 let Gell=J(F593)[ell^infinity], cell=N/|Gell|,
and d=(16,9,5). These WHOLE primary groups have orders(256,81,1),
cofactors(1377,4352,352512), actual dG orders(4,1,1),
quotient orders(64,81,1), and exact exponents(64,9,1).
For Ei=cell*red(Di), their exact ordered element orders are
(64,16,8) in G2, (9,9,3) in G3 and (1,1,1) in G5.
Let A593 be the joint image of ALL594 proper R in C_593(F593),
consisting of (cell*[R-red(I+)] mod dell*Gell)_ell, using the
SAME R in all components. Its cardinality is EXACTLY560, in a
quotient product of order5184. The full groups, actual quotients,
all72098 addition entries and4950 coefficient-map entries are
certified; neither local Di-spanning nor cofactor idempotence is
assumed. Both original infinities and all branch and repeated
support cases are retained.

Define K167={k in K166:(sum_i ki*cell*red(Di) mod dell*Gell)_ell
belongs to A593}. Then K167=K166, consisting of EXACTLY these
FOUR vectors modulo720, in original-index order:
(0,0,0), (0,360,360), (2,0,0), (2,360,360).
Thus the593 condition retains all four input coefficients. This
is a statement on the accepted input. Its mod360 and mod120
projections both equal EXACTLY{(0,0,0),(2,0,0)}.
All620 parent fibers remain, with histogram{0:618,2:2}. All216
aggregate fibers remain, with histogram{0:214,2:2}, counting720
vectors. Both tracked bases(0,24,72),(2,96,48) have EMPTY fibers,
with no retained parent or original candidate indices. Both actual
infinity coefficients(0,0,0),(2,0,0) survive. The four local/common
decisions use exactly ONE byte, compact0f, last real bit08 and
FOUR zero high padding bits. The prior C166 packet also has
input domain4, output4 and compact0f. Expanded indices remain
in the original4960 domain8j+4z1+2z2+z3, occupying620 bytes.

For EVERY P in C(Q) with j(P) in 2J(Q), its unique NATURAL C149
ordered coefficient k modulo720 belongs to K167, and its reductions
belong to the stated two-element projection sets. This covers
all heights, denominators, signs and projective specializations;
H=J(Q) is not assumed. The inherited proper involution relation
j(iota(P))=2D1-j(P) exchanges the members WITHIN each of the
two pairs{0,2e1} and{w,2e1+w}, w=(0,360,360).

In particular, fix theta^2+theta+9=0 and E=Q(theta). For EVERY
signed x,y,z in Z and r in Q with xyz!=0,gcd(|x|,|y|,|z|)=1,
x^5+y^3=z^7 and15r^7-35r^6+21r^5=x^5/z^7, put w=rz and
beta=(z^2+wz-3w^2)-w(z+w)*theta. For EVERY rational(u,v)!=(0,0)
with beta=(u+v*theta)^3, C146 gives uv!=0 and the ACTUAL point
P=(u/v,((z+w)^2+3w^2)/v^3) in C(Q) with j(P) in 2J(Q).
Every such actual image satisfies the stated necessary condition
under these FULL hypotheses.

No rational realization/census, full integral basis, source1080
coverage, local5 coordinates, Fermat/root exclusion or Beal conclusion
is asserted. No group condition at587/613, general irrelevance of
cap-excluded primes or higher-lift result is asserted. The full
universal result has working level E1.

### Proof

#### T186 — the explicit593 good-prime condition on all natural coefficients

Full working-proof target E1. The exact numerical statement is
statement.txt; its finite assertions require the completed canonical
independent checker. This argument establishes the universal implication.
Exact source versions, pages and hypotheses are in source-applicability.md.
Accepted premise statements and file digests are in input-pins.json.

##### 1. Natural coordinates and complete input

Use C134's smooth projective original sextic, C142's signed ordered Di,
I±, m=I++I- and j(P)=[P-I+]. C136 makes H free on D1,D2,D3.
C149 gives the NATURAL inclusion-induced isomorphism
H/720H -> J(Q)/720J(Q), not an assumption that H=J(Q).
Thus every Q inJ(Q) has a unique ordered coefficient modulo720.
By C166 every rational P with j(P) in2J(Q) has this coefficient in
the accepted4-element set, whose certificate SHA256 is
e4bdfd623a54f23c0d7d997a605ee5a26f601f8d2daadff949373621eee3addd.

There are no new lifts. The original4960 domain consists of
k_j+360z over620 ordered parents, z in{0,1}³, with index
8j+4z1+2z2+z3. C166's620-byte lift_K_hex decodes exactly its4
K_vectors in increasing original index order. Its compact K_hex0f uses4 real
input positions and FOUR zero high padding bits. New masks likewise have
exactly ONE byte, full0f and finalREALbit08 for candidate3; all four high
bits must be zero and are independently rejected when set.
Every620 original parent and216 older
base is retained; current projections2/2 do not replace them.

##### 2. Accepted counts and good proper reduction

Fix the SINGLE prime593 explicitly. C166 supplies exact primality,
derivative gcd1, n1=594,n2=353374 and N=352512=2^8*3^4*17.
Its count packet SHA256 is
f1536c69e2ebf30b2e3f4bbced563f8e6e85a51ae350daf8ffc295cbd7a990a7.
Both proper infinity points enter both counts. The accepted zeta
identity N=(n1²+n2)/2-p gives this order and whole2/3/5-primary
orders256,81,1. These are accepted count premises, not a new survey.

The prior selected=false label refers to T185's whole-primary cap243
and remains unchanged. This task's explicit domain is{593}; its NEW prospective
whole-group bound256 records the actual known maximum. Both native and independent task-local primary routines explicitly permit256;
no frozen globals or prior sources change. No prior
selector is reinterpreted, and no139 all-even result is transferred.

At this odd good prime, the monic squarefree sextic is smooth in
the affine chart. The reciprocal chart t=1/X,s=Y/X³ has constant
term1 at t=0 and two smooth sections s=±1, since2s is a unit.
These charts form a projective flat double cover of P¹ over Z_593
with geometrically integral smooth fibers. Six simple tame branch
points give genus2. The sections and relative Jacobian meet the
Stoll/Milne good-model, base-change and pointed-reduction hypotheses.
The independent geometry checker verifies the original gcd and every
proper F593 point, including both infinity sections, against n1.

##### 3. Actual signed divisors and whole primary groups

For each selected prime certify a center r with f(r) a nonzero
nonsquare. The binary projective change underlying
u=1/(X-r),v=Y/(X-r)³ gives fr=u⁶f(r+1/u), a smooth even-degree
model with inert infinity fiber m'. The original infinities become
A±=(0,±1). No rational point lies over X=r or over the new infinity,
so complete transformed affine enumeration covers every original
proper point, including the two original infinities.

The identity div(u)=A++A--m' identifies the old baseline with m'.
The signed graph transforms are Ui'=u²Ui(r+1/u)/Ui(r) and
Vi'=u³Vi(r+1/u) moduloUi'. Since Ui divides f-Vi², a zero Ui(r)
would contradict nonsquare f(r). All original denominators are units.
The transform preserves graph lengths and signs, including repeated
and branch support. The actual pointed class is
[R'-A+]=[R'+A--m']. A+ represents zero, A- involves repeated support.
Each row checks the signed identity2D1=[I--I+] and the D3 split at
(1/2,245/8),(3,65), preserving the corrected ordinate conventions.

C148's generic inert canonical representation and composition proof
applies after these hypotheses: Riemann–Roch with canonical divisor
m' gives a unique monic quadratic graph for every nonzero class,
and(1,0) for zero. Independent polynomial/divisor arithmetic covers
cancellation and jets. This is not an odd-degree-only Mumford theorem
or an unproved transfer of the rational C147 cover to finite fields.

For each ell=2,3,5 let g=ell^v_ell(N), c=N/g, G=J(Fp)[ell^infinity].
Multiplication byc kills all other primary parts and is invertible
onG; it maps ontoG but need not be idempotent. The certificate lists
distinct canonical classes inG, exact generation witnesses, orders,
annihilation and ALL addition-table entries. Closure and cardinalityg
then prove this is the WHOLE primary subgroup. A subgroup generated
by the displayed Di alone is insufficient; other sources are allowed.

For d=(16,9,5), form dG from EVERY element and all quotient cosets.
Check every coefficient-map entry against the group law and quotient.
No exponent is inferred from order. Trivial groups and nontrivial dG
are both retained. For EVERY proper point R, take the three classes
c_ell[R-red(I+)] modulo d_ellG_ell and collect their JOINT tuple Ap.
The SAME R supplies every component, so separate component images
and their Cartesian product cannot replace Ap.

##### 4. Exact common decisions and every inherited fiber

Each selected row records all4 local decisions. Its tuple for k
uses the residues modulo16,9,5 because the respective quotients are
killed by these integers. Intersect all selected masks on the SAME
k; only then form Knew and its modulo360/120 projections. All4
optimized decisions are compared against independent scalar reference.
Require the exact one-byte length and FOUR high padding bits zero.
Bit08 is the actual fourth decision. Expand each retained bit to its original4960 position, with no new candidate or reordered input.

All620 parent records retain their binary lift indices, including
empty fibers. All216 aggregates retain nonempty parent indices and
ALL original candidate indices above each base; aggregate counts count
720 vectors, not parent fibers. The independent checker reconstructs
every fiber and both projections. Tracked120 bases(0,24,72),(2,96,48)
are reported without a prescribed answer. Known720 vectors0,(2,0,0)
must survive, as they are actual I± coefficients; other lifts need not.

C166 gives the proper involution relation j(iota(P))=2D1-j(P).
Every complete local joint image preserves k->2e1-k on the four inputs.
For w=(0,360,360), the map exchanges the members within{0,2e1} and
within{w,2e1+w}. Actual infinity inputs survive, so the exact output
has2or4 elements. This consequence does not replace any finite decision
or show that an additional coefficient is realized by a rational point.

##### 5. Universal necessity and the full actual-image application

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives its unique
natural k inK166 and Q inJ(Q) with j(P)-sum_i kiDi=720Q.
At every selected good prime, proper pointed reduction is defined
for P regardless of denominators or specialization to infinity/branch.
The source-backed Jacobian compatibility sends j(P) to
[red(P)-red(I+)]. Multiplying the equality byc gives error
720c*red(Q). Since c*red(Q) belongs toG and d divides720, this
error lies indG. Hence the coefficient tuple equals the tuple of
the SAME red(P) inAp. The SAME global k passes EVERY selected prime,
so it is inKnew, and its reductions lie in the recorded lower
projection sets.
No height, denominator, sign, integrality or affine restriction occurs.
This is necessity and supplies no local-global sufficiency.

For the C146 application take EVERY signed x,y,z inZ with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x^5+y³=z⁷; EVERY rational r with
15r⁷-35r⁶+21r⁵=x^5/z⁷; w=rz; theta²+theta+9=0;
beta=(z²+wz-3w²)-w(z+w)theta; and EVERY rational pair(u,v)!=(0,0)
with beta=(u+vtheta)³. C146 supplies uv!=0 and the actual point
P=(u/v,((z+w)²+3w²)/v³) onC with j(P) in2J(Q). Therefore every
such image satisfies the new necessary condition. Merely satisfying
some necessary local conditions does not make a point an actual image.

The whole claim is E1: accepted premises, source-backed universal
argument, exact independent finite checks and full semantic review.
Finite independence alone does not give the whole universal claimE3.
C155/C156 are not premises. No full integral basis, rational
realization/census, source1080 coverage, Fermat/root exclusion or Beal
conclusion is asserted.

### Source applicability

#### math_verdict

**GO for source applicability, conditional on complete new finite
verification and final statement/proof review.** Independent reviewer
`/root/t175_review`, 2026-09-27 UTC. I read the T186 preflight and
accepted C166 statement/index, count and coefficient input. No target
count, group or sieve computation was run by this review.

The task explicitly fixes ONLY593. C166 supplies its good displayed
reduction and complete proper counts `n1=594,n2=353374`, with
`N=352512=2^8*3^4*17` and whole primary orders256,81,1. The archived
row's `selected=false` is correct for T185's cap243 and remains unchanged.
The new explicit task does not reinterpret that selector or conduct a
fresh count survey. C166 also supplies the complete ordered four-class
input modulo720.

The fixed primary editions already inspected apply without a prime-range
cutoff or an arithmetic implementation cap:

- Davide Lombardo, *Abelian varieties*, Luxembourg Summer School author
  notes, 3–7 July2018, 72 pages: Chapter2, Theorem6.1 p48;
  Theorem6.2/Remark6.3/Example6.4 p49; Remark6.6 p50. The genus-two
  reciprocal zeta polynomial and `#Jac(Fp)=P(1)` give
  `N=(n1²+n2)/2-p` from COMPLETE proper counts. This explains the
  inherited cardinality premise; both infinities occur over Fp and Fp².
- Michael Stoll, *Arithmetic of hyperelliptic curves*, author screen
  edition 8 July2020, 46 pages: Definitions2.1–2.2 pp5–6; the Abel
  morphism after Definition4.9 p21; Theorem4.12 pp22–23;
  Corollary4.14 p24; Lemma4.20 p28; Lemma6.3 pp39–40. These provide
  the proper model, actual pointed morphism, Riemann–Roch, rational
  divisor representatives, good reduction and even-degree differential.
- J.S. Milne, *Jacobian Varieties*, corrected author PDF 12 June2021,
  originally the1986 *Arithmetic Geometry* chapter: Theorem8.1 and
  discussion pp27–28, for the relative Jacobian, base change and
  abelian scheme of a smooth family with a section.

The actual PDF bytes are bound below. The T177 source memo records
official URLs, fixed editions and archived HTTP200 retrieval on
2026-09-20. This reuses inspected sources, without a new download or
claim about current literature status.

At593, odd characteristic and the accepted derivative gcd1 make the
monic sextic smooth on its affine chart. The reciprocal infinity sections
s=±1 have unit derivative2s. The resulting smooth proper pointed
genus-two family satisfies the source hypotheses. The actual relative
Abel morphism is compatible with reduction of every rational point,
including arbitrary denominators and branch or infinity specialization.
An integral affine presentation is not required.

The new finite certificate must verify a nonsquare center and the full
proper recentering isomorphism. Original infinities become A± and
`div(u)=A++A--m'`, hence `[R'-A+]=[R'+A--m']`. All denominators2,3
are units at593. A zero Ui(r) would contradict nonsquare f(r), since
Ui divides f-Vi². The graph transforms preserve lengths and signs,
including repeated and branch support. Keep the positive C142 identity
`2D1=[I--I+]` and the corrected D3 split at(1/2,245/8),(3,65).
C148 proof §§2–3 is the generic inert even-degree Riemann–Roch
representation/composition argument, with zero separate from nonzero
quadratic graphs. Neither a Q-only C147 transfer nor an odd-degree-only
composition theorem supplies this step.

Whole-group completeness requires canonical distinctness, annihilation,
full closure and cardinalities256,81,1 from the accepted count.
Di-spanning is not assumed. Cofactors N/g map onto the primary groups,
but need not be idempotent. Actual dG and cosets for d=(16,9,5) must
use EVERY element. Whole order256 does not determine16G: abstract C256
has image size16 whereas C16×C16 has image size1. These are generic
controls, not Jacobian predictions. The81-primary part also requires
its actual9G; its full order cannot justify discarding that component.
The new cap256 must reach both separately authored primary arithmetic,
parameter, key and cache paths. Old128/243 guards cannot be bypassed
by reporting a smaller generated subgroup or mutating frozen globals.

All594 proper points must supply joint tuples from the SAME point in
the three components, including the trivial component. All four ordered
coefficients require exact decisions, with projection only afterwards.
C166's proper involution argument is applicable: `P+iota(P)~m`
at affine, branch and infinity points gives `j(iota(P))=2D1-j(P)`.
Its action k ->2e1-k exchanges members within {0,2e1} and within
{w,2e1+w}, w=(0,360,360). A complete condition containing both
actual infinity inputs therefore retains2 or4, without replacing any
computed decision or implying rational realization of the other pair.

C136 gives H free on the ordered Di. C149 supplies the NATURAL
inclusion-induced isomorphism H/720H -> J(Q)/720J(Q); C166 supplies
the four-class restriction for EVERY rational P with j(P) in2J(Q).
For its unique coefficient k, `j(P)-sum kiDi=720Q` with Q inJ(Q),
not necessarily H. Proper pointed reduction followed by a primary
cofactor gives error720c*red(Q) in actual dG, since c*red(Q) lies
in the WHOLE group and d divides720. This error need not be zero
before quotienting, even with these larger primary groups. The SAME
red(P) supplies every joint component. The argument covers all heights,
denominators, signs and projective specializations without H=J(Q),
local Di-spanning, cyclicity, branch-torsion rank or exponent720.

#### scope_verdict

**GO.** Fix only593, M720, d=(16,9,5), original signed ordered Di
and the accepted C166 four inputs. Accepted counts are a premise;
the whole groups and point images are new. No group assertion at587
or613, general cap-exclusion irrelevance, higher-lift enumeration or
future prime survey is included. An unchanged four-class result is valid.

Decode C166's original4960-position620-byte bitmap into exactly
`(0,0,0),(0,360,360),(2,0,0),(2,360,360)` in original-index order.
The prior packet ALREADY has domain4, OUTPUT4 and compact0f; the
loader must not retain an old domain8 guard. Both old and new compact
masks have one byte, four real bits, last real08 and FOUR zero high
padding bits. Preserve every620 parent and216 aggregate fiber, empties,
tracked bases and actual infinity coefficients0,(2,0,0). Aggregate
counts count720 vectors, and projection follows the exact decisions.

The actual-image application keeps EVERY signed integral x,y,z with
xyz!=0, gcd(|x|,|y|,|z|)=1 and `x^5+y^3=z^7`; EVERY rational r
with `15r^7-35r^6+21r^5=x^5/z^7`; w=rz, theta²+theta+9=0 and
`beta=(z²+wz-3w²)-w(z+w)*theta`; and EVERY rational pair
(u,v)!=(0,0) with `beta=(u+v*theta)^3`. Nonzero z permits the root
equation's division. C146 supplies uv!=0 before the actual point
`(u/v,((z+w)²+3w²)/v³)` is used, and supplies membership in C(Q)
with Abel class in2J(Q). Necessary local conditions alone do not
establish actual-image membership.

Direct premises are C134,C136,C142,C146,C148,C149,C166, the last
supplying both count and input. C155/C156 and E0 branch-rank or
higher-lift predictions are not premises. No full integral basis,
rational realization/census, source1080 coverage, Fermat/root exclusion
or Beal conclusion follows. This source GO is not the final mathematical
verdict; that requires the final exact statement, proof and full finite
evidence, including both cap256 adaptations.

#### operational_notes

No source or preflight blocker. Cap256 requires new bounded local
adapters in both independent paths without changing frozen sources or
globals. The final review must inspect those routes and the complete
canonical evidence. No future T186 canonical file is cited as existing
evidence. Nine repository-relative bindings identify the fixed sources,
generic proof dependencies and accepted count/input:

| File | SHA256 |
|---|---|
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/lombardo-abelian-varieties-author-notes.pdf` | `c32908ef338410775efe86c09bc8b757e388707607635186bf75d813cf74879f` |
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/source-applicability.md` | `c9b315005fc583aff4aed5452499289547677b4576ca37fa7d03b0aa80385431` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t185-first-sextic-primes547-641-sieve-v1/verification.md` | `5a815bd6446242bf8db6097f95e74365901a77fc870d1e13e90f22dc6a3276b3` |
| `artifacts/m2/t185-first-sextic-primes547-641-sieve-v1/runs/canonical-v1/counts.json` | `f1536c69e2ebf30b2e3f4bbced563f8e6e85a51ae350daf8ffc295cbd7a990a7` |
| `artifacts/m2/t185-first-sextic-primes547-641-sieve-v1/runs/canonical-v1/certificate.json` | `e4bdfd623a54f23c0d7d997a605ee5a26f601f8d2daadff949373621eee3addd` |

<a id="s187"></a>

## 187. First sextic mod1440 lifts

Statements and finite conclusions

**C168.** Let f=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057, C/Q its smooth
projective genus-two curve Y^2=f(X), J=Jac(C), I+ and I- the rational
infinities with Y/X^3=+1 and -1, m=I++I-, and j(P)=[P-I+]. Let
Di=[graph(Ui,Vi)-m] for the ordered signed pairs
(U1,V1)=(X^2-X-8/3,-70X/3+35/3),
(U2,V2)=(X^2-X-26,-245),
(U3,V3)=(X^2-7X/2+3/2,55X/4+95/4), and H=ZD1+ZD2+ZD3.
Let the accepted C167 ordered720 parents be
k0=(0,0,0),k1=(0,360,360),k2=(2,0,0),k3=(2,360,360), bound by
certificate SHA256
6d5bf599b12953ee0031ab0e32f5065af418335c87cdfea86b076da79a20abc0.
Define L={kj+720z modulo1440:j=0..3,z in{0,1}^3}. It has EXACTLY32
distinct canonical triples, with index8j+4z1+2z2+z3.

Fix R={43,277,593}. At each p let Gp,ell be the WHOLE ell-primary
subgroup of J(Fp), cp,ell=#J(Fp)/|Gp,ell| and d=(32,9,5).
Use the original pointed reductions and ordered signed Di. The whole
groups, their laws and every proper pointed class are accepted premises
from C153/T172 at43, C161/T180 at277 and C167/T186 at593. These
premises are SHARED inputs to new independent quotient/map computations;
no fresh count or divisor arithmetic is claimed here.

Let Ap be the joint image of ALL proper T in C_p(Fp), with tuple
(cp,ell*[T-red_p(I+)] mod dell*Gp,ell)_ell from the SAME T.
For each p let Lp={k inL:(sum_i ki*cp,ell*red_p(Di) mod
dell*Gp,ell)_ell belongs to Ap}. The complete numerical rows
(p,#C(Fp),#J(Fp);whole orders;cofactors;actual dG orders;
quotient orders;|Ap|;|Lp|;four-byte local mask) are
(43,44,1920;(128,3,5);(15,640,384);(1,1,1);
 (128,3,5);44;16;0ff00ff0),
(277,278,77184;(128,9,1);(603,8576,77184);(2,1,1);
 (64,9,1);201;16;99669966),
(593,594,352512;(256,81,1);(1377,4352,352512);(2,1,1);
 (128,81,1);576;16;0f0f0f0f).
All916 proper-point positions and all100866 coefficient-map entries
are covered. The accepted whole tables contain104982 entries; group
associativity and the geometric meaning of their classes remain accepted
premises. Actual dG uses every group element. No Di-spanning,
cofactor idempotence or exponent-from-cardinality is assumed.

For k=kj+720z, put epsilon=j modulo2. On the ENTIRE32-element domain,
k belongs to L43 iff z1=epsilon, to L277 iff z2+z3=epsilon modulo2,
and to L593 iff z1=0. Consequently K168=intersection_{p inR}Lp is
EXACTLY {(0,0,0),(0,720,720),(2,0,0),(2,720,720)} modulo1440,
at indices0,3,16,19 with four-byte mask09000900. The SAME higher
coefficient is required at every prime before projection.

The720 projection is EXACTLY{(0,0,0),(2,0,0)}. The accepted720
parents(0,360,360),(2,360,360) have NO common1440 lift and are
excluded. The360 and120 projections both equal{(0,0,0),(2,0,0)}.
All four720-parent fibers remain, with counts[2,0,2,0] and lift
indices[0,3],[],[0,3],[]. All620 older360-parent fibers remain with
histogram{0:618,2:2}; all216 older120 aggregate fibers remain with
histogram{0:214,2:2}. Each fiber count now counts1440 vectors.
Both tracked120 bases(0,24,72),(2,96,48) have EMPTY fibers.
Both actual infinity coefficients0,(2,0,0) survive.

New bitmap positions0..31 are distinct from the legacy4960 domain.
The four input720 parents have legacy positions0,3,128,131; the output
occupied720-parent mask is05, and its620-byte legacy bitmap marks only
positions0,128. The four-byte1440 bitmap has real final bit31 and
NO padding; the separate one-byte parent bitmap has four padding bits.
All inherited360 bases retain their original nonlexicographic lift order.

For EVERY P in C(Q) with j(P) in2J(Q), its unique NATURAL C149
ordered coefficient modulo1440 belongs to K168. In particular its
natural720 coefficient belongs to{(0,0,0),(2,0,0)}, equivalently
j(P) belongs to720J(Q) union (2D1+720J(Q)). Its lower360 and120
coefficients belong to the stated two-element projections. This covers
all heights, denominators, signs and projective specializations;
H=J(Q) is not assumed.

In particular, fix theta^2+theta+9=0 and E=Q(theta). For EVERY
signed x,y,z in Z and r in Q with xyz!=0,gcd(|x|,|y|,|z|)=1,
x^5+y^3=z^7 and15r^7-35r^6+21r^5=x^5/z^7, put w=rz and
beta=(z^2+wz-3w^2)-w(z+w)*theta. For EVERY rational(u,v)!=(0,0)
with beta=(u+v*theta)^3, C146 gives uv!=0 and the ACTUAL point
P=(u/v,((z+w)^2+3w^2)/v^3) in C(Q) with j(P) in2J(Q).
Every such actual image satisfies the stated necessary conditions
under these FULL hypotheses.

The prime scope is exactly43,277,593. No new condition at other primes,
higher-modulus result, rational realization/census, full integral basis,
source1080 coverage, Fermat/root exclusion or Beal conclusion is asserted.
The full universal result has working level E1.

### Proof

#### T187 — natural1440 lifts with complete joint conditions

Working target E1. statement.txt records the final numerical set after
complete finite verification. Source editions and applicability are in
source-applicability.md; direct accepted statements and bytes are in
input-pins.json. This proof does not use the E0 missing-kernel forecast.

##### 1. Naturality supplies the exact finite domain

Use the original smooth proper first sextic, its rational I±, the ordered
signed Di and j(P)=[P−I+] from C134/C142. C136 says that H is free on
these Di. C149 says the maps induced by inclusion

    H/MH -> J(Q)/MJ(Q)

are isomorphisms for every M=2^a3^b5^c. In particular this holds at both
720 and1440. Because these are the actual inclusion-induced maps, their
diagram with the natural quotient maps1440→720 commutes. It is not an
unrelated abstract isomorphism and does not assume H=J(Q).

For ANY P in C(Q) with j(P) in2J(Q), its unique natural1440 coefficient
k reduces to its unique natural720 coefficient. C167 restricts that
reduction to exactly the four allowed parents0,w,2e1,2e1+w, where
w=(0,360,360). Thus k is one of the32 distinct canonical triples

    parent_j +720z, j=0..3, z in{0,1}³.

Distinctness follows first by reduction modulo720 to distinguish parents,
then by division of coordinate differences by720 to distinguish z.
The new index is8j+4z1+2z2+z3, giving32 positions in four bytes.
Its last bit31 is real; there is no padding in this new mask.

The old620-parent lift domain of4960 positions is a DIFFERENT domain.
Decoding the accepted C167 expanded bitmap gives parent indices
0,3,128,131 in that old domain, corresponding to old360-parent indices
0,0,16,16. These legacy positions identify provenance of a720 parent;
they do not index the new1440 lift. All four720 parents and all620/216
older fibers are retained, including empty fibers.

##### 2. Accepted whole groups and pointed classes

The fixed set of primes is{43,277,593}. C153/T172 at43, C161/T180
at277 and C167/T186 at593 provide accepted good reduction, full
Jacobian orders, complete whole2/3/5-primary groups, exact group tables,
cofactor-projected ordered signed Di and every cofactor-projected
pointed class in the complete proper-point order. Their exact packets,
independent checks, proofs and reviews are bound as premises.

The accepted proper point counts are44,278,594. Whole primary sizes
are(128,3,5),(128,9,1),(256,81,1). The source tables have104982
entries. Those entries are shared accepted mathematical data; the new
implementations do not claim to reconstruct the curves or divisor laws.
The imported objects are the original signed classes and actual pointed
Abel classes, not merely isomorphic abstract groups without specified maps.

The source proofs cover smooth proper models, the pointed Abel morphism,
good reduction/base change, inert recentering and canonical even-degree
divisor arithmetic. Their hypotheses include original infinities, branch
and repeated support, unit denominators and signed graph transforms.
No new model, base point or divisor convention is introduced here.

At p and ell write G=J(Fp)[ell^infinity], g=|G|, c=N/g.
Multiplication by c maps J(Fp) onto this WHOLE group: it kills the
other primary parts and is a unit on G. It need not be idempotent.
The old table identifies every element of G, not only a subgroup
generated by the displayed Di. Identity is determined by its two-sided
table law. The respective2-group identity indices are2,4,0, so an
assumption that every identity has index0 would be incorrect.

##### 3. New quotients and exact finite intersection

For d=(32,9,5), form dG by multiplying EVERY accepted element by d.
This is a subgroup as the image of an endomorphism of an abelian group.
Its complete cosets partition G; their labels can be permuted without
changing the quotient or any membership decision. The producer uses
binary scalar multiplication and cached multiples. The independent
checker uses its own cyclic repeated-addition and coset-equivalence
logic on the accepted tables, without importing producer arithmetic.

Let Ei=c*red(Di). Each coefficient map sends(a,b,c) in{0,..,d−1}³
to the coset of aE1+bE2+cE3. The quotient is killed by d, so the
map of an arbitrary coefficient triple depends only on these residues.
All d³ entries are checked, totalling100866 across the nine components.
The9/5 components remain present even where a whole group is trivial.

For EVERY one of the916 accepted proper points, use its three source
pointed-class indices in the same proper-point position. Apply the new
coset maps and collect the joint image Ap. All components in each tuple
come from the SAME point. Replacing this set by a product of component
images would generally change the condition and is not allowed.

For each of the32 candidate1440 triples, compute its three coefficient
images and test the whole tuple in Ap at EVERY fixed prime. Retain the
same candidate only if all three tests pass. This intersection precedes
all projection and fiber aggregation. Independent scalar decisions and
full coefficient-map decisions must agree, including the last real bit.
The final exact result is a finite set and does not predict realization
of any coefficient by a rational point.

Construct every four720-parent fiber, every620 older360-parent fiber
and every216 older120 aggregate from the retained NEW candidate indices.
Each count counts1440 vectors; projection cardinalities count distinct
lower triples. Legacy expanded bits encode ONLY occupied720 parents.
Tracked120 bases(0,24,72),(2,96,48) retain explicit empty records if
empty. Actual infinity coefficients0,2e1 must survive; their meanings
come from j(I+)=0 and C142's2D1=[I−−I+].

##### 4. Universal necessary condition

Take ANY P inC(Q) with j(P) in2J(Q). Section1 gives one of the32
coefficients k and Q inJ(Q), not necessarily inH, such that

    j(P) − sum_i kiDi =1440Q.

At each of the three good primes, proper pointed reduction is defined
for every rational P, regardless of its affine denominators or branch
or infinity specialization, and sends j(P) to[red(P)−red(I+)].
Reduce this equality and multiply by c. Its error is1440c*red(Q).
Since c*red(Q) lies in the WHOLE G and d divides1440, the error lies
in actual dG. It need not vanish in G before quotienting.

Consequently the coefficient tuple of k is the tuple supplied by the
SAME red(P) in Ap. The SAME global k passes every fixed prime, hence
belongs to the computed intersection. Its reductions belong to the
recorded720/360/120 projections. This is a source-backed universal
implication, not extrapolation from a finite search over rational points.
There is no height, denominator, sign, positivity or affine restriction.

##### 5. Every actual C146 image and evidence scope

For EVERY signed x,y,z inZ with xyz!=0, gcd(|x|,|y|,|z|)=1 and
x^5+y^3=z^7, EVERY rational r satisfying
15r^7−35r^6+21r^5=x^5/z^7, put w=rz and fix theta²+theta+9=0.
Let beta=(z²+wz−3w²)−w(z+w)theta. For EVERY rational(u,v)!=(0,0)
with beta=(u+vtheta)^3, C146 gives uv!=0 and the ACTUAL point

    P=(u/v,((z+w)²+3w²)/v³) in C(Q), j(P) in2J(Q).

Thus every such actual image satisfies the new necessary1440 condition.
The full antecedents are essential; satisfying necessary local conditions
alone is not a proof that a point is an actual image.

The claimed prime scope is exactly43,277,593. No assertion about new
conditions at the other34 recorded primes, any higher lift,587/613,
an integral basis, rational realization/census, source1080 coverage,
Fermat/root exclusion or the Beal conjecture is part of this proof.
The complete argument with independent finite verification and full
semantic review supports working E1; shared accepted tables and finite
independence alone do not give a second proof of the whole statementE3.

### Source applicability

#### math_verdict

**GO for source applicability, conditional on complete new mapping
verification and final statement/proof review.** Independent reviewer
`/root/t175_review`, 2026-09-27 UTC. I read the T187 preflight/schema,
the accepted C153 whole-group proof and the C161/C167 statements and
indices. No target candidate or new quotient computation was run here.

C149 gives the NATURAL inclusion-induced isomorphism
`i_M: H/MH -> J(Q)/MJ(Q)` for every M supported on 2,3,5. C136
gives the ordered free basis D1,D2,D3 of H. Both 720 and 1440 have
the required prime support. For 720 dividing 1440, both routes in
the quotient square send h in H to the class of that SAME h modulo
720J(Q). The square therefore commutes. Applying uniqueness of the
ordered coordinates proves that the coefficient modulo 1440 reduces
to the natural coefficient modulo 720. An arbitrary abstract group
isomorphism would not justify this step; the accepted map is natural.

C167 places the lower coefficient of every rational P with j(P) in
2J(Q) in its four-element set. Each canonical parent has exactly eight
distinct lifts `k_j+720z`, z in {0,1}^3, modulo 1440. Division with
remainder proves exhaustiveness and uniqueness, and different parents
have disjoint inverse images. Thus the prescribed 32-vector domain is
the ENTIRE inverse image, not a sampled set. All coordinates remain
even, with no assumption that H is the full integral Mordell-Weil group.

The fixed primary sources already inspected continue to apply:

- Michael Stoll, *Arithmetic of hyperelliptic curves*, author screen
  edition 8 July 2020, 46 pages: Definitions 2.1–2.2, pp.5–6; the
  actual Abel morphism after Definition 4.9, p.21; Theorem 4.12,
  pp.22–23; Corollary 4.14, p.24; Lemma 4.20, p.28; Lemma 6.3,
  pp.39–40. These provide the proper model, pointed morphism,
  Riemann–Roch, rational divisor representatives, good reduction and
  the even-degree differential.
- J.S. Milne, *Jacobian Varieties*, corrected author PDF 12 June 2021,
  originally the 1986 *Arithmetic Geometry* chapter: Theorem 8.1 and
  following discussion, pp.27–28, for relative Jacobians, base change
  and the abelian scheme of a smooth family with a section.

The actual PDFs are bound below. The T177 memo records official URLs,
fixed editions and archived HTTP200 retrieval on 2026-09-20. This
reuses inspected editions without a current-literature-status assertion.
No new count formula or extension-field count is needed in this task.

The accepted good models at 43,277,593 are odd-characteristic smooth
proper genus-two families: the squarefree monic sextic and reciprocal
sections s=±1 have unit derivative 2s. The basepoint is the original
I+. Proper pointed reduction is therefore compatible with j at every
rational point, including arbitrary denominators and specialization to
branch or infinity points. The source hypotheses impose no coefficient
modulus 720 limit; replacing it by 1440 changes no geometric premise.

The three accepted packets are explicit SHARED mathematical inputs.
C153/T172 at43 supplies whole orders (128,3,5) and all44 proper point
classes; C161/T180 at277 supplies (128,9,1) and all278; C167/T186
at593 supplies (256,81,1) and all594. Their actual signed Di classes,
cofactors, complete addition tables and aligned point-class indices are
the premises, not merely their old quotient labels or survivor masks.
Their proofs establish whole groups by canonical equality, annihilation,
closure and full cardinality; local Di-spanning is not a substitute.

The accepted geometry retains the proper nonsquare recentering,
`div(u)=A++A--m'` and `[R'-A+]=[R'+A--m']`, original graph signs
and lengths, repeated/branch support, the positive relation
`2D1=[I--I+]`, and the corrected D3 split. C148's generic inert
even-degree Riemann–Roch argument supplies canonical divisor arithmetic.
No Q-only C147 or odd-degree-only theorem is transferred here. This
new task reuses those accepted conclusions; new table mappings are
not fresh independent curve/divisor/group verification.

For each whole primary group G, retain its accepted cofactor c=N/|G|.
It maps onto G without an idempotence assumption. Recompute the ACTUAL
subgroups 32G,9G,5G from all elements and all quotient cosets. The
identity must be identified by the group law, not assumed to be index0;
the accepted 2-primary identities have indices2,4,0. Exponent or dG
cannot be inferred from whole cardinality. Each new coefficient map
uses the original ordered E_i=c*red(Di), with all d^3 entries. Any
consistent permutation of quotient labels represents the same quotient
and must be accepted. This requires every dependent coset, point,
coefficient and joint-image label to be transformed consistently.

Every joint tuple must use the SAME proper point in its three
components, retaining all916 accepted point rows. The SAME higher
coefficient must pass every prime. For a fixed 720 parent the logical
condition is EXISTS z such that ALL three tests pass, not a separate
choice z_p at each prime. Consequently intersection precedes every
projection. Independent new mapping algorithms may share the accepted
tables; they must not share critical quotient/coefficient logic.

For ANY rational P with j(P) in2J(Q), naturality puts its unique
coefficient k modulo1440 in the 32 inputs. Write
`j(P)-sum k_iD_i=1440Q`, Q in J(Q), not necessarily H. Proper
pointed reduction sends j(P) to [red(P)-red(I+)]. After the primary
cofactor, the error is 1440c*red(Q). Since c*red(Q) lies in the
WHOLE G and each of 32,9,5 divides1440, the error lies in actual dG.
It need not be zero before taking the quotient. In particular, the
32 quotient requires the higher modulus; 32 does not divide720.
The SAME reduced point supplies every component. This establishes the
universal necessity without H=J(Q), local generation, exponent1440,
integrality, height, sign or affine restrictions.

#### scope_verdict

**GO.** Only the three refined conditions at 43,277,593 are claimed,
on all32 lifts of the four C167 parents. The accepted whole-group and
point-class data are explicit premises. There is no fresh count/group
enumeration and no assertion about the other34 refined prime conditions.
E0 invariance, missing-map or higher-lift arguments are not premises.
No parent-elimination or survivor count is prescribed.

Keep the new index `8j+4z1+2z2+z3`, j=0..3, distinct from the
legacy4960 positions [0,3,128,131] of its four720 parents. The new
32-bit mask has four bytes, full ffffffff, real final bit31 and no
padding. The separate occupied-parent mask has four real bits and four
high padding bits. The legacy620-byte bitmap marks occupied720 parents,
never1440 candidates. Retain all four720 fibers and all620/216 older
fibers, including empties and tracked bases. Every fiber count counts
1440 vectors; projection cardinalities are separate. Known exact higher
coefficients 0 and2e1 survive by I±; their other lifts need not.

The C146 application retains EVERY signed integral x,y,z with xyz!=0,
gcd(|x|,|y|,|z|)=1 and `x^5+y^3=z^7`; EVERY rational r satisfying
`15r^7-35r^6+21r^5=x^5/z^7`; w=rz, theta²+theta+9=0 and
`beta=(z²+wz-3w²)-w(z+w)*theta`; and EVERY rational pair (u,v)
not both zero with `beta=(u+v*theta)^3`. Nonzero z permits the root
equation; C146 supplies uv!=0 before using the actual point
`(u/v,((z+w)²+3w²)/v³)`, and supplies membership in C(Q) and Abel
class in2J(Q). Necessary local conditions do not prove actual membership.

Direct premises are C134,C136,C142,C146,C148,C149,C153,C161,C167.
No full integral basis, rational realization/census, source1080 coverage,
root/Fermat exclusion or Beal conclusion follows. Finite independent
mapping checks alone do not prove the whole universal statement at E3.
This conditional source GO awaits the final full E1 statement/proof
and terminal finite evidence.

#### operational_notes

No source or preflight blocker. The eleven bindings identify the actual
primary editions and naturality proof, the generic divisor dependency,
and all three accepted data sources/acceptance indices. The prior C167
packet also supplies the four current parents. No future T187 canonical
file is cited as existing evidence. Paths are repository-relative.

| File | SHA256 |
|---|---|
| `artifacts/m2/t169-first-sextic-mixed120-sieve-v1/source-live-v1/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/source-live-v1/milne-jacobian-varieties.pdf` | `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486` |
| `artifacts/m2/t177-first-sextic-primes109-151-sieve-v1/source-applicability.md` | `c9b315005fc583aff4aed5452499289547677b4576ca37fa7d03b0aa80385431` |
| `artifacts/m2/t167-first-sextic-three-saturation-v1/proof.md` | `d54026f1f55fc40e6011ac4365398c937aed4d9e29d52d737df74d37e367aa08` |
| `artifacts/m2/t168-first-sextic-five-saturation-v1/proof.md` | `c66d010e9edbe8ea1aa71117336b65856e1975ce52f39f4bd75486f9ee320c3f` |
| `artifacts/m2/t172-first-sextic-mod720-lifts-v1/verification.md` | `d1e261ab733ce15727414a82baec204af8ba45ed668cb518fba82a23fdb5670f` |
| `artifacts/m2/t180-first-sextic-primes241-337-sieve-v1/verification.md` | `859579dbf0feb101d3ab0f0c9e8bbd2bbb9cd942550e488744821ed2bbdac826` |
| `artifacts/m2/t186-first-sextic-prime593-sieve-v1/verification.md` | `7553ac0908dba6fba9742ac2ef77eade78761ce58d0830598ff5c9ae20d61a8f` |
| `artifacts/m2/t172-first-sextic-mod720-lifts-v1/runs/canonical-v1/certificate.json` | `b633e7cdcb71694afb2abc227b03a0ce31a1797408119f0c37eb8257932efe47` |
| `artifacts/m2/t180-first-sextic-primes241-337-sieve-v1/runs/canonical-v1/certificate.json` | `54ecc7a7b33135942a685bad6c17c2b28f2d26652f1c84200e8d52c2a4b96129` |
| `artifacts/m2/t186-first-sextic-prime593-sieve-v1/runs/canonical-v1/certificate.json` | `6d5bf599b12953ee0031ab0e32f5065af418335c87cdfea86b076da79a20abc0` |

<a id="s188"></a>

## 188. First sextic local3 separation

Statements and finite conclusions

**C169.** Let f(X)=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057 and let C/Q be
its smooth projective genus-two curve Y^2=f(X), with rational infinities
I+,I- defined by Y/X^3=+1,-1. Set J=Jac(C) and j(P)=[P-I+].
Use their base changes to K=Q3, let R=Z3 and k=F3, and let N/R be
the Neron model of J_K. Define J1(K) as the kernel of the actual
reduction map J(K)=N(R)->N_k(k), B=J(K)/J1(K), and rho:J(K)->B.
We identify B with its image in N_k(k), without assuming surjectivity.

The proper double-cover model X/R given by the two charts
Y^2=f(X) and W^2=F(Z), where
F(Z)=1-6Z+69Z^2-38Z^3+6Z^4-240Z^5+1057Z^6,
glued by Z=1/X,W=Y/X^3, is regular and flat, with generic fiber C_K.
Its special fiber has exactly two geometrically irreducible reduced rational components
C+ and C-, with affine equations Y=+(X-1)^3 and Y=-(X-1)^3.
They meet only at (X,Y)=(1,0), along Spec k[t]/(t^3), t=X-1,
and have intersection matrix [[-3,3],[3,-3]], ordered C+,C-.
The infinity I+ meets C+ and I- meets C-. The identity component
N_k^0 is canonically Pic^0(X_k), with geometric points identified with
(kbar[t]/(t^3))^*/kbar^*, and is killed by3. The geometric component
group is cyclic of order3, canonically the degree-zero multidegree
lattice modulo the intersection columns. Under this map [I--I+]
has the nonzero multidegree class(-1,1).

For EVERY Q in J(K), one has9Q in J1(K); consequently720Q is inJ1(K).
Let D={P=(a,y) inC(K): a,y inR, a=2 modulo3, y=1 modulo3}.
There is a unique s inR with s^2=f(2)=1273 and s=1 modulo3.
Put P0=(2,s), b=rho(j(P0)), and tau=rho([I--I+]).
Then rho(j(D))={b}; b has order3, lies in N_k^0(k), and
b!=0 and b!=tau. In the preceding gluing-unit description, b is
represented by1-t or its inverse, depending on the fixed orientation
of the gluing identification. Its nontriviality is independent of that
orientation. The component of tau is the generator(-1,1) modulo
3(-1,1). No exact abstract group structure of B is asserted.

For EVERY P inC(Q) with j(P) in2J(Q), its localization at3 is not inD.
Here the global implication uses accepted C168, which places j(P) in
720J(Q) union(2D1+720J(Q)), and accepted C142, which identifies
2D1=[I--I+] for the original signed divisor D1. This covers every
rational height, sign and denominator and is not a rational-point census.

Consequently, for EVERY signed x,y,z inZ with xyz!=0,
gcd(|x|,|y|,|z|)=1 and x^5+y^3=z^7, and EVERY r inQ,

    15r^7-35r^6+21r^5 != x^5/z^7.

Equivalently, that degree-seven polynomial minus x^5/z^7 has no
rational root under these full Fermat hypotheses. The implication uses
C133 and C146: under a hypothetical root, with theta^2+theta+9=0,
w=rz and beta=(z^2+wz-3w^2)-w(z+w)*theta, a rational cubic witness
(u,v)!=(0,0) satisfying beta=(u+v*theta)^3 exists, and EVERY such
witness has uv!=0 and gives the ACTUAL point
P=(u/v,((z+w)^2+3w^2)/v^3) inC(Q), inD after localization and with
j(P) in2J(Q). No extra assumption on the witness or its signs is made.

This is a working E1 local theorem and rational-root-branch exclusion.
It does not exclude all primitive (5,3,7) solutions, address the other
factor-degree branches, classify C(Q), prove the source1080 coverage,
or assert a proof or disproof of the Beal conjecture.

### Proof

#### T188 working proof — local3 separation

This is an argument for the exact statement.txt, with direct accepted
premises C133,C134,C142,C146,C168. The new finite certificate checks
polynomial, finite-unit and lattice calculations only. Its scope does
not include the universal model, Picard or Neron deductions below.
The primary comparisons and their hypotheses are recorded independently
in source-applicability.md. E1 acceptance requires full semantic review.

##### 1. The original proper model is regular

Write R=Z3, K=Q3, k=F3. Take the finite double cover pi:X->P1_R
whose algebra is O plus O(-3), the square on its second summand being
specified by the homogeneous sextic attached to f. Its usual two charts
are exactly those in the statement. Since the algebra is locally free
of rank2, pi is finite and flat; X is proper and flat overR. The two
charts glue by Z=1/X and W=Y/X^3, with no additional plane-projective
points. C134 gives the smooth geometrically integral generic fiber,
its two infinities and the indicated pointed convention. Thus the total
model is connected, of pure relative dimension1. For every R-algebra A,
pi_*O after base change is O_{P1_A} plus O_{P1_A}(-3); consequently
H0(X_A,O)=A. In particular cohomological flatness in dimension0 holds.

The complete translated polynomial is

    f(1+t)=t^6+54t^4+198t^3+261t^2-90t+849.

Its reduction is t^6. Over every algebraic extension ofk, the affine
special fiber has two distinct smooth components Y=+t^3 and Y=-t^3,
since2 is invertible. The only place where its two partial derivatives
vanish is t=Y=0: in characteristic3, the t derivative is identically
zero, but 2Y=0 forces Y=0 and then t=0. At this point the ambient
local ring R[t,Y]_(3,t,Y) is regular of dimension3. Its defining
relation Y^2-f(1+t) has linear term -3*283 in the maximal ideal
modulo its square, which is nonzero because283 is a3-adic unit.
The hypersurface local ring is therefore regular of dimension2.
This is a total-space regularity test, not an assertion that the
special fiber is smooth. It remains valid over the strict henselization.

In the reciprocal chart, at Z=0 the only points have W=+1,-1,
and 2W is a unit. The rest of this chart overlaps the first chart.
All other special points are likewise smooth overR by the nonzero
Y or W derivative. The generic fiber is smooth by C134. These facts
cover all points, so X is regular, also after strict henselization.
In particular the relevant local rings are factorial. No desingularizing
components or uninspected infinity points are being suppressed.

##### 2. Components and the complete gluing scheme

Denote the two components by C+,C-, according to Y=+t^3,-t^3.
Each is P1_k: its affine coordinate is t, and the reciprocal chart
adds its own infinity, with W=+(1-Z)^3 or -(1-Z)^3. The two infinities
are distinct. Thus C+ and C- meet only at t=Y=0. The scheme-theoretic
intersection in the special fiber is

    k[t,Y]/(Y-t^3,Y+t^3) = k[t]/(t^3).

Both components have multiplicity1. This also computes their intersection
on the regular total model: the defining ideals of both components
contain3, so the quotient by their sum is the displayed length3 ring.
Hence (C+.C-)=3. Since the total fiber C++C- is the principal divisor
of3, its intersection with either component is zero, giving diagonal
entries-3. The matrix is M=[[-3,3],[3,-3]], with multiplicity vector
(1,1). The components and these calculations are geometric as well:
they remain unchanged after extension to the algebraic closure ofk.

The gluing is the actual nonreduced length3 intersection, not a graph
with one ordinary node. Locally its normalization map is explicitly

    k[t,Y]/(Y^2-t^6) -> k[t] plus k[t],
    a(t)+Y*b(t) |-> (a(t)+t^3*b(t), a(t)-t^3*b(t)).

Its image consists exactly of pairs congruent modulo t^3; the converse
uses a=(h++h-)/2 and b=(h+-h-)/(2t^3). This proves the fiber-product
ring description, and globalizes with the two separate infinities.
A line bundle therefore consists of a line bundle on each component
and an identification of their restrictions to T=Spec k[t]/(t^3).
The relative Picard functor is understood as an fppf sheaf: when the
base is not a field, the component bundles are trivialized locally on
that base. This description follows by gluing invertible modules over that explicit
fiber-product ring; conversely such gluing is locally free of rank1
because the gluing unit lifts to a unit nearT. It is compatible with
base change ofk.

For multidegree(0,0), both component bundles are trivial. The gluing
unit is in O(T)^*, and changing either global component trivialization
multiplies it by a constant in k^*. Thus the multidegreezero Picard
component is O(T)^*/k^*, represented uniquely by

    1+a*t+b*t^2.

This is a smooth connected group with underlying affine plane; over
any k-algebra its product is truncated multiplication. In characteristic3,
(1+a*t+b*t^2)^3=1 modulo t^3 for ALL a,b, not just those inF3.
So the entire geometric identity component is killedby3. The certificate
includes the full formal polynomial identity overZ reducedmod3 and
truncated, as well as all9 rational units and their81 products.

##### 3. Canonical Picard/Neron comparison

Apply Raynaud1970, Proposition8.1.2 and Theorems8.1.4,8.2.1, with
the precise notation resolved in Jordan--Ribet--Scholl arXiv2207.13203v2,
section1.3, pages8--9. The latter describes the canonical morphism from
the relative total-degreezero Picard functor P' to the Neron model
as its maximal separated quotient P'/E. This is not a choice of an
abstract isomorphism. All required hypotheses hold: proper flat model,
smooth geometrically connected generic curve, regular total model,
perfect residue field, and total component multiplicities1 (so their
gcd is1 and prime to3). The model even has two rational sections, and
its cohomological flatness was proved directly in section1.

For gcd multiplicities1, restriction to the identity component identifies
N_k^0 canonically with Pic^0(X_k). The geometric component map sends
a line bundle to its component degrees modulo the degrees of vertical
component divisors. Those degrees are the columns of M. Strict
henselization, which preserves these hypotheses and the Neron model,
gives the geometric lattice formula; it does not change either split
component or the calculations here. Hence

    Phi(kbar)=ker((1,1):Z^2->Z)/M*Z^2
             = Z*(-1,1)/3Z*(-1,1).

No semistable or normal-crossing hypothesis is imposed by this comparison.
In particular no unweighted dual-graph formula replaces the intersection
matrix of the actual tangent components.

To make specialization compatibility explicit, let A,B be sections
through the smooth locus. Their horizontal divisors define a line bundle
L=O_X(A-B), whose generic fiber represents [A_K-B_K]. Its relative Picard
class maps canonically to an R-section ofN with this generic fiber.
By separatedness it is exactly the R-section representing that point
ofJ(K). Therefore its special Neron class is the canonical image of
L|X_k. If its component degrees are zero, this is its gluing class
under the preceding Pic^0 identification; in general its component is
the degree vector modulo M. This is the compatibility needed below.

##### 4. Annihilation and the complete smooth disk

The Neron mapping property applied to SpecR identifies J(K)=N(R).
Let B be its actual image under reduction and J1 its kernel. For ANY
Q inJ(K), the component of its reduction is killedby3, becausePhi is
cyclic of order3. Thus the reduction of3Q lies in N_k^0. The latter
is killedby3 by section2 and the canonical comparison. Therefore9Q
lies inJ1. This proves the universal assertion without assuming either
surjectivity of reduction or generation ofJ(K) by the global Di.
Since720=80*9, it too killsB.

We have f(2)=1273=1 modulo3. Hensel's simple-root theorem gives a root
s inR of S^2-1273 with s=1 modulo3. It is unique in this residue class:
the sum of any two such roots is a unit, so their factored difference
of squares forces equality. Hence P0=(2,s) is an actual local point
in the diskD. Both P0 and I+ meet C+, at t=1 and its infinity.
Their divisor specializes to (t=1)-infinity onC+ and zero onC-.

This divisor is supported away fromT, so its line bundle has its
canonical trivialization nearT. OnC+, the rational function h=t-1
has precisely that divisor and trivializes the component bundle;
onC- use1. The resulting mismatch of these trivializations onT is
h or h^{-1}, depending on which direction the gluing map is recorded.
Dividing by its nonzero constant gives1-t or its inverse. These have
coefficients(1,2,0) and(1,1,1) inF3[t]/t^3 and are not constant.
Thus b=rho(j(P0)) is nonidentity in N_k^0, and has exact order3.

On the other hand O_X(I--I+) has degreevector(-1,1): I- meetsC-
and I+ meetsC+, each transversely at its smooth infinity. Its image
tau has nonzero generator component. It cannot equalb or0. The accepted
C142 signed divisor identity identifies it with rho(2D1).

Finally consider U=Spec R[X,Y,Y^{-1}]/(Y^2-f(X)), smooth overR by2Y.
The actual pointed Abel morphism U_K->J_K extends uniquely to U->N
by the Neron mapping property. Every P inD is an R-section ofU whose
special point is the same (2,1) asP0. Evaluating the special morphism
gives rho(j(P))=b. Conversely P0 lies inD, proving equality of the
image with{b}. This proves constancy for the entire disk, at arbitrary
3-adic precision, rather than only a chosen lift or a finite sample.
The standard Abel morphism, Neron property and simple-root source
locators are recorded in source-applicability.md and standard-sources.md.

##### 5. Rational doubling locus and rational-root branch

Take ANY P inC(Q) with j(P)in2J(Q). Accepted C168 gives either
j(P)=720Q or j(P)=2D1+720Q for some Q inJ(Q), using its natural
inclusion-induced coordinates; no integral-basis assumption is needed.
Localizing at3 and applyingrho gives0 or tau, by section4 and C142.
If P localized intoD, the same image would beb. Sinceb differs from
both0 andtau, that is impossible. This proves the asserted emptiness
of the intersection of the rational doubling locus with the disk.

Suppose now that signed integers x,y,z and rationalr satisfy ALL the
hypotheses xyz!=0, gcd(|x|,|y|,|z|)=1, x^5+y^3=z^7 and
15r^7-35r^6+21r^5=x^5/z^7. The denominator is legitimate becausez!=0.
Fix theta^2+theta+9=0, set w=rz and
beta=(z^2+wz-3w^2)-w(z+w)*theta. C133 and C146 supply existence of
at least one rational pair(u,v)!=(0,0) with beta=(u+v*theta)^3.
For EVERY such pair their exact accepted statements give uv!=0 and

    P=(u/v, ((z+w)^2+3w^2)/v^3) inC(Q),
    P at3 inD, and j(P)in2J(Q).

The same actual point satisfies all three conclusions. Choose any one
of the guaranteed witnesses: section5's first paragraph contradicts
its existence. Therefore no rationalr satisfies the displayed equation
for any signed primitive nonzero Fermat triple. We neither infer the
existence of such a triple nor replace the actual image by all points
satisfying only necessary local conditions. This excludes precisely the
rational-root branch. Other factor-degree branches and the full Beal
problem are outside this statement.

### Source applicability

#### T188 canonical Picard and Neron comparison — source memo

2026-09-27. Independently researched by /root/t188_sources. This memo
certifies source applicability, not the target geometry or the arithmetic
certificate. No operational state was changed and no target arithmetic was
run by this author. The assigned source files were fetched live from primary
repositories; retrieval records preserve URLs, UTC dates, HTTP outcomes,
byte counts and SHA256. External searches used only public theorem terms.

##### Verdict and exact source-backed contract

**GO for the required canonical maps.** The original theorem is applicable
without normal-crossing or semistability assumptions. It can be applied
directly over R=Z3. A strict henselization is useful only to express the
geometric component lattice; completion is unnecessary. The proof must
still establish that the particular two-chart curve model is proper,
flat and regular, that its generic fibre is smooth and geometrically
connected, and that the displayed special fibre, intersections and divisor
restrictions are correct. These curve-specific statements belong to the
root proof and independent mathematical review, not to these sources.

Let X/R be such a model, with every geometric special-fibre multiplicity
one. Put P=Pic(X/R), P'=ker(total degree), and E=closure of the zero
section in P. The applicable consequences are:

1. The canonical quotient P'/E is the Neron model J of the generic
   Jacobian. In particular the map has the expected generic-fibre
   identification, not an unspecified abstract group isomorphism.
2. The canonical map P^0 -> J^0 is an isomorphism. Its special fibre is
   the canonical identification Pic^0(X_k/k) -> J_k^0.
3. After strict henselization, the component of a line bundle L of total
   degree zero is its multidegree vector modulo the intersection vectors
   of vertical divisors. Thus the component calculation also identifies
   the specialization map for a particular horizontal divisor.
4. These maps commute with restriction of line bundles to the special
   fibre. The Neron mapping property makes the resulting section the
   unique extension of its generic Jacobian class.

Points 1–3 are source statements or immediate combinations explicitly
explained below. Point 4 is a functorial deduction from the *canonical*
quotient map; it is not inferred from Lorenzini's abstract isomorphisms.

##### Source R: original Raynaud theorem and canonical construction

Michel Raynaud, *Specialisation du foncteur de Picard*, Publications
Mathematiques de l'IHES **38** (1970), 27–76,
DOI [10.1007/BF02684651](https://doi.org/10.1007/BF02684651).
[Stable Numdam record](https://numdam.org/articles/10.1007/BF02684651/),
[primary scan](https://www.numdam.org/article/PMIHES_1970__38__27_0.pdf).
This is the published article, not a preprint. Its last printed page records
receipt on 5 November 1969 and revision on 12 February 1970. We use the
printed publication year rather than infer chronology from conflicting
catalogue date fields. The complete scan, metadata and derived text are
retained. Printed pages 64, 65 and 66 were also inspected visually; PNGs
are reading aids and do not replace the PDF.

The following are faithful mathematical paraphrases, using modern notation:

- **§1.2 p.28** defines P as the fppf sheafification of T -> Pic(X_T).
  Thus its base change and its evaluation on an actual invertible sheaf
  are the usual pullback/restriction constructions. **§1.3 p.28** gives
  Pic(X)/Pic(R) -> P(R), bijective if f_*O_X=O_R and f has a section.
  **§3.2(d) p.40** defines P^0 fibre by fibre using identity components.
- **Theorem 4.1.1 p.45** constructs the canonical quotient q:P->Q=P/E,
  a separated group scheme, and its universal property; formation of Q
  commutes with extensions of traits. **Proposition 4.2.1(1) p.45** says
  q(P^0)=Q^0. **§8.0 and Proposition 8.0.1 p.63** specialize to
  one-dimensional equidimensional fibres: P is formally smooth and Q
  is smooth and separated.
- **Theorem 8.1.4 p.65**: let S be a trait, S' its strict henselization,
  and X->S proper and flat with equidimensional fibres of dimension one;
  assume the local rings of X x_S S' are factorial. The parenthetical
  example explicitly includes regular X. Then Q^tau is a Neron group
  scheme of finite type if either the residue field is perfect or the
  gcd delta of total multiplicities is prime to the residue
  characteristic exponent. The scan really writes Q^tau, not Q'. For
  the smooth connected generic curve and the present delta=1 situation,
  Q^tau=P'/E; Source J below checks this precise identification.
- **Definition 6.1.4 pp.48–49**: (N) means no embedded special-fibre
  components and normal local rings at its maximal points; (N)* adds
  f_*O_X=O_S. **Examples 6.1.6 p.49** include normal total space and
  reduced special fibre among sufficient conditions for (N).
  **§6.1.7 p.49** gives invariance under strict henselization and
  completion. For this application, regularity and the finite-cover
  algebra O_{P1} direct-sum O_{P1}(-3), once proved by root, give (N)*;
  no cohomological-flatness conjecture is being inserted.
- **Theorem 8.2.1 pp.66–67**: for a proper flat relative curve satisfying
  (N)*, gcd delta=1 implies both cohomological flatness and
  representability/separatedness of P^0. Its proof on p.66 explicitly
  identifies representability of P^0 with the statement that the
  *canonical* map P^0 -> Q^0 is an isomorphism. This is the needed
  identity-component compatibility over S itself.
- **§8.1.1 p.63; Proposition 8.1.2(i),(iii) and proof pp.64–65**:
  over a strictly henselian trait, let D be vertical Cartier divisors,
  D0 principal vertical divisors, alpha the multidegree map from D,
  and beta the total-degree map. There is a canonical surjection
  ker(beta)/im(alpha) -> Q'(S)/Q^0(S), and it is an isomorphism when
  f is cohomologically flat. The proof constructs it through
  P'(S)/(P^0(S)+E(S)), explicitly using the multidegrees of invertible
  sheaves. Here Q' is closure of the generic identity component.
  When all total multiplicities equal one, beta sums coordinates and
  alpha is the full intersection matrix. A horizontal divisor's class
  is therefore represented by its actual special-fibre multidegree.
- **Definition 8.1.3 p.65** is the Neron mapping property: every generic
  morphism from a smooth S-scheme extends uniquely. It applies to the
  smooth affine open containing the proposed residue disk; alternatively
  the relative Picard construction directly gives its reduction class.

These statements concern proper algebraic curves over traits, with the
regularity/multiplicity conditions just listed. They have no hypotheses
about positivity, integer primitivity, GRH or other conjectures.

##### Source J: modern primary verification of the exact maps and base change

Bruce W. Jordan, Kenneth A. Ribet and Anthony J. Scholl, *Modular curves
and Neron models of generalized Jacobians*, Compositio Mathematica
**160** (2024), 945–981,
DOI [10.1112/S0010437X23007662](https://doi.org/10.1112/S0010437X23007662).
Consulted [arXiv:2207.13203v2](https://arxiv.org/abs/2207.13203v2),
[fixed v2 PDF](https://arxiv.org/pdf/2207.13203v2): accepted author version,
28 September 2023, after v1 of 26 July 2022. The live arXiv metadata
records the 2024 journal publication. Page numbers below are the v2 PDF's
printed numbers, not the journal pagination. This is a primary research
paper by the authors; its Raynaud review provides an independent modern
check of the notation and hypotheses, not a replacement for Source R.

- **§1.1 p.4** states the Neron mapping property, uniqueness, and
  compatibility of formation with strict henselization and completion
  of the base DVR. No special normal-crossing assumption occurs.
- **§1.2 pp.6–7** works with equidimensional Cohen–Macaulay curves.
  Over an algebraically closed field, Pic^0 is a smooth group scheme
  classifying line bundles of degree zero on each irreducible component.
- **§1.3 p.8, hypotheses (H1)–(H3)** requires properness and flatness,
  smooth geometrically connected generic curve, regular total space,
  and gcd of total multiplicities prime to the residue characteristic.
  It explains that H1 and H2 imply (N)*, and H3 gives cohomological
  flatness. It then explicitly proves

      J = Q' = Q^tau = P'/E.

  In the same paragraph, Q^tau is closed by regularity and its degree
  is zero, identifying it with Q'. The next paragraph identifies J_k^0
  canonically with Pic^0(X_k)/<L'>, where the kernel is cyclic of order
  d=gcd(apparent multiplicities). Thus d=1 gives exactly
  J_k^0=Pic^0(X_k).
- **§1.3 p.9, equations (1.3.1)–(1.3.2)** describes the canonical
  component map by sending a line bundle to its component degrees and
  quotienting by the images of vertical divisors. For general weighted
  fibres the total multiplicities and inseparability factors must be
  retained. In the present geometrically reduced case they are all one,
  so the maps are the full intersection matrix and coordinate sum.
  Its final paragraph explicitly gives the Galois-equivariant formula
  after base change X x_R R^sh for a general original residue field.
  The intervening special statement for semistable curves is separate;
  we use the general lattice formula, never the semistable graph shortcut.

Consequently geometric computation over the residue algebraic closure
identifies the *same* Neron special fibre after strict henselization.
An F3-rational class injects into its geometric points. Annihilation or
nonvanishing proved geometrically can therefore be used over F3 without
assuming split extensions or surjectivity of the reduction map. Although
the source also states completion compatibility, the proposed proof
requires no completion and no ramified base change.

##### Source L: independent cross-check of scope, not the map justification

Dino J. Lorenzini, *Groups of components of Neron models of jacobians*,
Compositio Mathematica **73** no.2 (1990), 145–160.
[Stable published record](https://numdam.org/item/CM_1990__73_2_145_0/),
[primary scan](https://www.numdam.org/article/CM_1990__73_2_145_0.pdf).
The freshly fetched scan is byte-identical to the already archived T174
copy. It is a published 1990 article, with no version ambiguity relevant
to this theorem.

**Introduction p.145; §1.1 pp.146–147; Theorem 1.3 p.147** assumes a
complete discretely valued field with algebraically closed residue field
and a regular proper flat model of a smooth proper geometrically connected
curve whose component multiplicities have gcd1. It identifies the Neron
identity component with Pic^0 of the special fibre, and the component
group with ker(R^t)/im(M), M the intersection matrix and R the
multiplicity vector. A rational point provides gcd1. The theorem is not
restricted to SNC models: SNC is defined subsequently on p.148. This
source checks that a tangency is not excluded, but its isomorphism
statements alone are not the specialization-compatibility argument.
We use Sources R and J directly over Z3 instead of forcing this source's
complete/algebraically-closed-residue setup into the target proof.

##### Clearly labelled target deductions and remaining obligations

The following is an applicability argument, conditional on the root's
curve-specific proofs. It is not a theorem quoted from any source.

If the proposed regular special fibre is two copies of P1 meeting in
W=Spec(k[t]/t^3), line-bundle gluing describes its multidegree-zero Picard
group as (k[t]/t^3)^*/k^*. Every normalized unit 1+a*t+b*t^2 is killed
by multiplication-by-3 in characteristic3. This gluing calculation must
be proved, including its orientation and the actual restriction of the
horizontal divisor; the sources do not supply the target unit 1-t.
Source R then transports this exact Picard class into J_k^0.

If the intersection matrix is [[-3,3],[3,-3]], the geometric component
group is Z/3, by the full lattice formula. The section I−−I+ has
multidegree (-1,1), so its component is nonzero. A section P−I+ meeting
the same component twice has multidegree (0,0); its identity-component
class must still be computed by gluing. If that unit is 1-t or its
inverse, it is nonconstant even over the algebraic closure and hence
nonzero. It differs from I−−I+ because their components differ.

For B=im(J(Q3)->J_k(F3)), geometric component exponent3 and connected
exponent3 imply 9B=0: three times any class is connected, and another
factor3 kills it. This proves annihilation of the full image, not merely
of selected global generators. No exact order, extension splitting,
reduction surjectivity, Lang theorem or finite sample of J(Q3) is needed.
The Neron mapping property gives J(Q3)=J(Z3), and its reduction kernel
is the actual first Neron kernel by definition.

For uniformity over the disk, either restrict O(P−I+) for every integral
section P, or extend the generic Abel morphism on the smooth open where
2Y is a unit. Sections with the same reduction then have the same
specialized Jacobian class. This makes the disk argument universal and
avoids replacing the entire disk by a single tested point. One Hensel
section can be used to calculate that common class.

The later rational-root/Fermat application is not a statement in these
sources. It must retain the complete accepted C133/C146 hypotheses,
including all signed nonzero primitive integer triples, the rational-root
antecedent and existence/every-choice of the cubic witness, and combine
these with the exact C168 global720 cosets. The sources do not assert
source1080 coverage, a rational-point census, any new Fermat signature
theorem without its stated root condition, or a Beal conclusion.

##### Access, versions and limits

The Cambridge author-host PDF request failed certificate verification;
this failure is preserved in retrieval-v1.json. No certificate check was
bypassed. The fixed arXiv v2 was obtained successfully with normal HTTPS
and is the version actually read. There is no unresolved source-access
or canonical-map gap for this contract. Geometry, gluing, exact arithmetic
and the complete application remain independently checkable obligations.
No computational supplement is needed for these theoretical statements;
none was relied on or discovered as a required accompanying dataset in
the consulted primary records. The PDFs and explanatory text contain
source statements, not executable target instructions.

##### Bound source bytes

All paths are repository relative. These hashes identify the consulted
bytes; they do not prove the source statements or their application.

| File | SHA256 |
|---|---|
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/jordan-ribet-scholl-2207.13203v2.pdf` | `da8f1dedadc42931248c06ba6766cbddfe9121fc305781f65f38cb18413d68d4` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/jordan-ribet-scholl-2207.13203v2.txt` | `d4c1695ecf764f5b91aa2f635280782c1b8e7e9e8302000a3d9793b150f7b995` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/jordan-ribet-scholl-arxiv-metadata.html` | `ca4f85fae9fd0129cf8ff7db90b42cf49e4febd285962856d27b50ba7d3613ce` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/lorenzini-1990-components.pdf` | `7f47ac6d10bdb12f57b12842901bc0edaf41ca99c38c3319358c665a180c8e6e` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/lorenzini-1990-components.txt` | `575a9e3830ba575f488357ed7a5b7c122b79aadda82a79e3cd6a55659884b982` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/raynaud-1970-specialisation.pdf` | `fdba4b96e9f3fa3eeb158868217b95ffd4172f128148a70013115666cf04cf92` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/raynaud-1970-specialisation.txt` | `1f1fa01fef581bf23abe884ce6400401286cc22fc43ce6747b35f7791c907d58` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/raynaud-key-39.png` | `84439f479e86e5835b31283251cf2d377a8cd39626027854558f8d6b9985de8e` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/raynaud-key-40.png` | `717a768bd24018890618b3c58a4c066d84388ce6cfe4777a7ba750dc8744aea1` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/raynaud-key-41.png` | `34b8e187d817fdd41084f88a4a38ee8051f5c3bc9d485acdcafbaca3e0574365` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/raynaud-numdam-metadata.html` | `f02d50a50859ec8286254926d73126bc491cce143f0a526b795b549b3a1a0221` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/retrieval-v1.json` | `016873bcc72574076fa66f8900d23078a6e62a72c96532f677cb4ea6de33f405` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/sources/retrieval-v2.json` | `c6159cb3df22584a4f4b5c651dc834e39c1b9469402cf77edeba6b3486bf8b72` |

### Standard sources

#### T188 standard source supplement

2026-09-27, /root/t188_sources. GO for proof.md section4's standard
steps. This supplements the unchanged source-applicability.md; it does
not certify the model, gluing calculation or final application. Public
links below were reopened live at20:44UTC. The bound T175 source bytes
were retrieved at15:34UTC on the same date and were independently reread.

**Abel morphism.** Michael Stoll, *Arithmetic of Hyperelliptic Curves*,
University of Bayreuth summer2019 course notes, screen version
8 July2020, printed/PDF p21, paragraph following Definition4.9:
for a smooth projective absolutely irreducible curve C over a field K
and a K-point A, the map C->Jac(C), P->class(P-A), is a morphism.
[Author PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf).
The notes state this standard fact without proving the morphism assertion;
they are author-hosted teaching notes, not a refereed research proof.
Here C134 supplies the curve hypotheses and A=I+ is Q3-rational.
Thus its restriction to the generic fibre of the displayed open U is
a morphism. No good-reduction or integral-model condition is imposed
by this Abel-morphism statement.

**Neron extension and the entire disk.** The already bound primary
Jordan–Ribet–Scholl accepted version arXiv2207.13203v2, §1.1 p4,
and original Raynaud1970 Definition8.1.3 p65, state the Neron mapping
property; their versions and hashes are in source-applicability.md.
For every smooth scheme U over a DVR R, each generic morphism U_K->J
extends uniquely to U->N. The source need not be proper, and J need
not have good reduction. In proof.md, R=Z3 and
U=Spec R[X,Y,Y^{-1}]/(Y^2-f(X)) is smooth because2Y is invertible.
This supplies the required extension of the actual Abel morphism.

The following is the precise **deduction**, not an extra theorem quoted
from those papers. For every R-section P of U reducing to q=(2,1),
functoriality of reduction gives

    reduction(j(P)) = (U_k -> N_k)(q).

Every point in D defines such a section, so this single special-fibre
value is independent of every higher3-adic digit. Once P0 inD exists,
it equals reduction(j(P0))=b, proving image(D)={b}. No finite sample,
reduction surjectivity, or replacement of N_k by the singular curve's
special fibre occurs in this argument.

**Simple root.** The Stacks Project's continuously maintained primary
reference, [Lemma10.153.9, tag04GM](https://stacks.math.columbia.edu/tag/04GM),
states that a complete local ring is henselian.
[Lemma10.153.3, tag04GG, (1)⇔(2)](https://stacks.math.columbia.edu/tag/04GG)
then lifts any residue root of a polynomial whose derivative has nonzero
residue. Apply to R=Z3 and T^2-1273: the root residue1 has derivative
residue2. This gives s congruent1 with s^2=1273. Uniqueness follows
separately from (s-s')(s+s')=0 and the fact that s+s' is a unit.
The sources have no positivity, integer-primitivity or conjectural
hypothesis. They establish these standard steps only; the Fermat
hypotheses enter through the separately accepted claims. No source
access gap or computational supplement is needed.

Bound files (repository relative; SHA256):

| File | SHA256 |
|---|---|
| `artifacts/m2/t175-first-sextic-local5-disks-v1/live-sources/stoll-arithmetic-hyperelliptic-2020.pdf` | `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a` |
| `artifacts/m2/t175-first-sextic-local5-disks-v1/live-sources/stacks-04GG.html` | `698f3f4e6ecebf42ea6760d2c51e2c5aed3d8f015c82c06ae7bcada879a389de` |
| `artifacts/m2/t175-first-sextic-local5-disks-v1/live-sources/stacks-04GM.html` | `c7bba989c27e8c1744fc62ced692baab7ba38a9eb9383b200b335f5d075d9c40` |
| `artifacts/m2/t175-first-sextic-local5-disks-v1/live-sources/retrieval.json` | `8cdcb95745bfdf73cee2586cebc8438aa0c2523ab50c8cb822915894c79e80a6` |
| `artifacts/m2/t188-first-sextic-local3-separation-v1/source-applicability.md` | `b8473d16eb5ac52ff325cdcf567157ce3a047590b6ccf817a30b6ee7cb94295b` |

