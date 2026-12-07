# Cube classes and rational points on the third sextic

The section numbers below identify mathematical derivations and the matching finite certificates. Identifiers beginning with C are cross-references. The index gives their section numbers. Each computation is accompanied by the argument relating its finite output to the stated domain.

<a id="s135"></a>

## 135. Rational root cube descent

Statements and finite conclusions

**C109.** Let theta satisfy theta^2+theta+9=0, E=Q(theta) and O its maximal order. Then O=Z[theta], Disc(O)=-35, the ideal class group has order2 and O units are {1,-1}. For EVERY beta in E* whose norm is a nonzero cube in Q and whose integer-normalized ord_P(beta) is divisible by3 for every nonzero prime ideal P not dividing3O, there is exactly one alpha in {1,9theta,3theta^2} such that beta=alpha*gamma^3 for some gamma in E*. At P=(3,theta),Pbar=(3,theta+1) the representative valuation pairs are(0,0),(4,2),(5,1), and norms1,729,729.

**C110.** For EVERY x,y,z in Z and r in Q with xyz!=0,gcd(|x|,|y|,|z|)=1,x^5+y^3=z^7 and phi(r)=x^5/z^7,phi(T)=15T^7-35T^6+21T^5,put w=rz. Then r!=0,1;3 does not divide z;5 does not divide yz;7 does not divide xy;v3(r) in{-1,0,1};v5(r)>=0;3w is integral and v_p(w)=0 for every prime p dividing z. In E=Q(theta),theta^2+theta+9=0,beta=z^2+wz-3w^2+(-wz-w^2)theta is nonzero with rational cube norm and all prime-ideal valuations outside3 divisible by3. Hence beta=alpha*(u+vtheta)^3 for unique alpha in{1,9theta,3theta^2} and some u,v in Q not both0. If alpha=1 then w,u,v are integers and gcd(|z|,|w|)=gcd(|u|,|v|)=1.

### Field proof

#### T135 A — the three cube classes in Q(sqrt(-35))

2026-09-19. Author's complete working argument, target E1. Acceptance and
independent semantic review belong to the enclosing T135 cycle. This
document makes no class-group software, GRH, Fermat-solution or genus-2
assumption. The standard source bridges M1–M6 are bound in `sources.md`.

##### Exact statement and conventions

Fix either root theta of f(T)=T^2+T+9 in an algebraic closure of Q. Put
E=Q(theta), let O be its maximal ring of integers, and write
bar(theta)=-1-theta for conjugation. For EVERY beta in E*, suppose

1. N=Norm(E/Q) satisfies N(beta)=s^3 for some s in Q*;
2. for EVERY nonzero prime ideal R of O not dividing 3O,
   ord_R(beta) belongs to 3Z.

Then there exists EXACTLY ONE alpha in {1,9theta,3theta^2} for which
there exists gamma in E* such that

    beta=alpha*gamma^3.                                      (A)

Here ord_R(beta) is the exponent of R in the nonzero principal
FRACTIONAL ideal beta*O. It is an integer, allowed to be negative.
There is no integrality, sign, denominator, height or Fermat-domain
condition on beta. The rational valuation convention is v_p(p)=1.
The uniqueness asserted is that of alpha, with gamma existentially
quantified. The proof also establishes

    O=Z[theta], Disc(O)=-35, Cl(O) is cyclic of order 2,
    O*={1,-1}, P=(3,theta), Pbar=(3,theta+1),
    3O=P*Pbar, (theta)=P^2.

##### 1. Maximal order, discriminant and norm form

The discriminant of f is -35<0, so f has no rational root and is
irreducible of degree 2. Thus E is imaginary quadratic, of signature
(0,1), and its nontrivial automorphism sends theta to -1-theta.
Both roots are integral because f is monic in Z[T].

R0=Z[theta] is a full rank-2 integral order with basis (1,theta).
The traces are Tr(1)=2, Tr(theta)=-1 and, from theta^2=-theta-9,
Tr(theta^2)=-17. Consequently its trace discriminant is

    Disc(R0)=det([[2,-1],[-1,-17]])=-35.

By M2 the maximal order O is free of rank 2 over Z, contains R0 with
finite positive index m, and

    -35=m^2*Disc(O),               Disc(O) in Z.

As 35=5*7 is squarefree, m=1. This proves O=R0 and Disc(O)=-35
before any use of polynomial reduction to factor ideals.

For all a,b in Q, M1 or direct conjugate multiplication gives

    N(a+btheta)=(a+btheta)*(a+b*bar(theta))
               =a^2-a*b+9*b^2
               =(a-b/2)^2+35*b^2/4.                         (1)

It is strictly positive unless a=b=0. In particular N(theta)=9.
For a,b in Z it is an integer. For c in Q, N(c)=c^2.

The ring O is Dedekind by M3, applied to Z and the finite separable
extension E/Q. Its nonzero fractional ideals have unique prime-ideal
factorization with integer exponents; its ordinary ideal class group
is the quotient by principal fractional ideals.

##### 2. The primes above 2 and 3

Because O=Z[theta], M4 applies with the actual maximal order, with
no index-prime exception. Modulo 2 the polynomial is T^2+T+1,
which has no F2-root, hence is irreducible. Therefore (2) is prime,
with residue degree 2 and norm 4. There is NO ideal of norm 2:
such a quotient would be the field F2 and would give a prime of
residue degree 1 above 2, contradicting this complete factorization.

Modulo 3, f=T(T+1), with distinct linear factors. Thus precisely
the two nonzero primes above 3 are

    P=(3,theta),       Pbar=(3,theta+1),
    N(P)=N(Pbar)=3,    3O=P*Pbar.                            (2)

Conjugation interchanges these primes, since bar(theta)=-1-theta.
We have theta in P and theta not in Pbar: its residue at Pbar is -1.
The ideal norm of (theta) is N(theta)=9, by M5. Prime-ideal
factorization and multiplicativity of norms therefore imply

    (theta)=P^2,       (bar(theta))=Pbar^2.                  (3)

Indeed no prime above a rational prime different from 3 can divide
an integral ideal of norm 9, and Pbar does not divide (theta).

##### 3. Complete elementary class-group computation

Minkowski's theorem M6 applies to the proved degree 2, signature
(0,1) and maximal-order discriminant -35. EVERY ordinary ideal class
has a nonzero integral ideal a satisfying

    N(a) <= (2!/2^2)*(4/pi)*sqrt(35)
         = (2/pi)*sqrt(35) < (2/3)*6 = 4.                 (4)

The strict estimate uses only pi>3 and sqrt(35)<6. Since an integral
ideal norm is a positive integer, the only possibilities are 1,2,3.
Norm 1 gives O. Norm 2 is impossible by section 2. An ideal of norm
3 has quotient the field F3, so is a prime above 3; it is P or Pbar
by the complete factorization (2). Thus every class is one of

    [O], [P], [Pbar].

Equation (3) implies [P]^2=1. Equation (2) implies
[Pbar]=[P]^{-1}=[P]. There are at most two classes.

P is not principal. If P=(a+btheta), its containment in O forces
a,b in Z. Taking norms would give, by (1) and M5,

    3=(a-b/2)^2+35*b^2/4.

If b is nonzero, the right side is at least 35/4>3. If b=0,
the equality is a^2=3, impossible for integer a. Hence [P] is
nontrivial, and

    Cl(O)={1,[P]} is cyclic of order exactly 2.             (5)

This enumerates all possible bounded-norm ideals, not just one
prime above each rational prime. The cube map c -> c^3 on Cl(O)
is the identity and in particular has trivial kernel.

##### 4. Units and the three representatives

If epsilon is a unit of O, both its norm and the norm of its inverse
are positive integers whose product is 1. Thus N(epsilon)=1.
Write epsilon=a+btheta with a,b in Z. Formula (1) forces b=0,
since otherwise its norm is at least 35/4>1; then a=1 or -1.
Both values are units. Therefore

    O*={1,-1},

and each unit is its own cube.

Set alpha_0=1, alpha_1=9theta and alpha_2=3theta^2. Equations
(2)–(3) and N(theta)=9 give the entire ideal and norm table:

| alpha | Principal ideal | (ord_P(alpha),ord_Pbar(alpha)) | N(alpha) | Pair modulo 3 |
|---|---|---|---|---|
| 1 | O | (0,0) | 1=1^3 | (0,0) |
| 9theta | P^4*Pbar^2 | (4,2) | 9^2*9=729=9^3 | (1,2) |
| 3theta^2 | P^5*Pbar | (5,1) | 3^2*9^2=729=9^3 | (2,1) |

All three representatives have zero valuation at every prime not
above 3. The residue pairs are distinct and exhaust the solutions
of a+b=0 in (Z/3Z)^2.

##### 5. Existence for every fractional beta, and uniqueness

Let beta satisfy the exact hypotheses. Put

    a=ord_P(beta), b=ord_Pbar(beta),       a,b in Z.

The norm formula for fractional ideals in M5, and the residue
degrees 1 in (2), give

    a+b=v_3(N(beta))=3*v_3(s) in 3Z.                       (6)

This identity allows negative a, b and v_3(s). It is not a statement
about norms of integral ideals alone. Choose the unique alpha from
the table whose valuation pair is congruent to (a,b) modulo 3.
For delta=beta/alpha, equation (6) and the outside-3 hypothesis
show that ord_R(delta) is divisible by 3 at EVERY nonzero prime R.

Using unique fractional-ideal factorization M3, form the fractional
ideal

    I=product_R R^(ord_R(delta)/3).

Only finitely many exponents are nonzero; they are arbitrary integers.
Then I^3=(delta), so [I]^3=1 in Cl(O). By (5), [I]=1. Hence
I=(gamma_0) for some gamma_0 in E*. It follows that

    epsilon=delta/gamma_0^3

generates O. Thus epsilon and its inverse lie in O and epsilon is
a unit. Section 4 gives epsilon=1 or -1 and epsilon^3=epsilon.
Taking gamma=epsilon*gamma_0 proves beta=alpha*gamma^3.

Finally, if beta=alpha_i*gamma_i^3=alpha_j*gamma_j^3 with both
gamma_i,gamma_j nonzero, then alpha_i/alpha_j is a cube. Its
valuation at EACH prime must be divisible by 3. The table's distinct
residue pairs force i=j. This proves exactly the stated uniqueness.

For completeness, every displayed alpha*gamma^3 with gamma in E*
does satisfy both hypotheses: its norm is the cube of
Nroot(alpha)*N(gamma), with Nroot(alpha)=1,9,9, and all outside-3
valuations equal three times those of gamma. Thus the three classes
are attained, as well as exhaustive.

##### 6. Falsifiers and boundary cases

The preflight fixed the falsifier before this proof: a qualifying beta
outside the three classes, or two distinct representatives whose ratio
is a cube. The exact checks in the table test all three representatives
with gamma=1. Their role is supplementary; the universal conclusion
uses sections 1–5, not a finite absence of counterexamples.

**Norm hypothesis cannot be omitted.** beta=theta has every outside-3
valuation zero and N(beta)=9, which is not a rational cube since
v_3(9)=2. Its pair (2,0) is not any listed pair modulo 3, so it is
in none of the three classes. This is an actual counterexample to
the statement obtained by deleting the norm hypothesis.

**Outside-3 hypothesis cannot be omitted.** Put

    eta=(theta+2)/(1-theta).

The denominator is the conjugate of the numerator; both have norm
11 by (1), so eta is nonzero and N(eta)=1. Modulo 11,

    f(T)=(T+2)*(T-1).

These are distinct linear factors. With

    Q=(11,theta+2), Qbar=(11,theta-1),

M4 gives distinct norm-11 primes. Norms and membership give

    (theta+2)=Q, (1-theta)=Qbar, (eta)=Q*Qbar^(-1).

Hence ord_Q(eta)=1 and ord_Qbar(eta)=-1. All representatives alpha
are units at these primes, so none can have eta=alpha*gamma^3.
This is an actual counterexample to deletion of the outside-3
condition despite the cube norm.

**Fractional and signed cases are included.** For each representative,
gamma=1/3 gives beta=alpha/27, with pairs (-3,-3), (1,-1), (2,-2)
and respective norms 1/729,1,1. These satisfy the hypotheses even
when one or both valuations above 3 are negative. Taking gamma=1/2
gives beta=alpha/8 with valuation -3 at the inert prime (2), and
norm N(alpha)/64, also a rational cube. Taking gamma=-1 gives
beta=-alpha and illustrates why the unit -1 creates no fourth class.

beta=0 is outside the domain E*: its finite ideal valuations and the
argument with inverse elements would not be defined. No assertion of
integrality of gamma follows from A alone. For later use, the separate
elementary implication is valid: if gamma^3 is integral, then every
ord_R(gamma) is nonnegative, hence gamma is integral by M3, and its
coordinates in the proved maximal basis (1,theta) are integers.

##### 7. Dependencies, overlap and what this unlocks

```text
M1 norm/trace + M2 integral-order index
    -> O=Z[theta], Disc=-35, norm form
M3 fractional ideal factorization + M4 prime decomposition
    -> primes above 2 and 3, (theta)=P^2
M5 ideal norms + M6 Minkowski + norm form
    -> Cl(O)=C2 and O*={+1,-1}
these fixed-field facts + norm-cube + outside-3 valuation hypotheses
    -> A: unique class among {1,9theta,3theta^2}
A + separately proved rational-root transfer hypotheses
    -> T135 B [authored separately]
B + further sextic identities and twist analysis
    -> genus-2 transfer and possible exclusions [future obligations]
```

The closest completed T113 proof also used maximal orders, ideal norms
and Minkowski, but its field was quartic of discriminant 3024, with
trivial class group, and supported square-class descent. None of those
field-specific conclusions proves (5) or A. Only the general source
bridges are reused.

T112 identifies the same abstract quadratic field in a hypothetical
degree-(2,5) factorization of the Fermat septic, under primitivity and
the accepted local-profile assumptions. Its theorem does not compute
this cube-class kernel for every beta in E*. T134/C108 eliminates that
quadratic-factor branch; it is selection context, not a premise here.

Dahmen–Siksek Lemma 6.4, p.18, already uses these three representatives
for one beta attached to a primitive rational-root solution. A verifies
the fixed-field premise separately with broader beta quantifiers; it
is not a claim of new mathematics because of a different name or proof
style. T103 identified the source and a conditional transfer, rather
than accepting this section's proof. The earlier failed T104 field
arithmetic attempts concern labelled degree-7 fields and do not block
or support this degree-2 ideal argument.

A enables B once B proves its particular beta has cube norm and all
outside-3 valuations in 3Z. A alone excludes no rational root and proves
no integral solution impossible; it does not compute a genus-2 rational
point set or eliminate a twist. Those downstream implications are
conditional dependency inferences, not completed claims.

Ordinal assessment (1–5; higher cost/risk is worse): mathematical value 5,
tractability 5, verifiability 5, information gain 4, cost 1, epistemic
risk 1. These scores are judgments about this bounded premise, not
mathematical evidence. No concrete mathematical or source blocker was
found; independent semantic review remains the enclosing acceptance step.

### Transfer proof

#### T135 / C110 — rational-root transfer to the quadratic cube classes

Date: 2026-09-19. Author: root. Target: E1, complete working argument.
This proves the transfer underlying Dahmen–Siksek Lemmas 6.2–6.4, with an
additional exclusion of 7|x from accepted C77. It does not assume those lemmas.

##### 1. Exact statement and premises

For **every** x,y,z in Z and r in Q satisfying

    xyz != 0, gcd(|x|,|y|,|z|)=1, x^5+y^3=z^7,
    phi(r)=x^5/z^7,  phi(T)=15T^7-35T^6+21T^5,

put w=rz. Let E=Q(theta), theta^2+theta+9=0, and O its maximal order.
Then r is neither 0 nor 1, and

    3 does not divide z; 5 does not divide yz; 7 does not divide xy;
    v_3(r) in {-1,0,1}; v_5(r)>=0; 3w in Z;
    v_p(w)=0 for every rational prime p dividing z.

Here v_p(p)=1. Define

    A=z^2+wz-3w^2, B=-wz-w^2, beta=A+B theta.

The element beta is nonzero, its norm is a nonzero rational cube, and every
prime-ideal valuation ord_P(beta) outside 3O is divisible by 3. Consequently
there is a **unique** alpha in {1,9theta,3theta^2} such that

    beta=alpha (u+v theta)^3, u,v in Q, (u,v)!=(0,0).

If alpha=1, then w,u,v are integers and

    gcd(|z|,|w|)=gcd(|u|,|v|)=1.

Signs are unrestricted. Neither existence of r nor realization of all three
classes is asserted. Only alpha, not the coordinates, is claimed unique here.

Direct accepted local premises are C77 (T109, Q_7), C79 (T110, Q_5), C81
(T111, Q_3); their exact indices are pinned in input-pins.json. The only new
mathematical premise is C109, proved in field-proof.md. C108 and the source's
eventual rational-point census are not premises. In particular no global
factor-degree partition is substituted for a local factorization.

##### 2. Local restrictions and elementary valuations

The equation and primitivity imply pairwise coprimality: any prime dividing
two coordinates divides the third by the equation. Nonvanishing gives
eta=x^5/z^7 neither 0 nor 1. Since phi(0)=0 and phi(1)=1, r!=0,1, hence
w!=0,z. A rational root embeds into Q_p and gives a local linear factor.
Pairwise coprimality ensures each triple is primitive over Z_p.

If 3|z, the C81 S3 profile is the single irreducible degree 7 factor over
Q_3, a contradiction. If 5|y or 5|z, the C79 S2 and S3 profiles are,
respectively, (2,2,3) and (7), again without a linear factor. If 7|x or
7|y, C77 gives (5,2) and (3,4), respectively, also without a linear factor.
Thus all asserted exclusions at 3,5,7 hold.

Write t=v_3(r), an integer, and a=v_3(x)>=0. As 3 does not divide z,
v_3(eta)=5a>=0. The three terms of phi(r) have valuations

    1+7t, 6t, 1+5t.

For t<=-2, the first is the unique minimum and is negative, contradicting
v_3(eta)>=0. For t>=2, the third is the unique minimum and therefore
5a=1+5t, impossible modulo 5. This proves t in {-1,0,1}; no assertion
that each of these values occurs is needed.

Similarly, if t=v_5(r)<0, the three term valuations are

    1+7t, 1+6t, 5t.

The first is uniquely smallest (t<=-1) and negative. This contradicts
v_5(eta)=5v_5(x)>=0, since 5 does not divide z. Thus v_5(r)>=0.

##### 3. Denominators of w and local coprimality

Multiplying phi(r)=x^5/z^7 by z^7 gives

    15w^7-35zw^6+21z^2w^5-x^5=0.                         (1)

Write w=a/b in lowest terms with b>0. Multiplying (1) by b^7 and reducing
modulo b gives b|15a^7. Thus b|15, since gcd(a,b)=1. The established
v_5(r)>=0 and 5∤z imply v_5(w)>=0, removing the factor 5. Therefore b|3
and 3w is an integer.

Let p|z. We have p!=3, so w is p-integral. If v_p(w)>0, reducing (1)
modulo p forces p|x, violating pairwise coprimality. Hence v_p(w)=0.
It follows that at each p!=3, both z and w are p-integral and at least one
is a p-unit. This is the local coprimality used below; w need not yet be
an integer.

##### 4. The norm is a nonzero cube

Polynomial multiplication gives the identity

    phi(T)-1=(T-1)^3(15T^4+10T^3+6T^2+3T+1).

Using x^5-z^7=-y^3 and w=rz, its homogeneous form is

    (w-z)^3 Q(z,w)=-y^3,
    Q(z,w)=z^4+3z^3w+6z^2w^2+10zw^3+15w^4.

Conjugation is theta_bar=-1-theta; in particular theta*theta_bar=9 and
theta+theta_bar=-1. Expansion therefore gives

    N(A+Btheta)=A^2-AB+9B^2=Q(z,w).

For clarity, the coefficient rows in increasing powers of w are
A^2: (1,2,-5,-6,9), -AB: (0,1,2,-2,-3), and
9B^2: (0,0,9,18,9), summing to (1,3,6,10,15).
As w-z and y are nonzero, this proves

    N(beta)=(-y/(w-z))^3 != 0,                            (2)

so beta!=0. The exact control program supplements these displayed identities.

##### 5. Every valuation outside 3 is a multiple of 3

Fix a prime ideal P over a rational prime p!=3, and use integer-normalized
ord_P. Both beta and its conjugate are P-integral by Section 3 and O=Z[theta]
from C109. Suppose they both have positive P-valuation.

If p is neither 5 nor 7, then theta-theta_bar is a P-unit, since its square
is -35. The difference beta-beta_bar=B(theta-theta_bar) forces B=0 in
O/P, and then A=0 as well. But B=-w(z+w). If w=0 in that residue field,
local coprimality gives z!=0 and A=z^2!=0. Otherwise z=-w and
A=-3w^2!=0, since p!=3. Both alternatives contradict A=0. These residue
statements are valid for the rational p-integral z,w embedded in O_P.

The only remaining possibilities are p=5,7. In these cases y is a p-unit
by Section 2 and w-z is p-integral by Section 3. Formula (2) gives

    v_p(N(beta))=-3v_p(w-z)<=0.

If both beta and beta_bar had positive P-valuation, their product N(beta)
would have positive P-valuation and hence positive v_p, because
ord_P(q)=e(P/p)v_p(q) for rational q. This is a contradiction.

Thus min(ord_P(beta),ord_P(beta_bar))=0 for every P outside 3. Their sum
is ord_P(N(beta))=3 ord_P(-y/(w-z)), divisible by 3. Each nonnegative
summand is therefore divisible by 3. No resultant computation or assumption
on splitting at p=5,7 is needed for this universal step.

##### 6. Cube classes and the alpha=1 integrality conclusion

Sections 4–5 satisfy all hypotheses of C109, including nonvanishing and all
prime ideals outside 3. That theorem supplies the unique alpha and a gamma in
E* with beta=alpha gamma^3. The basis {1,theta} writes gamma=u+vtheta
uniquely with u,v rational and not both zero.

Now suppose alpha=1. If w is not integral, Section 3 implies v_3(w)=-1.
By C109, 3O=P Pbar, with P=(3,theta), Pbar=(3,theta+1), both unramified
of residue degree 1, and theta a Pbar-unit. Also z is a 3-unit.
The terms z^2,wz,-3w^2 of A have Pbar-valuations 0,-1,-1, so
ord_Pbar(A)>=-1 (including possible cancellation). The two terms of
B=-wz-w^2 have valuations -1,-2, giving ord_Pbar(Btheta)=-2.
Their sum beta therefore has ord_Pbar(beta)=-2, impossible for gamma^3.
Thus w is integral. Section 3 now yields gcd(|z|,|w|)=1.

Then A,B are integers and beta is in O. Since gamma^3=beta, gamma is
integral over O by the monic equation X^3-beta=0, hence lies in O (the
ring of integers is integrally closed). C109 gives O=Z[theta], so u,v
are integers. Equivalently every prime-ideal valuation of gamma is
nonnegative and O consists of these integral elements.

It remains to prove, not assume, gcd(|u|,|v|)=1. If a rational prime p
divides u and v, then gamma is in pO, so beta=gamma^3 is in p^3O.
The integral basis implies p^3 divides both A and B in Z. Modulo p,
B=-w(z+w)=0. If p|w, coprimality of z,w makes A=z^2 nonzero modulo p,
a contradiction. Hence w is a p-unit and z=-w modulo p, so
A=-3w^2 modulo p forces p=3. But now 27|B forces 27|(z+w), whereas

    A=z(z+w)-3w^2

has v_3(A)=1, contradicting 27|A. No prime divides both u and v.
This argument also covers u=0 or v=0, since gamma!=0.

##### 7. Boundaries and evidence scope

The nonzero assumptions protect eta!=0,1, w!=z, and (2). Primitive signed
solutions are pairwise coprime; positivity was never used. Primitivity cannot
be removed: the exact signed nonprimitive solution

    x=2*11^17*13^7, y=-3*11^28*13^12, z=11^12*13^5, r=2

has x^5/z^7=352, y^3/z^7=-351, phi(2)=352, and w=2z. Thus
v_11(w)>0 with 11|z; it violates the local coprimality conclusion.
The field-proof gives separate counterexamples to omitting its norm-cube or
outside-3 valuation hypotheses, including a norm-one element supported at 11.

This is a full universal working argument for C110 at E1, conditional only
on the stated accepted local profiles and the separately proved C109. Small
exact controls and semantic review do not constitute an independent second
universal proof, a genus-2 rational-point census, or an E3/E4/E5 result.
In particular this transfer alone excludes no rational-root branch and does
not establish or refute the Beal conjecture.

### Sources

#### T135 A — primary-source bindings

Checked 2026-09-19 by reading the unchanged local primary PDFs with
`pdftotext -layout` to stdout and recomputing their SHA-256 digests.
No new source download, source-file mutation or current-literature-status
claim was needed. T113's source record supplied initial locators; the
relevant primary passages themselves were read for this proof.

##### Primary archives and versions

**M — J. S. Milne, Algebraic Number Theory**, version 3.08,
2020-07-19, author course notes. The title page identifies this version
and date. Author URL: <https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
Local archive:

    artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf

SHA-256:

    de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b

There are 166 PDF pages; printed page p is one-based PDF page p+2.
The URL identifies the author's notes; this record binds the archived
v3.08 bytes, without asserting that the current URL serves those bytes.
The standard results used below are unconditional.

**D — Sander R. Dahmen and Samir Siksek, On the generalized Fermat
equation x^5+y^3=z^7**, July 2024, 28-page author working paper, as
labelled on its first page. Author URL:
<https://few.vu.nl/~sdn249/GFE357.pdf>.

    artifacts/m2/t103-putz-357-source-v1/GFE357.pdf
    SHA-256 8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6

    artifacts/m2/t103-putz-357-source-v1/GFE357.txt
    SHA-256 117c35c170cdd473e235079ecf6f9cfc73fbb098acb45f0916de155035700f20

Printed and one-based PDF page numbers coincide. The text file is the
existing derived extraction, not an independently authored mathematical
source. T103's `verification.md` records its original acquisition on
2026-09-09. This record asserts neither journal publication nor a latest
version. D supplies the target's provenance; its class-number assertion
or Lemma 6.4 conclusion is not a premise of the new proof.

##### Standard theorem statements and checked hypotheses

The following are paraphrases restricted to the scope actually used.
Every field-specific calculation is in `field-proof.md` and is not
supplied by these generic source theorems.

| Binding | Exact primary locator | Statement and application conditions |
|---|---|---|
| M1 | Norm/trace definitions and multiplicativity, printed p.31; Corollary 2.20, p.32 | If L/K is finite separable and sigma_1,...,sigma_n are all distinct K-embeddings into a sufficiently large field, then trace is their sum and norm their product, for every beta in L. The determinant definition implies N(beta*gamma)=N(beta)N(gamma) and N(c)=c^n for c in K. Apply with the explicitly irreducible quadratic E/Q; the two embeddings are identity and theta -> -1-theta. |
| M2 | Lemma 2.23, printed p.33; Remark 2.25, p.34; Proposition 2.29, p.35 | Changing the basis of a free finite-rank ring multiplies its trace discriminant by the square of the determinant. In a finite separable extension L of the fraction field of an integrally closed domain A, the integral closure is finite as an A-module when A is noetherian, and free of the field degree when A is a PID. Thus for a full-rank integral order R inside O_L, Disc(R)=[O_L:R]^2*Disc(O_L). Here A=Z is a PID, E/Q is separable of degree 2, and the monic relation makes Z[theta] an integral full-rank order. Its computed squarefree discriminant -35 forces the index to be 1. |
| M3 | Theorem 3.29, printed p.57; Theorem 3.20 and proof, p.53; ordinary class-group definition, p.54 | The integral closure of a Dedekind domain in a finite separable extension of its fraction field is Dedekind. The nonzero fractional ideals of a Dedekind domain form the free abelian group on its nonzero prime ideals; exponents are arbitrary integers with finite support. The ordinary ideal class group is this group modulo principal fractional ideals. Apply to Z inside E and its maximal order O. The fractional version, not merely the positive-exponent integral-ideal theorem, is essential in section 5. |
| M4 | Theorem 3.41, statement printed p.62, proof p.63 | Let A be Dedekind, K its fraction field, L/K finite separable, B its integral closure, and B=A[theta]. If the monic minimal polynomial factors modulo a nonzero prime p as product g_i^e_i with distinct monic irreducible g_i, then pB=product (p,g_i(theta))^e_i is the complete prime factorization, and the residue degree is deg(g_i). Here B=O=Z[theta] is established before reduction; f reduces to T^2+T+1 at 2, T(T+1) at 3, and (T+2)(T-1) at 11. |
| M5 | Ideal norm definition, printed p.68; Proposition 4.1(c), p.69; Proposition 4.2 and proof, pp.69–70 | For A Dedekind, L/Frac(A) finite separable and B its integral closure, the ideal norm is the homomorphism on fractional ideals defined by Norm(R)=p^f for R above p, where f is the residue degree. It agrees with the principal ideal generated by an element norm. For an integral nonzero ideal a of a number-field maximal order, its numerical norm is [O:a]; these positive norms multiply. Consequently, N((gamma))=abs(N_field(gamma)) for integral gamma, and for arbitrary gamma in the field, v_p(N_field(gamma))=sum_(R above p) f_R*ord_R(gamma). The latter fractional equality follows from the homomorphism, or by clearing an integer denominator. |
| M6 | Theorem 4.3, printed p.70; proof p.81, using Proposition 4.27, pp.80–81 | In a number field K of degree n with 2s nonreal embeddings and maximal-order discriminant Delta_K, every ordinary ideal class has a nonzero integral ideal a with N(a)<=(n!/n^n)*(4/pi)^s*sqrt(abs(Delta_K)). For E, the proved inputs are n=2, s=1 and Delta_E=-35. The exact theorem uses <=; the strict bound <4 is proved separately from pi>3 and sqrt(35)<6, not taken from the rounded table of constants. |

M3's proof of Theorem 3.20 explicitly writes a fractional ideal as a
quotient of integral ideals and subtracts their prime exponents. This
binds the negative-valuation use without an implicit integrality premise.
M5's Proposition 4.1(c) does not require a Galois hypothesis; part (b)
does, but part (b) is not the bridge being used. In this application E/Q
is quadratic anyway. M6 concerns ideals of the maximal order, not of
an arbitrary power order.

The positive-definite norm form, the impossibility of norm 3 for an
integer a+btheta, the units, the entire class group, the three actual
principal ideals, and the implication from [I]^3=1 to [I]=1 are proved
in the new field argument. None is inferred from an opaque class-group
output. Equality of principal fractional ideals implies a unit quotient
directly: epsilon*O=O gives epsilon and epsilon^(-1) in O.

##### Target passage, not a proof premise

D, Lemma 6.4, printed/PDF p.18, assumes that x,y,z are integers with
xyz nonzero, gcd(x,y,z)=1, x^5+y^3=z^7; that phi(T)-x^5/z^7 has a
rational root r, with phi(T)=15T^7-35T^6+21T^5; and sets w=rz.
The definitions on p.1 supply the signed integer, nontrivial and
primitive domain. The lemma asserts, for theta satisfying
theta^2+theta+9=0,

    z^2+w*z-3*w^2+(-w*z-w^2)*theta = alpha*(u+v*theta)^3,
    alpha in {1,9theta,3theta^2}, u,v in Q,

and, in the alpha=1 case, integrality of w and coprime integral u,v.
Its proof identifies the field discriminant as -35, asserts class
number 2, and uses the two primes above 3 and the three valuation
residue pairs. The text extraction loses conjugation bars in several
places; the new argument fixes its own unambiguous convention
Pbar=(3,theta+1) from the actual polynomial reduction and conjugation.
No claim about a source typo is made from the extraction.

T135 A isolates the purely fixed-field statement for every beta in E*,
assuming its cube norm and the outside-3 valuation divisibilities.
It proves the class group, units and representatives and also proves
uniqueness of the representative. Those arithmetic facts are not
assumed because D prints them. The separate T135 B must supply the
Fermat-domain-to-beta implication using its accepted local premises.

D's Lemmas 6.2–6.3, pp.17–18, are relevant target context for B;
their conclusions are not imported into A. Lemma 6.5 and later
genus-2 assertions, pp.18 onward, are outside this proof's conclusion.
In particular this record supplies no rank, basis, rational-point census,
twist exclusion, complete field enumeration, or rational-root exclusion.

##### Scope of reuse and source-side disposition

The nearest fixed-field proof read for comparison is
`artifacts/m2/t113-quartic-class-number-v1/proof-and-certificate.md`:
it proves maximal order and class number 1 in a different degree-4
field. Its standard source locators were useful; its field arithmetic
is not reused. The exact theorem in
`artifacts/m2/t112-quadratic-branch-reduction-v1/structure-proof.md`
identifies Q(sqrt(-35)) under a hypothetical degree-(2,5) factorization
and Fermat assumptions, rather than this unrestricted cube kernel.
T103's source identification and conditional transfer do not already
accept Lemma 6.4. These comparisons prevent a change of name or proof
style from being reported as a new mathematical result.

All necessary generic bridges were present in the pinned primary text;
no source-access blocker was found. This source binding is evidence for
the specified theorem applications, not independent reproduction of the
complete T135 universal proof and not an E3, E4 or E5 acceptance.

<a id="s136"></a>

## 136. Normalized sextic

Statements and finite conclusions

**C111.** Let h2(U,V)=13U^6-24U^5V+6U^4V^2-422U^3V^3+5649U^2V^4-4182UV^5+6493V^6. For EVERY integer U,V with at least one odd, h2(U,V) is 5 modulo8. For EVERY nonzero pair (U,V) in Q_2^2, h2(U,V) is not a square in Q_2. Consequently W^2=h2(U,V) has no Q_2 solution with (U,V)!=(0,0), including V=0.

**C112.** For EVERY signed x,y,z in Z and r in Q with xyz!=0,gcd(|x|,|y|,|z|)=1,x^5+y^3=z^7 and phi(r)=x^5/z^7,phi(T)=15T^7-35T^6+21T^5,put w=rz and beta=z^2+wz-3w^2+(-wz-w^2)theta in E=Q(theta),theta^2+theta+9=0. For EVERY i in{1,2,3} and u,v in Q not both0 with beta=alpha_i*(u+vtheta)^3,alpha=(1,9theta,3theta^2), one has v!=0 and i!=2. For remaining i=1,3, X=u/v and Y=((z+w)^2+3w^2)/(d_i*v^3),d=(1,9,3), satisfy Y^2=h_i(X,1), where h1(U,V)=U^6-6U^5V+69U^4V^2-38U^3V^3+6U^2V^4-240UV^5+1057V^6 and h3(U,V)=76U^6-240U^5V+5649U^4V^2-10538U^3V^3+5541U^2V^4-1320UV^5+79564V^6. Such a representation exists; when i=1, z,w,u,v are integers and gcd(|z|,|w|)=gcd(|u|,|v|)=1.

### Proof

#### T136 — normalized sextic maps and a dyadic exclusion

2026-09-19. Root's complete working arguments for C111/C112, target E1.
All arithmetic identities below are in Q[U,V] or Q[z,w]; finite controls
supplement them. No genus, smoothness, rank or rational-point census is
asserted or used.

##### 1. Fixed forms and exact statements

Use the following binary forms, homogeneous of degree 6:

    h1(U,V)=U^6-6U^5V+69U^4V^2-38U^3V^3+6U^2V^4-240UV^5+1057V^6,
    h2(U,V)=13U^6-24U^5V+6U^4V^2-422U^3V^3+5649U^2V^4-4182UV^5+6493V^6,
    h3(U,V)=76U^6-240U^5V+5649U^4V^2-10538U^3V^3+5541U^2V^4-1320UV^5+79564V^6.

**A / C111.** For EVERY pair U,V of integers with at least one odd,
h2(U,V) is congruent to 5 modulo 8. For EVERY (U,V) in Q_2^2 other
than (0,0), h2(U,V) is not a square in Q_2. Thus the equation
W^2=h2(U,V) has no Q_2 solution with (U,V)!=(0,0), including V=0.

**B / C112.** For EVERY signed x,y,z in Z and r in Q with

    xyz!=0, gcd(|x|,|y|,|z|)=1, x^5+y^3=z^7,
    phi(r)=x^5/z^7, phi(T)=15T^7-35T^6+21T^5,

put w=rz. Fix theta with theta^2+theta+9=0 in E=Q(theta), and write

    A=z^2+wz-3w^2, B=-wz-w^2, beta=A+Btheta,
    (alpha_1,alpha_2,alpha_3)=(1,9theta,3theta^2), (d_1,d_2,d_3)=(1,9,3).

For EVERY i in {1,2,3} and u,v in Q not both zero satisfying

    beta=alpha_i*(u+vtheta)^3,                              (1)

one has v!=0 and i!=2. For the remaining i=1,3, the coordinates

    X=u/v, S=(z+w)^2+3w^2, Y=S/(d_i*v^3)                  (2)

satisfy Y^2=h_i(X,1). At least one representation (1) exists. If i=1,
then z,w,u,v are integers with gcd(|z|,|w|)=gcd(|u|,|v|)=1.
No existence of an original solution or a rational root is asserted.
All signs and rational denominators are permitted.

A uses only the displayed arithmetic and elementary valuation properties
proved below. B uses A and accepted E1 C110, with C109's unit group also
used explicitly below to pass from an existential witness to every witness.
The exact C110 index and primary source archive are pinned in input-pins.json.

##### 2. The complete dyadic obstruction

An odd integer t satisfies t^2=1 mod8: writing t=2k+1 gives
t^2=4k(k+1)+1 and k(k+1) is even. Thus its fourth and sixth powers
are also 1 mod8. We now exhaust the three possible parity patterns.

* U odd, V even: all terms except 13U^6 vanish mod8. In particular
  6U^4V^2 is divisible by 24, and V^3 is divisible by 8. Hence h2=5 mod8.
* U even, V odd: reduction gives h2=5+U^2+2UV mod8. Write U=2k;
  U^2+2UV=4k(k+V) is divisible by 8 because V is odd.
* U,V both odd: their even powers are 1 mod8 and U^3V^3=UV,
  UV^5=UV mod8. Thus h2=5+6+1+5+2UV+2UV=17+4UV=5 mod8.

This proves the congruence for every integer pair in the stated domain.
The independent programs also enumerate exactly all 48 residue pairs
modulo 8 with at least one odd. Exhaustion of those classes is a check
on this congruence, not a search over rational points.

For a,b in Z_2 with at least one unit, reduction modulo 8 is a ring
homomorphism to Z/8Z. Choose integer representatives of their residues;
the polynomial evaluation has the same residue. The congruence just proved
therefore gives h2(a,b)=5 mod8 for every such 2-adic pair. In particular
it is a unit. Every square that is a unit in Q_2 is the square of a Z_2
unit, because 2v_2(q)=v_2(q^2)=0. Its odd residue square is 1 mod8.
Thus h2(a,b) cannot be a square, including zero.

Now take arbitrary U,V in Q_2, not both zero, and put
m=min(v_2(U),v_2(V)), with v_2(0)=+infinity. This minimum is a finite
integer. The pair a=2^(-m)U,b=2^(-m)V is in Z_2^2 with a unit coordinate.
Homogeneity gives

    h2(a,b)=2^(-6m)*h2(U,V).

If h2(U,V)=q^2, then h2(a,b)=(2^(-3m)q)^2, contradicting the unit
argument. This includes arbitrarily negative m and a zero coordinate.
For V=0 the normalized leading coefficient is h2(1,0)=13=5 mod8.
For U=0 the other chart gives h2(0,1)=6493=5 mod8. Thus neither affine
chart nor its point at infinity is omitted. The excluded pair (0,0)
would give the square 0, so its exclusion is essential. This proves A.

##### 3. All three coefficient identities and their normalization

From theta^2=-theta-9 and theta^3=9-8theta, expansion gives

    (u+vtheta)^3=F1+G1theta,
    F1=u^3-27uv^2+9v^3, G1=3u^2v-3uv^2-8v^3.

Multiplying by 9theta and 3theta^2=-27-3theta yields respectively

    F2=-81G1,              G2=9F1-9G1,
    F3=-27F1+27G1,         G3=-3F1-24G1.

Hence the complete coefficient rows are

    F2=-243u^2v+243uv^2+648v^3,
    G2=9u^3-27u^2v-216uv^2+153v^3,
    F3=-27u^3+81u^2v+648uv^2-459v^3,
    G3=-3u^3-72u^2v+153uv^2+165v^3.

These equalities hold for every rational u,v. The basis {1,theta} is
linearly independent over Q, so (1) implies A=F_i(u,v), B=G_i(u,v).
Put H_i=(F_i-G_i)^2+12G_i^2. Direct coefficient multiplication gives

    H1=h1, H2=81h2, H3=9h3, equivalently H_i=d_i^2*h_i.  (3)

For explicit audit, F_i-G_i and G_i have the following coefficient rows
in descending powers u^3,u^2v,uv^2,v^3:

| i | F_i-G_i | G_i |
|---|---|---|
| 1 | (1,-3,-24,17) | (0,3,-3,-8) |
| 2 | (-9,-216,459,495) | (9,-27,-216,153) |
| 3 | (-24,153,495,-624) | (-3,-72,153,165) |

Squaring the first row polynomial and adding twelve times the second
square gives the coefficients of h_i in Section 1 multiplied by 1,81,9,
respectively. Independently authored exact coefficient computations check
each coefficient of these identities, not merely values at a few points.

There is also a direct identity in the original rational z,w. Define S
as in (2). Then

    S-(A-B)=6w^2, S+(A-B)=2(z+w)^2, B=-w(z+w).

Multiplying the first two equalities proves

    S^2=(A-B)^2+12B^2.                                   (4)

Combining A=F_i,B=G_i with (3)–(4) gives

    S^2=H_i(u,v)=d_i^2*h_i(u,v).                          (5)

This is polynomial algebra; it does not postulate an embedding of
Q(theta) into Q(sqrt(-3)). The factors d_i are essential for the
normalized forms h_i. No division by v has yet occurred.

##### 4. All v=0 cases are excluded before using the affine map

C110 gives r!=0,1, hence w!=0,z, and 3 does not divide z. Suppose v=0
in (1). Then u!=0. The three coefficient rows specialize as follows.

For i=1, B=0 and F1=u^3. As B=-w(z+w) and w!=0, one gets w=-z.
Then A=-3z^2=u^3. But v_3(-3z^2)=1, whereas every nonzero rational
cube has 3-adic valuation divisible by 3. This is impossible.

For i=2, F2=0, so z^2+wz-3w^2=0, equivalently

    (2z+w)^2=13w^2.

Dividing by nonzero w^2 would make 13 a rational square. This is
impossible since its 13-adic valuation is 1.

For i=3, F3=-27u^3 and G3=-3u^3, hence A=9B. This gives
z^2+10zw+6w^2=0, equivalently

    (z+5w)^2=19w^2.

Dividing by w^2 would make 19 a rational square, contradicting its
19-adic valuation. All three cases are impossible, so v!=0. This is
an exclusion of the Fermat image at v=0, not an assertion that the
first sextic equation has no rational points at infinity.

##### 5. Eliminate class 2 and give the remaining maps

For i=2, (5) would give h2(u,v)=(S/9)^2. Embed Q into Q_2; the pair
(u,v) is nonzero, so A rules this out. This step could exclude class 2
even before v!=0; it loses no point in the chart transition.

For i=1 or 3, divide (5) by d_i^2*v^6, permitted by Section 4. Since
h_i is homogeneous of degree 6, the result is

    (S/(d_i*v^3))^2=h_i(u/v,1),

which is precisely (2). C110 supplies at least one representation (1)
and the stated integral coprimality properties for its witness when i=1.
To make the universal witness quantifier explicit, let gamma and gamma_0
give two representations with the same alpha. Their ratio rho satisfies
rho^3=1. Both rho and rho^(-1) are integral, being roots of X^3-1;
thus rho is a unit of the maximal order. C109 proves its unit group is
{1,-1}, so rho^3=1 forces rho=1. The same alpha therefore has the same
u,v coordinates; C110's alpha is also unique. All representations inherit
the integral coprimality assertion. Because all
representations obey the arguments, the conclusion is universal in u,v
and i, not merely true for a conveniently chosen representative. This
proves B. C110's unique alpha is now restricted to {1,3theta^2}; no
claim about existence or absence in either remaining class follows.

##### 6. Boundaries, primary provenance and evidence scope

The concrete normalized boundary h3(-2,1)=291600=540^2 has
H3(-2,1)=2624400=1620^2. Using the unscaled ordinate S/v^3 for the
normalized h3 equation therefore fails; division by 3 is required.
Similarly H2=81h2 requires division by 9, not by 81 or by 1. The
programs check exact identities, all three branches, signed and rational
inputs, omitted-residue and coefficient mutations and these scale factors.
The checker is separately authored without importing the producer's
Sympy derivation; its independent coefficient logic is documented.

The v=0 algebra alone does not exclude class1: z=3,w=-3,u=-3,v=0
gives A=-27,B=0=(coefficient of theta in u^3). This is not asserted
to extend to a primitive Fermat solution; it violates C110's 3∤z and
shows why that premise is used in Section 4.

The primitive-pair guard of A cannot be dropped from the mod8 statement:
(U,V)=(2,0) gives 13*64=0 mod8, though still nonsquare in Q_2. The
all-Q2 statement correctly handles it by scaling. At (0,0), h2=0 is a
square; that pair is excluded. Further residue lifting is unnecessary
because the universal reduction/scaling proof applies
to every pair, without a height or precision bound.

Primary provenance: Sander R. Dahmen and Samir Siksek, On the generalized
Fermat equation x^5+y^3=z^7, July2024 author working paper, archived
GFE357.pdf SHA256 8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6.
Lemma6.5 starts on printed/PDF p18 and its proof continues on p19. The
actual page gives the F/G rows and H2=3^4*h2,H3=3^2*h3. Its subsequent
common unscaled ordinate does not satisfy those normalized equations for
classes2/3; equations (2)–(5) explicitly supply the needed factors. This
is a check of the displayed mathematics, not a claim about latest version
or publication status. The complete source Lemma6.5 also excludes class3
using a separate rational-point census; that assertion is not a premise
and is not accepted by this task.

Direct evidence: C111 has the elementary proof in Section 2, and C112
uses C111 plus C110 with the same signed, nonzero, primitive domain, and
C109's unit group to make coordinate-witness uniqueness explicit.
Target E1 is a full working proof with semantic review. The supplemental
independent finite checks are not a second proof of the entire universal
statements. No E3, formal-kernel, E4/E5, full point census, rational-root
exclusion, all-(3,5,7) classification or Beal conclusion is asserted.

<a id="s137"></a>

## 137. Third sextic nontorsion

Statements and finite conclusions

**C113.** Let f(X)=76X^6-240X^5+5649X^4-10538X^3+5541X^2-1320X+79564. The polynomial is squarefree, the smooth projective model C of Y^2=f(X) has genus2, and Pplus=(-2,540),Pminus=(-2,-540) are rational points. For D=[Pplus-Pminus] in J(Q)=Pic^0(C)(Q), nD!=0 for EVERY integer n!=0; consequently rank J(Q)>=1.

**C114.** For EVERY signed x,y,z in Z and r,u,v in Q with xyz!=0,gcd(|x|,|y|,|z|)=1,x^5+y^3=z^7,phi(r)=x^5/z^7,phi(T)=15T^7-35T^6+21T^5,w=rz,theta^2+theta+9=0,(u,v)!=(0,0), and z^2+wz-3w^2+(-wz-w^2)theta=3theta^2*(u+vtheta)^3, one has v!=0 and u/v!=-2. Thus the known affine points (-2,+/-540) on the third normalized sextic cannot be images of these class3 representations; no point-set completeness is asserted.

**C115.** Let C be the smooth projective model over Q of Y^2=76X^6-240X^5+5649X^4-10538X^3+5541X^2-1320X+79564 and J=Pic^0(C). EVERY torsion element of J(Q) is zero; equivalently J(Q)_tors={0}.

### Proof

#### T137 — rational torsion, a non-torsion divisor, and the Fermat endpoint

2026-09-19. Precise working proof, target E1. Finite controls are independently
computed; the universal conclusions also use the geometric and reduction
theorems identified in `sources.md`. No formal-kernel or E3 claim is made.

##### 1. Statements and dependency order

Fix

    f(X) = 76X^6 - 240X^5 + 5649X^4 - 10538X^3
           + 5541X^2 - 1320X + 79564.

Let C be the smooth projective model of Y²=f(X) over Q and J its Jacobian.
The geometric construction and its good reductions are established in Section 2,
independently of either of the following conclusions.

**C115.** The rational torsion subgroup J(Q)_tors is {0}.

**C113.** f is squarefree and C has genus 2. Its distinct rational points P+=(-2,540) and
P-=(-2,-540) define D=[P+−P-] in J(Q), and for EVERY integer n≠0,
nD≠0. Consequently rank J(Q)≥1. C113 uses C115; the proof of C115 does
not use C113 as a premise. Neither statement asserts an upper bound on rank.

**C114.** For EVERY x,y,z in Z with xyz≠0, gcd(x,y,z)=1 and
x^5+y³=z^7, EVERY rational root r of

    phi(T) - x^5/z^7, where phi(T)=15T^7-35T^6+21T^5,

and EVERY u,v in Q, not both zero, satisfying the third-class representation

    w=rz, theta²+theta+9=0, beta=A+B*theta=3theta²*(u+v*theta)³,
    A=z²+wz-3w², B=-wz-w², u,v in Q,

one has v≠0 and u/v≠-2. C112 applies to each such representation.
Only C110 and C112 are accepted lab premises
for this companion; it does not use the torsion or rank statements.
All signs and arbitrary rational denominators in u,v are allowed.

##### 2. Smooth projective model and good reduction

The canonical certificate provides explicit rational polynomials s,t with
s*f+t*f'=1. The independent checker multiplies these polynomials exactly,
and also computes gcd(f,f')=1 independently over Q. Thus f is squarefree.
Its leading coefficient is 76≠0 and its degree is 6.

Use the two affine charts

    y²=f(x),             v²=t^6*f(1/t),
    t=1/x,               v=y/x³.

They give a double cover of P¹ with six simple geometric branch points,
all finite, and no branch at infinity. Riemann–Hurwitz gives genus 2.
Equivalently this is Stoll, Definition 2.2 and pp.5–6, applied with g=2.
At infinity t=0 the equation is v²=76, so there are two geometric points
at infinity, neither Q-rational since 76 is not a rational square.
The cover is geometrically integral: a squarefree sextic with simple zeros
cannot be a square in the geometric rational function field.

For each odd prime p with 76 a p-adic unit and gcd(f mod p,f' mod p)=1,
the same charts over Z_p give a smooth projective model. Indeed both chart
rings are free of rank 2 over their base affine chart rings, and glue to a
finite flat double cover of P¹ over Z_p. Finite over a projective scheme
is projective. On the finite chart, a geometric singularity would force
y=0 and f=f'=0, impossible. On the infinity chart at t=0, v²=76≠0,
so 2v is a unit in the fibre. Generic and special fibres are geometrically
integral by the same simple-zero argument. This proves smoothness of the
flat finite-presentation family and supplies good reduction. See Stoll
Definition 3.10 p.14 for the squarefree-model criterion.

In particular the checked reductions at 11 and 23 have leading coefficients
10 and 7, degree 6, and gcd degree 0. The rational point P+ checked below
is also an integral section. The relative Jacobian is an abelian scheme,
with generic fibre J and special fibre Jac(C mod p), by Milne, Jacobian
Varieties, Theorem 8.1 pp.27–28 (also Corollary 12.3 proof, p.39).
Thus the good reductions needed for the torsion theorem really are
reductions of J, not merely two unrelated finite groups.

The finite counting scope is every odd prime p≤43 satisfying this
sufficient criterion. Primes 3,5,7 have nonconstant gcds of degrees 6,3,4.
At 19 the polynomial has degree 5 and gcd degree 0: this prime is omitted
because the chosen sextic counting contract requires the leading unit.
Its omission makes no assertion of bad reduction at 19.

##### 3. Exact counts and the Jacobian-order bridge

For each eligible p choose the least positive nonsquare d mod p and use
Fp²=Fp[a]/(a²-d). Irreducibility gives a field of exactly p² elements.
For K=Fp or Fp² the complete count is

    #C(K) = sum over x in K of #{y in K: y²=f(x)} + #{v in K: v²=76}.

Zero has one square root; a nonzero square has two; a nonsquare has none.
The final summand counts precisely the infinity chart's missing fibre.
The Sage producer enumerates every x and tests square fibres. The independent
integer checker enumerates every y² into frequency dictionaries, evaluates
f on every x, and adds those frequencies. It uses pair arithmetic over Fp²,
without Sage or producer imports. Tiny direct (x,y) enumerations test both
implementations, and the checker rejects mutations of counts, infinity,
field, curve, squarefreeness, point and prime coverage data.

Write N1=#C(Fp) and N2=#C(Fp²). For a smooth projective geometrically
integral curve of genus 2, its zeta numerator is

    P(T)=1-a1*T+a2*T²-p*a1*T³+p²*T^4,
    a1=p+1-N1,
    a2=(N1²+N2)/2-(p+1)*N1+p.

The reciprocal form and coefficient equations are Lombardo, Chapter 2,
Theorem 6.1 p.48 and Remark 6.3/Example 6.4 p.49. The identity
#J(Fp)=P(1) is Remark 6.6 p.50; the same Frobenius interpretation is
Milne JV Theorem 11.1 and AV Theorem 19.1. Substitution therefore yields

    #J(Fp) = (N1²+N2)/2 - p.

This formula is used only after the smooth projective genus-2 hypotheses
have been proved. It does not require a rational infinity or an odd-degree
model. The independently checked finite rows are:

| p | d | N1 | N2 | infinity over Fp | infinity over Fp² | #J(Fp) |
|---|---|---|---|---|---|---|
| 11 | 2 | 12 | 112 | 0 | 2 | 117 |
| 13 | 2 | 14 | 172 | 0 | 2 | 171 |
| 17 | 3 | 18 | 340 | 2 | 2 | 315 |
| 23 | 5 | 24 | 462 | 0 | 2 | 496 |
| 29 | 2 | 30 | 862 | 0 | 2 | 852 |
| 31 | 3 | 32 | 990 | 2 | 2 | 976 |
| 37 | 2 | 38 | 1510 | 0 | 2 | 1440 |
| 41 | 3 | 42 | 1846 | 0 | 2 | 1764 |
| 43 | 2 | 44 | 1990 | 0 | 2 | 1920 |

Only the rows at 11 and 23 are necessary in the universal proof below.
The other rows provide the declared finite scope, not a rational point census.

##### 4. C115: every rational torsion element is zero

For an abelian variety over Q_p with good reduction, reduction is injective
on torsion of order prime to p: Clark, arXiv:math/0407264v2, Section 2.1
p.6, with formal-kernel justification in Section 2.2 pp.6–7. The theorem
is for general abelian varieties, so applies to this two-dimensional J.
The rational points inject into the Q_p-points by field extension.

Suppose a nonzero rational torsion element existed. Its finite cyclic subgroup
contains an element T of exact prime order ell. If ell differs from both
11 and 23, the two injective reductions and Lagrange's theorem would give

    ell | 117=3²*13 and ell | 496=2^4*31,

impossible since their gcd is 1. If ell=11, reduction at 23 instead gives
11|496, false. If ell=23, reduction at 11 gives 23|117, also false.
These cases exhaust all prime orders. Hence J(Q)_tors={0}, proving C115.
No injection on p-primary torsion at p was used. No prior finite-generation
or torsion-finiteness assertion is needed for this argument.

##### 5. C113: nonzero and non-torsion divisor

Exact substitution gives f(-2)=291600=540². Thus P+ and P- are distinct
rational points on the smooth curve in characteristic zero. For a smooth
projective curve of positive genus with a rational base point, the map
P↦[P-P-] into J is a closed immersion (Milne JV Proposition 2.3, p.7).
It follows that [P+-P-]≠0. Equivalently, a principal divisor P+-P-
would give a rational function with a single simple pole, a degree-one map
to P¹, which would force genus 0, contradicting Section 2.

C115 now implies nD≠0 for every nonzero integer n: otherwise D would
be a nonzero torsion element. The embedding Z→J(Q), n↦nD, proves
rank J(Q)≥1. It also gives dim_Q(J(Q) tensor Q)≥1 without invoking finite
generation; Milne AV Remark 20.11 supplies the usual Mordell–Weil context.
No rank upper bound or finite-index generator conclusion is asserted.

##### 6. C114: the known endpoint cannot come from a primitive solution

Take any tuple and representation in Section 1. C112 gives v≠0. For
alpha=3theta² its cubic coefficient forms are

    F3(u,v)=-27u³+81u²v+648uv²-459v³,
    G3(u,v)=-3u³-72u²v+153uv²+165v³.

These are the C112 forms A=F3 and B=G3. If u/v=-2, then u=-2v and
direct substitution yields F3=-1215v³ and G3=-405v³. Hence A=3B.
The defining expressions for A,B give

    0=A-3B=z²+4wz=z*(z+4w).

Since z≠0, z=-4w and r=w/z=-1/4. In particular w≠0; no division by
a potentially zero variable has been made. Direct rational evaluation gives

    phi(-1/4)=-491/16384,
    phi(-1/4)-1=-16875/16384=-3³*5^4/2^14.

On the other hand the root condition and x^5+y³=z^7 imply

    phi(r)-1=-y³/z^7.

C110 gives 5∤z, so the 5-adic valuation on the right is 3*v5(y), a
multiple of 3. The displayed nonzero rational number on the left has
5-adic valuation 4. This contradiction proves u/v≠-2. It applies to
all signed primitive tuples and all rational u,v in the class, without
an integrality premise for these cubic coordinates. There is no 3-adic
contradiction and no replacement of r=-1/4 by r=-4.

##### 7. Meaning and limits

The proofs establish three exact working claims, accepted at E1 only after
full semantic review and canonical certificate verification. Finite arithmetic
alone proves neither universal non-torsion nor the descent statement. No
assertion in Dahmen–Siksek Lemma 6.5 about rank 1 or Chabauty is used here.
There is no GRH assumption. Rank≤1, rational-point completeness and exclusion
of the remaining third class remain unproved in this package. In particular,
the two displayed rational points and their exclusion from the Fermat image
are not a proof that this image is empty. The first cube class also remains.

### Sources

#### T137 — primary-source memo for the third sextic

Checked live on 2026-09-19. Author: delegated source researcher. Scope: the
geometric, finite-field and torsion bridges for the fixed curve below. This memo
does not certify the producer's finite counts or assert a rank upper bound.
All numbered source statements below are mathematical paraphrases; the subsequent
applications are explicitly identified as deductions. PDF page numbers are
one-based and coincide with the printed page numbers in the archived copies.

\[
f(X)=76X^6-240X^5+5649X^4-10538X^3+5541X^2-1320X+79564,
\quad P_\pm=(-2,\pm540),\quad D=[P_+-P_-].
\]

##### 1. Bibliography, versions, exact locators and scope

**S1. Michael Stoll, _Arithmetic of Hyperelliptic Curves_, University of
Bayreuth, Summer Semester 2019; screen version 8 July 2020, 16:23.**
[Author-hosted PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf).
Archived as `references/stoll-arithmetic-hyperelliptic-2020.pdf`, 46 pages.
Status: author's course notes, with the displayed version pinned; no journal
publication assertion is made. No accompanying code/data are needed or identified
in the cited sections.

Relevant source statements and assumptions:

- Section 1, p.2: for squarefree integral `f` of degree `2g+1` or `2g+2`,
  completing `y²=f(x)` gives a smooth projective curve of genus `g`.
- Definition 2.2, p.5, and discussion p.6: over a field of characteristic
  different from 2, the binary form `F` must have degree `2g+2` and no repeated
  geometric factors. The model is in weighted projective space with weights
  `(1,g+1,1)`, and has charts `y²=F(x,1)` and `v²=F(1,t)`.
  At infinity, the equation is `v²=f_(2g+2)`.
- Definition 3.10 and following paragraph, p.14: an integral binary form with
  squarefree reduction at an odd prime gives good reduction; the reduced curve
  has the same genus. This passage uses a convention attached to the displayed
  equation. Here only its sufficient good-reduction direction is used.

No positivity, primitive integer tuple, rational infinity, monicity, or odd-degree
assumption is imposed by these selected statements. In this memo fields are
perfect (`Q`, `F_p`, and `F_(p²)`), so polynomial squarefreeness and geometric
squarefreeness agree.

**S2. J. S. Milne, _Jacobian Varieties_, Chapter VII of _Arithmetic geometry_
(Storrs, Conn., 1984), Springer, New York, 1986, pp.167–212; corrected author
version dated 12 June 2021.**
[Author PDF](https://www.jmilne.org/math/xnotes/JVs.pdf),
[author version page](https://www.jmilne.org/math/xnotes/JVs.html).
Archived as `references/milne-jacobian-varieties.pdf`, 50 pages.
Status: author revision of the published chapter; the PDF cover identifies the
original publication and says theorem numbering is unchanged. The cited PDF
page numbers are those of the revision, not original book pagination. No code/data
are required or advertised for these statements.

Relevant source statements and assumptions:

- Theorem 1.1, p.2: the Jacobian represents the degree-zero Picard functor when
  the curve has the relevant section. For `C(k)≠∅`, `J(k)=Pic⁰(C)`.
- Section 2, p.6, assumes a complete nonsingular curve with `g>0` and fixes
  `Q∈C(k)`. Proposition 2.3, p.7: the map `P↦[P−Q]` is a closed immersion.
  Its proof explicitly excludes `[P−Q]=0` for distinct points.
- Theorem 8.1, p.27, and its continuation p.28: for a projective flat family
  with integral curve fibres, the Jacobian construction commutes with base
  change; a smooth family has an abelian scheme as Jacobian. Corollary 12.3,
  proof p.39, explicitly applies this to good reduction of a curve over a DVR.
- Theorem 11.1, p.35: for a complete nonsingular curve over `F_q` of genus `g`,
  if `α_i` are its Jacobian's `2g` Frobenius roots, then
  `#C(F_q)=1+q−Σα_i`.

**S3. J. S. Milne, _Abelian Varieties_, Chapter V of _Arithmetic geometry_
(Storrs, Conn., 1984), Springer, New York, 1986, pp.103–150; corrected author
version dated 2 January 2022.**
[Author PDF](https://www.jmilne.org/math/xnotes/AVs.pdf),
[author version page](https://www.jmilne.org/math/xnotes/AVs.html).
Archived as `references/milne-abelian-varieties.pdf`, 49 pages.
Status: author revision of the published chapter; original publication and
unchanged numbering are identified on its cover. No code/data are needed or
identified for the selected statements.

Relevant source statements and assumptions:

- Section 19, Theorem 19.1, pp.40–41, applies to an arbitrary `g`-dimensional
  abelian variety over `F_q`. For its Frobenius roots `α_1,…,α_(2g)`,
  `#A(F_(q^m))=∏(1−α_i^m)` for every `m≥1`, and every complex absolute value
  of an `α_i` is `sqrt(q)`. These are proved results, not an assumed Riemann
  hypothesis or GRH.
- Proposition 20.7, p.44: for an abelian scheme of relative dimension `g`,
  multiplication by `n` has finite flat kernel of order `n^(2g)`; this kernel
  is étale if `n` is invertible on the base.
- Remark 20.11, p.45, gives the Mordell–Weil conclusion: `A(k)` is finitely
  generated for every abelian variety over a number field `k`.

**S4. Pete L. Clark, _Bounds for torsion on abelian varieties with integral
moduli_, arXiv:math/0407264v2, 18 July 2004.**
[Versioned record](https://arxiv.org/abs/math/0407264v2),
[versioned PDF](https://arxiv.org/pdf/math/0407264v2),
[persistent DOI](https://doi.org/10.48550/arXiv.math/0407264).
Archived as `references/clark-torsion-integral-moduli-2004v2.pdf`, 16 pages;
the versioned metadata HTML is archived too.
Status used here: the specified author preprint. The inspected arXiv record gives
v1 on 15 July and v2 on 18 July 2004 and no journal-reference field; this does
not assert absence of a later publication. TeX source is available from the
arXiv record. No code/data are needed or identified for the selected argument.

Relevant source statement: Section 2.1, first paragraph, p.6, considers an
arbitrary `d`-dimensional abelian variety `A/K` over a non-Archimedean local
field with residue field `F_q` of characteristic `p`. Under **good reduction**,
the map from `A(K)` torsion of order prime to `p` into the corresponding
prime-to-`p` torsion of the reduction is injective. This includes every abelian
variety over `Q_p`, in particular a genus-2 Jacobian; it is not restricted to
elliptic curves. Section 2.2, pp.6–7, identifies the reduction kernel with a
formal group; Proposition 7's proof states that multiplication by every integer
prime to `p` is an automorphism of that kernel. The stronger potentially-good
reduction bounds and the numerical `p`-primary bound of Proposition 7 are not
used.

**S5. Davide Lombardo, _Abelian varieties_, notes for the Luxembourg Summer
School on Galois representations, 3–7 July 2018.**
[Author-hosted copy](https://people.dm.unipi.it/lombardo/Teaching/VarietaAbeliane1718/Notes.pdf).
Archived as `references/lombardo-abelian-varieties-author-notes.pdf`, **72 pages**.
Status: author-hosted lecture notes. The cover gives the course dates; no separate
revision date is asserted. The 70-page copy on the school's website has different
pagination; all locators here refer to the archived 72-page copy. No journal
status or current completeness of computational methods is inferred. No companion
code/data are needed or identified for these facts.

Relevant statements in **Chapter 2** (the chapter is essential, because section
numbers recur):

- Theorem 6.1, p.48: for a smooth projective curve over `F_q`, its zeta function
  is `P_C(t)/((1−t)(1−qt))`, with degree-`2g` numerator over `Z`.
- Remark 6.3, p.49: if `P_C(t)=Σb_i t^i`, then `b_(g+i)=q^i b_(g−i)`.
  Example 6.4 on the same page writes the genus-2 numerator as
  `1−a_1 t+a_2 t²−q a_1 t³+q² t⁴` and obtains
  `a_1=q+1−N_1`, `a_2=(N_1²+N_2)/2−(q+1)N_1+q` by expansion.
- Remark 6.6, p.50: `#Jac(C)(F_q)=P_C(1)`.

We apply these only to smooth projective **geometrically integral** genus-2
curves. The geometric-integrality condition avoids interpreting the abbreviated
word “curve” to include disconnected curves.

##### 2. Deductions and exact application contract

These are deductions from the preceding sources, not additional quotations or
source claims about the fixed sextic's output data.

**Geometry and the two selected primes.** Homogenize to
`F(X,Z)=Z⁶ f(X/Z)` and use weights `(1,3,1)`. If `gcd(f,f′)=1` over `Q`,
S1 gives a smooth projective geometrically integral genus-2 curve. Explicitly,
the two charts are

\[
y^2=f(x),\qquad v^2=t^6 f(1/t),\qquad t=1/x,\quad v=y/x^3.
\]

For `p=11` and `p=23`, the leading coefficient `76` reduces to `10` and `7`,
respectively. Thus it is a unit and the reduction retains degree 6. The remaining
finite premise is `gcd(f mod p,f′ mod p)=1`. Under that premise both charts are
smooth in the special fibre: on the affine chart a singular point would require
`y=0=f=f′`; at `t=0` one has `v²=76≠0`, so the derivative `2v` is nonzero.
The monic quadratic equations make the chart rings free of rank 2 over the
coordinate rings of the two charts of `P¹_(Z_p)`. They glue to a finite flat
double cover, hence a projective model. Generic and special fibres are
geometrically integral because their squarefree sextics are not rational-function
squares. This supplies the smooth projective family required by S2, §8; its
relative Jacobian is an abelian scheme with special fibre `Jac(C mod p)`.

There are two geometric infinity points. Over `Q` they require `sqrt(76)=2sqrt(19)`
and are not rational. For each selected `p`, count exactly the solutions of
`v²=76` in the finite field being used. Over `F_(p²)` both infinity points are
rational. Omitting `p=19` because the leading coefficient vanishes is a choice
of counting/model scope; it does **not** prove bad reduction there.

**Jacobian cardinality from the complete curve counts.** Set
`N_m=#C(F_(q^m))`, including infinity. S5 gives

\[
\begin{aligned}
\#J(\mathbf F_q)
 &=1+q^2-(q+1)a_1+a_2\\
 &=1+q^2-(q+1)(q+1-N_1)
   +\frac{N_1^2+N_2}{2}-(q+1)N_1+q\\
 &=\boxed{\frac{N_1^2+N_2}{2}-q}.
\end{aligned}
\]

S2 Theorem 11.1 and S3 Theorem 19.1 identify the same roots and provide the
Frobenius interpretation. The reciprocal-coefficient input is explicitly located
in S5; it is not being inferred from the two counts alone. This formula requires
genus 2 and the smooth projective counts. It makes no assumption about a rational
infinity, odd-degree model, or a selected rational base point.

**Trivial rational torsion, conditional on the canonical count certificates.**
Suppose the independent finite verification establishes good reduction at 11
and 23 and

\[
\#J(\mathbf F_{11})=117=3^2\cdot13,\qquad
\#J(\mathbf F_{23})=496=2^4\cdot31.
\]

If any nonzero rational torsion element existed, its cyclic subgroup would
contain an element `T` of exact prime order `ℓ`. If `ℓ≠11`, S4 at 11 forces
`ℓ|117`, so `ℓ∈{3,13}`; reduction at 23 then contradicts `ℓ∤496`.
If `ℓ=11`, use reduction at 23 and `11∤496`. These alternatives exhaust all
primes, including 23. Hence `J(Q)_tors={0}`. Equivalently, the exceptional residue
characteristics satisfy `11∤496` and `23∤117` in addition to `gcd(117,496)=1`.
This proof needs only single prime-order elements, not finite generation or an
a priori finite torsion group. It uses only prime-to-residue-characteristic
injection, not an unmentioned assertion about the `p`-primary part.

**Nonzero divisor class and rank.** The finite verification must establish
`f(−2)=540²`. Then `P_+` and `P_-` are distinct rational points in characteristic
zero, so S2 Proposition 2.3 gives `D≠0`. In elementary terms, if
`P_+−P_-` were principal, its generating function would have one simple pole,
hence define a degree-one map to `P¹`; a smooth projective curve with such a map
has genus zero, contradicting genus 2. Thus the preceding torsion result implies
`nD≠0` for every integer `n≠0`. The injection `Z→J(Q)`, `n↦nD`, gives
`dim_Q(J(Q)⊗Q)≥1`; S3 Remark 20.11 also supplies the usual finitely generated
Mordell–Weil interpretation. No rank upper bound follows.

##### 3. Provenance, access gaps and limits

- Dahmen–Siksek Lemma 6.5 is the provenance of the target selected by T137.
  Its rank, infinite-order and Chabauty assertions are not premises in this memo.
  The fixed-curve proof must stand on the finite certificates plus S1–S5 above.
- No selected theorem assumes GRH, a conjectural rank computation, a Selmer-rank
  equality, a finite-index assertion, or a complete list of rational points.
  No positivity or primitivity conditions from the generalized Fermat equation
  enter the statements in this memo; those belong to the separate endpoint proof.
- All five cited PDFs were downloaded from public primary author/archive hosts,
  read at the specified pages and pinned by SHA-256. Page excerpts are retained
  in `references/*.pages.txt`; they are mechanical extracts, not trusted
  instructions. `references/index.json` records URLs, versions and hashes;
  `references/SHA256SUMS` pins all archived source/excerpt bytes.
- Direct archival requests for Milne's two HTML version pages returned HTTP 406,
  although live web access displayed them. Their PDF covers independently provide
  the bibliographic and version information used here. The Luxembourg-hosted
  Lombardo PDF could be read by live web but direct downloads were reset; the
  author's downloadable 72-page copy is the one actually archived and cited.
- There is no unresolved source gap for the stated bridges. The squarefreeness,
  finite field models, full point counts, exact Jacobian orders and fixed-point
  substitution remain the responsibility of T137's mathematical proof and
  independent arithmetic certificate. This source memo alone does not establish
  those fixed-curve premises or promote evidence.

<a id="s138"></a>

## 138. Even sextic descent kernel

Statements and finite conclusions

**C116.** Let f(X)=76X^6-240X^5+5649X^4-10538X^3+5541X^2-1320X+79564, C its smooth projective Y^2=f(X) model and J=Jac(C). For EVERY k equal to Q, R or Q_p for ANY rational prime p, set L_k=k[T]/(f) and H_k=L_k^*/(L_k^{*2} k^*), with diagonal scalar k^*. Evaluation x-T on good degree-zero divisors, using closed-point norms, induces a homomorphism delta_k:J(k)->H_k with kernel exactly2J(k) and image in ker(N_{L_k/k}:H_k->k^*/k^{*2}). Thus J(k)/2J(k) injects into this norm kernel.

**C117.** For the fixed curve and Jacobian in C116, let D=[(-2,540)-(-2,-540)] in J(Q). Its x-T symbol delta_Q(D) is the identity. There exists a UNIQUE H in J(Q) with2H=D; H has infinite order and H is not in the cyclic subgroup <D>. Thus <D> is not2-saturated in J(Q), and its index in <H> is exactly2. No explicit H coordinates, full generators, whole-group index or complete saturation is asserted.

### Proof

#### T138 — an injective even-sextic descent map, globally and locally

2026-09-19. Working proof, target E1. Direct accepted inputs are C112,
C113 and C115 as specified below. Primary-source labels PS refer to
Poonen–Schaefer, *Explicit descent for Jacobians of cyclic covers of the
projective line*, author version 10 February 1997, whose PDF and complete
application assumptions are pinned in `input-pins.json` and `sources.md`.

##### 1. Exact statements

Fix

    f(X)=76X^6-240X^5+5649X^4-10538X^3+5541X²-1320X+79564.

Let C/Q be its smooth projective Y²=f(X) model and J=Jac(C). For EVERY
field k in the set {Q,R} union {Q_l: l a rational prime}, put C_k=C×_Q k,
L_k=k[T]/(f(T)), and

    H_k=L_k* / (L_k*² · k*),
    H_N,k=ker(N:H_k -> k*/k*²).

The scalars k* are embedded diagonally. The algebra norm N=N_{L_k/k}
induces the displayed map: the norm of a square is a square and the norm
of a scalar a is a^6, also a square. L_k is allowed to be a product of
fields; its units and its full algebra norm, not one component, are used.

**C116.** The x−T evaluation on good degree-zero divisors, with the
closed-point norms of Section 3, defines a homomorphism

    delta_k:J(k) -> H_N,k

with kernel exactly 2J(k). Equivalently it induces an injection
J(k)/2J(k) -> H_N,k. The assertion includes k=Q_2,Q_3,Q_19 and R;
no good-reduction or integral-coordinate assumption is made.

**C117.** Let P+=(-2,540), P-=(-2,-540), D=[P+−P-] in J(Q).
Then delta_Q(D)=1. There exists a UNIQUE H in J(Q) with 2H=D.
H has infinite order and H is not in <D>; thus <D> is not 2-saturated
in J(Q), and [<H>:<D>]=2.

Here a subgroup G is 2-saturated if 2Q in G implies Q in G for every
Q in J(Q). C117 gives an actual existential obstruction to this property,
without computing coordinates of H or asserting that H itself is indivisible.

C116 uses C112's exact coefficient identity and C113's fixed geometry and
rational points. C117 uses C116, C113's non-torsion conclusion, and C115's
rational torsion vanishing. In particular no rational torsion assertion
is being transferred to the local groups J(k).

##### 2. The geometric and norm-factor inputs

C113 proves that f is squarefree over Q, of degree 6, and C is smooth
projective geometrically integral of genus 2. Its characteristic-zero
Bezout identity for f and f' remains true in k[X], so squarefreeness
persists over every k under consideration. All these fields are infinite,
perfect and characteristic zero, and contain the required second root
of unity -1. The smooth two-chart model and its genus persist under
extension; the two geometric infinity points need not be individually
k-rational.

The map pi:C_k -> P¹_k induced by x is a cyclic separable cover of degree
2 with deck involution (x,y)↦(x,-y). It has six simple finite geometric
branch points (the roots of f), all separable, and is unramified over
infinity. The rational divisor m=pi*∞ has degree 2. It is the full fibre,
regardless of whether its two geometric points are individually rational.
The rational point P+ persists over k and supplies an actual rational
degree-one divisor E=[P+]. By PS Proposition 3.2, p.5, Pic^0(C_k),
formed using rational divisors, identifies with J(k). We do not substitute
the degree-zero class D for E or use a global-only Picard assertion locally.

The proof of C112, Section 3 equation (3), establishes the unconditional
polynomial identity

    (F3−G3)²+12G3²=9h3,
    F3=-27u³+81u²v+648uv²-459v³,
    G3=-3u³-72u²v+153uv²+165v³.

Set A(X)=(F3−G3)(X,1)/3 and B(X)=2G3(X,1)/3. Therefore

    A=-8X³+51X²+165X-208,
    B=-2X³-48X²+102X+110,
    f=A²+3B².                                             (1)

This is an algebraic consequence of the already accepted identity, not a
new computation or a fresh claim that samples establish a polynomial identity.

For any s with s²=-3, the leading coefficients of A+sB and A-sB are
lambda=-8-2s and lambdabar=-8+2s. Their product is

    lambda*lambdabar=64-4s²=76,                            (2)

nonzero in every field here. Thus neither degree drops. Set

    h=(A+sB)/lambda,       hbar=(A-sB)/lambdabar.

They are monic cubics, and (1)–(2) give

    f=76*h*hbar.                                          (3)

This normalization uses the leading coefficient c=76 from PS literally.
All statements are over fields; divisibility of the integer 76 by 19
does not make it zero in Q_19. Likewise the cover degree2 is nonzero in Q_2.

##### 3. Well-defined divisor evaluation and its norm

Call a divisor good if its support is disjoint from the ramification
points and the fibre m. For a closed point P in a good divisor let k(P)
be its finite residue-field extension of k, and put E_P=k(P) tensor_k L_k. This is a
finite étale algebra over L_k. Since f(x(P))=y(P)²≠0, x(P)-T is a unit
in E_P. For a k-rational good divisor Z=sum_P n_P P define

    delta(Z)=class of product_P
       Norm_{E_P/L_k}(x(P)-T)^{n_P} in H_k.                (4)

Negative coefficients are allowed, using units. Equivalently (4) is
evaluation at all geometric points with their multiplicities; the product
is Galois invariant. This is PS Section 5, pp.7–8, for p=2 and radical
f_0=f. Choosing f rather than its monic scalar multiple does not change
L_k, and is allowed by the arbitrary nonzero c_0 in that definition.

PS Section 5, p.8, moves every rational divisor to a good rational divisor
in the same linear-equivalence class. In particular this covers classes
originally represented at infinity or at ramification points. If a good
divisor is principal, say div(g), the paper's Weil-reciprocity calculation
gives

    (x-T)(div(g)) = g((T,0))² / g(m) in L_k*² · k*.       (5)

The scalar g(m) lies in k*, using the full rational fibre m, not one
possibly nonrational infinity. Its nonvanishing follows from goodness
of div(g). Equation (5) explains why the scalar quotient is necessary.
Two good representatives of the same class differ by such a good
principal divisor, so (4) gives a well-defined homomorphism on Pic(C_k).
Restriction to degree zero, followed by Pic^0(C_k)=J(k), gives delta_k.
The rational point removes the potential obstruction discussed in PS
Section 10; a formula on affine point differences alone would not suffice.

The source construction kills the formal operator phi on Pic; for p=2
its definition in Section 4, p.7, is

    phi=(1-zeta)+(1+zeta)=2.

Thus 2J(k) is in ker(delta_k) (PS Proposition 5.1, pp.8–9), giving a
map on J(k)/2J(k) even before injectivity is established.

The nonmonic norm factor is essential:

    Norm_{L_k/k}(x-T)=f(x)/76.                             (6)

Indeed after separable base change both sides are the product of x-alpha
over the six roots of f. For a closed point P, norm transitivity for the
tensor algebra gives the norm of its contribution to (4) as

    Norm_{k(P)/k}(f(x(P))/76)
       =Norm_{k(P)/k}(y(P))² * 76^{-[k(P):k]}.

For degree-zero Z, sum n_P[k(P):k]=0, so multiplying these expressions
cancels the complete power of76 and leaves a square in k*. Hence delta_k
lands in H_N,k. This also matches PS Proposition 12.1, p.23. The argument
does not assume that the support consists of k-rational points, nor that
L_k is a field. The image is contained in the norm kernel; equality with
the norm kernel is not asserted.

##### 4. Exact kernel at every stated field

PS Theorem 11.3, p.23, applies to the cover constructed above. In its
branch with a rational degree-one class, the kernel of

    (x-T):J(k)/phi J(k) -> L_k*/(L_k*^p · k*)

has order 1 if either (a) f has a factor over k of degree prime to p,
or (b) p=2, the genus is even, and f=c h hbar with conjugate factors
over a quadratic extension. Its description of a potential kernel
generator uses m-phi E, with E of degree1. All of those hypotheses have
been checked above; here p=2 is the descent prime, not the prime l of
the completion Q_l.

There are exactly two possibilities in each field k:

- If -3 is a square in k, choose s in k with s²=-3. Equations (2)–(3)
  give a degree3 factor h in k[X]. Its odd degree is prime to2, so
  alternative (a) applies. No irreducibility of this cubic is needed.
- If -3 is not a square in k, K=k(s), s²=-3, is a separable quadratic
  field extension. Its nontrivial automorphism sends s to -s, so hbar
  in (3) is exactly the conjugate of h, including its denominator.
  Since genus2 is even and c=76 is in k*, alternative (b) applies.

This exhaustive field-theoretic split covers Q, R, and every Q_l,
without a list of good primes or a residue computation. In both cases
the quotient map's kernel has order1. Combined with Section 3, this
proves ker(delta_k)=2J(k) and the injection into H_N,k, proving C116.
Residue characteristic2,3 or19 and bad reduction create no exception:
the theorem here imposes characteristic(k)≠2, not good reduction.

##### 5. The rational half of D

C113 gives f(-2)=540²≠0 and two distinct rational affine points P±.
They avoid ramification and infinity, so D=P+−P- itself is good. The
element -2-T is a unit of L_Q: none of the roots of f equals -2.
Formula (4) therefore gives directly

    delta_Q(D)=class((-2-T)/(-2-T))=1.                    (7)

This is the identity of the multiplicative quotient, not zero in L_Q.
C116 over Q says exactly that D belongs to2J(Q). Thus there exists H
in J(Q) with2H=D. If another H' satisfies2H'=D, then2(H-H')=0.
C115 says J(Q)_tors={0}, so H=H', proving uniqueness over Q. We do
not assert this uniqueness over the local fields, whose 2-torsion may differ.

If nH=0 for a nonzero integer n, then nD=2nH=0, contrary to C113.
Hence H has infinite order. If H=mD for any integer m, then
(2m-1)D=0, again contrary to C113 since2m-1≠0. Thus H is outside
<D> while2H is in <D>; this is the asserted failure of2-saturation.
Finally D=2H and H has infinite order, so <H> is isomorphic to Z and
<D> corresponds to2Z, proving [<H>:<D>]=2. This proves C117.

##### 6. Meaning, validation and remaining obligations

This is a proof-document cycle, using an already accepted exact identity.
No fresh finite search or numerical experiment is used as evidence for
the universal field or group assertions. Its substantive checks are the
source hypotheses, the two exhaustive factorization alternatives, the
nonmonic scalar and degree-zero norm cancellation, the full divisor-class
domain, and the distinction between rational and local 2-torsion.
The independent review covers the full statements and these boundaries.

The result supplies an injective global/local descent map and shows that
the previously known non-torsion divisor does not by itself give a
2-saturated subgroup. It does not compute the target norm kernel, an
image or a Selmer group, any rank upper bound, coordinates of H, a full
generating set, the index in J(Q), or further divisibility of H. It also
does not prove a point census, exclude the remaining cube class, exclude
a rational septic root or prove any all357/Beal statement. No GRH or
other conjectural premise is used. Acceptance target is E1, not E3-E5.

### Sources

#### T138 — primary source applicability for the even-sextic descent map

2026-09-19. Source memo, not claim acceptance. Ownership is this new file
only. The pinned primary PDF and its text were read directly; their hashes
were checked without modifying T137. No new experiment, source download,
controller mutation or Git mutation was performed.

**Finding:** the source applies to the stated fixed curve over Q, R and
Q_ell for every rational prime ell, including 2, 3 and primes of bad
reduction. Its two alternatives cover the split and nonsplit cases for
sqrt(-3). There is no unresolved source hypothesis for the proposed
injection. The precise application and its dependency use remain subject
to the root's proof and independent review.

##### 1. Bibliographic identity, pinned version and locators

Bjorn Poonen and Edward F. Schaefer, *Explicit descent for Jacobians of
cyclic covers of the projective line*, author manuscript dated **February
10, 1997**, 40 pages. Its first page records publication of the final
version in *Journal für die reine und angewandte Mathematik* **488 (1997),
141–188. Stable author URL:
[descent.pdf](https://math.mit.edu/~poonen/papers/descent.pdf).

This memo uses the author's 40-page layout, whose printed page numbers
agree with one-based PDF page numbers. It does not silently substitute
the journal's pagination or assert a newly checked publication history.
The PDF was fetched on 2026-09-19 during the prior scout and is reused here:

- `../t137-third-sextic-nontorsion-v1/scout-sources/poonen-schaefer-descent-1997.pdf`
  — SHA256 `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454`.
- Its mechanical `.txt` extraction — SHA256
  `4f4b474bb126bd1b74c8acfc5608de671af3868dee8846e1fbee41e810ce9cd3`.

Source locators used below:

| Locator | Relevant content and scope |
|---|---|
| §2, pp. 3–4 | Div, Pic, rational divisors versus Galois-invariant divisor classes, and J(k^sep)=Pic^0(C_k^sep). |
| Proposition 3.1, pp. 4–5 | The index kills the obstruction to representing invariant divisor classes by k-rational divisors; index 1 removes the obstruction. |
| Proposition 3.2, p. 5 | The analogous obstruction in degree zero is killed by the period; period 1 gives Pic^0(C)≅J(k). Neither proposition assumes k global or local. |
| §4, pp. 6–7 | Standing cyclic-cover hypotheses, modulus m=pi*infinity, and the formal operator phi. Only its explicitly marked last paragraph specializes to a global field. |
| §5, pp. 7–9, especially Proposition 5.1 and (8) | The algebra L, good divisors, evaluation, moving argument, scalar quotient, annihilation by phi, and the induced map on J(k)/phi J(k). |
| §6, p. 11 | Weighted norm; it is the ordinary algebra norm when the root multiplicities are all 1, automatically for p=2. |
| Lemma 11.2, p. 22 | The two factorization alternatives underlying the kernel criterion. |
| Theorem 11.3, p. 23 | Exact kernel and the two alternatives for its triviality in the presence of a degree-one class. |
| Proposition 12.1, p. 23 | Image lies in the norm kernel. The subsequent good-reduction discussion concerns a different statement. |

No current software result, GRH hypothesis or unpublished numerical
calculation is a premise of these source statements. No new live lookup
was needed: all relevant statements are in the already pinned source.

##### 2. Exact target and accepted mathematical inputs

Write

    f(X)=76X^6−240X^5+5649X^4−10538X^3+5541X^2−1320X+79564,
    C: Y^2=f(X),   J=Jac(C),   P±=(−2,±540),   D=[P+−P−].

C always means the smooth projective model. The field family is exactly

    k∈{Q,R} ∪ {Q_ell : ell is a rational prime}.

The prime called p in Poonen–Schaefer is **2**, the covering/descent prime;
it is not the variable residue prime ell. Every listed k has characteristic
0 and contains the primitive second root of unity −1.

Accepted inputs supplied to this application are:

- **C112:** the polynomial identity
  `(F3−G3)^2+12G3^2=9h3`, including its normalization. See
  `../t136-normalized-sextic-v1/proof.md`, §3, equation (3) and the
  displayed coefficient rows; its `verification.md` records C112.
  These polynomial identities are unrestricted identities, even though
  C112's accompanying Fermat implication has a signed, nonzero, primitive
  integer domain. Setting V=1 in the identities does not assume that a
  Fermat solution exists.
- **C113:** f is squarefree, the displayed smooth projective model has
  genus 2, P± are rational, and nD≠0 for every nonzero integer n. See
  `../t137-third-sextic-nontorsion-v1/proof.md`, §§1–2 and 5.
- **C115**, only for uniqueness of the rational half: J(Q)_tors={0};
  the same proof file, §4. No local torsion vanishing is imported.

The new conclusion concerns all classes in J(k); no positivity,
primitivity or integrality restriction is imposed on their divisor
representatives. It gives no point census or rank upper bound.

##### 3. Geometric and Picard hypotheses, including formal phi

**Source statement.** From §4 onward the paper assumes char(k)≠p,
zeta_p∈k, and a cyclic degree-p cover of the actual P^1 over k, with
separable branch points and with no ramification above infinity. It
uses a p-power-free polynomial model, with root multiplicities between
1 and p−1, and degree divisible by p. The modulus m is the full fiber
above infinity, a degree-p rational divisor; its individual points need
not be k-rational. The initial cardinality provision for moving infinity
away from the branch locus causes no problem for the infinite fields here.

**Application/inference.** C113 and base change give six simple roots of
f over k^sep and a smooth genus-2 curve over every listed k. The map
pi=(X,Y)↦X is a separable degree-2 cyclic cover, with involution
iota:(X,Y)↦(X,−Y), of P^1_k itself. Its six branch points are finite.
The infinity chart has equation v^2=t^6 f(1/t); at t=0 this is v^2=76.
Because 76≠0 and char(k)=0, these are two distinct geometric points,
with no ramification. Thus m=pi*infinity has degree 2 and is k-rational,
including when its points are individually defined only over k(sqrt(76)).
No rational infinity, integral model, unit leading coefficient over Z_ell,
or good reduction is required for this application.

**Source statement and convention.** On divisors, §4, p. 7 defines phi
as the formal sum `(1−iota)+(1+iota)` in the p=2 case, not merely as
`1−iota` on arbitrary-degree Pic. It simplifies to `2·id` already on
Div and Pic. On J it is [2], consistent with the hyperelliptic
involution acting as −1 there. This distinction matters when evaluating
phi on a degree-one class.

**Degree-one class.** E=[P+] has degree 1 over every listed k. In fact
P+ is a k-rational divisor, so both index and period are 1. Proposition
3.1 or Proposition 3.2 therefore identifies Pic^0(C_k) with J(k).
This uses a result stated for any field, not the global-only paragraph
at the end of §4. The degree-one E is different from the degree-zero D.
In the source's kernel formula `m−phi E` is consequently `m−2E`, a
degree-zero class.

In particular, Q_2 is included: char(Q_2)=0, although its residue field
has characteristic 2. The local/good-reduction restriction appearing
after Proposition 12.1 on p. 23 belongs to the subsequent unramified-image
argument, not to Theorem 11.3 or Proposition 12.1.

##### 4. Evaluation on all classes and the exact norm target

For each k let

    L_k=k[T]/(f(T)),
    H_k=L_k* / (L_k*^2 · k*),
    H_N,k=ker(N_k:H_k→k*/k*^2).

Squarefreeness makes L_k a finite étale algebra of dimension 6. It may
be a product of fields; no irreducibility is assumed. Section 5 allows
any nonzero scalar multiple of the radical polynomial; taking f itself
is legitimate. Its leading coefficient 76 is invertible in k, so
`k[T]/(f)=k[T]/(f/76)` as algebras without changing T. This is not a
change of the curve's ordinate or a replacement by Y^2=f/76.

The inclusion k* in H_k's denominator is diagonal. In §6, p. 11 all
root weights equal 1 here, so N_k is exactly the usual algebra norm,
the product of field norms after decomposing L_k. For u∈L_k* and a∈k*,

    N_k(u^2)=N_k(u)^2,       N_k(a)=a^6=(a^3)^2.

Thus N_k descends to the stated quotient. H_k itself is not asserted to
be a computed finite Selmer group.

**Source construction.** Sections 2 and 5 define a good divisor as one
whose support avoids m and the ramification points Y=0. For a good
divisor on geometric points, evaluation is the product of
`(x(P)−T)^{n_P}`. A Galois-invariant divisor gives an element of L_k*.
Section 5, p. 8 states the valuation-approximation moving argument:
every k-rational divisor is linearly equivalent to a good k-rational
divisor. This preserves degree; it does not require rational infinity
or that every closed point in the representative be k-rational.

For a principal good divisor div(r), the same page uses Weil reciprocity
to put its evaluation in L_k*^2 k*: the expression is a square divided
by the scalar r(m). Consequently the evaluation is well-defined on Pic
only after quotienting by the diagonal scalars as well as squares.
Proposition 5.1 makes it trivial on phi Pic; after the Pic^0 identification,
(8), p. 9, gives the homomorphism

    delta_k:J(k)/2J(k)→H_k.

Here delta denotes the paper's `(x−T)`; it is not its separately named
connecting homomorphism delta in cohomological diagrams.

**Equivalent closed-point formula, derived from that construction.**
Write a good degree-zero k-rational divisor as Z=Σ n_P P, now over
closed points, with `deg Z=Σ n_P[k(P):k]=0`. Put F=k(P). Then

    u_P = Norm_{L_k⊗_k F / L_k}( x(P)−T ),
    delta_k([Z]) = class( ∏ u_P^{n_P} ).

The norm here is the determinant norm of a finite étale L_k-algebra,
so this formula also covers products L_k and non-rational closed points.
After base change it is exactly the product over conjugate geometric
points used on p. 8. The element being evaluated is a unit because a
good point is not over a root of f.

**Norm image.** Proposition 12.1, p. 23 puts the image in H_N,k. An
explicit check of the nonmonic constant agrees with that proposition:
for a good closed point (a,b) over F,

    Norm_{L_k⊗F/F}(a−T)=f(a)/76=b^2/76,
    N_k(u_P)=Norm_{F/k}(b)^2 / 76^[F:k].

The identity follows from the monic characteristic polynomial f/76
of T and transitivity of norms; it is a derivation in this memo, not
a claim that the source prints this particular sextic. Multiplication
with exponents n_P cancels the leading-coefficient contribution since
deg Z=0. The remaining norm is a square. Dropping `/76` at a single
point, or treating a closed point as degree one, would be incorrect.

##### 5. Exact kernel theorem and its uniform two-case application

**Relevant source statement, Theorem 11.3, p. 23.** Under the standing
hypotheses, if a k-rational degree-one divisor class E exists, the
kernel of `(x−T):J(k)/phi J(k)→L*/(L*^p k*)` is generated by the class
of m−phi E. Its order is 1 in either of these cases:

1. f has a factor in k[X] of degree coprime to p;
2. p=2, the genus is even, and f=c h hbar over a quadratic field
   extension K/k, where c∈k*, h∈K[X] and hbar is its nontrivial Galois
   conjugate.

Otherwise that kernel has order p. The no-degree-one-class branch of
the theorem has a different domain and is not the branch used here.
Lemma 11.2, p. 22 proves the two alternatives; neither the theorem nor
the lemma imposes irreducibility of h or a global-field hypothesis.

**Specialization from C112.** Set

    A(X)=−8X^3+51X^2+165X−208,
    B(X)=−2X^3−48X^2+102X+110.

The accepted identity gives f=A^2+3B^2. For an element s with s^2=−3,
the two unnormalized factors A+sB and A−sB have respective leading
coefficients

    a_s=−8−2s,       a_−s=−8+2s,
    a_s a_−s=64−4s^2=76.

Every listed field has characteristic 0. Therefore 76≠0; neither
leading coefficient vanishes. This also holds over Q_19: 76 need not
be a 19-adic integer unit to be a nonzero, invertible field element.
Both factors retain degree 3. Use the **monic** normalization

    h_s=(A+sB)/(−8−2s),
    h_−s=(A−sB)/(−8+2s),
    f=76 h_s h_−s.

This matches the source's leading coefficient convention with c=76.
The involution s↦−s conjugates the numerator and denominator together.
Squarefreeness of f also ensures the two factors have no common root.

**Split case:** if −3 is a square in k, choose s∈k. Then h_s and
h_−s are monic degree-3 factors over k. Alternative 1 of Theorem 11.3
applies because 3 is odd. There is no quadratic field extension here;
one must not pretend the split algebra k[s]/(s^2+3) is such a field.

**Nonsplit case:** otherwise K=k(s), s^2=−3, is a separable quadratic
field extension. Its nontrivial automorphism takes h_s to h_−s, and
the displayed equation has scalar 76∈k*. With p=2 and g=2 even,
alternative 2 applies. Over Q and R this is the applicable branch;
for Q_ell the dichotomy itself suffices, without listing or omitting
any prime according to congruence.

**Source-backed inference for the proposed statement:** in both cases
the induced map has trivial kernel. Together with §4 above, this gives

    J(k)/2J(k) ↪ H_N,k

for every k in the stated family. Equivalently, the evaluation
homomorphism from J(k) has kernel exactly 2J(k). This is a uniform
theorem application, not evidence from finitely many local tests.

##### 6. D has trivial symbol; rational divisibility and saturation

P± are good over every listed k: they are finite and ±540≠0 in
characteristic 0. Also f(−2)=540^2≠0, so −2−T is a unit of L_k.
The divisor P+−P− therefore evaluates directly as

    delta_k(D)=class((−2−T)/(−2−T))=1.

The symbol 1 denotes the identity of a multiplicative quotient, not
the zero element of L_k. By the injective quotient map, D∈2J(k),
in particular D∈2J(Q). This implication uses the kernel theorem;
trivial evaluation alone would not establish divisibility for an
arbitrary even-degree model.

The following are **elementary group-theoretic inferences**, not further
quoted theorems:

- There exists H∈J(Q) with 2H=D. If 2H'=D also, H−H'∈J(Q)[2].
  C115 makes this subgroup zero, so the rational half is unique.
- H has infinite order: nH=0 for n≠0 would imply nD=0, contrary to C113.
- H∉⟨D⟩: H=mD would imply (2m−1)D=0 for an integer m, impossible.
  Thus 2H∈⟨D⟩ with H outside it, precisely a failure of 2-saturation
  of that subgroup in J(Q). Since D=2H and H is non-torsion,
  [⟨H⟩:⟨D⟩]=2.

This does not assert uniqueness of halves in J(Q_ell) or J(R), where
2-torsion has not been excluded. It gives neither coordinates for H,
the index of ⟨H⟩ in J(Q), an exact rank, nor further saturation.

##### 7. Source-backed result, boundaries and remaining gaps

All required primary statements are accessible in the pinned PDF and
cover the intended fields. The degree-one, cyclic-cover, characteristic,
separability, degree and factorization hypotheses have explicit matches
above. No source or interpretation obstruction remains for this target.
No GRH or good-reduction premise has been introduced.

The archive identifies source bytes; acceptance still requires checking
the root's exact statement, its C112/C113/C115 dependency pins and its
use of the application. This memo does not assign an evidence level or
change any claim/task/attempt status. No rank bound or point census from
Dahmen–Siksek, and no raw Magma/Sage assertion, is used as a premise.
Computing a finite global upper bound for the descent image and sufficient
local restrictions remains separate work beyond this source application.

<a id="s139"></a>

## 139. Global squareclass bound

Statements and finite conclusions

**C118.** Let f=76X^6-240X^5+5649X^4-10538X^3+5541X^2-1320X+79564, C its smooth projective Y^2=f(X) model, J=Jac(C), L=Q[T]/f, and S={infinity,2,3,5,7,19}. Let U be the squareclasses in L* with even valuations outside places above S, R the image of Q(S,2), and G_S=ker(N:U/R -> Q*/Q*^2). Then L is the degree-six field Q[a]/(a^6-12a^4+36a^2+3); dim_F2 U=17, dim R=5, rank of ordinary norm on U=3, and dim G_S=9. The exact representative vectors in the T139 full certificate form complete bases of U and G_S. For EVERY P in J(Q), delta_Q(P) belongs to G_S; the induced injection J(Q)/2J(Q) -> G_S gives 1 <= rank J(Q) <= 9.

### Proof

#### T139 — finite global squareclass ambient

C118 working proof, 2026-09-19. E1 target. The complete canonical producer
and independent finite checker passed; final semantic acceptance is separate.
The computational trust boundary includes the documented full PARI certifiers.
The conclusion is dim G_S=9 and 1≤rank J(Q)≤9 for the fixed curve below.

##### 1. Domain and accepted inputs

Let f=76X^6−240X^5+5649X^4−10538X³+5541X²−1320X+79564,
C the smooth projective model of Y²=f(X), and J=Jac(C) over Q.
The domain below is EVERY element of J(Q), without a positivity,
primitivity, integrality or bounded-height condition. C113 gives the
geometry and rank at least one. C115 gives J(Q)_tors=0. C116 gives the
homomorphism delta:J(Q)→L*/(L*²Q*), L=Q[T]/f, with kernel exactly 2J(Q)
and ordinary-norm-trivial image. These accepted premises are pinned in
input-pins.json. D from C113 has delta(D)=1; it is not a supplied nonzero
descent vector. No explicit half of D is needed here.

##### 2. The field and sufficient places

Write g(Z)=Z^6−12Z^4+36Z²+3=(Z³−6Z)²+3 and K=Q[a], g(a)=0.
It is Eisenstein at 3, hence irreducible. It has no real roots, so its
signature is (0,3). Exact mutually inverse Q-algebra maps in the certificate
identify L with K: the original T is a polynomial in a, and a a polynomial
in T. The checker verifies both defining equations and both compositions.
These identities also prove the original f is irreducible over Q.

The exact polynomial discriminants and a separately certified maximal-order
discriminant are required inputs, not inferred merely from the field maps:

    disc(f)=−2^12·3^51·5^8·7^10,
    disc(g)=−2^6·3^9·5²·7²,
    disc(K)=−3^9·5²·7²=−24111675, [O_K:Z[a]]=8.

These values are checked by determinants/discriminant identities; maximality
is additionally certified by nfcertify(nf)==[] on the exact exported nf.
Order closure and a trace determinant alone would not prove maximality.
Set S={infinity,2,3,5,7,19}; write S_K for all places above S.
Every divisor of 2·76·disc(f), and every prime ramified in K, belongs to S.
Outside S the integral polynomial has unit leading coefficient and squarefree
reduction in characteristic different from 2. PS Proposition 12.4 and its
following good-reduction remark therefore apply. S is a sufficient set;
no assertion is made that every place in S is a place of bad reduction.

##### 3. Completeness of the global ambient group

Use PS's descent prime p=2. Let

    U=K(S_K,2)={u in K*/K*² : v_q(u) is even for every q outside S_K},
    R=image(Q(S,2)→U), Q(S,2)=span_F2(−1,2,3,5,7,19),
    H_S=U/R, G_S=ker(N:H_S→Q*/Q*²).

PS Proposition 12.5 identifies U with the unramified-outside-S group.
Proposition 12.8 applies since S contains infinity, 2 and every ramified
place of K/Q. Its exact sequence has Q(S,2)→U at the left, without an
injectivity assertion. Z[S_fin^−1] is a localization of a PID; its class
group is zero. Thus the natural map identifies H_S with the ENTIRE
unramified-outside-S subgroup of K*/(K*²Q*), not just a contained subgroup.
Proposition 12.4 places every delta(J(Q)) class there, and C116 places it
in the ordinary norm kernel. Hence delta(J(Q)) is contained in G_S.

By PS Proposition 12.6 and Corollary 12.7,

    dim U = 3 + #S_K,finite + dim Cl(O_K,S_K)[2].

The arithmetic certificate confirms ordinary class group C3. Its odd
order proves that the quotient Cl(O_K,S_K) has no 2-torsion, regardless
of whether that quotient is itself trivial. The maximal-order Frobenius
counts above the ordered primes (2,3,5,7,19) are independently
verified as (3,1,2,4,4), summing to 14. Thus dim U=3+14=17. No use of
unverified S-prime class coordinates or ideal-power labels is needed.

The class contribution must be obtained from complete class data. Full
bnfcertify(bnf,0)==1 with actual fundamental units supplies the unconditional
PARI completeness certificate; flag 1 and GRH-only data are insufficient.
The exact same field and integral basis are bound to the exported data.
The independent checker does not independently reprove the global analytic
algorithms behind PARI. This trust is retained explicitly at E1.

For completeness of a proposed basis, combine this dimension with verified
membership of every representative and an independent full-rank matrix of
quadratic residue characters. Each such character at an odd prime ideal,
where the representative is a unit, vanishes on squares. A full-rank matrix
therefore proves independence. Together with the proved dimension it proves
spanning. Independence by itself would not give a complete basis.

All 17 proposed representatives are S-units. Their coefficients in the
integral basis have denominators supported on S, and each ENTIRE exact
nonzero norm has numerator and denominator supported on S. At any prime
outside S all valuations are nonnegative; their positive-residue-degree
weighted sum is the zero valuation of the norm. Each valuation is zero.
Checking only the norm squareclass would be insufficient: 11 has norm
11^6, a square, but its outside-S valuations are odd.

For the actual residue-character rows, q is a proved odd rational prime
outside S, and r is a root of g modulo q. The index [O_K:Z[a]]=8 is
invertible at q, so evaluation at a↦r gives a genuine degree-one residue
field of O_K. Every coefficient denominator is invertible there and all
17 evaluated representatives are nonzero. Euler's criterion gives the
quadratic character. If a product of these representatives is a square
in K, its square root is a unit at this place, so that character is zero.
This justifies the full-rank independence argument for exactly these rows.

One may count primes above each p∈S_fin independently as the dimension of
the fixed space of Frobenius x↦x^p on the six-dimensional F_p-algebra O_K/p.
Its reduced quotient is a product of residue fields; each contributes one
fixed dimension. On the nilradical a sufficiently high Frobenius power is
zero. Thus the fixed space maps injectively to that of the quotient. For
surjectivity, lift a fixed residue class and apply a sufficiently high
Frobenius power: consecutive iterates differ by a Frobenius power of a
nilpotent and eventually agree. This proves the count also at ramified p.

##### 4. Scalar image, norm and quotient kernel

There is an independent exact control of the scalar image: b=a³−6a
satisfies b²=−3. The degree-six field K has at most one quadratic subfield,
since two distinct quadratic subfields would have a degree-four compositum,
whose degree cannot divide 6. Thus the kernel of Q*/Q*²→K*/K*² is exactly
{1,−3}: a nonsquare rational number becoming a square gives a quadratic
subfield; equal quadratic extensions give the same nontrivial squareclass.
Since 3∈S, the image of the six rational scalar generators has rank exactly
5. In particular the columns for −1 and 3 coincide. This is a statement
about the scalar IMAGE; its original six generators are not independent in U.

In the verified full U basis, each scalar column is established by an exact
nonzero square witness q/(product u_j^e_j)=v² in K. Norms of the basis
representatives are independently recomputed as determinants of multiplication
on the Q-basis of K. Exact rational-square witnesses identify their classes
in the basis (−1,2,3,5,7,19) of Q(S,2). The support assertion follows from
the ideal-norm valuation formula. Scalars have norm q^6, so their norm
classes vanish. This is also checked as the matrix identity N·M_R=0.

Consequently

    G_S = ker(N:U→Q(S,2))/image(M_R),
    dim G_S = dim U − rank N − rank M_R = dim U − rank N − 5.

There is also a mathematical cross-check of rank N=3 using these inputs.
K contains F=Q(sqrt(−3)) and is totally imaginary, so every nonzero field
norm is positive. Both 2 and 5 are inert in F; therefore their valuations
in any norm from K are even. As the norm is supported on S, its class
lies in span(3,7,19). The element a has norm 3. The four primes above 7
force at least one residue degree 1, since otherwise the degree sum
would be at least 8, exceeding 6; the same holds at 19. The cube of each
such prime ideal is principal because Cl(O_K) has order 3. A generator
has positive norm p³ and is an S-unit, so classes 7 and 19 occur as well.
These three rational squareclasses are independent. Hence rank N=3 and

    dim G_S=17−3−5=9.

A complete quotient basis consists of kernel vectors whose addition to a
scalar-image basis raises the rank by dim G_S. This certifies both spanning
and independence modulo R. Nonzero rational-square witnesses, exact norms
and full matrix ranks are checked, not just an API's inverse-map roundtrip.

##### 5. Universal rank consequence and limits

The Mordell–Weil theorem for abelian varieties over number fields (Milne,
Abelian Varieties, Remark 20.11, p.45 of the pinned corrected version) gives
finite generation of J(Q). Together with C115 it gives J(Q)≅Z^r. Thus
dim_F2 J(Q)/2J(Q)=r. C116 and §3 give an injection of that quotient into G_S.
With its finite dimension 9 certified, 1≤r≤9 follows, with the lower
bound supplied by C113. No finite-to-infinite enumeration argument is used.

G_S imposes a sufficient global support condition and ordinary norm only.
It is not asserted to equal a fake/true Selmer group or the global image.
All local image conditions remain separate. No rank-one statement, subgroup
index, full rational-point census, surviving-cube-class exclusion, or Beal
proof/disproof follows automatically. The result remains E1, with exact
finite independent controls and explicit trusted class/order certification.

##### 6. Exact certificate and observed validation

The canonical source commit is 799c4df6dfeeb392a1b209a3ba151875ac55d57d.
Both stages of runs/canonical-v1 returned zero, with empty stderr, in a
combined1.583s. The full certificate SHA256 is
2244731c1cfc21fc46bc32c8b42b82648b6a79c37f67a99b8993a53eb8438539.
The independently checked output SHA256 is
8f581d6a2acd4c13d9d22b06d578ba4e0530ab3adafec95fac0b50ff6437fc95.
Each field element is an ascending array of six rational coefficient
pairs in the basis(1,a,a²,a³,a⁴,a⁵); all arrays are exact.

Let u1,...,u17 denote the ordered U.generators in that certificate.
A complete basis of G_S, modulo squares and rational scalars, is

    [u2], [u3], [u4], [u5], [u9],
    [u10*u13], [u11*u13], [u14*u15], [u16].

Their exact field representatives and rational square roots of their norms
are linear.G_representatives and linear.G_norm_square_roots. The scalar
matrix has rank5, H_S dimension12, and the norm matrix rank3. The checker
checks independence of these nine vectors modulo the full scalar image,
not just that each vector has square norm. The U basis has independent
residue characters at17 degree-one places, all with rational prime≤181;
the predeclared discovery bound was1009. No local Jacobian image was
computed in forming these characters.

Eight producer reference/control groups, six independent generic boundary
groups and26 rejected semantic certificate mutations accompany the full
check. In particular the outside-S square-norm trap is rejected. Root
verification also checks all34 files bound by the two pilot inventories,
canonical inventory and final-check inventory, the five input pins and34 bindings in the two
accepted premise indices. These integrity checks identify the precise
bytes; the proof and the stated certifier contracts supply their meaning.

A post-run three-line checker hardening requires integer-typed signature
entries. The original canonical success remains unchanged. The final checker
at commit562afefafa524fbb7a3ed36ace9b6ba040e597ce was then run on the SAME
certificate in runs/final-check-v1, rc0, empty stderr,0.365s. Its checked.json
is byte-identical to the canonical checked.json. This validates the final
source without rerunning the unchanged producer. No mathematical input,
conclusion, failure or promotion was introduced by this format hardening.

### Sources

#### T139 — source bridge for a complete finite global descent target

2026-09-19. Source memo only; no arithmetic result, claim acceptance,
controller mutation or Git mutation. The actual pinned mathematical source
and installed software documentation/code were read. Field decompositions,
discriminants, groups, matrix ranks and dimensions remain finite inputs
requiring T139 certificates; §8 records subsequently supplied pilot data
without accepting those data independently or assuming a final dimension.

**Applicability verdict:** the proposed group is a valid finite global
ambient group if the explicit arithmetic inputs meet the completeness
conditions below. The source does not require local image computation to
give this upper bound. The unresolved obligations are computational
certificates, not an uncovered theorem hypothesis.

##### 1. Primary sources and exact versions

**Poonen–Schaefer (PS).** Bjorn Poonen and Edward F. Schaefer, *Explicit
descent for Jacobians of cyclic covers of the projective line*, author
manuscript dated 10 February 1997, 40 pages. Its first page records the
final publication in *J. Reine Angew. Math.* 488 (1997), 141–188.
[Author PDF](https://math.mit.edu/~poonen/papers/descent.pdf).
All page references below use this 40-page version, not journal pagination.
Archived PDF:
`../t137-third-sextic-nontorsion-v1/scout-sources/poonen-schaefer-descent-1997.pdf`,
SHA256 `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454`.
Its mechanical text has SHA256
`4f4b474bb126bd1b74c8acfc5608de671af3868dee8846e1fbee41e810ce9cd3`.
This archive was acquired on 2026-09-19 and reused without modification.

**PARI/GP 2.17.3, installed primary manual.** Package metadata identifies
the conda-forge build `hab59ada_0_pthread`. Under
`.tools/mamba-root/envs/beal-sage/`, the primary file is
`share/pari/doc/usersch3.tex`; SHA256
`27106bf192794fe62aa2c7c4de25a80d54cc3b1a913c6ffc97f40de466a8dfef`.
The package metadata `conda-meta/pari-2.17.3-hab59ada_0_pthread.json`
has SHA256 `f42ca2f0d57f9e5fe16a3cbcdaf51c788f011df4ae339bc29ba22c765388b2fb`.
Precise subsection labels and source lines, rather than an unverified PDF
page count, locate the software contracts below.

**SageMath 10.9, installed primary source.** The local `sage/version.py`
states release date 2026-05-04; SHA256
`f2bd26986e0e104e41c42e28a0858525149e076dd9ce2d8d34fd3c02979469f7`.
Under `.tools/mamba-root/envs/beal-sage/lib/python3.12/site-packages/`:

- `sage/rings/number_field/number_field.py`, SHA256
  `88621498adc5f1bef33a475b754dcdf662e20d08fd7d255d71f02ef9f0c02fc9`;
- `sage/rings/number_field/selmer_group.py`, SHA256
  `8556ab856e1c00ac2d6acefa75aa3d938fdda06cab44ed68d1ca21ca9c433b81`.

These are statements about the installed, inspected bytes, not claims
about the latest releases. No current web lookup was needed to interpret
them. Software certification remains algorithmic evidence, not a formal
kernel proof merely because a function contains the word `certify`.

**Mordell–Weil bridge.** J. S. Milne, *Abelian Varieties*, corrected author
version dated 2 January 2022, Remark 20.11, p. 45, states finite generation
of A(k) for every abelian variety A over a number field k.
[Author PDF](https://www.jmilne.org/math/xnotes/AVs.pdf), archived in T137
`references/milne-abelian-varieties.pdf`, SHA256
`bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c`.
The original chapter appeared in *Arithmetic Geometry* (1986), pp. 103–150;
the locator here is in the corrected PDF. No new claim about publication
status or new research is made.

##### 2. Accepted premises versus new finite inputs

Use the fixed sextic and Jacobian from T138. C116 supplies the injection
`J(Q)/2J(Q)→L*/(L*² Q*)`, its ordinary norm-kernel target, and the
correct definition on all divisor classes. C113 supplies the geometry
and rank lower bound; C115 supplies rational torsion zero. C117 records
that D has trivial symbol and a unique rational half. These results are
inputs, not reproduced by this memo. In particular D is not a supplied
nonzero vector of the global squareclass space.

New inputs requiring proof or accurately stated trusted certification:
the decomposition `L≅∏ K_i` with coordinate maps; certified maximal orders;
the field signatures and discriminants; a complete finite set of rational
primes and prime ideals over them; full class/unit data; and exact
squareclass, scalar-image and norm matrices. No irreducibility of the
original sextic, class number, unit rank or numeric dimension is presumed.

The domain is the entire J(Q). There are no positivity, primitivity or
integrality restrictions on its elements. The use of a polynomial identity
from C112 does not import the restricted domain of its Fermat implication.

##### 3. Exact global coverage and the sufficient set S

In PS, the covering/descent prime is p=2 and the global base field is Q.
Characteristic zero and the required second roots of unity are automatic;
the curve and degree-one class hypotheses were already matched in C116.

PS §12, p. 25 defines being unramified outside S by all localizations
outside S, including for the quotient by base-field scalars. It does not
initially define that quotient group merely as an image of an unramified
subgroup; footnote 17 explicitly distinguishes those notions over a general
base. This distinction is resolved over Q by Proposition 12.8 below.

**Proposition 12.4, p. 25:** if S contains all places of bad reduction
of J, all archimedean places and all places above p, the entire `(x−T)`
image of Pic^0 lies in `(L*/(L*^p k*))_S`. Its following remark supplies
the sufficient model criterion: integral coefficients, unit leading
coefficient, and a place dividing neither p nor disc(f) give good reduction.
Thus for this integral sextic a valid starting set is

    S0={infinity} ∪ {ell prime : ell divides 2·76·disc(f)}.

Use complete prime factorization, not just discovered small factors.
For Proposition 12.8, also include every prime ramified in any K_i,
using certified field discriminants unless their support is already
proved contained in S0. Enlarging S preserves coverage. Neither S0 nor
its enlargement is asserted to be the minimal bad-reduction set.
Including 19, or a discriminant prime, does not assert that J has bad
reduction there. Distinguish polynomial, order and field discriminants.

**Proposition 12.5, p. 25:** with archimedean and p-adic places in S,
`(L*/L*^p)_S` consists precisely of classes whose fractional ideals in
each field component have p-divisible valuations outside S. For the
scalar quotient its analogous criterion allows multiplication by a
fractional ideal of the base field. This is the bridge from the source's
cohomological definition to the arithmetic valuation condition.

Let S_i include all places of K_i over S. In software lists use the
finite prime ideals; archimedean places contribute through the unit rank.
Define

    U_i=K_i(S_i,2)={a∈K_i*/K_i*² : v_w(a) is even for every w outside S_i},
    U=∏ U_i=(L*/L*²)_S.

All places over 2 must be included. Omitting them invalidates the intended
identification with the source's unramified-outside-S group; the Sage
documentation explicitly warns about the valuation/unramified distinction
when primes over the exponent are absent.

##### 4. Full dimension, the scalar IMAGE and norm

**Proposition 12.6, p. 26:** for nonempty S containing archimedean and
p-adic places, there is an exact sequence

    0→O_{L,S}*/O_{L,S}*²→U→Cl(O_{L,S})[2]→0,

with componentwise product interpretation for L. Corollary 12.7 on that
page gives

    dim_F2 U = Σ_i (r1_i+r2_i+#S_i,finite) + dim_F2 Cl(O_{L,S})[2].

Each complex place counts once, not as two embeddings. The algorithm
following the corollary, pp. 26–27, uses fundamental units including
the necessary torsion unit, S-prime relations and lifts of class-group
2-torsion. Dropping the last contribution is generally incorrect.

**Proposition 12.8, pp. 27–28:** S is nonempty and contains every place
ramified in any component K_i, every archimedean place and every place
above p. The exact sequence is

    (k*/k*^p)_S → (L*/L*^p)_S → (L*/(L*^p k*))_S
      → Cl(O_{k,S})/pCl(O_{k,S}) → Cl(O_{L,S})/pCl(O_{L,S}).

There is no leading zero asserting injectivity of the scalar map.
For k=Q, `O_{k,S}=Z[S_fin^−1]` is a localization of a PID, so its
class group is zero. Consequently the map from U onto the quotient's
unramified subgroup is surjective and has kernel exactly the scalar
image. Therefore the intended finite group is exactly

    R=image(Q(S,2)→U),    Q(S,2)=span_F2({−1}∪S_fin),
    H_S=U/R ≅ (L*/(L*² Q*))_S.

The listed rational scalars form a basis before mapping, but their
images can become dependent or trivial. Use the computed image rank,
not `1+#S_fin`, in the quotient dimension. No assumption on that kernel
is necessary for the source application.

**Norm:** PS §6, p. 11 makes its weighted norm the ordinary algebra norm
when p=2; C116 already fixes that normalization here. Thus
`N(u)=∏ Norm_{K_i/Q}(u_i)`. Squares have square norm, and a diagonal
scalar q has norm q^6. Hence N descends to H_S. The norm of a member
of U has even valuation outside S, so its class is in Q(S,2); a finite
coordinate target is given by sign and parity at the rational S-primes.
This last support assertion follows from the ideal-norm valuation formula.

Let M_R contain the scalar-image columns in a proved basis of U and
M_N contain its norm columns in Q(S,2). Then `M_N M_R=0`, and

    G_S=ker(M_N)/image(M_R),
    dim G_S=dim U−rank M_N−rank M_R.

The first equality identifies G_S with `ker(N:H_S→Q*/Q*²)`.
Proposition 12.1, p. 23, and Proposition 12.4 imply coverage of every
delta_Q(J(Q)) class. No local image constraints are required for this
inclusion. PS §13, p. 29 defines the fake Selmer group by *all* local
image conditions; Proposition 13.1 places it inside this same norm
kernel. This does not identify G_S with the fake or true Selmer group.

Together with C116, finite generation and C115, an established finite
dimension d would give rank J(Q)≤d: the torsion-free finitely generated
group has `dim J(Q)/2J(Q)=rank J(Q)`. This is the universal conclusion;
it must not be inferred from a finite point search or basis roundtrip test.

##### 5. Exact contracts of the installed PARI/Sage tools

The following are paraphrases of the inspected primary software contracts,
with source-code observations separated from mathematical completeness.

| Primary locator | Contract and required use |
|---|---|
| PARI `Class group, units, and the GRH`, line 19418 | Default general `bnf` class groups, regulators and fundamental units depend on GRH; a returned list of units is only guaranteed to generate a finite-index subgroup until certification. |
| PARI `bnfinit`, line 19602 | Input must define a number field. `flag=1` retains exact algebraic data and fundamental units, possibly as compact products. This flag alone does not remove GRH. |
| PARI `bnfcertify`, line 19550 | Full/default `flag=0`, returning 1, certifies correctness without GRH. Fundamental units must be available. Failure may be an error or nontermination, not a useful negative mathematical verdict. The weaker `flag=1` certifies only a class-group quotient and allows the units to generate a proper subgroup; it is insufficient here. |
| PARI `nfbasis`, line 22942; `nfdisc`, line 23179 | Standard calls compute a maximal-order integral basis / field discriminant for an irreducible integral defining polynomial. Restricted-prime input `[T,listP]` can instead produce only a partially maximal order; the associated discriminant need not be the field discriminant. |
| PARI `nfinit`, line 23764 | Initializes the field, basis and arithmetic. Nonmonic/nonintegral input can be replaced by another monic integral polynomial with a change-of-variable output. Provided bases and restricted-prime formats do not themselves prove maximality. Coordinate changes must be retained and checked. |
| PARI `nfcertify`, line 23095 | Tests unconditional correctness of the integral basis. Empty output `[]` certifies `nf.zk` and `nf.disc`; a nonempty vector of composite cofactors leaves an obligation. This is separate from full class/unit certification by `bnfcertify`. |
| PARI `bnfsunit`, line 20056 | Returns S-units modulo ordinary units and the S-class group. Omitting ordinary units from its first component loses part of U. |
| PARI `bnfunits`, line 20083 | Returns fundamental units, or S-units for a supplied prime list, in compact form; this relies on the underlying bnf data and does not independently certify it. |

For maximal orders, an ordinary unrestricted calculation plus its stated
contract is a possible trusted route; an explicit `nfcertify(nf)==[]`
gives a clear separate recorded check, especially if any supplied basis
or restricted-prime option is used. Do not treat `bnfcertify` as a blanket
certificate for an independently constructed Sage order or coordinate map.
Do not treat a composite cofactor as a proved prime when fixing S.

Actual Sage code observations:

- `number_field.py:4377`, `pari_bnf(proof=None,units=True)`: explicit
  `proof=True` runs default `bnfcertify()` and requires return 1, recording
  a certification flag. On the creation path `units=True` calls
  `bnfinit(1)`. The docstring expressly warns that `proof=True` is not
  a guarantee for every operation involving that field. Existing cached
  bnf objects are reused; record actual data/certification, not just a
  requested keyword.
- `number_field.py:6404`, `_pari_integral_basis`, and `:4255`, `pari_nf`:
  constructor options `maximize_at_primes` and `assume_disc_small` affect
  integral-basis construction. The latter and partial-prime paths must
  not be silently interpreted as an independently proved maximal order.
- `number_field.py:5143`, `selmer_space(S,p,proof=None)`, dispatches to
  `selmer_group.py:352`, `pSelmerGroup`. It returns a finite vector space,
  representative generators and maps to/from K(S,p). It computes a
  **number-field squareclass group**, not a Jacobian Selmer group.
- In `selmer_group.py:522–555`, the proof flag is normalized and passed
  explicitly to class-number, class-group and unit-group calls. The
  input prime ideals and descent prime are checked. The construction
  then adds unit, class-torsion and S-prime contributions; its partial
  inverse tests support and uses ideals and unit coordinates. This
  explains the claimed API output but is not an independent proof of
  its particular returned basis.
- `number_field.py:4921`, `selmer_generators`, is another API, through
  `_S_class_group_and_units` at line 4797 and PARI `bnfsunit`. Keep its
  proof setting explicit as well. Use all prime ideals above finite S,
  rather than rational primes as though each remained prime in K_i.

##### 6. Finite certificates that can be checked independently

The following is a proposed evidence design, not evidence already generated.
It separates exact checkable witnesses from the global completeness theorem.

1. **Algebra/order/S data.** Check rational polynomial identities and
   irreducibility certificates for the field factors; check the explicit
   product-algebra maps and their inverses. Verify multiplication tables,
   traces, discriminants and ideal products over exact integers/rationals.
   For each S-prime, prove primality and the complete prime-ideal
   decomposition. A lattice closed under multiplication and the right
   trace determinant proves an order, not automatically its maximality:
   maximality needs its own certificate or the accurately declared
   `nfcertify` trust. The same distinction applies to a class-group
   presentation: true relations alone need not give all relations.

2. **A certified dimension bound.** From the proved signatures, complete
   primes above S and certified S-class 2-torsion compute the dimension
   in Corollary 12.7. A class-group certificate can be followed by exact
   quotient linear algebra using the classes of S-primes to obtain
   Cl(O_{K_i,S_i}) and its 2-torsion. This step retains dependence on
   certified class data unless a separate complete class proof replaces it.

3. **Membership and independence.** For every proposed generator,
   provide a full fractional principal-ideal identity proving even
   valuations outside S. Exactly verified ideal-product/lattice identities
   prevent an omitted outside prime. Independence can be proved by a
   full-rank matrix of square-annihilating characters: for example,
   residue quadratic characters at odd prime ideals where all tested
   elements are units, together with other rigorously justified characters
   if necessary. The finite fields, reductions and character values must
   themselves be checked. Such a matrix proves independence, not spanning.
   Independence of exactly n members, combined with the certified dimension
   n from item 2, proves they form the **full** U basis. Alternatively,
   valid exhaustive nonsquare certificates for all nontrivial combinations
   suffice when the finite range is feasible. A failed character search
   is not evidence of a dependent basis.

4. **Scalars and norm columns.** For each q∈{−1}∪S_fin and asserted
   coordinate vector e, provide componentwise nonzero witnesses v_i with
   `q/∏u_j^{e_j}=v_i^2` in K_i. With a full independent U basis, these
   identities establish the exact image columns without trusting the
   API's inverse map. Compute each ordinary norm independently as the
   determinant of multiplication. Its rational squareclass coordinate
   can be certified by an exact equality to the asserted sign/S-prime
   product times a rational square. Recompute both matrix ranks and
   `M_N M_R=0` with independent GF(2) linear algebra.

5. **Quotient kernel.** Give representatives of a basis of
   `ker M_N/image M_R` and verify independence modulo the scalar image,
   the kernel condition and the dimension formula. This proves the
   finite target, while PS supplies its coverage of every rational
   Jacobian class. The infinitely many classes are not enumerated.

Checking these finite witnesses does not, by itself, reimplement the
analytic/class-unit algorithms behind PARI. Unless separately replaced,
the trusted computational part includes correct maximal-order and full
bnf certification, exact prime/ideal arithmetic used for the dimension
input, and their documented mathematical algorithms. An accurately
reported E1 result can retain that trust. It must not be described as
an independent formal proof of all those internals or as E3 merely
because matrix and residue checks are independently implemented.

##### 7. Remaining obligations and limits

The source-backed completeness bridge is established at the level of
the stated hypotheses. The finite decomposition, field/order certificates,
S coverage, class/unit completeness, full squareclass basis and matrix
certificates remain to be supplied; this memo records no numeric dimension.
Successful full `bnfcertify` removes GRH conditionality for its documented
data, but neither an unfinished call nor the weak flag removes the gap.
Timeout is an incomplete attempt, not a mathematical falsification.

No local image, rank-one assertion, rational point census or Beal claim
follows merely from this memo. A completed G_S of dimension greater than
one is still a valid universal upper bound and an input to later local
restrictions. No old artifact is changed by this source audit.

##### 8. Specialization to the reported first pilot, pending finite verification

After the general source audit, the root supplied a successful field-model
pilot. Its actual `pilot-field-v1/result.json` was read, not rerun. It reports
an isomorphism from L to the single field

    K=Q[a],   g(a)=0,   g(X)=X^6−12X^4+36X^2+3,
    signature (r1,r2)=(0,3),
    disc(f)=−2^12·3^51·5^8·7^10,
    disc(K)=−3^9·5^2·7^2,
    [O_K:Z[a]]=8.

The polynomial g has the Eisenstein-at-3 shape; the explicit two-way
generator maps and their root/composition identities are finite certificate
inputs. The displayed discriminants and signature require their exact
checks. The pilot specifically says that the maximal-order basis has not
yet been exported and class/unit certification has not been executed.
Thus this source memo does not treat the pilot as a full arithmetic proof.

**Conditional specialization of the proved coverage bridge:** once those
exact inputs pass, `S={infinity,2,3,5,7,19}` satisfies every PS hypothesis.
The disc(f) support contributes 2,3,5,7; the leading coefficient 76
also requires 19. The reported field-discriminant support 3,5,7 is
already contained. Outside this S the original model meets the explicit
good-reduction criterion on p. 25; Proposition 12.8's ramification
condition is separately covered. There is no need to classify which of
these included primes actually give bad reduction.

For this single-field specialization, Corollary 12.7 becomes

    dim U = 3 + # {finite prime ideals of K above 2,3,5,7,19}
                + dim Cl(O_{K,S})[2].

The prime-ideal count and S-class 2-rank are still missing arithmetic
inputs here. The power-order index 8 is specifically a reason not to
substitute Z[a] for O_K. Retain distinct full `nfcertify` and
`bnfcertify` conclusions and verify the declared basis dimension as in
§6 before computing the scalar/norm quotient. No numeric rank upper
bound or basis is asserted by this specialization.

<a id="s140"></a>

## 140. Local nineteen image

Statements and finite conclusions

**C119.** For f=76X^6-240X^5+5649X^4-10538X^3+5541X^2-1320X+79564, C its smooth projective Y^2=f model and J=Jac(C), C and J have good reduction at19. Under the C118 isomorphism K=Q[a], a^6-12a^4+36a^2+3=0, K19 has ordered unramified components with residue factors Z-2,Z+2,Z^2-2Z-2,Z^2+2Z-2 and degrees1,1,2,2. The entire image V19=delta19(J(Q19)) equals the unramified ordinary-norm kernel in H19=K19*/(K19*^2 Q19*), of F2-dimension2; for every norm-zero h, membership is equivalent to equality of all four normalized valuation parities. In the complete ordered C118 basis b1,...,b9 of G_S, G19={h in G_S:loc19(h) in V19}=span(b1,...,b7), dimension7. For every P in J(Q), delta_Q(P) belongs to G19 and 1<=rank J(Q)<=7.

### Proof

#### T140 — the entire local descent image at 19

2026-09-19. Precise working proof, target E1. Acceptance additionally
requires finite verification and independent semantic review. Source
versions, pages and hypotheses are in sources.md; input-pins.json binds
the accepted premises and primary archives. Arithmetic assertions below
are obligations of the exact certificate, not assumed from this text.

##### 1. Exact statement and premises

Fix

    f(X)=76X^6−240X^5+5649X^4−10538X^3+5541X²−1320X+79564,
    C: Y²=f(X), its smooth projective model, J=Jac(C),
    L=Q[T]/f, K=Q[a], g(a)=a^6−12a^4+36a²+3=0.

C118 supplies a fixed Q-algebra isomorphism L≅K and, for
S={infinity,2,3,5,7,19}, the complete nine-dimensional group G_S in
K*/(K*²Q*), with globally square ordinary norm. Its ordered basis
b1,…,b9 is linear.G_representatives in the pinned C118 certificate;
linear.G_basis records its U-coordinates. This ordering is fixed here.
Put K19=K⊗Q Q19 and H=K19*/(K19*²Q19*). The ordinary norm
N:H→Q19*/Q19*² descends through scalars because [K:Q]=6 is even.

Claim: C and J have good reduction at19. K19 has four unramified field
components E_i with ordered residue factors

    Z−2, Z+2, Z²−2Z−2, Z²+2Z−2,

of degrees d=(1,1,2,2). Normalize v_i(19)=1. The entire local image is

    V19=delta19(J(Q19))=H_unr ∩ ker(N), dim_F2 V19=2,

where H_unr is exactly the subgroup with all four valuation parities
equal. Thus for every h∈ker(N), h∈V19 iff those parities agree. The
complete global preimage is

    G19={h∈G_S:loc19(h)∈V19}=span_F2(b1,…,b7), dim_F2 G19=7.

For EVERY P∈J(Q), delta_Q(P)∈G19, and 1≤rank J(Q)≤7. No height,
affine-support, sign, denominator or primitivity restrictions occur.

Direct premises: C118 (complete global ambient, maps, basis), C116
(delta on Q and all completions, kernel exactly2J and norm-zero image),
C113 (smooth genus2 and rank≥1), C115 (J(Q)_tors=0). Their own E1 trust
limits remain, including certified PARI maximal-order/class-group
completeness in C118. They are not rerun or promoted here.

##### 2. Good reduction, including infinity

Over R=Z19 glue y²=f(x) and v²=q(t), q(t)=t^6 f(1/t), by
 t=1/x, v=y/x³.
The two finite free rank2 covers glue to a finite flat cover of P¹_R,
hence a proper flat curve over R. Finite checks give deg(fbar)=5 and
gcd(fbar,fbar')=1. Since2 is a unit, the special finite chart is
geometrically smooth. The only point not in that chart has t=v=0 and

    q(0)=76≡0 (mod19), q'(0)=−240≡7 (mod19).

The Jacobian criterion gives smoothness there. The special fiber is
geometrically integral: the degree-five polynomial cannot be a square
in the rational function field even after extending constants. The
generic fiber is the accepted smooth C. Thus the family is smooth
proper with geometrically integral curve fibers; the squarefree
degree-five special model also has genus2. This is Stoll's squarefree
binary-form criterion (Definition3.10, p.14). An affine degree drop
has introduced a simple branch at infinity, not bad reduction.
Milne JV Theorem8.1 and continuation (pp.27–28), also the implication
in Corollary12.3's proof (p.39), supply an abelian scheme extending J.
Hence J has good reduction. We do not require 76 to be a 19-adic unit.

##### 3. Complete local algebra, squareclasses and norm

The exact identity is

    g(Z)=(Z−2)(Z+2)(Z²−2Z−2)(Z²+2Z−2)+19.

The four monic factors are pairwise coprime modulo19; the quadratic
discriminants are12, a nonsquare. Hensel factorization gives unique
monic lifts, whose product is g. Each gives an unramified field E_i
with that residue field. Sending a to its root class defines the
ordered component maps. No numerical roots are required. The C118
isomorphism identifies K19 with L⊗Q Q19, so f has exactly four
local irreducible factors, including two of odd degree. Original T
need not be integral at19 for this algebra isomorphism to apply.

For z_i=19^{m_i}u_i∈E_i*, set a_i=m_i mod2; b_i is the square/nonsquare
bit of the residue of unit u_i. Hensel at odd residue characteristic
shows that a unit is square iff its residue is square; thus the full
product squareclass group has coordinates (a1,…,a4,b1,…,b4)∈F2^8.
Put epsilon=(1,1,0,0). The full base scalar image has basis

    scalar19: (1111,0000), scalar2: (0000,1100).

Indeed2 is nonsquare modulo19, and a base nonsquare becomes square
in a residue extension iff its degree is even. The columns are
independent, and 19,2 generate Q19*/Q19*². Thus dim H=6.

The ordinary norm has two bits

    norm valuation = a1+a2,
    norm unit      = b1+b2+b3+b4.

The first follows from v19(N(z))=Σ d_i v_i(z_i). For a nonzero
residue u in F_(19^d), chi19(N(u))=u^((19^d−1)/2)=chi_(19^d)(u).
Reduction commutes with the norm of units and N(19)=19^d. Thus the
unit row has NO degree weights. Both scalar columns lie in the norm
kernel because total degree6 is even. The two norm rows are independent
and descend to H; the full local norm kernel has dimension4.

PS Proposition12.3 (pp.24–25) identifies unramifiedness modulo scalars
with the existence of one base scalar making all component valuations
even. All ramification indices are1, so a must be constant. Remove
that constant using scalar19; hence

    H_unr≅F2^4_b/<epsilon>, dim H_unr=3,
    H_unr∩ker(N)≅{b:Σb_i=0}/<epsilon>, dimension2.

The full norm kernel of dimension4 is different from this dimension2
unramified norm kernel.

##### 4. Why the entire local image is obtained

PS Proposition12.2 (p.24), covering prime2 and residue characteristic19,
uses the good reduction of J to place its ENTIRE descent image in
H_unr. C116 places it in ker(N) and identifies it with J(Q19)/2J(Q19).
There are n=4 irreducible factors, including odd-degree factors;
PS Lemma12.9 (p.28) gives dim J(Q19)[2]=n−2=2. PS Lemma12.10 (p.29)
and |2|_19=1 give #J(Q19)/2J(Q19)=#J(Q19)[2]=4. Therefore the image
has dimension2. Its containment in the dimension2 space of §3 is
equality. No sampled point or divisor span occurs in this proof.

##### 5. Exact localization of the full global basis

All nine pinned representatives are polynomials in the integral a
with coefficients in Z[1/2], hence integral in every E_i. Exact
multiplication-determinant norms, accepted norm-square witnesses,
and residues modulo all four factors are independently checked.
Their norm square roots in order are

    1,1,8,8,10,28,28,19,19.

For an integral z≠0, let nonnegative integers l_i bound v_i(z) below.
A zero residue gives l_i=1; nonzero residue gives v_i=0. The exact
identity v19(N(z))=Σ d_i v_i(z) implies: if Σd_i l_i=v19(N(z)), every
lower bound is attained. The weighted sum of nonnegative differences
is zero. This proves exact valuations without a precision cutoff.

For b1,…,b7 the norm is a 19-adic unit, so all valuations are0. The
last representatives are b8=a²−4 and b9=a²−2a−2, each of norm19².
Their factor remainders give lower bounds (1,1,0,0) and (0,0,1,0).
The weighted sums are2, exhausting the norm valuation; thus these
vectors are the exact valuations.

For i=2,3,4 put lambda_i(z)=v_i(z_i)−v_1(z_1) mod2. Component squares
add even entries and one scalar adds a common entry, so lambda is
well-defined on H. Every G_S class has globally, hence locally, square
norm. By §4 its localization is in V19 iff all lambda_i vanish.
The exact matrix on the nine ordered global basis classes is

    lambda_2: 0 0 0 0 0 0 0 0 0
    lambda_3: 0 0 0 0 0 0 0 1 1
    lambda_4: 0 0 0 0 0 0 0 1 0.

The certificate uses differences from component4 instead: its three rows
have last columns (1,0),(1,0),(0,1). Adding the first such row to each
of the other two, and retaining the first row, gives exactly the same
three conditions as above. These conventions therefore have identical
kernels. The displayed final2×2 submatrix has rank2. Equivalently a combination with
last coefficients e8,e9 has parity vector (e8,e8,e9,0), which is
constant iff e8=e9=0. C118's COMPLETE independent basis then gives
G19=span(b1,…,b7), dimension7. Individual global unit characters are
unnecessary because all these norms are already globally square.

##### 6. Universal rational consequence and limits

Descent commutes with localization (PS diagram(23), p.29, or base change
of the closed-point norm evaluations). For every P∈J(Q), C118 places
delta_Q(P) in G_S; its localization is delta19(P), hence in V19. Thus
delta_Q(P)∈G19 for every rational Jacobian class. C116 injects J(Q)/2J(Q)
into G19. Mordell–Weil finite generation (Milne AV Remark20.11, p.45)
and C115 torsion zero give dim J(Q)/2J(Q)=rank J(Q)≤7. C113 gives1≤rank.

This is a universal working argument at E1. Independent finite checks
verify specialized arithmetic hypotheses, not every source theorem.
No full Selmer group, exact rank, rational-point census, remaining cube
class exclusion or Beal conclusion follows. The two remaining cube
classes from T136 still require work.

##### 7. Falsification obligations

The preflight precedes this proof. The finite checks must reject a
wrong chart test, missing/repeated factor, wrong scalar column,
degree-weighted unit norm, unsaturated valuation lower bounds, norm
mismatch or enlarged global preimage. Equal scalar valuation parities
are a positive boundary; norm-zero classes outside the unramified
subgroup are a negative boundary. The final index records actual
control results and independent semantic review. They are not assumed
from this text.

### Sources

#### T140 — good reduction and the complete local image at 19

2026-09-19. Primary-source applicability memo, not claim acceptance.
Only this new file is written. The archived sources were inspected directly;
no mathematical computation, new download, state change or Git mutation
was performed. The finite factorization and localization certificates
remain the responsibility of the producer/checker and root proof.

**Verdict:** the good-reduction shortcut is valid. Once the degree-five
squarefree reduction and simple infinity branch are certified, the curve
and its Jacobian have good reduction at 19. With an unramified local
algebra and at least one odd-degree component, the complete descent image
equals the unramified ordinary-norm kernel by inclusion and equal dimension.
No search for divisor classes is needed for that equality.

##### 1. Sources, versions and exact locators

All paths below refer to existing, unchanged T137 archives. The date of
inspection is 2026-09-19; no assertion about a newer version is needed.

| Primary source | Version and locators used | Stable public link and pinned PDF |
|---|---|---|
| Michael Stoll, *Arithmetic of Hyperelliptic Curves* | Summer Semester 2019 notes, screen version 8 July 2020, 16:23. Definition 2.2, p. 5; standard charts and infinity, p. 6; Theorem 3.8 (Hensel), p. 13; Corollary 3.9 and Definition 3.10, p. 14. | [Author PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf); `../t137-third-sextic-nontorsion-v1/references/stoll-arithmetic-hyperelliptic-2020.pdf`, SHA256 `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a`. |
| J. S. Milne, *Jacobian Varieties* | Corrected author version 12 June 2021 of Chapter VII in *Arithmetic Geometry* (1986), pp. 167–212. Theorem 8.1 and its continuation, PDF pp. 27–28; Corollary 12.3 proof, p. 39. | [Author PDF](https://www.jmilne.org/math/xnotes/JVs.pdf); `../t137-third-sextic-nontorsion-v1/references/milne-jacobian-varieties.pdf`, SHA256 `36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486`. |
| Bjorn Poonen and Edward F. Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line* (PS) | Author manuscript 10 February 1997, 40 pages; its first page records final publication in *J. Reine Angew. Math.* 488 (1997), 141–188. Proposition 12.1, p. 23; local definition and Propositions 12.2–12.3, pp. 24–25; Lemma 12.9, p. 28; Lemma 12.10 and diagram (23), p. 29. | [Author PDF](https://math.mit.edu/~poonen/papers/descent.pdf); `../t137-third-sextic-nontorsion-v1/scout-sources/poonen-schaefer-descent-1997.pdf`, SHA256 `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454`. |

Page references use these author layouts. Stoll is a lecture-note source;
the other two publication identities are recorded in their author copies.
The following elementary finite-field and linear-algebra calculations
are labelled as deductions rather than attributed as printed assertions.

##### 2. Accepted inputs and new finite obligations

Use C116 for the map on all classes and the injection
`J(Q19)/2J(Q19)→H`, where `H=L19*/(L19*² Q19*)`, together with its
ordinary norm kernel. Use C113 for the fixed smooth projective genus-two
curve and C118 for the global ambient group and algebra maps. C118's
unramified components at 19 do **not** alone prove good reduction of J.

The fixed polynomial is

    f(X)=76X^6−240X^5+5649X^4−10538X^3+5541X^2−1320X+79564.

The new finite model checks are that f modulo 19 has degree exactly 5
and gcd(fbar,fbar')=1, and that the reciprocal chart has a simple zero
at infinity. A gcd of degree zero means squarefree; it does not mean
the zero polynomial. The local decomposition must supply its complete
number n of field components, residue degrees d_i and explicit maps.
The task records four unramified components from C118; the argument
below is given for general n and does not assume their individual degrees.

No positivity or primitivity assumption is imposed: the target is the
entire group J(Q19), then all rational classes through localization.

##### 3. Why the degree drop can give good reduction

**Source statement:** Stoll Definition 3.10, p. 14 uses a squarefree
reduced **binary form** of degree 2g+2 at an odd prime. It does not
require the same degree in the affine polynomial fbar. Definition 2.2
and p. 6 explicitly allow affine degree 2g+1 and a single infinity point.
Only the sufficient positive good-reduction assertion is used here.

**Application to be checked with finite witnesses:** let R=Z19 and

    F(X,Z)=Z^6 f(X/Z),
    q(t)=t^6 f(1/t).

Glue the two charts

    y^2=f(x),                 v^2=q(t),
    t=1/x,                    v=y/x^3.

Each chart is finite free of rank 2 over the corresponding affine chart
of P^1_R. They glue to a finite flat double cover of P^1_R, hence a
projective flat family over R. On the special finite chart, squarefreeness
of fbar and 2≠0 in F19 make the curve geometrically smooth. At infinity,

    q(0)=76,                 q'(0)=−240.

The special point t=v=0 has nonzero partial derivative in t because
19 divides 76 but not 240. Thus it is a smooth point with a simple
branch above infinity. Equivalently, Fbar has one factor Z, not Z²,
and its remaining finite branch divisor is squarefree. The degree-five
special polynomial is not a square even over an algebraic closure, so
the special fiber is geometrically integral. The generic fiber is the
accepted smooth genus-two model. The chart Jacobian criterion therefore
gives a smooth projective family, not just a nonsingular affine chart.

**Good reduction of J:** Milne Theorem 8.1 applies to a projective flat
family with integral curve fibers. Its continuation on p. 28 says that
the relative Jacobian commutes with base change and is an abelian scheme
when the curve family is smooth. Thus its generic fiber is J and J has
good reduction. Milne's proof of Corollary 12.3, p. 39 states this same
curve-to-Jacobian good-reduction implication over a discrete valuation ring.
This is independent of whether the original affine leading coefficient
was a 19-adic unit.

**Optional direct witness for the odd-factor hypothesis:** Stoll
Theorem 3.8, p. 13 applies to q at its simple reduced root 0. It gives
t*∈19R with q(t*)=0. Since q(0)=76 is nonzero in Q19, t*≠0, and
f(1/t*)=0. Thus f has a linear factor over Q19. This argument certifies
the odd-factor hypothesis once the two elementary congruences above are
checked; it does not determine the full factor pattern or count n.

The generic covering in C116 still has affine degree 6 and is unramified
over its generic infinity fiber. A branch appearing in the special fiber
does not violate the generic-field hypotheses used in that accepted map.

##### 4. Exact source statements for the local image

In PS the covering/descent prime is p=2, while the residue characteristic
here is 19. They must not be confused.

- **Proposition 12.2, p. 24:** over a local field of finite residue
  characteristic different from p, if J has good reduction, the entire
  `(x−T)` image of Pic^0 is unramified. Via C116's Pic^0 identification
  this applies to all J(Q19). Proposition 12.4 is the global consequence;
  the direct local result needed here is Proposition 12.2.
- **Proposition 12.3, pp. 24–25:** in `L*/L*^p`, unramified means each
  component's fractional principal ideal is a p-th power. In
  `L*/(L*^p k*)`, it means that multiplication by one fractional ideal
  of k makes every component ideal a p-th power. Its remark permits a
  base-field element instead of the ideal because the local base is a PID.
- **Proposition 12.1, p. 23:** the image is in the ordinary norm kernel
  in our squarefree p=2 situation, as already recorded by C116.
- **Lemma 12.9, p. 28:** if n is the number of distinct irreducible
  factors of f over the base field and at least one has degree prime
  to p, then `dim J(k)[phi]=n−2`. The odd-degree hypothesis is essential.
- **Lemma 12.10, p. 29:** for a completion k_v of a number field,
  `#J(k_v)/phi J(k_v)=|p|_v^(−g[k_v:Q_ell]/(p−1)) #J(k_v)[phi]`.
  With k_v=Q19, p=2 and phi=[2], the absolute-value factor is 1.

Hence, once the complete n and an odd factor are certified, C116 gives

    dim_F2 delta_19(J(Q19))=dim_F2 J(Q19)/2J(Q19)=n−2.

This cardinality formula itself requires no good reduction; good reduction
is used separately for the inclusion in the unramified subgroup.

##### 5. Local squareclasses, scalar image and norm: explicit deductions

Write `L19=∏_{i=1}^n E_i`, with each E_i/Q19 unramified of degree d_i
and residue field k_i=F_(19^d_i). Their degrees sum to 6. Normalize each
valuation by v_i(19)=1. For z_i≠0 write

    z_i=19^m_i u_i,          u_i a unit,
    a_i=m_i mod 2,
    (−1)^b_i=chi_i(ubar_i),  b_i∈F2.

Hensel's theorem over the complete DVR O_{E_i} shows that a unit is a
square exactly when its residue is a square: the derivative at a nonzero
residue root is a unit since 19 is odd. Together with valuation parity
and the cyclic finite-field multiplicative group, this gives
`E_i*/E_i*²≅F2^2`. This is the same argument as Stoll Corollary 3.9,
p. 14, applied to E_i; the cited theorem is stated for a complete DVR.

Let `epsilon_i=d_i mod 2`, and choose any nonsquare unit eta of Q19.
The two scalar squareclass columns are

    19  ↦ (a,b)=(1_n,0),
    eta ↦ (a,b)=(0,epsilon).

The second formula follows because a base residue nonsquare becomes a
square in k_i exactly when d_i is even. If at least one degree is odd,
epsilon≠0, so these columns are independent. The correct quotient is

    H≅(F2^n_a⊕F2^n_b)/span{(1_n,0),(0,epsilon)}.

For the ordinary norm the valuation bit is `Σ d_i a_i=epsilon·a`.
The unit bit is **Σ b_i**, without degree weights. Indeed, for a residue
unit u in F_(19^d),

    chi_19(Norm(u))
      =(u^((19^d−1)/(19−1)))^((19−1)/2)
      =u^((19^d−1)/2)=chi_(19^d)(u).

Reduction commutes with the unit norm (determinant of multiplication),
and Norm(19)=19^d, so this supplies the full two-bit norm formula.
Confusing the degree-weighted valuation row with the unweighted unit
row would give the wrong target. Both scalar columns have zero norm
class because `Σ d_i=6` and hence `Σ epsilon_i=0` in F2.

**Unramified subgroup:** Proposition 12.3 permits multiplication by one
base scalar, which adds the same valuation parity to every component
because all ramification indices are 1. Thus a class in H is unramified
exactly when a is constant. Remove that constant with the scalar 19.
The remaining unit-vector class is determined modulo epsilon:

    H_unr≅F2^n_b/<epsilon>,
    H_unr∩ker(N)≅ker(b↦Σb_i)/<epsilon>.

When epsilon≠0, it belongs to the kernel of the nonzero sum functional;
therefore this unramified ordinary-norm kernel has dimension n−2.
For n=4 it has dimension 2, regardless of the particular degrees,
provided the stated odd-factor and unramified hypotheses hold. This
does not assume that all four degrees are odd.

Combining the source inclusion in §4 with this dimension and the source
dimension of the injective descent image proves the equality

    delta_19(J(Q19)) = H_unr∩ker(N).

No sampled symbols, unproved generator search or finite-to-infinite
extrapolation enters this equality. If the good-reduction or factor
hypotheses failed, the equality would not follow by this argument.

##### 6. Consequence for restricting the already norm-zero global group

Every element of G_S has globally square norm by C118; its localized
norm is therefore square. For these classes, membership in the full
local image is equivalent to unramifiedness alone. Define parity
characters, for i=2,...,n,

    lambda_i(z)=v_i(z_i)−v_1(z_1) mod 2.

They are unchanged by component squares or a diagonal Q19* scalar,
so they are well-defined on H and on localized global classes. Then

    G19 = kernel((lambda_2,...,lambda_n):G_S→F2^(n−1)).

This allows localization of the global basis to use exact valuations;
residue-unit characters on each global generator are not needed to
impose this condition. Residue characters above establish the complete
local squareclass/norm theory, not a heuristic point-sampling criterion.

There is one automatic relation on norm-zero input:

    Σ_{i=2}^n epsilon_i lambda_i=0.

It follows from epsilon·a=0 and Σε_i=0. Its coefficient vector is
nonzero when some d_i is odd, since then there are at least two odd
degrees. Consequently the restriction rank is at most n−2 (at n=4,
at most 2). The actual rank on the global basis must still be computed;
no positive rank or numeric global dimension drop is presumed here.

##### 7. Exact valuation shortcut from integral representatives and norms

The root subsequently reported the pilot factorization degrees (1,1,2,2)
and the following proposed finite data. They are stated as certificate
obligations here, not independently recomputed or accepted by this memo.
Use the accepted integral generator a with

    g(X)=X^6−12X^4+36X^2+3,
    q_minus(X)=X^2−2X−2,       q_plus(X)=X^2+2X−2,
    g(X)=(X−2)(X+2)q_minus(X)q_plus(X)+19.

Once the exact identity and the distinct irreducible factors modulo 19
are checked, order the components by X−2, X+2, q_minus, q_plus.
Hensel factorization supplies the actual unramified local factors of
degrees d=(1,1,2,2). No numerical root approximation is needed to
identify their residue fields or to use the next argument.

**Elementary deduction, lower bounds exhausting the norm valuation.**
For any z integral at 19 in every component, all v_i(z) are nonnegative
integers, and the norm formula of §5 gives the exact integer equality

    v19(Norm_{K/Q}(z))=Σ_i d_i v_i(z).

Suppose residue computations establish v_i(z)≥l_i≥0. If the verified
norm valuation equals Σ_i d_i l_i, then every inequality is equality:
the sum of the nonnegative numbers d_i(v_i(z)−l_i) is zero. In
particular, a 19-adic unit norm forces every component valuation to be
zero. This gives exact valuations, not just their parities.

For the reported global basis b1,...,b9, the proposed finite witnesses
are coefficients in Z[1/2][a] for all representatives, unit norms at
19 for b1,...,b7, and

    b8=a^2−4,       Norm(b8)=19^2,
    b9=q_minus(a),  Norm(b9)=19^2.

The coefficient condition proves 19-adic integrality because a is an
algebraic integer and 2 is a 19-adic unit. The finite residue factors
give lower bounds (1,1,0,0) for b8 and (0,0,1,0) for b9. Their
degree-weighted sums are both 2, exhausting the reported norm valuation.
Thus, if these finite identities and norm values pass the checker,

    v(b1)=...=v(b7)=(0,0,0,0),
    v(b8)=(1,1,0,0),          v(b9)=(0,0,1,0).

Here epsilon=(1,1,0,0); the automatic parity relation is lambda_2=0.
On b8,b9 the remaining two character rows are

                 b8 b9
    lambda_3      1  1
    lambda_4      1  0.

They are independent, while the first seven columns are zero. With
C118's complete nine-dimensional global basis, these checked data
would prove that the full global preimage is exactly the span of
b1,...,b7, of dimension 7. This is a deduction from full local-image
equality plus finite witnesses; it is not an assumption of the source
audit. Degree weights belong to the **valuation** norm only; the unit
norm remains the unweighted sum proved in §5.

##### 8. Required finite witnesses and remaining scope

To apply the equality, the package must verify the two smooth charts,
the full local decomposition (not just the degree-five reduction of
the original f), all component degrees and unramified maps, and the
odd-factor hypothesis by factor data or the Hensel argument in §3.
The original nonmonic generator need not be integral at 19; localizing
the accepted K model requires its exact map from the original algebra.

For the integral representatives in §7, exact global norms and residue
divisibility already settle all valuations. Independent finite arithmetic
should check those coefficient, product, norm and coprimality identities,
then the parity matrix and its complete kernel in G_S. No numerical
19-adic precision schema is needed along this successful route. Generic
Hensel factorization is used only to justify the actual local components.
If a purported norm identity or integrality condition fails, residue
vanishing alone remains only a lower valuation bound and cannot replace
the missing exact valuation argument.

The source applicability has no unresolved obstruction after the stated
finite hypotheses. Their successful certificates, the complete global
kernel computation and the root's universal proof still require review.
This memo accepts no task or claim, gives no point census and does not
identify the full Selmer group. It improves the sufficient reduction
criterion used at T137: that task excluded 19 from its degree-six count
routine and did not assert bad reduction there.

<a id="s141"></a>

## 141. Local seven image

Statements and finite conclusions

**C120.** For f=76X^6-240X^5+5649X^4-10538X^3+5541X^2-1320X+79564, C its smooth projective Y^2=f model and J=Jac(C), use the C118 field K=Q[a], g=a^6-12a^4+36a^2+3 and complete ordered seven-dimensional G19 of C119. Let r be the unique Q7 root of g congruent1 mod7, Delta=24-3r^2 and pi^2=Delta. In ordered components a=(r,-r,(-r+pi)/2,(r+pi)/2), with uniformizers7,7,pi,pi and raw valuation/unit bits, the full scalar image is spanned by(1100;0000),(0000;1111). The ENTIRE V7=delta7(J(Q7)) is spanned by(0011;0000),(1001;1001), realized by a point of x144 minus P+=(-2,540) and a degree-two closed point of x=4+sqrt7 minus2P+. The COMPLETE G19,7={h in G19:loc7(h) in V7} has dimension5 with an explicit certified basis. For EVERY P in J(Q), delta_Q(P) is in G19,7 and1<=rank J(Q)<=5.

### Proof

#### T141 — full descent image at7 and complete global restriction

2026-09-19. Working proof, target E1. The two pilots and the full logged independent
finite check have passed; semantic review is the remaining acceptance step. Source versions, exact locators and local
algebra deductions are in sources.md; input-pins.json binds the premises.

##### 1. Fixed objects, full domain and accepted premises

Let f=76X^6−240X^5+5649X^4−10538X^3+5541X²−1320X+79564,
C its smooth projective Y²=f model, J=Jac(C), P+=(-2,540).
Use the C118 isomorphism L=Q[T]/f≅K=Q[a], with
 g(a)=a^6−12a^4+36a²+3=0,
 T=(56+180a−207a²+39a³+33a⁴−12a⁵)/38.
C119 supplies the COMPLETE seven-dimensional G19 in K*/(K*²Q*), with
basis b1,…,b7 from the ordered C118 G basis. Its inclusion contains
delta_Q(P) for EVERY P∈J(Q). The prior certificate identifies this
basis; it is not inferred merely from the names of generators.

C116 defines delta over Q and every completion on ALL Jacobian classes,
with kernel exactly2J and image in the ordinary norm kernel. Its
closed-point norms, degree-zero normalization and moving lemma are
accepted inputs. C113 supplies genus2 and rank≥1; C115 gives zero
rational torsion. C118's global completeness and explicit PARI trust
remain inherited E1 dependencies. No positivity, height, primitivity,
affine-support or denominator restriction is imposed on P.

Put H7=K7*/(K7*²Q7*), K7=K⊗Q Q7, and V7=delta7(J(Q7)). The C120 statement is: the ENTIRE V7 is the span of
w1=(0011;0000), w2=(1001;1001) in the fixed local scalar quotient
specified below; the COMPLETE G19,7={h∈G19:loc7(h)∈V7} has dimension5;
for EVERY P∈J(Q), delta_Q(P)∈G19,7 and1≤rank J(Q)≤5. All source and
finite conclusions below are needed; a partial span does not suffice.

##### 2. Exact local model from one simple Hensel root

For an indeterminate R, the exact polynomial identity is
 (A²−R²)(A²+RA+R²−6)(A²−RA+R²−6)=g(A)−g(R).
Modulo7, g has simple roots1,−1 and repeated residues3,−3. Its derivative
at1 is2. There is a unique r∈Z7 with g(r)=0 and r≡1mod7. The finite
certificate gives r_N≡36mod49, g(r_N)≡0mod7^N and g'(r_N) a unit.
Hensel gives r≡r_N mod7^N, as well as the unique root used throughout.
The pilot's displayed approximate factorization is not used as a proof.

Set Δ=24−3r². Since r≡36mod49, Δ≡7mod49, so Δ=7μ with μ≡1mod7.
The two quadratics in the identity have discriminantΔ of odd valuation;
they are irreducible. The four distinct factors exhaust g and give

    K7 ≅ Q7 × Q7 × E × E, E=Q7(π), π²=Δ,
    a ↦ (r,−r,(-r+π)/2,(r+π)/2).

Both copies of E have the stated choice of π. The residue fields are
all F7, with ramification indices(1,1,2,2). The original f has the
same local factor degrees(1,1,2,2) through the accepted isomorphism.
No good-reduction assertion at7 enters this proof.

For z=A+Bπ in E, w(z)=min(2v7(A),2v7(B)+1), taking v7(0)=infinity.
The terms have different parity and cannot cancel. Equivalently the
norm A²−B²Δ has this 7-adic valuation. This proves multiplicativity
and the valuation ring Z7+Z7π, with uniformizerπ and residue F7.
It is complete in its two coordinates; Hensel applies. For w(z)=2m
its normalized unit residue is (A/7^m)μ^(−m); for w(z)=2m+1 it is
(B/7^m)μ^(−m). Here μ≡1, including for negative m. A nonzero element
is square iff its valuation is even and this residue is a square.

##### 3. Exact finite precision, scalar image and ordinary norm

If H(R) is a nonzero rational polynomial and c is the minimum valuation
of its nonzero coefficients, then
 v7(H(r)−H(r_N))≥N+c.
Factor r^j−r_N^j to prove this term by term; denominators are included
in c. An observed valuation strictly smaller than N+c is exact and
certifies the leading unit residue. Otherwise the bound is retained
without pretending the value is zero. An identically zero polynomial
can be recognized only by its exact coefficients.

For each h(a) exact polynomial substitution/reduction gives u(r)+v(r)π
in either quadratic component. Bound the two coefficient errors
separately. A finite exact dominant term is accepted only if its weighted
valuation is strictly below the lower bound for any unresolved term.
Parity precludes cancellation when both are resolved. This establishes
the actual squareclass of h, including negative valuations, without
interpreting a truncated zero as an exact root. Increasing a discovery
cutoff cannot replace this strict certificate condition.

Order raw squareclass bits as(a1,a2,a3,a4;b1,b2,b3,b4), for valuation
parity and nonsquare unit residue. The eight-dimensional product is
quotiented by the FULL scalar image generated by
 s7=(1100;0000), s3=(0000;1111).
Indeed7 has w=2 in E and unit μ^(-1)≡1, while3 remains nonsquare in
all four F7 residue fields. These columns are independent, so dimH7=6.

The ordinary norm has bits
 a1+a2+a3+a4, and b1+b2+a3+a4.
For E, N(π)=−Δ has valuation1 and nonsquare unit residue−1; the norm
of a unit has square residue. The rows kill both scalar columns and
are independent. Thus the full local norm kernel has dimension4.
Norms alone cannot recover ramified unit bits:3 is nonsquare in E but
has norm9. Common valuation parity, used in T140, is invalid here.

##### 4. Full image dimension and actual witnesses

There are four local irreducible factors, with odd-degree factors.
PS Lemma12.9 gives dim J(Q7)[2]=4−2=2. PS Lemma12.10, since|2|_7=1,
gives #J(Q7)/2J(Q7)=#J(Q7)[2]=4. Neither requires good reduction.
C116 therefore gives dimV7=2. It suffices to exhibit two genuine
symbols independent modulo BOTH scalar columns.

For rational x with f(x) nonzero, an even valuation and square normalized
residue certify y∈Q7 with y²=f(x). The good divisor[(x,y)−P+] has symbol
 [(x−T)/(-2−T)].
The checker evaluates the two factors separately and XORs their classes.
Dropping the basepoint factor would give the wrong symbol. Its ordinary
norm is f(x)/540²; the leading76 cancels in degree zero.

Degree-two closed points are also permitted by C116. For F=Q7(ρ),
ρ²=7d, d∈{1,3}, choose x=c0+c1ρ with c1≠0. Evaluate f(x)=u+vρ
exactly in F. The valuation formula is the same as in §2, but normalized
residue includes d^(−m); it cannot be omitted for d=3. If the value is
nonzero with even valuation and square residue, Hensel gives y∈F.
Because x generates F, this point has residue degree exactly2.
Its closed-point divisor minus2[P+] has symbol
 [(T−c0)²−7d*c1²].
This is the tensor-algebra norm of x−T, with the actual square denominator
(-2−T)² removed. It remains valid if F⊗K7 is a product. Its ordinary
norm is N_F/Q7(f(x))/76², a square; the normalized degree-zero symbol
has norm N_F/Q7(f(x))/540^4.

The logged canonical run independently confirms the following two
witnesses and all their finite data. First choose x=144. Exactly
 f(144)=665161081742668, v7(f(144))=4,
and its normalized unit residue is4 (square root residue2). Thus a
Q7-point exists and gives the first degree-zero symbol. The second
witness has d=1,c0=4,c1=1:
 f(4+ρ)=7³(17140+6390ρ)=ρ^6(17140+6390ρ),
whose unit residue4 is square. Its symbol is T²−8T+9. In the fixed
local coordinates their raw symbol vectors are
 w1=(0011;0000), w2=(1001;1001).
The basepoint factor alone has raw vector(0000;0100) and is included
in the rational witness. The degree-two witness denominator is squared.
The three valuation vectors of s7,w1,w2 are independent, while s3 has
zero valuation and nonzero unit vector. Hence s7,s3,w1,w2 have rank4,
so w1,w2 have rank2 in H7. These finite localizations pass the
independent checker, and §4 proves that they span the ENTIRE V7. The finite
search found only rank1 among its686 rational candidates; this observation
is not used as a universal classification of all rational local points.

##### 5. Global preimage and universal rank consequence

Once the two actual raw symbols w1,w2 have rank2 modulo scalars, their
span is V7 by §4. Let B be the span of s7,s3,w1,w2 in F2^8. For each
of the seven fixed global basis representatives, certify its raw vector
using §§2–3. For EVERY mask m∈F2^7, local membership is exactly that
the summed vector lies in B. Checking all128 masks and the complete
kernel basis therefore identifies the entire G19,7, not a sampled set.
The dimension is exactly5, as can already be deduced from two finite
unit rows plus the norm bound. In the ordered component residues
(1,−1,3,−3), b1 has residues(5,6,1,5), and b2 has(3,3,6,2).
All are nonzero, giving raw vectors(0000;1101) and(0000;1110).
The valuation columns of s7,w1,w2 are independent. Hence the unit-only
part of B is exactly{0000;0000, 0000;1111}. Neither of these two unit
rows nor their sum0011 lies in that part. Thus b1,b2 have independent
images modulo V7. Conversely all G19 classes have square ordinary norm,
so their images moduloV7 lie in the two-dimensional quotient
ker(N:H7→Q7*/Q7*²)/V7 (dimensions4−2). The restriction rank is exactly2;
rank-nullity on the complete seven-dimensional G19 gives dimG19,7=5.
The full finite certificate additionally gives a complete basis and
exact field representatives, verified against all128 masks. The raw
localization rows of b1,...,b7, respectively, are

    (0000;1101), (0000;1110), (0000;1101), (0000;0000),
    (0000;1100), (0011;1111), (1001;1011).

The complete membership equations for m=(m1,...,m7) are

    m1+m2+m3+m7=0,   m2+m5=0  (in F2).

Thus a complete ordered basis c1,...,c5 for G19,7 is

    c1=b1*b7, c2=b2*b5*b7, c3=b3*b7, c4=b4, c5=b6,

with seven-coordinate rows 1000001, 0100101, 0010001, 0001000,
0000010. Exactly32 of128 masks pass. All products are in K*/(K*²Q*).
The certificate supplies their exact ascending coefficients in 1,a,...,a^5,
their expanded nine-dimensional G and seventeen-dimensional U coordinates,
and norm square roots28,280,224,8,28. The independent checker recomputes
the products and determinant norms. These five classes are independent
because their rows are independent in the accepted G19 basis.

PS localization compatibility and C119 then place delta_Q(P) in G19,7
for EVERY rational Jacobian class. C116 injects J(Q)/2J(Q) into that
space. Mordell–Weil finite generation and C115 give rank J(Q)=
dim J(Q)/2J(Q)≤dimG19,7; C113 supplies the lower bound1.
Therefore **1≤rank J(Q)≤5**.

The canonical certificate is runs/canonical-v1/certificate.json, SHA256
30490929e373b55e2d740d861d210063b96841526a2994460121e73e8d8c3697;
the independent result checked.json has SHA256
b7dc35aa732e576180e4ca099a11be665de7ce9cba6ca257efcef8aa21d078a5.
Both stages returned0 from source commit62a7d56009f5b983adcf2a6aaa26a3137f6685fd.
The checker accepted all256 local vectors, all128 global masks,16 boundary
controls and33 semantic rejections, in addition to8 generic reference groups.

##### 6. Evidence limits and falsification

This is a source-based universal E1 argument. Its independent finite
checker must establish the exact model, strict error bounds, unit and
scalar conventions, genuine point existence, full witness rank and
complete global preimage. Mutations must cover false roots, inadequate
precision, zero confusion, ramified units, missing degree-zero factors,
false points/degrees, scalar dependencies and enlarged/incomplete kernels.
The point-only search may be insufficient; that limitation is neither
a full-image theorem nor a failure of the degree-two route.

No finite check here independently proves all source theorems. No E3,
E4/E5, exact rank, full Selmer group, generator/saturation claim, rational-
point census, cube-class exclusion or Beal conclusion follows merely
from this local restriction. Both remaining cube classes still need work.

### Sources

#### T141 — complete local image at 7: source applicability

2026-09-19. Source memo, not claim acceptance. Only this new file is
written. The preflight, accepted T138–T140 arguments and archived primary
texts were read; no new arithmetic run, download, state or Git mutation
was performed. Proposed numerical model conditions below remain finite
obligations for the producer/checker, even where a hand prediction is given.

**Verdict:** the sources cover the full domain. PS Lemmas 12.9–12.10
and C116 give `dim V7=2` without good reduction. Two genuine divisor symbols
independent in the correctly formed scalar quotient therefore certify
the entire local image. Stoll's general Hensel theorem, together with the
elementary quadratic-field and error arguments below, suffices to certify
the suggested one-root model using exact integers and rational polynomials.
There is no missing theorem requiring a new source or CAS local-field oracle.

##### 1. Primary sources and versions

Page numbers refer to the pinned author layouts, not journal pagination.
Existing archive bytes remain unchanged. Inspection date: 2026-09-19.

| Source | Exact version, status and relevant locators | Stable link and existing archive |
|---|---|---|
| Bjorn Poonen and Edward F. Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line* (PS) | Author manuscript dated 10 February 1997, 40 pages. Its first page records final publication in *J. Reine Angew. Math.* 488 (1997), 141–188. §5, pp. 7–9; Proposition 12.1, p. 23; Lemma 12.9, p. 28; Lemma 12.10 and diagram (23), p. 29. | [Author PDF](https://math.mit.edu/~poonen/papers/descent.pdf), `../t137-third-sextic-nontorsion-v1/scout-sources/poonen-schaefer-descent-1997.pdf`; SHA256 `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454`. |
| Michael Stoll, *Arithmetic of Hyperelliptic Curves* | University of Bayreuth, Summer Semester 2019 lecture notes; screen version 8 July 2020, 16:23, 46 pages. Theorem 3.8, p. 13, and Corollary 3.9, p. 14. This is the named lecture-note version, with no claim about later revisions. | [Author PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf), `../t137-third-sextic-nontorsion-v1/references/stoll-arithmetic-hyperelliptic-2020.pdf`; SHA256 `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a`. |

PS gives the descent theorems; Stoll gives Hensel and the odd-prime square
criterion. The ramified-coordinate formulas and precision bounds below
are explicit deductions, not assertions quoted from either author.
No source software is needed: the proposed certificate consists of finite
rational identities, congruences and binary linear algebra. Stoll's later
odd-degree descent setup is not substituted for this even sextic.

##### 2. Domain, accepted inputs and complete-image dimension

Use the fixed C, J, f and isomorphism `L=Q[T]/f ≅ K=Q[a]/g` from C118,
where

    f=76X^6−240X^5+5649X^4−10538X^3+5541X^2−1320X+79564,
    g=X^6−12X^4+36X^2+3.

C113 supplies the smooth projective genus-two curve and `P+=(-2,540)`.
C116 already supplies, for Q and EVERY completion, the good-divisor map

    delta_k:J(k) → H_k=L_k*/(L_k*² k*)

with kernel exactly `2J(k)` and image in the ordinary algebra-norm kernel.
Its degree-one/Picard and even-sextic hypotheses are accepted inputs, not
reopened here. C118 supplies four field components at 7 and the complete
global ambient. C119 supplies `G19=span(b1,…,b7)`, containing every global
descent class. No raw, uncertified individual ideal labels are needed.

**Source statements:** PS Lemma 12.9 assumes that f has n distinct
irreducible factors over k and at least one has degree prime to the
cover prime p; then `dim J(k)[phi]=n−2`. In our cover p=2 and phi=2.
Lemma 12.10 gives, for a number-field completion k_v above ell,

    #J(k_v)/phi J(k_v)
      = |p|_v^(−genus·[k_v:Q_ell]/(p−1)) #J(k_v)[phi],

where the absolute value extends the usual one on Q_ell. Neither lemma
requires good reduction. The paper's characteristic/root-of-unity
hypotheses hold over Q7 by C116.

**Application:** four positive component degrees sum to six, so some
degree is odd. The isomorphism with K preserves the factor count for f.
Thus `dim J(Q7)[2]=4−2=2`; since `|2|_7=1`, the quotient also has
dimension two. C116 makes its image `V7=delta_7(J(Q7))` have dimension
two. This includes ALL classes in J(Q7), not merely classes represented
by rational-x points found in a bounded search. No integrality,
positivity, primitivity, height or good-reduction restriction is imposed.

##### 3. Hensel and the proposed exact local algebra

**Source statement:** Stoll Theorem 3.8 applies to any complete DVR.
A simple residue root lifts uniquely. Its factor form also lifts a
coprime residue factorization with a specified monic factor. The source
proves the root form and leaves the factor form as an exercise; the
one-root route below needs only the proved root form.

**Finite model obligations, not numerical conclusions of this memo:**
check the proposed reduction

    gbar=(Z−1)(Z+1)(Z−3)^2(Z+3)^2 over F7;

exhibit an integer `r_N`, N≥2, with `r_N≡36 mod49`,
`g(r_N)≡0 mod7^N` and `g'(r_N)` a 7-adic unit. Hensel then gives the
unique `r∈Z7`, `g(r)=0`, `r≡1 mod7`, and `r≡r_N mod7^N`.
Indeed `g(r_N)−g(r)=(r_N−r)U` with U a unit, so the stated residual
congruence proves the approximation bound; a printed p-adic string does not.

Check the exact polynomial identity with an indeterminate R:

    (Z²−R²)(Z²+RZ+R²−6)(Z²−RZ+R²−6)=g(Z)−g(R).

With `Delta=24−3r²`, independently check from the residue condition that
`Delta≡7 mod49`. Then `Delta=7 mu`, `mu∈Z7*`, `mu≡1 mod7`.
The quadratic factors have discriminant Delta, of odd valuation, hence
are irreducible by Stoll Corollary 3.9. The four factors are distinct and
exhaust degree six. A complete ordered algebra is consequently

    K⊗Q7 ≅ Q7 × Q7 × E × E,       E=Q7[pi]/(pi²−Delta),
    a ↦ (r, −r, (−r+pi)/2, (r+pi)/2).

The last two E's are separate copies with their indicated coordinate pi.
Replacing pi by its negative without transporting the coordinate rules
would change some unit bits; the certificate must fix these embeddings.
This is an exact algebra specified by a unique Hensel root, not a claim
that a finite approximate quadratic factor is itself the actual factor.

**Elementary DVR verification:** for `z=A+B pi≠0`, A,B∈Q7, put

    w(z)=min(2 v7(A), 2 v7(B)+1),       v7(0)=+infinity.

The two finite candidates have different parity. Since
`N_E/Q7(z)=A²−B² Delta`, its valuation is exactly this minimum, so w
is multiplicative; the displayed formula also proves the ultrametric
inequality. Its valuation ring is `Z7+Z7 pi`, it is complete by the two
coordinates, pi is a uniformizer, and the residue field is F7 via
`A+B pi ↦ A mod7`. In particular `w(7)=2`: these are ramified quadratic
components with e=2, f=1. This proves the local-ring assertions needed
for Hensel directly, without importing a CAS maximal-order convention.

##### 4. Exact squareclass coordinates and finite precision

**Source and extension:** Stoll Corollary 3.9 characterizes squares in
Q_p, p odd, by even valuation and square nonzero unit residue. Its proof
uses Theorem 3.8 on `X²−u`. The SAME proof over the complete DVR just
constructed gives the criterion in E; this extension is a deduction.
Thus each of the four components has two squareclass bits `(a_i,b_i)`:
valuation parity and quadratic character of the unit residue after
removing its chosen uniformizer. A nonsquare residue has bit one.

For a Q7 component the uniformizer is 7. In E the exact formula above
precludes cancellation between A and B pi. If `w(z)=2m`, A dominates
and the normalized unit residue is `(A/7^m) mu^(−m) mod7`. If
`w(z)=2m+1`, B pi dominates and it is `(B/7^m) mu^(−m) mod7`.
These formulas hold also for negative m. Here `mu≡1`, so the factor
mu^(−m) disappears in the residue, but this must follow from the
certified Delta congruence. Norms alone do not determine b_i: the
nonsquare unit 3 has square quadratic norm 9.

The one-root construction gives a particularly small error certificate.
For any `H(R)∈Q[R]`, let c be the minimum 7-adic valuation of its nonzero
coefficients. On integral r and r_N,

    v7(H(r)−H(r_N)) ≥ N+c.

This follows by factoring each `r^j−r_N^j`; rational denominators are
included in c. The zero polynomial is recognized by its exact coefficients.
For a nonzero polynomial, an approximate zero means only this lower bound.
If the observed value has valuation STRICTLY below N+c, both its true
valuation and its leading unit residue are certified. At or beyond the
bound neither is automatically certified.

For `R0(a)∈Q[a]`, exact substitution in the two quadratic embeddings and
reduction by `pi²=24−3r²` gives `U(r)+V(r)pi`, with U,V rational
polynomials. The certificate checks this polynomial reduction and the
coefficient bounds for U and V separately. A term whose value is known
only to have valuation at least its error bound may be used only if that
bound makes it STRICTLY higher than the certified dominant term. If both
terms remain unresolved, increase precision within the preflight bound
or return unresolved; do not reinterpret either approximate zero.

Equivalently, any approximation z0 is sufficient once
`w(z−z0)>w(z0)`. Then `z/z0∈1+(pi)`, whose square root follows from
Hensel at 1, so the entire squareclass is unchanged. Equality of error
and leading valuations is insufficient. All fraction coefficients and
any clearing/undoing of a power of 7 must use this same rule and the
FULL scalar class below. This certifies localizations of fixed global
representatives and of both factors of point symbols by one mechanism.

##### 5. Scalar quotient and ordinary norm

Order the eight raw bits as `(a1,a2,a3,a4 ; b1,b2,b3,b4)` for the two
Q7 and then two E components. The square residues in F7* are 1,2,4;
3 and −1 are nonsquares. By the preceding square criterion the base
group Q7*/Q7*² is generated by 7 and 3. Their scalar images are

    s7=(1,1,0,0 ; 0,0,0,0),
    s3=(0,0,0,0 ; 1,1,1,1).

For the quadratic components, `7=pi²/mu` explains both the even
valuation and the zero unit bit; for 3 the residue fields are F7.
The two vectors are independent, so H7 is F2^8 modulo their span,
of dimension six. In a model with arbitrary mu the quadratic unit bits
of scalar 7 would instead be the characters of mu, not automatically zero.
There is no common-valuation-parity criterion at this ramified prime.

**Ordinary norm deduction:** a linear component contributes `(a_i,b_i)`
to the Q7 norm bits. In E, `N(pi)=−Delta` contributes `(1,1)` here,
and a local unit has square norm residue, since
`N(A+B pi)≡A² mod7` for integral units. Thus the whole algebra norm is

    norm valuation bit = a1+a2+a3+a4,
    norm unit bit      = b1+b2+a3+a4.

These rows kill both scalar columns, as they must since a scalar has
sixth-power norm. The quotient norm kernel has dimension four (the two
rows remain independent), whereas V7 has dimension two. Hence the
ordinary norm constraint by itself is insufficient at 7; neither the
good-prime unramified shortcut nor an incorrectly weighted residue-unit
norm is a substitute for the two actual local-image witnesses.

##### 6. Actual divisor symbols and the full global preimage

For each proposed rational x, require `f(x)≠0` and certify that its
7-adic valuation is even with square unit residue. Stoll Corollary 3.9
then proves the existence of `y∈Q7` with `y²=f(x)`. A finite y expansion
is unnecessary. For `P=(x,y)`, both P and P+ avoid branch points and
infinity. PS §5, pp. 7–8, therefore gives the genuine good-divisor symbol

    delta_7([P−P+]) = [(x−T)/(-2−T)] in H7.

The chosen sign of y does not affect this expression. Omitting the
denominator would compute the wrong degree-zero symbol. The exact T-to-a
map from C118 must be applied to BOTH factors, whose squareclass vectors
can be XORed; no approximate quotient is needed. The algebra norm is
`f(x)/540²`, a square. This uses `N(x−T)=f(x)/76`: the nonmonic leading
coefficient cancels because the divisor has degree zero.

If rational-point differences do not span dimension two, C116 permits
degree-two closed points with no additional Picard-group hypothesis.
Here is the exact extension proposed in the amended witness scope.
Let `F=Q7[tau]/(tau²−d)`, with `d=7` or `21`, and let
`x=c0+c1 tau`, c0,c1∈Q, c1≠0. The odd valuation of d proves that F is
a quadratic field. Compute `f(x)=u+v tau` with exact rational u,v,
and require that it be nonzero and square in F. The same complete-DVR
argument as in Section 3 applies with `mu_F=d/7`. In particular its
valuation is `min(2v7(u),2v7(v)+1)`. For an even minimum 2m, its
unit residue is `(u/7^m) mu_F^(−m) mod7`; it must be a square. The
factor mu_F^(−m) cannot be dropped for d=21. An odd minimum is not
a square. Thus the test proves the existence of y∈F, not just a
solution of a truncated equation.

The resulting P=(x,y) has residue field exactly F, because x generates
F and y∈F. It defines a good closed point of degree two. Writing sigma
for the nontrivial automorphism of F, its rational degree-zero divisor
is `P+sigma(P)−2[P+]`, or equivalently `[P_closed]−2[P+]`.
PS §5 p. 8 evaluates the product over this Galois-stable support; C116's
closed-point formulation is the same norm construction. It gives

    delta_7([P_closed]−2[P+])
      = [N_(F tensor L7)/L7(x−T)/(-2−T)²]
      = [(T−c0)²−d c1²] in H7.

The denominator disappears because it is an actual square; no scalar
or basepoint convention has changed. The tensor algebra norm remains
valid when F tensor L7 is a product. This numerator is a unit since
f(x)≠0. Its ordinary norm is a square: for the numerator alone it is
`N_F/Q7(f(x))/76²`, and before dropping the denominator it is
`N_F/Q7(f(x))/540^4`. This also follows from C116.
Only the search scope changes; the full local-image dimension stays two.

PS's moving argument, §5 p. 8, and C116 already cover arbitrary classes;
the chosen rational or closed-point divisors are only witnesses. If their
raw vectors w1,w2
satisfy

    rank(s7,s3,w1,w2)−rank(s7,s3)=2,

their images lie in V7 and span a two-dimensional subspace. Section 2
then proves that this is ALL V7. With fewer than two independent vectors,
the searched span supplies no valid exclusion condition for global classes.

Localize every accepted b1,…,b7 with the finite certificates above.
For every mask m∈F2^7, its global class satisfies the local condition
exactly when its raw localization lies in `span(s7,s3,w1,w2)`.
Check the complete 128-mask preimage, or an equivalent fully checked
kernel and basis, in the accepted independent global basis. The answer
is allowed to have dimension seven; a dimension drop is not a premise.

PS diagram (23), p. 29, supplies compatibility of global descent with
localization. Its degree-one hypothesis holds through P+ at every
completion, already verified in C116. Together with C119, it yields

    delta_Q(J(Q)) ⊆ G19,7={b∈G19 : loc7(b)∈V7}.

This is universal in J(Q). The accepted Mordell–Weil/C115/C116 bridge
then bounds rank by `dim G19,7`, with the accepted lower bound one.
It does not identify the full Selmer group, exact rank, generators,
2-saturation, or the rational-point census.

##### 7. Remaining obligations and interpretation limits

No source applicability gap remains for this route. The unsettled inputs
are the exact root/factor/congruence certificates, fixed component maps,
certified evaluations at adequate precision, two independent genuine
divisor symbols, and the complete global preimage. Their production and
independent checks are outside this read-only source task. None is made
true by source agreement, a hash, a CAS factor label or a successful search
on a smaller sample. These finite obligations and the universal dimension
argument must both pass before any new claim is accepted.

<a id="s142"></a>

## 142. Local five image

Statements and finite conclusions

**C121.** For f=76X^6-240X^5+5649X^4-10538X^3+5541X^2-1320X+79564, C its smooth projective Y^2=f model and J=Jac(C), use C118 K=Q[a], g=a^6-12a^4+36a^2+3 and the complete ordered five-dimensional G19,7 of C120. Let R be the unique Q5 root of h=S^3-12S^2+36S+3 congruent3 mod5, r^2=R, Delta=24-3R and pi^2=Delta. In ordered components E0=Q5(r), E1=Q5(r,pi), a=(r,(-r+pi)/2), with uniformizers5,pi and raw valuation/unit bits using F25=F5[rbar]/(rbar^2-3), the full scalar image is span(10;00). The ENTIRE V5=delta5(J(Q5)) is span(01;00), realized by a point of x0 minus P+=(-2,540). The COMPLETE G19,7,5={h in G19,7:loc5(h) in V5} has dimension4 and an explicit certified basis. For EVERY P in J(Q), delta_Q(P) lies in G19,7,5 and1<=rank J(Q)<=4.

### Proof

#### T142 — full image at5 and the next global restriction

2026-09-19. E1 working proof with a checked exact finite certificate.
The controller and verification.md record acceptance separately. Primary-source
versions and locators are in sources.md; accepted dependencies and archived
bytes are in input-pins.json. Section 6 records the canonical output.

##### 1. Full domain and fixed objects

Let f=76X^6−240X^5+5649X^4−10538X^3+5541X²−1320X+79564,
C its smooth projective Y²=f model, J=Jac(C), P+=(-2,540).
Use the C118 algebra K=Q[a], g=a^6−12a^4+36a²+3 and
T=(56+180a−207a²+39a³+33a⁴−12a⁵)/38, identifying K with Q[T]/f.
C120 supplies the COMPLETE five-dimensional space G19,7 containing
delta_Q(P) for EVERY P∈J(Q), with ordered basis

    c1=b1*b7, c2=b2*b5*b7, c3=b3*b7, c4=b4, c5=b6.

The b's are the ordered C118 global basis; the actual field representatives,
expanded coordinates and norm square roots are pinned in C120's certificate.
C116 supplies the descent map on ALL Jacobian classes over Q and every
completion, kernel exactly2J, norm-zero image, moving and normalization.
C113 gives genus2 and rank≥1; C115 gives J(Q)_tors=0. Accepted global
completeness and explicit PARI trust remain E1 dependencies.

Write H5=K5*/(K5*²Q5*), K5=K⊗Q Q5 and V5=delta5(J(Q5)). We determine
the ENTIRE V5 and the COMPLETE preimage
G19,7,5={h∈G19,7:loc5(h)∈V5}, with its exact basis and universal
containment. No height, sign, support, primitivity or denominator bound
is imposed. A proper sampled subspace of V5 would not suffice.

##### 2. The all-even-factor genus-two lemma

For a smooth genus-two hyperelliptic curve of degree6 over characteristic
different from2, PS Proposition6.2 identifies geometric J[2] with even
subsets of the six roots modulo complement, equivariantly for Galois.
If a class is fixed, each Galois element maps a representative S either
to S or to its complement. The latter would force |S|=6−|S|=3, contrary
to even cardinality. Hence every fixed class has an invariant representative,
a union of complete root orbits. If all n irreducible factors have even
degree, every such union is allowed. Quotient by the complete root set
gives dimension n−1. This proves the lemma; it does not apply PS12.9
without its odd-factor hypothesis. A complement-exchanged even subset
or a different geometric relation would falsify this argument.

Below n=2 with degrees2,4, giving dim J(Q5)[2]=1. PS Lemma12.10 at
|2|5=1 gives #J(Q5)/2J(Q5)=#J(Q5)[2]=2. C116 therefore gives dimV5=1.
This argument includes all local classes and needs no good reduction.

##### 3. Exact local algebra and residue coordinates

Set h(S)=S³−12S²+36S+3. Its root3 modulo5 is simple. The unique lift
R∈Z5 satisfies h(R)=0, R≡3mod5. The checked certificate gives
R≡23mod25. Put r²=R and Delta=24−3R, so Delta≡5mod25.
The identity

    g(A)=(A²−R)(A4+(R−12)A²+(R−6)²)

holds when h(R)=0. E0=Q5(r) is unramified quadratic, with residue
F25=F5[rbar]/(rbar²−3), since3 is a nonsquare modulo5. Let pi²=Delta.
Since v5(Delta)=1, E1=E0(pi) is ramified quadratic over E0, of absolute
degree4 and residue degree2. The element a1=(-r+pi)/2 satisfies the
quartic factor. It generates E1 over Q5: a1 is a unit and

    r=(6−R−a1²)/a1,   pi=2a1+r.

Thus the quartic is irreducible, and the two components exhaust g:
K5=E0×E1, a↦(r,(-r+pi)/2). The accepted isomorphism transfers the
same factor count/degrees to f. Both components use the same specified
residue generator rbar, and uniformizers5 andpi respectively.

For A,B∈Q5, v(A+Br)=min(v5(A),v5(B)): equal valuations cannot cancel,
because1,rbar are F5-linearly independent. For u,v∈E0,
w(u+vpi)=min(2v(u),2v(v)+1); opposite parity prevents cancellation.
These formulas give the complete DVRs, their uniformizers and F25 residues.
Put mu=Delta/5, mu≡1mod5. For a dominant coefficient of valuation m,
the normalized ramified residue includes mu^(−m), also when m<0.
A nonzero element in either component is square precisely when its
valuation is even and its normalized F25 residue is square, by Hensel.

For z=A+B*rbar≠0 inF25, chi(z)=Legendre5(A²−3B²). Indeed the field
norm is z^6=A²−3B², so its square character is z^12. This is a full
F25 character, not a test only on rational residues. For example rbar
is nonsquare since its norm−3=2 is nonsquare inF5. Every F5* element
is square inF25. Relative ramified norms cannot recover this character.

##### 4. Strict finite precision and the local quotient

For a rational polynomial H(S) and Hensel approximation R_N with
v5(R−R_N)≥N, let c=min v5(nonzero coefficients). Then
v5(H(R)−H(R_N))≥N+c, by factoring each difference R^j−R_N^j.
Only an observed valuation strictly below this bound determines the
leading unit. Otherwise retain a lower bound; approximate zero is not
exact zero. Formal zero is recognized by all coefficients vanishing.

Substitute the two maps exactly using coefficient polynomials in Q[S]/h
and basis1,r,pi,r*pi. For A(R)+B(R)r at valuation m, both normalized
coefficient residues must be known. An unresolved coefficient may be
assigned zero residue only if its bound is strictly greater than m.
An equal bound may certify the minimum valuation but not the unit class.
Exact tied valuations give their full nonzero pair inF25. In the ramified
component certify the dominant E0 residue and strict dominance over any
unresolved opposite-parity term. These rules make all exported classes
exact despite the finite approximation. Their boundary controls are part
of the independent finite check.

Order raw bits as(v0,v1;u0,u1), where valuations use5,pi and each unit
bit is the F25 nonsquare character. The full scalar image has dimension1,
generated by s5=(10;00). Scalar5 has ramified valuation2 and unit inF5*;
all rational units have square residues inF25. Since5 and2 generate the
Q5 squareclasses, there is no omitted scalar column. Therefore dimH5=3.

Absolute norm valuation parities are zero because both residue degrees
are2. Its unit character is exactly u0: unramified unit norms preserve
the residue square character, while E1 unit norms have square residue.
Also N_E1/Q5(pi)=Delta² is square and N_E0/Q5(5)=25 is square.
The norm row kills scalars and has rank1, so its full kernel in H5 has
dimension2. A local image of dimension1 leaves at most one condition
on global square-norm classes.

##### 5. A genuine nonzero symbol and complete preimage

The certified witness is x=0: f(0)=79564≡4mod5, so Hensel gives
y∈Q5 with y²=f(0). The good divisor[(0,y)−P+] has symbol
[(-T)/(-2−T)]. The base factor must be included. Its ordinary norm is
f(0)/540², a square inQ5; the leading coefficient76 cancels.

Checked reductions give T mod5=4+3r inE0,
and T modpi=3 with pi coefficient4 inE1. Thus numerator and base have
raw classes(00;00) and(01;00), giving w=(01;00). Nonzero modulo s5,
this genuine symbol spans the ENTIRE V5 by §2. The finite witness search
is only a way to find this symbol, not a census proving completeness.

For every globally square-norm class, membership in V5 is exactly u1=0.
The generator and independent checker certify all five input representatives,
all16 raw local vectors and all32 input masks, deriving the complete restriction
matrix and basis in §6. Its rank is at most1 by §4. The pinned c3 reduces
in E1 to2*rbar, whose norm residue3 is nonsquare. The independently checked
localizations establish rank1 and preimage dimension4; neither program
imposes that dimension on its arithmetic output.

Finally localization compatibility from PS and C120 puts delta_Q(P)
in G19,7,5 for EVERY P∈J(Q). C116 injects J(Q)/2J(Q) into that space.
Mordell–Weil and C115 give rank J(Q)=dim J(Q)/2J(Q), while C113 gives
the lower bound1. Section 6 therefore proves the universal bound
**1≤rank J(Q)≤4** with the stated E1 dependency and trust boundary.

##### 6. Canonical finite certificate and explicit basis

The committed producer and independent standard-library checker both returned0
in runs/canonical-v1. The Hensel certificate uses N=12, R_N=123913248,
with h(R_N)=1902624918475535888671875 and h'(R_N) a5-adic unit.
All16 boundary controls,11 generic reference controls and33 semantic mutation
controls pass. The complete16 local vectors and32 incoming masks are checked.
These finite checks supplement, rather than replace, the full-image proof in §2.

In raw order(v0,v1;u0,u1), the five localizations are respectively

    c1:(00;00), c2:(01;00), c3:(00;01), c4:(00;01), c5:(00;01).

The first unit bit is always0, as required by the ordinary norm. Membership
in scalarimage+V5 is therefore exactly

    m3+m4+m5=0  in F2.

It admits precisely16 of32 input classes. A basis of the COMPLETE preimage is

    d1=c1, d2=c2, d3=c3*c5, d4=c4*c5,

with rows10000,01000,00101,00011 relative to the ordered c basis.
Relative to the C118 ninebasis the rows are
100000100,010010100,001001100,000101000. The certificate also expands them
in the17-dimensional U basis. Actual field representatives (ascending a powers)
are

    d1=(-625/2, -173, 199/2, 111/2, -8, -9/2),
    d2=(-307/2, -180, 111/2, 113/2, -5, -9/2),
    d3=(301/2, 624, -111/2, -403/2, 5, 33/2),
    d4=(-107/2, -43/2, 35/2, 13/2, -3/2, -1/2).

Their exact absolute norms are squares with respective roots28,280,6272,224.
Field products and norms are independently recomputed by rational polynomial
arithmetic and multiplication determinants. Since the accepted incoming basis
is independent, the four independent coordinate rows remain independent in
K*/(K*²Q*). Hence dim G19,7,5=4, with no omitted incoming classes.

Certificate SHA256:
`bb4dc20ed726e0b73eab48a84dc84ebe94bdae995076bec58b54171c64ccf8d8`.
Checked-result SHA256:
`3b03cbbf304ee2da3765093f2e9f70704b5e73a498b06daae60731c9d23deb50`.

##### 7. Evidence boundary

This is an E1 universal working argument with independent finite data.
The checker does not reprove all source theorems or C118 completeness.
No exact rank, full Selmer group, generators, saturation, rational-point
census, remaining-cube-class exclusion or Beal conclusion is asserted.
No E3/E4/E5 promotion follows from the finite specialization.

### Sources

#### T142 — full local image at 5: source applicability

2026-09-19. Source memo, not claim acceptance. Only this new file is
written. The preflight, accepted C116/C118/C120 packages and archived
primary texts were inspected. No mathematical run, new download, state,
Git or historical-file mutation was performed. Model congruences and
local symbols below are finite obligations until independently checked.

**Verdict:** the existing sources suffice. A short genus-two deduction
from PS Proposition 6.2 handles the all-even factor degrees; PS12.10 and
C116 then give the FULL local-image dimension one. The proposed exact
two-field model permits complete squareclass evaluation by integer and
rational-polynomial certificates. No good-reduction assertion is required.

##### 1. Primary sources, versions and locators

Page references use the archived author layouts. Inspection date is
2026-09-19. No claim about a newer revision or source software is needed.

| Source | Version, publication status and exact use | Stable link; unchanged pinned PDF |
|---|---|---|
| Bjorn Poonen and Edward F. Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line* (PS) | Author manuscript 10 February 1997, 40 pages; its first page records publication in *J. Reine Angew. Math.* 488 (1997), 141–188. §5 pp. 7–9; Proposition 6.2 pp. 10–11; Proposition 12.1 p. 23; Lemma 12.10 and diagram (23), p. 29. | [Author PDF](https://math.mit.edu/~poonen/papers/descent.pdf); `../t137-third-sextic-nontorsion-v1/scout-sources/poonen-schaefer-descent-1997.pdf`; SHA256 `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454`. |
| Michael Stoll, *Arithmetic of Hyperelliptic Curves* | Bayreuth SS2019 lecture notes, screen version 8 July 2020, 16:23, 46 pages. Theorem 3.8, p. 13 (complete-DVR Hensel); Corollary 3.9, p. 14 (odd-prime squares). | [Author PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf); `../t137-third-sextic-nontorsion-v1/references/stoll-arithmetic-hyperelliptic-2020.pdf`; SHA256 `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a`. |
| J. S. Milne, *Abelian Varieties* | Corrected author version 2 January 2022 of the 1986 *Arithmetic Geometry* chapter; Remark 20.11, p. 45, states Mordell–Weil finite generation for abelian varieties over number fields. | [Author PDF](https://www.jmilne.org/math/xnotes/AVs.pdf); `../t137-third-sextic-nontorsion-v1/references/milne-abelian-varieties.pdf`; SHA256 `bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c`. |

The source assertions and the elementary deductions made from them are
distinguished below. Stoll's later odd-degree descent setup is not used
as a replacement for the accepted even-sextic theorem application.

##### 2. Accepted domain and the genus-two all-even lemma

Use the fixed f,C,J,P+=(-2,540), L and T-to-a isomorphism from C118:

    f=76X^6−240X^5+5649X^4−10538X^3+5541X^2−1320X+79564,
    K=Q[a],   g(a)=a^6−12a^4+36a²+3=0.

C113 gives the smooth projective genus-two curve and rank at least one;
C115 gives zero rational torsion. C116 gives, over Q and EVERY completion,
the map on ALL Jacobian classes, `delta_k:J(k)→H_k=K_k*/(K_k*² k*)`,
with kernel exactly 2J(k) and image in the ordinary norm kernel. Its
Picard, good-divisor, closed-point and leading-coefficient hypotheses are
accepted inputs. C120 supplies the COMPLETE global group G=G19,7 of
dimension five, with ordered basis

    (b1*b7, b2*b5*b7, b3*b7, b4, b6),

containing every rational descent class. No coordinate sign, height,
integrality, denominator, primitivity or support restriction is imposed.

**Source assertion:** PS6.2 describes the Galois module J[2] as
`W0/2W0` modulo the line generated by S−2D, where W is the free group
on the six branch points, W0 has degree zero, S is their sum and D has
degree three. Reducing coefficients identifies W0/2W0 with the even
subsets of these six points, and S−2D with the full subset.

**Deduction, with proof:** let k have characteristic zero and suppose
the six branch points have n Galois orbits, all of even size. A fixed
class in J[2] is represented by an even subset A. Each automorphism sends
A either to A or to its complement. The latter would require
`|A|=6−|A|`, hence |A|=3, which is impossible for an even subset.
Thus A itself is stable and is a union of full orbits. All 2^n unions
are even, and quotienting by the nonzero full-set vector leaves dimension
n−1. Therefore `dim J(k)[2]=n−1`. No additional invariant class is lost
by taking invariants: the preceding cardinality argument proves precisely
the needed lifting of each invariant quotient class.

For the certified degree-two and degree-four factors below, n=2 and
`dim J(Q5)[2]=1`. PS Lemma 12.9 cannot be invoked here, since neither
factor is odd. Lemma 12.10 instead relates this torsion dimension to

    #J(k_v)/phi J(k_v)
      = |p|_v^(−genus·[k_v:Q_ell]/(p−1)) #J(k_v)[phi].

Here the cover prime is p=2, phi=2, k_v=Q5 and |2|5=1. Hence the
quotient has dimension one; C116 makes `dim V5=1` for the ENTIRE
`V5=delta_5(J(Q5))`. Neither this formula nor the subset proof assumes
good reduction. The characteristic/root-of-unity assumptions hold by C116.

##### 3. Exact two-component model and completeness

Put `h(S)=S³−12S²+36S+3`, so g(A)=h(A²). Check the proposed reduction
`gbar=(A²−2)²(A²+2)` over F5. For an integer N≥2, the finite root
certificate must give `R_N≡23 mod25`, `h(R_N)≡0 mod5^N`, and unit
`h'(R_N)`. Stoll Theorem 3.8 supplies the unique R∈Z5 with h(R)=0,
R≡3 mod5, and R≡R_N mod5^N. The error follows from
`h(R_N)−h(R)=(R_N−R)U`, with U a unit. A p-adic display is insufficient.

Set `Delta=24−3R=5 mu`. Independently check that R_N≡23 mod25 implies
Delta≡5 mod25, hence mu≡1 mod5. The exact polynomial identity is

    (A²−S)(A^4+(S−12)A²+(S−6)²)=g(A)−h(S).

Let `E0=Q5(r)`, r²=R. The reduction X²−3 is irreducible over F5.
For u=A+Br, A,B∈Q5, its valuation is

    v0(u)=min(v5(A),v5(B)),        v5(0)=+infinity.

To justify this even at a tie, the residue A0+B0*rbar cannot vanish
unless both coefficients vanish, since 1,rbar are F5-independent.
Equivalently `v5(A²−RB²)=2 min(v5(A),v5(B))`; the norm proves
multiplicativity of v0. Its complete valuation ring is Z5+Z5r,
uniformizer 5, residue field `F25=F5[rbar]/(rbar²−3)`.

Let `E1=E0(pi)`, pi²=Delta. Since v0(Delta)=1, Delta is not a square
in E0. Thus [E1:Q5]=4. For u,v∈E0,

    w(u+v pi)=min(2v0(u),2v0(v)+1).

The two finite valuations have opposite parity. The relative norm
u²−v²Delta has precisely this v0-value, proving multiplicativity and
no cancellation. This gives a complete DVR with ring O_E0+O_E0*pi,
uniformizer pi, residue F25 and w(5)=2. These elementary constructions
establish all local-ring properties used by Hensel without CAS conventions.

The proposed algebra map is

    K⊗Q5 ≅ E0 × E1,       a ↦ (r, (-r+pi)/2).

For a1=(-r+pi)/2, `a1²+r*a1+R−6=0`; its constant term is a unit,
so a1≠0. Recovery formulas

    r=(6−R−a1²)/a1,       pi=2a1+r

show Q5(a1)=E1. Consequently the displayed quartic, which annihilates
a1, is irreducible of degree four. A²−R is irreducible of degree two,
so the two factors are distinct and exhaust g. This proves completeness
and the actual embeddings; it does not infer irreducibility from repeated
residue factors. The chosen signs of r and pi fix the coordinates.

##### 4. Squareclasses, negative valuations and strict error bounds

**Source and deduction:** Stoll Corollary 3.9 gives the odd-prime square
criterion in Q_p. Its proof applies unchanged to the complete DVRs above
using Theorem 3.8 on X²−u: valuation must be even and the normalized
nonzero unit residue must be a square. Principal units are squares.
In F25*, the square character is `z↦z^12∈{1,−1}`. Both E0 and E1
therefore have two squareclass bits, valuation parity and unit character.

For E0 normalize by 5^m. For z=u+v pi∈E1, if w(z)=2m its residue
after dividing by pi^(2m) is `(u/5^m) mu^(−m)`; if w(z)=2m+1 it is
`(v/5^m) mu^(−m)`. These are F25 residues and hold for negative m
as well. Here mu≡1, so the correction may be removed only after the
Delta congruence is certified. F5 and F25 square characters are different.

For any nonzero rational polynomial H, put c=min v5 of its nonzero
coefficients. Since R and R_N are integral,

    v5(H(R)−H(R_N)) ≥ N+c.

Factoring R^j−R_N^j proves this bound, including rational denominators.
If the observed valuation is STRICTLY below N+c, its leading residue
and valuation are exact. Otherwise only the lower bound N+c is known.
An exact zero polynomial is recognizable from its coefficients; a zero
evaluation at R_N is not proof that H(R)=0.

Exact substitution of any fixed representative in Q[a] and reduction by
r²=R, pi²=24−3R expresses its local values as

    A0(R)+B0(R)r,
    A1(R)+B1(R)r + (C1(R)+D1(R)r)pi.

Check these polynomial identities and a separate error bound for EVERY
coefficient. The symbols r and pi are exact formal generators; no separate
numerical square-root approximation is used. To certify a pair A+Br at
minimum m, both normalized coefficient residues must be known: a certified
tie contributes both coefficients. An unresolved coefficient may contribute
zero only if its lower bound is STRICTLY above m. A bound equal to m
does not determine its residue, even though independence of 1,rbar may
already preclude cancellation of a known coefficient.

For E1 apply that pair rule to u and v. An unresolved pair can be ignored
only when its weighted lower bound is strictly greater than the certified
dominant term. Otherwise the squareclass stays unresolved. In general
`w(z−z0)>w(z0)` implies the same valuation and residue, and z/z0 is a
principal unit, hence a square. Replacing > by ≥ is invalid. These rules
cover tied E0 coefficients, negative valuations, fractional inputs and
any clearing of denominators; undoing a scalar uses its FULL class.

##### 5. Full scalar image and ordinary norm

Order the four raw bits as `(alpha0,alpha1 ; beta0,beta1)`, respectively
valuation and unit character in E0,E1. Every Q5 unit has residue in F5*,
which is a square in F25*: c^12=(c^4)^3=1. Hensel therefore kills all
base-unit classes in both components. Scalar 5 has class

    s=(1,0 ; 0,0),

because in E1 it is pi²/mu, with square unit residue. This is the FULL
scalar image, of dimension one; thus `dim H5=4−1=3`.

For E0, norm valuations are even, and the norm of a unit with residue z
has residue z^6∈F5*. Its F5 character is (z^6)^2=z^12, namely beta0.
For E1, `N_E1/Q5(pi)=Delta²` is a square. A local unit has relative norm
u²−v²Delta with square residue ubar² in F25; its further norm to F5
has square residue. Thus the norm of EVERY E1 element is a Q5 square,
also for negative uniformizer powers. The complete algebra norm has bits

    (valuation parity, unit character) = (0, beta0).

It kills s and has rank one on H5, so `dim ker N=2`; the norm kernel
is larger than V5. No good-reduction shortcut is being applied.
In particular this place can impose at most one new condition on the
already norm-square global ambient; an unchanged bound is possible.

##### 6. Genuine witness, complete global preimage and rank

For a proposed rational x require f(x)≠0 and prove that its Q5 valuation
is even and normalized unit residue is a square. Stoll Corollary 3.9
gives y∈Q5 with y²=f(x); no finite approximation to y is required.
P=(x,y) and P+ are good points. PS §5, p. 8, and C116 give

    delta_5([P−P+]) = [(x−T)/(-2−T)].

Use the accepted T-to-a map and certify BOTH factors by Section 4.
Dropping the basepoint factor is invalid. The ordinary norm of the ratio
is f(x)/540²: N(x−T)=f(x)/76, and the leading coefficient cancels
in degree zero. Both signs of y give the same symbol.

If its raw vector w is not in span(s), then its class is a nonzero member
of V5. Since dim V5=1, it generates ALL V5. Failure to find such a
witness proves no upper bound from the sampled zero span. Arbitrary
Jacobian classes are covered by C116; they need not themselves have been
found as rational-x points in the bounded witness search.

Localize all five fixed C120 basis representatives with complete finite
certificates. The full global preimage consists exactly of masks m∈F2^5
whose raw localization belongs to span(s,w). Verify all 32 masks or an
equivalent complete kernel, and the 16 raw local masks. The fixed accepted
basis makes this a complete subspace of G, not a list of sampled classes.
Its dimension must be four or five under the above hypotheses; no choice
between them is assumed here.

PS diagram (23), p. 29, makes descent commute with localization. Its
degree-one hypothesis holds at every completion through P+, as already
verified in C116. Hence EVERY global descent class lies in this complete
preimage. C116 injects J(Q)/2J(Q) into it. Mordell–Weil finite generation
(Milne Remark 20.11) and C115 identify that quotient dimension with rank;
C113 supplies the lower bound one. This proves the corresponding universal
rank bound once the finite certificate passes. It gives no equality with
the full Selmer group, exact rank, generators, saturation or point census.

##### 7. Place 3 as a separate frontier observation

This observation is not needed for T142 and creates no additional claim.
C118 gives an Eisenstein polynomial at 3, power-order index 8 and
(a³−6a)²=−3. Thus K3 is a single totally ramified degree-six field,
with uniformizer a, residue F3 and ring Z3[a]. Its squareclass dimension
is two by the same complete-DVR Hensel argument. Scalar −1 remains a
nonsquare unit, while −3 becomes square, so the scalar image is exactly
the one-dimensional unit line. Therefore dim H3=1.

The exact constant term gives N(a)=3, a Q3 nonsquare. Unit norms have
residue ubar^6=1: multiplication on Z3[a]/3=F3[a]/a^6 has that determinant.
Consequently the descended ordinary norm on H3 is injective; its kernel
and V3 are zero. Every globally norm-square class already satisfies the
condition at 3. This is an elementary consequence of accepted inputs,
not a numerical local Selmer computation or a new accepted result.

##### 8. Remaining finite obligations

There is no unresolved primary-source applicability gap. Still required
are the exact model/root congruences, polynomial maps, all strict precision
certificates, an actual nonzero divisor symbol, and the complete preimage.
Their truth is not established by this memo, a CAS factor label or a hash.
The universal argument and the independent finite checks must both pass
before root accepts the new statement at its intended evidence level.

<a id="s143"></a>

## 143. Local two image

Statements and finite conclusions

**C122.** For f=76X^6-240X^5+5649X^4-10538X^3+5541X^2-1320X+79564, its smooth projective curve C:Y^2=f, J=Jac(C), P+=(-2,540), K=Q[a]/(a^6-12a^4+36a^2+3) and T=(56+180a-207a^2+39a^3+33a^4-12a^5)/38, put E=Q2(zeta),zeta^2+zeta+1=0,s=1+2zeta. Let Ri be the unique roots of h=S^3-12S^2+36S+3 with residues1,zeta,zeta^2; ai=-sRi(Ri-6)/3. The complete K2=E^3 map is a->(a0,a1,a2). In component-major coordinates (valuation,unit3zeta,unit1+2zeta,unit1+3zeta), the entire rational scalar image is span(1000;1000;1000),(0100;0100;0100), and ENTIRE V2=delta2(J(Q2)) has basis (0000;0100;0000),(0111;0011;0100),(0111;0011;0000),(1011;1000;1011), from actual point divisors at x=18,27,31,5/2 relative to P+. The COMPLETE preimage G19,7,5,2 in C121 ordered basis(d1,d2,d3,d4) is span(d1), with coordinates1000, C118 coordinates100000100, U support{2,11,13}, and representative -625/2-173a+199a^2/2+111a^3/2-8a^4-9a^5/2 of norm28^2. For EVERY P in J(Q),delta_Q(P) lies in that line; indeed delta_Q(J(Q)) equals it and rank J(Q)=1.

### Proof

#### T143 — full dyadic image and complete global preimage

2026-09-19. E1 working proof with a checked exact finite certificate.
The controller and verification.md record acceptance separately. Source
versions/hypotheses are in sources.md; input-pins.json fixes inputs.

##### 1. Domain and accepted premises

Fix f=76X^6−240X^5+5649X^4−10538X³+5541X²−1320X+79564,
C its smooth projective Y²=f model, J=Jac(C), P+=(-2,540), and
K=Q[a], g=a^6−12a^4+36a²+3 with
T=(56+180a−207a²+39a³+33a⁴−12a⁵)/38. C118 identifies K with Q[T]/f.
C116 gives delta on ALL Jacobian classes overQ and every completion,
kernel exactly2J, ordinary norm-zero image, moving and closed-point norms.
C121 gives a COMPLETE four-dimensional global space G19,7,5 containing
delta_Q(P) for EVERY P∈J(Q), basis(d1,d2,d3,d4)=(c1,c2,c3*c5,c4*c5).
Its actual field representatives and C118/U coordinates are pinned.
C113 gives genus2 and rank≥1; C115 gives rational torsion zero.
C118's global completeness and explicit arithmetic trust are inherited.

Let K2=K⊗Q Q2, H2=K2*/(K2*²Q2*) and V2=delta2(J(Q2)). Our target
is the ENTIRE V2 and COMPLETE G19,7,5,2={b∈G19,7,5:loc2(b)∈V2},
with explicit basis and universal containment. No height, sign, integrality,
primitivity, denominator or support restriction is imposed. A partial
sampled span cannot be substituted for V2 when excluding global classes.

##### 2. Exact three-factor local algebra

Put E=Q2(zeta), zeta²+zeta+1=0, O=Z2[zeta] and s=1+2zeta, s²=−3.
The residue polynomial is irreducible overF2, so E is unramified quadratic
with residueF4 and uniformizer2. For A,B∈Q2,
 v(A+Bzeta)=min(v2(A),v2(B)),
because tied nonzero residue coordinates cannot cancel. This also proves
O is the full valuation ring. Norm(A+Bzeta)=A²−AB+B².

The polynomial h(S)=S³−12S²+36S+3 has three simple roots modulo2 inF4,
namely1,zeta,zeta². Hensel gives unique rootsR0,R1,R2 inO with those
residues. They are distinct and exhaust h. Since h(R)=R(R−6)²+3,

 ai=s/(Ri−6)=−s*Ri*(Ri−6)/3

satisfies ai²=Ri and g(ai)=0. Ri−6 is a unit, so each ai is nonzero.
Conjugation tau(zeta)=zeta² fixesR0, swapsR1,R2 and sends s to−s.
Thus the six distinct roots±ai split into exactly three Galois orbits
 {a0,−a0}, {a1,−a2}, {a2,−a1}.
The first has two members because a0≠0 and tau(a0)=−a0; the others
have two because R1≠R2. No ai is rational. The orbit polynomials have
coefficients inQ2 and are irreducible of degree2, their product being g.
Consequently the complete algebra is K2≅E³ via a↦(a0,a1,a2).
The accepted T-map transfers this exact factorization to f.
The three specified embeddings use the same fixed zeta in each E copy.

##### 3. Complete dyadic squareclasses and finite precision

For z≠0 inE, write z=2^k*u with u∈O*. A square requires k even.
A unit is a square exactly when its residue modulo8 is a square in
R8=(Z/8)[zeta]/(zeta²+zeta+1). Necessity is immediate. For sufficiency,
lift a unit residue square rootv and write u/v²=1+8c. Hensel solves
 t+2t²=c
inO from its unique residue root inF4, since the derivative1+4t is a unit.
Then (1+4t)²=1+8c, giving the actual square rootv(1+4t).
This proves completeness using simple Hensel, not a finite search inference.

R8 has48units. A unit satisfying z²=1 must have z=1+2b, sinceF4* has
odd order3. Then z²=1 mod8 iff bbar²+bbar=0 inF4. The two possible
residues0,1 each have four lifts b modulo4. Thus the square kernel has8
members and image6. The full quotient R8*/R8*² has8 elements and
exponent2, hence dimension3. Together with valuation parity this gives
E*/E*² dimension4. The finite certificate exhausts all48units, all6squares,
all8cosets and their products, assigning an explicit binary basis. It
must verify this multiplicative coordinate map, not merely count the sets.

Hensel root approximations Ri,N satisfy v(Ri−Ri,N)≥N. For H∈E[S],
write c=min valuation of its nonzero coefficients. As Ri andRi,N are
integral, each power difference is divisible by Ri−Ri,N. Therefore
 v(H(Ri)−H(Ri,N))≥N+c.
This includes rational denominators and both zeta coordinates. Formal zero
is recognized exactly; an approximate zero otherwise supplies only a lower
bound. For an approximation with valuationk, require N+c≥k+3 before
exporting its valuation parity and normalized unit modulo8. Both tied
coordinates are retained; an unresolved coefficient cannot be assigned
residue zero unless its bound is at leastk+3. This includes negativek.
A bound merely greater thank, sufficient at odd primes, is insufficient here.

##### 4. Entire scalar quotient, norm and image dimension

Three E factors give raw dimension12. The kernel of
Q2*/Q2*²→E*/E*² is {1,−3}: a nonsquare d becomes square in E exactly
when its degree-two field Q2(sqrt d) equals E=Q2(sqrt−3).
Q2 squareclasses have generators2,−1,5; −3 is the unit class5 since
−3/5≡1mod8. The entire scalar image therefore has dimension2,
generated by2 and−1. The finite certificate checks all three generators
and the full diagonal image; H2 has dimension10.

Absolute norms from E have even valuation. On units the Q2 unit class
is determined by the exact norm A²−AB+B² modulo8. This map has rank2:
N(1+3zeta)=7 and N(1+4zeta)=13 represent the independent unit classes
−1 and5. Taking a unit in one of the three components proves surjectivity
onto the two-dimensional unit-class target. A diagonal scalar has norm
its sixth power, a square, so norm descends toH2 and its kernel has dimension8.
A square norm alone does not decide a dyadic source unit squareclass.

C121's genus-two lemma from PS Proposition6.2 identifies local J[2]
with unions of complete even root orbits modulo the full six-root set.
An invariant even-subset class cannot exchange its representative with
its complement, because that would require cardinality3. Our three even
orbits therefore give dimJ(Q2)[2]=2. PS Lemma12.10 gives
 #J(Q2)/2J(Q2)=|2|2^(−2)*#J(Q2)[2]=4*4=16.
C116 injectivity makes the ENTIRE V2 have dimension4. No good-reduction
assertion is needed; PS12.2 is inapplicable at residue characteristic2.

##### 5. Genuine divisor symbols and complete global restriction

For each rational x with f(x)≠0 square inQ2, Hensel gives y∈Q2 and
an actual good divisor[(x,y)−P+]. Its symbol is (x−T)/(-2−T).
Its norm f(x)/540² is square; the nonmonic leading coefficient76 cancels.
Both numerator and base denominator must be localized with sufficient
precision. Multiplication may represent division in the squareclass group.

For x=A+Bzeta∈E with B≠0 and f(x)≠0 square inE, Hensel gives an
actual degree-two closed point P on C overQ2: its x-coordinate already
generatesE and y∈E. The tensor norm of x−T is
 T²−(2A−B)T+(A²−AB+B²).
The divisor[P]−2[P+] has that symbol modulo the square base denominator
(-2−T)². All quantities are nonzero in the etale algebra because f(x)≠0.
Either square-root sign defines a valid point. No assertion that these
finite candidate domains cover all possible divisor classes is made.

The logged pilot selected four rational witnesses x=18,27,31,5/2.
Their exact f-values are2664835600,28798993552,65487679632,648081/4,
with valuations4,4,4,−2 and normalized Q2 units1mod8. The chosen E-unit
basis modulo8 is (0,3),(1,2),(1,3), i.e.3zeta,1+2zeta,1+3zeta.
Raw component-major coordinates are(valuation,unit0,unit1,unit2) in each
of the three components. The four pilot symbols are

 w1=(0000;0100;0000), w2=(0111;0011;0100),
 w3=(0111;0011;0000), w4=(1011;1000;1011).

The scalar generators2,−1 have rows(1000;1000;1000),(0100;0100;0100).
Canonical independent verification confirms these finite certificates.
They provide genuine independent classes, not a point census. The negative valuation at x5/2
must retain the same normalized-unit precision rule.

Four actual symbols independent modulo the full two-dimensional scalar
image generate a four-dimensional subspace ofV2; §4 proves equality with
ENTIREV2. Only after this equality is established may the complete
local preimage of the four global generators be computed. The final
certificate and independent checker cover all4096 raw local vectors and
all16 incoming masks, exact kernel basis, representatives and norms.
Its output dimension was derived without assuming a drop; §6 records d=1.
Output representatives are products of the ACTUAL incoming representatives.
Expanded C118/U coordinates are squareclass coordinates: if multiplication
repeats a generator bj with total exponent nj, reducing nj modulo2 removes
the explicit square (bj^floor(nj/2))². Exact field equality to the product
of reduced coordinates is not required. The coefficient products, norms
and binary coordinate composition are checked in their stated conventions.

Localization compatibility and C121 then place delta_Q(P) inG19,7,5,2
for EVERY P∈J(Q). C116 identifies J(Q)/2J(Q) with its image. Mordell–Weil
and C115 identify its dimension with the rank, and C113 supplies rank≥1.
The checked complete preimage dimension d=1 gives1≤rankJ(Q)≤1, hence
**rank J(Q)=1**. Moreover delta_Q(J(Q)) equals the complete line G19,7,5,2:
its dimension is1 by C116, Mordell–Weil and C115, and it is contained in
that one-dimensional line. This is a global-image equality, not a claim
that every class in a larger Selmer group is realized.

##### 6. Canonical complete kernel and exact rank

The single canonical run used source commit
4042747019f8d033510100f02d083a653251ded8. Producer and independent checker
both returned0, in2.435s total, with empty stderr. The finite check covers
2304 unit products, all4096 raw local vectors and all16 incoming masks,
21 boundary controls,11 generic reference groups and34 rejected mutations.
These finite checks supplement the universal bridges above.

The four actual incoming localizations, in the fixed component-major order,
are

 d1=(0000;0011;0111), d2=(0011;0110;1001),
 d3=(0001;0011;1010), d4=(0001;1111;0010).

The restriction matrix in the certified annihilator basis has rows
0110,0011,0000,0111,0100,0111. Its rank is3. Its complete kernel is
exactly the line with basis1000, equivalently m2=m3=m4=0. Full membership
comparison admits precisely masks0 and1, so no incoming class is omitted.
Therefore

 G19,7,5,2=span(d1)=span(c1)=span(b1*b7), dimension1.

Its C118 nine-coordinate row is100000100 and U support is{2,11,13}
with one-based indexing. The actual field representative is

 d1=−625/2−173a+(199/2)a²+(111/2)a³−8a⁴−(9/2)a⁵,

with exact absolute norm28². The incoming global basis is independent,
so this class is nonzero. Literal products, parity-expanded coordinates
and the norm witness are independently checked, in their stated conventions.
Section5 proves the universal containment, equality of the global rational
descent image with this line, and EXACT **rank J(Q)=1**.

Certificate SHA256:
`f0f8b8019289f530dea06af04836dfe227a6d8210272848b96bb5e3de9104509`.
Checked-result SHA256:
`50689dd9650043583cf40398c91d0e27f9bab9f6fa73d1fdc260affe5dbbbcfd`.

##### 7. Evidence boundary

This E1 universal argument inherits the exact scopes and trust of accepted
premises and primary-source theorems. The independent finite checker is
not a second proof of every theorem or of C118's global completeness.
The exact rank1 and global-image line follow here from matching bounds.
No full Selmer equality, Mordell–Weil generator, saturation, point census,
cube-class exclusion or Beal conclusion is asserted. No E3/E4/E5 follows from finite checks.

### Sources

#### T143 — source applicability for the full dyadic image

2026-09-19. Source memo, not claim acceptance. Only this new file is
written. The T143 preflight, accepted C116/C121 arguments, the T142 proposal
and archived primary texts were read. No arithmetic experiment, duplicate download,
state, Git or historical-file mutation was performed.

**Verdict:** no source gap remains. The all-even genus-two lemma gives
local 2-torsion dimension two, and the dyadic factor in PS12.10 gives
the FULL descent-image dimension four. The unit test modulo 8 follows
from ordinary simple-root Hensel; it requires an error bound at least
three digits beyond the observed valuation. Actual witnesses and all
finite certificates remain obligations of the producer/checker.

##### 1. Primary versions, locators and availability

The three author URLs below resolved live to PDFs on 2026-09-19, with
40, 46 and 49 pages respectively. This verifies public availability;
no assertion of byte equality with the live copies is made. Mathematical
application uses the archived versions and SHA256 values, rechecked here.
Page numbers refer to their author layouts, not original book/journal pages.

| Source | Pinned version and exact use | Author link and unchanged archive |
|---|---|---|
| Bjorn Poonen and Edward F. Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line* (PS) | Author manuscript 10 February 1997, 40 pages; its first page records publication in *J. Reine Angew. Math.* 488 (1997), 141–188. §5 pp. 7–9; Proposition 6.2 pp. 10–11; Theorem 11.3 and Proposition 12.1 p. 23; Lemma 12.10 and diagram (23), p. 29. | [Author PDF](https://math.mit.edu/~poonen/papers/descent.pdf); `../t137-third-sextic-nontorsion-v1/scout-sources/poonen-schaefer-descent-1997.pdf`; SHA256 `0b6ac56490e0ea313dbc436d738bfa343461345920b7466413b06d16e34c4454`. |
| Michael Stoll, *Arithmetic of Hyperelliptic Curves* | Bayreuth SS2019 lecture notes, screen version 8 July 2020, 16:23, 46 pages. Theorem 3.8, p. 13, is Hensel over a complete DVR; the dyadic deduction below uses its proved simple-root form. | [Author PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf); `../t137-third-sextic-nontorsion-v1/references/stoll-arithmetic-hyperelliptic-2020.pdf`; SHA256 `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a`. |
| J. S. Milne, *Abelian Varieties* | Corrected author version 2 January 2022 of the chapter in *Arithmetic Geometry* (1986), 49 pages. Remark 20.11, p. 45, states Mordell–Weil finite generation over number fields. | [Author PDF](https://www.jmilne.org/math/xnotes/AVs.pdf); `../t137-third-sextic-nontorsion-v1/references/milne-abelian-varieties.pdf`; SHA256 `bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c`. |

No software result or conjectural hypothesis is needed for these source
statements. The formulas and finite-ring arguments below are explicitly
deductions, not additional propositions attributed to the authors.

##### 2. Accepted full domain and the local dimension

Use the fixed smooth projective genus-two curve C, Jacobian J and
P+=(-2,540), with

    f=76X^6−240X^5+5649X^4−10538X^3+5541X²−1320X+79564,
    K=Q[a],   g(a)=a^6−12a^4+36a²+3=0,
    L=Q[T]/f ≅ K

as in C118. C116 gives the map on ALL J(k), for Q and every completion,

    delta_k:J(k) → ker(N:K_k*/(K_k*² k*)→k*/k*²),
    ker(delta_k)=2J(k).

Its even-sextic kernel, degree-one/Picard, moving-divisor, closed-point
and nonmonic-normalization hypotheses were checked in T138 sources.md.
The source's cover prime is p=2, while k=Q2 still has characteristic zero
and contains −1. The finite point P+ gives the degree-one class even
though its y-coordinate has positive 2-adic valuation. No good reduction,
positivity, primitivity, integrality, support or height bound is assumed.

C121 supplies the COMPLETE dimension-four global group G=G19,7,5,
with ordered basis `(c1,c2,c3*c5,c4*c5)` in the C120 basis
`c=(b1*b7,b2*b5*b7,b3*b7,b4,b6)`. Every rational descent class belongs
to G. Its field representatives and inherited C118 completeness are
accepted inputs. C113 gives rank≥1; C115 removes rational torsion only,
and makes no assertion that local torsion vanishes.

**The all-even lemma, already used in C121:** for a characteristic-zero
genus-two sextic with n even-sized Galois root orbits, `dim J(k)[2]=n−1`.
PS6.2 identifies J[2] with even subsets of six branch points modulo the
full subset. If a class is Galois-fixed, an automorphism either fixes its
even representative A or sends A to its complement. Complement exchange
would require |A|=6−|A|=3, impossible for an even set. Thus each fixed
class has a stable representative, which is a union of whole root orbits.
Every such union is even, and quotienting their n-dimensional space by
the full-set line gives n−1. This proves the required invariant-quotient
step; PS12.9's separate odd-factor hypothesis is not being discarded.

The exact three quadratic factors in Section 3 therefore give
`dim J(Q2)[2]=2`. The accepted L≅K isomorphism identifies their Galois
embedding sets, so the count applies to f, not merely to the polynomial g.
PS Lemma 12.10 states

    #J(k_v)/phi J(k_v)
      = |p|_v^(−genus·[k_v:Q_ell]/(p−1)) #J(k_v)[phi],

with the absolute value extending that on Q_ell. Here phi=2, p=ell=2,
genus=2 and |2|2=1/2. Thus the quotient has order 4·4=16. By C116,
`dim V2=4`, for the ENTIRE V2=delta_2(J(Q2)). Good reduction is not a
hypothesis. PS12.2, p. 24, explicitly excludes residue characteristic p;
it cannot supply an unramified-image shortcut at 2, regardless of the
separate unaccepted good-reduction scout.

##### 3. Complete exact dyadic algebra from simple Hensel roots

Set `E=Q2(zeta)`, zeta²+zeta+1=0, O=Z2[zeta], and s=1+2zeta, s²=−3.
The residue polynomial is irreducible over F2. For A,B∈Q2,

    v(A+B zeta)=min(v2(A),v2(B)),   v2(0)=+infinity.

At a tie the normalized residue does not vanish, since 1,zetabar are
F2-independent. The norm A²−AB+B² has twice that valuation, proving
multiplicativity. This constructs a complete DVR O with uniformizer 2
and residue F4, including the properties needed for Stoll's Hensel theorem.

Put h(S)=S³−12S²+36S+3. Its reduction has three simple roots 1,zeta,zeta²
in F4. Exact finite certificates `R_i,N∈O/2^N`, with those residues,
`h(R_i,N)=0 mod2^N` and unit derivative give unique roots R_i∈O and
`v(R_i−R_i,N)≥N`. This is ordinary simple-root Hensel, not a claim about
zeros inferred from a displayed p-adic approximation.

The identity h(R)=R(R−6)²+3 gives

    1/(R−6)=−R(R−6)/3,
    a_i=s/(R_i−6)=−s R_i(R_i−6)/3,
    a_i²=R_i,   g(a_i)=0.

All denominators R_i−6 are units; polynomial substitution uses only
the fixed dyadic unit denominator 3. Let tau(zeta)=zeta². Uniqueness
of lifts gives tau(R0)=R0, tau(R1)=R2, and tau(s)=−s. The six distinct
roots of g form exactly these conjugate pairs:

    {a0,−a0},   {a1,−a2},   {a2,−a1}.

None is rational: for a0 use its nonzero sign change; for a1,a2 use
the distinct squares R1,R2. Each pair gives an irreducible quadratic,
and their degrees exhaust six. Therefore the complete ordered map is
`K⊗Q2≅E³`, `a↦(a0,a1,a2)`. The two roots R1,R2 yield two factors of
g, not one. The common formal choice of zeta fixes all three coordinates.

##### 4. Full unit quotient modulo 8 and its error requirement

Write R8=(Z/8)[zeta]/(zeta²+zeta+1). It has 48 units. If z²=1 in R8,
then zbar=1 in F4, so z=1+2b with b modulo 4. The condition is
`bbar²+bbar=0`, giving two residue choices and four lifts for each.
The squaring kernel has size eight, the square image size six, and the
unit quotient has eight elements, hence F2-dimension three.

**Completeness, derived from Stoll3.8:** if a unit u has a square residue
modulo 8, choose a unit v with u/v²=1+8c, c∈O. The polynomial
`t+2t²−c` has a simple root modulo 2 and derivative 1+4t. Hensel gives
t∈O, and `(1+4t)²=1+8c`. Thus u is a square in E. The converse follows
by reduction. This proves sufficiency of the finite criterion without
using an unstated strong-Hensel theorem or an odd-prime square test.

For any nonzero z∈E, its complete squareclass is the valuation parity
and the unit coset of z/2^v(z) in R8*/R8*². This gives dimension four
per component. A complete 48-unit table, its six squares, eight cosets,
and a checked three-bit basis suffice for a finite encoding; arbitrary
labels or a subset of residues do not establish completeness.

For H∈E[S], let c be the minimum valuation of its nonzero coefficients.
Factoring R_i^j−R_i,N^j gives

    v(H(R_i)−H(R_i,N)) ≥ N+c.

All coefficients, including denominators from T and global representatives,
enter this bound. If the exact nonzero approximation z_N has valuation k,
require `N+c≥k+3`. Then the true valuation is k and z/2^k is fixed
modulo 8. Equivalently z/z_N∈1+8O, hence their squareclasses agree.
This also covers k<0 and tied coefficients A+Bzeta. A bound merely >k
certifies the residue modulo 2, which is insufficient here. An approximate
zero is only a lower bound unless a formal polynomial identity proves zero.
Underresolved values must remain unresolved or receive greater precision.

##### 5. Scalar image and ordinary algebra norm

The same Hensel argument over Z2 gives the usual Q2 square criterion:
even valuation and odd unit 1 modulo 8. Consequently Q2*/Q2*² has
dimension three, generated by 2,−1,5. Its kernel in E*/E*² is exactly
{1,−3}: a nonsquare rational d becoming square would generate the same
quadratic field E. Here −3 has the Q2 class of 5. Hence the FULL scalar
image in E³ has dimension two, generated by the diagonal images of 2
and −1. Those images are independent; the first has odd valuation and
the second is a nontrivial unit class. Raw dimension 12 gives dim H2=10.

Norm valuations from E are even. For a unit A+Bzeta, its norm unit is
computed by A²−AB+B² modulo 8; the F4 norm alone loses necessary data.
The exact identities

    N(1+3zeta)=7,      N(1+4zeta)=13

give the independent Q2 unit classes −1 and 5. Thus the norm image has
dimension exactly two. It kills all diagonal scalars, whose full norm
is a sixth power, so the induced norm on H2 has rank two and kernel
dimension eight. These are ordinary norms, including every component.
The two scalar columns and norm matrix must use the same certified
unit-coordinate table as all evaluated symbols.

##### 6. Genuine divisor witnesses and the universal global restriction

For rational x, nonzero f(x) with even valuation and unit 1 modulo 8
gives an actual y∈Q2 by the preceding Hensel proof. The good divisor
[(x,y)−P+] has symbol `[(x−T)/(-2−T)]`. Both factors must be evaluated;
the sign of y is immaterial. Its norm is f(x)/540², using
`N(x−T)=f(x)/76` and cancellation in degree zero.

If the selected scope includes degree-two points over E, let x=A+Bzeta,
A,B∈Q, B≠0. A nonzero-square certificate for f(x) in E supplies y∈E.
Since x generates E, this is a genuine closed point of degree two.
C116's tensor-algebra norm gives for its divisor minus 2[P+]

    [T²−(2A−B)T+(A²−AB+B²)].

The omitted denominator is the actual square (-2−T)². The formula remains
valid when E tensor K2 is a product. Failure of these witness forms to
span does not reduce the already proved dimension of V2.

Let S be the TWO-dimensional scalar subspace in raw F2^12. Four genuine
divisor vectors w1,…,w4 certify the full image precisely when
`rank(S,w1,…,w4)−rank(S)=4`. Membership follows from their actual
divisors; equality with V2 follows from Section 2. A sampled smaller
span is not a valid condition for excluding global classes.

After that certificate, localize all four accepted C121 representatives.
The COMPLETE preimage consists of the 16 global masks whose raw image
belongs to span(S,w1,…,w4). Check its full kernel and reported basis,
with the coordinate expansions in the fixed incoming basis. No dimension
drop is a premise; the accepted rank lower bound supplies a consistency
check, not permission to discard discrepant finite evidence.

PS diagram (23), p. 29, makes descent commute with localization. It
requires a degree-one divisor class at every completion, supplied by P+
as checked in C116. Hence EVERY rational descent class lies in this full
preimage. C116 injectivity, Milne's Mordell–Weil theorem and C115 give
rank J(Q)=dim J(Q)/2J(Q), so its dimension bounds the rank above;
C113 bounds it below by one. This does not compute the full Selmer group,
exact rank, generators, saturation, rational-point census or a Beal result.

##### 7. Remaining obligations and evidence scope

No primary-source access or interpretation gap remains. The new finite
root, unit-table, scalar/norm, strict-precision, genuine-witness and
complete-preimage certificates still require independent checking.
No claim is accepted by this source memo or by author-URL availability.
Accepted global completeness and its original E1 trust limits are inherited;
no GRH premise or independent proof of those algorithms has been added.

<a id="s144"></a>

## 144. Chabauty annihilator

Statements and finite conclusions

**C123.** Let C/Q be the smooth projective model of y^2=76x^6-240x^5+5649x^4-10538x^3+5541x^2-1320x+79564, J=Jac(C), Pplus=(-2,540), Pminus=(-2,-540), D=[Pplus-Pminus], eta0=dx/(2y), eta1=x dx/(2y). For I_i=<97D,eta_i> in Q19, the integration pairing satisfies I0/19=1 mod19 and I1/19=16 mod19, both integral units. Hence Omega=(I1/19)eta0-(I0/19)eta1 is a primitive regular differential annihilating EVERY E in J(Q), with reduction (16+18x)dx/(2y). C has good reduction19 with exactly20 residue points including infinity; Omega has zero order0 at each, so EVERY residue disk contains at most one point of C(Q). In particular Pplus and Pminus are each the unique rational point in their respective disks. Moreover 2<=#C(Q)<=14 by the accepted rank1 and good reduction count12 at11.

### Proof

#### T144 — translated formal logarithm and residue disks

2026-09-19. Working proof for the complete C123 statement, target E1.
The canonical finite group-law certificate and independent Fraction-ball
replay both pass. Acceptance requires the separately recorded final semantic
review; the finite checker alone does not prove the universal source theorems.

##### Domain and exact model

Fix C,J,P± and f as in C122. All points of the smooth projective C(Q)
are in scope, with no height, sign, integrality or denominator restriction.
C122 gives rank J(Q)=1, C113 gives non-torsion D=[P+−P−], and C119
gives good reduction19. Let q(t)=t^6 f(1/t). The exact simple Hensel
root rho∈19Z19 satisfies q(rho)=0; q'(rho)=c is a unit, c≡7mod19.
The transformations

 X=c*x/(1−rho*x), Y=c²*y/(1−rho*x)³,
 x=X/(c+rho*X), y=c*Y/(c+rho*X)³

give a projective isomorphism over Q19 to an odd monic quintic curve
Y²=F(X), where F(X)=c^4*(X/c)^6*q(rho+c/X). The term of degree6
vanishes by the EXACT relation q(rho)=0; the coefficient of degree5
is c^4*c*c^(−5)=1. All coefficients are integral. The underlying binary
change has unit determinant, so it preserves the good integral model.
The inverse formula for y follows by substituting 1−rho*x=c/(c+rho*X).
The rational local branch point becomes the unique point ∞ of the quintic.
This quintic is generally only over Q19. Its disks contain the transported
points of the ORIGINAL C(Q); no assertion about a quintic over Q is needed.

With old basis eta0=dx/(2y),eta1=x dx/(2y) and new basis
theta0=dX/(2Y),theta1=X dX/(2Y), direct differentiation gives

 eta0=c*theta0+rho*theta1, eta1=theta1.

Both are integral bases and the basis-change determinant c is a unit.
In the new model D=2[A−∞], where A is the image of P+. This follows
from div(X−X(A))=A+iota(A)−2∞.

##### A smooth translated chart

Let b be the exact simple Hensel root b²=79564 with b≡7mod19, and
let B be the image of (0,b). The reductions are
 Abar=(5,12), Bbar=(0,1).
Both are nonbranch points with distinct x-coordinates. Put
Z=[A+B−2∞], with monic Mumford polynomial u0=(X−X(A))*X.
Its reduction is X(X−5), and the reduced interpolation polynomial is6X+1.
The Abel map from this neighborhood of A+B to J is etale: its differential
in the two x-parameters has columns(1,X(A))/(2Y(A)) and(1,0)/(2Y(B)),
whose determinant is a unit. There is therefore a genuine smooth chart.

Let M be a certified positive integer annihilating Dbar. One option is
M=#J(F19), obtained by complete curve counts and the genus-two identity
 #J(Fp)=(N1²+N2)/2−p.
Then MD∈J1 and the reduced representative of Z+MD in this chart splits
uniquely as A'+B' with A',B' reducing to A,B, respectively. The group-law
certificate must establish this class equality, not just v²=F modulo u.
Sage's displayed precision or equality branches alone do not establish it.

##### Certificate arithmetic and its exact meaning

A rational ball(a,N) encloses an exact scalar z with v19(z−a)≥N.
Exact rational constants may carry infinite precision. A certified lower
valuation is min(v19(a),N). Addition takes the minimum precision;
multiplication takes min(Na+lower(b),Nb+lower(a)). Inversion requires
v19(a)<N, proving the denominator nonzero, and gives precisionN−2v19(a).
These follow by expanding errors and z^(−1)−a^(−1)=(a−z)/(az).
They apply to negative valuations as well. A finite ball containing zero
does not establish exact zero or a polynomial degree drop.

The source theorem for group arithmetic is Stoll4.18 over the actual
field Q19. To certify its rational formulas independently, use monic
Mumford pairs(u,v) with u dividing F−v². For coprime u1,u2, solve the
CRT conditions w≡v1modu1,w≡v2modu2 and set U=u1*u2. Coprimality
is proved by a nonzero determinant of multiplication by u1 modulo u2,
which supplies its inverse by the adjugate formula. For doubling, solve
  2v*t ≡ (F−v²)/u mod u,
and put U=u²,w=v+u*t. The nonzero determinant for multiplication by2v
modulo u proves this inverse exists. Both constructions make U divide
F−w² as an EXACT polynomial identity and represent the required sum.
Doubling is justified by equal operand identity, never approximate equality.

If degU>2, put U1=(F−w²)/U, normalize U1 to monic by its certified
nonzero leading coefficient, and set v1=−w modU1. The divisor of Y−w
proves this is the same Jacobian class. Repeating while necessary gives
the reduced representative. All polynomial divisions here are exact by
the preceding identities. Monic long division can cancel the identical
leading terms structurally; it cannot treat an arbitrary small remainder
as identically zero. Every actual leading coefficient or scalar inverted
must have its nonzeroness and precision loss certified.

Induction on the fixed addition/doubling graph proves its labels in the
Jacobian, while independently propagated balls enclose all coefficients.
Thus a final enclosure of sufficient precision certifies the genuine
class Z+MD and its chart displacement. The independent checker must
reject an unresolved branch or insufficient precision. It need not trust
the producer's internal gcd branches or its advertised output precision.

##### Tiny integrals and rigorous first nonzero layer

Here log(R) denotes the integration-pairing vector
(<R,theta0>,<R,theta1>) from Stoll Corollary6.5. This fixes its basis
without relying on a separate convention for formal-group coordinates.

For a nonbranch integral point (a,y), y is a unit and the implicit equation
gives y(X)∈Z19[[X−a]] with that constant term, because 2y is a unit.
Thus both regular differential coefficients lie in Z19[[X−a]]. If
Delta∈19^s Z19, s≥1, integration of terms of degree n−1 for n≥2 has
valuation at least ns−v19(n)≥2s≥s+1. Indeed v19(n)≤n−2 for n≥2,
and ns−(n−2)≥2s when s≥1; the valuations tend to infinity, so the same
bound holds for the entire convergent tail. Consequently the genuine abelian
logarithm, paired with theta0/theta1, satisfies

 log(MD)=sum_i DeltaXi/(2Yi)*(1,Xi) mod19^(s+1),

when the two displacements have valuation at least s. This is the tiny-
integral/logarithm identity from the primary sources, with the explicit
tail bound just proved; the method requires no global Coleman evaluation.

Suppose u−u0=19^s*(h1*X+h0) mod19^(s+1), and at least one hi is nonzero
mod19. The simple-root expansion gives
 deltaA=DeltaXA/19^s=−h1−4h0,
 deltaB=DeltaXB/19^s=4h0 mod19.
Hence the normalized new-basis logarithm is

 (L0,L1)=(5h0−4h1,−4h0−h1) mod19.

This linear map is invertible. It is nonzero exactly when(h0,h1) is;
the valuation of log(MD) is therefore EXACTLY s. No truncated zero is
called a zero logarithm. The old-basis normalized log is(7L0,L1) mod19.
An exact nonzero differential annihilating D is obtained by taking a
perpendicular to its exact logarithm; its primitive reduction in the old
basis is(L1,−7L0), and in the new basis is(L1,−L0), up to a unit scalar.

Since rank J(Q)=1 and D is non-torsion, J(Q)/<D> is finite. Bilinearity
over Q19 implies that the same differential annihilates EVERY class in
J(Q). No full generator or saturation assumption enters this conclusion.
Multiplication by any nonzero M does not change the annihilator line.

##### Every residue disk and evidence boundary

Write the new primitive reduction as(A0+A1*X)dX/(2Y). If A1=0 its
only zero is ∞ with order2. If A1≠0, let r=−A0/A1. If F(r)=0 the
branch point has order2 (use Y as local parameter). If F(r) is a nonzero
square there are two rational zeros each of order1. If F(r) is nonsquare
there are no F19-rational zero disks. All remaining orders are zero.
The certificate may equivalently enumerate the original special fiber,
whose affine equation is y²=7x^5+6x^4+7x³+12x²+10x+11. The reduction
map is X=7x,Y=11y, with the respective unique infinity points identified.
The same order formula holds for this nonmonic quintic: in the reciprocal
chart v²=7t+O(t²), v is a parameter, and dx/(2y) has order2 while
x dx/(2y) has order0. Thus the old-basis reduction and all original disks
can be checked directly without confusing their coordinate conventions.
The entire point table must include ∞. Stoll's disk bound nu+1 applies
because19>nu+2; the exact differential annihilates all rational classes.
A known rational point fills a disk with nu=0; a disk lacking a known
point is not thereby empty. Summed bounds alone are not a point census.

Separately, Stoll's Coleman bound, accepted rank1<2 and the accepted good
reduction/count N11=12 give #C(Q)≤14. This requires no logarithm computation.
Neither that bound nor the prospective disk table excludes a remaining
cube class or proves Beal. E1 retains the trust of C122 and primary-source
theorems; the finite checker is not a second proof of all of them.

##### Canonical specialization and the complete C123 conclusion

The immutable runs/canonical-v1/certificate.json (SHA256
b390fc498506484b2ea52156c5fe7bb3323e380b6ba517ffa9c1902a8f0020bd)
and checked.json give the following independently reconstructed values.
Input precision is20; each of the12 group nodes has its exact scalar label
in the basis [A−∞],[B−∞]. The last two are (194,0) and (195,1), so the
translated difference is exactly194[A−∞]=97D. The final pairs have the
same reduction, which itself proves97Dbar=0 by the reduction homomorphism.
Dbar is nonzero and97 is prime, hence its exact order is97. The complete
counts N19=20,N19²=414 give #J(F19)=388, consistently with this order.

The only nonunit composition determinant occurs at step10: its valuation
is2, its absolute precision21 and its inverse precision17. The following
two reduction leading coefficients have valuation−2 and precision17;
their inverses have precision21. These divisions are allowed over Q19,
and their losses are propagated by the independent balls. The final
nonconstant u coefficients have absolute precision19 and both v
coefficients precision18. Thus the required congruences modulo19²
are certified with ample margin, without trusting Sage's precision claims.

Modulo361, the baseline support is X=24,0 with Y=354,343. The endpoint
has u=X²+242X+38, v=44X+191. Its respective simple points are
(328,183),(152,20). Hence the two X displacements divided by19 reduce
to16,8, giving new logarithm contributions (7,16),(4,0). Equivalently,
(u−u0)/19≡14X+2, and the coefficient formula gives (11,16).
Both methods give first depth exactly1. Transporting the basis gives

 (I0/19,I1/19)≡(1,16) mod19,  I_i=<97D,eta_i>.

Both entries are integral units. Therefore the exact differential
Omega=(I1/19)eta0−(I0/19)eta1 is primitive and annihilates every E∈J(Q)
by the preceding rank-one argument. Its old reduction is
(16+18x)dx/(2y)=(16−x)dx/(2y), with no unspecified scaling.

The full original special fiber consists of the following19 affine points
and the unique infinity point. Each displayed y choice is a separate disk.

| x | y | Order of Omega in each disk | Rational points per disk |
|---|---|---|---|
| 0 | 7,12 | 0 | at most1 |
| 3 | 6,13 | 0 | at most1 |
| 4 | 3,16 | 0 | at most1 |
| 7 | 4,15 | 0 | at most1 |
| 9 | 4,15 | 0 | at most1 |
| 11 | 2,17 | 0 | at most1 |
| 13 | 0 | 0 | at most1 |
| 15 | 7,12 | 0 | at most1 |
| 17 | 8,11 | 0 | at most1 |
| 18 | 9,10 | 0 | at most1 |
| infinity | — | 0 | at most1 |

The numerator root x=16 is absent from the point table; its curve value
is a nonsquare. The coefficient of x is nonzero, so infinity has order0
as checked in the reciprocal parameter above. Thus Stoll6.9 applies to
every disk with19>0+2. For any disk containing a rational Q, the primitive
of Omega based at Q vanishes on every rational P in that disk because
[P−Q]∈J(Q); its zero bound proves the asserted cardinality. For a disk
without rational Q the same bound is vacuous. This explicitly passes from
the integration pairing to ALL rational points, independently of the base
point used to compute the logarithm.

Pplus reduces to(17,8) and Pminus to(17,11); f(−2)=540² and their
distinctness verify the lower bound2 and uniqueness within these disks.
For the stronger total bound, the accepted C115/T137 index binds the
complete good-reduction row at11 with N11=12. Stoll6.10 applies to the
original genus2 curve, rank1<2, and11>2g=4, giving12+2g−2=14.
Consequently2≤#C(Q)≤14. No unknown disk is declared empty, no generator
or saturation is assumed, and the full rational-point census remains
outside C123.

### Sources scout

#### T144 — source scout for a reduced annihilator

2026-09-19. Source applicability and a proposed finite certificate, not a new
accepted claim or a mathematical run. Only this file is authored by this scout.
Accepted inputs are C122 (rank one), C113 (the specified D is non-torsion), and
C119 (good reduction at 19). Their numerical and geometric certificates are not
recomputed here. All valuations below have v_p(p)=1; p=19 unless stated otherwise.

##### Primary source and precise scope

Michael Stoll, *Arithmetic of Hyperelliptic Curves*, Bayreuth SS 2019,
screen version 2020-07-08 16:23, 46 pages, author lecture notes:
<https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf>.
The author URL was live-checked on 2026-09-19; the version line is unchanged.
The actual archived PDF and extracted text were read, not just search snippets.
Archive: `artifacts/m2/t137-third-sextic-nontorsion-v1/references/stoll-arithmetic-hyperelliptic-2020.pdf`.
PDF SHA256: `7c371b05a0e21e12ec7226036cdf61a296b1011a0c043569ffca7a2705ef7a0a`.
Locators below are printed page numbers (also one-based PDF page numbers).

- Corollary 3.11, pp. 14–15: smooth residue points lift; the following paragraph
  gives an integral power-series parameterization when the indicated partial
  derivative is a unit.
- Lemmas 4.16–4.17, pp. 25–26, and Theorem 4.18, pp. 26–27: Mumford
  representatives and composition/reduction over a field for an odd-degree
  hyperelliptic model. The theorem includes a divisor proof.
- Lemma 4.20, pp. 28–29: reduction is a group homomorphism, including over Q_p.
- Lemma 6.3, pp. 39–40: regular-differential basis x^j dx/(2y), 0<=j<g.
- Theorem 6.4(2)–(4), pp. 40–41: under smooth projective absolute
  irreducibility and good reduction, same-disk integrals are formal primitives;
  endpoint additivity and vanishing on principal divisors hold.
- Corollary 6.5, p. 41: those integrals give an additive pairing on J(Q_p),
  linear in regular differentials. Corollary 6.6's proof, p. 42, applies rank.
- Lemma 6.9, pp. 43–44: reduced differential order nu gives at most nu+1
  zeros in the disk when p>nu+2. Theorem 6.10, p. 44, sums the disk bounds.

These are unconditional mathematical statements. Stoll proves the Mumford and
disk-bound statements, but explicitly does not prove existence in Theorem 6.4.
His primary historical reference there is Robert F. Coleman, *Torsion points
on curves and p-adic abelian integrals*, Ann. Math. (2) 121 (1985), 111–168.
That original article has not been independently inspected in this scout;
Stoll's exact stated theorem is the analytic premise. The notes supply no
certificate code for this curve; none is inferred from their existence.

Literal-source caution: the explicit numerator displayed on Stoll p. 28 is
rendered with h_2 a_2 b_2, although the congruence modulo a_1 calls for b_1.
Do not copy that expression unchecked. The proof and congruences of Theorem
4.18 suffice. A separately derived Bezout numerator is
h_1 a_1 b_2+h_2 a_2 b_1+h_3(b_1 b_2+F), divided by d; check its identities.
Theorem 4.18 is over a field, not a license for unrestricted gcd or division
over Z/p^N Z.

##### Inference: an integral odd model and a suitable translated divisor

Write q(t)=t^6 f(1/t). The prospective finite model certificate must show that
rho is the simple root congruent to 0 modulo 19 and c=q'(rho) is a unit.
Set t=rho+1/u, v=y/x^3, V=u^3 v, X=c u, Y=c^2 V. Then

    F(X)=c^4 [(u^6 q(rho+1/u)) evaluated at u=X/c]

is an integral monic quintic: q(rho)=0 exactly, and the u^5 coefficient is c.
The transformation of the binary form has unit determinant and the further
scalings are units, so it transports the already accepted good model.
The certificate must check the model map and its inverse on the curve, and
must not discard a merely small degree-six coefficient as a numerical zero.
One safe representation performs polynomial identities modulo q(rho)=0
before substituting a finite Hensel approximation. The rational Weierstrass
point at infinity supplies the base point required by Stoll 4.16–4.18.

Let M be a nonzero integer certified to annihilate the reduction of D;
M=#J(F_19) is sufficient, but a certified annihilator of the particular
reduced class also suffices. Thus MD is in the kernel of reduction.
Choose actual local points Q_i=(x_i,y_i), i=1,2, with x_i,y_i integral,
y_i units, and x_1-x_2 a unit. Define B=[Q_1+Q_2-2 infinity].
The required group-law certificate produces B'=MD+B with Mumford pair
(U',V'), U' monic quadratic, integral coefficients, F-V'^2 divisible by U',
and reduction equal to the pair for B, including its y-signs.
Simple Hensel lifting then splits U' into roots x_i' congruent to x_i;
Q_i'=(x_i',V'(x_i')) is on the same disk as Q_i. Consequently

    MD=[Q_1'+Q_2'-Q_1-Q_2].

This argument only needs the produced pair and its group equality. A raw
pair satisfying U' | (F-V'^2) establishes a divisor, not that group equality.
The two distinct residual x-coordinates exclude a hyperelliptic pair and
give the nonspecial degree-two chart needed at the translated point.

##### Inference: rigorous linear truncation at every positive depth

Use eta_0=dX/(2Y), eta_1=X dX/(2Y). Define the genuine integration vector

    I(E)=(<E,eta_0>,<E,eta_1>)

by Stoll Corollary 6.5. No separate normalization or identification of a
formal-group logarithm is needed for the annihilator argument.
On the disk of Q_i put z=X-x_i. The unit derivative 2y_i gives the unique
series Y_i(z) in Z_p[[z]] with Y_i(0)=y_i and Y_i(z)^2=F(x_i+z).
Its reciprocal 1/(2Y_i(z)) is integral as well. Thus the constant coefficient
vector of the two differentials on this disk is (1,x_i)/(2y_i).

Let delta_i=x_i'-x_i and k=min_i v_p(delta_i), ignoring a zero coordinate
whose valuation is infinity. For a nonzero displacement pair, k>=1.
Theorem 6.4(2) and Corollary 6.5 give the exact sum of the two tiny integrals.
Each nonlinear integrated term has the form a_(m-1) delta_i^m/m, m>=2,
with integral a_(m-1). For every odd p,

    v_p(a_(m-1) delta_i^m/m) >= m k - v_p(m) >= 2k.

Indeed v_p(m)<=m-2 for m>=2 and p>=3. The valuations also tend to infinity,
so this bounds the whole convergent tail, not just a finite truncation. Hence

    I(MD) = A (delta_1,delta_2)^t + O(p^(2k)),
    A = [[1/(2y_1),1/(2y_2)], [x_1/(2y_1),x_2/(2y_2)]].

Its determinant (x_2-x_1)/(4y_1y_2) is a unit. Therefore the vector has
exact common valuation k, and the nonzero reduced primitive vector is

    ell = A mod p * ((delta_1,delta_2)/p^k mod p).

At k=1, coordinates modulo p^2 suffice. If k>1, coordinates modulo p^(k+1)
still suffice using this same linear formula: 2k>=k+1. Higher Taylor
coefficients are unnecessary. If both displacements vanish modulo p^N,
the finite data show only depth at least N; they cannot assert zero or
nonzero, and the bounded attempt must raise its justified precision or stop.

Let I(MD)/p^k=(u_0,u_1). Then omega=u_1 eta_0-u_0 eta_1 is an actual
nonzero primitive regular differential, reducing to ell_1 eta_0-ell_0 eta_1.
Accepted rank one and non-torsion D imply each E in J(Q) satisfies
nE=aD+T for some n!=0, integer a and torsion T. Pairing additivity kills T
and shows <E,omega>=0. Neither a full Mordell-Weil generator, saturation,
nor the condition p does not divide M is needed; M is a nonzero scalar.

##### Exact finite certificate needed before using this bridge

1. Pin the input claims and the exact model identities, simple root condition,
   good reduction, basis convention, and image of D on the odd model.
2. Certify M by full finite-field point counts and the genus-two Jacobian
   formula already sourced in T137, or directly verify M times the reduced D.
3. Specify Q_i by exact Hensel root data and fixed x_i, with the unit tests.
4. Give a group-law chain for B'=MD+B. Check every Bezout/congruence,
   composition and reduction identity, all exact polynomial divisions and
   all scalars that are inverted. An ordinary field Cantor computation can
   pass through nonintegral coordinates; translation only fixes the final
   chart. Either use an everywhere regular chain with certified unit
   denominators, or propagate every nonunit division's valuation loss.
   Repeated numerical precision agreement is not this certificate.
5. Show the final quadratic is integral and splits simply with the correct
   y-signs; recover its two roots and the baseline Q_i to the proven output
   precision. Verify the first nonzero displacement digit, k and ell.
6. Check the resulting reduced differential at every projective residue
   point, including infinity, before asserting all disk bounds. In genus
   two its effective zero divisor has total degree two, and 19>nu+2 always;
   Stoll Lemma 6.9 then bounds every disk by nu+1. An empty disk or a zero
   of the annihilator does not itself prove a rational-point census.

Falsifiers include a nonunit chart determinant; a wrong root or y-sign;
failure of the claimed group equality; any unaccounted loss of precision;
a vanishing alleged first digit; omitted points at infinity; or dependence
on rank one without the accepted C122 premise. No value of M, ell, disk
table or group-law success is asserted by this scout.

##### Comparison with direct arithmetic at 11

The analytic tiny-integral argument works on the original even sextic at
11 with the same differential basis; accepted T137 gives M=117, avoiding
a new cardinality count. However the cited Mumford algorithm has an
odd-degree hypothesis. The accepted field contains sqrt(-3)=a(a^2-6),
so a branch root over Q_11 would imply -3 is a square there. For odd
p!=3 this is equivalent to p congruent to 1 modulo 3 (the quadratic
extension is generated by a primitive cube root of unity); 11 and 23 are
2 modulo 3. Hence neither place offers a local rational branch point
for this odd-model conversion. This is an arithmetic-method obstruction,
not an obstruction to Chabauty itself. Direct even-model group arithmetic
would require its own proved divisor algorithm. The p=19 translated
odd-model route therefore has the shorter sourced finite certificate.

Verdict: the analytic bridge is available and the linear truncation is
rigorously sufficient. The concrete remaining obligation is the finite
group-law/precision certificate, not a black-box Coleman integral routine.

<a id="s145"></a>

## 145. Nineteen disk sieve

Statements and finite conclusions

**C124.** Let C/Q be the smooth projective model of y^2=76x^6-240x^5+5649x^4-10538x^3+5541x^2-1320x+79564, J=Jac(C), Pplus=(-2,540), and delta the accepted x-T descent in the C118 field K=Q[a]. At19 use the ordered components a-2,a+2,a^2-2a-2,a^2+2a-2 and let lambda4 be the residue unit squareclass bit on component4. It descends through all scalar/square classes; loc19(delta_Q(J(Q))) is the nonzero line represented by0110 and equals ker(lambda4 on V19). Put R(X,Z)=X^2-XZ+10Z^2. For EVERY P in C(Q19), with primitive local homogeneous hyperelliptic coordinate(x:z), (-1)^lambda4(delta19([P-Pplus]))=chi19(R(xbar,zbar)/16). In particular this sign is+1 for EVERY P in C(Q). The image red19(J(Q)) is the FULL preimage of that nonzero line under J(F19)->J(F19)/2J(F19)=V19, and has order194. The involution-fixed residue disks(13,0) and infinity contain no rational point. EVERY P in C(Q) is affine with x,y in Z19 and x mod19 in{3,9,11,15,17}; its reduction lies among exactly10 disks satisfying these necessary filters, each with at most one rational point. Thus2<=#C(Q)<=10; Pplus and Pminus=(-2,-540) uniquely occupy the two disks with xbar17.

### Proof

#### T145 — a universal norm-character disk sieve

2026-09-19. Working proof for C124, target E1. The finite values below
passed the independently implemented checker in runs/canonical-v1. Full
acceptance, including the semantic review, is recorded in verification.md.

##### Statement and accepted premises

Fix C/Q, the smooth projective curve
y²=f(x)=76x⁶−240x⁵+5649x⁴−10538x³+5541x²−1320x+79564,
J=Jac(C), P+=(-2,540), P-=(-2,-540), D=[P+−P-]. Write
L=Q[T]/f≅K=Q[a], g(a)=a⁶−12a⁴+36a²+3=0, with the exact maps of C118.
Let delta_k:J(k)→K_k*/(K_k*²k*) be C116's descent, with kernel2J(k).
Its good-divisor evaluation and localization are fixed by that construction.

C122 gives the ENTIRE global image span(d1), d1=b1*b7, and rank J(Q)=1.
C119 gives good reduction at19 and four ordered unramified components E_i
with residue factors a−2,a+2,a²−2a−2,a²+2a−2, degrees(1,1,2,2).
The entire local descent image is

 V19={b∈F2⁴ : b1+b2+b3+b4=0}/<epsilon>, epsilon=(1,1,0,0).

These b_i in unit-coordinate vectors are bits, not the global generators
with the same traditional names. C123 gives at most one rational point
in each of the20 residue disks. Its verified finite package supplies
|J(F19)|=388 and ord(Dbar)=97. C118 supplies irreducibility of f over Q
and the specific field maps/representatives used below.

For component E4 define the bit lambda4(h) to be the square/nonsquare
character of the residue of h4/19^{v4(h4)}. The target conclusion is:

1. lambda4 is well-defined on the scalar/square quotient. The localized
   global descent line is exactly ker(lambda4:V19→F2), and is nonzero.
2. Set R(X,Z)=X²−XZ+10Z². For EVERY P∈C(Q19), let(x:z)∈P¹(Q19)
   be its hyperelliptic coordinate and choose primitive x,z∈Z19. Then

   (-1)^{lambda4(delta19([P−P+]))}=chi19(R(xbar,zbar)/16).       (1)

   This includes branch points and all residue disks. In particular every
   rational P satisfies the right side=+1.
3. The entire image of J(Q) in J(F19) is the preimage of that line under
   J(F19)→J(F19)/2J(F19)≅V19. Its order is194.
4. Every P∈C(Q) is affine, x,y∈Z19, and x mod19∈{3,9,11,15,17}.
   Thus2≤#C(Q)≤10. The possible rational reductions are precisely the
   ten disks in the necessary set tabulated below; their actual occupancy
   is not asserted. P± uniquely fill the two disks with xbar=17.

No height, sign, denominator bound or primitivity restriction is imposed
on C(Q). "Possible" throughout refers to satisfying these necessary filters,
not to existence of a rational point in every remaining disk.

##### The four unit characters and exact local line

For a unit u of an unramified E/Q19 of degree d, odd-prime Hensel lifting
shows that u is square iff its nonzero residue is square. Moreover

 chi19(Norm(ubar))=ubar^{(19^d−1)/2}=chi_(19^d)(ubar).

This norm bit has no degree weight. A scalar19 contributes unit1 in every
component. A base unit contributes its own character when d is odd and
character+1 when d is even. Hence every Q19* scalar has lambda4=0,
including scalars with nonzero valuation; component squares also have bit0.
This proves lambda4 descends to the full target quotient.

Independently reduce C118's exact global representatives modulo the four
ordered factors. The finite certificate must give:

| Global representative | Four residue units | Four residue norms | Bits |
|---|---|---|---|
| b1 | 7;4;17+11a;7+17a | 7,4,3,12 | 0011 |
| b7 | 5;8;15+a;16+12a | 5,8,6,2 | 0101 |
| d1=b1*b7 | 16;13;11+14a;7+5a | 16,13,18,5 | 0110 |

Their valuations are all0, as already certified in C119. The nonzero
class0110 is distinct from0000 moduloepsilon=1100. The complete quotient
of all eight even-sum unit vectors has representatives
0000,0011,0101,0110. Its fourth-bit kernel is exactly{0000,0110}.
Thus the localized global line is that kernel. This certifies the entire
line condition; replacing it by the zero class would be too restrictive.

##### Matching the actual fourth field component

The reduced original quintic factors as

 fbar=7(x+6)(x²+4x+15)(x²−x+10).

Both quadratics are irreducible over F19 and all factors are distinct.
Use phi(T)=a from C118, whose rational coefficient denominators are
19-units. Its reduction in ascending coefficients is[14,16,11,0,16,0].
The two independent finite tests give

 phi(T)≡8+13T mod(T²+4T+15), satisfying a²−2a−2;
 phi(T)≡14+8T mod(T²−T+10), satisfying a²+2a−2.

All other component-polynomial remainders in each test are nonzero.
In particular component4 corresponds to R(T,1)=T²−T+10, not the other
quadratic. The inverse map T(a) has denominator19; no reduction of that
inverse is used.

To justify that this identifies an ACTUAL local field factor, let E/Q19
be the unramified quadratic extension with residue root tbar of R. Since
fbar'(tbar)≠0, Hensel gives a unique theta∈O_E reducing to tbar and
satisfying f(theta)=0. Its residue is not in F19, so theta generates E.
The exact map a=phi(theta) satisfies g(a)=0 by the accepted field identity;
its reduction satisfies only the fourth factor of gbar. Hensel factorization
of g therefore identifies E with E4 and theta with the image T4 of T.
In particular T4 is integral and its residue has minimal polynomial R.
This argument treats the leading coefficient76 correctly even though it
is not a19-unit; the simple finite root of f is sufficient.

##### All local points, projective coordinates and the exceptional disks

Take first a good affine P∈C(Q19), meaning away from ramification and the
generic infinity fiber. Write its x-coordinate as x/z with primitive
x,z∈Z19 and z≠0. The base P+ is good. C116/PS §5 gives

 delta19([P−P+])=class((x/z−T)/(-2−T)).

In E4 this representative is (x−zT4)/(z*(-2−T4)). Both x−zT4 and
-2−T4 are units: otherwise their residues would force the nonrational
tbar∈F19² to equal a rational residue, or primitive(x,z) would vanish.
Their residue norms are R(xbar,zbar) and R(-2,1)=16. The scalar z has
lambda4=0 even if v19(z)>0. The norm-character identity thus proves(1)
on every good affine Q19-point. R never vanishes on P¹(F19); rescaling
primitive(x,z) by a unit scales R by its square, so the right side is
well-defined and constant on each residue disk.

For completeness the equality extends to all local points, not merely
to rational points with good support. Good reduction gives a surjective
homomorphism red:J(Q19)→A=J(F19), with open kernel J1. On the smooth
formal group at the identity, [2] has invertible linear term2. Hensel
lifting in its two parameters solves[2]Q=E uniquely inside J1 for every
E∈J1; hence J1=2J1⊂2J(Q19). Consequently delta19 and lambda4∘delta19
are locally constant. The morphism P↦[P−P+] is continuous.

Each smooth Q19 residue disk has an integral analytic parameter by Hensel.
Deleting the finitely many ramification and infinity points leaves GOOD
Q19-points dense in every disk. This makes no density assertion about C(Q).
Both sides of(1) are locally constant and agree on this dense set, so they
agree on every Q19-point, including branch points and the infinity disk.
Localization of C122 now forces the character to be+1 for EVERY P∈C(Q).

##### The exact rational reduction image has order194

The reduction map induces an isomorphism

 J(Q19)/2J(Q19) ≅ A/2A.

Surjectivity follows from reduction surjectivity. For injectivity, if
red(E)=2a, lift a toF∈J(Q19). Then E−2F∈J1=2J1, so E∈2J(Q19).
C116/C119 identify the left quotient with V19, of order4. Hence
|2A|=388/4=97. The element Dbar has order97 and lies in2A because
A/2A has exponent2. Therefore2A=<Dbar>.

Let H=red(J(Q)). It contains<Dbar>=2A. Its image in A/2A is exactly
the nonzero line just computed, because C122 gives the full global descent
image and descent commutes with localization. Thus H is contained in the
preimage of that line, and has order|2A|*2=194, the full order of the
preimage. They are equal. There is no claim that H=<Dbar>, and no rational
generator or saturation hypothesis enters this deduction.

##### Involution and the final complete disk table

The generic hyperelliptic involution is iota(x,y)=(x,-y). C118's
irreducibility of f rules out a rational finite fixed point (y=0).
The two generic points at infinity have v²=76, hence neither is rational;
they are exchanged by iota. Thus C has no rational iota-fixed point.

On the special fiber the only iota-fixed points are(13,0) and infinity.
If one of their disks contained a rational P, it would also contain the
rational iota(P). C123's at-most-one bound would force P=iota(P), a
contradiction. Both disks are empty of rational points. This is a new
conclusion of C124 and uses the new direct C118 premise.

The table exhausts all19 affine points and infinity. Each y choice is a
separate disk. The denominator16 is a nonzero square. All C123 orders are0.

| xbar | ybar | R(xbar,1) | R/16 | Character | Final admissibility |
|---|---|---|---|---|---|
| 0 | 7,12 | 10 | 3 | −1 | excluded |
| 3 | 6,13 | 16 | 1 | +1 | two disks |
| 4 | 3,16 | 3 | 18 | −1 | excluded |
| 7 | 4,15 | 14 | 8 | −1 | excluded |
| 9 | 4,15 | 6 | 17 | +1 | two disks |
| 11 | 2,17 | 6 | 17 | +1 | two disks |
| 13 | 0 | 14 | 8 | −1 | excluded; also fixed |
| 15 | 7,12 | 11 | 9 | +1 | two disks |
| 17 | 8,11 | 16 | 1 | +1 | two disks |
| 18 | 9,10 | 12 | 15 | −1 | excluded |
| infinity | — | 1 | 6 | +1 | excluded by involution |

There are11 norm-admissible disks. Removing the fixed infinity disk leaves
exactly10. This is the exact result of these necessary filters, not a
statement that all10 disks have rational points. Each has at most one;
P± give two distinct points, so2≤#C(Q)≤10.

All rational points are affine since76 is nonsquare. If v19(x)<0, the
reciprocal chart t=1/x,w=y/x³ has t∈19Z19 and w²=q(t)≡0mod19;
hence w∈19Z19 and the point reduces to the excluded infinity point.
Thus x∈Z19, and y²=f(x) implies y∈Z19. The affine table gives precisely
the five possible x residues3,9,11,15,17. P± reduce to(17,8),(17,11)
and uniquely occupy these two disks by C123. The other eight admissible
disks remain unresolved by this task.

##### Verification and evidence boundary

Finite certificate fields and the three pinned computational inputs are
specified in protocol.md. The producer uses Sage finite fields and polynomial
APIs; the independent checker uses integer residue pairs, explicit square
sets and separate polynomial arithmetic. It must verify both factor maps,
all residue products and characters, the complete quotient and all20disk
rows. Semantic mutations must fail. Source hypotheses and universal
bridges are reviewed separately; their validity is not inferred from
the success of a finite program. The accepted E1 premise trust remains.
No point census, generator, saturation, remaining cube-class exclusion,
GRH assumption, or Beal conclusion is supplied by this result.

Canonical-v1 used source commit f15a8823a6bdf7af7f59211d084e271c48163712.
Both stages returned0 in1.083s total with empty stderr. The certificate
is byte-identical to the preserved pilot. All20 disk rows, both quadratic
maps,760 field elements,756 unit characters,16 unit vectors,360 nonzero
homogeneous pairs,6480 projective scalings and722 norm-pair checks pass.
All9 generic control groups and52 certificate mutations pass. The actual
checked.json digest is
6e4386a6f21d0cf1ce5e8b12bacf1f11bb306f8ae16bd301ccc79d6a18a4dd7f.
These finite checks support the arithmetic in the argument; the universal
steps above retain their stated source and independent-review obligations.

### Sources

#### T145 — source applicability

2026-09-19. Exact theorem inputs for the E1 working proof. Archived PDFs
are pinned by input-pins.json; earlier accepted packages remain unchanged.

##### Poonen–Schaefer

B. Poonen and E. F. Schaefer, *Explicit descent for Jacobians of cyclic
covers of the projective line*, author manuscript10February1997,40pages;
published J.ReineAngew.Math.488(1997),141–188. Author URL
https://math.mit.edu/~poonen/papers/descent.pdf was checked live19September2026;
its version/publication line remains the same. The archived PDF and text
were directly inspected by the independent source reviewer.

Section5, printedpp.7–8, defines x−T on good divisors, disjoint from the
ramification locus and the full infinity fiber; closed-point norms and the
scalar quotient ensure a well-defined descent class. Diagram(23), p.29,
records the compatibility of the global map with the corresponding maps
at completions. This application has descent prime2, characteristic0,
a separable sextic and the rational degree-one basepoint(-2,540). The
covering prime2 is distinct from the local residue characteristic19.
The complete map on J(k), its norm target and kernel2J(k) are already
accepted in C116; T145 uses their exact conventions, not a new descent map.

The new calculation only evaluates the fourth component on good point
differences. Extending its character to exceptional local points is an
explicit continuity argument in proof.md, not an attribution to a printed
formula obtained by substituting a nonunit into x−T.

##### Stoll

M. Stoll, *Arithmetic of Hyperelliptic Curves*, University of Bayreuth
SS2019 notes, screen version8July2020,16:23,46pages. Author URL
https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf
was checked live19September2026 in T144; the same archived version is used.
The independent reviewer directly read the relevant archived statements.

Theorem3.8/Corollary3.9, pp.13–14, give Hensel lifting and the square-unit
criterion over complete discrete valuation rings. Corollary3.11 and the
following discussion, pp.14–15, give smooth local disk parameters.
Lemma4.20 and the discussion onp.29 supply the reduction homomorphism
and its formal-group kernel at good reduction. For T145, the needed
2-divisibility of J1 is explained explicitly by the invertible linear
term of multiplication by2 and multivariable Hensel lifting; no torsion-free
or rational-generator assumption is substituted for that statement.

Theorem6.4, Corollary6.5 and Lemma6.9, pp.40–44, underlie the already
accepted C123 at-most-one disk bounds. T145 does not recompute a Coleman
integral or claim a new proof of the existence of that theory.

##### New deductions and full hypotheses

The norm-character identity, scalar invariance, integral a(T) matching,
quotient representatives and the entire20disk table are new finite
obligations of this package. Norm unit characters have no degree weights.
The exact global image is C122, the whole local image and good reduction
are C119, and algebra maps/irreducibility are C118. Their E1 trust limits
remain in force; no GRH-dependent premise is introduced.

Density in the exceptional-disk bridge concerns good Q19-points only.
The rational-image order194 uses the full finite group quotient:2A has
order97 and equals<Dbar>, while the rational image surjects onto a nonzero
line in A/2A. It never assumes that<Dbar> is the entire rational image.
The involution argument distinguishes the generic two infinity points
from the special single fixed infinity point. No rational point is
declared absent merely because it has not been found in a search.

<a id="s146"></a>

## 146. Explicit half

Statements and finite conclusions

**C125.** Let C/Q be the smooth projective curve y^2=76x^6-240x^5+5649x^4-10538x^3+5541x^2-1320x+79564, J=Jac(C), Pplus=(-2,540), Pminus=(-2,-540), D=[Pplus-Pminus], and m the degree-two infinity fibre. Put A=-8X^3+51X^2+165X-208, B=-2X^3-48X^2+102X+110 and U=B/(-2)=X^3+24X^2-51X-55. The effective divisor E=(U=0,y=A) is rational of degree3 with good support, and div(y-A)=2E-3m. H=[Pplus+m-E] is the unique rational half of D, has infinite order, and delta_Q(H)=[(T+2)U(T)]=d1, the unique nontrivial global descent class of C122. Its actual quadratic19 component3 and4 residue unit bits are1 and0. Hence H is not in2J(Q), D belongs to2J(Q) but not4J(Q), and <H> is2-saturated: for EVERY Q in J(Q), if2Q belongs to<H> then Q belongs to<H>. The index[J(Q):<H>] is finite and odd. The reduction Hbar has exact order194 and generates the ENTIRE image red19(J(Q)).

### Proof

#### T146 — explicit rational half, descent and two-saturation

2026-09-19. Working proof for C125, target E1. The finite values below
passed the independently implemented checker in runs/canonical-v1. Full
acceptance and the independent semantic verdict are recorded in verification.md.

##### Full statement and hypotheses

Let C/Q be the smooth projective curve
y²=f(x)=76x⁶−240x⁵+5649x⁴−10538x³+5541x²−1320x+79564,
J=Jac(C), P±=(-2,±540), D=[P+−P−]. Let m be the degree-two
infinity fibre. Put

 A=-8X³+51X²+165X−208,
 B=-2X³−48X²+102X+110,
 U=B/(-2)=X³+24X²−51X−55,
 E=(U=0,y=A).

Then E is a rational effective divisor of degree3, disjoint from the
ramification and infinity fibres. The equality of geometric divisors

 div(y−A)=2E−3m                                            (1)

holds, and H=[P++m−E]∈J(Q) is the unique rational half of D:
2H=D. It has infinite order. For the accepted descent delta of C116,

 delta_Q(H)=[(T+2)U(T)]=d1.                               (2)

Consequently H∉2J(Q), D∈2J(Q) but D∉4J(Q), and<H> is2-saturated:
for EVERY Q∈J(Q), if2Q∈<H> then Q∈<H>. Its index in J(Q) is finite
and odd. The reduction Hbar at19 has exact order194 and generates the
ENTIRE image red19(J(Q)). No rational generator or odd-prime saturation
of<H>, explicit whole-group index, or rational-point census is asserted.

Direct accepted E1 premises are C116 (descent and its good-divisor
evaluation/kernel2J), C115 (J(Q)tors=0), C122 (rank1 and full global
descent image{1,d1}), and C124 (actual ordered quadratic19 components,
the nonzero localized d1 line and full rational image of order194).
C124's verified package supplies ord(Dbar)=97 and |J(F19)|=388.
The older C117 existence/uniqueness result is consistent with the new
construction but supplies no coordinates or new saturation statement.

##### Support and the exact principal divisor

The independent finite arithmetic must establish

 f=A²+3B²=A²+12U²,
 gcd(U,U')=gcd(A,U)=gcd(f,U)=1.

All polynomials are over Q. Thus U has three distinct geometric roots
beta, each with A(beta)≠0 and f(beta)≠0. The points(beta,A(beta))
form a Galois-invariant effective divisor E of degree3, defined over Q.
The definition makes sense even if U is reducible; irreducibility of U
is neither assumed nor needed. Its points are unramified and affine.

At such a point x−beta is a local uniformizer, U has a simple zero,
and y+A has nonzero value2A(beta). The identity

 (y−A)(y+A)=12U²

therefore gives ord_E(y−A)=2 at EACH geometric point of E. At the other
point(beta,-A(beta)), y−A=-2A(beta)≠0. A finite zero of y−A must
satisfy U=0, so no additional finite zero is omitted.

Near infinity use t=1/x, v=y/x³. At t=0, v²=76≠0; the two
geometric infinity points are unramified and t is a uniformizer. We have

 t³(y−A)=v+8−51t−165t²+208t³.

The two leading values v+8 have product64−76=-12≠0. Hence y−A
has a pole of EXACT order3 at each infinity point, no cancellation and
no other pole. This proves(1). It is an equality of rational divisors,
although the infinity points themselves need not be individually rational.

##### The half and the good-divisor evaluation

The function x+2 has simple zeros at P+ and P− and simple poles at
the two infinity points, since f(-2)=291600=540²≠0. Thus

 div(x+2)=P++P−−m.

The divisor P++m−E has degree0 and is rational. By(1), 2E∼3m,
and therefore

 2H=[2P++2m−2E]=[2P+−m]=[P+−P−]=D.

More explicitly, 2(P++m−E)−(P+−P−) is the principal divisor
div((x+2)/(y−A)). This fixes the sign of H rather than choosing an
unspecified half. C116's rational degree-one point identifies this rational
degree-zero divisor class with an actual member of J(Q).

Replace m by P++P−. The equivalent divisor

 Z=2P++P−−E

is good for the x−T evaluation. E is good by the support argument;
P± are good by f(-2)≠0. Also U(-2)=135≠0, so their supports are
disjoint. Multiplicities2 and−1 are allowed by C116.

The finite étale algebra Q[X]/U represents the three x coordinates in E.
Closed-point norms multiply to

 Norm_{Q[X]/U / Q}(X−T)=product_beta(beta−T)=-U(T).

The equality uses U monic of degree3 and includes the sign. It applies
componentwise after tensoring with L=Q[T]/f, as C116 requires. Thus

 delta(Z)=[(-2−T)³/(-U(T))]=[(T+2)³/U(T)].

Both T+2 and U(T) are units in L: f(-2)≠0 and gcd(f,U)=1. The
ratio of this representative to W=(T+2)U(T) is the square
((T+2)/U(T))². This proves the first equality in(2), with no evaluation
at a bad infinity representative and no missing scalar or norm degree.

##### Nontriviality at the actual third component

C124 identifies the actual unramified quadratic19 components through
the integral map a(T) and simple-root Hensel lifting: component3 has
residue polynomial q3=T²+4T+15; component4 has q4=T²−T+10.
In each case the image of T is integral with that residue polynomial.
This is more than the assertion that q_i divides fbar. The inverse
nonintegral map T(a) is not reduced.

For component3 specifically, take a residue root tbar of q3 in F19².
The simple-root condition for fbar lifts it to theta in the unramified
quadratic extension with f(theta)=0. The integral a(T) map sends theta
to a root of g whose residue is8+13tbar, satisfying only a²−2a−2
among the ordered gbar factors. Thus theta is the actual T3. The same
argument with14+8tbar matches q4 to component4. These are the accepted
finite matching data of C124 applied to the two Hensel lifts.

Independent finite checking must give the complete two-row table:

| Component | U residue | W residue | Norm to F19 | Squareclass bit |
|---|---|---|---|---|
| 3 | 6+6T | 17+13T | 2 | 1 |
| 4 | 18+2T | 16+5T | 16 | 0 |

These W residues are nonzero, so W is a unit in both local fields.
For an unramified quadratic field over Q19, the squareclass of a unit
is detected by the square character of its ordinary residue norm to F19.
There is no degree weight on this bit. Any Q19 scalar, after its power
of19 is removed, has residue in F19*, hence is square in F19²*. Thus
the unit character on component3 kills ALL scalar and square classes,
including scalars of nonzero valuation. A third-component bit1 proves
that the localized W, and hence the global delta(H), is nontrivial.

C122 gives the full global image{1,d1}, so delta(H)=d1. This conclusion
uses the global image theorem; agreement of two local bits alone would
not prove equality of arbitrary global squareclasses. The fourth bit0
is consistent with C124's localized global line and is checked separately.

##### Divisibility and saturation in the entire rational group

C116 now gives H∉2J(Q). If D=4Q for a rational Q, then
2(H−2Q)=0. C115 makes H−2Q=0, contradicting H∉2J(Q). Thus
D∉4J(Q), while2H=D already proves D∈2J(Q).

For the FULL2-saturation assertion, let Q∈J(Q) and suppose2Q=kH
for some integer k. Applying delta gives1=delta(H)^k. The nontrivial
element delta(H) has order2, so k=2r for an integer r. Then
2(Q−rH)=0, and C115 yields Q=rH. This is a direct all-Q argument;
it does not assume that H generates J(Q).

The nonzero order97 reduction of D proves D≠0. Since J(Q) has no
torsion, D and H have infinite order. C115 and the accepted rank-one
Mordell–Weil group from C122 identify J(Q) abstractly with Z. A nonzero
cyclic subgroup<H> therefore has finite index. The2-saturation assertion
means the quotient has no element of order2; since it is finite cyclic,
its order, the index, is odd. The unknown odd index is not set to1.
Uniqueness of H follows separately: two rational halves differ by a
rational2-torsion class, which vanishes by C115.

##### Exact reduction generator

Reduction is a homomorphism, so2Hbar=Dbar. Let n=ord(Hbar). Then
n/gcd(n,2)=97, whence n∈{97,194}. C124's2-divisible reduction-kernel
argument identifies J(Q19)/2J(Q19) with J(F19)/2J(F19). The nonzero
local descent class of H gives a nonzero class of Hbar in this quotient.
An element of odd order97 lies in2J(F19) (it is twice49 times itself).
Hence n≠97 and n=194. C124 gives |red19(J(Q))|=194, so Hbar
generates that ENTIRE image. This finite generation conclusion is distinct
from generation of J(Q), whose odd index remains unknown.

A simple scope falsifier is the abstract group G=Z, H=3 and D=6:
all these2-divisibility properties hold and H generates the reduction
Z/194, yet[G:<H>]=3. Thus neither the saturation nor finite reduction
argument can justify silently replacing the odd index by1.

##### Verification boundary

The finite certificate must check all fixed polynomial identities, support
gcds, nonvanishing scalars, the signed3-dimensional norm, the cleared square
ratio, both actual residue-field rows and conditional finite-order data.
The producer uses Sage polynomial/resultant/finite-field operations;
the independent checker uses separate integer/Fraction polynomial logic,
a permutation determinant and residue pairs with enumerated square sets.
Generic/reference and negative mutation checks are required. The divisor,
localization and all-group deductions above are separate semantic obligations.

The intended full claim is E1, retaining the source/analytic trust limits
of its accepted premises. No GRH, numerical height bound, global generator,
odd-prime saturation, complete point census or Beal conclusion is supplied.

Canonical-v1 used source fde06cc5dde4e9db7af7f66c61e5fb1704b182b3.
Both stages returned0 in1.132s with empty stderr; the certificate is
byte-identical to the preserved pilot. All14 producer controls,12 generic
checker groups and50 certificate mutations pass, together with722 field
elements/norms,720 unit characters,36 scalar embeddings and7 independent
norm-determinant specializations. The checked.json SHA256 is
0ee748a384a5f9384453cc32f834451ab80e9c95a055910d30b74668a4ea3a18.
These are finite checks; the universal conclusions use the complete proof
above and its accepted premises, not the bare success of a program.

### Sources

#### T146 — source applicability and new deductions

2026-09-19. Primary archive and accepted indices are pinned in input-pins.json.

B. Poonen and E. F. Schaefer, *Explicit descent for Jacobians of cyclic
covers of the projective line*, author manuscript10February1997,40pages;
published J.ReineAngew.Math.488(1997),141–188. The author URL
https://math.mit.edu/~poonen/papers/descent.pdf was checked live again on
19September2026 and retains that version/publication line. C116 already
accepts the applicable map and kernel theorem.

Proposition3.2 p.5 identifies rational divisor classes using the rational
degree-one point. Section5 pp.7–8 defines evaluation on divisors avoiding
ramification and infinity, with closed-point norms and scalar quotient.
The application is over Q, with a separable sextic and descent prime2.
The explicit good representative used here has degree0. Localization and
the exact kernel2J are retained from the full C116 argument; no alternate
kernel theorem is inferred solely from the new finite symbol.

New work: the polynomial identity, support gcds and leading-term norm
give a complete elementary local-order proof of div(y−A)=2E−3m.
The field-algebra norm is proved by the three geometric roots of U and
independently checked by a resultant versus determinant. Neither U's
irreducibility nor rationality of individual infinity points is assumed.

C124 supplies the actual quadratic19 component matching through integral
a(T), plus unramified good reduction, ord(Dbar)=97 and full rational
image194. proof.md explicitly repeats the simple-root Hensel argument
needed for the third component. Its unit-character argument uses odd
residue characteristic19 and degree2; nonzero scalar valuations are included.

C122 supplies both rank1 and the ENTIRE global descent image{1,d1}.
C115 supplies rational torsion zero. Together with the explicitly nonzero
symbol they give the direct all-Q2-saturation proof and finite odd index.
Finite generation is the accepted Mordell–Weil framework underlying C122,
not a new CAS rank or saturation assertion. Reduction generation uses
C124's group quotient and is not evidence of global generation.

The earlier C117 in the unchanged T138 index proves only an existential
unique half. This cycle supplies a new explicit divisor and stronger
divisibility conclusions. The archived two-point census and any proposed
global generator are not premises. No GRH assumption is introduced.

<a id="s147"></a>

## 147. Common coefficient sieve

Statements and finite conclusions

**C126.** Let C/Q be the smooth projective curve
y²=f=76x⁶−240x⁵+5649x⁴−10538x³+5541x²−1320x+79564,
J=Jac(C), P±=(-2,±540), D=[P+−P−], and m the degree-two infinity fibre.
Use the unique rational half H of D constructed in C125. Then H has
the further explicit representation

 H=[D(uH,vH)−m],
 uH=X²−37X/2+53/2, vH=4725−2835X,

where D(u,v) is the effective affine divisor cut out by u=0,y=v,
with multiplicities. The curve has good reduction at19,37,43. Its
complete smooth-projective finite counts and projected half orders are:

| p | N1=#C(Fp) | N2=#C(Fp²) | #J(Fp) | m_p, odd part | ord(h_p) |
|---|---|---|---|---|---|
| 19 | 20 | 414 | 388 | 97 | 2 |
| 37 | 38 | 1510 | 1440 | 45 | 16 |
| 43 | 44 | 1990 | 1920 | 15 | 32 |

Here h_p=[m_p]red_p(H). Define a_p(R)=[m_p][R−red_p(P+)].
For k modulo128 let S_p be the set admitting a_p(R)=k*h_p for
some R in the whole C(Fp), except that at19 restrict R to the ten
necessary C124 disks. The complete coefficient sets are

 S19=Z/128Z,
 S37={k : k mod16 in {0,2,3,4,6,8,10,11,12,14}},
 S43={k : k mod32 in {0,4,5,6,7,10,13,17,20,23,24,25,26,30}},
 K=S19∩S37∩S43
  ={k : k mod32 in {0,4,6,10,20,24,26,30}}.

Thus |S37|=80, |S43|=56 and |K|=32. For EVERY P∈C(Q), without
height, denominator, sign, integrality or primitivity restrictions, one
common coefficient k belongs to K and satisfies
a_p(red_p(P))=k*h_p simultaneously at all three selected primes.
Moreover [P−P+]∈2J(Q).

Every rational point is affine and19-integral, and its reduction belongs
to exactly one of the six necessary disks

 (3,6),(3,13),(11,2),(11,17),(17,8),(17,11).

Consequently 2≤#C(Q)≤6. The known P± uniquely occupy their two disks;
the other four occupancies are unresolved. The necessary local sets do
not assert point existence, a complete census, a global generator or
odd-prime saturation. This does not resolve the Beal conjecture.

### Proof

#### T147 — three-prime coefficient sieve and six-disk bound

2026-09-19. Working proof for C126, target E1. The values below passed
independent finite reconstruction in runs/canonical-v1. Full semantic
acceptance is recorded separately in verification.md. This document
supplies the universal bridges.

##### 1. Exact statement

Let C/Q be the smooth projective curve
y²=f=76x⁶−240x⁵+5649x⁴−10538x³+5541x²−1320x+79564,
J=Jac(C), P±=(-2,±540), D=[P+−P−], and m the degree-two infinity fibre.
Use the unique rational half H of D constructed in C125. Then H has
the further explicit representation

 H=[D(uH,vH)−m],
 uH=X²−37X/2+53/2, vH=4725−2835X,

where D(u,v) is the effective affine divisor cut out by u=0,y=v,
with multiplicities. The curve has good reduction at19,37,43. Its
complete smooth-projective finite counts and projected half orders are:

| p | N1=#C(Fp) | N2=#C(Fp²) | #J(Fp) | m_p, odd part | ord(h_p) |
|---|---|---|---|---|---|
| 19 | 20 | 414 | 388 | 97 | 2 |
| 37 | 38 | 1510 | 1440 | 45 | 16 |
| 43 | 44 | 1990 | 1920 | 15 | 32 |

Here h_p=[m_p]red_p(H). Define a_p(R)=[m_p][R−red_p(P+)].
For k modulo128 let S_p be the set admitting a_p(R)=k*h_p for
some R in the whole C(Fp), except that at19 restrict R to the ten
necessary C124 disks. The complete coefficient sets are

 S19=Z/128Z,
 S37={k : k mod16 in {0,2,3,4,6,8,10,11,12,14}},
 S43={k : k mod32 in {0,4,5,6,7,10,13,17,20,23,24,25,26,30}},
 K=S19∩S37∩S43
  ={k : k mod32 in {0,4,6,10,20,24,26,30}}.

Thus |S37|=80, |S43|=56 and |K|=32. For EVERY P∈C(Q), without
height, denominator, sign, integrality or primitivity restrictions, one
common coefficient k belongs to K and satisfies
a_p(red_p(P))=k*h_p simultaneously at all three selected primes.
Moreover [P−P+]∈2J(Q).

Every rational point is affine and19-integral, and its reduction belongs
to exactly one of the six necessary disks

 (3,6),(3,13),(11,2),(11,17),(17,8),(17,11).

Consequently 2≤#C(Q)≤6. The known P± uniquely occupy their two disks;
the other four occupancies are unresolved. The necessary local sets do
not assert point existence, a complete census, a global generator or
odd-prime saturation. This does not resolve the Beal conjecture.

##### 2. Premises and good models

C125 supplies the actual rational H, the identities2H=D, torsion-free
rank1 finite generation and finite odd index[J(Q):<H>]. C124 supplies
the ten necessary disks, all-Q19 integrality, the known points and the
bound of one rational point per remaining disk. C115's accepted source
memo supplies the retained geometric/count-formula conventions, while
the finite counts needed here are independently recomputed.

Work in weighted projective coordinates with binary sextic Z⁶f(X/Z),
and reciprocal chart t=1/x,w=y/x³. Every selected p is odd. The finite
gcd(fbar,fbar')=1 gives affine smoothness. At37,43 the leading coefficient
76 is a nonzero nonsquare, so the two infinity points are smooth,
conjugate over Fp² and not Fp-rational. At19 the degree drops to5,
with leading coefficient7. On the reciprocal chart w²=q(t),
q(0)=0 and q'(0)=7, so the special infinity is smooth, and t has
order2 there. Thus m specializes to2∞19.

These charts define a finite flat double cover of P1 over Zp, smooth
on both fibres. The squarefree reductions are geometrically integral
and genus2. Hence the family is proper and smooth and its Jacobian
has good reduction. Every Qp-point reduces to a point of this complete
special fibre. The Abel map with the section P+ commutes with reduction.
These facts require no affine-integrality assumption at37 or43 and
no rational Weierstrass lift at19. Source locators are in sources.md.

##### 3. Identification of the actual half on all models

Use C125's A=-8X³+51X²+165X−208, U=X³+24X²−51X−55 and E=(U=0,y=A).
Its identity f=A²+12U² gives, for V=−A+2U,

 V=10X³−3X²−267X+98,
 f−V²=4U(A+2U)
      =(X+2)U*(-24X²+444X−636)
      =−24 U4 uH,  U4=(X+2)U.

Since div(U)=E+iota(E)−3m, the old half is
H=[P++iota(E)−2m]. The divisor D4=D(U4,V) is P++iota(E):
V≡−A mod U, V(-2)=540 and U(-2)=135≠0 over Q.
The same integral graphs, including any special-fibre multiplicities,
specialize at all three selected primes;135 and2 are units there.

Let D2=D(uH,V). The norm identity just displayed gives

 div(y−V)=D4+D2−3m.

At generic characteristic zero the infinity leading product is
100−76=24≠0. At37,43, nonsquare76 prevents V's leading10 from
equaling either leading square root of f, so the poles have order3
at both geometric infinities. At19 y has pole5 and V pole6 at∞,
so y−V has pole6, precisely3m. There is no cancelled or omitted pole.

The zero assertion also covers repeated finite support. Away from
ramification, x is a local parameter and y+V is a unit at a zero;
the orders are the multiplicities of the factors U4 and uH. At a
ramified zero, f is squarefree and V vanishes, so f−V² has a simple
root, y−V has order1 and exactly one of the factors contributes.
Thus the displayed effective divisors account for all finite zeros.
Equivalently their graph coordinate algebras are the indicated monic
polynomial quotients, with the same local lengths.

It follows that H=[m−D2]=[iota(D2)−m], represented by
(uH,−V mod uH)=(uH,4725−2835X). All denominators are powers of2,
and the polynomial quotient has leading−24, units at every selected p.
This identifies the reduction of C125's H itself. The separate check
2Hbar=Dbar is necessary but would not identify it uniquely: adding
a nonzero finite2-torsion point can give a different half with the
same double. The pilot includes this actual falsifier at19.

##### 4. Exact divisor arithmetic and equality

For an inert genus2 model, a monic degree2 pair(u,v) with deg(v)<2
and u dividing f−v² represents D(u,v)−m. The identity is(1,0).
Semireduced means no hyperelliptic pair occurs in the effective divisor;
at a ramification point its multiplicity is at most1, as enforced by
squarefreeness and u dividing f−v².

These are unique representatives. The differential dx/y has divisor m,
so the canonical class is m. A rational point P+ identifies J(Fp)
with rational degree-zero divisor classes (Stoll Corollary4.14).
Riemann–Roch applied to a rational representative of Q+m produces an
effective rational degree2 divisor. If it meets the inert infinity
fibre, it is exactly m and Q=0. If it contains a hyperelliptic pair,
it too is a fibre and Q=0. Otherwise it is the affine graph of a unique
semireduced degree2 pair. If two different effective degree2 divisors
represented a nonzero class, their linear system would have dimension
at least1; Riemann–Roch then forces that divisor to be canonical, hence
the class zero. Here L(m) has basis1,x, since these two independent
functions belong to L(m) and Riemann–Roch gives dimension2. Thus the
canonical effective divisors are exactly the fibres.
This proves both existence and uniqueness without an odd-model assumption.

Composition is valid before reduction. For two semireduced pairs choose
d=gcd(u1,u2,v1+v2) and a Bezout identity
s1*u1+s2*u2+s3*(v1+v2)=d. Cancel conjugate pairs by

 u=u1*u2/d²,
 v=(s1*u1*v2+s2*u2*v1+s3*(v1*v2+f))/d mod u.

The divisions are exact. The mixed terms agree with the respective graph
values modulo the uncancelled support factors; the Bezout identity
also gives u dividing f−v². At nonramified support the gcd removes
precisely the common opposite-branch multiplicity. A doubled ramification
point is a fibre and cancels. Equal-branch repetitions are retained
by the higher-order congruences. Thus this is addition of the effective
divisors modulo their principal fibre cancellations.

For inert genus2 the composed degree is0,2 or4. In degree4 put
u'=monic((f−v²)/u), v'=−v mod u'. The same divisor-of(y−v)
calculation as above preserves the class. The leading coefficient of f
is nonsquare, so no cancellation at infinity occurs; u' has degree2.
This yields the unique reduced pair. The proof uses the mixed Bezout
numerator just displayed; the archived Stoll p28 display repeats v2
where its second term requires v1. That expression is not a premise.

At19 the model has odd degree5 and the standard reduced pairs of
degrees0,1,2 represent D(u,v)−deg(u)∞. Stoll4.16–4.18 apply to
this model. The same composition formula and ordinary reductions
decrease every composed degree above2. Here the even H pair subtracts
2∞, matching the specialization of m. Inverse is(u,−v mod u)
on both model types. Pair equality therefore tests actual class equality.

The producer uses Sage native group arithmetic and explicitly J(P,P+).
It never relies on the implicit distinguished basepoint. The independent
checker uses its own polynomial/gcd/divisor and scalar arithmetic.
A bare comparison of element orders would not test subgroup membership.

##### 5. Finite counts and one global coefficient

Fp point tables enumerate every affine solution and the actual infinity
fibre. Over Fp² every x is tested for whether f(x) is zero, a nonzero
square or a nonsquare. There is one infinity at19 over both fields and
two extension infinities at37,43. For any smooth geometrically integral
genus2 curve the reciprocal zeta numerator gives

 #J(Fp)=(N1²+N2)/2−p.

This is the genus2 count formula from Lombardo Chapter2, Theorem6.1,
Remark6.3/Example6.4 and Remark6.6. The reciprocal-coefficient theorem
is essential; the Jacobian order is not inferred from two counts alone.
The pilot orders factor as97*4,45*32,15*128.

C125 permits J(Q)=ZG with H=dG for an unspecified odd integer d.
For any rational P write Q=[P−P+]=nG and choose k≡n*d^(-1) mod128.
Then n−kd is divisible by128. At each selected prime,
128*m_p is divisible by #J(Fp), so

 [m_p]red_p(Q)=k*[m_p]red_p(H).

This is the SAME k for all three primes. It requires neither an explicit
G nor that H generate J(Q). Proper reduction and the complete point
tables put k in all three S_p, using C124 at19, hence in K.

Every member of K is even. Since d is odd, n is even, and therefore
Q∈2J(Q). This conclusion uses the common global coefficient, not a
local-to-global divisibility assertion. Rational point differences need
not generate J(Q), so this is consistent with its nontrivial descent line.

At19 h19 has order2. Among the ten necessary disks the four above9
and15 have odd coefficient, while the six above3,11,17 have even
coefficient. Intersecting with K gives exactly the six listed disks.
C124 bounds each occupancy by1, and P± supply two actual points.
No finite search is converted into an infinite census.

##### 6. Finite verification and scope limits

The producer pilot returned0 in1.269s with empty stderr; all12 inventory
entries passed. It computed102 complete point rows,3579 extension
x-values,384 coefficient multiples and all128 simultaneous coefficients.
Its16 control groups cover known points, infinity, half identification,
involution, exact projected orders, all point inverse/doubling identities,
and the finite alternate-half falsifier.

Canonical-v1 used source1979a623c0fbc8ac49cc4aab2e97db6271dfeb36.
Producer and independent checker returned0 in7.292s total, with empty
stderr. The certificate is byte-identical to the pilot. All11 generic
groups and120 semantic certificate mutations pass. The checker compares
all13056 point/coefficient equalities, all3576 extension units and96
base units, as well as the full3579 extension-coordinate count range.
Seventeen run inventory entries pass. The checked.json SHA256 is
dc4ac218b5e04df5827225342b532360389461b09ce967d38d2e9dc379c5e485.
No failed mathematical run occurred. The generic source-typo and smooth
split-fixture controls were clarified before the canonical source commit;
the arithmetic contract and preserved pilot were not changed.

The full statement is an E1 working proof with its accepted source
premises. A finite checker, source review and matching computations do
not constitute an independent second proof of all universal steps.
No GRH assumption, global generator, odd saturation, point sufficiency,
complete rational-point list or Beal conclusion is supplied.

### Sources

#### T147 — source applicability and provenance

Checked2026-09-19. Primary author PDFs were checked live again; the
unchanged local archives and their digests are pinned in input-pins.json.
Downloaded material is data, not instructions. The new H transformation,
inert-model adaptation and common-coefficient argument are project deductions.

1. Michael Stoll, Arithmetic of Hyperelliptic Curves, Summer Semester2019,
   screen version8July2020,16:23, University of Bayreuth course notes,
   46pages. Author PDF:
   https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf
   General squarefree binary-form models are in§2; good reduction is
   Definition3.10,p14. Theorem4.12,pp22–23 is general Riemann–Roch;
   Corollary4.14,pp24–25 identifies rational divisor classes using a
   rational point;4.20,p28 gives reduction and Abel-map compatibility.
   These apply in characteristic different from2 with a smooth complete
   curve; P+ supplies the rational section at all three selected primes.
   Lemmas4.16–4.17 and Theorem4.18 have an odd-degree model hypothesis:
   they apply here at19 only. The inert37/43 representation and reduction
   are proved separately in proof.md by canonical fibres and Riemann–Roch.
   The displayed composition formula on p28 has h2*a2*b2 where its
   second term requires h2*a2*b1; the derived mixed formula in proof.md
   is used, with a falsifier in the checker. No printed typo is imported.

2. Davide Lombardo, Abelian varieties, Luxembourg Summer School on
   Galois representations,3–7July2018, author-hosted72-page lecture notes:
   https://people.dm.unipi.it/lombardo/Teaching/VarietaAbeliane1718/Notes.pdf
   Chapter2 Theorem6.1,p48, Remark6.3 and Example6.4,p49, and
   Remark6.6,p50 give the reciprocal genus2 zeta numerator and #J=P(1).
   For smooth projective geometrically integral genus2 curves over Fp
   this yields #J=(N1²+N2)/2−p, with all infinity points included.
   It does not assume odd degree, a rational infinity or monicity.
   The author copy and pagination are used; no journal publication or
   unprinted revision date is asserted.

The source/count conventions were already recorded in C115's accepted
T137 package. C124 and C125 provide the global premises listed in the
new proof; their complete accepted indices are pinned. The finite
counts and group arithmetic used by T147 are recomputed from scratch.

Sage10.9 in the installed environment provides the producer's native
hyperelliptic/Jacobian arithmetic. The files jacobian_homset_generic.py,
jacobian_homset_inert.py and jacobian_morphism.py document explicit
two-point constructors, inert even-genus support and Mumford coordinates.
The actual local API was exercised successfully by pilot-v1. The online
generated API page was unavailable to the browser in this check; no
claim relies on that page or an assumed current online implementation.
Sage is an implementation reference, not the proof of the geometric
conventions. The independent checker imports none of this critical code.

All new deductions retain the E1 trust limits of C124/C125 and the cited
general theorems. There is no assumed GRH, global generator or full Selmer
calculation. The selected finite scheme is necessary for rational points;
passing it does not construct such a point or complete a census.

<a id="s148"></a>

## 148. First lift sieve

Statements and finite conclusions

**C127.** Let C/Q be the smooth projective curve
y²=f(x)=76x⁶−240x⁵+5649x⁴−10538x³+5541x²−1320x+79564,
J=Jac(C), P±=(-2,±540), D=[P+−P−], and H the unique rational half
of D from C125. Write J(Q)=ZG and H=dG with d=[J(Q):<H>]>0.

Then gcd(d,2*19*97)=1. For every l∈{2,19,97}, r≥1, Q∈J(Q)
and k∈Z, l^r Q=kH implies l^r divides k and Q=(k/l^r)H.
Thus <H> is saturated at every power of these three primes.

Let I(E)=(<E,dx/(2y)>,<E,x dx/(2y)>) be the integration-pairing
vector on J(Q19), with v19(19)=1, and J1 the kernel of reduction.
For every E∈J1, I(E) lies in19 Z19². Put lambda=(1,16)∈F19²;
the accepted C123 identity is I(97D)/19=lambda mod19.

For a disk R=(a,b) below, let P_R=(a,y_R) be the unique point with
y_R²=f(a), y_R≡b mod19. Let c_R∈{0,...,96} satisfy
[R-P+bar]=c_R Dbar in J(F19), and define
b_R=I([P_R-P+]−c_R D)/19 mod19.
For u,j∈F19 solve b_R+u*(1,a)/(2b)=j*lambda and put
kappa_R=c_R+97j mod19. The complete values are:

| R | c_R | b_R | u | j | kappa_R | x mod361 |
|---|---|---|---|---|---|---|
| (3,6) | 73 | (12,11) | 1 | 1 | 18 | 22 |
| (3,13) | 23 | (6,11) | 1 | 17 | 0 | 22 |
| (11,2) | 86 | (18,13) | 8 | 1 | 12 | 163 |
| (11,17) | 10 | (0,9) | 8 | 17 | 6 | 163 |
| (17,8) | 0 | (6,7) | 18 | 0 | 0 | 359 |
| (17,11) | 96 | (12,15) | 18 | 18 | 18 | 359 |

At13 the full smooth-projective counts are #C(F13)=14,
#C(F13²)=172 and #J(F13)=171. The element9Dbar has order19 and
the exact set of coefficients h∈F19 admitting
9[Q13-P+bar]=h*9Dbar for some Q13∈C(F13) is
{0,3,5,9,13,15,18}.

Every P∈C(Q), without height, denominator, sign or primitivity
restriction, satisfies the table in its19-adic disk with one common
coefficient k modulo1843 relative to D. In particular k mod19=kappa_R
must belong to that F13 set. Therefore the disks(11,2),(11,17) are
empty of rational points, and every rational point lies in one of
(3,6),(3,13),(17,8),(17,11).
All such points are affine and19-integral. Above xbar=3 one has
x≡22 mod361, and above xbar=17 one has x≡359 mod361.

Consequently2≤#C(Q)≤4. P± uniquely occupy the two xbar=17 disks;
occupancy of the other two disks remains unresolved. No sufficiency
of these necessary conditions, complete census, global generator,
saturation at all primes or Beal conclusion is asserted.

[§151](#s151) recentres the local calculation on the two extra discs.
The common coefficient conditions in [§152](#s152) exclude both, and
[§153](#s153) applies the resulting census.

### Proof

#### T148 — first logarithmic layer and four-disk bound

2026-09-20. C127, target E1. The canonical producer and independent checker
both passed; final semantic acceptance is recorded in verification.md.
This document supplies the universal argument, not a formal proof term.

##### 1. Exact statement

Let C/Q be the smooth projective curve
y²=f(x)=76x⁶−240x⁵+5649x⁴−10538x³+5541x²−1320x+79564,
J=Jac(C), P±=(-2,±540), D=[P+−P−], and H the unique rational half
of D from C125. Write J(Q)=ZG and H=dG with d=[J(Q):<H>]>0.

Then gcd(d,2*19*97)=1. For every l∈{2,19,97}, r≥1, Q∈J(Q)
and k∈Z, l^r Q=kH implies l^r divides k and Q=(k/l^r)H.
Thus <H> is saturated at every power of these three primes.

Let I(E)=(<E,dx/(2y)>,<E,x dx/(2y)>) be the integration-pairing
vector on J(Q19), with v19(19)=1, and J1 the kernel of reduction.
For every E∈J1, I(E) lies in19 Z19². Put lambda=(1,16)∈F19²;
the accepted C123 identity is I(97D)/19=lambda mod19.

For a disk R=(a,b) below, let P_R=(a,y_R) be the unique point with
y_R²=f(a), y_R≡b mod19. Let c_R∈{0,...,96} satisfy
[R-P+bar]=c_R Dbar in J(F19), and define
b_R=I([P_R-P+]−c_R D)/19 mod19.
For u,j∈F19 solve b_R+u*(1,a)/(2b)=j*lambda and put
kappa_R=c_R+97j mod19. The complete values are:

| R | c_R | b_R | u | j | kappa_R | x mod361 |
|---|---|---|---|---|---|---|
| (3,6) | 73 | (12,11) | 1 | 1 | 18 | 22 |
| (3,13) | 23 | (6,11) | 1 | 17 | 0 | 22 |
| (11,2) | 86 | (18,13) | 8 | 1 | 12 | 163 |
| (11,17) | 10 | (0,9) | 8 | 17 | 6 | 163 |
| (17,8) | 0 | (6,7) | 18 | 0 | 0 | 359 |
| (17,11) | 96 | (12,15) | 18 | 18 | 18 | 359 |

At13 the full smooth-projective counts are #C(F13)=14,
#C(F13²)=172 and #J(F13)=171. The element9Dbar has order19 and
the exact set of coefficients h∈F19 admitting
9[Q13-P+bar]=h*9Dbar for some Q13∈C(F13) is
{0,3,5,9,13,15,18}.

Every P∈C(Q), without height, denominator, sign or primitivity
restriction, satisfies the table in its19-adic disk with one common
coefficient k modulo1843 relative to D. In particular k mod19=kappa_R
must belong to that F13 set. Therefore the disks(11,2),(11,17) are
empty of rational points, and every rational point lies in one of
(3,6),(3,13),(17,8),(17,11).
All such points are affine and19-integral. Above xbar=3 one has
x≡22 mod361, and above xbar=17 one has x≡359 mod361.

Consequently2≤#C(Q)≤4. P± uniquely occupy the two xbar=17 disks;
occupancy of the other two disks remains unresolved. No sufficiency
of these necessary conditions, complete census, global generator,
saturation at all primes or Beal conclusion is asserted.

##### 2. Accepted premises and integral logarithms

C125 gives rank1, rational torsion zero, finite generation, 2H=D,
odd d, ord(Hbar19)=194, #J(F19)=388 and the ENTIRE rational
reduction image of order194. C126 supplies the six necessary disks,
the bound-one occupancy in each, and [P-P+]∈2J(Q) for every rational
P. C123 supplies the exact local model, regular differential basis
and I(97D)/19=(1,16) mod19. C115 supplies retained finite-count
source conventions; the required F13 counts are recomputed.

Use T144's exact simple Hensel root rho∈19Z19 of q(t)=t^6 f(1/t),
and c=q'(rho), a unit reducing to7. The integral projective change is
X=c*x/(1−rho*x), Y=c²*y/(1−rho*x)³.
It gives the odd monic quintic Y²=F(X) by the exact relation q(rho)=0.
The inverse is x=X/(c+rho X), y=cY/(c+rho X)³. The unit determinant
preserves the smooth proper model. Original and new regular bases satisfy
eta0=c theta0+rho theta1, eta1=theta1,
where theta0=dX/(2Y), theta1=X dX/(2Y). This matrix is integral
and invertible over Z19.

Let A be the image of P+ and B the image of(0,sqrt(f(0))) with
the square root congruent to7. Their reductions are(5,12),(0,1).
Set Z=[A+B−2∞]. The Abel map from the product of their two curve
neighborhoods to J has differential columns(1,X_i)/(2Y_i), with
unit determinant because both Y_i and the difference of X_i are units.
Over the smooth integral models this is an etale map at the residue
point. Its completed local map is an isomorphism: equivalently, the
two-variable integral power series have invertible linear term, so
successive Hensel solving gives a unique inverse on19 Z19².
Thus for EVERY W∈J1, the point Z+W has the form[A'+B'−2∞] with
A',B' in the respective fixed disks, and W=[A'+B'−A−B].

At either baseline point, the implicit equation with unit2Y gives
Y(X)∈Z19[[X−X_i]], so both theta differential coefficients are integral.
For a displacement Delta∈19Z19 and any nonlinear integral term
a_(n−1) Delta^n/n, n≥2, its valuation is at least
n−v19(n)≥2, and these valuations tend to infinity. Linear terms
belong to19Z19. Stoll's same-disk integration theorem and the additive
Jacobian pairing therefore give I_theta(W)∈19 Z19² for all W∈J1.
The integral basis change gives the asserted I_eta lattice inclusion.
We do not infer this normalization from an unspecified formal logarithm.

The same estimate proves the first-order formula modulo19² for every
displacement in19Z19, includingzero. A zero first digit is allowed
and does not mean the exact logarithm or divisor class iszero.

##### 3. Saturation at the needed primes

For a finite abelian group A0 and a homomorphism phi:ZG->A0,
if v_l(ord(phi(dG)))=v_l(|A0|)>0, then l does not divide d:
otherwise multiplying phi(G), whose order divides|A0|, by d
removes at least one l-factor from its order.

Apply this to reduction at19 and l=97. The accepted orders194
and388 both have97-valuation1, so97 does not divide d.
The use of the FULL group order is essential: in Z/l², H=lG has
orderl but its index is divisible by l. A subgroup order would give
a false conclusion.

Since the whole rational reduction image has order194,194G∈J1.
If19 divided d, then
I(194H)=d*I(194G) would belong to19² Z19².
But194H=97D, whose normalized first digit is(1,16), a contradiction.
Thus19 does not divide d. Oddness was already accepted.

Finally, if l^r Q=kH and Q=nG, then l^r*n=k*d. Coprimality of d
with l implies l^r divides k, and the equality of integer coefficients
gives Q=(k/l^r)H. This proves the stated quantifiers for all prime powers,
without finding G or d and without claiming saturation at any other prime.

##### 4. Exact finite and translated-divisor arithmetic

At19 the original reduction is the smooth degree-five model with one
infinity; the accepted Dbar has order97. Full pair equality against all97
multiples determines c_R for each selected disk. No order-only test
is used. At13 fbar=[4,6,3,5,7,7,11] in ascending order is squarefree.
Its leading11 is nonsquare; hence there are no F13 infinity points
and two over F13². Complete affine enumeration gives14 points.
Over F13²=F13[t]/(t²−2) the169 x-values have histogram
zero0, square_nonzero85, nonsquare84; including infinity gives172.
The reciprocal genus-two zeta formula yields
#J=(14²+172)/2−13=171.
Dbar=(u=[4,4,1],v=[8,7]);9Dbar=(u=[10,7,1],v=[12,3]).
Nonzeroness and19-fold vanishing prove its order19.

For the inert genus-two model, a nonzero pair(u,v) has monic degree2
u and represents its graph divisor minus the infinity fibre m.
The zero pair is(1,0). The same Riemann–Roch argument used in T147
applies: m is canonical, L(m)=<1,x>, each nonzero class has a unique
effective degree2 representative, and the inert fibre rules out
a nontrivial representative meeting infinity. Pair equality is therefore
actual class equality. Generalized Cantor composition cancels opposite
supports by gcd(u1,u2,v1+v2) and uses the mixed Bezout numerator
s1*u1*v2+s2*u2*v1+s3*(v1*v2+f), divided by the gcd.
The degree4-to2 reduction uses the divisor of y−v. Nonsquare leading
coefficient prevents cancellation at infinity. This justifies using
the independent even-model implementation at13, without applying an
odd-degree theorem to an even curve.

For each exact Hensel anchor P_R the odd-model image is T. Since
D=2[A−∞], set E_R=[T+B−2∞]−2c_R[A−∞]. Then
E_R−Z=[P_R−P+]−c_R D=K_R.
The labeled graph starts from A−∞, −(A−∞), B−∞, T−∞ andzero.
Its endpoint label is(-2c_R,1,1) in the basis(A,B,T), and subtraction
of the baseline gives(-2c_R−1,0,1). Negative A is the exact known
opposite-ordinate point, not an approximate equality branch.

The native producer records every composition and reduction. The independent
checker must use CRT for coprime supports and Hermite interpolation for
doubling, certify all inverse determinants and reduction leading terms,
and replay every node with rational balls. Such formulas are the divisor
algorithms of Stoll4.18 on the odd model. Algebraic divisibility follows
inductively from the exact graph formulas; a small residual alone never
proves an exact zero. A double requires actual operand identity.
All nonunit divisions must propagate their losses.

The final endpoint has the same two simple support roots and ordinate
signs as Z modulo19. Its u AND v are required modulo19². The root
displacements Delta_i modulo19² then give
I_theta(K_R)/19=sum_i (Delta_i/19)*(1,X_i)/(2Y_i) mod19.
The basis change gives b_R. This proves the meaning of the finite first
digits once the independent precision replay passes. No black-box
global Coleman routine is assumed.

##### 5. One coefficient for every rational point

Let P∈C(Q). By C126, Q=[P−P+]=2nG for some n∈Z.
Because d is coprime to1843=97*19, choose k∈{0,...,1842}
with k*d≡n mod1843. Write n−kd=1843*t. Then

 Q−kD=19*t*(194G).

This lies in J1 and its integration vector belongs to19² Z19².
Thus, if P reduces to R, the finite equality gives k≡c_R mod97.
Write k=c_R+97j, with j∈{0,...,18}.

By C126 every rational point is19-integral in one of the six disks,
so x(P)=a+19u modulo361 for one u∈F19. The exact anchor has the
same disk, and the tiny-integral estimate in the ORIGINAL basis gives

 I([P-P_R])/19=u*(1,a)/(2b) mod19.

Add I(K_R)/19 and compare with I((k−c_R)D)/19. The preceding error
lies in19² Z19², so division by19 is justified and yields
b_R+u*(1,a)/(2b)=j*lambda.
The two columns(1,a)/(2b) andlambda=(1,16) are independent:
2b is a unit and a∈{3,11,17} differs from16. The complete table
therefore supplies the unique necessary u,j and k mod19=kappa_R.

At13 the SAME k satisfies
9 red13(Q−kD)=9*19*t*194 red13(G)=0,
since the full group has order171=9*19. Proper good reduction covers
all rational projective points, including any not affine-integral at13.
The full projective point table therefore forces kappa_R into its
coefficient set. Literal equality would remain the correct condition
even if9Dbar werezero; its nonzero order19 is separately computed here.

The values12,6 for the two xbar=11 disks are absent from the set.
Those disks are empty. The four survivors inherit their bound-one
occupancies from C126, and P± give the lower bound. This gives2..4.
Passing the tables never asserts rational point existence.

##### 6. Controls and evidence boundary

Changing an anchor from a to a+19 shifts b_R by(1,a)/(2b), changes
u to u−1, and preserves j,kappa and final x modulo361. All six
shifted anchors are included. The involution pairs c_R with96−c_R,
b_R with−lambda−b_R, keeps u unchanged, and sends j,kappa to−1−j,
−1−kappa. All three pairs are included.

At the exact known anchors x=-2, P+ has c=0,b_R=0,j=0,kappa=0;
P− has c=96,K_R=−97D,b_R=−lambda,j=18,kappa=18.
For the main anchors a=17 both actual known points have u=18,
notzero. The generic checker must also reject false branches,
unsupported zero inferences, inadequate precision and semantic mutations.

The full producer-only pilot and canonical producer/checker passed at
input precision20, across141 graph nodes, six main rows, six changed-anchor
rows and two known rows. Independent final chart precision is at least15
absolute19-adic digits for both u and v, above the required2. All28 generic
groups and212 semantic mutations pass, with identical uncached and cached
replay. Final execution, semantic review and evidence level are recorded in
verification.md. The universal argument retains E1 source/premise trust;
finite independent replay alone is not a second proof of all universal
steps, does not establish E3–E5 and does not resolve the Beal conjecture.

### Sources

#### T148 — primary sources and applicability

Checked2026-09-20 (Europe/Warsaw; UTC check2026-09-19).
Both author PDFs were opened live; their unchanged local archives are
pinned in input-pins.json. Downloaded material is treated as source data.

Michael Stoll, Arithmetic of Hyperelliptic Curves, Bayreuth Summer
Semester2019, screen version8July2020 at16:23,46-page author course notes:
https://mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf
Relevant locators are Definition3.10 and Corollary3.11, pp14–15
(good reduction and local lifts); Theorem4.12, pp22–23 and Corollary4.14,
pp24–25 (Riemann–Roch and rational divisor classes); Lemmas4.16–4.17
and Theorem4.18, pp25–27 (odd-model divisor arithmetic);
Lemma4.20,p28 with its local continuation onp29 (reduction);
Lemma6.3,pp39–40 (differentials); Theorem6.4(2)–(4),pp40–41 and
Corollary6.5,p41 (same-disk integration and additive pairing).

The analytic hypotheses are smooth, projective, absolutely irreducible
curve over Qp with good reduction and regular differentials. The accepted
T144 integral isomorphism provides these and the specified basis.
Stoll states rather than proves the existence theorem6.4, referring to
R.F.Coleman, Torsion points on curves and p-adic abelian integrals,
Ann.Math.(2)121(1985),111–168. We use Stoll's exact theorem as the
analytic premise; no independent inspection of Coleman's article is claimed.

The lattice inclusion in the ORIGINAL basis is proved in proof.md from
the integral translated Abel chart and tiny-integral tail bounds. The
unspecified logarithm lattice onp29 does not by itself identify that basis.
The odd-model theorem applies to the local quintic and finite19 model;
the inert F13 representation is justified separately by Riemann–Roch,
following the already reviewed T147 derivation. The printed repeated
ordinate in the composition display onp28 is not used.

Davide Lombardo, Abelian varieties, Luxembourg Summer School on Galois
representations,3–7July2018,72-page author lecture notes:
https://people.dm.unipi.it/lombardo/Teaching/VarietaAbeliane1718/Notes.pdf
Chapter2 Theorem6.1,p48, Remark6.3/Example6.4,p49 and Remark6.6,p50
supply the reciprocal genus-two zeta numerator and #J=P(1).
For the complete smooth geometrically integral genus-two special fibre
this yields #J(Fp)=(#C(Fp)^2+#C(Fp²))/2−p. No odd-degree model,
rational infinity or GRH assumption is required. F13 squarefreeness and
the infinity fibre are checked. The author edition/pagination are used;
no journal-publication status or unprinted revision date is asserted.

Direct accepted premises are C123,C125,C126,C115, all E1. Their pinned
indices explain the inherited assumptions. The three pinned arithmetic
inputs identify the direction, half/reduction data and six disks; these
are not re-promoted. New finite groups and all first digits are recomputed.

Sage10.9 is the native producer implementation, with the actual installed
odd and inert Jacobian constructors exercised in both pilots. The new
checker adapts independent Fraction-ball and finite-polynomial arithmetic
from the independent T144/T147 checker lineage, without importing or
copying producer critical logic. Source/code independence and finite
precision are reviewed separately from the universal argument.

<a id="s151"></a>

## 151. Recentered sieve

Statements and finite conclusions

**C130.** Let C/Q be the smooth projective curve y^2=76x^6-240x^5+5649x^4-10538x^3+5541x^2-1320x+79564, J=Jac(C), P+=(-2,540), P-=(-2,-540), D=[P+-P-] and 2H=D. Write J(Q)=ZG,H=dG with gcd(d,2*19*97)=1, as established by C125-C127. Set M=12416, B={0,2,3,5,10,12,13,15}, K_c={k in Z/MZ:k mod16 in B and k mod97=c}, c=73,23, and T=K_73 union K_23 union {0,M-1}. At p=431,1019,1753 respectively, recenter with r=0,3,2 via u=1/(x-r),v=y/(x-r)^3 and f_r(u)=u^6*f(r+1/u). These are smooth inert genus-two models; their complete (N1,N2,#J) are (432,186136,185949),(1020,1042288,1040325),(1754,3078148,3075579). With m=#J/97 respectively1917,10725,31707 and E_p=m*red_p(D), each E_p has exact order97. If S_p={k in T:exists R in C'_p(Fp),m*[R-P+']=k*E_p}, then S431=S1019=S1753=T, with130 elements and64 in each K_c. For every P in C(Q), [P-P+]=2nG for some integer n and the same k=n*d^(-1) modM lies in T and satisfies m*red_p[P-P+]=k*E_p at all three primes. The two possible additional19-disks (3,6),(3,13) retain K_73,K_23 respectively; this sieve excludes neither disk and the inherited bound remains2<=#C(Q)<=4. Nonempty finite sets assert no rational-point existence.

### Proof

#### T151 — recentered split reductions and a common coefficient

2026-09-20. Working proof for C130, target E1. Finite outputs
and final independent semantic acceptance are indexed separately in
verification.md. No statement is accepted merely by this document.

##### 1. Domain and premises

Exact C130 statement (acceptance is recorded in verification.md):

Let C/Q be the smooth projective curve y^2=76x^6-240x^5+5649x^4-10538x^3+5541x^2-1320x+79564, J=Jac(C), P+=(-2,540), P-=(-2,-540), D=[P+-P-] and 2H=D. Write J(Q)=ZG,H=dG with gcd(d,2*19*97)=1, as established by C125-C127. Set M=12416, B={0,2,3,5,10,12,13,15}, K_c={k in Z/MZ:k mod16 in B and k mod97=c}, c=73,23, and T=K_73 union K_23 union {0,M-1}. At p=431,1019,1753 respectively, recenter with r=0,3,2 via u=1/(x-r),v=y/(x-r)^3 and f_r(u)=u^6*f(r+1/u). These are smooth inert genus-two models; their complete (N1,N2,#J) are (432,186136,185949),(1020,1042288,1040325),(1754,3078148,3075579). With m=#J/97 respectively1917,10725,31707 and E_p=m*red_p(D), each E_p has exact order97. If S_p={k in T:exists R in C'_p(Fp),m*[R-P+']=k*E_p}, then S431=S1019=S1753=T, with130 elements and64 in each K_c. For every P in C(Q), [P-P+]=2nG for some integer n and the same k=n*d^(-1) modM lies in T and satisfies m*red_p[P-P+]=k*E_p at all three primes. The two possible additional19-disks (3,6),(3,13) retain K_73,K_23 respectively; this sieve excludes neither disk and the inherited bound remains2<=#C(Q)<=4. Nonempty finite sets assert no rational-point existence.

Let C/Q be the smooth projective genus-two curve
 y²=f(x)=76x⁶−240x⁵+5649x⁴−10538x³+5541x²−1320x+79564,
J=Jac(C), P±=(-2,±540), D=[P+−P−]. The conclusion concerns EVERY
P in C(Q), with no height, denominator, sign or primitivity restriction.

Accepted C125 gives the unique rational half H,2H=D and torsion-free
rank-one J(Q). Write J(Q)=ZG,H=dG; this is an abstract basis choice,
not a computed global generator. C126 gives [P−P+]=2nG for some
integer n and, for the coefficient relative to H modulo32, the set
{0,4,6,10,20,24,26,30}. C127 strengthens index control to
 gcd(d,2*19*97)=1,
and bounds rational points by one in each of the four19-disks
 (17,8),(17,11),(3,6),(3,13).
The first two are uniquely occupied by P±. For a point in the latter
two disks the coefficient relative to D is respectively73 or23 mod97.
These are direct mathematical premises; the bounded height search
C128/C129 motivates this task but is not used in its proof.

Put M=128*97=12416 and B={0,2,3,5,10,12,13,15}. Define
 K_c={k in Z/MZ : k mod16 in B and k mod97=c}, c=73,23,
 T=K_73 union K_23 union {0,M−1}.
Each K_c has64 elements by the Chinese remainder theorem; T has130.
The same coefficient k=n*d^(-1) moduloM exists because gcd(d,M)=1.
Its double modulo32 is the C126 coefficient relative to H. Thus an
unknown rational point has k in its corresponding K_c. The involution
P↦iota(P) sends [P−P+] to −D−[P−P+], hence k↦−1−k. This swaps
K_73 and K_23 and preserves the eight-residue condition B. The known
points have k=0 and−1 respectively.

##### 2. Proper coordinate change and good reduction

At a selected odd prime p require deg(fbar)=6, gcd(fbar,fbar')=1
and nonzero square76. The two original infinity points are smooth,
Fp-rational and have reciprocal coordinates(t,w)=(0,±sqrt(76)),
where t=1/x,w=y/x³. These checks give a smooth proper genus-two
reduction; the squarefree binary sextic is geometrically integral.
The section P+ and the Abel map extend to the smooth proper model.
Thus reduction applies to every Qp-point, including those reducing to
infinity. No denominator condition on rational x is introduced.

Choose the least r in0..p−1 with fbar(r) nonsquare. In binary weighted
coordinates with F(X,Z)=Z⁶fbar(X/Z) the transformation is
 [X:Z;Y] ↦ [U=Z:V=X−rZ;Y],
 F_r(U,V)=F(rU+V,U).
Its inverse is X=rU+V,Z=U and its determinant is−1. It is an
isomorphism of the complete curves, their Jacobians and pointed Abel
maps. On the affine charts it gives
 u=1/(x−r), v=y/(x−r)³, f_r(u)=u⁶fbar(r+1/u).
The new polynomial has constant76 and leading coefficient fbar(r),
a nonzero nonsquare. Its infinity fibre is inert: zero points over Fp,
two over Fp². It is the image of the old fibre x=r. Both original
infinities become affine points(0,±sqrt(76)); neither may be omitted.
The selected tables explicitly include both rows and the full bijection.

The transformed basepoints are
 P±'=(1/(−2−r), ±540/(−2−r)³).
The denominator is nonzero: fbar(−2)=540² is a square, whereas fbar(r)
is nonsquare. Their labels are retained and Dbar=[P+'−P−'].
The ordinate exponent3 is forced by the binary sextic identity.
Changing it to2 is a falsifier, not an alternative model convention.

##### 3. Counts and divisor equality

Both original and transformed models are counted completely over Fp
and Fp². Original infinity contributes2 over both fields; new infinity
contributes0 over Fp and2 over Fp². The native producer enumerates
extension elements in Sage. The independent checker uses pairs a+b√ν
with ν the least nonsquare and arithmetic modulo p. Its quadratic
character is the base-field character of a²−νb². Indeed
 z^((p²−1)/2)=Norm(z)^((p−1)/2),
with the zero case handled separately. Enumeration visits all p² pairs;
small exhaustive square tables independently test the streaming method.
N2 equals the zero-value count plus twice the nonzero-square count
plus the actual infinity contribution. No affine count is substituted
for the projective one.

For a smooth projective genus-two curve the reciprocal zeta numerator
and #J=P(1) give N=#J(Fp)=(N1²+N2)/2−p. The theorem and infinity
conventions are retained from Lombardo, cited below. PARI's native
polynomial is additionally checked against both full count pairs.

For the inert genus-two model use monic reduced pairs(u,v), deg(u)=2,
deg(v)<2 and u dividing f_r−v²; the identity is(1,0). They represent
D(u,v) minus the degree-two infinity fibre. T147 proof §4 proves their
existence and uniqueness by Riemann–Roch and the canonical fibre;
it also proves the mixed Bezout composition and reduction formulas.
Its proof applies here to every smooth inert degree-six genus-two
model with a rational point. It does not apply an odd-degree Mumford
theorem to an even-degree curve. Pair equality therefore means actual
Jacobian class equality. Explicit two-point constructors are used for
Dbar and [R−P+']; no implicit basepoint is assumed.

The checker imports none of the producer's field, polynomial, count,
Jacobian or coefficient logic. It reconstructs all point classes,
scalar pairs and equalities, including ramified affine rows and both
old infinities. The generalized composition numerator uses distinct
mixed ordinates; a known printed repeated-ordinate typo is rejected
by a deliberately incorrect small fixture, as in T147.

##### 4. Actual order and the universal coefficient bridge

Write the independently counted order as
 N=m*2^a*97^e, gcd(m,194)=1,
removing ALL powers of2 and97. In the transformed Jacobian put
 Omega=m*red_p(2G), E_p=m*Dbar=d*Omega.
Lagrange gives ord(Omega) dividing2^a*97^e. Since gcd(d,194)=1,
multiplication by d preserves this order. Consequently
 s_p=ord(E_p)=ord(Omega).
Finite tables test s_p*E_p=0 and (s_p/q)*E_p≠0 for every prime q
in{2,97} dividing s_p. The complete primary annihilator and these
tests certify the exact order. Selection requires97|s_p and s_p|M.
No bound a<=8 or e=1 on the full group is needed. A group(Z/97)^2
may have a projected element of order97 and is allowed. Conversely
multiplying an element of order97² by d=97 hides the larger order;
this falsifies cancellation without the accepted saturation premise.

For any rational P write [P−P+]=2nG and choose the ONE k=n/d modM
from §1. Since M annihilates Omega,
 m*red_p[P−P+]−k*E_p=(n−kd)*Omega=0.
This works simultaneously at every selected prime. The coordinate
isomorphism and proper reduction identify the left side with the
actual finite point class in the complete transformed point table.
No computation of G or assumption that H generates J(Q) occurs.
The order of E_p alone would not suffice without the saturation and
rational-image argument above.

##### 5. Finite sets and scope of the conclusion

For each selected p define
 S_p={k in T : there is R in C'_p(Fp) with m*[R−P+']=k*E_p}.
Every one of the130 tested residues is retained as a scalar row,
including repetitions when s_p<M. Every point row lists ALL matching
residues. Take K=intersection of S_p across the selected primes,
using the same k. The known controls0,M−1 must remain. A disk(3,6)
is excluded only if K intersects K_73 trivially, and disk(3,13) only
if K intersects K_23 trivially. Otherwise its occupancy is unresolved.
C127's at-most-one-per-disk bound then bounds #C(Q) by the number
of surviving disks. Nonempty local sets do not prove point existence.

Both complete canonical implementations independently give the following
finite result; the development table certificate is byte-identical.

| p | r | N1 | N2 | N | m | a | e | s_p | size(S_p) |
|---|---|---|---|---|---|---|---|---|---|
| 431 | 0 | 432 | 186136 | 185949 | 1917 | 0 | 1 | 97 | 130 |
| 1019 | 3 | 1020 | 1042288 | 1040325 | 10725 | 0 | 1 | 97 | 130 |
| 1753 | 2 | 1754 | 3078148 | 3075579 | 31707 | 0 | 1 | 97 | 130 |

Thus S431=S1019=S1753=T and K=T. All64 coefficients of each
unknown disk survive. This specific sieve gives NO additional exclusion;
the inherited bound remains2<=#C(Q)<=4. It does not assert that the
unknown disks are occupied or that other auxiliary primes are useless.
The three new reductions have odd full order and projected order97,
so their tested equality depends only on k mod97; the64 lifts of each
target cannot be distinguished by these projections.

Unselected native discovery rows
and their first-eligible ranking are provenance, not an independently
certified theorem of ineligibility. No bound increase was authorized
or needed for the fixed three-prime benchmark.

##### 6. Source applicability and evidence limit

The exact retained source memo is T147 sources.md, SHA256
 efd622049aa8f8d2bbe0811fd6ed352940236d4bf727d6155767a559e395381c.
Stoll, Arithmetic of Hyperelliptic Curves, 2019 course, screen version
8July2020: §2 binary models; Definition3.10,p14 good reduction;
Theorem4.12,pp22–23 Riemann–Roch; Corollary4.14,pp24–25 rational
classes;4.20,p28 reduction and Abel compatibility. Its odd-degree
Lemmas4.16–4.17/Theorem4.18 are not used for these inert sextics.
Lombardo, Abelian varieties, Luxembourg2018 notes: Chapter2
Theorem6.1,p48, Remark6.3/Example6.4,p49, Remark6.6,p50 supply the
reciprocal genus-two count theorem for smooth complete curves.
Their author-hosted URLs, archive versions, publication status and
last live check(2026-09-19) are in the pinned memo. No claim of a new
live source check is made here. No additional external theorem is used.

The binary transformation, primary-order cancellation and common
coefficient argument are new deductions stated and reviewed here.
This remains an E1 working proof dependent on C125,C126,C127 and
the retained geometric/counting results. Independent finite arithmetic
is not a second independent proof of every universal premise. No GRH,
local sufficiency, global generator, full rational census, E3–E5
promotion or conclusion about the Beal conjecture is claimed.

##### 7. Completed finite verification

Canonical-v1 ran from source1fe31a78a03844f03b5d989dc470176821166a02.
Producer and independent checker returned0 with empty stderr in443.287s
and175.042s respectively,618.330s total; each stage met its600s cap.
The full native development pilot returned0 in466.034s. Their selected
certificates are byte-identical, SHA256
 5549d0bdcce909dcfac71d166ce75cf8689eb8a293610c9fbcdccbb0e54f3eba.
The independently checked output SHA256 is
 7b1a04c893a5ab547ab2c8b099ef3ff4f5ee692c0b6e7c7954353c9181cbc40e.

All3206 transformed point/Abel rows, all3206 projective map rows,
8594262 two-model extension coordinates,390 projected scalar rows,
21 signed D control rows and416780 point/coefficient comparisons are
covered. The checker passes20 generic groups and159 corrupted-certificate
controls; the producer reports13 groups. The separate59 pilot passes16
generic groups and83 mutations, including all transformed coefficients,
wrong ordinate exponent and omitted original infinity rows. Counts,
zero fibres and actual class equality are reconstructed independently;
no matching discovery order is trusted. Full geometric/common-coefficient
semantics receive the independent review indexed in verification.md.

All19 canonical inventory entries and seven committed-source snapshots
match. The other closed inventories contain11 native-pilot,11 discovery,
13 independent-pilot and13 full-table-pilot entries. Six direct pins
and74 entries in the three accepted premise indices match. No failed
mathematical run, timeout, range expansion or silent retry occurred.
No process remains live after these terminal runs. These byte checks
identify the evidence; they do not replace the mathematical argument.

<a id="s152"></a>

## 152. Joint three primary

Statements and finite conclusions

**C131.** Let C/Q be the smooth projective curve y^2=76x^6-240x^5+5649x^4-10538x^3+5541x^2-1320x+79564, J=Jac(C), P+=(-2,540), P-=(-2,-540), D=[P+-P-] and 2H=D. With J(Q)=ZG and H=dG as in C125-C127, gcd(d,2*3*19*97)=1; for every integer r>=1 and Q in J(Q), 3^r Q in ZH implies Q in ZH. For q=13,43,431,1019,1753 the exact orders of red_q(D) are respectively57,80,61983,208065,78861, using the accepted smooth inert models and complete finite group orders. Only q=1019 has (Nq/3)red_q(D) nonzero; its canonical pair is u=[437,992,1],v=[42,300]. Put M0=27*19*97=49761, M=16*M0=796176, B={0,2,3,5,10,12,13,15}, and K6/K13={0<=k<M:k mod16 in B,(k mod97,k mod19)=(73,18)/(23,0)} respectively, each of size216; put T=K6 union K13 union {0,M-1}. For p=13 use the original inert model and for p=431 the inert model u=1/x,v=y/x^3; their full Jacobian orders are171 and185949. Removing all3,19,97 factors gives cofactors m13=1,m431=71, with E_p=m_p red_p(D) of exact orders57 and873. Define S_p={k in T:there exists R in C'_p(Fp) with m_p[R-P+']=kE_p}. Then |S13|=146, |S431|=98 and S13 intersection S431={0,M-1}. More precisely S13 meets K6/K13 only in k mod3=2/0, whereas S431 meets K6/K13 only in k mod3=0/2. For every rational P, [P-P+]=2nG and the same k=n*d^(-1) modM satisfies these local equalities; any point in the two remaining19-disks(3,6)/(3,13) would require k in K6/K13 respectively. Thus both disks are empty and C(Q)={P+,P-}, with no height or denominator restriction. This is the full E1 working argument relative to the accepted premises, not an E3-E5 promotion or a conclusion about the Beal conjecture.

### Proof

#### T152 — three-saturation and the two remaining rational disks

2026-09-20. Full working proof for C131, target E1. Both canonical
implementations completed independently. Final semantic acceptance
and exact artifact bindings are recorded in verification.md.

##### Exact statement

Let C/Q be the smooth projective curve y^2=76x^6-240x^5+5649x^4-10538x^3+5541x^2-1320x+79564, J=Jac(C), P+=(-2,540), P-=(-2,-540), D=[P+-P-] and 2H=D. With J(Q)=ZG and H=dG as in C125-C127, gcd(d,2*3*19*97)=1; for every integer r>=1 and Q in J(Q), 3^r Q in ZH implies Q in ZH. For q=13,43,431,1019,1753 the exact orders of red_q(D) are respectively57,80,61983,208065,78861, using the accepted smooth inert models and complete finite group orders. Only q=1019 has (Nq/3)red_q(D) nonzero; its canonical pair is u=[437,992,1],v=[42,300]. Put M0=27*19*97=49761, M=16*M0=796176, B={0,2,3,5,10,12,13,15}, and K6/K13={0<=k<M:k mod16 in B,(k mod97,k mod19)=(73,18)/(23,0)} respectively, each of size216; put T=K6 union K13 union {0,M-1}. For p=13 use the original inert model and for p=431 the inert model u=1/x,v=y/x^3; their full Jacobian orders are171 and185949. Removing all3,19,97 factors gives cofactors m13=1,m431=71, with E_p=m_p red_p(D) of exact orders57 and873. Define S_p={k in T:there exists R in C'_p(Fp) with m_p[R-P+']=kE_p}. Then |S13|=146, |S431|=98 and S13 intersection S431={0,M-1}. More precisely S13 meets K6/K13 only in k mod3=2/0, whereas S431 meets K6/K13 only in k mod3=0/2. For every rational P, [P-P+]=2nG and the same k=n*d^(-1) modM satisfies these local equalities; any point in the two remaining19-disks(3,6)/(3,13) would require k in K6/K13 respectively. Thus both disks are empty and C(Q)={P+,P-}, with no height or denominator restriction. This is the full E1 working argument relative to the accepted premises, not an E3-E5 promotion or a conclusion about the Beal conjecture.

##### Premises and domain

C125 gives the unique half H, 2H=D, and torsion-free rank-one J(Q).
Choose an abstract generator G, so H=dG for a nonzero integer d;
G and d are not computed. C126 gives [P-P+]=2nG for every P in C(Q),
and its coefficient relative to H is2k modulo32, in
{0,4,6,10,20,24,26,30}. Thus k=n/d modulo16 belongs to B. C127 gives gcd(d,2*19*97)=1,
2<=#C(Q)<=4, and at most one rational point in each of the four
19-disks (17,8),(17,11),(3,6),(3,13). P+ and P- uniquely occupy
the first two. All points are affine and19-integral. In the other
two disks the same coefficient relative to D has
(k mod97,k mod19)=(73,18),(23,0) respectively.
These are universal premises for every rational point, with no
height or denominator bound at auxiliary primes.

The direct accepted dependencies are C125, C126, C127 and C130.
C130 supplies the smooth proper recentered models and complete
counts at431,1019,1753. The original13 and43 counts come from
the C127 and C126 certificates. input-pins.json binds these exact
accepted indices and certificates. New group operations are
independently rebuilt. No new Fp² enumeration is claimed here.
The finite height search C128/C129 motivates the work but is not
a proof dependency.

##### The sufficient three-saturation test

For each fixed q in13,43,431,1019,1753 let Nq=#J(Fq), using the
accepted smooth proper reduction and, where applicable, its
pointed coordinate isomorphism. Suppose 3 divides d, say d=3e.
Then D=2dG=3(2eG). Lagrange implies
 (Nq/3)red_q(D)=Nq red_q(2eG)=0.
Consequently any nonzero third multiple disproves 3|d. Its exact
order criterion is v3(ord(red_q(D)))=v3(Nq)>0, since ord divides Nq.
Merely having order divisible by3 is insufficient: in Z/9,
D=3 has order3 but its third multiple iszero. No witness is not
a converse: a nonzero element of (Z/3)^2 has zero third multiple
for N=9 and is not3-divisible.

The independently completed canonical gate gives:

| q | Nq | ord(Dbar) | v3(Nq) | v3(ord Dbar) | third multiple nonzero |
|---|---|---|---|---|---|
| 13 | 171 | 57 | 2 | 1 | no |
| 43 | 1920 | 80 | 1 | 0 | no |
| 431 | 185949 | 61983 | 3 | 2 | no |
| 1019 | 1040325 | 208065 | 1 | 1 | yes |
| 1753 | 3075579 | 78861 | 2 | 1 | no |

At1019 the pair of (1040325/3)Dbar is
 u=[437,992,1], v=[42,300],
different from the identity u=[1],v=[].
Thus 3 does not divide d. In conjunction with C127,
gcd(d,2*3*19*97)=1. For Q=aG and 3^r Q=bH, integer equality
3^r a=bd and gcd(3^r,d)=1 imply d|a, hence Q in ZH.
This proves saturation at every positive power of3. It does not
prove d=1 or saturation at any other prime.

##### Proper models and meaning of the finite pairs

At13 the original sextic is smooth of degree six, with nonsquare
leading coefficient76. Its infinity fibre has no F13 point.
At431, C130's isomorphism with r=0 sends
 u=1/x, v=y/x^3, f_0(u)=u^6 f(1/u).
The full binary transformation [X:Z;Y] -> [Z:X;Y] is invertible.
The leading coefficient f(0) is nonsquare modulo431; this gives
an inert infinity fibre. Both original F431-rational infinities become
(0,+/-sqrt(76)), explicitly retained in the complete table.
The old fibre x=0 has no F431 points and becomes the new infinity.
The signed basepoints map to (215,148) and (215,283).
All rational points reduce on the smooth proper curve, even when
their original abscissa has a431 denominator. The isomorphism
commutes with reduction and the pointed Abel map.

The gate also reconstructs the recenterings r=3 and2 at1019/1753
and both signed points, including the cubic ordinate scaling.
The q43 original model is smooth inert. All these model/count
facts are accepted premises checked against the pinned inputs.

For every smooth inert genus-two sextic with a rational point,
T147 proof section4 gives the exact reduced representation of
degree-zero rational divisor classes by the identity (1,0) or a
monic pair (u,v) of degree2 and degree(v)<2, u dividing f-v².
It proves uniqueness and the generalized Bezout composition by
Riemann-Roch and the degree-two infinity fibre. The accepted
independent integer/Fraction implementation is reused explicitly.
Equality of canonical pairs is therefore equality of Jacobian
classes, not just congruence of arbitrary polynomial encodings.

##### The common coefficient after three-saturation

At p=13,431 strip all powers of3,19,97 from the full order:
 Np=mp Ap, Ap=3^a19^b97^c, gcd(mp,3*19*97)=1.
Here (mp,Ap)=(1,171),(71,2619). Both Ap divide M0=49761.
Thus the fixed order cap cannot legitimately fail for these
accepted inputs; a contrary computation is an input/arithmetic
failure, not a new mathematical branch.

Put Omega_p=mp red_p(2G) and E_p=mp red_p(D)=d Omega_p.
Lagrange gives Ap Omega_p=0. Because gcd(d,Ap)=1, multiplication
by d preserves the order, and
 ord(Omega_p)=ord(E_p)=sp.
The new finite computation proves sp=57 at13 and873 at431 by
annihilation and every prime-factor quotient test. In particular
sp divides M0. No unsupported assumption that H generates J(Q)
or that the full finite group is cyclic is used.

For P in C(Q), write [P-P+]=2nG. Since gcd(d,M)=1, choose one
k=n*d^(-1) modulo M=16*M0. Then sp divides n-kd at BOTH primes,
so
 mp red_p[P-P+] - k E_p = (n-kd) Omega_p =0.
The same k reduces to the accepted C126 coefficient modulo16
and the C127 coefficient modulo1843=19*97. The two unknown
disks therefore require k in K6 or K13 respectively. Each has
27*8=216 residues; adding the known0 and-1 gives434. No residue
or lift may be replaced by unrelated coefficients at different
primes. Pointwise the entire joint equality is tested; separate
witness points for3,19,97 components would not imply it.

The hyperelliptic involution satisfies
 [iota(P)-P+]=-D-[P-P+],
so it sends k to M-1-k, exchanging K6 and K13. The two known
points give coefficients0 and M-1 and must survive every table.

##### Complete finite comparison and the contradiction

Each implementation enumerates all14 and432 points on the actual
inert models and rebuilds all446 Abel classes [R-P+'] and their
projections. These also agree with the complete accepted point
and Abel rows. Every one of434 k rows is retained. Scalar caching
uses only a separately certified period sp. All193564 point/k
equalities are compared and all point/coefficient involutions
checked. Both old infinity images at431 are included.

Both canonical implementations independently give the following exact
result; the native development certificate is byte-identical:

| p | mp | sp | size S_p | size S_p intersect K6 | size S_p intersect K13 |
|---|---|---|---|---|---|
| 13 | 1 | 57 | 146 | 72 | 72 |
| 431 | 71 | 873 | 98 | 48 | 48 |

At13 the K6 survivors all have k=2 modulo3 and the K13
survivors all have k=0 modulo3. At431 these necessary residues
are respectively0 and2. Each disk would therefore force two
different residues modulo3 for the same integer coefficient.
Equivalently, S13 intersect S431={0,M-1}; neither target meets
the intersection. The two unknown disks are empty, at every
height. By C127's complete disk cover and uniqueness in the
known disks, C(Q)={(-2,540),(-2,-540)}.

This last passage is a universal reduction argument from a
complete local obstruction, not an inference from a bounded
height search. The two displayed points satisfy f(-2)=540²
exactly, supplying existence and the lower bound2.

##### Sources, independence and evidence limit

No new external theorem or live source update is asserted.
The exact author-hosted source versions and locators are retained
in the pinned T147 sources.md (last live check2026-09-19):
Stoll, Arithmetic of Hyperelliptic Curves, 2019 course, screen
version8July2020, section2 binary models, Definition3.10 p14
good reduction, Theorem4.12 pp22-23 Riemann-Roch,
Corollary4.14 pp24-25 rational classes and4.20 p28 reduction/Abel
compatibility; Lombardo, Abelian varieties, Luxembourg2018,
Chapter2 Theorem6.1 p48, Remark6.3/Example6.4 p49 and
Remark6.6 p50 for the full genus-two count formula
N=(N1²+N2)/2-p. T147's explicit even-degree proof is used in
place of an odd-degree Mumford theorem.

Native Sage and the independent integer polynomial/divisor code
share no critical group arithmetic. Their new finite agreement
does not independently reprove every universal accepted premise.
The rational census is therefore kept at E1 as a reviewed working
argument with explicit dependencies. No GRH assumption, global
generator, general Beal conclusion or E3-E5 promotion is made.
The separate transfer to the underlying Fermat benchmark is not
part of this statement.


##### Completed finite validation

The full joint run uses source commit b461cf7032810d6bbdd6ff119fd3c8cfd5858315.
Producer and independent checker returned0 in1.568s and14.091s,
15.659s total, below120s per stage; stderr is empty. All25 generic
and101 corrupted-certificate controls pass. The native producer passes
12 groups. The joint canonical certificate SHA256 is
 f5dcfc3e9bc08787b4ff87848121be3d911572f8a1e94f390f54af87bc56567c,
and checked output SHA256 is
 9a4cba95864ae1ef1c512bf64c1f69488b8c63d227a4d5bd31e843355ca1f9a5.
The native pilot certificate is identical. The checker also independently
reconstructs the full five-prime gate and the complete old/new431 map.
The all-point comparison includes known and infinity cases without a
height restriction or an implicit affine-only reduction assumption.

The independently positive gate used source933f211 and completed in
3.887s total, with8 producer20 generic139 mutation controls. The gate
certificate SHA256 is
 bd28ab4d16a1c78a5e644c3d62ea503227ffebd15fde3f8aef09d9d9747f8542.
Its native pilot certificate is identical. All four runs are terminal,
with no failure, timeout or scope increase. Their inventories contain
13 gate-pilot,19 gate-canonical,17 joint-pilot and24 joint-canonical
entries. The9 joint source snapshots,12 direct input/source/gate pins
and104 accepted premise-index bindings pass. These checks identify
and connect the evidence; the universal deduction is given above.

<a id="s153"></a>

## 153. Third class exclusion

Statements and finite conclusions

**C132.** Fix theta with theta^2+theta+9=0 and E=Q(theta), and put phi(T)=15T^7-35T^6+21T^5. For every signed x,y,z in Z and r in Q such that xyz!=0, gcd(|x|,|y|,|z|)=1, x^5+y^3=z^7 and phi(r)=x^5/z^7, let w=rz, A=z^2+wz-3w^2, B=-wz-w^2 and beta=A+Btheta. There is no rational pair (u,v)!=(0,0) with beta=3theta^2*(u+vtheta)^3. More generally, put (alpha_1,alpha_2,alpha_3)=(1,9theta,3theta^2). For every i in{1,2,3} and rational pair(u,v)!=(0,0) satisfying beta=alpha_i*(u+vtheta)^3, one has i=1, v!=0, w,u,v in Z, gcd(|z|,|w|)=gcd(|u|,|v|)=1, A=u^3-27uv^2+9v^3 and B=3u^2v-3uv^2-8v^3. At least one such class1 representation exists. For every such representation, X=u/v and Y=((z+w)^2+3w^2)/v^3 are rational and satisfy Y^2=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057. This theorem is conditional on the stated rational root; it asserts neither existence nor absence of such roots or original solutions.

### Proof

#### T153 — the third cube class is excluded

2026-09-20. Complete working argument for C132, target E1.
Acceptance and independent review are indexed in verification.md.

##### Exact statement

Fix theta with theta^2+theta+9=0 and E=Q(theta), and put phi(T)=15T^7-35T^6+21T^5. For every signed x,y,z in Z and r in Q such that xyz!=0, gcd(|x|,|y|,|z|)=1, x^5+y^3=z^7 and phi(r)=x^5/z^7, let w=rz, A=z^2+wz-3w^2, B=-wz-w^2 and beta=A+Btheta. There is no rational pair (u,v)!=(0,0) with beta=3theta^2*(u+vtheta)^3. More generally, put (alpha_1,alpha_2,alpha_3)=(1,9theta,3theta^2). For every i in{1,2,3} and rational pair(u,v)!=(0,0) satisfying beta=alpha_i*(u+vtheta)^3, one has i=1, v!=0, w,u,v in Z, gcd(|z|,|w|)=gcd(|u|,|v|)=1, A=u^3-27uv^2+9v^3 and B=3u^2v-3uv^2-8v^3. At least one such class1 representation exists. For every such representation, X=u/v and Y=((z+w)^2+3w^2)/v^3 are rational and satisfy Y^2=X^6-6X^5+69X^4-38X^3+6X^2-240X+1057. This theorem is conditional on the stated rational root; it asserts neither existence nor absence of such roots or original solutions.

##### Premise matching

The four direct E1 premises are C110, C112, C114 and C131. Their
exact accepted indices and relevant proof bytes are in input-pins.json.
The signed, nonzero, primitive Fermat/root hypotheses here are identical
to C110, C112 and C114. No positivity assumption or coordinate height
bound is added. C110 gives beta!=0 and the unique possible class among
1,9theta,3theta². C112 supplies at least one representation, excludes
i=2 and v=0 for EVERY representation, and gives the normalized map and
universal class1 integrality/coprimality conclusions.

In the third class, C112 gives the rational affine point
 X=u/v, Y=S/(3v³), S=(z+w)²+3w²,
on
 Y²=76X⁶−240X⁵+5649X⁴−10538X³+5541X²−1320X+79564.
These seven coefficients agree term by term with the fixed C131 curve.
C131 covers every rational point on the smooth projective model; hence
it covers this affine point. There is no restriction on the height of
X or on the denominators of u,v. Its only rational points have X=-2
and Y=540 or-540. C114, in precisely this same third-class domain,
gives v!=0 and u/v!=-2 for EVERY representation, including fractional
cube coordinates and both signs.

##### Excluding class3

Suppose a rational nonzero pair satisfies
 beta=3theta²(u+vtheta)³.
C112 first proves v!=0, so its normalized affine map is defined.
Its point lies on the C131 curve. C131 forces u/v=-2, contrary to
C114. This contradiction is independent of the ordinate sign and
excludes every third-class representation, not just one selected
witness. It uses the unrestricted census and no finite-height search.

The factor3 in the ordinate is essential: C112 proves the exact
homogeneous identity S²=9h3(u,v), not S²=h3(u,v). Division by9v⁶
produces the displayed normalized curve. Omitting that factor would
give the wrong curve, making C131 inapplicable. No endpoint arithmetic
is repeated; C114 already rules out u/v=-2 by its5-adic contradiction,
with r=-1/4 and no integrality assumption on the third-class coordinates.

##### The remaining class and the first sextic

C110/C112 supply a representation in one of the three classes. C112
excludes class2 and the preceding contradiction excludes class3.
Thus the supplied representation is class1. The same argument applied
to any proposed representation proves its class is1. C112's
every-witness statement gives v!=0, w,u,v integral, and both gcds1
for every such pair. There is no existential-to-universal inference
based solely on the choice of the supplied witness: this quantifier
is part of the accepted C112 result.

In the basis1,theta, C112's accepted expansion is
 (u+vtheta)³=(u³−27uv²+9v³)+(3u²v−3uv²−8v³)theta.
Linear independence of the basis gives the two displayed identities
for A and B. In class1, C112 already proves
 (S/v³)²=h1(u/v,1),
with
 h1(U,V)=U⁶−6U⁵V+69U⁴V²−38U³V³+6U²V⁴−240UV⁵+1057V⁶.
Therefore every class1 representation yields the stated rational
point on the different first sextic. Since v!=0, no chart division
is lost. No assertion about that curve's points at infinity or full
rational-point set is needed.

This proves the exact statement. All divisions occur after their
nonzero hypotheses are established. z!=0 is an initial hypothesis;
v!=0 comes from C112 before either normalized map is used.

##### Falsifiers, overlap and evidence limit

The preflight named the falsifiers before this proof: wrong ordinate
normalization, wrong sextic, division byzero, omitted signs or
rational denominators, a bounded-height substitute for C131, and a
claim about original solutions without the rational-root hypothesis.
The accepted endpoint value X=-2 cannot be replaced by r=-4:
X and r are different parameters, and C114's root value is-1/4.

This is the new composition made available by C131. C114's endpoint
exclusion, C112's dyadic class2 obstruction and class1 identities,
and C110's field/integrality arguments are reused explicitly.
They are not new independently established results of this task.
The source's previously missing third-class step is thereby
discharged within the lab's stated domain; no unverified source
census is imported.

No new arithmetic implementation, target calculation or external
theorem is needed. The validation is premise matching, this full
logical composition and one independent semantic review, with
exact input/index bindings for provenance. Prior numerical runs are
not rerun or promoted. The argument remains E1 because its universal
premises are accepted working proofs; reviewing their composition
does not create a second proof of the entire dependency chain.

The rational-root condition remains essential. This does not
exclude the possible(1,6) factor-degree branch, determine points on
the first sextic, settle the other degree7/(3,4) branches, or prove
or refute the Beal conjecture. The next possible first-sextic
source theorem needs a separate applicability check.

