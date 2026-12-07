# Local factorization and ramification

The section numbers below identify mathematical derivations and the matching finite certificates. Identifiers beginning with C are cross-references. The index gives their section numbers. Each computation is accompanied by the argument relating its finite output to the stated domain.

<a id="s105"></a>

## 105. 3adic s1 proof

Statements and finite conclusions

**C69.** For every integer r>=1 and every u in Q_3 with v_3(u)=0 and v_3(3)=1, F=15T^7-35T^6+21T^5-3^(5r)u is separable. The complete multiset of ramification-index/residue-degree pairs of Q_3[T]/(F) is {(1,1),(6,1)} if r=1 and {(1,1),(1,1),(5,1)} if r>=2; the final field factor is totally ramified of degree6 or5 respectively.

**C70.** For all nonzero integers x,y,z with x^5+y^3=z^7 and gcd(x,y,z)=1, define K=Q[T]/(15T^7-35T^6+21T^5-x^5/z^7). If K is isomorphic as a Q-algebra to one of Q[T]/(T^7-5*3^a), a=1,...,6, or Q[T]/(T^7-2T^6+6T^5+50T^4+35T^3+35T+35), then3 does not divide x. In positive Beal coordinates x=B,y=A,z=C this conditionally gives3 does not divide B.

### Statement

#### T105 — exact universal statement

Let Q_3 be the field of 3-adic numbers. Normalize its additive valuation by
v_3(3)=1, and extend it to an algebraic closure. For every integer r>=1 and
every u in Q_3 with v_3(u)=0, set

    eta=3^(5r)u,
    F_{r,u}(T)=15T^7-35T^6+21T^5-eta,
    A_{r,u}=Q_3[T]/(F_{r,u}).

**Claim.** F_{r,u} is separable. If r=1, there exists a totally ramified
degree-six extension E/Q_3 with A_{r,u} isomorphic as a Q_3-algebra to
Q_3 times E. If r>=2, there exists a totally ramified degree-five extension
E/Q_3 with A_{r,u} isomorphic to Q_3 times Q_3 times E. No single choice of
E independent of r,u and no finer isomorphism classification is asserted.

For a finite extension E/Q_3, e(E/Q_3) is its ramification index and f(E/Q_3)
is its residue-field degree. For a finite etale Q_3-algebra, its profile is the
multiset of pairs(e,f) of its field factors, retaining repeated factors/pairs.
Equivalently the COMPLETE profiles in this claim are:

    r=1:  {(1,1),(6,1)};
    r>=2: {(1,1),(1,1),(5,1)}.

The integer condition on r and the exact unit condition on u are essential.
There is no positivity or primitivity condition on u: it ranges over every
3-adic unit, not just rational/integer sample units. The statement is a
coarsening of Dahmen–Siksek July2024 Proposition3.7(ii), not a novelty claim.

Acceptance scope excludes the source's finer local-isomorphism classes,
global septic-field completeness, reducible global-algebra exclusions, the
entire generalized-Fermat theorem, or any unconditional Beal exclusion.
Any global-field corollary is a separately stated conditional claim.

### Proof newton

#### T105 — proof N by exact Newton polygons

Author: root, 2026-09-09. Statement: `statement.md`. This proof does not use
the independent proof author's case/count argument or finite CAS outputs.

##### Standard mathematical dependencies

Use the complete-field Newton polygon theorem: for a monic polynomial over a
complete discretely valued characteristic-zero field, each polygon segment's
horizontal length counts the roots having the negative of its slope in the
ascending-coefficient convention; the product over each valuation group is a
polynomial over the base field. Use uniqueness of the extended valuation,
the value group (1/e)Z in a finite local extension and its degree formula n=e*f.
Exact primary-source locators and hypotheses are recorded separately in
`sources.md` (Milne, Algebraic Number Theory, 3.08, §§7.38–7.44).
These standard results are dependencies, not newly formalized axioms or claims.
Finally use separable factorization and the polynomial Chinese remainder theorem.

##### 1. All parameters and separability

Fix an arbitrary integer r>=1 and arbitrary u in Q_3 with v_3(u)=0.
Then eta=3^(5r)u is nonzero and v_3(eta)=5r>=5. Direct differentiation gives

    F'(T)=105T^4(T-1)^2.

In characteristic zero a common root of F,F' could only be0 or1. But
F(0)=-eta is nonzero, and F(1)=1-eta is nonzero because v_3(eta)>v_3(1)=0.
Thus all seven roots of F in the algebraic closure are distinct and nonzero.

##### 2. Normalization and the actual lower hull

Over Q_3 the nonzero scalar15 is invertible, so F and G=F/15 generate the
same ideal and define the same algebra. G is monic. Its nonzero
ascending-coefficient valuation points are exactly

    (0,5r-1), (5,0), (6,-1), (7,0).

Indeed its coefficients are -3^(5r)u/15, 7/5, -7/3 and1; the unit
hypothesis gives the constant valuation exactly, independently of any residue
of u. Missing coefficients are zero and contribute no finite points.

If r=1, the segment from(0,4) to(6,-1) has slope -5/6; at abscissa5
its height is -1/6, strictly below(5,0). The next segment from(6,-1)
to(7,0) has slope1. These increasing slopes and the sole intermediate point
lying above the first segment prove that the complete lower hull has exactly
those two segments, of horizontal lengths6 and1.

If r>=2, the successive slopes between all four displayed points are

    -(5r-1)/5=-r+1/5,  -1,  1.

They are strictly increasing since -r+1/5<=-9/5<-1. There are no other
finite coefficient points. Hence these are exactly the complete lower-hull
segments, of horizontal lengths5,1,1. This argument holds for every r>=2,
not just two tested integers.

##### 3. Factor degrees, irreducibility and ramification

The Newton theorem now supplies factors OVER Q_3 grouped by root valuation.
For r=1 there is a monic degree-six factor H whose six roots have
valuation5/6, and one linear factor with root valuation-1.
For r>=2 there is a monic degree-five factor H whose roots have
valuation r-1/5=(5r-1)/5, and two linear factors with root valuations1 and-1.
The valuation groups exhaust the seven distinct roots.

For r=1, choose any root alpha of H and set E=Q_3(alpha). Its degree n
is at most6 since the minimal polynomial of alpha divides H. Its value group
is (1/e)Z. The valuation5/6 is in lowest terms, so6 divides e. Since
e<=n<=6, one has e=n=6 and f=1. Therefore H itself is the minimal
polynomial of alpha (both monic of degree6), and is irreducible.

For r>=2, the same argument has n<=5 and root valuation(5r-1)/5.
Since r is an integer, gcd(5r-1,5)=1, so5 divides e. Hence e=n=5
and f=1; H is irreducible. No separate residue-class enumeration is needed.

Each linear factor defines Q_3 and contributes(e,f)=(1,1). All factors are
distinct and coprime by separability. The Chinese remainder theorem gives
the stated algebra products and complete multisets. This proves the full
statement for the initially arbitrary r,u.

##### Boundary of the proof

The proof uses exact coefficient valuations for every 3-adic unit. It uses no
sample-to-universal extrapolation, global irreducibility hypothesis, identification
of fields by discriminant, or assumption that seven explicit global fields are
exhaustive. In particular the factors' total ramification is justified by
valuation denominators and the extension degree, not inferred from a repeated
factor modulo3 or from a local factor degree alone.

### Proof independent

#### T105 / P24: independent proof by root lifting and degree exhaustion

Author: native subagent `/root/t105_proof_two`.
Date: 2026-09-09.
Status: complete proposed mathematical proof, for independent semantic review.
This file does not assign a controller evidence level. Its intended role is the
full independent second proof required for the proposed E3 route.

##### Statement and predeclared falsifiers

For every integer \(r\geq1\) and every \(u\in\mathbb Q_3\) satisfying

\[
v_3(u)=0,\qquad v_3(3)=1,
\]

put

\[
F_{r,u}(T)=15T^7-35T^6+21T^5-3^{5r}u.
\]

Then \(F_{r,u}\) is separable over \(\mathbb Q_3\). The complete multiset of
pairs \((e,f)\) of its field factors is

\[
\begin{cases}
[(1,1),(6,1)],&r=1,\\
[(1,1),(1,1),(5,1)],&r\geq2.
\end{cases}
\]

Here \(e\) is the ramification index and \(f\) is the residue field degree over
\(\mathbb Q_3\); each occurrence records one simple field factor of
\(\mathbb Q_3[T]/(F_{r,u})\). No positivity or rationality assumption is imposed
on the 3-adic unit \(u\).

The following falsifiers and boundary controls were specified in the delegated
task before deriving the proof:

1. \(r=0,u=1\), outside the domain: \(T=1\) is a repeated root.
2. \(u=0\), outside the domain: \(T=0\) is a repeated root.
3. \(r=1,u=3\), outside the domain: the unit guard must reject this input.
   In particular the constant coefficient then has valuation 6, not 5.
4. Within the domain, an additional root of an excluded valuation, a second root
   in either of the simple residue classes used below, or a proper factor of
   the residual degree-six/degree-five polynomial would falsify the affected
   proof step. The case \(r=1\) must be treated separately from \(r\geq2\).

Success means a proof of every quantified case, including existence and
completeness of the factors and the interpretation of \(e,f\). The bounded
assignment is this one proof file; it does not request a search, a global
classification, formalization, or modification of project state.

##### Background facts and their exact use

Write \(K=\mathbb Q_3\), \(R=\mathbb Z_3\), and \(v=v_3\). We use the following
standard finite-extension facts. The valuation has a unique extension to each
finite extension \(E/K\), compatibly to an algebraic closure. If \(e_E\) and
\(f_E\) are the ramification index and residue degree, then

\[
v(E^\times)=\frac1{e_E}\mathbb Z,\qquad
[E:K]=e_Ef_E.
\tag{LF}
\]

All these extensions are separable, and their residue field extensions are
separable because the residue fields are finite. These are specializations of
Sutherland's Theorem 10.4 and Remarks 10.5, 10.7, pages 1–2, and Theorem
10.23(i)–(ii), page 8, in
[MIT 18.785, Lecture 10, Extensions of complete DVRs](https://math.mit.edu/classes/18.785/2021fa/LectureNotes10.pdf).
The latter theorem gives a tower with degrees \(f_E\) and \(e_E\), hence (LF).
Source identification: Andrew V. Sutherland, author lecture notes, Fall 2021
version at this URL; the PDF retains the header date `10/13/2019`.
Checked live on 2026-09-09. These are standard local-field dependencies, not
claims inferred from the source paper about the generalized Fermat equation.

We also use elementary polynomial division, existence of an algebraic closure,
the minimal-polynomial characterization of \(K(\alpha)\), and the Chinese
remainder theorem. The simple-root lifting fact needed here is proved next.

###### Elementary simple-root lifting, with uniqueness in every finite extension

Let \(P\in R[X]\). Suppose \(a\in\mathbb F_3\) satisfies

\[
\overline P(a)=0,\qquad \overline {P'}(a)\ne0.
\]

Then there exists \(z\in R\) with \(P(z)=0\) and \(\bar z=a\). Moreover, for
every finite extension \(E/K\), it is the only root \(x\in\mathcal O_E\) with
\(\bar x=a\), where \(a\) is viewed in the residue field of \(E\).

To prove existence, choose an integer representative \(a_1\) of \(a\).
Inductively suppose \(P(a_n)\in3^nR\). Since \(P'(a_n)\) is a unit, choose
\(\delta_n\in\{0,1,2\}\) so that

\[
P(a_n)/3^n+\delta_nP'(a_n)\equiv0\pmod3,
\qquad a_{n+1}=a_n+3^n\delta_n.
\]

Polynomial expansion gives \(P(a_{n+1})\in3^{n+1}R\): the omitted terms are
divisible by \(3^{2n}\), and \(2n\geq n+1\). Also \(a_{n+1}\equiv a_n\pmod{3^n}\).
Completeness of \(R\) gives a limit \(z\in R\) with \(P(z)=0\) and \(\bar z=a\).

For the stronger uniqueness assertion, divide by the monic polynomial \(X-z\):

\[
P(X)=(X-z)Q(X),\qquad Q\in R[X].
\]

Reducing and differentiating at \(a\) gives
\(\overline Q(a)=\overline {P'}(a)\ne0\). Thus for any \(x\in\mathcal O_E\)
reducing to \(a\), \(Q(x)\) is a unit. Consequently \(P(x)=0\) implies \(x=z\).
The root is simple because \(P'(z)\) is a unit. This proof requires no condition
on the leading coefficient of \(P\).

For a standard-source cross-check, this existence statement is also the simple
root case of Sutherland, author lecture notes, Fall 2021, dated 2021-10-06,
Lemma 9.16, page 6, in
[MIT 18.785, Lecture 9, Local fields and Hensel's lemmas](https://math.mit.edu/classes/18.785/2021fa/LectureNotes9.pdf),
checked live on 2026-09-09. The stronger extension-wise uniqueness just used has
been established directly above by polynomial division.

##### 1. Separability and the declared boundary controls

Fix an arbitrary admissible pair \(r,u\). In characteristic zero,

\[
F'_{r,u}(T)=105T^4(T-1)^2.
\]

Any repeated root would therefore be either 0 or 1. But

\[
F_{r,u}(0)=-3^{5r}u\ne0,
\qquad F_{r,u}(1)=1-3^{5r}u\ne0.
\]

The second value is a unit, since \(v(3^{5r}u)=5r>0\). Thus \(F_{r,u}\) is
separable for every permitted pair.

For the first out-of-domain control, \(F_{0,1}(1)=F'_{0,1}(1)=0\); indeed the
root has multiplicity 3 because the derivative has a double root there.
For \(u=0\), the factorization

\[
F_{r,0}(T)=T^5(15T^2-35T+21)
\]

gives multiplicity exactly 5 at zero. The input \(u=3\) has \(v(u)=1\), so the
valuation calculation below is explicitly inapplicable to it. We make no
assertion of the theorem's profile for this rejected input.

##### 2. Direct exhaustive list of possible root valuations

Let \(t\) be any root in an algebraic closure of \(K\), equipped with the
valuation in (LF), and write \(w=v(t)\). The root \(t\) is nonzero, so \(w\)
is finite. The four nonzero terms of \(F_{r,u}(t)=0\) have
valuations

\[
1+7w,\quad6w,\quad1+5w,\quad5r.
\tag{1}
\]

The minimum of these four numbers must occur at least twice. Indeed, if a
summand were the unique minimum, dividing the equation by it would express
zero as 1 plus a sum of elements of positive valuation, which is impossible.

Here is an exhaustive elementary comparison, including both transition values:

* If \(w<-1\), then \(1+7w\) is strictly below \(6w\), \(1+5w\), and \(5r\).
  This is impossible.
* If \(w=-1\), the first two values are \(-6\), while the third is \(-4\) and
  the fourth is positive. This value is possible.
* If \(-1<w<1\), then \(6w\) is strictly below both other nonconstant-term
  valuations. Consequently it must equal \(5r\), giving \(w=5r/6\).
  This lies in the stated interval exactly when \(r=1\).
* If \(w=1\), the values are \(8,6,6,5r\). For \(r=1\), the last value is the
  unique minimum, so this is impossible. For \(r\geq2\), this value is possible.
* If \(w>1\), then \(1+5w\) is strictly below both other nonconstant-term
  valuations. It must therefore equal \(5r\), giving \(w=r-1/5\).
  This lies in the stated interval exactly when \(r\geq2\).

We have proved the necessary conditions

\[
v(t)\in
\begin{cases}
\{-1,5/6\},&r=1,\\
\{-1,1,r-1/5\},&r\geq2.
\end{cases}
\tag{2}
\]

No assertion about existence or the number of roots follows from (1) alone.
Those assertions are established by the explicit lifts and degree argument
that follow.

##### 3. Exactly one root of valuation -1, lying in K

For every \(r\geq1\), scale the variable and the polynomial as follows:

\[
G(S)=3^6F_{r,u}(S/3)
=5S^7-35S^6+63S^5-3^{5r+6}u\in R[S].
\]

Because \(u\in R^\times\) and \(5r+6\geq11\), its reduction is

\[
\overline G(S)=S^6(2S+1)=2S^6(S-1).
\]

The residue \(S=1\) is a simple root: \(\overline {G'}(1)=2\ne0\).
The proved lifting lemma supplies a unit \(s_-\in R\) with \(G(s_-)=0\).
Therefore

\[
a=s_-/3\in K,\qquad F_{r,u}(a)=0,\qquad v(a)=-1.
\]

Now let \(t\) be any algebraic root of \(F_{r,u}\) with valuation \(-1\), and
work in the finite field extension \(E=K(t)\). The element \(s=3t\) is a unit
of \(\mathcal O_E\) and satisfies \(G(s)=0\). Reducing this equation in the
residue field of \(E\), its nonzero residue must be 1. The extension-wise
uniqueness proved above forces \(s=s_-\), hence \(t=a\).
This is uniqueness among all algebraic roots, not merely among the \(K\)-roots.

Thus \(a\) is the sole root of valuation \(-1\), and it is simple.

##### 4. For r >= 2, exactly one root of valuation 1, lying in K

Assume \(r\geq2\). This time set

\[
H(S)=3^{-6}F_{r,u}(3S)
=45S^7-35S^6+7S^5-3^{5r-6}u\in R[S].
\]

The assumption is essential here: \(5r-6\geq4\). Reduction gives

\[
\overline H(S)=S^6+S^5=S^5(S+1).
\]

The residue \(S=-1=2\in\mathbb F_3\) is simple, since
\(\overline {H'}(-1)=2\ne0\). The lifting lemma gives a unit
\(s_+\in R\) with \(H(s_+)=0\), and hence

\[
b=3s_+\in K,\qquad F_{r,u}(b)=0,\qquad v(b)=1.
\]

For any algebraic root \(t\) with valuation 1, \(s=t/3\) is a unit in
\(\mathcal O_{K(t)}\). Its reduction satisfies
\(\bar s^5(\bar s+1)=0\), so \(\bar s=-1\). The same extension-wise uniqueness
lemma implies \(s=s_+\), and thus \(t=b\).

Therefore \(b\) is the sole algebraic root of valuation 1 and is simple.
The roots \(a,b\) are distinct because their valuations are different.
Section 2 separately proved that no valuation-1 root exists for \(r=1\).

##### 5. Degree exhaustion, irreducibility, and all ramification data

We first spell out the needed consequence of (LF). If a nonzero algebraic
element \(\alpha\) has valuation \(c/d\) in lowest terms, with \(d>0\), then
for \(E=K(\alpha)\) we have

\[
e_E\frac cd\in\mathbb Z,
\quad\text{so }d\mid e_E,
\quad\text{and therefore }[K(\alpha):K]=e_Ef_E\geq d.
\tag{3}
\]

This is a lower bound on the degree of its minimal polynomial, obtained from
the value group. It does not assume the polynomial being studied is
irreducible.

For \(r=1\), division by the existing simple linear factor gives a monic
\(Q_6\in K[T]\) of degree 6 such that

\[
F_{1,u}(T)=15(T-a)Q_6(T).
\]

Every root of \(Q_6\) has valuation \(5/6\): it is a root of \(F_{1,u}\), and
the only root of the other possible valuation is the already removed simple
root \(a\). Choose any root \(\alpha\) of \(Q_6\). Its minimal polynomial
divides \(Q_6\), so its degree is at most 6. But \(\gcd(5,6)=1\), so (3) gives
\(6\mid e_{K(\alpha)}\) and degree at least 6. Hence

\[
[K(\alpha):K]=e_{K(\alpha)}=6,\qquad f_{K(\alpha)}=1.
\]

The monic minimal polynomial consequently equals \(Q_6\). This proves that the
entire residual degree-six polynomial is one irreducible factor, whose field
is totally ramified of degree 6.

For \(r\geq2\), divide out the two distinct simple roots just established:

\[
F_{r,u}(T)=15(T-a)(T-b)Q_5(T),
\qquad Q_5\in K[T]\text{ monic of degree }5.
\]

Every root of \(Q_5\) has valuation
\(r-1/5=(5r-1)/5\). For any such root \(\beta\), its minimal polynomial divides
\(Q_5\), and \(\gcd(5r-1,5)=1\). Formula (3) gives

\[
5\leq e_{K(\beta)}\leq[K(\beta):K]\leq5.
\]

Thus its minimal polynomial equals \(Q_5\), and the resulting degree-five
field satisfies \(e=5,f=1\).

Finally, separability makes all the displayed irreducible factors coprime, and
the scalar 15 is invertible in \(K\). The Chinese remainder theorem gives

\[
K[T]/(F_{r,u})\cong
\begin{cases}
K\times K[T]/(Q_6),&r=1,\\
K\times K\times K[T]/(Q_5),&r\geq2.
\end{cases}
\]

Each copy of \(K\) has \(e=f=1\); the last field has respectively \(e=6,f=1\)
or \(e=5,f=1\). The sums of the field degrees are \(1+6=7\) and \(1+1+5=7\),
so these are complete multisets. This proves the stated theorem for the
arbitrary admissible \(r,u\) fixed at the start.

##### Independence, scope, and handoff

This proof was derived without reading the T105 candidate or preflight sketch,
the other author's `proof-newton.md`, or the generalized-Fermat source paper's
proof. The required `state/RESUME.md` supplied the target statement and named
possible Newton and valuation/Vieta routes; it supplied no derivation. Those
route names are disclosed as contextual exposure. The delegated task also
supplied the exact statement and the three out-of-domain controls.

The critical argument here consists of the exhaustive four-term comparison,
two explicitly computed simple residue roots with uniqueness in every finite
extension, polynomial division, and degree exhaustion from (LF). It uses no
Newton polygon, polygon factor-count theorem, residual-polynomial theorem,
Vieta root-count identity, or finite specialization as evidence for an
unrestricted quantifier. The elementary Hensel argument is included in full.
Common standard local-field background is an explicit dependency.

As a supplementary arithmetic check, the author evaluated the derivative
coefficients, both variable scalings, the two residue roots and their
derivatives, and the multiplicity-three boundary at 1 using exact rational
arithmetic. All checks passed. This finite arithmetic check is not the proof
of any unrestricted quantifier; those are covered by the argument above.

The result determines only the complete coarse \((e,f)\) profile of this local
algebra. It does not classify the isomorphism types of its ramified factors,
assert global irreducibility, prove completeness of a list of number fields,
or establish any generalized Fermat or Beal theorem.

No mathematical gap is known to this author after the case, multiplicity,
factor-existence, and degree checks above. The lead agent and independent
reviewer must assess the completed pair of proofs and their actual logical
independence before assigning E3. No controller or historical artifact was
mutated by this author.

### Sources

#### T105 — primary-source facts and scope

Checked: 2026-09-09. Source-only record; no review of the new proof was performed.
Target: for every integer r >= 1 and u in Q3 with v3(u)=0, the separable
Q3-algebra defined by F=15T^7-35T^6+21T^5-3^(5r)u has complete (e,f) profile
[(1,1),(6,1)] when r=1, and [(1,1),(1,1),(5,1)] when r>=2.
This record neither proves that target nor asserts finer field isomorphism classes.

##### 1. Standard local-field source

J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author course notes,
166 PDF pages: <https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
Saved unchanged as `references/Milne-ANT-v3.08.pdf`, SHA-256
`de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
Printed page p is PDF page p+2 (one-based). These results are unconditional.

Context for 7.38/7.40/7.42: K is complete for a discrete nonarchimedean absolute
value; L/K is finite separable, n=[L:K]. Base additive valuation ord_K(K*)=Z.

| Locator, printed page | Exact mathematical content, paraphrased |
|---|---|
| Proposition 7.31, p.120; setup p.119 | A complete DVR, maximal ideal (pi), f in A[T]. A simple root a0 of f mod pi lifts uniquely to a root a in A reducing to a0. No monicity assumption. |
| Theorem 7.38, p.123 | Unique discrete extension to L; L is complete; abs_L(b)=abs_K(Norm(b))^(1/n). |
| Corollary 7.40, p.124 | Unique extension to every separable algebraic extension Omega/K, including infinite ones. |
| Corollary 7.42, p.124 | n=e*f; f is the residue-field extension degree. |
| Remark 7.43, p.124 | For finite L/K, the extension v of ord_K satisfies v(L*)=(1/e)Z; ord_L=e*v. |
| Proposition 7.44, pp.125–126 | Additionally char(K)=0. For monic f=a0*T^n+a1*T^(n-1)+...+an, a0=1, plot (i,ord(ai)). A segment of length ni and slope si gives ni roots of valuation si, counted with multiplicity; their monic product belongs to K[T]. |
| Theorem 1.14, p.20 | In a commutative ring R, pairwise comaximal ideals I_i give R/(product I_i) isomorphic to product R/I_i. |

##### 2. Applicability checks — deductions, not additional source theorems

- The simple-root hypothesis in 7.31 means both fbar(a0)=0 and
  fbar'(a0)!=0. Uniqueness is within that residue class, not among all roots.
  For every finite extension L/Q3, 7.38 makes its valuation ring a complete DVR,
  so the same uniqueness statement applies over L, using its maximal ideal.
  This permits comparison with the Q3 lift inside any finite extension containing
  another candidate root. It does not require the algebraic closure to be complete.
- Milne's Newton convention is **descending coefficient order**, unlike the
  ascending powers used by Dahmen–Siksek. If F=sum c_j*T^j, apply 7.44 to F/15:
  its Milne point is (7-j,v3(c_j)-1). Reflection reverses slope sign. For an
  ascending-coefficient polygon the root valuation is minus its slope.
  Scalar normalization changes neither roots nor the principal ideal over Q3.
  Coefficients need not be integral for 7.44; integrality is required for 7.31.
- 7.44 supplies slope-block factors, not their automatic irreducibility.
  The usual denominator argument instead combines 7.43 and 7.42: a root with
  reduced valuation a/b forces b|e and hence b<=[Q3(root):Q3]. Any application
  must compare that lower bound with the actual remaining factor degree.
- Neither characteristic zero nor 7.44 makes an arbitrary polynomial squarefree.
  The fresh proof must exclude repeated roots. CRT then applies to its distinct
  irreducible factors; characteristic zero makes the resulting field extensions
  separable. Algebraic-closure completeness and a unique finer ramified field
  isomorphism type are not inferred.

##### 3. Archival comparison: Dahmen–Siksek, Proposition 3.7(ii)

S. R. Dahmen and S. Siksek, *On the generalized Fermat equation x^5+y^3=z^7*,
July 2024, 28-page author working paper:
<https://few.vu.nl/~sdn249/GFE357.pdf>.
Live bytes match the preserved T103 source
`artifacts/m2/t103-putz-357-source-v1/GFE357.pdf`, SHA-256
`8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`.
Existing extracted text SHA-256:
`117c35c170cdd473e235079ecf6f9cfc73fbb098acb45f0916de155035700f20`.
Printed and one-based PDF page numbers coincide. No journal status is asserted.

Section 3, equations (4)–(5), p.4: x,y,z are in Z_p, xyz!=0,
gcd(x,y,z)=1, and x^5+y^3=z^7. Here local primitivity means the generated ideal
is the unit ideal. Set phi=15T^7-35T^6+21T^5 and eta=x^5/z^7.
S1 is defined by p|x on p.5; Lemma 3.1, equation (7), asserts
eta(S1)=union_{r>=1} p^(5r) Z_p^*. Thus its stated parameter image includes
every T105 pair (r,u), with p=3.

Proposition 3.7(ii), p.10; proof pp.10–11, splits r=ord3(x) into r>=2 and r=1.
Equation (23) gives Q3 x Q3 x Q3(3^(1/5)); equation (24) gives Q3 times one of
two specified sextic fields. These are sharper source assertions than T105's
degree/ramification/residue-degree profile. No conjectural hypothesis is stated.

Minor textual issue: Lemma 3.1's proof labels its constructed triple S0 although
its x=p^r*a^17 is divisible by p; the displayed definition places it in S1.
The new direct polynomial proof must not depend on correcting that proof text.
No T103 global enumeration, main theorem, or finer local model is reproduced here.

##### 4. Narrow cross-check of the independent proof's MIT citations

The two cited author PDFs were checked live on 2026-09-09; only the citation
passages of `proof-independent.md`, not its proof, were inspected.

Andrew V. Sutherland, MIT 18.785, *Extensions of complete DVRs*, Lecture 10,
Fall 2021 course notes, 8 pages:
<https://math.mit.edu/classes/18.785/2021fa/LectureNotes10.pdf>.
The PDF actually retains the header date `10/13/2019`; the proof discloses this
correctly. Theorem 10.4, p.1 (proof pp.1–2), starts with a complete DVR and a
finite fraction-field extension: it gives unique extension of the absolute value
and completeness. Its DVR/ramification conclusion (iii) requires separability.
Remarks 10.5 and 10.7, p.2, give compatibility through the algebraic closure and
the base-normalized value group (1/e)Z. Theorem 10.23(i)–(ii), p.8, assumes AKLB
(Dedekind A, finite separable L/K, B its integral closure), A complete DVR, and
separable residue extension. It gives an intermediate unramified extension of
degree f and a remaining totally ramified extension of degree e; the tower law
yields [L:K]=ef. Finite extensions of Q3 meet the separability requirements.
These are unconditional course-note statements, not a journal-version claim.

Sutherland, *Local fields and Hensel's lemmas*, Lecture 9, Fall 2021,
header `10/06/2021`, 8 pages:
<https://math.mit.edu/classes/18.785/2021fa/LectureNotes9.pdf>.
Lemma 9.16, p.6, assumes a complete DVR A, f in A[T], and a0 in A with
|f(a0)|<|f'(a0)|^2; monicity is not required. Its Newton sequence gives the
simple-root existence specialization cited by the independent proof.

**Local correctness warning, not an official erratum:** do not import that
lemma's general printed uniqueness radius |f(a0)|/|f'(a0)|^2 when the derivative
is a nonunit. Exact countercheck: in Z2 take f=(T-2)(T-6), a0=10. Then
v2(f(a0))=v2(32)=5, v2(f'(a0))=v2(12)=2, so the hypothesis holds and the
printed radius is 1/2;
both roots qualify, since |2-10|_2=1/8 and |6-10|_2=1/4.
This does not challenge the cited derivative-unit/simple-root existence case.
For uniqueness this package has Milne 7.31's residue-class statement; the
independent proof's citation passage also explicitly retains its own direct
uniqueness argument. That argument was not reviewed here.

##### 5. Verification boundary

The required standard hypotheses and the archival local scope are accessible.
The source facts above are ready for use, subject to checking their hypotheses
in the new proof. This is not a proof-closure or experiment-reproduction verdict.
Only this record and its owned reference PDF were created; no operational state
or historical source was modified.

<a id="s106"></a>

## 106. 3adic s2 three blocks

Statements and finite conclusions

**C71.** For every delta in Q_3 with delta!=0 and v_3(delta)>0, normalized by v_3(3)=1, F_delta=15T^7-35T^6+21T^5-1+delta is separable. In S=T-1 its complete root-valuation groups are -1,0,v_3(delta)/3 with counts1,3,3; their monic products are in Q_3[S]. Therefore Q_3[T]/(F_delta) is isomorphic to Q_3 times D0 times D+, where D0,D+ are separable commutative Q_3-algebras of dimension3. In particular F_delta has at leastthree distinct irreducible factors.

**C72.** For all nonzero integers x,y,z with x^5+y^3=z^7 and gcd(x,y,z)=1, set K=Q[T]/(15T^7-35T^6+21T^5-x^5/z^7). If K is isomorphic as a Q-algebra to one of Q[T]/(T^7-5*3^a), a=1,...,6, or Q[T]/(T^7-2T^6+6T^5+50T^4+35T^3+35T+35), then3 does not divide y and3 does not divide xy. In positive Beal coordinates x=B,y=A,z=C, under the same associated-algebra hypothesis,3 does not divide AB.

### Statement and proof

#### T106 — a three-block obstruction throughout a punctured 3-adic neighborhood

Root-authored complete working argument, 2026-09-09. Target E1, for independent
semantic review. Normalize the additive valuation v of Q3 by v(3)=1.

##### Exact statement

For every delta in Q3 with delta!=0 and v(delta)>0, put

    phi(T)=15T^7-35T^6+21T^5,
    F_delta(T)=phi(T)-1+delta,
    A_delta=Q3[T]/(F_delta).

Then F_delta is separable. There exist separable, commutative Q3-algebras D0
and D+ of dimension3 and a Q3-algebra isomorphism

    A_delta ≅ Q3 × D0 × D+.

More precisely, in the coordinate S=T-1 the complete roots, with multiplicity,
form three valuation groups: one root of valuation -1, three roots of
valuation0, and three roots of valuation v(delta)/3. The respective monic
products over these roots belong to Q3[S] and have degrees1,3,3.
All seven roots are distinct. In particular F_delta has at least three
distinct irreducible factors over Q3, each counted once in its separable
factorization. D0 and D+ are not asserted to be fields; no complete(e,f)
multiset, exact number of field factors or finer field types are asserted.

The domain includes every delta=3^(3r)u with integer r>=1 and every3-adicunitu,
the parameters required for the S2 branch. It also includes positive valuations
not divisible by3. There is no rationality, positivity or primitivity condition
on delta beyond the displayed local hypotheses.

##### Proof

Fix any allowed delta and write m=v(delta), a positive integer. In particular
delta and delta-1 are nonzero. Direct differentiation gives

    F_delta'(T)=105T^4(T-1)^2.

Only0 and1 could be repeated roots. However F_delta(0)=delta-1!=0 and
F_delta(1)=delta!=0. Thus F_delta is separable over Q3.

The invertible coordinate substitution T=1+S gives the exact identity

    H_delta(S)=F_delta(1+S)
      =delta+35S^3+105S^4+126S^5+70S^6+15S^7.

This follows by the binomial theorem; alternatively its derivative is
105S^2(1+S)^4 and its value at0 is delta. Since characteristic is zero,
the derivative and constant coefficient identify the same polynomial.

Divide by the nonzero leading coefficient15. This makes H_delta/15 monic
without changing roots or the ideal over Q3. Its nonzero coefficient points,
with ascending powers as horizontal coordinate, are exactly

    (0,m-1), (3,-1), (4,0), (5,1), (6,-1), (7,0).

The complete lower convex hull has vertices

    (0,m-1), (3,-1), (6,-1), (7,0).

Indeed successive slopes are -m/3,0,1, strictly increasing because m>0.
The only omitted finite points (4,0),(5,1) lie strictly above the horizontal
segment at height-1. No finite coefficient point occurs between0 and3 or
between6 and7. These observations verify the full hull for every positive
integer m; no statement about the unit part of delta was used.

The complete-field Newton polygon theorem now gives precisely3 roots of
valuation m/3, precisely3 of valuation0 and precisely1 of valuation-1.
For each group the monic product over its roots has coefficients in Q3.
Denote the resulting factors by q+,q0 and q-, respectively. Thus

    H_delta/15=q+ q0 q-,
    deg(q+)=deg(q0)=3, deg(q-)=1.

The valuation groups are distinct and exhaust all seven roots. Therefore
the factors have disjoint root sets and are pairwise coprime. Each is
squarefree by separability already proved. Polynomial CRT gives

    Q3[S]/(H_delta) ≅ Q3[S]/(q-) × Q3[S]/(q0) × Q3[S]/(q+).

The linear quotient is Q3; the other two are separable algebras of dimension3.
The substitution S=T-1 identifies the left side with A_delta. Each nonconstant
q has at least one irreducible factor, and none is shared with another q.
Consequently there are at least three distinct irreducible factors in total.
This proves every part of the statement for the initially arbitrary delta.

##### Standard dependencies and limits

Milne, Algebraic Number Theory v3.08, Proposition7.44, pp125–126, gives both
root counts and base-field factor descent for a MONIC polynomial over a
complete discretely valued characteristic-zero field. Its descending-index
convention has root valuation equal to slope; reflecting the horizontal axis
gives the negative slope used above. Q3 meets all hypotheses. The uniqueness
of the extended valuation is Theorem7.38/Corollary7.40; CRT is Theorem1.14.
Exact source bytes and scope are linked in sources.md.

No repeated mod3 factor is used to infer irreducibility. An integer slope
does not prove a cubic block irreducible or unramified, and neither assertion
is needed. Three blocks mean at least three fields, not exactly three; repeated
isomorphic Q3 components still count separately. The source S2 classification
is finer and is not reproduced by this proof. No field-list completeness or
global irreducibility assumption enters this local argument.

### Sources

#### T106 — primary-source facts and scope

Checked: 2026-09-09. Source-only record for T106/P25's E1 working-proof target;
the new proof and its corollary were not reviewed here. No independent second
proof or E3 claim is supplied by this record.

##### 1. Target versus archival scope

The new target concerns every nonzero delta in Q3 with v3(delta)>0, for
phi(T)=15T^7-35T^6+21T^5 and P_delta(T)=phi(T)-1+delta. It asks for a separable
algebra Q3 x D0 x D+, where D0 and D+ each have dimension 3. In S=T-1 the
target root-valuation groups are -1, 0, v3(delta)/3, with counts 1, 3, 3.
These are **blocks, not necessarily irreducible cubic factors**.

Dahmen–Siksek's S2 classification covers only the subfamily
delta=3^(3r)u, r>=1, u in Z3*. It does not assert the proposed classification
for every nonzero delta in 3Z3, whose valuation need not be divisible by 3.
The broader three-block statement must be established in the new proof.

##### 2. Dahmen–Siksek: exact local parameter and source assertion

Sander R. Dahmen and Samir Siksek, *On the generalized Fermat equation
x^5+y^3=z^7*, July 2024, 28-page author working paper:
<https://few.vu.nl/~sdn249/GFE357.pdf>.
Live bytes checked during T106 source planning match the unchanged archive
`artifacts/m2/t103-putz-357-source-v1/GFE357.pdf`, SHA-256
`8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`.
Printed and one-based PDF page numbers coincide. No journal status is asserted.

- Section 3, equation (4), p.4: x,y,z in Z_p, xyz!=0, local primitivity,
  x^5+y^3=z^7. Primitivity means the generated ideal is Z_p; no positivity.
  Equation (5) defines phi and K_(p,x)=Q_p[T]/(phi(T)-x^5/z^7).
- On p.5, S2 means p|y and eta=x^5/z^7. Lemma 3.1, equation (7), gives
  eta(S2)=union_{r>=1}(1+p^(3r) Z_p*).
- Proposition 3.7(iii), p.10, p=3, asserts either
  Q3 x Q3 x Q3(sqrt(3)) x Q3[T]/(T^3+3T+3), equation (25),
  or Q3 x Q3 x Q3 x Q3(sqrt(3)) x Q3(sqrt(-3)), equation (26).
  The respective local discriminants are 3^4 and 3^2.
- The p.11 S2 proof writes eta=1+3^(3r)a and shifts T=1+S. It gives
  Newton segments (0,3r)--(3,0)--(6,0)--(7,1). Its finer classification is
  reduced to a modulo 27 and r=1 versus r>=2. No conjectural condition is stated.

The source uses a **plus** sign for eta-1. In the target convention
eta=1-delta, put a=-u and delta=3^(3r)u. Thus the shifted polynomial is

    P_delta(1+S)=15S^7+70S^6+126S^5+105S^4+35S^3+delta.

Application deductions: if a local primitive triple has 3|y, the equation
forces x and z to be units. Hence delta=1-eta=y^3/z^7 and
v3(delta)=3*v3(y), so r=v3(y). Conversely, the full parameter image above is
a statement of Lemma 3.1, not a new reproduction of its proof here. Equations
(25)--(26) assert four or five field components, counting repeated Q3 copies;
that finer classification and its computational completion were not verified.

##### 3. Standard Newton, valuation and CRT source

J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author course notes,
166 PDF pages: <https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
Live primary-source verification was performed during T105 on 2026-09-09.
The relevant archived pages and hash were rechecked for this record; no new
download or modification of that archive was made:
`artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`, SHA-256
`de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
Printed page p is one-based PDF page p+2. The statements are unconditional.

| Locator, printed page | Required statement and hypotheses, paraphrased |
|---|---|
| Theorem 7.38, p.123 | K complete for a discrete nonarchimedean absolute value; L/K finite separable. There is a unique extended discrete absolute value, L is complete, and abs_L(b)=abs_K(Norm(b))^(1/[L:K]). |
| Corollary 7.40, p.124 | For the same K, the extension is unique on any separable algebraic extension, possibly infinite; it need not be discrete or complete. |
| Proposition 7.44, statement/setup p.125, proof pp.125--126 | Additionally char(K)=0. For monic f=a0*T^n+a1*T^(n-1)+...+an, a0=1, plot (i,ord(ai)). A segment of width ni and slope si gives ni roots of valuation si, counting multiplicity; their monic product belongs to K[T]. |
| Theorem 1.14, p.20 | For pairwise comaximal ideals I_i in a commutative ring R, intersection I_i=product I_i, and R/(product I_i) is isomorphic to product R/I_i. |

Application cautions, not extra source theorems:

- Q3 satisfies the field hypotheses. Characteristic zero makes its finite
  extensions separable, but does not make every polynomial squarefree.
  Polynomial separability must be checked before describing the quotient as
  a product of separable fields or algebras.
- Milne's coefficients run in **descending** order. For
  G(S)=sum c_j*S^j=P_delta(1+S), apply 7.44 to G/15. Its points are
  (7-j,v3(c_j)-1), with zero coefficients omitted. Consequently Milne's slopes
  are the negatives of the usual ascending-power slopes. G/15 need not have
  integral coefficients: 7.44 requires coefficients in K, not its valuation ring.
- Scalar normalization and invertible translation preserve the quotient
  algebra and the number of irreducible factors. The listed valuations concern
  S=T-1, not T. Distinct valuation blocks are coprime; CRT then gives the block
  decomposition. A degree-three block can split further. Neither n=ef nor the
  denominator/degree irreducibility argument from T105 is needed for this target.

##### 4. Verification boundary

The required primary-source locators, hypotheses and sign conventions are
accessible; the remaining obligation is the new universal argument and its
semantic review. No finer local classification, seven-field list completeness,
global reducible-case exclusion or unconditional search pruning is certified.
Only this new source record was created; no historical artifact or operational
state was edited.

<a id="s107"></a>

## 107. Good prime unramified

Statements and finite conclusions

**C73.** For every prime p outside {3,5,7}, with v_p(p)=1, and every x,y,z in Z_p with xyz!=0, min(v_p(x),v_p(y),v_p(z))=0 and x^5+y^3=z^7, the polynomial F(T)=15T^7-35T^6+21T^5-x^5/z^7 is separable and Q_p[T]/(F) is a finite product of unramified field extensions of Q_p.

**C74.** For every signed triple x,y,z of nonzero integers with gcd(x,y,z)=1 and x^5+y^3=z^7, let K=Q[T]/(15T^7-35T^6+21T^5-x^5/z^7), and let O_K be the integral closure of Z in K. Then K is a separable commutative Q-algebra of dimension 7, K tensor_Q R is isomorphic to R x C^3 (total embedding signature (1,3)), and disc(O_K)=-3^a*5^b*7^c for some nonnegative integers a,b,c.

### Statement and proof

#### T107 — all good primes, all primitive local solutions

Root-authored working proof, 2026-09-09. Target E1 with independent semantic
review; no independent second proof or formal proof is claimed.

##### Exact statement

For every prime p outside{3,5,7}, let v be the additive valuation of Q_p
normalized by v(p)=1. For every x,y,z in Z_p satisfying

    xyz!=0, min(v(x),v(y),v(z))=0, x^5+y^3=z^7,

put eta=x^5/z^7 and F(T)=phi(T)-eta, where
phi(T)=15T^7-35T^6+21T^5. Then F is separable and Q_p[T]/(F) is a finite
product of unramified field extensions of Q_p. This includes p=2 and every
allowed unit parameter. No global solution, field irreducibility, fixed factor
degrees, or membership in a seven-field list is assumed.

##### Standard lifting mechanism

Write k=F_p. Any finite list of nonzero polynomials over k has all its roots in some
finite extension k'/k. There exists a finite unramified extension L/Q_p with
residue field k'. Its valuation ring O_L is a complete DVR. Every simple
root in k' of the reduction of P in O_L[T] lifts to a root of P in O_L;
different residue roots have different lifts. P need not be monic.

We will use one such L in each case, chosen to split ALL residual polynomials
of that case simultaneously. If all seven distinct roots of F lie in L,
every irreducible factor defines a field Q_p-isomorphic to a subfield Q_p(t)
of L. Such subextensions are unramified. This suffices; the root t itself
need not be integral. Polynomial CRT then gives the asserted product.
The standard results and their full hypotheses are sourced in sources.md.

##### Separability and exhaustive local cases

The equation and xyz!=0 imply eta!=0 and1-eta=y^3/z^7!=0. Since

    F'(T)=105T^4(T-1)^2, F(0)=-eta, F(1)=1-eta,

neither possible repeated root occurs in characteristic zero. Thus F has
seven distinct roots in an algebraic closure.

If p divides two of x,y,z, reduction of the equation forces p to divide the
third, contrary to min(v(x),v(y),v(z))=0. Hence at most one is divisible byp.
Exactly one of the following four cases holds. The constants15,21,35 and105
are units because p is outside{3,5,7}.

###### S0: x,y,z are units

Here eta and1-eta are units. The reduction of F has degree7. Its derivative
is105T^4(T-1)^2. A common root of the reduction and its derivative could
only be0 or1, but the values there are-eta and1-eta, both nonzero in k.
Thus its reduction is separable of degree7. In a finite residue splitting
field it has seven simple roots, and all seven lift into a finite unramified
L. This proves the required assertion in this case. For p=2 this case
cannot occur, because three unit bases would give1+1=1 in F2; it is not
silently used as a nonempty parameter case there.

###### S1: p divides x

Let r=v(x)>=1. Then y,z are units, and

    eta=p^(5r)u, u=(x/p^r)^5/z^7 in Z_p^*.

The unscaled reduction is T^5 Q(T), with

    Q(T)=15T^2-35T+21.

Q has degree2 and Q(0)=21,Q(1)=1 are nonzero modulo p. Every root of Q
is therefore neither0 nor1, so the derivative105T^4(T-1)^2 of T^5 Q
is nonzero there. Consequently Q has two distinct roots in its splitting
field, both simple roots of the reduction of F. They lift to two UNIT
roots of F in O_L.

To obtain the remaining roots, set

    X(V)=p^(-5r) F(p^r V)
      =15p^(2r)V^7-35p^r V^6+21V^5-u.

This polynomial has integral coefficients, although its leading coefficient
is not a unit. Its reduction is21V^5-u, degree5, with nonzero constant term.
Its derivative105V^4 is nonzero at every root. Its five simple residue roots
lift to five distinct units v_i in O_L. Then t_i=p^r v_i are roots of F
of valuation r. They are distinct from the two unit roots. Choosing the
residue field to split both Q and21V^5-u supplies all2+5=7 roots in one L.

###### S2: p divides y

Let r=v(y)>=1. Now x,z are units, and

    delta=1-eta=y^3/z^7=p^(3r)u,
    u=(y/p^r)^3/z^7 in Z_p^*.

The exact translation T=1+S gives

    H(S)=F(1+S)=delta+S^3 R(S),
    R(S)=15S^4+70S^3+126S^2+105S+35.

The reduction is S^3 R(S), of degree7. R has degree4 and
R(0)=35,R(-1)=1, nonzero modulo p. The derivative of H is
105S^2(1+S)^4. Thus every residue root of R is a simple root of the
reduction of H. Its four distinct roots lift to four UNIT roots s_i of H.

For the remaining three, use the integral polynomial

    Y(V)=p^(-3r) H(p^r V)
      =u+35V^3+105p^r V^4+126p^(2r)V^5
        +70p^(3r)V^6+15p^(4r)V^7.

Its reduction u+35V^3 has three distinct nonzero roots because its derivative
105V^2 is nonzero at any root. Lift those three roots to units v_j in O_L.
Then p^r v_j are three roots of H of valuation r, distinct from the four
unit roots. A single finite residue field splitting R and u+35V^3, followed
by the unramified lift, gives all4+3=7 roots of H in L. Translating back
gives all seven distinct roots of F in the same L.

###### S3: p divides z

Let r=v(z)>=1. Since x,y are units,

    eta=p^(-7r)u, u=x^5/(z/p^r)^7 in Z_p^*.

Use the integral polynomial

    Z(V)=p^(7r) F(p^(-r)V)
      =15V^7-35p^r V^6+21p^(2r)V^5-u.

Its reduction15V^7-u has degree7, all roots nonzero, and derivative105V^6
nonzero at each root. All seven simple roots lift to distinct units v_i
in a finite unramified L. The elements p^(-r)v_i then give all seven roots
of F in L. Their negative valuation does not prevent L from being
unramified: ramification is a property of the field extension, not of the
integrality of a particular generator.

##### Exhaustion and scope

In every case we have constructed seven distinct roots in a finite unramified
extension. No other root or field factor is missing, since F has degree7.
The mechanism at the start proves all its field factors unramified and CRT
gives the required algebra product. The prime and local triple were arbitrary;
this proves the full statement, not a finite-prime specialization.

The proof uses no Newton polygon, denominator-based irreducibility argument,
global field-list hypothesis or classification of finer local field types.
It does not claim the same residue splitting field works for every p or unit.
The appropriate finite unramified extension may depend on the input. This is
an explicit proof of the unramifiedness content of source Proposition3.3,
not a reproduction of all its finer local classifications.

### Global corollary

#### T107 — global discriminant support and total signature, without a field-list hypothesis

##### Exact statement

For every signed triple x,y,z of nonzero integers with gcd(x,y,z)=1 and
x^5+y^3=z^7, set eta=x^5/z^7 and

    K=Q[T]/(15T^7-35T^6+21T^5-eta).

K is a separable commutative Q-algebra of dimension7 with total signature(1,3):
K tensor_Q R is isomorphic to R x C x C x C. Let O_K be the integral closure
of Z in K. Its trace-form discriminant is a nonzero integer of the form

    disc(O_K)=-3^a*5^b*7^c, for some integers a,b,c>=0.

No global irreducibility, seven-field membership, bound on a,b,c, or finite
enumeration is asserted. K and O_K may be products; this is their maximal-order
discriminant, not the discriminant of the displayed nonmonic polynomial.

##### Proof of support

The nonzero integer equation gives eta!=0,1, so the derivative argument in
the local proof also proves separability over Q. Factorization and CRT give
K=product_i K_i with K_i number fields and total degree7.

For every prime p, the integer triple maps into Z_p^3. If all three valuations
were positive, p would divide gcd(x,y,z). Thus it is locally primitive. The
proved local lemma applies at EVERY p outside{3,5,7} and shows that
K tensor Q_p is a product of unramified extensions. Tensoring the global
field decomposition and the standard completion decomposition identifies
these factors with all (K_i)_P for P over p. Completion preserves ramification
indices and residue fields. Therefore every such p is unramified in each K_i.

The ring O_K equals product_i O_(K_i). Integrality implies integrality of each
coordinate by projection. Conversely, if each coordinate is integral, the
product of its finitely many monic annihilating polynomials annihilates the
whole tuple, proving the converse. Hence O_K is free of rank7 over Z.
The trace form is block diagonal in the product of integral bases, so

    disc(O_K)=product_i disc(O_(K_i)).

For number fields, a rational prime divides the maximal-order discriminant
if and only if it ramifies. Thus no prime outside{3,5,7} divides any factor,
and none divides disc(O_K). It is a nonzero integer because K is separable.
Its absolute value consequently equals3^a*5^b*7^c for some a,b,c>=0.
The standard completion, discriminant and product results are sourced in
sources.md; the number-field criterion is applied globally, not with Q_p
silently substituted as its Dedekind base.

##### Proof of signature and sign

On the real line phi'(t)=105t^4(t-1)^2 is nonnegative and vanishes only
at0 and1. For any a<b it is strictly positive on a nonempty subinterval of
(a,b), so its integral is positive and phi(b)>phi(a). Thus phi is strictly
increasing. Its leading term15t^7 gives limits-infinity and+infinity at the
two ends of the real line. For the real rational eta there is exactly one
real root of phi(t)-eta. Separability gives six other distinct roots in
three nonreal conjugate pairs. Real polynomial factorization and CRT give

    K tensor R ≅ R × C^3.

For the real algebra R the trace pairing has matrix[1]. For C regarded as
a real algebra, the basis1,i gives trace-pairing matrix diag(2,-2), because
Tr_(C/R)(1)=2, Tr(i)=0 and Tr(i^2)=-2. On R x C^3 the full trace determinant
in the product basis is1*(-4)^3<0. Changing to the real image of an integral
basis multiplies this determinant by a nonzero real square. Hence disc(O_K)
is negative, proving the asserted sign and completing the statement.
The real symmetric trace form has signature(4,3); this is distinct from
the algebra's total embedding signature(1,3) stated above.

##### Dependencies and limitations

The local lemma in statement-and-proof.md and the named standard algebraic
number theory results are the only arithmetic inputs. C68, C70 and C72 are
NOT dependencies; their conditional conclusions are not used to establish
their own field-list assumption. The source's restricted exponent sets in
Lemma4.1(ii) need additional bad-prime analysis and are not inferred here.
This removes a support/signature prerequisite to enumeration, not enumeration
itself or any primitive Beal solution. The Beal substitution x=B,y=A,z=C
retains the exact same conclusion for its associated degree7 algebra.

### Sources

#### T107 — primary-source bridges and scope

Checked: 2026-09-09. Source-only record for T107/D236/P26, whose target is an
E1 working argument. The new proof, global corollary and boundary controls
were not reviewed here. This record supplies no independent second proof.

##### 1. Source identity and preserved bytes

- Sander R. Dahmen and Samir Siksek, *On the generalized Fermat equation
  x^5+y^3=z^7*, July 2024, 28-page author working paper:
  <https://few.vu.nl/~sdn249/GFE357.pdf>.
  Archive: `artifacts/m2/t103-putz-357-source-v1/GFE357.pdf`, SHA-256
  `8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`.
  The author PDF was checked live during T107 source planning; these archived
  bytes also matched the live author copy earlier in this session. Printed
  and one-based PDF page numbers coincide. No journal status is asserted.
- J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author course notes,
  166 PDF pages: <https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
  Archive: `artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`,
  SHA-256 `de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
  Live bytes matched this hash during T107 source planning. Printed page p is
  one-based PDF page p+2. The cited standard statements are unconditional.

No new source download was saved and neither archive was modified.

##### 2. Exact Dahmen–Siksek scope

Section 3, equation (4), p.4, uses a finite prime p and local triples satisfying

    x,y,z in Z_p; xyz!=0; (x,y,z)=Z_p; x^5+y^3=z^7.

The primitivity condition means that at least one coordinate is a unit, not
that all three are units. There is no positivity assumption. Equation (5)
defines phi(T)=15T^7-35T^6+21T^5 and
K_(p,x)=Q_p[T]/(phi(T)-eta), with eta=x^5/z^7.

Proposition 3.3, statement p.6 and proof pp.6–7, assumes p not in {3,5,7}.
Its final assertion is that K_(p,x) is unramified in every case. For this
product algebra, the assertion means that each field component is unramified.
It covers all four branches S0 (all coordinates units), S1 (p|x), S2 (p|y),
and S3 (p|z), defined on p.5. In particular p=2 is included; its S0 branch is
empty. No global irreducibility or seven-field membership is assumed.
The finer isomorphism classifications in the proposition are not T107's target
and were not independently reproduced. No conjectural condition is stated.

For global comparison, Section 4, equation (28), p.11 uses signed nonzero
primitive integer triples. Lemma 4.1(i) states the total real decomposition
R x C x C x C. Its part (ii) asserts specific finite sets of discriminant
exponents. T107 does **not** import those finite sets: its new target is only
Disc(O_K)=-3^a*5^b*7^c for some integers a,b,c>=0, after proving the total
signature (1,3). K is allowed to be a product of number fields. The new
monotonicity and real trace-form sign arguments remain proof obligations.

##### 3. Standard bridges in Milne

| Locator, printed page | Exact relevant content and full hypotheses, paraphrased |
|---|---|
| Proposition 7.31, p.120; setup p.119 | A complete DVR A with maximal ideal (pi), f in A[T], and a simple root of the reduction modulo pi. There is exactly one root in A reducing to that residue root. No monicity hypothesis; uniqueness is within the residue class. |
| Theorem 7.38, p.123; Corollary 7.42, p.124 | K complete for a discrete nonarchimedean absolute value, L/K finite separable: the absolute value extends uniquely, remains discrete, and L is complete. Also [L:K]=e*f; unramifiedness f=[L:K] is equivalent to e=1 here. Completeness justifies 7.31 in valuation rings of finite extensions of Q_p. |
| Proposition 7.50, pp.127–128 | K complete discretely valued, with K and its residue field k perfect; L/K algebraic, with residue field l. Finite unramified intermediate extensions correspond bijectively to finite intermediate residue extensions in l/k, compatibly with inclusions. |
| Corollary 7.52, pp.128–129; Example 7.54, p.129 | Under the same perfectness assumptions, the residue field of K^al is k^al, and finite L/K is unramified iff L is contained in K^un. For a characteristic-zero local field with residue field of size q, each degree m has an unramified extension with residue field of size q^m, unique up to K-isomorphism. |
| Proposition 8.2, p.136 | For a field K with an archimedean or discrete nonarchimedean absolute value and a finite separable L/K, L tensor_K K_hat is the product of the completions of L for all extended absolute values. No monogenic maximal-order hypothesis. |
| Completion discussion and Lemma 7.25, p.116; equation (13), p.66 | Discrete valuations retain their value group under completion, and A/m^n maps isomorphically to A_hat/m_hat^n. For a prime P above p, ord_P restricted to the base field equals e(P/p)*ord_p. Thus completion preserves the relevant ramification index and residue field. |
| Theorem 3.35, p.60; proof pp.60–62 | L/K finite extension of number fields, A a Dedekind domain in K with fraction field K, B its integral closure in L, B free over A: p ramifies iff p divides disc(B/A). For A=Z and B=O_L the freeness hypothesis holds. |
| Trace/discriminant definitions, pp.31,33; Lemma 3.37, pp.60–61; Corollary 8.4, p.136 | Tr is the trace of multiplication and disc is the determinant of its pairing. For rings B_i containing A and finite free over A, disc((product B_i)/A)=product disc(B_i/A). Under the hypotheses of 8.2, traces over the completed factors sum to the global trace. |

Application deductions, not additional quoted source assertions:

- For Q_p, characteristic zero and the finite residue field satisfy the
  perfectness assumptions. A finite residue splitting field can therefore be
  realized as the residue field of one finite unramified extension. The target
  integral polynomial to which Hensel is applied need not be monic, and its
  degree may drop after reduction; each lifted residue root must still be simple.
- Corollary 7.52 implies that finite subextensions of an unramified extension
  are unramified, without requiring an additional Galois hypothesis.
- Theorem 3.35 is stated for number fields, not directly for base Q_p. Use
  8.2 and the completion facts to pass from the local fields back to global
  prime ramification, then apply 3.35 over Z.
- For K=product L_i, its maximal order is product O_(L_i): integrality is
  coordinatewise. Lemma 3.37 then applies with A=Z. It concerns maximal-order
  discriminants here, not the discriminant of phi(T)-eta or of an arbitrary
  nonmaximal order. Separable degree-seven quotient and the product
  decomposition must be justified before making this application.

##### 4. Bounded Eisenstein reference for the predeclared falsifier

Milne, Proposition 3.53, p.66: A a Dedekind domain with fraction field K,
p a nonzero prime ideal, f=T^m+a1*T^(m-1)+...+am in A[T], with
ord_p(ai)>0 for 1<=i<m and ord_p(am)=1. Then f is irreducible over K and p
is totally ramified in K(alpha) for a root alpha, with ramification index m.
This is the standard criterion available for T107's predeclared polynomial
U^7-42U^2+70U-30 at p=2. The witness equality, reciprocal transformation and
coefficient conditions must be checked in the boundary control; that control
was not reviewed here.

##### 5. Verification boundary

No required source-access gap remains. Source identification does not verify
the new four-case root construction, complete root count, global transfer or
real-sign argument. No finite exponent set, finer local type, seven-field
enumeration, conditional C70/C72 bootstrap, or unconditional search pruning
is certified by this record. Only this new source file was created; no
operational state or other project file was changed.

<a id="s108"></a>

## 108. 2adic exact profile

Statements and finite conclusions

**C75.** For every x,y,z in Z2 with xyz!=0, min(v2(x),v2(y),v2(z))=0, v2(2)=1 and x^5+y^3=z^7, put F(T)=15T^7-35T^6+21T^5-x^5/z^7. Let U_d denote the unramified degree d extension of Q2 up to Q2-isomorphism, U_1=Q2. Then F is separable and Q2[T]/(F) is isomorphic to U_1 x U_2 x U_4 if v2(z)=0, and to U_1 x U_3 x U_3 if v2(z)>0. These are complete products of three distinct field factors, all e=1 and with exact residue degrees (1,2,4) or (1,3,3); F has exactly one Q2 root.

**C76.** For every signed triple x,y,z of nonzero integers with gcd(x,y,z)=1 and x^5+y^3=z^7, let K=Q[T]/(15T^7-35T^6+21T^5-x^5/z^7). K is a product of number fields whose sorted degree multiset over Q belongs to {(7),(1,6),(2,5),(3,4),(1,2,4)} if z is odd, and to {(7),(1,6),(3,4)} if z is even.

### Statement and proof

#### T108 — complete 2-adic profile for every primitive local solution

Root-authored working proof, 2026-09-09. Target E1 with independent semantic
review, not an independent second proof or formalization.

##### Exact statement

Normalize v2 on Q2 by v2(2)=1. For EVERY x,y,z in Z2 satisfying

    xyz!=0, min(v2(x),v2(y),v2(z))=0, x^5+y^3=z^7,

set eta=x^5/z^7, phi(T)=15T^7-35T^6+21T^5, and F=phi-eta.
Write U_d for the unique unramified degree d extension of Q2, up to
Q2-isomorphism, with U_1=Q2. Then F is separable and

    Q2[T]/(F) ≅ U_1 x U_2 x U_4, if v2(z)=0;
    Q2[T]/(F) ≅ U_1 x U_3 x U_3, if v2(z)>0.

These are COMPLETE field products. In the second line there are two
distinct irreducible cubic factors, with isomorphic abstract root fields.
All ramification indices are 1; residue degrees are exactly the displayed
degrees. In both cases F has exactly three irreducible factors and exactly
one root in Q2. No global solution, global irreducibility, field-list
membership, or conjectural premise is assumed.

##### Simple residue root of full degree gives the exact local field

Let P(V) be ANY polynomial in Z2[V]. Suppose g in F2[V] is a monic
irreducible factor of its reduction, of positive degree d, and occurs with
multiplicity one. Choose a root alpha of g in F_(2^d). The finite field
is perfect, so alpha is a simple root of the reduction of P.

Realize F_(2^d) as the residue field of the finite unramified extension
U_d/Q2. Its valuation ring is complete. Simple-root Hensel lifting gives
beta in O_(U_d), reducing to alpha, with P(beta)=0. P need not be monic,
and its degree may drop on reduction. Write L=Q2(beta), a subfield of U_d.
The valuation ring of L is the intersection with O_(U_d), and its residue
field injects into F_(2^d). Since beta is integral, this image contains
alpha and therefore F2(alpha)=F_(2^d). Its residue degree f is at least d.
For finite extensions of Q2 the degree equals e*f, so

    d <= f <= [L:Q2] <= [U_d:Q2] = d.

Consequently L=U_d and [L:Q2]=d, with e=1 and f=d.
This proves an exact degree, not merely the existence of an unramified
field containing beta. The cited standard facts are identified in sources.md.

We also need to distinguish minimal polynomials, not just abstract fields.
Let m_beta be the monic minimal polynomial over Q2. All its conjugate roots
are integral: the unique extended 2-adic absolute value is invariant under
Q2-embeddings. Its coefficients, elementary symmetric polynomials in those
roots, lie in Z2. Thus its reduction is monic of degree d and vanishes at
alpha. The monic minimal polynomial of alpha is g of the same degree, so

    reduction(m_beta)=g.

Different g therefore give different irreducible factors of P. Also,
Q2-conjugate roots have the same valuation, so groups of different valuations
cannot belong to the same irreducible factor. Finally, replacing a root beta
by a*beta+b with a,b in Q2 and a!=0 preserves its generated field and gives
a bijection on irreducible factors under that fixed affine change of variable.

##### Explicit irreducibilities over F2

Use the monic polynomials

    l=V+1, q=V^2+V+1,
    a=V^4+V^3+V^2+V+1, b=V^4+V+1,
    c=V^3+V+1, d=V^3+V^2+1.

l is irreducible of degree 1. Each of q,a,b,c,d takes the value 1 at
both 0 and 1. This proves irreducibility for q and the cubics c,d, since
a reducible quadratic or cubic has a linear factor. For a quartic with no
linear factor, reducibility would require an irreducible quadratic factor.
The only monic irreducible quadratic over F2 is q: a monic quadratic with
no root has constant 1, and evaluating at 1 forces its middle coefficient 1.
Using V^2=V+1 modulo q gives V^3=1 and V^4=V, and hence

    a mod q = V+1,     b mod q = 1.

Neither quartic is divisible by q, completing their irreducibility proofs.
Direct multiplication in F2[V] gives

    V^5+1=l*a,    V^3+1=l*q,    V^7+1=l*c*d.

All displayed factors in each product are distinct. Alternatively the
derivative of V^n+1, n=3,5,7, is V^(n-1), which is nonzero at every root.
Every root of these factors is nonzero.

##### Exhaustive cases and exact factors

The accepted C73 proof supplies separability and its primitive local case
split: eta!=0,1 and F'=105T^4(T-1)^2; at most one of x,y,z is even.
At least one is even, since all three odd would give 1+1=1 modulo2.
Thus exactly one of S1 (x even), S2 (y even), S3 (z even) occurs.
We restate its scalings below and refine the root-field degrees. No fixed
seven-field arithmetic table or conditional exclusion is used.

###### S1: x even, y and z units

Write r=v2(x)>=1 and eta=2^(5r)u, with
u=(x/2^r)^5/z^7 in Z2^*. The reduction of F is

    T^5 (T^2+T+1) = T^5 q(T).

q occurs simply: its roots are neither 0 nor 1, whereas the derivative
of the reduction of F is T^4(T+1)^2. The lifting lemma gives one unit
root generating U_2 and thus an irreducible quadratic factor of F.

To find every remaining factor, use the integral polynomial

    X(V)=2^(-5r) F(2^r V)
        =15*2^(2r)V^7-35*2^r V^6+21V^5-u.

Its reduction is V^5+1=l*a, because every 2-adic unit reduces to 1.
The lifting lemma gives distinct irreducible factors of X of degrees 1
and 4, with unit roots generating U_1 and U_4. Scaling back gives two
distinct irreducible factors of F of the same degrees, with roots of
valuation r. They are distinct from its unit-root quadratic. The degrees
2+1+4=7 exhaust F. Its field product is U_1 x U_2 x U_4.

###### S2: y even, x and z units

Write r=v2(y)>=1 and delta=1-eta=2^(3r)u, with
u=(y/2^r)^3/z^7 in Z2^*. Let S=T-1. The exact shift is

    H(S)=F(1+S)=delta+S^3 R(S),
    R(S)=15S^4+70S^3+126S^2+105S+35.

Its reduction is S^3 b(S). The irreducible quartic b is a simple factor:
its roots avoid 0,1 and the derivative of the reduction is S^2(S+1)^4.
The lifting lemma gives an irreducible degree4 factor with unit S-roots
generating U_4. The other transformed polynomial is integral:

    Y(V)=2^(-3r) H(2^r V)
        =u+35V^3+105*2^r V^4+126*2^(2r)V^5
          +70*2^(3r)V^6+15*2^(4r)V^7.

Its reduction is V^3+1=l*q. The lemma gives distinct factors of degrees
1 and 2 with unit V-roots generating U_1 and U_2. Scaling back gives
S-roots of valuation r, so these factors are distinct from the degree4
unit S-root factor. Their degrees 4+1+2=7 exhaust H. Translating back
preserves the factors and fields, proving U_1 x U_2 x U_4 for F.

###### S3: z even, x and y units

Write r=v2(z)>=1 and eta=2^(-7r)u, where
u=x^5/(z/2^r)^7 in Z2^*. The integral polynomial

    Z(V)=2^(7r) F(2^(-r)V)
        =15V^7-35*2^r V^6+21*2^(2r)V^5-u

reduces to V^7+1=l*c*d. The lemma gives THREE DISTINCT irreducible
factors of Z, degrees 1,3,3, whose root fields are U_1,U_3,U_3. The
cubics are different because their monic minimal polynomials reduce to
the different polynomials c and d. Their abstract fields being isomorphic
does not identify the factors or delete either summand. Degree 1+3+3=7
exhausts Z. Scaling back preserves the entire field product for F.

##### Completion and interpretation

In each branch, we have three distinct irreducible factors whose degrees
sum to 7. Separability and polynomial CRT prove exactly the stated products;
there is no omitted factor or extra multiplicity. Each field is unramified
with e=1 and f equal to its degree. Exactly one factor is linear, so there
is exactly one Q2 root, without any conclusion about a rational root.
S1 and S2 are precisely the unit-z case; S3 is the even-z case.

The argument uses only r>=1 and reduction(u)=1, so it covers every allowed
valuation and unit parameter. The proof is not inferred from computations
for finitely many r or units. It reproduces the full unramified algebra
types of source Corollary 3.4; no novelty or global enumeration is asserted.

### Global corollary

#### T108 — necessary global degree partitions from the 2-adic profile

##### Exact statement

For EVERY signed triple of nonzero integers x,y,z with gcd(x,y,z)=1 and
x^5+y^3=z^7, set K=Q[T]/(15T^7-35T^6+21T^5-x^5/z^7). Write the
separable algebra as a product of number fields K_i. The sorted multiset
of their degrees over Q necessarily belongs to the following sets:

    z odd:  {(7),(1,6),(2,5),(3,4),(1,2,4)};
    z even: {(7),(1,6),(3,4)}.

No listed possibility is asserted to occur for a solution. K need not
be a field; rational roots and a product of degrees (1,2,4) in the odd
case are not excluded. No membership in a seven-field list is assumed.

##### Completion gives regrouping, not equality of degree lists

C74 proves K is separable of dimension7, with total embedding signature
(1,3). The integer triple is primitive over Z2, so the proved T108 local
profile applies. Write its three distinct field factors as E_1,E_2,E_3,
with degrees (1,2,4) for z odd and (1,3,3) for z even. The two degree3
factors in the latter case are separately indexed, despite being isomorphic.

For each global component, the completion decomposition gives

    K_i tensor_Q Q2 = product_(P over 2) (K_i)_P,
    [K_i:Q] = sum_(P over 2) [(K_i)_P:Q2].

The tensor dimension identity is also immediate from a Q-basis of K_i.
Each component contributes at least one local field. Tensoring all
components yields exactly E_1 x E_2 x E_3. Product decompositions into
fields are unique up to permutation: the field summands are the primitive
nonzero idempotents, and a field has no idempotents except 0 and 1.
Thus the local index set {1,2,3} is partitioned into nonempty blocks,
one block per global component. Each global degree is the sum of the
local degrees in its block. This argument retains multiplicities even for
isomorphic fields; it does not match summands by isomorphism type alone.

There are exactly five set partitions of three indexed elements: one
block; singleton1 plus pair23; singleton2 plus pair13; singleton3 plus
pair12; and three singleton blocks. Their sorted degree sums are:

| Local degrees | All distinct degree regroupings |
|---|---|
| (1,2,4) | (7), (1,6), (2,5), (3,4), (1,2,4) |
| (1,3,3) | (7), (1,6), (3,4), (1,3,3) |

The two singleton cubic choices in the second row give the same sorted
pair (3,4); they remain two indexed partitions before removing duplicates.

##### Signature removes exactly the three-odd-degree candidate

For a number field L, [L:Q]=r_L+2*s_L, where r_L counts real embeddings
and s_L counts complex conjugate pairs. Every odd-degree field therefore
has at least one real embedding. For K=product K_i these counts add.
C74 gives exactly one real embedding in total, so at most one global
component can have odd degree. The candidate (1,3,3) has three odd-degree
components and is impossible. All other displayed candidates have exactly
one odd-degree component; this particular obstruction removes none of them.
This proves the two asserted necessary sets, not their sufficiency.

##### Dependencies and boundary

The arithmetic inputs are the new complete local profile and C74/E1 total
signature. The completion theorem and basic real-embedding count are sourced
in sources.md. No C68 field-list computation or conditional C70/C72 exclusion
is used. The source's stronger Lemma4.1(iii) omits the partition (1,2,4),
but its proof explicitly uses Proposition3.5 at p=7. This new argument has
not reproduced that extra premise and does NOT inherit its conclusion.

Exactly one Q2 root implies at most one rational root, not the existence
of one or its absence. In particular an irreducible global degree7 field
can have a degree1 completion at2; the local profile does not contradict
the candidate (7). The present constraints do not determine bad-prime
discriminant exponents, enumerate fields or exclude a primitive Beal
solution. Substituting x=B,y=A,z=C gives the same necessary partitions for
the associated algebra of any positive primitive A^3+B^5=C^7 solution.

### Sources

#### T108 — exact 2-adic profile: primary sources and boundaries

Checked: 2026-09-09. Source-side GO: the requested standard bridges are
available. This record is not a review of the new proof or its finite F2
calculations, and does not accept a source theorem by transfer. Target E1
only; no independent second proof, E3 claim or seven-field hypothesis.

##### 1. Primary sources and fixed bytes

Sander R. Dahmen and Samir Siksek, *On the generalized Fermat equation
x^5+y^3=z^7*, July 2024, 28-page author working paper:
<https://few.vu.nl/~sdn249/GFE357.pdf>.
Preserved PDF: `artifacts/m2/t103-putz-357-source-v1/GFE357.pdf`, SHA-256
`8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`.
Printed and one-based PDF pages coincide. No journal status is asserted.

J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author course notes,
166 PDF pages: <https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
Preserved PDF:
`artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`, SHA-256
`de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
Printed page p is one-based PDF page p+2.

Both current author URLs were checked live for T108, and their streamed bytes
matched these archived hashes. No fresh PDF was saved or old package edited.

##### 2. Exact archival assertions and their assumptions

Dahmen–Siksek Section 3, equation (4), p.4, requires x,y,z in Z_p,
xyz!=0, the ideal (x,y,z)=Z_p, and x^5+y^3=z^7. There is no positivity
condition. Collective primitivity initially means at least one unit, not
three units. Equations (5) and the p.5 definition give

    phi(T)=15T^7-35T^6+21T^5,
    eta=x^5/z^7,
    K_(p,x)=Q_p[T]/(phi(T)-eta).

Corollary 3.4, p.7, specializes these hypotheses to p=2. With U_d the
unramified degree-d extension of Q2 (U_1=Q2), it states

    K_(2,x) isomorphic to Q2 x U_2 x U_4, if 2 does not divide z;
    K_(2,x) isomorphic to Q2 x U_3 x U_3, if 2 divides z.

Thus the asserted complete (e,f) multisets are respectively
[(1,1),(1,2),(1,4)] and [(1,1),(1,3),(1,3)]. Repeated isomorphic field
components are counted separately. The authors derive the corollary from
Proposition 3.3, pp.6–7. No conjectural hypothesis is stated. T108 must
establish its own root lifts, finite irreducibilities and exact local degrees;
this record does not install the source factor table as an axiom.

For signed nonzero primitive integer triples, equation (28), p.11,
Lemma 4.1(iii) asserts global degree partitions (7), (1,6), (2,5), or (3,4).
Its proof explicitly invokes **Proposition 3.5, the p=7 classification on
pp.7–8**, not Corollary 3.4 alone. That additional classification is not a
dependency supplied or verified by this record. No absence of rational roots
or global seven-field membership is assumed.

##### 3. Standard bridges in Milne

All statements below are unconditional with the indicated hypotheses.

| Locator, printed page | Relevant statement and assumptions, paraphrased |
|---|---|
| Proposition 7.31, p.120; setup p.119 | A complete DVR A with maximal ideal (pi); P in A[T]; a simple root of its reduction modulo pi. Exactly one root in A reduces to that root. No monicity requirement, and uniqueness is within the residue class. |
| Theorem 7.38, p.123; Corollary 7.40, p.124 | K complete for a discrete nonarchimedean absolute value; finite separable L/K: unique extended discrete absolute value, and L complete. Its proof gives invariance under embeddings into a finite Galois closure. Corollary 7.40 extends uniqueness to any separable algebraic extension, possibly infinite. An infinite extension need not be complete or discrete. |
| Corollary 7.42, p.124 | Under the finite-extension hypotheses of 7.38, [L:K]=e*f, with e the ramification index and f the residue-field degree. Thus f=[L:K] is equivalent to e=1. |
| Proposition 7.50, pp.127–128; Corollary 7.52, pp.128–129 | K complete discretely valued, K and residue field k perfect. Finite unramified extensions correspond to finite residue extensions; the residue field of K^al is k^al. Proposition 7.50(b), p.128, identifies the Galois groups when the residue extension is Galois. Finite L/K is unramified iff L lies in K^un. |
| Example 7.54, p.129 | For a characteristic-zero local field K with residue field of size q, each positive degree d has an unramified extension with residue field of size q^d, unique up to K-isomorphism. Taking K=Q2 gives U_d with residue field F_(2^d). |
| Proposition 8.2, p.136 | K a field with an archimedean or discrete nonarchimedean absolute value; L/K finite separable. Then L tensor_K K_hat is the product of all completions of L for the extended absolute values. No monogenic maximal-order hypothesis. Dimensions sum to [L:K] by scalar extension and this decomposition. |
| Chapter 5 opening discussion, p.85, before Theorem 5.1 | A number field L with r real embeddings and s conjugate pairs of nonreal embeddings satisfies L tensor_Q R isomorphic to R^r x C^s and [L:Q]=r+2s. This is the surrounding signature discussion, not a use of the unit theorem. |

##### 4. Application checks, distinguished from numbered source results

- Q2 has characteristic zero and finite perfect residue field. Its finite
  extensions are separable and complete. Hensel therefore applies in O_(U_d)
  to any integral polynomial with a simple residue root, even if its leading
  coefficient is a nonunit and its degree drops upon reduction.
- The proposed residue-degree sandwich has the exact hypotheses
  beta in O_(U_d) and [F2(bar(beta)):F2]=d. The compatible restricted valuation
  on L=Q2(beta) gives an injection of its residue field into F_(2^d).
  Milne 7.42 supplies the field/residue-degree comparison and L is a subfield
  of U_d. These are the standard inputs for the root author's elementary
  conclusion L=U_d; that particular sandwich is not a separately numbered
  Milne theorem and its proof is not authored or reviewed here. Merely knowing
  that beta belongs to U_d, without the full residue-degree hypothesis, does
  not justify that conclusion.
- Uniqueness in 7.38/7.40 implies that embeddings preserve the valuation,
  valuation ring and maximal ideal. Thus conjugates of an integral root remain
  integral and their residues are transported by the induced residue-field
  embeddings. Showing how this controls a particular lifted factor is part
  of the new proof; integrality alone does not establish irreducibility.
- Proposition 8.2 supports regrouping local field dimensions into global
  field dimensions, not identifying each local factor with a global factor.
  The elementary consequence of r+2s=[L:Q] is that an odd-degree number field
  has at least one real embedding. If total real degree is already proved to
  be one, three odd-degree global components are impossible. The local
  (1,2,4) profile nevertheless remains compatible with three global components
  of those degrees; it does not by itself establish Lemma 4.1(iii).

##### 5. Source boundary

No missing primary-source bridge was found. The finite F2 factorizations,
simple-root checks, residue-degree sandwich, full root count and exact global
regrouping remain the proof author's and reviewer's obligations. No finer
7-adic classification, source theorem transfer, rational-root exclusion,
seven-field enumeration or E3 acceptance is supplied. Only this new source
record was created; no operational state or other project file was changed.

<a id="s109"></a>

## 109. 7adic two factors

Statements and finite conclusions

**C77.** For EVERY x,y,z in Z7 with xyz!=0, min(v7(x),v7(y),v7(z))=0, v7(7)=1 and x^5+y^3=z^7, set eta=x^5/z^7 and F=15T^7-35T^6+21T^5-eta. The separable algebra Q7[T]/F has COMPLETE (e,f) profile (5,1),(2,1) when7|x; (3,1),(4,1) when7|y; and either (7,1) or (1,1),(6,1) otherwise. All factors are totally ramified. In S0 all coordinates units, choose b in{2,...,6} congruent eta mod7 and h0=F(b). In S3 let r=v7(z)>=1, u=7^(7r)*eta, G(V)=15V^7-35*7^r*V^6+21*7^(2r)*V^5-u, choose b in{1,...,6} congruent u mod7 and h0=G(b). In both branches v7(h0)=1 gives the single degree7 field; nonzero h0 with v7(h0)>=2 OR h0=0 gives degrees1,6. The product MAXIMAL-order discriminant exponent is7 in the single degree7 case and5 in every two-factor case. Thus at most two local field factors occur.

**C78.** For EVERY signed nonzero primitive INTEGER solution x^5+y^3=z^7, K=Q[T]/(15T^7-35T^6+21T^5-x^5/z^7) has at most two number-field components. The sorted global degrees necessarily are (7) or(2,5) if7|x; (7) or(3,4) if7|y; (7) or(1,6) if7 does not divide xy. Overall only (7),(1,6),(2,5),(3,4) remain. With C76, even z permits only (7),(1,6),(3,4), so2|z and7|x imply global irreducibility. Let O_K be the product of maximal integer rings. Its v7 discriminant equals the local exponent in C77:5 for S1/S2 and two-factor S0/S3,7 for the single local degree7 alternatives. Combining with C74 gives Disc(O_K)=-3^a*5^b*7^c with a,b>=0 integers and c in{5,7}. Local splitting need not mean global splitting; degree lists are necessary, not sufficient or existence statements.

### Statement and proof

#### T109 — complete coarse 7-adic profiles and maximal-order discriminants

2026-09-09. Working proof, target E1. This is an all-parameter mathematical
argument, not an inference from finite tests or the source field tables.
Standard theorem locators and their hypotheses are in sources.md.

##### 1. Exact statement and conventions

Let x,y,z be ANY elements of Z7 with xyz!=0,
min(v(x),v(y),v(z))=0, and x^5+y^3=z^7. Here v=v7, v(7)=1, extended
uniquely to an algebraic closure. Put eta=x^5/z^7, phi(T)=15T^7-35T^6+21T^5,
F=phi-eta, and A=Q7[T]/(F). For each field factor L of A let e(L),f(L)
be its ramification index and residue degree over Q7. Let d(A) be the
7-adic valuation of the discriminant of the PRODUCT OF MAXIMAL INTEGER
RINGS of the field factors, not of a chosen polynomial order.

The algebra A is separable of dimension7, with the following COMPLETE
multiset of (e,f); in particular every factor is totally ramified.

| Branch | Complete (e,f) | d(A) |
|---|---|---|
| S1: 7 divides x | (5,1),(2,1) | 5 |
| S2: 7 divides y | (3,1),(4,1) | 5 |
| S0: x,y,z all units | (7,1) OR (1,1),(6,1) | 7 OR 5 respectively |
| S3: 7 divides z | (7,1) OR (1,1),(6,1) | 7 OR 5 respectively |

The alternatives have an exact criterion. In S0 take the unique b in
{2,3,4,5,6} congruent to eta modulo7 and h0=F(b). In S3 write
eta=7^(-7r)u, r=v(z)>=1, u in Z7*, and set

    G(V)=15V^7-35*7^r*V^6+21*7^(2r)*V^5-u.

Take b in {1,...,6} congruent to u modulo7 and h0=G(b). In either case:
v(h0)=1 gives the degree7 field and d=7; nonzero h0 with v(h0)>=2,
OR h0=0, gives degrees1,6 and d=5. The zero case is separate.
No finer isomorphism classification is asserted. Exactly one or two local
fields occur; a Q7 root is not asserted to be rational over Q.

##### 2. Preliminary reductions and a degree lemma

If two coordinates were divisible by7, the equation would force the third
to be divisible too, contradicting primitivity. Thus the four branches
above are exhaustive and disjoint. Nonzero x,y,z give eta!=0,1. Since

    phi'(T)=105*T^4*(T-1)^2,   phi(0)=0, phi(1)=1,

F has no common root with its derivative in characteristic zero. Its
irreducible factors are distinct, and the polynomial CRT identifies A
with their field product. The fact that 7 divides105 does not invalidate
this characteristic-zero separability argument.

We use Newton polygons in ASCENDING coefficient coordinates (j,v(c_j));
root valuations are negatives of slopes. Before invoking Milne7.44,
divide by the leading coefficient to make the polynomial monic. Every
leading coefficient below is15, a 7-adic unit, so this does not change
the plotted valuations. Milne's descending convention is equivalent by
horizontal reflection. Zero coefficients are omitted from the hull.
His theorem gives not only the root counts but also a monic factor over
Q7 for each distinct valuation block.

Suppose such a block has degree n and its nonzero roots have valuation
s/n with gcd(s,n)=1. For one root alpha let L=Q7(alpha). The minimal
polynomial divides the block, so [L:Q7]<=n. Since v(L*)=(1/e)Z, the
denominator n divides e; and e<=[L:Q7]=e*f. These inequalities force
[L:Q7]=e=n and f=1. Thus the whole block is irreducible. Distinct slopes
give disjoint roots and coprime blocks. This proves exact e,f, not just
containment in a field of a putative degree.

##### 3. Two sparse Newton polygons

In S1, y,z are units and eta=7^(5r)u with r=v(x)>=1 and u a unit.
The nonzero coefficient points of F are

    (0,5r), (5,1), (6,1), (7,0).

The lower hull has vertices (0,5r),(5,1),(7,0): the point at6 lies
strictly above its segment, and the slopes increase. The widths are5,2
and root valuations r-1/5 and1/2 respectively. Each reduced denominator
equals its width. Section2 proves precisely two fields, (e,f)=(5,1),(2,1).
The ordered widths are5,2; reversed degree labels in the source prose
do not change the actual polygon.

In S2, x,z are units and delta=1-eta=y^3/z^7=7^(3r)u with
r=v(y)>=1 and u a unit. With T=1+S the exact polynomial is

    F(1+S)=delta+35S^3+105S^4+126S^5+70S^6+15S^7.

The lower hull has vertices (0,3r),(3,1),(7,0). The points at4,5,6
all have height1 and are strictly above the second segment. Widths3,4
give root valuations r-1/3 and1/4. Section2 gives the two fields
(e,f)=(3,1),(4,1). Translation is invertible over Q7 and preserves the
algebra and factor degrees. Both arguments work for every r and every
unit u; their slope counts total7.

##### 4. Common translated-coefficient lemma

Let P(U)=sum_{j=0}^7 c_j U^j in Z7[U], where c7 is a unit,
c0,...,c6 lie in7Z7 and v(c1)=1. Then its quotient algebra has the
following complete profile:

- If v(c0)=1: the Newton hull is the single segment (0,1),(7,0).
  All seven roots have valuation1/7, so Section2 gives an irreducible
  totally ramified degree7 field. Equivalently P/c7 is Eisenstein.
- If c0!=0 and k=v(c0)>=2: the lower hull is
  (0,k),(1,1),(7,0). For j=2,...,6, height>=1 is strictly above
  the second segment. The slopes 1-k and-1/6 are strictly increasing.
  Thus the blocks have degrees1,6 and root valuations k-1 and1/6.
  Section2 gives the complete (e,f)=(1,1),(6,1) profile.
- If c0=0: factor P=U*Q exactly. The monic polynomial Q/c7 is
  Eisenstein of degree6: constant c1/c7 has valuation1 and every other
  nonleading coefficient lies in7Z7. It is irreducible and totally
  ramified, and Q(0)=c1!=0. Thus the two distinct factors have degrees1,6.

All cases are separable: irreducibles in characteristic zero are
separable, and the two blocks have different valuations, or one root is
zero and the sextic constant is nonzero. We never insert zero into
v(L*) or treat its valuation as a finite k. This lemma by itself uses
no equation or parameter enumeration.

In S0, eta and1-eta are units, hence eta mod7 lies in {2,...,6}.
Because phi(T) mod7 is T^7, the polynomial P(U)=F(U+b) reduces to
U^7 in F7[U]. Its leading coefficient is15, and its linear coefficient
is phi'(b)=105*b^4*(b-1)^2, of valuation exactly1. Its constant is h0.
Section4 therefore gives precisely the stated criterion and profiles.

In S3, x,y are units and eta=7^(-7r)u as above. The invertible
coordinate change T=7^(-r)V and multiplication by7^(7r) give exactly G.
Modulo7, G(V)=V^7-u. Thus P(U)=G(U+b) reduces to U^7 and has leading
coefficient15. Direct differentiation gives

    G'(V)=105*V^4*(V-7^r)^2.

Since b and b-7^r are units, the linear coefficient G'(b) has valuation1.
Again Section4 applies, including h0=0, and the coordinate isomorphism
transfers the complete profile to F. This treats all r>=1 uniformly.

##### 5. Integral power bases and discriminants

First let L/Q7 be any totally ramified field of degree e. Choose a
uniformizer pi with v(pi)=1/e. The value-group/degree argument in
Section2 implies Q7(pi)=L. The powers 1,pi,...,pi^(e-1) form a Q7
basis. In a nonzero sum alpha=sum a_i*pi^i, a_i in Q7, the nonzero
summands have valuations v(a_i)+i/e distinct modulo Z. The smallest is
unique, so v(alpha) equals that minimum. Consequently alpha is integral
if and only if all v(a_i)+i/e>=0. Since v(a_i) is integral and
0<=i/e<1, this is equivalent to every a_i in Z7. We have proved

    O_L = Z7[pi], with integral basis 1,pi,...,pi^(e-1).

This also follows from Milne7.56; it is proved here to avoid conflating
an arbitrary power order with the maximal one. Unique extension of
valuation makes all conjugates of pi have valuation1/e. Its monic
minimal polynomial m(U)=U^e+sum_{j<e} a_j U^j is Eisenstein: the constant
has valuation1, and each other coefficient, a sum of products of
e-j conjugates, has positive valuation and belongs to Q7, hence has
valuation>=1.

Milne2.34 now applies to this INTEGRAL basis:

    Disc(O_L) = (-1)^(e(e-1)/2) Norm_{L/Q7}(m'(pi)).

For any beta!=0 in L, uniqueness of valuation on conjugates gives
v(Norm(beta))=e*v(beta), since [L:Q7]=e. For e=2,3,4,5,6 the leading
derivative term e*pi^(e-1) has valuation (e-1)/e<1; every other nonzero
term j*a_j*pi^(j-1) has valuation>=1+(j-1)/e>=1. Thus the minimum is
unique, v(m'(pi))=(e-1)/e, and the maximal-order discriminant exponent
is e-1. The rational field e=1 has exponent0.

For the degree7 branch of Section4 take pi to be a root of P/c7.
It has valuation1/7 and is a uniformizer, so the same integral-basis
argument applies. Write a_j=c_j/c7 for j<7. The linear derivative
term a1 has valuation1. Each term j*a_j*pi^(j-1), 2<=j<=6, has
valuation>=1+(j-1)/7>1; the leading term7*pi^6 has valuation13/7>1.
Therefore v((P/c7)'(pi))=1 and the field discriminant exponent is7.
This is a derivative calculation for the actual monic minimal polynomial,
not a tame formula incorrectly applied in degree7.

For a product of fields, the maximal integer ring is the product of their
integer rings. Its trace pairing is block diagonal, so discriminants
multiply and exponents add (Milne3.37). The two-factor cases have
exponents (5-1)+(2-1)=5, (3-1)+(4-1)=5, or0+(6-1)=5. The irreducible
degree7 case has exponent7. This proves the entire table and criterion.

##### 6. Acceptance boundary

This working argument proves only the exact local theorem above. It does
not identify finer fields, use a seven-field list, reproduce source Magma
classifications, exclude reducible global algebras, or prove a global
solution classification. The global consequences are separately justified
in global-corollary.md. Finite controls in boundary-controls.md only check
transcriptions; an independent semantic review assesses this E1 argument.

### Global corollary

#### T109 — global degree constraints and exact 7-part of the discriminant

2026-09-09. Working corollary, target E1. Every statement below is for
ALL signed integers x,y,z with xyz!=0, gcd(x,y,z)=1 and x^5+y^3=z^7.
No positivity restriction, finite height bound or seven-field hypothesis
is imposed. Put eta=x^5/z^7 and K=Q[T]/(15T^7-35T^6+21T^5-eta).
Let O_K be the product of the rings of integers of its number-field factors.

##### 1. Field factors regroup under completion

Separability is proved directly in the local argument and applies over Q.
Write K=product_{j=1}^s E_j with number fields E_j. Global primitivity
gives local primitivity at7. Milne8.2 gives

    K tensor_Q Q7 = product_j product_{w|7} (E_j)_w.

Each E_j contributes at least one nonzero completed field, and its degree
is the SUM of the degrees of those local factors. The local theorem has
at most two factors, hence s<=2. One local factor necessarily means one
global field. If the completion has two factors of degrees d and7-d,
they can belong to a single degree7 global field or to two distinct
global fields of degrees d and7-d; these exhaust possible groupings.

Thus the sorted global field degrees necessarily satisfy:

| Divisibility branch | Necessary global degree lists |
|---|---|
| 7 divides x | (7) or (2,5) |
| 7 divides y | (7) or (3,4) |
| 7 does not divide xy (S0 or S3) | (7) or (1,6) |

In particular the overall list is (7),(1,6),(2,5),(3,4). A split
completion does not force global reducibility: the (7) option must remain.
This is a necessary constraint, not a realization or sufficiency claim.

C76/E1 independently gives for even z the necessary lists (7),(1,6),(3,4).
Intersecting removes (2,5) when z is even. In particular 2 divides z AND
7 divides x imply that K is a FIELD of degree7. For odd z, the new p7
bound eliminates C76's formerly retained three-part possibility (1,2,4).
It does not contradict that earlier NECESSARY, not sufficient, statement.

##### 2. Maximal orders really complete to maximal local orders

For one number field E, its ring O_E is a finite free Z module. Therefore

    O_E tensor_Z Z7 = lim_m O_E/7^m O_E.

Factor 7O_E=product_{w|7} p_w^(e_w). The ideals are pairwise comaximal;
CRT gives O_E/7^m O_E as the product of O_E/p_w^(m e_w). Localizing at
p_w does not change these quotients: every element outside p_w is a unit
modulo a power of p_w. Taking inverse limits is the same as completing
each DVR (O_E)_{p_w}; the subsequence of powers m e_w is cofinal. This
completed DVR is the integer ring O_{E_w} of the completed valued field.
Consequently, with the natural algebra identification of Milne8.2,

    O_E tensor_Z Z7 = product_{w|7} O_{E_w}.

Thus the completed lattice is the product of MAXIMAL orders, not merely
the lattice generated by a chosen polynomial root. Trace commutes with
scalar extension and is additive on products (also Milne8.4). Extending
an integral basis of O_E gives the same trace Gram determinant over Z7;
passing to the displayed product integral bases changes this determinant
by a square of a Z7 unit. The product trace pairing is block diagonal.
It follows that

    v7(Disc(O_E)) = sum_{w|7} v7(Disc(O_{E_w}/Z7)).

This is the fixed-prime meaning of the discriminant identity in Milne's
proof of8.42 p151, not a literal equality of global and local ideals.
Applying the same argument to the product K and its product integer ring
gives v7(Disc(O_K)) equal to the local product exponent d of our theorem.

##### 3. Exact discriminant consequence and dependencies

For every solution in the stated domain, v7(Disc(O_K)) is5 or7:

- It is5 in S1 and S2 and in the two-factor alternatives of S0/S3.
- It is7 precisely in the single local degree7 alternatives of S0/S3,
  determined by v7(h0)=1 in the local theorem.

The zero-constant case has exponent5, not7. These statements concern the
maximal-order discriminant; the defining polynomial can have a different
discriminant valuation. Combining with C74/E1, which already proves its
negative sign and support only at3,5,7, gives

    Disc(O_K) = -3^a * 5^b * 7^c,
    a,b integers >=0, c in {5,7}.

No values or upper bounds for a,b are proved here. The global corollary
depends on the new T109 local theorem, C76/E1 only for the parity
intersection, and C74/E1 only for the signed/support form. It uses the
standard completion, CRT and trace facts explicitly above. It does NOT
use C68, C67, C70, C72, a global enumeration, a finer local classification
or a rational-root exclusion. Neither evidence labels nor dependency
edges replace these proofs. Full source/global classification remains
outside this E1 claim.

### Sources

#### T109 — coarse 7-adic profiles and discriminants: primary-source record

Checked: 2026-09-09. Source-side GO: the required standard bridges are
accessible. This is source verification, not authorship or review of the new
common coefficient lemma, four-branch proof, discriminant calculation, or
global corollary. Target E1
only: no E3 claim, source-table-as-axiom, or seven-field hypothesis.

##### 1. Bibliographic identity and unchanged source bytes

Sander R. Dahmen and Samir Siksek, *On the generalized Fermat equation
x^5+y^3=z^7*, July 2024, 28-page author working paper:
<https://few.vu.nl/~sdn249/GFE357.pdf>.
Archive: `artifacts/m2/t103-putz-357-source-v1/GFE357.pdf`, SHA-256
`8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`.
Printed and one-based PDF page numbers coincide. No journal status is asserted.

J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author course notes,
166 PDF pages: <https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
Archive:
`artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`, SHA-256
`de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
Printed page p is one-based PDF page p+2.

Both live author URLs were checked for T109. Their streamed hashes match
the archived hashes above. No downloaded copy was saved and neither archive
was changed. All cited standard statements are unconditional.

##### 2. Dahmen–Siksek: exact local scope and coarse reading

Section 3, equation (4), p.4, fixes a finite prime p and requires

    x,y,z in Z_p, xyz!=0, (x,y,z)=Z_p, x^5+y^3=z^7.

Thus local primitivity is min(v_p(x),v_p(y),v_p(z))=0. No positivity is
required. Equation (5) and the p.5 definition give
phi(T)=15T^7-35T^6+21T^5, eta=x^5/z^7, and
K_(p,x)=Q_p[T]/(phi(T)-eta). Nonzero x,y,z imply eta!=0,1.
The four local branches are defined on p.5. Lemma 3.1, equations (6)–(7),
gives their parameter images.

Proposition 3.5, statement p.7 and proof pp.7–8, has p=7 and all the preceding
hypotheses. The following is the coarse content of its displayed field models,
not an independent reproduction of their classification. Every listed field
component is totally ramified, so its residue degree is one; this also follows
from the Eisenstein defining polynomials for those displayed models.

| Branch and parameter image, r>=1 and u in Z7* | Source locator | Coarse (e,f) multiset read from the source models |
|---|---|---|
| S0: all three coordinates units; eta mod 7 in {2,3,4,5,6} | 3.5(i), equations (10)–(11), p.7 | [(7,1)] or [(1,1),(6,1)] |
| S1: 7 divides x; eta=7^(5r)u | 3.5(ii), equation (12), p.7; Newton argument p.8 | [(5,1),(2,1)] |
| S2: 7 divides y; eta=1+7^(3r)u | 3.5(iii), equation (13), p.7; translated polynomial (15), p.8 | [(3,1),(4,1)] |
| S3: 7 divides z; eta=7^(-7r)u | 3.5(iv), equation (14), p.7; scaled polynomial (9), pp.7–8 | [(7,1)] or [(1,1),(6,1)] |

There is no source branch with more than two field components. The source
also states local discriminant 7^5 for the two-component models in (10),
(12), (13), and the first model of (14), and 7^7 for the degree-seven fields
in (11) and the second model of (14). The revised T109 target includes these
local maximal-order discriminant exponents, and the corresponding global
v7 statement, to be proved independently. Finer field isomorphism classes
remain outside that target and are not verified by this record.

Textual caution: in the S1 proof on p.8, the first sentence following the
polygon assigns degrees 2 and 5 to its two successive factors, although the
segment widths are 5 and 2; the subsequent argument calls the first factor
degree 5. The reversed labels must not be imported into the new proof.

The S0 proof on p.7 and S3 proof on p.8 explicitly use short MAGMA computations
after reduction modulo 7^3; S3 also distinguishes r=1 from r>=2 for finer
models. Those computational classifications are **not** premises of T109's
new coarse proof. No such script or computation was retrieved or reproduced.

##### 3. Milne: exact standard bridges

| Locator, printed page | Relevant statement and hypotheses, paraphrased |
|---|---|
| Proposition 7.31, p.120; setup p.119 | A a complete discrete valuation ring with maximal ideal generated by pi; f in A[X], not necessarily monic. Every simple root of f modulo pi has exactly one lift to a root in A in that residue class. This is the simple-root Hensel statement used for local falsifiers. |
| Theorem 7.38, p.123 | K complete for a discrete nonarchimedean absolute value; L/K finite separable of degree n. The absolute value extends uniquely, stays discrete, and L is complete, with \|b\|_L=\|Norm_(L/K)(b)\|_K^(1/n). Its proof gives invariance on conjugates. |
| Corollary 7.40, p.124 | For the same complete base K, the absolute value extends uniquely to any separable algebraic extension, including infinite ones. The latter need not be complete or discrete. |
| Corollary 7.42, p.124 | Under the finite-extension hypotheses of 7.38, [L:K]=e*f, where f is residue degree. |
| Remark 7.43, p.124 | K complete discretely valued, L/K finite. If the base valuation is normalized to have value group Z and v is its extension, then v(L*)=(1/e)Z; the integer-normalized valuation on L is e*v. |
| Newton-polygon setup and Proposition 7.44, p.125; proof pp.125–126 | K complete discretely valued, additionally char(K)=0. The polynomial is monic, written a0*T^n+a1*T^(n-1)+...+an with a0=1. Plot (i,ord(ai)). A segment of width ni and slope si gives ni roots of valuation si, counting multiplicity, and their monic product lies in K[T]. Coefficients may be in K, not necessarily its valuation ring. |
| Eisenstein definition and Proposition 3.53, p.66 | A Dedekind domain A with fraction field K, nonzero prime ideal p, monic f=T^m+a1*T^(m-1)+...+am in A[T]. If ord_p(ai)>0 for 1<=i<m and ord_p(am)=1, f is irreducible over K and its root field has ramification index m above p. This applies with A=Z7. |
| Theorem 1.14, p.20 | Pairwise comaximal ideals I_i in a commutative ring R satisfy R/(product I_i) isomorphic to product R/I_i. |
| Proposition 8.2, p.136 | K a field with an archimedean or discrete nonarchimedean absolute value, L/K finite separable. Then L tensor_K K_hat is the product of the completions for all extended absolute values. No monogenic maximal-order hypothesis is required. |
| Proposition 2.34, p.37 | K a field of characteristic zero, L=K[beta] of degree m, and f the monic minimal polynomial of beta. The discriminant of the power basis is (-1)^(m(m-1)/2) times Norm_(L/K)(f'(beta)). The formula alone does not assert that this basis spans the maximal order. |
| Remark 7.56, p.130; section setup p.129 | K complete discretely valued and nonarchimedean; L/K finite totally ramified. If A and B are the valuation rings and Pi is any uniformizer of B, then B=A[Pi]. No Galois hypothesis or field classification is used. |
| Lemma 3.37, pp.60–61 | A a commutative ring and B_i commutative A-algebras containing A, each finite free as an A-module. The discriminant of product B_i over A is the product of the discriminants of B_i over A, by the block-diagonal trace form. |
| Proof of Theorem 8.42, p.151, referring to (24) in Proposition 8.2 | For a finite extension L/K of number fields, the proof states the product of the completed local discriminants, in abbreviated notation. Its fixed-finite-prime interpretation for maximal orders is specified below; this identity needs no Galois or seven-field hypothesis. The theorem itself is the finiteness statement for fixed degree and ramification support, not a classification used here. |

##### 4. Application cautions and remaining proof obligations

- Q7 satisfies the complete characteristic-zero hypotheses; its finite
  extensions are separable. This does not make every polynomial squarefree:
  separability of the particular phi-eta must still be established.
- Write the common coefficient lemma in ascending order as G(U)=sum c_j*U^j.
  Its linear coefficient is c1, not Milne's descending-order a1. Normalize
  G by its leading coefficient c7 before applying 7.44. The Milne points are
  (7-j,v7(c_j)-v7(c7)), so root valuations are negatives of ascending-polygon
  slopes. Here c7 is a unit (in particular v7(15)=0), hence normalization
  makes no vertical valuation shift. Invertible translation/scaling preserves
  the quotient algebra and factor degrees, but root valuations refer to the
  actual coordinate being used.
- Proposition 7.44 supplies valuation-block factors, not automatic
  irreducibility or residue degree one. Remark 7.43 and Corollary 7.42 are
  the standard inputs for the author's reduced-denominator/degree argument.
  Its exact lower bound must be compared with each actual block degree;
  zero roots are outside the value-group statement v(L*).
- The common lemma's zero-constant case is not a finite-height endpoint
  case of the polygon. First factor G(U)=U*H(U) exactly. The planned
  application of 3.53 is to the monic normalization H/c7: its constant is
  c1/c7, which must have valuation one. The identity, all coefficient
  conditions, and coprimality of U and H remain checks in the new proof.
  Likewise, for nonzero constant of valuation one, apply 3.53 only after
  normalizing G. Neither numbered source theorem is being cited as the
  entirety of the new common coefficient lemma.
- For a separable global algebra product L_j, apply 8.2 to each number-field
  component. Each has at least one nonzero completed field component.
  Therefore a local upper bound of two components bounds the global count
  by two. This is an application to justify, not seven-field membership or
  an assumption that rational roots or reducible global algebras are absent.
- Proposition 2.34 computes a power-basis discriminant. Before identifying
  it with a local maximal-order discriminant, prove that the chosen root is
  a uniformizer in the totally ramified field and that its powers are an
  integral basis; Remark 7.56 is the available standard bridge. Polynomial
  discriminants without this basis check can differ by an index square.
  With v the extension of the base-normalized additive valuation, the norm
  formula in 7.38 gives v_K(Norm(b))=[L:K]*v(b). The derivative valuations
  producing exponents 5 or 7 are new proof obligations, not source transfers.

For the global discriminant bridge, interpret the abbreviated display in
the proof of 8.42 at a fixed finite prime v of K as the ideal identity

    Disc(O_L/O_K) O_(K_v) = product_(w|v) Disc(O_(L_w)/O_(K_v)).

In particular, for K=Q and v=7,

    v7(Disc(O_L/Z)) = sum_(w|7) v7(Disc(O_(L_w)/Z7)).

Local exponents here are those of discriminant ideals in the base ring
Z7, so no additional residue-degree weight is inserted in this sum.
The p.151 display is not a literal equality of a global ideal with an
unlocalized local ideal. Its integral completion bridge is

    O_L tensor_Z Z7 = product_(w|7) O_(L_w),

up to canonical isomorphism for a number field L. That integral identity is
not separately numbered in the inspected text: Proposition 8.2 states the
field-algebra decomposition. An explicit integral justification can use
finite freeness (2.29, p.35), CRT (1.14, p.20), and the compatibility of
completion with quotients by powers of the maximal ideal (7.25, p.116),
then pass to inverse limits. The completed-discriminant identity itself
is directly stated in the proof of 8.42 with its abbreviated interpretation.
For a finite product of number fields, apply it componentwise and use
3.37; its maximal order is the product of the component maximal orders
by coordinatewise integrality. These are standard-source/application
bridges, not a finite classification or acceptance of T109's parameter proof.

##### 5. Verification boundary

No missing primary-source bridge was found. The common coefficient lemma,
its constant-zero boundary, the complete four-branch argument, irreducibility,
e/f values, local maximal-order discriminant exponents, and the global
factor-count and v7 consequences still require the new working proof and
semantic review. Source labels and hashes alone do not
discharge them. Only this new source record was created; no operational state,
historical package or other project file was edited.

<a id="s110"></a>

## 110. 5adic profile

Statements and finite conclusions

**C79.** For EVERY x,y,z in Z5 with xyz!=0, min(v5(x),v5(y),v5(z))=0, v5(5)=1 and x^5+y^3=z^7, set eta=x^5/z^7 and F=15T^7-35T^6+21T^5-eta. The separable algebra Q5[T]/F has COMPLETE (e,f): S0 all units or S1 5|x gives (2,1),(5,1) OR(1,1),(2,1),(4,1), maximal-order product discriminant exponent6 OR4 respectively; S2 5|y gives (2,1),(2,1),(3,1), exponent4; S3 5|z gives (7,1), exponent6. All factors are totally ramified and the two S2 quadratic factors are distinct. In S0 put g(V)=eta V^7-21V^2+35V-15, choose b in{2,3,4} congruent eta^(-1) mod5 and h0=g(b). In S1 put r=v5(x)>=1,u=5^(-5r)eta,G(V)=15*5^(2r)V^7-35*5^r V^6+21V^5-u, choose b in{1,...,4} congruent u mod5 and h0=G(b). In either case v5(h0)=1 gives degrees2,5 and exponent6; nonzero h0 with v5(h0)>=2 OR h0=0 gives degrees1,2,4 and exponent4.

**C80.** For EVERY signed nonzero primitive INTEGER solution x^5+y^3=z^7, K=Q[T]/(15T^7-35T^6+21T^5-x^5/z^7) has maximal-order discriminant with v5 in{4,6}, equal to the local C79 exponent with its exact criterion. In particular5|z forces K to be a degree7 field. With C78, Disc(O_K)=-3^a*5^b*7^c, a>=0 integer,b in{4,6},c in{5,7}. Grouping the complete local p5 degrees into at most two global components yields necessary global lists: local(2,5) permits(7)/(2,5); local(1,2,4) permits(7)/(1,6)/(2,5)/(3,4); local(2,2,3) permits(7)/(2,5)/(3,4); local(7) permits only(7). Intersecting C78, the local(2,5) case forces global irreducibility if z is even OR7 does not divide x; also5|y and7 does not divide xy force irreducibility. Degree lists are necessary, not sufficient or existence claims; local splitting alone does not force global splitting.

### Statement and proof

#### T110 — complete primitive 5-adic profiles and discriminants

2026-09-09. Working proof, target E1. All valuations below are the unique
extension of v5 with v5(5)=1; source hypotheses and locators are in sources.md.
No finite field-classification computation is a premise.

##### 1. Exact theorem

For EVERY x,y,z in Z5 with xyz!=0, min(v(x),v(y),v(z))=0 and
x^5+y^3=z^7, put eta=x^5/z^7, phi(T)=15T^7-35T^6+21T^5,
F=phi-eta and A=Q5[T]/F. Let d(A) be the discriminant exponent of the
PRODUCT OF MAXIMAL INTEGER RINGS of its field factors. Then A is a
separable degree7 algebra with this COMPLETE multiset of (e,f):

| Branch | Complete (e,f) | d(A) |
|---|---|---|
| S0: all three coordinates units | (2,1),(5,1) OR (1,1),(2,1),(4,1) | 6 OR 4 respectively |
| S1: 5 divides x | (2,1),(5,1) OR (1,1),(2,1),(4,1) | 6 OR 4 respectively |
| S2: 5 divides y | (2,1),(2,1),(3,1) | 4 |
| S3: 5 divides z | (7,1) | 6 |

Every factor is totally ramified. In S2 the two quadratic factors are
distinct; no assertion about their field isomorphism classes is needed.

The alternatives have an exact criterion. In S0 set
g(V)=eta V^7-21V^2+35V-15, choose b in{2,3,4} congruent to eta^(-1)
modulo5, and put h0=g(b). In S1 let r=v(x)>=1, u=5^(-5r)eta and
G(V)=15*5^(2r)V^7-35*5^r V^6+21V^5-u; choose b in{1,...,4}
congruent to u modulo5 and put h0=G(b). In either case v(h0)=1 gives
profile(2,5), d=6; nonzero h0 with v(h0)>=2 OR h0=0 gives profile(1,2,4),
d=4. Here degree profiles abbreviate the corresponding pairs with f=1.
Zero is treated separately, not as an ordinary finite valuation.

##### 2. Common exact ingredients

Two coordinates divisible by5 would force the third to be divisible too,
contradicting primitivity; hence the branches are exhaustive and disjoint.
Nonzero coordinates imply eta!=0,1. The identity

    phi'(T)=105T^4(T-1)^2,  phi(0)=0, phi(1)=1

shows that F is separable in characteristic zero. Its distinct irreducible
factors give A as a field product by CRT. Nonzero F(0) means T is invertible
in A. Thus inversion V=T^(-1) gives the algebra defined by
g(V)=-V^7 F(1/V); conversely g(0)=-15!=0 makes V invertible. Translation,
nonzero coordinate scaling, and multiplication of a polynomial by a
nonzero scalar similarly preserve its quotient Q5 algebra.

Newton polygons below use ASCENDING points (j,v(c_j)), omitting zero
coefficients; root valuations are negatives of slopes. Before applying
Milne7.44 divide by the leading coefficient a7 to make the polynomial
monic. This subtracts v(a7) from EVERY finite height and leaves slopes
and widths unchanged. It is valid even when v(a7)>0: the theorem allows
coefficients in Q5, not only Z5. Its descending-coordinate convention is
equivalent by horizontal reflection. The theorem also gives monic
valuation-block factors over Q5, not just counts in an algebraic closure.

For a block of width n whose nonzero roots have valuation s/n in lowest
terms, choose a root alpha and L=Q5(alpha). Its minimal polynomial divides
the block, so [L:Q5]<=n. The value group (1/e)Z implies n divides e,
while [L:Q5]=e*f. Thus n<=e<=[L:Q5]<=n, proving irreducibility of the
whole block, e=n and f=1. Different valuations give distinct factors.
This argument is over Q5 and does not apply the Q7 claim C77 outside
its domain. Zero roots are split off before using a value-group argument.

##### 3. S0: a quadratic and the complete translated quintic cluster

Here eta and1-eta are units. The original g has lower-hull vertices
(0,1),(2,0),(7,0); the degree1 point has height1 and lies above the first
segment. This gives an irreducible degree2 block with root valuation1/2
and a degree5 unit block. In residue characteristic5,

    g(V) mod5 = eta*V^2*(V-b)^5,
    P(U)=g(U+b) mod5 = eta*(U+b)^2*U^5.

Consequently the coefficients c0,...,c4 of P lie in5Z5, and c5,c6,c7
are units (their residues are eta*b^2, 2*eta*b, eta). Its constant is h0.
The exact identity

    V*g'(V)-7*g(V)=105*(V-1)^2

shows that if h0=0 OR v(h0)>=2, then v(c1)=1: in
b*c1=7*h0+105*(b-1)^2, the second term has valuation1 and the first
is zero or has valuation>=2. The unit b is not1 modulo5.
We do NOT impose v(c1)=1 when v(h0)=1.

If v(h0)=1, the hull of P is (0,1),(5,0),(7,0). It gives an irreducible
degree5 positive block with root valuation1/5 and two valuation-zero roots.
If k=v(h0)>=2, its hull is (0,k),(1,1),(5,0),(7,0). The positive blocks
have degrees1,4 and root valuations k-1,1/4, hence are irreducible with
the exact e,f stated in Section2. If h0=0, factor P=U*Q exactly.
Since c1!=0, U is coprime to Q; Q has hull (0,1),(4,0),(6,0), giving
an irreducible positive quartic block and two valuation-zero roots.
The ENTIRE degree6 quotient Q is not claimed to be Eisenstein.

In all three cases the remaining two roots are precisely the original
irreducible quadratic: its roots V have valuation1/2, so U=V-b has
valuation0. All other five roots have positive U valuation or are zero,
and give unit V. Thus the counts exhaust degree7 and the leftover
quadratic does not rely on a false slope-zero irreducibility rule.

##### 4. S1: nonunit leading coefficient and a complementary quadratic

Here y,z are units and eta=5^(5r)u with r=v(x)>=1, u a unit. Substitution
T=5^r V and division by5^(5r) give G. Let P(U)=G(U+b) as in Section1.
Its reduction is U^5, so c0,...,c4 lie in5Z5 and c5 is a unit. More exactly,

    c5=21-210*5^r*b+315*5^(2r)*b^2,
    c6=35*5^r*(-1+3*5^r*b),  c7=15*5^(2r).

Therefore v(c6)=r+1 and v(c7)=2r+1. Also
G'(V)=105V^4(5^r V-1)^2 gives v(c1)=1 since b is a unit.
The point at6 is strictly above the segment from(5,0) to(7,2r+1).

If v(h0)=1, the hull is (0,1),(5,0),(7,2r+1). If k=v(h0)>=2,
it is (0,k),(1,1),(5,0),(7,2r+1). The positive blocks are respectively
degree5 with valuation1/5, or degrees1,4 with valuations k-1,1/4.
Their reduced denominators give the exact degrees and e,f. The remaining
width2 has root valuation-r-1/2 and is irreducible, e=2,f=1.

If h0=0, split P=U*Q. Here Q(0)=c1!=0, and Q has hull
(0,1),(4,0),(6,2r+1). It supplies the same positive irreducible quartic
and negative irreducible quadratic, separately from the zero root.
All slopes strictly increase and the blocks total7 in every case.
Nonunit c7 was normalized as specified in Section2; the negative roots
are not silently treated as integral uniformizers.

##### 5. S2 and S3

In S2 write delta=1-eta=y^3/z^7=5^(3r)u, r=v(y)>=1, u a unit.
Translation T=1+S gives exactly

    F(1+S)=delta+35S^3+105S^4+126S^5+70S^6+15S^7.

Its finite coefficient heights at degrees3,4,5,6,7 are1,1,0,1,1.
The lower-hull vertices are (0,3r),(3,1),(5,0),(7,1): the points at4
and6 lie strictly above their segments. The slopes are -r+1/3,-1/2,1/2,
strictly increasing even for r=1. Widths3,2,2 give root valuations
r-1/3,1/2,-1/2 with reduced denominators3,2,2. Thus there are exactly
three totally ramified fields, with the two quadratic factors DISTINCT
because their S-root valuations differ. This does not classify their fields.

In S3 x,y are units and eta=5^(-7r)u, r=v(z)>=1, u a unit. The original
F has a single lower segment (0,-7r),(7,1). Its other points, at5 of
height0 and6 of height1, lie strictly above that line for every r>=1.
All seven roots have valuation-r-1/7. The reduced denominator7 gives
one totally ramified degree7 field. This is tame at5 despite the degree7.

##### 6. Maximal-order discriminants

Let L/Q5 be any totally ramified degree e field and pi a uniformizer with
v(pi)=1/e. The degree bound of Section2 (or its same inequalities) gives
L=Q5(pi). In the basis1,pi,...,pi^(e-1), nonzero summands a_i*pi^i
have valuations v(a_i)+i/e distinct modulo Z. Their smallest valuation
is unique, so a sum is integral exactly when all these values are>=0.
Because v(a_i) is integral and0<=i/e<1, this is equivalent to all a_i
in Z5. Hence O_L=Z5[pi], and these powers are a MAXIMAL integral basis.
The monic minimal polynomial m is Eisenstein: all conjugates of pi have
valuation1/e, its constant norm has valuation1, and all other nonleading
coefficients have positive integral valuation by elementary symmetric sums.

For this proved integral basis Milne2.34 gives
Disc(O_L)=(-1)^(e(e-1)/2) Norm(m'(pi)). Unique conjugate valuations give
v(Norm(beta))=e*v(beta). For e=2,3,4,7 the leading derivative term
e*pi^(e-1) has valuation(e-1)/e<1, and all other derivative terms have
valuation>=1. Thus its unique minimum gives discriminant exponent e-1.
The rational field contributes0. Summing these tame exponents gives4
for degrees1,2,4 and2,2,3, and6 for degree7.

It remains to treat the wild quintic in S0/S1 when v(h0)=1. Let pi be
a root of the positive block of P(U), so v(pi)=1/5 and theta=b+pi is a
unit. Let m be its monic degree5 minimal polynomial and q the monic
complementary quadratic. The proved block factorization is

    P(U)=a7*m(U)*q(U),
    P'(pi)=a7*m'(pi)*q(pi).

In S0 a7=eta is a unit and the q roots have U valuation0, so q(pi) is
a unit. At theta, the exact identity theta*g'(theta)=105*(theta-1)^2
gives v(g'(theta))=1 because theta and theta-1 are units. Consequently
v(m'(pi))=1. This uses the derivative AT THE ROOT, not necessarily the
derivative at b, which may have valuation2 or more.

In S1 a7=15*5^(2r) has valuation2r+1. Both q roots have valuation
-r-1/2, so each difference from positive pi has that same valuation;
v(q(pi))=-2r-1. These two terms cancel EXACTLY. Meanwhile
G'(theta)=105*theta^4*(5^r*theta-1)^2 has valuation1. Again
v(m'(pi))=1. Omitting either the leading factor or the quadratic in
the derivative identity would be invalid.

In either case pi is a quintic uniformizer, its powers are the maximal
integral basis just proved, and the quintic discriminant exponent is5.
The tame quadratic adds1. A product integer ring has block-diagonal
trace pairing, so its discriminant exponents add. This proves d=6 in
both wild-quintic cases and completes the table and exact criterion.

##### 7. Boundary of this theorem

No finer isomorphism types, source Magma classifications, seven-field
membership, rational-root exclusion or global solution classification
are imported. Finite controls are supplementary; the proof includes all
r, all unit parameters and all finite or zero values of h0. The separate
global corollary uses the new local result and C78 only as specified there.

### Global corollary

#### T110 — global 5-part and necessary degree constraints

2026-09-09. Working corollary, target E1. EVERY statement concerns signed
integers x,y,z with xyz!=0, gcd(x,y,z)=1 and x^5+y^3=z^7. Set
K=Q[T]/(15T^7-35T^6+21T^5-x^5/z^7), and let O_K be its maximal
integer ring, equivalently the product of its number-field integer rings.
No finite height, positivity or seven-field hypothesis is imposed.

##### 1. Completion and field degrees

The derivative argument gives separability over Q. Global primitivity
implies primitivity over Z5, so the local theorem applies. For each
number-field component E of K, Milne8.2 identifies E tensor_Q Q5 with
the product of E_w for w above5. Each E contributes at least one nonzero
local field and its degree is the sum of their degrees. The field-product
decomposition is unique up to permutation, via its primitive idempotents;
equal-degree or isomorphic local fields still count separately.

If 5 divides z, the local theorem gives one degree7 field, so K is a
FIELD of degree7. No C78 assumption is needed for this implication.
In general C78/E1 supplies at most two global components, so grouping
the indexed local factors into at most two nonempty blocks gives:

| Complete local degrees at5 | Necessary sorted global degrees |
|---|---|
| (2,5), S0/S1 with v5(h0)=1 | (7), (2,5) |
| (1,2,4), other S0/S1 alternatives including h0=0 | (7), (1,6), (2,5), (3,4) |
| (2,2,3), S2 | (7), (2,5), (3,4) |
| (7), S3 | (7) |

For three indexed local factors there is one grouping into a single
block and three singleton/pair groupings; the duplicate quadratic choices
in(2,2,3) give the same sorted pair(2,5), not fewer local factors.
The three-singleton grouping is ruled out by C78's NEW p7 global bound,
not by a claim that three local factors are impossible.

These lists can be intersected with C78's branch and parity lists without
an existence or sufficiency assertion. For example the local(2,5) case
forces global irreducibility if z is even, or if7 does not divide x:
C78 then excludes the only remaining global alternative(2,5).
Also5|y and7 does not divide xy force global irreducibility, because
the S2 row has no(1,6) alternative and C78 leaves only(7) or(1,6).
A split completion does NOT by itself force global splitting or a
rational root; all degree7 alternatives must remain.

##### 2. Integral completion and the discriminant

For one number field E, finite freeness of O_E over Z gives
O_E tensor_Z Z5 = lim_m O_E/5^m O_E. Factor5O_E as the product of
the pairwise coprime ideals p_w^(e_w). CRT identifies each quotient
with product_w O_E/p_w^(m e_w). Localizing at p_w changes none of those
quotients, since elements outside p_w are units modulo its powers.
Taking inverse limits along the cofinal powers m e_w completes each
local DVR; its completion is the integer ring of the completed field E_w.
Thus the field-algebra completion isomorphism restricts to

    O_E tensor_Z Z5 = product_{w|5} O_{E_w}.

Trace commutes with scalar extension and the product trace pairing is
block diagonal. A global integral basis extended to Z5 and the displayed
product integral bases differ by an invertible Z5 matrix, whose determinant
is a unit. Therefore

    v5(Disc(O_E)) = sum_{w|5} v5(Disc(O_{E_w}/Z5)).

The same applies componentwise to K and its product maximal order.
This explicitly justifies the fixed-prime interpretation of the completed
discriminant identity in Milne's proof of8.42. It is not merely the
completion of a polynomial order, nor an extra residue-degree weighted sum.

Consequently global v5(Disc(O_K)) is4 or6, with exactly the local criterion:
it is6 for S3 or the wild-quintic S0/S1 alternatives v5(h0)=1; it is4
for S2 or the other S0/S1 alternatives, including h0=0. Combining with
C78's already proved signed-support form and its c in{5,7} gives

    Disc(O_K)=-3^a*5^b*7^c,
    a an integer>=0, b in{4,6}, c in{5,7}.

##### 3. Dependencies and limits

The new T110 local theorem supplies the full p5 profiles and discriminants.
C78/E1 supplies only the previously proved global at-most-two constraint,
branch/parity lists and signed-support/7-exponent form. Its earlier
dependencies remain unchanged. Standard field/integral completion and
trace facts are stated with the correct prime5 above; the Q7 local
statement C77 is NOT applied to Q5. No C68 finite table or conditional
C67/C70/C72 argument is a substitute for a global membership premise.

No upper bound or restricted set for a, finer field classification,
enumeration completeness, reducible-field exclusion in general, or
classification of solutions is proved. Under the Beal substitution
x=B,y=A,z=C the same necessary conclusions apply to positive primitive
A^3+B^5=C^7 solutions. This is an E1 working argument, not E3 or formalization.

### Sources

#### T110 — 5-adic profiles and discriminants: source record

Checked 2026-09-09. Source-side GO: the standard bridges are accessible
with hypotheses applicable to Q5. This is source verification only, not
authorship, review, or acceptance of the T110 proof. Target E1; no E3,
finite-classification transfer, or seven-field assumption.

##### 1. Primary sources and exact bytes

Sander R. Dahmen and Samir Siksek, *On the generalized Fermat equation
x^5+y^3=z^7*, July 2024, 28-page author working paper:
<https://few.vu.nl/~sdn249/GFE357.pdf>.
Archive: `artifacts/m2/t103-putz-357-source-v1/GFE357.pdf`.
SHA-256: `8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`.
Printed and one-based PDF pages coincide. No journal publication status
or later-version claim is made.

J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author course
notes, 166 PDF pages: <https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
Archive: `artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`.
SHA-256: `de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
Printed page p is one-based PDF page p+2.

Both live URLs were opened for T110; separately streamed live bytes and
the unchanged archives have the stated matching hashes. No new PDF was
saved. The relevant source statements have no conjectural hypotheses.

##### 2. Dahmen–Siksek: exact scope, source assertions, and cautions

Equation (4), p.4, requires x,y,z in Z_p, xyz!=0, gcd(x,y,z)=1, and
x^5+y^3=z^7. Here primitivity means min(v_p(x),v_p(y),v_p(z))=0;
positivity and global integrality are not assumed. Equation (5), p.4,
defines phi(T)=15T^7-35T^6+21T^5 and
K_(p,x)=Q_p[T]/(phi(T)-eta), eta=x^5/z^7, hence eta!=0,1.
The four branches and parameter images are on p.5, Lemma 3.1 (6)–(7).

Proposition 3.6 has statement pp.8–9 and proof pp.9–10. Its coarse content
at p=5, read from the displayed field models, is as follows. Here d denotes
the exponent of the local maximal-order product discriminant; all displayed
components are totally ramified, as also seen from their Eisenstein models.

| Branch; r>=1, u in Z5* | Display and page | Coarse (e,f) multiset; d |
|---|---|---|
| S0: all coordinates units, eta mod5 in {2,3,4} | (16), p.8; (17), p.8 | [(1,1),(2,1),(4,1)]; 4, or [(2,1),(5,1)]; 6 |
| S1: 5 divides x, eta=5^(5r)u | (18)–(19), p.9 | [(1,1),(2,1),(4,1)]; 4, or [(2,1),(5,1)]; 6 |
| S2: 5 divides y, eta=1+5^(3r)u | (20), p.9 | [(2,1),(2,1),(3,1)]; 4 |
| S3: 5 divides z, eta=5^(-7r)u | (21), p.9 | [(7,1)]; 6 |

The two quadratic components in (20) remain two components even though
the source gives isomorphic field models. Finer isomorphism types and the
finite reduction classification are not T110 premises. In particular,
S0's p.9 proof invokes a short MAGMA script after reduction modulo 5^3;
S1 likewise reduces to finitely many unit parameters. Those classifications
and their code were not retrieved or reproduced in this audit.

Material transcription cautions:

- S1, p.9, separates r=s=1 from r,s>=2, but then prints representatives
  s=0,1. That conclusion is inconsistent with the preceding split and is
  not imported into T110.
- S2, p.10, ends with malformed/undefined quotient notation in the
  transport argument; this is not a usable standalone algebra identity.
- Lemma 3.1's S0 proof, p.5, prints eta=1-y^3/z^3; the defining equation
  gives denominator z^7. Definitions, not that transcription, govern.
- S3, p.10, uses ascending-coefficient polygon slope r+1/7. Its root
  valuation has the opposite sign. This convention is not an error.

The shifted-constant criterion and its zero boundary in T110's preflight
are new proof obligations, not assertions quoted from Proposition 3.6.

##### 3. Milne: standard bridges, with full applicable hypotheses

All locators below use printed pages. Q5 is complete, discretely valued,
nonarchimedean and characteristic zero; every finite extension is separable.
These are direct applications of general standard statements, not of C77
whose stated prime is 7.

| Locator | Statement and hypotheses relevant here, paraphrased |
|---|---|
| 7.31, p.120; setup p.119 | For a complete DVR A with uniformizer pi and any f in A[X], a simple residue root has exactly one root lift in A in that residue class. Monicity is not required; integrality is. |
| 7.38, p.123; 7.40, p.124 | A complete discretely valued base K has a unique extension of its absolute value to a finite separable L/K; L remains complete and discrete. For n=[L:K], abs_L(b)=abs_K(Norm(b))^(1/n). Uniqueness extends to any separable algebraic extension; conjugates have equal valuations. Infinite extensions need not be complete or discrete. |
| 7.42–7.43, p.124 | For a finite extension of such a base, [L:K]=e*f. If v_K(K*)=Z and v extends v_K, then v(L*)=(1/e)Z, and the integer-normalized valuation on L is e*v. |
| Newton setup and 7.44, p.125; proof pp.125–126 | K complete discretely valued, char(K)=0. For monic f=a0*T^n+a1*T^(n-1)+...+an with a0=1 and all ai in K, a polygon segment through (i,v(ai)) of width ni and slope si gives ni roots of valuation si, counting multiplicity. Their monic product belongs to K[T]; p.126 proves this descent using conjugate invariance. Coefficients need not be integral. |
| 7.55, pp.129–130; Remark 7.56, p.130 | K complete discretely valued and nonarchimedean. A finite L/K is totally ramified exactly when generated by an Eisenstein root. For its valuation rings A,B and any uniformizer Pi of B, B=A[Pi]; in degree e, 1,...,Pi^(e-1) is an integral basis. No Galois hypothesis. |
| 2.34, p.37 | K characteristic zero, L=K[beta] of degree m, f the monic minimal polynomial: disc(1,beta,...,beta^(m-1))=(-1)^(m(m-1)/2)*Norm_(L/K)(f'(beta)). This is a power-basis discriminant, not automatically a maximal-order discriminant. |
| 1.14, p.20; 3.37, pp.60–61 | CRT identifies a commutative ring modulo a product of pairwise comaximal ideals with the product of quotients. For commutative A-algebras B_i containing A, each finite free over A, disc((product B_i)/A)=product disc(B_i/A), by the block-diagonal trace form. |
| 8.2 and 8.4, p.136 | For a finite separable L/K and an archimedean or discrete nonarchimedean absolute value, L tensor_K K_hat is the product of all completions L_w. Norms and traces respectively become products and sums of local norms and traces. |
| 2.29, p.35; 7.25, p.116; Aside 7.30, p.119 | Integral closure in a degree-m separable extension of the fraction field of an integrally closed domain A is finite if A is noetherian, and free of rank m if A is a PID. Completion of a DVR preserves quotients modulo powers of its maximal ideal (7.25); its completion is also their inverse limit (7.30). |
| Proof of 8.42, p.151, citing (24) in 8.2 | States the completed-discriminant product for finite extensions of number fields, in abbreviated notation. Its fixed-prime maximal-order interpretation is made explicit below. The finiteness theorem itself is not a classification premise here. |

##### 4. Application cautions and completion at 5

For P(U)=sum c_j*U^j of degree n, apply 7.44 to P/c_n over Q5 even
when c_n is not a unit. Milne's points are
(n-j,v5(c_j)-v5(c_n)); normalization is a vertical translation, and
the root valuations are negatives of ascending-polygon slopes. The
normalized polynomial may not be integral, so 7.31 cannot automatically
be applied to it. Factor a zero root explicitly before finite-valuation
polygon arguments. Block descent does not by itself prove irreducibility;
the reduced-denominator/degree bounds and full degree exhaustion require
the new argument. Separability must also be proved for the actual polynomial.

Before using 2.34 for a maximal order, establish an actual uniformizer
integral basis. From 7.38, v5(Norm(b))=[L:Q5]*v(b) for the base-normalized
extension v. The tame derivative calculation requires 5 not dividing e;
it does not cover the wild quintic. Its complementary-factor and leading-
coefficient valuations are substantive T110 checks. A polynomial or
nonmaximal-order discriminant cannot replace the field discriminant.

For each number field L, the integral completion identity is

    O_L tensor_Z Z5 isomorphic to product_(w|5) O_(L_w).

It is not the literal statement of 8.2, which concerns fields. An integral
justification uses 2.29, CRT, and 7.25/7.30 by inverse limits. The display
in the proof of 8.42, p.151, has the fixed-prime ideal interpretation

    Disc(O_L/Z) Z5 = product_(w|5) Disc(O_(L_w)/Z5).

Thus global v5 is the sum of the exponents of these ideals in Z5, with no
extra residue-degree multiplier. Apply this componentwise to an etale
number-field product and use 3.37; its maximal order is the product by
coordinatewise integrality. Likewise 8.2 permits regrouping local degrees
into global degrees, but local splitting does not force global splitting
or a rational root. All such applications remain proof/review obligations.

No missing standard-source bridge was found. Source assertions, source
hashes, or the finite model table do not discharge the new universal proof.
Only this owned source record was written; no state or closed package changed.

<a id="s111"></a>

## 111. 3adic profile

Statements and finite conclusions

**C81.** For every x,y,z in Z3 with xyz nonzero, min(v3x,v3y,v3z)=0 and x^5+y^3=z^7, A=Q3[T]/(15T^7-35T^6+21T^5-eta), eta=x^5/z^7, is separable degree7. Complete (e,f) and maximal product discriminant exponent d: S0 all units (1,1),(3,2),d6; S1 3|x, r=v3x: r1 (1,1),(6,1),d6, r>=2 (1,1),(1,1),(5,1),d4; S2 3|y: (1,1),(1,1),(2,1),(3,1),d4 or (1,1),(1,1),(1,1),(2,1),(2,1),d2; S3 3|z (7,1),d6. Exact S2 criterion: r=v3y>=1, u=3^(-3r)(1-eta), G(V)=15*3^(4r)V^7+70*3^(3r)V^6+126*3^(2r)V^5+105*3^r V^4+35V^3+u, b in{1,2} congruent to u mod3, h0=G(b). v3(h0)=1 gives d4; nonzero h0 with v3(h0)>=2 OR h0=0 gives d2. All factors separately retained, including repeated pairs.

**C82.** For every signed nonzero primitive integer solution x^5+y^3=z^7, eta=x^5/z^7 and K=Q[T]/(15T^7-35T^6+21T^5-eta), the product maximal order has Disc(O_K)=-3^a*5^b*7^c with a in{2,4,6}, b in{4,6}, c in{5,7}. Exact a: all3-adic units, v3(x)=1 or3|z gives6; v3(x)>=2 gives4;3|y gives4 or2 by the C81 zero-inclusive G(b) criterion. If3|z then K is a degree7 field. These twelve distinct discriminant values form a necessary set, not a realization or field enumeration claim.

### Statement and proof

#### T111 — complete primitive 3-adic profiles and maximal discriminants

2026-09-09. Root working proof, target E1. All valuations extend v3(3)=1.
Primary standard bridges are specified in sources.md. Accepted local
dependencies: C69/E1 for S1 profiles, C71/E1 for initial S2 blocks only.
No fixed field table, seven-field membership or source classification enters.

##### 1. Exact statement

For EVERY x,y,z in Z3 with xyz!=0, min(v(x),v(y),v(z))=0 and
x^5+y^3=z^7, set eta=x^5/z^7, phi(T)=15T^7-35T^6+21T^5,
F=phi-eta and A=Q3[T]/F. Write d(A) for the valuation of the
discriminant of the PRODUCT OF MAXIMAL INTEGER RINGS of all its field
factors. A is separable of degree7 and has this COMPLETE (e,f) multiset:

| Branch | Complete (e,f) | d(A) |
|---|---|---|
| S0: all coordinates units | (1,1),(3,2) | 6 |
| S1: 3 divides x, v(x)=1 | (1,1),(6,1) | 6 |
| S1: 3 divides x, v(x)>=2 | (1,1),(1,1),(5,1) | 4 |
| S2: 3 divides y | (1,1),(1,1),(2,1),(3,1) OR (1,1),(1,1),(1,1),(2,1),(2,1) | 4 OR 2 respectively |
| S3: 3 divides z | (7,1) | 6 |

In S2 put r=v(y)>=1 and u=3^(-3r)(1-eta), a unit. Define

    G(V)=15*3^(4r)V^7+70*3^(3r)V^6+126*3^(2r)V^5
         +105*3^r V^4+35V^3+u.

Choose b in{1,2} congruent to u modulo3 and h0=G(b). If v(h0)=1
the first S2 alternative holds; if h0!=0 and v(h0)>=2 OR h0=0,
the second holds. These exhaust the possibilities. Zero is split off,
not treated as a finite valuation. Repeated pairs refer to distinct
factors; no field-isomorphism classification is asserted.

##### 2. Common algebra, Newton and maximal-basis facts

If two coordinates were divisible by3 the equation would force the third
to be divisible, contrary to primitivity. The four branches are therefore
disjoint and exhaustive. Nonzero coordinates imply eta!=0,1. Since

    phi'(T)=105T^4(T-1)^2, phi(0)=0, phi(1)=1,

F is separable in characteristic zero. CRT gives a product of its
distinct irreducible factors. Since F(0)!=0, inversion V=1/T identifies
its quotient algebra with that of

    g(V)=-V^7 F(1/V)=eta V^7-21V^2+35V-15.

Here g(0)!=0 too. Translations, nonzero variable scalings and nonzero
scalar multiples also preserve the quotient algebra over the base field.

Use ascending coefficient points (j,v(c_j)), omit zero coefficients,
and take root valuations as negatives of lower-hull slopes. Before
Milne7.44 normalize to monic: subtract the leading coefficient's valuation
from all finite heights. This leaves slopes and widths unchanged, even
when the leading coefficient is NOT a unit. The theorem permits base-field
coefficients, not only integral ones, and gives valuation-block factors
over the complete base field. It applies to both Q3 and E below.

For a width n block with root valuation s/n in lowest terms, over a base
with value group Z, let L be the field of one root. Then n divides its
relative ramification index e, while [L:base]=ef<=n. Thus e=n,f=1 and
the block is irreducible. This is a degree sandwich, not a rule that
an integer slope or repeated residue factor proves irreducibility.

For any totally ramified degree n extension L/H of complete fields used
here, with v(H^*)=Z, a uniformizer pi has v(pi)=1/n. The same degree
sandwich shows L=H(pi). In its power basis the nonzero terms a_j*pi^j
have distinct valuations modulo Z for0<=j<n. Their minimum is unique;
the sum is integral iff every v(a_j)+j/n>=0, equivalently all a_j in O_H.
Thus O_L=O_H[pi], a MAXIMAL integral power basis. The minimal polynomial
m is Eisenstein: conjugates have valuation1/n, elementary symmetric sums
give positive integral valuations of all nonleading coefficients and
the constant norm has valuation1. Milne2.34 consequently gives

    Disc(O_L/O_H)=(-1)^(n(n-1)/2) Norm_(L/H)(m'(pi)).

Here valuations of elements of H are normalized by v(3)=1, since both
H=Q3 and the unramified E below have value group Z. Unique conjugate
valuations give v(Norm beta)=n*v(beta). When3 does not divide n,
the derivative term n*pi^(n-1) has valuation(n-1)/n<1, strictly smaller
than all other terms, whose valuations are>=1. Hence the discriminant
exponent is n-1. For n=1 the rational/base factor contributes0. Wild
degrees3 and6 require their actual minimal derivatives, computed below.
Products of maximal rings have block-diagonal trace matrices, so their
discriminant exponents add.

##### 3. S0: descent from an unramified quadratic and a relative cubic

Here eta and1-eta are units, so eta=-1 modulo3. The g hull is
(0,1),(1,0),(7,0); its degree2 point has height1. There is a rational
root of valuation1 and six unit roots. Its reduction is

    g(V) mod3 = -V*(V^2+1)^3.

Take i in the algebraic closure with i^2=-1 and E=Q3(i). The polynomial
X^2+1 is irreducible over F3. Its integral root has residue degree at
least2; degree<=2 and ef=degree therefore give [E:Q3]=2,e=1,f=2.
For a,b in Q3 the residue independence of1,i shows
v(a+bi)=min(v(a),v(b)): after factoring a common power of3, a nontrivial
residue linear combination cannot vanish. Consequently O_E=Z3[i] and
its maximal basis1,i has discriminant -4, a unit. E is complete.

Shift P(U)=g(i+U) over E. The constant is exactly

    g(i)=6+(35-eta)i.

Since 35-eta lies in3Z3 and v(6)=1, residue independence makes its
valuation EXACTLY1; no special rationality assumption on eta was made.
The reduction of P has U^3 times a polynomial with nonzero constant:
i is a root of multiplicity exactly3 of the reduction of g, because
i!=0 and i!=-i in residue characteristic3. More explicitly the degree3
coefficient is35*eta, a unit. All coefficients are integral, c1,c2 are
divisible by3 and c7=eta is a unit. Thus the full lower hull is
(0,1),(3,0),(7,0). Its positive block m has degree3, root pi of
valuation1/3, and is irreducible over E with relative e=3,f=1.
The four other U roots have valuation0.

Put theta=i+pi and L=Q3(theta). It is essential to show E is INSIDE L.
The field L is complete; theta is an integral unit and its residue
satisfies X^2+1=0. Simple Hensel inside L, applied at theta with derivative
2*theta a unit, gives j in L satisfying j^2=-1 and v(j-theta)>0.
Inside the common field E(theta), i also satisfies these two properties.
The simple-root lift is unique there, so j=i. Hence E is a subfield of L,
and L=E(theta)=E(pi). It follows that [L:Q3]=6, e(L/Q3)=3 and
f(L/Q3)=2 (or directly the value group is(1/3)Z and the residue field F9).
This exhausts the entire degree6 unit block over Q3; the remaining root
is the rational root already identified. Mere containment L in E(theta)
would not have justified this conclusion.

The identity V*g'(V)-7*g(V)=105*(V-1)^2, at the root theta, gives
v(g'(theta))=1: theta and theta-1 are units, since its residue is i,
which is neither0 nor1. Factor P(U)=eta*m(U)*q(U) over E, with q monic
degree4. Each q root has valuation0, so q(pi) is a unit. Therefore

    P'(pi)=eta*m'(pi)*q(pi),  v(m'(pi))=1.

The powers1,pi,pi^2 are the maximal relative integral basis from Section2.
The relative discriminant has valuation3 in E, that is ideal3^3 O_E.
The absolute discriminant has valuation6, not3. To justify this last
step at the level of maximal orders, the discriminant tower theorem
(Sutherland, Lecture12, Proposition12.28) gives

    D(L/Q3)=D(E/Q3)^3 * Norm_(E/Q3)(D(L/E)).

Its hypotheses hold: Z3 is Dedekind, both extensions finite separable,
and the rings just proved are their integral closures. The first factor
is a unit; Norm(3^3 O_E)=3^6 Z3 since E has residue degree2.

There is also a direct determinant verification for these bases. Let
A0 be the2-by2 embedding matrix of1,i, with rows the two embeddings
sigma of E. For each sigma let B_sigma be the3-by3 embedding matrix
of1,pi,pi^2 over sigma(E). The six integral products a_k*pi^j form
a Z3 basis of O_L. With columns ordered in two triples their absolute
embedding matrix is diag(B_+,B_-)*(A0 tensor I3). Squaring determinants
gives disc(1,i)^3 times the product of the two conjugates of the relative
discriminant, precisely the displayed tower formula. Separability makes
all embeddings and determinant identities valid. This verifies the
factor2 without an assumption about a nonmaximal order. S0 has d=6.

##### 4. S1: inherited profiles, new maximal discriminants

Here eta=3^(5r)u, r=v(x)>=1, u a unit. C69/E1 applies to EVERY such
r,u and supplies exactly the profiles stated in Section1. At r>=2 its
degree5 factor is totally ramified and tame at3. Section2 gives d=4;
its two rational factors add0.

For r=1 use the invertible coordinate T=3/V. Then

    f(V)=V^7 F(3/V)/3^5=-uV^7+21V^2-105V+135.

Its constant is nonzero. Its lower hull is (0,3),(1,1),(7,0); the point
(2,1) is strictly above the last segment. Hence its sextic roots have
valuation1/6 and its rational root beta has valuation2. The sextic is
irreducible by the degree sandwich (consistent with C69). For its root
alpha, the identity 7f-V*f'=105*(V-3)^2 yields v(f'(alpha))=7/6,
since v(alpha-3)=1/6. Write f=-u*m6*(V-beta), with m6 monic minimal.
Then v(alpha-beta)=1/6, so v(m6'(alpha))=1. Alpha is a sextic
uniformizer; its maximal integral basis gives sextic discriminant6.
The rational factor adds0. The wild degree6 has not been treated as tame.

##### 5. S2: resolution of both cubic clusters

Here delta=1-eta=y^3/z^7=3^(3r)u, r=v(y)>=1, u a unit. C71/E1,
applied to this NONZERO delta, supplies three coprime blocks in S=T-1:
one root of valuation-1, three of valuation0, and three of valuation r.
The first is rational. C71 alone does not assert that either cubic block
is a field. We now resolve them, using the actual constraint v(delta)=3r.

###### The middle block always splits as a rational and a tame quadratic

Put T=2+U. The constant of F(2+U) is h=351+delta; it is zero or has
valuation k>=3. The linear coefficient is1680 of valuation1 and
the reduction is U^3+U^6. The coefficients of degrees3,6 are units,
degree7 has valuation1, and degrees2,4,5 have valuation>=1.
For nonzero h the full lower hull is

    (0,k),(1,1),(3,0),(6,0),(7,1).

All intervening points are strictly above the relevant segments.
This gives root valuations k-1 (one),1/2 (two),0 (three),-1 (one).
The positive blocks are a rational field and a totally ramified quadratic.
If h=0, factor F(2+U)=U*Q(U); Q(0)=1680!=0 and its hull is
(0,1),(2,0),(5,0),(6,1). This again gives a rational zero root, a
positive quadratic, three unit roots and the large rational root.
The whole degree6 quotient is NOT asserted to be Eisenstein.

These three positive-or-zero U roots have S=1+U a unit, so they are
exactly C71's middle degree3 block. Its other three unit U roots come
from S of valuation r (then U=S-1 is a unit). The root of negative U
valuation is the large rational root. Distinct blocks exhaust all7.
The middle quadratic is tame with discriminant exponent1.

###### The small block has the exact criterion in Section1

Set T=1+3^r V and divide F by3^(3r); the resulting polynomial is G
from Section1. Its reduction is -V^3+u, so b in{1,2}, b=u mod3,
is its only residue root, with multiplicity3. For P(W)=G(b+W),
the coefficients c0,c1,c2 lie in3Z3, c3 is a unit, and all coefficients
of higher degree lie in3Z3. Moreover

    G'(V)=105V^2(1+3^r V)^4,  v(c1)=1.

C71 shows that the remaining four V roots have valuations-r (three)
and-r-1 (one), unchanged after subtraction of the unit b. The three
small-block V roots are units and reduce to b, so their W values are
positive or zero. For completeness the low coefficient bounds already
give the initial hull segments: when v(h0)=1, (0,1) to(3,0); when
k=v(h0)>=2, (0,k) to(1,1) to(3,0). Higher coefficients have positive
height, so none changes these initial segments. The negative roots just
identified account for all remaining width4. Normalization to monic
is essential because the leading coefficient has valuation4r+1.

The first case therefore gives an irreducible wild cubic, W-root valuation
1/3. The second gives a rational factor and irreducible tame quadratic,
root valuations k-1 and1/2. If h0=0, factor P=W*Q, with Q(0)=c1!=0;
its initial hull goes(0,1) to(2,0), giving the same positive quadratic,
beside the rational zero root and the four negative roots. There are
exactly these factors, not a further splitting hidden in a cubic block.

In the wild case let pi be a root of the monic cubic m and theta=b+pi.
It is a unit and v(G'(theta))=1. Write P=a7*m*q, with a7=15*3^(4r)
and q monic degree4. The four negative roots have valuations-r,-r,-r,
-r-1, so v(q(pi))=-4r-1, exactly cancelling v(a7)=4r+1. Thus
v(m'(pi))=1. Pi is a cubic uniformizer, so Section2 gives maximal
cubic discriminant exponent3. With the middle quadratic's exponent1
and two rational fields this totals4. In the split alternative the two
tame quadratics contribute1 each and the three rational fields0, giving2.
The two quadratics are distinct factors because they belong to different
S valuation blocks, even if their fields happen to be isomorphic.

##### 6. S3 and conclusion

Here eta=3^(-7r)u, r=v(z)>=1, u a unit. The original F has coefficient
points (0,-7r),(5,1),(6,0),(7,1). Its single lower segment is
(0,-7r) to(7,1); the other points lie strictly above for every r>=1.
All roots have valuation-r-1/7. The degree sandwich gives one totally
ramified field of degree7, tame at3. A uniformizer exists in this field
and Section2 gives maximal discriminant exponent6. The negative-valued
original root itself was not claimed to be an integral uniformizer.

All branches, parameters and zero cases have now been covered. This is
one all-parameter working proof, not an independent second proof for E3.
The separate global corollary uses this local theorem and C80/E1 only.

### Global corollary

#### T111 — signed global discriminant restricted to twelve necessary values

2026-09-09. Working corollary, target E1. Dependencies: the new local
theorem in statement-and-proof.md and C80/E1, including its prior support,
sign and p5/p7 conclusions. No seven-field hypothesis or C68 table input.

##### Statement

For EVERY x,y,z in Z with xyz!=0, gcd(|x|,|y|,|z|)=1 and
x^5+y^3=z^7, let eta=x^5/z^7 and
K=Q[T]/(15T^7-35T^6+21T^5-eta). Signs of coordinates are unrestricted.
Let O_K be the product of the maximal orders of the field factors of K.
Then

    Disc(O_K)=-3^a*5^b*7^c,
    a in{2,4,6}, b in{4,6}, c in{5,7}.

The exponent a equals6 if3 does not divide xyz, or v3(x)=1, or3 divides z;
it equals4 if v3(x)>=2. If3 divides y, use r=v3(y),
u=3^(-3r)(1-eta), G and b as in the local theorem: v3(G(b))=1 gives
a=4; G(b)!=0 with v3(G(b))>=2 OR G(b)=0 gives a=2.
Furthermore, if3 divides z, K is an irreducible degree7 field over Q.
C80 separately retains5|z. No irreducibility conclusion for7|z is added:
the S3 alternative at7 can be a split local algebra of degrees1,6.
There are twelve DISTINCT possible numbers in the displayed set by
unique factorization, since there are3*2*2 choices of exponents. This is
a NECESSARY set, not a claim that every choice is realized, that there are
only twelve fields, or that any listed finite collection of fields is complete.

##### Proof, including integral completion

The integer primitivity hypothesis makes at least one coordinate a3-adic
unit. Thus the local theorem applies to the embedding in Z3. It proves
separability and degree7 independently of any global field-list hypothesis.
Write K as the product of its number fields K_j. Over Q3 these split
as products of finite completions (Milne8.2); they are precisely the fields
of the polynomial's local factorization. Consequently, if the local
algebra is one degree7 field as in S3, K cannot have more than one
nonzero global factor. Every such factor has positive-dimensional
scalar extension and scalar extension preserves products. This proves3|z
implies irreducibility; the converse is not asserted.

For each number field K_j, O_(K_j) is finite free over Z. Hence
O_(K_j) tensor Z3 identifies with its inverse limit modulo3^n. Factoring
(3) in this Dedekind ring and applying CRT decomposes that limit over
the finitely many primes above3. Each factor is the completed DVR,
the maximal integer ring of the corresponding completion. Thus

    O_K tensor Z3 = product of all local maximal integer rings.

The global integral trace matrix extends to its Z3 trace matrix; traces
commute with scalar extension and add over products (Milne8.4). Its
determinant therefore has3-adic valuation equal to the sum of the local
maximal-order exponents, NOT an arbitrary polynomial discriminant.
Equivalently Sutherland Lecture12 Proposition12.16 is the fixed-prime
discriminant-completion identity for each K_j, with product trace matrices
giving the same statement for K. Its Dedekind, finite separable and
integral-closure hypotheses all hold here.

The local table and its zero-inclusive criterion now give a and its
listed values. C80/E1 already proves the negative sign, absence of all
other prime factors, b in{4,6} and c in{5,7}, for this same signed domain
and this same maximal product order. Combining these exact statements
gives the displayed finite set. No enumeration or existence input enters.

##### Non-conclusions

The local S1/S2 algebras can have at least three factors while a global
field has only one; local splitting does not contradict C78's at-most-two
GLOBAL fields. In particular this proof does not turn conditional C70/C72
into unconditional3 does not divide xy. Completeness of a global septic
list and exclusion of reducible global algebras remain separate premises.
No generalized-Fermat solution theorem or Beal proof/disproof is claimed.

### Sources

#### T111 — 3-adic profiles and discriminants: primary-source record

Checked 2026-09-09. Source-side GO: precise standard bridges, including
the relative discriminant tower, are available. This is not authorship,
review, or acceptance of T111's parameter proof. Target E1 only; no finer
local classification, seven-field hypothesis, or global enumeration is
accepted from these sources.

##### 1. Bibliographic identity, versions, and pinned bytes

Sander R. Dahmen and Samir Siksek, *On the generalized Fermat equation
x^5+y^3=z^7*, July 2024, 28-page author working paper:
<https://few.vu.nl/~sdn249/GFE357.pdf>.
Archive: `artifacts/m2/t103-putz-357-source-v1/GFE357.pdf`.
SHA-256: `8b69da80fe79959ed1e05d35b613f7f728f599571b8f84f0a0d29c78e4c205c6`.
Printed pages equal one-based PDF pages. No journal or later-version status
is asserted.

J. S. Milne, *Algebraic Number Theory*, v3.08, 2020-07-19, author course
notes, 166 PDF pages: <https://www.jmilne.org/math/CourseNotes/ANTc.pdf>.
Archive: `artifacts/m2/t105-3adic-s1-proof-v1/references/Milne-ANT-v3.08.pdf`.
SHA-256: `de2066ee7a319c0e6e521895a7e9e9567c2804bcafc0c8e67c417e508f2bc26b`.
Printed page p is one-based PDF page p+2.

Andrew V. Sutherland, MIT 18.785 *Number Theory I*, Fall 2021,
Lecture 12, *The different and the discriminant*, dated 2021-10-20,
10-page author lecture notes:
<https://math.mit.edu/classes/18.785/2021fa/LectureNotes12.pdf>.
Archive: `artifacts/m2/t111-3adic-profile-v1/references/Sutherland-18.785-2021-Lecture12.pdf`.
SHA-256: `03bd2440253bf2084ce8b060ad5d592fa47a7e89e9a06c8c0a24da7446bcb061`.
Printed and one-based PDF pages coincide.

All three live primary URLs were checked for T111. Streamed live hashes
match the listed archives. Only the newly authorized Sutherland copy was
downloaded; the two older archives remain unchanged. Relevant standard
statements are unconditional, with assumptions specified below.

##### 2. Dahmen–Siksek Proposition 3.7: exact scope and source assertions

Equation (4), p.4, requires x,y,z in Z_p, xyz!=0, gcd(x,y,z)=1, and
x^5+y^3=z^7. Local primitivity is min(v_p(x),v_p(y),v_p(z))=0;
positivity and global integrality are not required. Equation (5), p.4,
defines phi(T)=15T^7-35T^6+21T^5 and
K_(p,x)=Q_p[T]/(phi(T)-eta), eta=x^5/z^7, so eta!=0,1.
The branch definitions and parameter images are on p.5, Lemma 3.1 (6)–(7).

Proposition 3.7 is stated on p.10 and proved on pp.10–11. Its coarse
content read from the displayed local field models is below; d is the
exponent of the maximal-order product discriminant, not a polynomial
discriminant or a discriminant square class.

| Branch and parameter; r>=1, units in Z3* | Source locator, p.10 | Coarse (e,f) multiset; d |
|---|---|---|
| S0: all coordinates units, eta congruent to 2 modulo 3 | (i), (22) | [(1,1),(3,2)]; 6 |
| S1: 3 divides x, eta=3^(5r)u, r=1 | (ii), (24) | [(1,1),(6,1)]; 6 |
| S1: same, r>=2 | (ii), (23) | [(1,1),(1,1),(5,1)]; 4 |
| S2: 3 divides y, eta=1+3^(3r)a | (iii), (25) or (26) | [(1,1),(1,1),(2,1),(3,1)]; 4, or [(1,1),(1,1),(1,1),(2,1),(2,1)]; 2 |
| S3: 3 divides z, eta=3^(-7r)u | (iv), (27) | [(7,1)]; 6 |

For the preflight convention delta=1-eta=3^(3r)u in S2, the source's
unit is a=-u. Proposition 3.7 does not classify every arbitrary nonzero
delta in 3Z3; the primitive S2 parameter image has v3(delta)=3r.

The source refers S0/S3 back to the preceding proposition's strategy,
reduces S1 with r=1 to a modulo 27, and reduces S2 to a modulo 27 and
r=1 versus r>=2. Its finer field types and finite classification steps
are not T111 premises; no classification script was retrieved or run.
On p.11 the S1 text prints f'(theta)=3^(-7/6), where the intended
statement concerns the absolute value. The polynomial identity
7f-T*f'=105(T-3)^2 and the valuation convention must be checked directly.
The new zero-inclusive shifted-constant criterion is not quoted from
Proposition 3.7.

##### 3. Milne standard bridges and their Q3/relative applicability

Q3 and every finite extension of Q3 are complete, discretely valued,
nonarchimedean and characteristic zero; their residue fields are finite
and perfect. All finite extensions in use are separable. The following
are general standard statements, not earlier claims applied at a new prime.

| Printed locator | Exact relevant hypotheses and content, paraphrased |
|---|---|
| Proposition 7.31, p.120; setup p.119 | A complete DVR A with uniformizer pi; any f in A[X], not necessarily monic. A simple root modulo pi lifts to exactly one root in A in that residue class. |
| Theorem 7.38, p.123; Corollary 7.40, p.124 | For a complete discretely valued base K and finite separable L/K of degree n, the absolute value extends uniquely; L is complete and discrete, and abs_L(b)=abs_K(Norm(b))^(1/n). Uniqueness extends to a separable algebraic closure and makes conjugate valuations equal. |
| Corollary 7.42 and Remark 7.43, p.124 | For such a finite extension, [L:K]=e*f. Extending the base-normalized v_K(K*)=Z gives v(L*)=(1/e)Z; the integer-normalized valuation on L is e*v. |
| Newton setup and Proposition 7.44, p.125; proof pp.125–126 | K complete discretely valued of characteristic zero. For monic f=a0*T^n+...+an, a0=1, ai in K, a segment through (i,v(ai)) of width ni and slope si gives ni roots of valuation si, with multiplicity. Their monic product belongs to K[T]. Coefficients need not be integral; the proof on p.126 supplies factor descent. |
| Proposition 7.50, pp.127–128 | K complete discretely valued, K and its residue field k perfect; an algebraic overfield with residue field l is fixed. Its finite unramified subextensions correspond to finite subextensions of l/k. The p.128 construction uses a monic lift of a separable irreducible residue polynomial. |
| Proposition 7.55, pp.129–130; Remark 7.56, p.130 | Over a complete discretely valued nonarchimedean K, a finite extension is totally ramified iff generated by an Eisenstein root. If A,B are the valuation rings of a finite totally ramified L/K and Pi is any uniformizer of B, then B=A[Pi]. Thus in degree e its powers 1,...,Pi^(e-1) are an integral basis over A. |
| Proposition 2.34, p.37 | K characteristic zero, L=K[beta] of degree m, f the monic minimal polynomial: the power-basis discriminant is (-1)^(m(m-1)/2)*Norm_(L/K)(f'(beta)). A maximal-order basis must be established separately. |
| Section 4, p.68; Proposition 4.1(a),(c), p.69 | For A Dedekind and B its integral closure in a finite separable L/Frac(A), ideal norms satisfy N(P)=p^f, N(aB)=a^[L:K], and N(beta B)=Norm(beta)A. Parts (a),(c) require no Galois hypothesis. |
| Theorem 1.14, p.20; Lemma 3.37, pp.60–61 | CRT for pairwise comaximal ideals. Discriminants multiply for products of commutative A-algebras finite free over A, using the block-diagonal trace form. |

Application to E=Q3(i), i^2=-1: X^2+1 is irreducible and separable over
F3, so 7.50's monic-lift construction gives the unramified quadratic,
with residue F9. Identifying O_E=Z3[i] also has a direct basis check:
disc(1,i)=-4 is a unit; use finite freeness from 2.29, p.35, and
the change-of-basis discriminant identity 2.23, p.33. These are standard
applications, not a classification of the parameter-dependent sextic.

In particular, recovering the chosen i in Q3(theta) is not automatic
from an abstract residue-degree claim. The new proof must apply 7.31
inside that complete finite root field (7.38), and identify the lift in
a common valued overfield. Once L/E is proved totally ramified cubic,
7.56 applies over A=O_E and gives the relative maximal basis 1,Pi,Pi^2.

##### 4. Exact discriminant-tower bridge

Sutherland Proposition 12.28, p.10, uses the AKLB setup on p.1:
A Dedekind, K=Frac(A), L/K finite separable, B the integral closure of
A in L. Additionally M/L is finite separable and C is the integral
closure of A in M. Its discriminant-ideal formula is

    Disc(C/A)=Disc(B/A)^[M:L] * N_(B/A)(Disc(C/B)).

No Galois, total ramification, monogenic-order, or number-field-only
hypothesis is imposed. The proof is referred to Serre, *Local Fields*
(1979), Proposition III.8; that book was not retrieved in this audit.
No numbered tower formula was located in the bounded Milne inspection;
12.28 is the precise primary lecture-note statement used here.

Conditional application, with names adapted to T111: if E=Q3(i),
[L:E]=3, and the relative **maximal-order** discriminant is 3^3 O_E, then

    Disc(O_L/Z3)=Disc(O_E/Z3)^3 * N_(E/Q3)(3^3 O_E)=3^6 Z3.

The first factor is a unit ideal. The norm doubles the exponent by
Milne 4.1(a), or N(P)=p^f with f(E/Q3)=2. The relative exponent 3
and the actual field inclusion E subset L are still T111 obligations.
An explicit embedding/trace-determinant derivation can instead start
from Milne 2.26, p.34, with integral product bases; it must not substitute
the discriminant of a nonmaximal order.

For the tame bridge in the same AKLB setup, Sutherland Theorem 12.17,
p.6, identifies the discriminant ideal with the norm of the different.
Theorem 12.27, p.10, assumes the residue extension at q over p separable
and gives v_q(Different)>=e_q-1, with equality iff q is tame (upper
bound e_q-1+v_q(e_q)). Thus a totally ramified tame field has discriminant
exponent e-1. At p=3 this does not cover the cubic or sextic wild cases.
The 12.27 proof is assigned to Problem Set 6, not reproduced there.

##### 5. Normalization, products, and global completion

Apply 7.44 over Q3 or E only after dividing by the actual leading
coefficient, even when it is a nonunit. For ascending coefficients c_j,
Milne's points are (n-j,v(c_j)-v(c_n)); root valuations are negatives
of ascending-polygon slopes. Factor zero roots before assigning finite
valuations. Descent gives valuation blocks, not automatic irreducibility;
degree bounds, exhaustion, and separability remain new proof checks.
Use the relative norm degree [L:E], not [L:Q3], in the relative derivative
calculation; apply the tower norm only afterward.

Milne 8.2 and 8.4, p.136, give the field-completion product and norm/trace
compatibility for any finite separable extension with an archimedean or
discrete nonarchimedean base absolute value. The integral identity for
a number field H is separately required:

    O_H tensor_Z Z3 isomorphic to product_(w|3) O_(H_w).

Finite freeness (Milne 2.29, p.35), CRT, and DVR completion/quotients
(7.25, p.116; Aside 7.30, p.119) support its inverse-limit justification.
Sutherland Proposition 12.16, p.5, explicitly states under AKLB, at each
nonzero prime p of A,

    Disc(B/A) A_hat_p = product_(q|p) Disc(B_hat_q/A_hat_p).

Its proof refers to the integral-completion decomposition as Corollary
11.26 and uses trace determinants. Here the exact statement of 12.16 is
verified; Lecture 11 was not newly retrieved. Milne's proof of 8.42,
p.151, states the same discriminant product in abbreviated notation.
For A=Z,p=3, global v3 is the sum of the local discriminant exponents
in Z3; no extra residue-degree weight is inserted at this stage. For a
finite etale product, use these statements componentwise and 3.37;
coordinatewise integrality identifies its maximal order with the product.

No missing standard-source bridge remains. None of the source assertions,
hashes, or coarse table rows accepts the new universal proof. Only this
record and the specifically authorized Sutherland archive were written;
no state, Git metadata, proof/review file, or closed package was changed.

