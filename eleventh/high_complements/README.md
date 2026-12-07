# Complementary high rows of the \((5,11,3)\) search

Write \(N=abc\), \(R=\operatorname{rad}(N)\), \(D=N/R\), and \(k=\omega(R)\).
The pivot \(b\) is the base raised to the eleventh power. The driver
[`high_complements.py`](../high_complements.py) covers \((D,k)=(3,25),(3,26),
(1,31),(1,32),(1,33)\) for all pivots. It covers \((2,27),(2,28),(2,29)\)
for pivots with \(\gcd(b,30)>1\). Each pivot is tested with the fifth, eleventh,
and cubic term as the total. The census counts each \((R,b)\) once across these
three placements.

## The finite domain

The exact bounds in
[`literal-baker-closure/replay.py`](../legacy/artifacts/m2/t1120-squarefree-radical-24/literal-baker-closure/replay.py)
give the radical and pivot limits verified by `verify_bounds` for \(k\le32\).
The case \(k=33\) uses the explicit five radicals in
[`strategy-after-t1102/verify_bounds.py`](../legacy/artifacts/m2/strategy-after-t1102/verify_bounds.py).
The search includes the upper endpoint of each bound, and uses the union of
the placements' domains. Both bound routines use exact integer or rational
arithmetic.

Let \(P_j\) denote the product of the first \(j\) primes. The radical caps in
the table are rounded down to integers.

| \(D\) | \(k\) | Cap for \(R\) | Cap for \(b\) |
|---:|---:|---|---:|
| 3 | 25 | \(4P_{25}\) | 1,048,575 |
| 3 | 26 | \(2P_{26}\) | 1,048,575 |
| 2 | 27 | \(7438P_{27}/1000\) | 1,189,412 |
| 2 | 28 | \(3441P_{28}/1000\) | 2,097,151 |
| 2 | 29 | \(1564P_{29}/1000\) | 3,697,661 |
| 1 | 31 | \(81P_{31}/10\) | 16,777,215 |
| 1 | 32 | \(61P_{32}/20\) | 29,581,293 |
| 1 | 33 | Five explicit supports | 59,162,587 |

With an integer radical cap \(L\), every prime of a support of size \(k\) is at most
\(\lfloor L/P_{k-1}\rfloor\), since the other \(k-1\) primes have product at
least \(P_{k-1}\). [`reference.py`](../reference.py) visits increasing prime
lists, pruning a prefix only when even the smallest available continuation
exceeds \(L\). To count the domain independently, `replacement_count` starts
with the first \(k\) primes. Every support uniquely pairs an omitted subset of
these primes, with product \(Q\), and an equally large added subset of larger
primes, with product at most \(\lfloor LQ/P_k\rfloor\). The driver generates
the added subsets largest-prime first and counts their products by binary
search for each omitted subset. It checks the count and the order and products
of the enumerated supports. The omission of a prime \(q\) from the first
\(k\) primes would increase the minimum product to \(P_k p_{k+1}/q\). In the
rosters with a radical cap this ensures the presence of \(2\) and also of the
repeated prime when \(D=2\) or \(3\).

Primitivity of the equation implies pairwise coprimality, since a prime
dividing two bases must divide the third. Consequently each prime power of
\(N\) belongs to one base in full. Each pivot is a subset product of the
weights \(p\) for primes of \(R\), with the weight \(p^2\) for \(p=D\) when
\(D>1\). The normalized engine partitions the weights into primes at most 5
and two blocks of larger primes. It uses a sorted prefix-product list and
the inclusive quotient of the pivot cap by the other two partial products.
The direct engine partitions the weights into alternating positions and
separates partial products by coprimality to 30. It joins them up to the
same pivot cap. Unique factorization makes each partition a duplicate-free
enumeration. The driver compares the two pivot counts for every radical.

## Local filters and exact checks

[`normalized.cpp`](normalized.cpp) uses the modular table from
[`forward.cpp`](../legacy/artifacts/m2/t1104-mixed-radicals/thirtytwo/forward/forward.cpp).
At a tested prime \(\ell\nmid N\), put the equation in the form
\(a'^{5}+b'^{11}=c^3\), with \(b'=-b\) for a fifth-power total and \(a'=-a\)
for an eleventh-power total. Then with \(u=a'^{5}/b'^{11}\) one has
\[
u^3(u+1)^5=a'^{15}c^{15}/b'^{88}=\pm N^{15}/b^{103}\pmod\ell.
\]
The sign is negative for an eleventh-power total and positive for the other
two placements. The table directly enumerates the image for \(u\ne0,-1\).
It retains a sign only if that sign survives at every tested prime. The prime
lists run from 131 to 607 for \((1,31)\) and from 401 to 929 for the other
rows, with 80 primes in each list before dropping the divisors of \(N\).

[`direct.cpp`](direct.cpp) uses the independently constructed table from
[`check.cpp`](../legacy/artifacts/m2/t1106-repeated-base-primes/independent/check.cpp).
For each tested prime it enumerates residues \(a,b,c\) satisfying each
placement and \(abc\equiv N\), discarding triples with two or more zero
residues by pairwise coprimality. It intersects the resulting placement
masks. This also handles primes dividing \(N\). The direct test uses primes
up to 1028 for \((1,31)\), up to 397 for \((1,32)\) and \((1,33)\), and up
to 719 for the other rows. Both table lookups use an
integer reciprocal to approximate the quotient of the pivot by the table
modulus from below with error at most one. A single conditional subtraction
then gives the exact residue.

For each surviving pivot put \(S=N/b\) and \(B=b^{11}\). The placement
equations become \(a^3(a^5-B)=S^3\), \(a^3(B-a^5)=S^3\), and
\(a^3(a^5+B)=S^3\), respectively. The exact searches bisect the increasing
positive fifth-total branch and the increasing cubic-total branch. For the
eleventh total they bisect either side of the turning point
\((3B/8)^{1/5}\), using its integer floor. The interval \(1\le a\le S\)
contains every solution. Once an integer root divides \(S\), the searches
check \(c=S/a\) and coprimality. The direct engine uses GMP and the normalized
engine calls the separate Python implementation in
[`recovery.py`](../legacy/artifacts/m2/t1104-mixed-radicals/thirtytwo/forward/recovery.py).
The driver compares all exact witnesses and checks any reported witness by
direct integer substitution. The local survivor counts may differ between
the engines because their filters differ.

## Running and resuming

From the `eleventh` directory, with Python 3.10+, a C++17 compiler and GMP
development headers and libraries installed, run

```sh
python3 -B high_complements.py --all --pilot --jobs 4 --work /tmp/beal-complements
python3 -B high_complements.py --all --jobs 4 --work /tmp/beal-complements
```

Use `--row D K` in place of `--all` for one row. The pilot runs the control
tests and scans the first eight supports of each row, or all five at \(k=33\).
`CXX` selects the compiler. Set `ARITH_PREFIX` if the GMP headers and libraries
are installed under a separate `include` and `lib` prefix.

Repeat the command with the same work directory to resume. Each completed
shard is recorded atomically and reused after checking its complete payload
fingerprint, the input and engine fingerprints, and the count and timing
fields. If those fingerprints change, use a fresh work directory.
Each row has a `full/result.json` with the census, both modular survivor
counts, the empty exact witness list on success, and elapsed time excluding
compilation and controls. The parent [README](../README.md) lists the expected
censuses.

## Measured replays

The distributed driver completed each row from a fresh work directory on
an Intel Core Ultra 7 265F with GCC 13.3.0 and GMP 6.3.0. Both engines
returned zero modular survivors and an empty exact list for every row.
The times include compilation and controls.

| $D$ | $k$ | Workers | Elapsed |
|---:|---:|---:|---:|
| 3 | 25 | 3 | 12.69 s |
| 3 | 26 | 3 | 3.72 s |
| 2 | 27 | 3 | 111.17 s |
| 2 | 28 | 3 | 17.00 s |
| 2 | 29 | 3 | 5.34 s |
| 1 | 31 | 8 | 12 min 49 s |
| 1 | 32 | 3 | 31.09 s |
| 1 | 33 | 3 | 4.17 s |

The eight work directories used 10.75 MB. Repeating the checks with
`--all` on those completed records reproduced the terminal censuses in
8.38 seconds and left every checkpoint byte-identical.
