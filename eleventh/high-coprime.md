# High search with the eleventh base coprime to 30

These eleven rows complete the high coprime-to-30 branch for `D=1`,
`25 <= k <= 30`, and `D=2`, `25 <= k <= 29`. Here `R` is the radical
of `abc`, `k` counts its primes, `D=abc/R`, and the three powered values
are `a^5`, `b^11` and `c^3`. The branch uses positive pairwise coprime
nonunit bases and height `H > 2^201`. Section 5 handles unit bases and
derives the bounds from the strict Baker inequality for the tuple.

Run this command from the supplement directory with the dependencies
in its README. Use an empty work directory for a fresh check.

```sh
python3 -B eleventh/high_coprime.py --work .replay/high-coprime --jobs 8
```

Add `--row D K` for one row or repeat that option for a selection. The
same command resumes from each completed tile. The input lists, exact
height interval, code and executables identify each tile. The driver
validates both output streams, including labels, coverage and absence
of a witness. It checks generated pivots, divisors, ordered hashes and
native counts against the [recorded complete comparison](transcripts/carriers/coprime.json).
Each full row produces `domain.json` and `result.json`
with `complete: true`, all three placements and `primitive_solutions: []`.
The default full run also checks that all eleven rows completed
with a combined 3,965,315,718 carrier labels.
The supplied scripts and endpoint inputs regenerate those records in a
fresh work directory. A failure leaves successful tiles available for
reuse. After changing code, compiler or inputs, use a fresh work directory.
A fresh Linux run with eight workers took 6 minutes 7 seconds and
used 82 MiB of work-directory space.

`--domain-only` compares the two complete domain constructions.
`--pilot` also tests the native engines on a subset of each selected
domain. Pilot output is kept under `WORK/pilot/`.

## Coverage of the eleven rows

The endpoint check `older.py --bounds-only` runs before the search. Write
`P_k` for the first `k` primes' product. The search uses
`R <= floor((u P_k - 1)/1000)`, the listed upper bound on `b`, and
the inclusive upper height `U=2^h`. The D=1 values are componentwise
maxima over the three positions in `inputs/bounds/envelopes.json`.
For example, the fifth, eleventh and cube positions at `(1,25)`
give base caps 542,741, 503,073 and 555,185, respectively. Their
common domain uses 555,185. The driver checks that its applied caps
cover each of the three certified positions before generating the
domain. The D=2 radical and
base caps come from `inputs/bounds/literal-endpoints.json`. The height caps
at `(2,25)` and `(2,26)` are in `inputs/bounds/carrier-heights.json`.
In the other D=2 rows the endpoint check excludes heights at least
`(b_cap+1)^11`, which is bounded above by `2^h`. At `(2,29)` the
eleventh total has already been excluded at `R=P_29` by the strict
decreasing radical score.

| D | k | u | b cap | h | Pivots | Divisors | Carrier labels |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 25 | 1009011 | 555185 | 210 | 88832 | 1281 | 227587584 |
| 1 | 26 | 488337 | 978205 | 219 | 131902 | 1352 | 356663008 |
| 1 | 27 | 232139 | 1723959 | 228 | 185983 | 1525 | 567248150 |
| 1 | 28 | 106391 | 3038940 | 237 | 153463 | 1865 | 572416990 |
| 1 | 29 | 47935 | 5358080 | 246 | 191896 | 2394 | 918798048 |
| 1 | 30 | 20861 | 9448931 | 255 | 169424 | 3125 | 1058900000 |
| 2 | 25 | 31651 | 370952 | 204 | 23911 | 1264 | 60447008 |
| 2 | 26 | 15489 | 654651 | 213 | 22313 | 1296 | 57835296 |
| 2 | 27 | 7438 | 1189412 | 223 | 25528 | 1414 | 72193184 |
| 2 | 28 | 3441 | 2097151 | 231 | 13585 | 1609 | 43716530 |
| 2 | 29 | 1564 | 3697661 | 241 | 7128 | 2070 | 29509920 |

Every possible eleventh base is squarefree in these rows. Its primes
are at least seven. If `D=2`, the valuation of `abc` at 2 is two
and its positive valuations at odd primes are one. Since `b` is
odd, the valuation of `ac` at 2 is two. Thus `ac=D rad(ac)`
throughout. The maximum possible prime is bounded
by `floor(R_max/P_(k-1))`. The sieve uses the excluded classes modulo
31 from Section 5. For each eligible `b`, the two domain constructions
apply the three bounds for `ac` in Section 5 and the bounds on `DR`.
Let `T` be the resulting bound on `abc`. If the `n=k-omega(b)`
smallest primes outside `b` have product exceeding `T/(bD)`, the
pivot is impossible. Otherwise let `L=floor(U^(1/15))` and let `j`
be the first number of increasing primes at least seven outside `b`
whose product exceeds `L^2`.

For every retained `b`, the minimum product of `n` primes outside
`b` using at most `j-1` primes from `[7,89]` exceeds `T/(bD)`.
One construction obtains the minimum by a sorted greedy selection
subject to the quota. The other computes the smallest product for
each permissible count separately. Computing minima with the primes
through 1000 suffices. Outside the quota interval there are more than
`k` such primes even after excluding the primes of `b`, so a minimum
cannot use a prime above 1000. Both recover the identical list
of pivots, quota sizes and minimum products. Thus at least `j`
distinct primes in `[7,89]` divide `ac`. At least one of `a,c`
has a minimal divisor `d>L` from these primes. The two constructions
also agree on the exhaustive list of these divisors.

The engines used in Section 5 check the relevant root classes for both
choices of carrier and both signs. The two signs include all three sum
placements. Each row checks twice the product of its pivot and divisor
counts, for a total of 3,965,315,718 labels. The terminal witness lists
are empty in every row. The elementary `reference.py` search uses
direct allocation by radical support and can test a specified prefix
by an independent method.

## Coverage in Lean

For a fixed high row, let \(U\) be its upper height, \(R_{\max}\) its
radical cap and \(b_{\max}\) its pivot cap. Let \(P_j\) be the product
of the first \(j\) primes. The coprime bases satisfy \(abc=D\operatorname{rad}(abc)\).
For \(D=2\), the extra factor of 2 occurs in \(b\) if \(b\) is even and
in \(ac\) otherwise. For \(D=1\), all the bases are squarefree.

`leastPrimeComplement k b` takes the \(k-\omega(b)\) smallest primes
outside \(b\) from the first \(k\) primes and multiplies them. Lean proves
that this product bounds \(\operatorname{rad}(ac)\) from below. It applies
the same argument at support at least 22 in the lower carrier band. For
the high domain, the product of any prime of \(b\) and \(P_{k-1}\) is
at most \(R_{\max}\).

With \(S=U-b^{11}\) and \(W\) the resulting lower bound for \(ac\), the
pivot predicate requires \(2^{30}(bW)^{165}\le U^{103}\) and at least one of
\[
 W\le\lfloor U^{1/5}\rfloor\lfloor S^{1/3}\rfloor,\quad
 W\le\lfloor U^{1/3}\rfloor\lfloor S^{1/5}\rfloor,\quad
 8^8W^{15}\le 3^3 5^5(b^{11})^8.
\]
The three alternatives correspond to the fifth, cubic and eleventh totals.
Together with the two excluded residues modulo 31, these bounds give
`HighCarrierPivot` and `LowerCarrierPivot`. [Pivot definitions](../formal/BakerBeal.lean)

Set \(q=\lfloor U^{1/15}\rfloor\). For the high rows, Lean checks the
two comparisons
\[
 R_{\max}P_{24}<P_{k+m}P_{24-m},\qquad 30b_{\max}q^2<P_{25-m}
\]
for a positive integer \(m\). If at least \(m\) of the first 24 primes
were absent from the radical, adding \(m\) of them to its support would
give the lower product \(P_{k+m}\). The other \(24-m\) primes would give
\(P_{24-m}\), contradicting the first comparison. At least \(25-m\)
of the first 24 primes therefore divide the radical. Their product is
at most 30 times \(b\) times the product of the primes of \(ac\) between
7 and 89. The second comparison forces that complementary product above
\(q^2\). The lower carrier band uses the same proof with the first 30
primes, \(k=22\), \(m=18\), and the bank \([7,113]\).

`HighCarrierSearch` and `LowerCarrierSearch` supply the signed root
exclusion for the resulting pivots and minimal divisors. `bounds.py`
runs `carrier_domains.py` to compare the pivot sets and check that
the required divisors occur in the original searches. The eight high
noncoprime replays cover a larger bank, \([7,109]\). They contain all
7,675,960,432 carrier labels required by Lean for those rows, within the
original 12,942,575,636 labels. For \((D,k)=(2,28),(2,29)\), Lean proves
the signed prime-product exclusion for every pivot. The original
carrier and prime-product runs are reproduced by `make eleventh`.
[Audit program](carrier_domains.py) · [Original search scopes](README.md)

## Native results

In each `result.json`, `coprime` counts labels with `gcd(b,d)=1` and
`root_classes` counts positive-sign classes before the representative
bound. The `positive` and `negative` counters count the respective
representatives within that bound. The `witnessed` counter is zero for
every row. The elapsed seconds below describe the native phase of the
original eight-worker comparison after both domain constructions agreed.

| D | k | Coprime | Root classes | Positive | Negative | Seconds |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 25 | 191961250 | 193948460 | 12534922 | 12531746 | 25.95 |
| 1 | 26 | 297918158 | 301327385 | 24232702 | 24226428 | 34.80 |
| 1 | 27 | 466710088 | 472392223 | 40463447 | 40459773 | 64.23 |
| 1 | 28 | 380517494 | 385477718 | 32130056 | 32141437 | 79.28 |
| 1 | 29 | 622744338 | 632196616 | 46642776 | 46637137 | 66.23 |
| 1 | 30 | 713374078 | 725329353 | 45288889 | 45284503 | 79.35 |
| 2 | 25 | 49707178 | 50211807 | 2554317 | 2555414 | 8.92 |
| 2 | 26 | 41235508 | 41695169 | 2857728 | 2857550 | 15.33 |
| 2 | 27 | 49958930 | 50425195 | 4227154 | 4226341 | 20.03 |
| 2 | 28 | 27299132 | 27680042 | 2428213 | 2428986 | 11.15 |
| 2 | 29 | 13757388 | 13980020 | 1192256 | 1191474 | 4.75 |
