# Prime cutoffs for the fifth, eleventh, and cubic powers

Run this from the supplement root to reproduce the ten cutoff pairs for
$k=23,\ldots,32$. It requires only the Python standard library.

```sh
python3 -B reduction/inputs/bounds/cutoffs.py
```

In Section 5, $H$ is the largest powered term, $R=\operatorname{rad}(abc)$,
$D=abc/R$, and $k$ is the number of distinct primes in $R$. Write $P_k$
for the product of the first $k$ primes. Combining the strict Baker
inequality with the placement product bound gives a necessary condition
$S_k(D,R)>0$, where

$$
S_k(D,R)=103\log\frac{6}{5k!}+\log M^{165}-165\log D
         -62\log R+103k\log\log R.
$$

The script uses $D=1$ and the largest of the three placement coefficients,
$M^{165}=33^{33}15^{15}/48^{48}$, to get an upper bound valid in every
placement. If a prime $p$ divides $R$, the other $k-1$ distinct prime
factors cost at least $P_{k-1}$, so $R\ge P_{k-1}p$. The slope of the
score with respect to $\log R$ is $103k/\log R-62$. The script checks
that this is negative from $P_k$ onward.

`prime_cutoff` brackets the sign change for $R=P_{k-1}n$ by binary search
on the integer $n$. It then finds the adjacent primes by trial division
through each candidate's integer square root. It confirms a positive
lower score at `max_prime` and a negative upper score at `next_prime`.
For example, at $k=28$ these primes are $11{,}383$ and $11{,}393$.
The positive score means the relaxed inequality permits the first prime.
The negative score excludes the second prime and all larger primes in an
actual Baker placement. Every comparison uses rational interval arithmetic.
`logs` reduces the argument by a power of two, bounds the tail of 22 terms
of the logarithm series, and rounds the two endpoints outward.

The `max_loss` entries are ceilings on $D$. For $k\ge24$ the check
rejects $D=\texttt{max\_loss}+1$ at $R=P_k$, and the score decreases
as either $D$ or $R$ grows. For $k=23$, the ceiling applies from
$H=2^{184}$ and comes from the height score. The final output also
checks the two height and radical-ratio bounds for $k=31,32$.

## Connection to the Lean file and the searches

[The Lean proof](../../../formal/BakerBeal.lean) lists the ten pairs in
`Eleventh.primeCutoffs`. `prime_cutoff_verified` checks primality, the gap
between the two primes, the score signs, and the slope inequality.
`prime_factor_le_cutoff` proves the resulting upper bound for any prime
of $R$ under the relaxed product bound and Baker inequality. `make audit`
runs [eleventh/bounds.py](../../../eleventh/bounds.py) and compares all ten
pairs with the independent Python calculation.

The high searches use `Eleventh.carrierRows` and `Eleventh.productOnlyRows`
to specify the required scopes in Lean. In the native carrier replay,
[domain/inputs.py](../../../eleventh/domain/inputs.py) reads the corresponding
certified bounds by $(D,k)$ from [`envelopes.json`](../../../eleventh/inputs/bounds/envelopes.json),
[`literal-endpoints.json`](../../../eleventh/inputs/bounds/literal-endpoints.json),
and [`carrier-heights.json`](../../../eleventh/inputs/bounds/carrier-heights.json).
[`check_squarefree.py`](../../../eleventh/inputs/bounds/check_squarefree.py)
verifies the separate radical and prime ceilings in `envelopes.json`.
[The generator](../../../eleventh/domain/forward.py) and
[the independent checker](../../../eleventh/domain/check.py) derive the
integer prime limit as $\lfloor R_{\max}/P_{k-1}\rfloor$.
For $(D,k)=(1,28)$ the cubic total gives
$R_{\max}=\lfloor(106391P_{28}-1)/1000\rfloor$ and $P_{28}=107P_{27}$,
so the search limit also comes to $11{,}383$. At $(1,25)$ the analogous
integer limit is $97{,}874$, and the largest prime below it is $97{,}871$.
`make audit` compares the actual search parameters with the Lean rows
and checks the saved `prime_inclusive` fields of the carrier domains.
The separate carrier prime banks serve to force a sufficiently large
complementary divisor. See the [Section 5 replay guide](../../../eleventh/README.md).

The replay scripts import the rational arithmetic helpers from `cutoffs.py`.
The ten pairs printed by its command-line entry point give the relaxed
prime bounds. The row-specific domains come from the radical bounds above.
