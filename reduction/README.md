# Reduction to three original exponent triples

The reduction uses Baker's strict inequality on the powered equality. The [Lean proof](../formal/README.md) checks the sign and divisibility transfers, the height inequalities and the exhaustion by original exponents. The programs here replay the finite searches and modular calculations. Run them from this directory or by absolute path from another working directory. Work files are written in a temporary directory unless a persistent directory is selected.

## Commands

Use Python 3.11 or later with assertions enabled. The numerical and
modular checks use the standard library. The stream audit uses
`hashlib.file_digest`, which was added in Python 3.11. The reference
environment uses Python 3.12.

```sh
python3 envelope.py
python3 modular.py all
python3 census.py
```

- `envelope.py` regenerates the three prime products, bounds all 99 logarithmic maxima using rational intervals and enumerates every sorted triple of original exponents in the indicated range.
- `modular.py high` checks the two CM rows at 17 and the signed intervals for the 29 primes between 19 and 151, comparing the integer caps with Lean. `modular.py even` checks the two intervals at exponents 22 and 26. The `all` command runs both stages and `modular.py thirteen`. [Prime cutoffs used by the shared bounds code](inputs/bounds/README.md)

### Prime exponents 17 through 151

`Reduction.PrimeFourthCubeInputs` supplies the modular comparisons. At
17, the same target and twist must pass the local types at 2 and 3 and the
trace comparisons at `Seventeenth.auxiliaryPrimes`, namely 5, 7, 11, 13,
19 and 23. Lean derives the two twists of 27a1 and proves the
divisibility contradiction from the Cartan theorem's integral
\(j\)-invariant. The source also supplies the geometric 17-torsion
comparison that permits use of that theorem. [Nonsplit Cartan theorem](https://doi.org/10.1112/S0010437X23007170)

For the larger primes, `HighPrime.requiredAuxiliaryPrimes p row`
specifies the selected comparisons for that exponent and row. Lean checks
that these are prime, at most 109 and distinct from the exponent.

`HighPrime.plans` lists the finite certificates. Some rows have no trace
match at one auxiliary prime. For all other rows, the checker derives the
necessary signed base residues and applies CRT within the exact
`primeFourthCubeCap p`. A certificate may use a subset of the available
auxiliary primes if its residue conditions already exclude the interval.
`python3 -B reduction/modular.py high` independently reproduces the native
sieve with the manuscript's choices of auxiliary primes. [Frey assignment](fns-assignment.md)

### Exponent 13

`Thirteenth.ModularAssignment` states the conditions supplied by the cited
Frey argument. One curve and one twist must work simultaneously at the two
small characteristics and at each auxiliary prime. Lean combines the local
conditions at 2 and 3 to obtain the initial rows, excludes twelve of them
using trace comparisons at 5, 7, 11 and 19, and checks the four remaining
rows' conditions on the powered sum modulo 72. [Frey assignment](fns-assignment.md)

The following entries are in `formal/BakerBeal.lean`.

| Entry | Meaning and use |
| --- | --- |
| `mergeRules`, `filterRules` | Each merge rule gives a modulus, the inverse of the current period modulo that modulus, and the permissible residues of the signed thirteenth base. In a filter rule, bit $r$ represents residue $r$. `Row.allows_of_rawResidues` checks all 83 selected auxiliary-prime rules and the four mod-72 rules from point counts, the nodal comparison and thirteenth powering. |
| `Thirteenth.Row.supportTable` | Each nonzero mask gives the permissible positions of a prime through 2003. Bits 0, 1 and 2 correspond to the fourth, cubic and thirteenth bases. `Row.primeSupport_of_trace` checks the excluded positions by counting the two good axes and testing the nodal trace. The three exceptional primes 2, 3 and 13 allow all positions, as do the primes above 2003. |
| `Row.tail` | The support count at the start of the induction, the next allowed prime and the rational slope parameter. `Thirteenth.support_heights` uses these data, rational logarithm enclosures and Baker’s inequality to prove the twelve placement height bounds. |

`Thirteenth.excluded_of_modular` combines these checks with the signed CRT
exclusion. `python3 -B reduction/modular.py thirteen`, run from the
supplement root, independently regenerates the local rows, residue masks,
prime positions, tail parameters, height exponents and signed base caps. The
[comparison program](inputs/modular/thirteen/lean_scope.py) checks the literal
entries in Lean against that arithmetic and verifies each CRT inverse.

### Power searches

The power searches require a 64-bit C++20 compiler and the GNU MP C and C++ development libraries. The driver accepts the usual `CXX`, `CPPFLAGS` and `LDFLAGS` settings. For a nonstandard GMP installation, the compiler needs its include directory and the linker and runtime loader need its library directory.

```sh
python3 powers.py all --pilot --jobs 2
python3 powers.py low --jobs 4 --work /tmp/beal-reduction-low
python3 powers.py literal --jobs 4 --work /tmp/beal-reduction-literal
python3 census.py --work /tmp/beal-reduction-literal
python3 powers.py literal --check-literal-reference --jobs 4
```

The first command compares the C++ output with direct enumeration at binary height exponents 20 and 32. The second runs the complete census through $2^{120}$. It uses the two larger marked values to test for roots of the third power, or the monotone factor-line method for a repeated prime. The third command covers each literal signature from height one through its final height cap in a single search, so it crosses the original band boundaries and allows every nonunit pivot. It checks all signs of $a^5$ and $b^q$ giving a positive cube, and all gcds. The driver raises an error on a primitive equality. A persistent work directory records completed jobs. Repeating the same command there resumes an interrupted run. An empty work directory gives a fresh search.

The assembled Lean proof uses the modular exclusions for the low $(3,4,q)$
family and squares the last base to obtain $(3,5,14)$ from the signed
septic exclusion. The commands above reproduce both direct censuses in the
manuscript. [Lean inputs](../formal/README.md#section-2)

For the four low-height groups individually, use

```sh
python3 powers.py odd --jobs 4 --work /tmp/beal-reduction-low
python3 powers.py fourth --jobs 4 --work /tmp/beal-reduction-low
python3 powers.py repeated --jobs 4 --work /tmp/beal-reduction-low
python3 powers.py cube --jobs 4 --work /tmp/beal-reduction-low
```

In the repeated-prime branch, the factor-line reduction assumes
$\gcd(x,y)=1$ and $s=x+y>0$ in the signed equation $x^r+y^r=z^q$.
For a prime $\ell\mid s$ with $\ell\ne r$, the quotient
$(x^r+y^r)/s$ is congruent to $rx^{r-1}$ modulo $\ell$.
Coprimality gives $\ell\nmid x$, so the quotient is nonzero
modulo $\ell$ and $q\mid v_\ell(s)$. Thus $s=r^j u^q$ with
$j=v_r(s)$ and $u$ positive and coprime to $r$. This gives the
retained factor lines.

The pilot runs the native inversion controls and requires two actual
search detections in the repeated-prime branch. They are the zero-coordinate
case at $(r,q)=(7,5)$ and the imprimitive diagonal at $(11,5)$.
The full branch checks 756 ordered exponent pairs. The checker uses each
admissible $u$ to reconstruct all possible $r$-adic exponents, orders the
resulting lines by $(j,u)$, and checks that the intervals tile the full
range for each pair. The native run reports 1,541 lines and 256,410,126
inverse targets over 761 jobs. Its 798 equalities on the retained lines
consist of 796 with a zero coordinate and two imprimitive equalities.

On resume, each saved record must match the selected job and the freshly
built executable. The driver rechecks its completion marker, interval and
coverage counts, and the same family-specific equality, exponent and gcd
conditions used for fresh output. Checkpoint filenames include the driver
digest, so a first run with this revision writes new records in any work
directory that contains only the older revision's checkpoints.
The low run reports 1,885 completed jobs,
including `repeated-prime primitive hits: 0` and the three nonprimitive
census counts below. The literal run reports 460 completed jobs,
and `census.py --work DIR` reads those literal checkpoints. It recomputes
their interval partition and signed-pair totals, checks their exact-root
counts against the comparison table and checks the 12 nonprimitive triples.
The low-height checkpoints are verified by the four commands above or by
`powers.py low`. The `--check-literal-reference` command regenerates the
literal comparison counts for all 460 jobs.

## The even exponents

`python3 -B reduction/modular.py even`, run from the supplement root,
replays 66 signed rows with $2\le w\le912838$ at exponent 22 and 32
with $2\le w\le18089$ at exponent 26. The 98 survivor lists are empty
across 60,826,058 row and base combinations.

In the main Lean proof, `excluded_double_third` converts a placement with
third exponent $2p$ to one with third exponent $p$ and base $w^2$. The
powered terms and radical agree and the bases remain primitive. The
exclusions at $p=11$ and $p=13$ therefore give the exclusions at 22 and 26.

`Reduction.EvenFourthCube.excluded` verifies the direct exponent-26
computation from the paper. For each of the 16 fixed Frey rows `rows` gives
the target, twist, dyadic line, allowed powered totals modulo 72 and a list
of auxiliary primes with masks. The signed equation has
$u^4+v^3=W=\varepsilon w^{26}$ with $w>1$ and $\varepsilon\in\{-1,1\}$.
The local input supplies the same row for the mod-72 condition and every
selected good or nodal trace comparison. Lean checks the masks by finite
point counts and derives the admissible base residues from $W$ for each
sign. The CRT checker exhausts the full inclusive interval on all 32
signed rows.

Five of the larger masks admit extra residues to shorten the trace checks.
Their selected primes still suffice for the exclusion. For example,
$w=1487$ in the positive $864\mathrm{c}1$, twist $2$, line $5$ row
survives the earlier tests and gives $W\equiv26\pmod{103}$. The mask at
103 excludes that residue. `make audit` runs `even/lean_scope.py` to
compare the row roster and cap, verify the mod-72 sets and check that each
mask contains every allowed residue from the exact replay. It also walks
all 578,816 signed row and base combinations with the selected masks. The
full `modular.py even` command runs these checks alongside the complete replay. The roster comes from the FNS local tables and the pairing comparison. [Row generator](inputs/modular/cartan/audit.py) · [Lean-input comparison](inputs/modular/even/lean_scope.py)

## Arithmetic and scope of the computations

The low-height search at $2^{120}$ enumerates four groups shown below. The third group's 756 ordered prime pairs distinguish which exponent is repeated. The counts in the other groups are numbers of distinct triples of powered values, after sorting the two summands and allowing every gcd.

| Distinct prime marks above 3 | Additional mark | Result |
| --- | --- | --- |
| Three primes at least 5 | None | 10 value triples, all nonprimitive |
| Two primes at least 5 | 4 | 46 value triples, all nonprimitive |
| Distinct $r,q\ge5$ | A second $r$ | Empty signed primitive list |
| Two primes at least 5, or 4 and a prime at least 11 | 3 | 149 value triples, all nonprimitive |

The odd-prime and fourth-power replays automatically run a second exact
search for every job, including when reading existing checkpoints. For
each slice of pivots with fixed marks $p<q$ the second search forms
the allowed classes of the $p$-base by lifting its shifted power residues
one modulus at a time with the Chinese remainder theorem. The remaining
moduli give periodic masks on each progression. The reference checks the
in-height sum and the two positive differences by exact binary root
inversion. In the fourth-power case it also checks the normalized
dyadic condition on the exact signed terms. The main search uses GMP
and buckets indexed by powered residues. Both searches agree on the
complete equality list of every job and on the root counts for each
upper-mark slice and each placement.

| Family | Jobs | Marked slices | Sum roots | First term minus second | Second term minus first |
| --- | ---: | ---: | ---: | ---: | ---: |
| Distinct odd primes | 26 | 3,276 | 292,278 | 182,093 | 113,673 |
| Fourth power | 100 | 451 | 139,071 | 84,409 | 59,710 |

The reference source also runs independently on a selected slice. The
arguments are the binary cap exponent, the target mark, the two ordered
prime marks and the half-open interval of bases for the larger prime.
For example, the following reproduces the three root counts $2010,2010,41$
in the interval from the fourth-power regression.

```sh
c++ -std=c++20 -O3 low_reference.cpp -o /tmp/beal-low-reference
/tmp/beal-low-reference 120 4 5 7 8194 10242
python3 -B -m unittest test_low_coverage.py test_repeated_primes.py
```

The omission regressions compile versions that skip all roots in one
odd-prime or fourth-power job and check rejection both directly and when
reading a checkpoint containing the shortened result. They also check
missing and duplicated jobs in all five families and the specific skipped
middle interval of the repeated-prime search.

The single-cube comparison partitions all 404 eligible higher-mark pairs
with nonunit bases into 998 half-open pivot intervals. The driver verifies
the number of exact cube tests in the sum and positive absolute-difference
streams and the entire list of marked equalities for each interval, including
on resume. There are 1,273,928 sum tests, 1,350,480 difference tests and 166
marked equalities giving 149 distinct nonprimitive value triples. The article
handles units separately. The forward program enumerates CRT progressions
and uses integer Newton iteration for the exact root tests. The main
search matches period buckets and uses GMP.
[Single-cube methods and comparison format](provenance/notes/t1074-distinct-single-cube/independent/method.md)

```sh
python3 powers.py cube --check-cube-reference --jobs 4
python3 -B test_cube_coverage.py
```

The first command recomputes all 998 comparison rows with the forward
program. The regression compiles a version that leaves a job's pivot and
raw-pair counts intact while omitting its 69,710 exact cube tests. It checks
that the driver rejects both the fresh report and a checkpoint containing
that report. It also checks rejection of a missing comparison row.

The original paired upper-band searches use the following domains and counts of retained pivots. The three placements are $a^5+b^q=c^3$, $a^5-b^q=c^3$, $b^q-a^5=c^3$.

| $q$ | Strict lower and inclusive upper height | Restriction on $b\ge2$ | Eligible | Retained |
| --- | --- | --- | ---: | ---: |
| 13 | $(2^{159},2^{178}]$ | $\gcd(b,30)>1$ | 9707 | 9081 |
| 14 | $(2^{120},2^{147}]$ | All | 1447 | 1353 |

The native forward search intersects shifted CRT progressions and the independent search combines bit masks for blocks of quotients. The signed mod-31 test excludes the missing pivots. Across both bands the only equality has $q=14$ and $(a,b,c)=(2^{28},2^{10},2^{47})$. The complete earlier searches supply the other ranges listed in the paper. The [comparison tables](inputs/height/) record those results. The `literal` replay covers all of those ranges directly, using the all-gcd mode of the independent kernel.

The complete literal replay with every nonunit pivot produced the
following counts. Signed pairs and exact root brackets are given in the
placement order defined above.

| Exponent | Maximum pivot | Jobs | Signed pairs | Exact root brackets | Distinct value triples |
| --- | ---: | ---: | --- | --- | ---: |
| 13 | 13237 | 414 | 674906982665453, 497812584848487, 191513327204212 | 240379826, 177306833, 68222453 | 10 |
| 14 | 1448 | 46 | 1004887824657, 754849405581, 270213228474 | 357207, 269079, 95607 | 2 |

Each literal job retains the exact half-open segment endpoints and all
sieve and root counts. The checker intersects the signed intervals of the
job's pivots with each segment and checks that the counts for every
segment sum to the job totals. It compares the three exact root counts
against `literal-counts.json`, which contains the independently computed
counts of bases passing all the same modular tests. The counter in
`literal_reference.cpp` forms the admissible fifth-base classes by
successive CRT lifts from individual moduli, with a different choice of
head moduli. It counts the admissible quotient intervals by intersecting
periodic masks. The native search tests the resulting candidates by
exact cube-root bracketing. The comparison checks the modular-survivor counts, and
the census checks every returned equality. Run
`python3 -B test_literal_coverage.py` to compile the original and
shortened versions of the final (q=13) job and check rejection of the
omitted pivot (b=13237) in both fresh and cached reports.

`literal-census.json` lists all twelve triples in increasing order of height for each exponent. Each presentation has the entries $a,b,c$, the placement index 0, 1 or 2 and the common gcd of the three bases. The command `census.py` independently brackets every possible signed interval, reconstructs all presentations of every listed value triple and checks their gcds. The exhaustive exclusion is the output of the full search `powers.py literal`.

The local modular tests use the published initial cases in Freitas, Naskręcki and Stoll, then recompute the necessary residue masks. A fixed curve and twist must work at all auxiliary primes. The record at 17 leaves the CM model 27a1 at twists −2 and 6. The nonsplit-Cartan theorem and integrality of a CM $j$-invariant are mathematical steps in the article. The exact support calculation at 13 bounds possible invariant radicals using prime positions. Its tail beyond the explicit prime table follows by the monotonicity argument in the article.

## Historical upper-band transcripts

From the repository root, `make transcripts` runs the same check as
`python3 -B streams.py` in this directory. The checker reads the 872 raw
native outputs in [literal-streams.tar.gz](transcripts/literal-streams.tar.gz)
in their original order. It recomputes the allowed pivots, signed interval
endpoints and counts. It checks both lists for all 436 batches and 325,866
quotient segments, the exact equality, and the ordered count table and
its digest.

## Sources and file provenance

The `inputs/` directories contain low-height kernels, comparison tables and
modular inputs grouped by calculation. The [provenance index](provenance/README.md)
locates the retained research records and documents the original paths.

The author version of Bennett, Ellenberg and Ng interchanges two references when discussing the exponents 5 and 6. The coefficient-one case at 5 follows directly from Bruin's Theorem 1.1. The proof in the paper at 4 uses Fermat's exponent-four theorem. At odd primes at least 7 we use the coefficient-one theorem of Bennett, Ellenberg and Ng, including their separate level-98 modular form at 7. [Bruin, 2003](https://www.cecm.sfu.ca/~nbruin/bruin_crelle.pdf) · [Bennett, Ellenberg and Ng](https://doi.org/10.1142/S1793042110002971)

The signed $(3,4,5)$ exclusion uses Siksek and Stoll's published Theorem 1.1. From the supplement root, `make source-345` independently reproduces the local exclusions of their §5 and the finite partial Selmer sets in §6. The linked proof gives the correct residue refinement and the abscissa in the genus-two map. The global point classifications on the quotients enter through the published theorem. [Reproduction and source notes](siksek-stoll/README.md) · [Journal article](https://doi.org/10.1112/blms/bdr086)

The conductor enumeration in the Frey assignment also produces the rational curve 288d1. Projective inertia at 3 excludes it for every exponent prime used here. The [Frey assignment](fns-assignment.md) also excludes the two irrational level-864 orbits. Its PARI/GP script checks the enumeration and both quadratic twist identities through the Sturm bound.

Other source hypotheses and the exact theorem numbers appear at their applications in the paper. In particular the cubic assertion of Darmon and Merel uses modularity over $\mathbb Q$, established by Breuil, Conrad, Diamond and Taylor. The reduction uses Chen and Siksek only in their verified exponent range. At 11 the modular assignment used in the even-exponent check retains CM models. [Darmon and Merel](https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf) · [Modularity](https://doi.org/10.1090/S0894-0347-01-00370-8) · [Chen and Siksek](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf) · [Freitas, Naskręcki and Stoll](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf)
