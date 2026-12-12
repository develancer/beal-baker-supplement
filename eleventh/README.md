# Exact searches for the fifth, eleventh and cubic powers

The searches in Section 5 treat positive pairwise coprime bases $a,b,c$
and all three possible totals among $a^5,b^{11},c^3$. The paper handles
unit bases and shows that $R=\operatorname{rad}(abc)$ is even. The high
rows are indexed by $D=abc/R$ and $k=\omega(R)$.

Run the commands below from this directory. Native replay uses GMP with
its C++ headers, OpenSSL development files, and a 64-bit C++20 compiler.
Set `CXX` for another compiler or `ARITH_PREFIX` for a nonstandard
library installation. See the [supplement README](../README.md) for the
common environment.

## Inputs and transcripts

The [endpoint inputs](inputs/bounds) contain the tables read by the native
replay and the programs that verify them. Lean proves the sixteen required
high rows in `Eleventh.high_endpoints`. `make audit` compares their caps
with the actual search parameters. [Worked prime-limit example](../reduction/inputs/bounds/README.md)

The signed height searches use the shared
[comparison data and segmented engine](../reduction/inputs/height). The
carrier searches use [height-band inputs](inputs/heights) and [high-row
inputs](inputs/carriers). The height-band inputs include the complete
per-pivot quota tables. The [prime-product inputs](inputs/prime-product)
contain the two modular filters and the separate root reconstruction.

[The transcripts](transcripts) contain each recorded count stream once.
The `original` and `alternate` outputs agreed byte for byte in all 46
high tiles and in the lower carrier band. Each replayer runs or validates
a separate checkpoint for the digit and Newton engines against the same
archived count stream. The decoded stream and input digests retain the
original values. Git tag `r9` retains the historical files and path layout,
including both copies of each paired stream and the original lower
domain generator.

The complement checkpoints bind the source of the logarithm helper. A
work directory created before this revision needs fresh complement checkpoints.

## Heights through $2^{201}$

From the supplement's top-level directory, run
`make eleventh-bands JOBS=8 WORK=.replay/bands` for the whole proof
through $2^{201}$. From this directory, the following commands run the
same searches individually. Each interval has a strict lower and an
inclusive upper endpoint. The four lower segmented searches test all
three totals and allow all gcds.

The assembled Lean proof obtains the first band through $2^{120}$ from
the $(3,5,11)$ instance of the [Section 2 single-cube census](../reduction/README.md#power-searches).
The standalone band replay below also checks that interval.

~~~sh
python3 -B bounds.py
python3 -B older.py --bounds-only
python3 -B band_domains.py
python3 -B height_bands.py --low 0 120 --jobs 8 --work ../.replay/height
python3 -B height_bands.py --low 120 152 --jobs 8 --work ../.replay/height
python3 -B height_bands.py --low 152 159 --jobs 8 --work ../.replay/height
python3 -B height_bands.py --low 159 176 --jobs 8 --work ../.replay/height
python3 -B height_bands.py --low 176 184 --primitive --jobs 8 --work ../.replay/height
python3 -B height_bands.py --middle --jobs 8 --work ../.replay/height
~~~

| Bounds as powers of 2 | Nonunit eleventh bases | Nonprimitive presentations |
|---|---:|---:|
| $0,120$ | 1,921 | 4 |
| $120,152$ | 14,442 | 3 |
| $152,159$ | 22,450 | 0 |
| $159,176$ | 65,535 | 0 |

The replay checks that the returned pivot intervals tile each full band,
and compares the complete witness lists and per-placement exact-root counts.

The two middle all-gcd runs first check all three signed placements on
the single-base controls \(b=18001\) and \(b=40013\), respectively.
The exact root-bracket totals for their complete runs are
\((22{,}059{,}621,\ 15{,}540{,}997,\ 7{,}065{,}333)\) and
\((869{,}487{,}798,\ 612{,}819{,}767,\ 278{,}559{,}637)\), in placement order.

In $(2^{176},2^{184}]$, the `--primitive` run starts with the 28,931
nonunit eleventh bases coprime to 30. It schedules 283 chunks across
$2\le b\le108495$. It applies the signed modulo-31 test and checks
all three totals on the remaining 27,065 labels. The runner first
checks 4,706 and 4,617 exact root brackets on the two nonempty
placements at $b=1001$. A complete run must report placement bracket
totals 582,266,192, 410,284,130 and 186,705,456.
The bases divisible by 2, 3 or 5 must satisfy the prime quota for
$k\ge22$. The two native methods share the complementary lists of
74,325 bases and 1,492 divisors. The separate `band_domains.py` checker
tests every possible base against the three integer placement inequalities
and checks each retained quota by minimizing over the number of primes
in $[7,113]$. This includes $b=74037$ as a control for the prime cutoff
113. The `--middle` command runs both searches on the checked lists
(221,785,800 ordered tests per method). It also
replays the 30 groups on $(2^{184},2^{201}]$ (2,852,937,340 ordered
tests). After the modulo-31 test the middle roster contains 296,261
labels through $b=316693$, of which 296,260 have $b>1$. The carrier
replay compares both methods with the supplied exact reference streams.
Each method verifies 2,984 ordered divisor and degree rows in the
lower complement and 352,614 in the middle interval, with the exact
pivot count on each row. The count streams contain no witness records
and every witness counter is zero. The carrier replay requires the
scheduled and completed group and engine labels for all 62 streams.

`python3 -B older.py` audits these supplied streams without rerunning
the native searches. It checks the fixed stream digests, the ordered
rows for each divisor and each degree, and the pivots and counters
in every group. It reconciles the complete stored witness lists for
the lower signed bands with the four, three, zero and zero presentations
in the table. The first list is projected from the marked cube census.
`make audit` runs these same checks.

Use the same `--work` to resume. The driver validates each retained
chunk's coverage, exact endpoints, placement and witness list against
the requested search. It compares all four lower bands with their
expected witness lists. The two carrier searches retain their 62
checked streams. Run `python3 -B test_height_bands.py` from this
directory for the endpoint and witness regressions.

The independent forward kernel for the upper primitive band is
`../reduction/inputs/height/forward/cubic.cpp`.
Build it with the same C++20 and GMP setup. For example, with system GMP
from this directory run

~~~sh
c++ -O3 -std=c++20 ../reduction/inputs/height/forward/cubic.cpp -lgmpxx -lgmp -o /tmp/beal-forward
/tmp/beal-forward primitive-37 176 184 3 5 11 2 108496
~~~

The last two arguments are a half-open range of eleventh-power bases.
The recorded parallel comparison splits it into 1,697 disjoint
slices of length at most 64, isolating the lower-endpoint pivot
65536. The forward sieve has bracket totals 133,787,092,
94,280,378 and 42,901,619. Its signed interval totals agree with
the segmented calculation, and the forward witness list is empty.
[Comparison data](../reduction/inputs/height/fifth-184.json)

On x86-64 Linux, the first three bands took 4, 36 and 85 seconds
with four workers. The upper primitive replay took 12 min 27 s
with nine workers and retained 13.0 MiB of checkpoints. The two
carrier searches together took 5 min 28 s with three workers and
retained 20.7 MiB. Checking those two completed checkpoint sets on
restart took about four seconds each.

A fresh five-worker replay with the row-by-row carrier checks took
3 min 4 s. Rechecking all 62 saved streams took 5.5 s.

For the $(2^{159},2^{176}]$ run, four workers saved 992 chunks in
8 min 53 s. The combined target resumed that band with 12 workers
and finished in 9 min 38 s, including the exact domain checks and
the other saved bands. All the band checkpoints occupied 60 MiB of
allocated disk space. The complete target revalidated that workspace
in 29 seconds.

An optional wider native run uses `--low 176 184` without
`--primitive`. It allows all gcds on all 108,494 nonunit pivots, also
in 283 chunks. Its upper positive control is
$(a,b,c)=(8\cdot3^{20},4\cdot3^9,160\cdot3^{33})$ with
$a^5+c^3=b^{11}$ and base gcd $78732$. At $54146\le b<54530$ one
worker took 118 s in all-gcd mode and 22 s in primitive mode. These
are sample times for one of the 283 chunks.

## Heights above $2^{201}$

~~~sh
python3 -B older.py --bounds-only
python3 -B high_coprime.py --work ../.replay/coprime --jobs 8
python3 -B verify.py --domains --native --work ../.replay/carriers --jobs 8
python3 -B high_complements.py --all --work ../.replay/complements --jobs 8
~~~

`bounds.py` checks the sixteen high rows in `formal/BakerBeal.lean`
directly using rational log enclosures. It checks every placement, the
height and multiplicity thresholds, the inclusive pivot and radical
caps, and the five radicals in the 33-prime case. It uses only Python's
standard library and the literal tables in the Lean source.

`older.py --bounds-only` proves the strict height and radical endpoints,
the multiplicity caps and the primorial tail using rational bounds. It
binds the squarefree table used by the search to the exact table checked
by the endpoint verifier. `python3 -B test_envelopes.py` exercises the
altered-cap regression.
For the carrier searches, two separate generators compare complete domains
and then the digit and Newton implementations compare the native counts.
Each $(b,d)$ is tested with $d\mid a$ and $d\mid c$. Both signs of
the congruence and all exact completion tests cover the three placements.
The prime-product searches count each $(R,b)$ once and apply the three
positions in that visit. The counts below are common input-domain counts
across placements. Each placement has an empty primitive witness list.

Lean derives the pivot rosters in the high carrier rows and the lower
noncoprime carrier band. In the high rows it needs divisors over primes
from 7 through 89. The original high noncoprime replays include that
domain inside their bank through 109. The table gives the full original
replay scopes. [Pivot and prime-bank proofs](high-coprime.md#coverage-in-lean)

| $D$ | $k$ | Carrier labels, $\gcd(b,30)=1$ | Remaining $b$ | Labels or $(R,b)$ pairs |
|---:|---:|---:|---|---:|
| 1 | 25 | 227,587,584 | carrier, gcd $>1$ | 731,543,598 |
| 1 | 26 | 356,663,008 | carrier, gcd $>1$ | 1,080,368,264 |
| 1 | 27 | 567,248,150 | carrier, gcd $>1$ | 1,705,133,712 |
| 1 | 28 | 572,416,990 | carrier, gcd $>1$ | 2,263,170,672 |
| 1 | 29 | 918,798,048 | carrier, gcd $>1$ | 2,852,998,650 |
| 1 | 30 | 1,058,900,000 | carrier, gcd $>1$ | 3,915,985,608 |
| 1 | 31 | | prime product, all $b$ | 119,737,393,605 |
| 1 | 32 | | prime product, all $b$ | 1,982,761,400 |
| 1 | 33 | | prime product, all $b$ | 1,038,492 |
| 2 | 25 | 60,447,008 | carrier, gcd $>1$ | 192,448,098 |
| 2 | 26 | 57,835,296 | carrier, gcd $>1$ | 200,927,034 |
| 2 | 27 | 72,193,184 | prime product, gcd $>1$ | 4,912,864,294 |
| 2 | 28 | 43,716,530 | prime product, gcd $>1$ | 284,383,749 |
| 2 | 29 | 29,509,920 | prime product, gcd $>1$ | 2,902,338 |
| 3 | 25 | | prime product, all $b$ | 211,260,040 |
| 3 | 26 | | prime product, all $b$ | 9,036,521 |

For one row, add `--row D K` to `high_coprime.py`, use
`--rows D-K` with `verify.py`, or replace `--all` with `--row D K`
in `high_complements.py`. With its default selection, `verify.py`
requires the prescribed records for all eight final carrier cases and
reports their combined 12,942,575,636 labels. An explicit subset is
identified in the terminal output. The native upper endpoint comes
from the proved parameters in `domain/inputs.py`. The stored audit
checks the serialized heights against the same parameters. For every
row it checks the archived output against the fixed digest of the decoded
divisor and pivot banks followed by all tile streams in order. With
`--domains` it requires both completed domain constructions per row.
With `--native` it requires successful comparisons for both engines on
every tile of the prescribed partition. Across all eight rows this
gives 16 domain checks and 92 native tile replays or validated
checkpoints.
For `high_complements.py --all`, the driver checks the eight required
prime-product rows and their pivot selection conditions before and after
the replay. A complete run reports 127,141,640,439 base visits across
these rows, with each base counted once per radical.
Use the same `--work` to resume completed
tiles or shards with matching inputs and executables. Use an empty
directory for a fresh run or after changes to code or the toolchain.
The coprime and prime-product drivers report a terminal `result.json`
for every row. The second carrier driver records a successful comparison
per tile. Without `--native`, that driver audits the stored transcripts
only. [Coprime carrier proof and bounds](high-coprime.md) ·
[Eight stored carrier totals](transcripts/carriers/expected.json) ·
[Prime-product completeness and terminal counts](high_complements/README.md)

Lean also checks the product rows \((D,k)=(1,33)\) and \((2,29)\).
For a fixed product \(N=abc\), at an auxiliary prime \(p>103\) with
\(p\nmid N\), dividing the signed equation by the eleventh power of
the pivot \(b\) gives the necessary residue
\(\pm N^{15}b^{-103}\in\{t^3(t+1)^5:t\in\mathbb F_p\}\).
`LastProduct` verifies the resulting masks for both signs on the five
radicals of the first row. `Double29` proves completeness of the 114
radicals of the second row and uses the inverse of 103 modulo \(p-1\)
to share one residue computation per prime. In each row Lean checks that
the periodic masks have empty intersection across the full positive pivot
interval for each radical and both signs. The assembled proof uses
`Double29.productCheck` for every pivot at $(2,29)$. The manuscript's
coprime carrier and noncoprime product runs remain available through
`python3 -B high_coprime.py --row 2 29 --work ../.replay/coprime` and
`python3 -B high_complements.py --row 2 29 --work ../.replay/complements`.
For the first row, run
`python3 -B high_complements.py --row 1 33 --work ../.replay/complements`.

`Triple26` checks \((D,k)=(3,26)\) with the same signed equation.
It derives all 625 squarefree radicals within the stated bound and
checks the entire interval \(1\le b\le1{,}048{,}575\) for each actual
product \(N=3R\), with both signs. The original C++ replay is
`python3 -B high_complements.py --row 3 26 --work ../.replay/complements`.

`Triple25` checks \((D,k)=(3,25)\) over the 16,383 squarefree radicals
within the stated bound. It checks every unitary pivot for each product
up to the same positive cap, with both signs. The original C++ replay
visits 211,260,040 pivot pairs. Run it with
`python3 -B high_complements.py --row 3 25 --work ../.replay/complements`.

`Double28` checks \((D,k)=(2,28)\) over 16,343 radicals. It reuses the
finite-field masks and checks both signs for every unitary pivot. The
original noncoprime product replay visits 284,383,749 pairs, and the
original coprime carrier replay checks 43,716,530 labels. Run
`python3 -B high_complements.py --row 2 28 --work ../.replay/complements` and
`python3 -B high_coprime.py --row 2 28 --work ../.replay/coprime`.

From this directory, `python3 -B test_high_searches.py` exercises the
required-row checks and a prime-product pilot invoked from a sibling directory.

With eight workers, the eleven coprime carrier searches finished in
7 min 40 s, and the eight other carrier searches finished in 17 min
49 s, including their domain checks and compilation. Each batch
completed from an empty work directory. The two linked component
guides give the row timings measured separately.

The independent elementary search `reference.py --row D K` enumerates
prime supports and unitary divisors and tests three univariate equations
using exact bisection. With `--row 1 33` it counts and verifies the
1,233,929 actual nonunit visits over five radicals at effective cap
$86\,346\,619$. The cap is the lesser of $2^{27}$ and the eleventh root
bound at height $2^{290}$. The native row in the table visits 1,038,492
labels at cap $59\,162\,587$, including one $b=1$ per radical. There
are 1,038,487 native nonunit visits. The
option `--prefix 2 3 5` selects a specified support subdomain. The serial
`--all` option covers all sixteen required `(D,k)` cases. In each
row the reference uses its own inclusive height and pivot caps and
raises an error on an equality that passes the upper enclosure of
Baker's inequality. The native complement replay raises an error on
every primitive equality in its certified domain. The distinct caps
give the two visit counts above for `(1,33)`. The larger reference
domains can take considerably longer. Row `(1,25)` alone requires at
least 191,679,488,000 visits. Fix the first 16 primes, choose six of the
next 16 and three of the following 34. Even the largest resulting
radical, $P_{16}(P_{32}/P_{26})(P_{66}/P_{63})$, fits the row cap.
Each of these $\binom{16}{6}\binom{34}{3}$ radicals contains the first
primorial $P_{16}$, which has 4,000 nonunit divisors through the effective
pivot cap 555,185. Each such divisor is visited before the root tests.
Use the `(1,33)` example, a restricted support prefix, or the complete
native replay commands above to select the scope of the calculation.
