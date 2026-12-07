# Local calculations for the signed \((3,4,5)\) classification

The full `make verify` and `make reproduce` targets include this replay.
Run `make source-345` for the standalone check from the supplement root
with Python, SymPy and SageMath available. Set `SAGE_PYTHON` for a custom Sage
interpreter. The reference replay used Python 3.12.3, SymPy 1.12 and
SageMath 10.9. It took about 24 seconds.

The paper uses the published Theorem 1.1 of Siksek and Stoll. The
standalone scripts here reproduce the local exclusions in §5 and the
finite partial Selmer computations in §6. The global point classifications
on the quotient curves enter through the published theorem. The historical
Magma implementation remains unidentified. [Revised author text, 4 July 2011](https://www.mathe2.uni-bayreuth.de/stoll/papers/345-revised.pdf) · [Journal article](https://doi.org/10.1112/blms/bdr086)

## Forms and local refinement

`edwards-vectors.txt` records the binomially normalized coefficients in
Table 1. The scripts compute the Hessian and transvectant and check
\(f_i^2+g_i^3+h_i^5=0\) in exact arithmetic. The lists in §5–6 group
each sign pair together. The list just before Theorem 4.1 appends
the negative copies. For example, application labels 2, 3 and 5
correspond to indices 28, 2 and 3 of the appended list. The code
checks the displayed factorizations for all three examples and the
factorization degrees for the other applications.

On p. 10 of the revised author text the transition just before
Lemma 3.6 prints \(x_0+a p^n\). The complete set of children of
\(x_0\bmod p^{n-1}\) is \(x_0+a p^{n-1}\bmod p^n\) for \(0\le a<p\).
In particular \(1\bmod 3\) has children \(1,4,7\bmod 9\).
`section5.py` tests both projective charts and checks all 18 local
emptiness cases and the eight parity exclusions modulo \(2^8\).
Its positive control checks \(f(1)=4\) for \(f(x)=x^4+x+2\) at \(p=3\).
The candidates \(0,3,6\) from the printed first step all give a
nonsquare residue. The verified exclusions leave exactly the published
23 application cases.

In the §6.2 map, division by \(u^{10}\) gives
\((y_1/u^5)^2=20736+(v/u)^{10}\). Thus on \(u\ne0\) the abscissa on
\(Y^2=X^5+20736\) is \(X=(v/u)^2\) and \(Y=y_1/u^5\).

## Thirteen quintic cases

`quintic.py` factors each degree-30 polynomial into factors of
degrees 6 and 24 over the stated quintic field \(K\). Write \(F,G\)
for the factors after clearing denominators and \(F G=m f\) for
the checked identity. Outside the primes above the discriminant,
leading coefficient and clearing integers, the two factors have
disjoint reductions on the projective line and \(m\) is a unit.
On a primitive pair with \(f\) a nonzero square, the valuation
of \(F\) is therefore even there. The code enumerates all classes in
\(K(S,2)\) for this support \(S\) using Sage's `proof=True` arithmetic.
It computes \(\operatorname{Norm}_{K/\mathbf Q}(F)=c f\) by a resultant
and uses the resulting norm condition on the square class of \(F\).
The complementary factor is determined in square classes by \(m f=F G\).

Both projective charts cover the local line at every prime.
On \(x_0+p^n\mathbf Z_p\) an integral polynomial \(P\) at a place
above \(p\) of ramification index \(e\) satisfies
\[
 v(P(x)-P(x_0))\ge \min\{v(P'(x_0))+en,\;2en\}.
\]
The bound fixes the valuation and unit square class once it reaches
the required precision. An odd residual characteristic needs one
unit digit, and at \(2\) the modulus \(\mathfrak p^{2e+1}\) suffices
by Hensel's lemma. The search keeps every compatible class on
any ball still unresolved at its depth cutoff. At the real places
it uses exact root isolation and signs between consecutive roots.
Each case ends with an empty set. All places used belong to the
source's set of primes below 100, infinity and leading-coefficient
primes. Cases 24 and 40 use the latter primes 131 and 827,
respectively.

## Ten rational-factor cases

`q_factors.py` obtains the possible valuations from the scalar
and the pairwise resultants in both charts. It enumerates the sign
and prime-parity choices in the resulting rational square classes,
using the common rational scaling on the odd-degree factors.
On each local ball a factor class is fixed by its valuation and
unit residue. With exactly one undetermined factor the requirement
that the product be a square determines its possible class. With
more than one undetermined factor the ball is refined. The script
also checks an exact local witness for every retained class at
every required place.

The sets have one member for \(i=2,36,3,17,47\) and two members for
\(i=5,6,31,32,49\). The program checks all 15 representatives,
with 377 finite-place witnesses and 15 real witnesses.
