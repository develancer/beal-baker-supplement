# Exact three-prime censuses at five smaller floors

Let \(A,B,C\) be positive integers, \(x,y,z\) integers at least 3, and \(A^x+B^y=C^z=H\). At floor \(f\), allow three pairwise distinct primes at least \(f\), each dividing the exponent at its assigned position. Each row covers all gcds and both summand orders up to the inclusive height shown.

| \(f\) | Height cap | Value triples with sorted summands | Ordered presentations | Primitive triples | First nonprimitive height |
|---:|---:|---:|---:|---:|---:|
| 3 | \(2^{60}\) | 15 | 283 | 0 | \(2^{22}\) |
| 5 | \(2^{120}\) | 10 | 336 | 0 | \(2^{56}\) |
| 7 | \(2^{176}\) | 4 | 119 | 0 | \(2^{78}\) |
| 11 | \(2^{264}\) | 4 | 91 | 0 | \(2^{188}\) |
| 13 | \(2^{324}\) | 2 | 56 | 0 | \(2^{222}\) |

Two independently exhaustive algorithms agree on every value triple, assigned mark and term gcd. The parity calculation separates the two-odd, all-even and unit contributions. Its two-odd cells use the inverse odd-power map modulo the least dyadic modulus forced by the missing mark. Its all-even cells use the common minimum valuation before forming exact sums and positive differences of the two odd cofactors. The least-mark method takes all signed pairs of values marked with the two larger primes, applies exact congruence and root tests, and checks unit summands separately. The C++ engines are the frozen sources from T1070. Each new driver covers precisely the row in its recorded input. The Python comparison independently brackets all base caps, checks every dyadic progression count and cofactor box, and matches all CRT pivot counts. [Full catalogue and counts](comparison.json) · [Parity driver](run-parity.py) · [Independent method and replay](independent/method.md) · [Proof of the two orientations](../t1070-three-prime-gap/result.md)

For each nonunit value \(V\), every exponent \(e\ge3\) satisfies \(e\le\lfloor\log_2 V\rfloor\), and its base is the positive exact \(e\)-th root. One calculation tests all these roots directly. A second extracts exact prime roots to compute the maximal exponent, which is the gcd of the prime valuations. Each extraction divides the gcd by the prime used, and this continues until the remaining gcd is one. The divisors of the maximal exponent give exactly the same exponent roster. Then the position-wise prime divisors give all distinct mark assignments, with \((A,B)\) interchanged when needed. A unit, if present, would use the symbolic unrestricted prime and exponent rule. Both censuses cover the unit test and give an empty unit list. Since a prime divides a base exactly when it divides its positive power, the gcd classification is valid across representations. [Exact reconstruction](compare.py)

The reported first heights are attained by \((2^{K-1},2^{K-1},2^K)\) for \(K=22,56,78,188,222\), respectively. They are the unique triples at their first heights. Only floor 3 contains triples with unequal summands. These are the three primitive ratios \((1,8,9)\), \((3,125,128)\), and \((100,243,343)\) scaled by \(3^{15},3^{21},3^{33}\), by \(3^{21}\), and by \(10^{15}\), respectively. For example, the last ratio is \(10^2+3^5=7^3\), and multiplying each term by \(10^{15}\) makes \(10^{17}\), \(243\cdot10^{15}\), and \(343\cdot10^{15}\) carry distinct marks \(17,5,3\). A separate CRT reconstruction confirms the minimal scales and all their marks. For fixed assigned marks \(p,q,r\) and a primitive ratio, the common scale valuations solve three congruences, with every additional scale obtained by a positive integral \(pqr\)-th power multiplier. Here \(pqr>k\), so any multiplier greater than one exceeds the height cap. The same divisibility forces the odd part of every equal summand to be 1 throughout these ranges. [Reconstructed shapes](independent/shape.json) · [Scale argument for general ratios](../t913-height144/family.md)

## Height bound for unequal nonprimitive summands

For an arbitrary integer floor \(f\ge3\), let \(a<b\) be the two least eligible primes and set \(m=ab\). Suppose a marked triple has \(D=\gcd(A^x,B^y,C^z)>1\). If a prime \(\ell\mid D\), the minimum of its three valuations occurs at least twice. A unique minimum would give just one nonzero term modulo \(\ell\) after division by this minimum power, contradicting the additive relation. Both corresponding prime marks divide the minimum valuation, so \(v_\ell(D)\ge m\). In particular,
\[
H\ \ge\ 2D\ \ge\ 2\ell^m .
\]
If \(H<2^m3^a\), this excludes every \(\ell\ge3\) because \(3^{b-1}>2^b\) for \(b\ge3\), and hence \(2\cdot3^m>2^m3^a\). Thus \(D=2^d\), \(d\ge m\). After removing \(2^d\), the two odd terms have exact marks \(p,q\ge a\) dividing \(d\) and are positive odd \(p\)-th and \(q\)-th powers. Any such term exceeding 1 is at least \(3^a\) and would force \(H\ge 2^m3^a\). They are therefore both 1 and must be the two summands. The other position is 2. This gives
\[
  (A^x,B^y,C^z)=(2^d,2^d,2^{d+1}),\qquad pq\mid d,\quad r\mid d+1.
\]
Conversely, any \(d\ge1\) and distinct allowed marks satisfying these divisibilities realize this nonprimitive diagonal by exact powers. Consequently, an earliest admissible diagonal in the stated band is a sharp first nonprimitive height for its floor. For the five specific first heights in the table, the exact inequality \(2\cdot3^m>2^K\) holds throughout \(H\le2^K\). The valuation proof gives only eight \((d,p,q)\) cells, and the 98 odd cofactor pairs in these cells check both signs directly. The three nonfinal cells have 3, 36 and 54 pairs and give no matches. Each of the five final cells contributes exactly its diagonal. [Small exhaustive minimum check](minimum.py) · [Exact strata](minimum.json) · [Earlier common-valuation principle](../t939-two-primes/minimum/result.md)
