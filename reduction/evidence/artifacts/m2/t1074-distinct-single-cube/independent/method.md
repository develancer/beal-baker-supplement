# Single-cube methods and replay

The paper handles unit bases before the bounded search. For the remaining
cases put $H=2^{120}$ and $X=a^p$, $Y=b^q$ with $a,b\ge 2$. The
higher-mark pairs are distinct primes $5\le p<q$ and pairs $p=4$
with prime $q\ge11$. Since $2^q\le H$, the largest eligible prime
is 113. For each $2\le b\le\lfloor H^{1/q}\rfloor$, the positive
cube targets are $X+Y$ with $2\le a\le\lfloor(H-Y)^{1/p}\rfloor$
and $|X-Y|>0$ with $2\le a\le\lfloor H^{1/p}\rfloor$. The heights
are $X+Y$ and $\max(X,Y)$ respectively. The cube residues are closed
under negation, so testing $X-Y$ modulo each filter covers both
orientations of the difference.

The period-bucket program groups the base residues
$\alpha$ of one period $M$ by $\alpha^p\bmod M$. At fixed $Y$, it
visits the buckets that can give a cube in each stream. For each
representative $\alpha$, masks describe the further residue
conditions on $k$ in $a=\alpha+kM$. Each surviving pair goes through
an exact height test and a GMP cube-root test.
[Period-bucket source](periodic.cpp)

The forward program finds the complete local
preimages $a^p\equiv w^3\mp Y\pmod m$ by iterating the base residues
at each modulus. It builds their simultaneous preimages by
successive CRT lifts. For an existing representative $r\bmod M$
and a new preimage $s\bmod m$, the unique lifted representative
is $r+M((s-r)M^{-1}\bmod m)$. Representatives in each product
period are distinct. A representative beyond the interval's upper
endpoint can be dropped, since further lifts only increase it.
For each retained representative the forward program runs through
its progression in the exact signed interval and tests the tail
conditions directly on the base residues. [Forward source](../progressions.cpp)

The forward program brackets the base bounds with integer binary
search and tests cubes in unsigned 128-bit arithmetic. For positive
target $n$, Newton iteration starts at a power of two greater than
the cube root. The arithmetic-geometric mean inequality for
$r,r,n/r^2$ shows that the next integer iterate
$\lfloor(2r+\lfloor n/r^2\rfloor)/3\rfloor$ is at least the floor
of the root. It decreases while $r$ exceeds that floor. The program
then uses the equality $r^3=n$.

## Independent checks on period counts and shapes

The `matched` mode of the forward program applies the same set of
necessary residue conditions as the period-bucket program so their
exact-root counts are comparable. It moves the modulus 64 into
the CRT lifts and, when active, tests modulus 37 at the tail.
It imposes the sum cap before the sieve and excludes a zero
difference from the exact cube tests. This mode adapts the
historical forward algorithm, which used its own set of filters
and included separate unit banks. [Historical run](../result.md)

The comparison table contains
rows `[p,q,begin,end,sum_count,difference_count,hits]`, with
half-open pivot intervals. Each hit has fields `[a,b,c,sign]` with
sign 0 for $a^p+b^q=c^3$, 1 for $a^p-b^q=c^3$ and 2 for
$b^q-a^p=c^3$. The checker validates the coverage of all 404
nonunit higher-mark pairs and compares the two exact-root counts
and every marked equality in each of the 998 rows.
[Comparison table](../../../../../cube-counts.json)

The historical diagonal check uses the fact that if $X=Y=d$ then
every odd prime valuation of $d$ is divisible by $3pq$. This
follows from the three marks on $d,d,2d$. Since the smallest such
power of 3 already exceeds $H$ in either family, $d=2^h$ and the
diagonal check amounts to divisibility of $h,h,h+1$ by the assigned
marks. This gives 29 prime-pair diagonals and 17 fourth-power
diagonals.

At any prime dividing the common gcd of the three values, its
least valuation occurs at least twice and is divisible by the
two corresponding marks. Thus in the fourth-power family that
gcd is at least $2^{12}$, so height is at least $2^{13}$, attained
by $2^{12}+2^{12}=2^{13}$ with marks $3,4,13$.
In the prime-pair family, a height at most $2^{22}$ forces the
gcd to be $2^d$, since $3^{15}>2^{22}$. The possible minima
$d\le21$ are 15 for marks 3 and 5, and 21 for marks 3 and 7.
In the former case the two scaled odd terms are an odd cube
at most 128 and the fifth power 1. Their positive sums and
differences are $2,26,28,124,126$. Rescaling gives valuation 16
or 17, and the two terms of valuation 17 have odd part 7 or 31,
neither a seventeenth power. In the case $d=21$, the scaled
height is at most 2, yielding $2^{21}+2^{21}=2^{22}$ with marks
$3,7,11$.

From the supplement's `reduction` directory, run

```sh
python3 powers.py cube --work /tmp/beal-reduction-low --jobs 4
python3 powers.py cube --check-cube-reference --jobs 4
python3 -B test_cube_coverage.py
```

The second command regenerates every row with the forward algorithm.
The regression checks the interval for $(p,q)=(4,11)$ and
$1282\le b<1538$. Its marked equality list is empty, while the
two exact-root counts are 34,137 and 35,573. The test compiles a
kernel that skips the exact root tests without changing the pivot
or raw-pair totals, and checks for rejection in both fresh and
resumed verification.
