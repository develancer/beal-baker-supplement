# Specializing the Fano quotient on the original parameter

Write \(h_t(V)=V^7-35V^6+315V^5-15^6t\), the polynomial in
\(V=15T\). Work over the open \(t(t-1)\ne0\) on the affine line.
The derivative is \(7V^4(V-15)^2\); evaluation at the two critical
points gives \(-15^6t\) and \(15^6(1-t)\). Taking the product of
the derivatives at all seven roots, with the discriminant sign
\((-1)^{21}\), gives
\[
\operatorname{disc}(h_t)=-7\bigl(7^3\,15^{18}t^2(1-t)\bigr)^2.
\]
The two orientations of the orderings therefore become defined over
\(K=\mathbb Q(\delta)\), \(\delta^2=-7\). An orientation is specified by
the sign of the Vandermonde after division by
\(7^3\,15^{18}t^2(1-t)\delta\).

The geometric monodromy on the seven roots is \(A_7\).
In complex coordinates the cover branches at \(0,1,\infty\)
with one ramified point of degree \(5,3,7\), respectively.
For \(0\) and \(1\), this follows from the derivative and the respective
critical values. At infinity it follows from the degree of the polynomial.
The two loops around \(0\) and \(1\) generate the monodromy. Their cycle
types are a 5-cycle and a 3-cycle, with product a 7-cycle up to inversion
and choice of the loops. The two supports intersect in one label since
their union contains the support of a 7-cycle. Up to simultaneous
relabelling the two branch cycles are thus \((0\,1\,2\,3\,4)\) and
\((4\,5\,6)\). The finite check in fano_branches.py generates their
group and finds every even permutation.

On the nonbranch open, the scheme of ordered roots of a separable
monic polynomial is a finite étale torsor for the permutation group.
This follows by splitting the polynomial étale locally, where that
scheme is the constant set of distinct orderings. With either
Vandermonde orientation over \(K\), it is a connected \(A_7\) torsor.
Take its quotient by the stabilizer of a labelled Fano plane in
that orientation. The quotient over the nonbranch open is the
finite étale scheme of the fifteen oriented planes in the fibre.
In particular its points over a field in a fibre are precisely the
planes fixed by the Galois action on the specialized roots. This
criterion does not require the numerical values of a particular
resolvent generator to be distinct at the specialized parameter.

Suppose that the degree-seven field of the specialization is pure,
\(\mathbb Q(\sqrt[7]{r})\), for one of the six nonsplit radicals in
the field list. The seventh root generates the field because the
polynomial is Eisenstein at \(3\) or \(5\) for the given representatives.
Its normal closure is
\(\mathbb Q(\sqrt[7]{r},\zeta_7)\) of degree \(42\), since the
degree-seven and degree-six extensions have trivial intersection.
Label the seven conjugates by \(\mathbf F_7\), using the conjugates
of this radical. The Galois action on the roots of \(h_t\) is the
same labelled action, since a root of \(h_t\) generates the field.
Every element acts by \(i\mapsto mi+b\) with \(m\ne0\).
The element
\(\sum_{m=1}^6\chi(m)\zeta_7^m\) has square \(-7\).
Its stabilizer consists of precisely the maps with square multiplier.
Consequently this is the action over \(K\).

The translates of \(\{1,2,4\}\) and \(\{3,5,6\}\) are two Fano
planes. Every square multiplier preserves both. Their stabilizers
are even, and negation interchanges the two planes by an odd
permutation. The group over \(K\) therefore fixes a plane of
each orientation. All of these finite facts are checked in
fano_branches.py. The fibre over \(t\) has a \(K\)-point on either
oriented quotient.

The explicit identification of one smooth projective quotient
with its plane quartic uses the isomorphism of function fields in
the pure-field supplement. Since it preserves \(t\), it preserves
the fibre at every parameter. Extending an isomorphism of function
fields of smooth projective curves leaves no exceptional point
when a displayed rational formula has a zero denominator.
