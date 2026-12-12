# Fourth powers with two different odd-prime marks

Let \(A,B,C\) be positive integers, let \(x,y,z\ge3\) be integers, and put
\(H=A^x+B^y=C^z\). A mark is a divisor of the assigned exponent. Assign
one mark 4 and two distinct odd-prime marks \(p,q\ge f\), in any order.
The exact finite results include every gcd, unit, position, equal
summand and eligible marking. Each value triple is counted once after
sorting the two summands. A presentation includes the ordered bases and
original exponents, with all eligible assignments retained.

| \(f\) | Inclusive cap | Value triples | Ordered presentations | Value triples with fourth total | First height | First fourth-total height |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | \(2^{60}\) | 34 | 657 | 10 | \(2^{13}\) | \(2^{16}\) |
| 5 | \(2^{120}\) | 46 | 1,035 | 15 | \(2^{21}\) | \(2^{36}\) |
| 7 | \(2^{176}\) | 27 | 1,282 | 4 | \(2^{29}\) | \(2^{92}\) |
| 11 | \(2^{264}\) | 31 | 1,406 | 4 | \(2^{53}\) | \(2^{144}\) |
| 13 | \(2^{324}\) | 34 | 1,500 | 6 | \(2^{53}\) | \(16\cdot15^{52}\) |

Every listed equation has a common prime divisor of its bases, and none
has a unit base. Every first height in the table has exactly one value
triple within its placement convention. The complete comparison includes
the term gcd, reduced ratio, all ordered original presentations and each
presentation's base gcd. [Exact comparison](comparison.json)

## Complete enumeration

For any nonunit value marked \(m\), its original presentations are
recovered by taking all prime valuations of the value. Their gcd is the
largest exponent of a perfect-power representation, and every divisor
of that gcd which is at least 3 is an exponent option. An allowed mark
must then divide that option. Equivalently, a power marked \(m\) has an
exact \(m\)-th root. The prime support of a value is the prime support of
every one of its possible bases.

For distinct \(p<q\), the nonunit values \(X=a^p,Y=b^q\) determine the
fourth-marked value as \(X+Y,X-Y>0\), or \(Y-X>0\). The sum branch is
cut off at \(H\) and the difference branch has height \(\max(X,Y)\).
It includes fourth-marked value 1. If an odd-marked value is 1, its
mark is arbitrary subject to the floor and distinctness. The other
nonunit odd-marked value \(V\) has a fourth-marked neighbour \(V\pm1>0\)
within the height bound. A double unit would give height 2, which
cannot support any of the marks. All of these cases enter both searches.
[Scope and residue identities](preflight.md)

The inverse-progression search partitions the two odd bases by
dyadic valuation. It first cancels the shared power of 2 and applies
the exact fourth-power residue condition to the normalized low bits.
It then inverts the odd power map at primes where the exponent is
coprime to the group order and traverses the resulting base
progressions. The final fourth-power test uses two integer square
roots followed by exact equality. The independent search constructs
CRT buckets by directly powering all relevant base residues, queries
all allowed shifted fourth residues in each orientation, and uses an
integer fourth root. Both searches partition the pivot intervals
and apply the inclusive height bound to the exact terms. They agree
on the full value, mark and gcd charts. [Inverse progressions](progressions.cpp) ·
[Independent CRT method and replay](independent/method.md)

The full progression search took 35.427 seconds and the full CRT
search took 408.489 seconds. The paired small controls and sampled
dominant pivot intervals passed. Restriction to \(2^{60}\) reproduces
all 20 previously covered \((p,q,\text{value triple})\) entries in
C585 and C595. The two historically omitted pairs \(\{3,5\}\) and
\(\{3,7\}\) yield 13 and 4 labelled entries in that restriction. At
the remaining four floors the restrictions to \(10^{27}\) match
all 24, 8, 4 and 2 covered labelled entries in C595, respectively.
For example, the floor-5 row has 22 value triples through \(10^{27}\)
and 24 additional value triples through \(2^{120}\). C596 already
gives the qualified general \(10^{27}\) exclusion. [Complete overlap](comparison.json) ·
[C595 and C596](../../../reports/2026-10-15-t427-complete-height27-quartic-prime-census.md)

## Minima from common-prime valuations

In any nonprimitive equality, let \(\ell\) divide the term gcd.
Its minimum valuation \(d\) occurs twice. It is a multiple of the
product of the two marks in those positions. Since their product is
at least \(4f\) in each of the five scopes, \(H\ge 2\ell^{d}\ge
2^{4f+1}\). At the unrestricted first height the unique value triple
has equal summands and is \(2^{a}+2^{a}=2^{a+1}\). For floors 3, 5,
7, 11 and 13 the respective \(a\) are 12, 20, 28, 52 and 52.
The floor-11 exception to \(a=4f\) follows from the two possible
minimum valuations 44 and 52. At 44 the normalized possibilities
for the remaining term are 2, 80 and 82. The restored valuations are
45, 48 and 45, none divisible by a remaining odd prime at least 11.
[Independent minimum and diagonal argument](independent/method.md#a-sharp-nonprimitive-threshold-and-its-first-delayed-case) ·
[Full valuation charts](minima.json)

With the fourth mark on the total, the first four minima are the
diagonals at the listed heights. At floor 13 the unique first value
triple is
\[
15^{52}+15^{53}=16\cdot15^{52}=(2\cdot15^{13})^4 .
\]
The assigned marks are 13, 53 and 4 in that order. The first exponent
can be 13, 26 or 52 and the other two are 53 and 4. Both summand
orders give six presentations, each with base gcd 15. This total lies
strictly below \(2^{248}\), the first fourth-total diagonal.
[All presentations](comparison.json)

For a fourth total, write the marked values as \(X=A_0^p,Y=B_0^q,
H=C_0^4\). When both summands have the minimum \(\ell\)-valuation \(d\),
the algorithm uses \(d=pqj\) for \(j\ge1\) and enumerates two
\(\ell\)-unit cofactors \(a^p,b^q\). It tests the exact restored sum
\(\ell^d(a^p+b^q)\). When the total and the \(p\)-marked summand have
the minimum, \(d=4pj\). The normalized sum is \(a^p+\ell^{e-d}b^q\)
where \(\ell\nmid a\) and \(e=q(\lfloor d/q\rfloor+1)\).
All higher valuations of the other summand are included by allowing
\(\ell\mid b\). Here \(\ell^d\) is a fourth power, so the normalized
sum itself is tested. For either case \(\ell\) lies below the exact
\((4f)\)-th root of \(\lfloor H_{\max}/2\rfloor\), inclusively.
The nested indices give a finite chart for every chosen cap. Counting
duplicates across common primes leaves a set of value triples.
Charts at the five first heights agree with the corresponding
restrictions of both full searches. [Bounded exact search](minima-bounded.py) ·
[Raw valuation results](minima.json)

## A fourth-total family with a free prime floor

Let \(f\ge13\) be any prime. Suppose \(X+Y=H\) is nonprimitive,
\(X,Y\) have distinct odd marks \(p,q\ge f\), \(H\) has mark 4, and
\(H\le16\cdot15^{4f}\). Let \(g\) be the next prime after \(f\).
Since \(15^4<2^{16}\) and \(g\ge17\), we have
\(16\cdot15^{4f}<2^{fg+1}\). Any common prime attaining its
minimum on both odd-marked terms gives \(H\ge2^{pq+1}\ge2^{fg+1}\).
Thus each common prime attains its minimum on the fourth total and
exactly one odd-marked term. Consequently the term gcd \(D\) and
height have the form
\[
D=M^{4p}N^{4q},\qquad H=D T^4,\qquad
\gcd(M,N)=\gcd(T,MN)=1,\qquad T\ge2.
\]
Here \(M,N\) collect the common primes with minimum on \(X,Y\),
respectively. The equality \(H\ge2D\) gives \(T\ge2\), and the height
cap gives \(T M^pN^q\le2\cdot15^f\). Since \(M^pN^q\ge(MN)^f\), it
follows that \(2\le MN\le15\). If \(MN=15\), equality forces \(T=2\)
and every factor greater than 1 among \(M,N\) to have its mark equal
to \(f\). The marks are distinct, so only one factor is greater than
1. Reorder to obtain \(M=15,N=1,p=f\). The \(p\)-marked summand
divided by \(D\) is a \(p\)-th power below 16, hence equals 1.
The other normalized summand is 15. The unique value triple in the
\(MN=15\) branch is
\[
(15^{4f},15^{4f+1},16\cdot15^{4f}).
\]
It is admissible exactly when \(4f+1\) has a prime divisor at least
\(f\). The branch \(MN\le14\) remains subject to separate arithmetic.
The same constructive identity comes from \(w=t^4-1\), \(t\ge2\),
and \(w^{4p}+w^{4p+1}=(tw^p)^4\). If a distinct odd prime \(q\)
divides \(4p+1\), the second summand admits mark \(q\).

The exact nonprimitive fourth-total charts through \(16\cdot15^{4f}\)
for all prime floors \(13\le f\le59\) contain just the predicted
endpoint at \(f=13,17,23,37,43,53,59\), and are empty at
\(f=19,29,31,41,47\). The endpoint marks for the second summand
are \(53,23,31,149,173,71,79\), in the order of the seven floors.
The calculation also checks the \(MN\le14\) branch at each of these
finite floors. There are 102,223,591 normalized pair incidences across
the twelve envelope charts, counted by common prime and marked valuation
case. [All twelve finite charts](minima.json)

## Transfer to original exponents

At any of the five caps, suppose each exponent admits a mark in
\(\{4\}\cup\{p:p\ge f,\ p\text{ an odd prime}\}\). If one exponent
admits mark 4, a simultaneous choice using it falls into three
branches. The distinct-odd branch is the finite census. When the two
odd marks coincide, move the odd-marked terms to one side with their
appropriate signed bases. For repeated prime \(p\ge5\), C557 excludes
nonzero signed primitive \(u^p+v^p=w^2\), and the fourth total is a
square. At repeated 3, C559 supplies the signed primitive
\((3,3,4)\) exclusion. If two marks are 4, C561 covers each position
with the third exponent at least 3. Exponent division preserves
positivity, each powered value, height and primitivity. These
conclusions use the exact source domains retained in C557, C559 and
C561. [Darmon–Merel, Main Theorem §2, published 1997](https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf) ·
[Bruin, Theorem 1, p. 170, ANTS 2000](https://link.springer.com/chapter/10.1007/10722028_9) ·
[Bennett–Ellenberg–Ng, improved Theorem 1](https://personal.math.ubc.ca/~bennett/BeElNgdraftFINAL.pdf) ·
[Recorded quartic source conditions](../../../reports/2026-10-14-t407-complete-quartic-source-exponent-filter.md)

For three distinct odd marks the corresponding five exclusions are
C7144. Hence, within each cap a primitive solution admitting three
marks in the indicated set must have no exponent divisible by 4 and
must repeat an odd prime in every simultaneous choice of marks.
[C7144](../t1071-three-mark-staircase/result.md)
