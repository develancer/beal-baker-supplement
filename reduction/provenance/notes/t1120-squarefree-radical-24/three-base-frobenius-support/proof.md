# Fixed-model prime assignments and explicit Baker height

Let \(u,v\) be nonzero integers and \(w>1\) an integer with \(\gcd(u,v,w)=1\), \(u^4+v^3=\epsilon w^p\), \(p\in\{11,13\}\), \(\epsilon\in\{-1,1\}\). The signed root is \(c=\epsilon w\). Write \(F:y^2=x^3+3vx-2u^2\), \(R=\operatorname{rad}(|uv|w)\), \(H=\max(u^4,|v|^3,w^p)\). There is one fixed row \((p,E,d)\) of the table below for the whole triple, with the published identification \(F^{(d)}[p]\simeq E[p]\). The p=11 CM exclusion uses the unconditional portion of FNS §7.1. At 13, FNS Lemmas 8.1 and 8.2 give the irreducibility and non-CM restriction. The square input to the first coordinate in FNS, Tables 1–3, Lemmas 5.2–5.3 and the exact good or nodal tests through 97 restrict the rows to the displayed eight. The source-check date is 4 December 2026 UTC. [FNS, published paper](https://doi.org/10.1112/S0010437X19007693) · [Final author version, §7.1](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=23) · [Final author version, Lemmas 8.1–8.2](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=36)

At an auxiliary prime \(q\nmid6p\), at most one base vanishes. For \(u=0\) in the field the short model is \(y^2=x^3+A x\) with \(A=3v\ne0\). For \(v=0\) it is \(y^2=x^3+B\) with \(B=-2u^2\ne0\). The trace spectra are covered by fourth-power classes of \(A\) and the sextic classes of the actual squared coefficient \(B\). The scaling \((u,v)\mapsto(t^3u,t^4v)\) preserves each curve up to isomorphism and multiplies the powered term by \(t^{12}\). Since \(p\nmid12\), in every nonzero orbit some representative has powered term in the image of the \(p\)-th power map. Thus the axis admissibility test uses exactly the two indicated spectra. At \(w=0\), use the nodal trace \(\chi_q(-3)(q+1)\). Each allowed base position compares this untwisted trace multiplied by \(\chi_q(d)\) against \(a_q(E)\bmod p\). Assign all three positions at \(2,3,p\) to obtain the stated necessary relaxation. [Direct curve trace survey](survey.py) · [Independent field and class checker](check.py)

Both exact methods agree on 2,432 masks in the eight rows at 304 primes through 2003. For example, at \(p=13,q=19,E=864\mathrm{c}1,d=2\), the actual trace set for \(v=0\) is \(\{-7,-1,8\}\), whereas a general sextic twist would admit trace \(-8\), giving a false position. At 11 and 864b1 the choices \(d=-6\) and \(d=2\) allow 29 and 59 in \(w\), respectively. Neither putative fixed twist allows both. The mask for the whole radical is the union of the three allowed base positions inside that one fixed row. [Exact pointwise comparison](run-v1/full-survey.stdout)

## Explicit height caps

For all primes above 2003 relax the assignment to allow every position. Write \(Q_k\) for the product of the first \(k\) primes from the union for one fixed row. Every corresponding radical with \(k=\omega(R)\) has \(\log R\ge L_k=\log Q_k\). Let \(i,j\) be the summand exponents among \(3,4,p\), \(s=1/3+1/4+1/p\), \(\lambda=1/s-1\), and
\[
 m=m_{i,j}=\frac{\log(j/(i+j))}{i}+\frac{\log(i/(i+j))}{j}.
\]
Maximizing the normalized summand product gives \(\log R\le m+s\log H\). The largest \(m\) over the three placements is \(m_{4,p}\), since increasing a summand exponent increases its normalized power factor for any fixed summand ratio.

For \(t=\log R\) at a binary height floor \(2^h\), the logarithm of Baker's upper bound divided by \(H\) is bounded by
\[
 g(t)=\log\frac6{5k!}+t+k\log t-\max\big(h\log2,(t-m)/s\big).
\]
Below \(m+sh\log2\) the score increases. On the other branch its derivative is \(-\lambda+k/t\), so its exact maximum subject to \(t\ge L_k\) occurs at \(\max(L_k,m+sh\log2,k/\lambda)\). At \(h=0\) this gives the unrestricted maximum. For each row the finite programs choose a support count \(K\) with negative unrestricted score for \(m_{4,p}\) and a positive rational \(a\le\lambda-K/L_K\). The averages \(L_k/k\) increase, so for every \(k\ge K\) the unrestricted maximum is at \(L_k\). If \(q\) is the next allowed prime, the ratio of successive values of the exponentiated unrestricted bound satisfies
\[
 q^{-\lambda}(1+\log q/L_k)^k\frac{L_{k+1}}{k+1}\ \le\ q^{-a}\log q.
\]
The certified inequalities \(a\log q>1\) and \(\log\log q<a\log q\) at the first next prime persist for all larger primes by monotonicity of \(\log x-ax\) for \(x\ge\log q\). This proves the unrestricted exclusion of \(k\ge K\), also when the prime lies beyond the exact assignment table. [Exact rational evaluation](rational.py) · [Independent Arb evaluation](arb.py)

For each chart both methods certify the first integer \(h\) with negative scores at every remaining \(1\le k<K\) and verify a positive score at the preceding height. The following entries are the separate strict upper exponents for \(H<2^h\) under the strict explicit Baker premise, in the order \((i,j)=(3,4),(3,p),(4,p)\). The exact inclusive \(w\) bounds are the integer roots of \(2^h-1\), using the same powered terms and integer heights. [All 24 chart and eight tail certificates](run-v1/rational.stdout)

| \(p\) | Model \(E\) | \(d\) | Excluded from \(k=K\) | Three binary height caps |
|---:|---|---:|---:|---|
| 11 | 864a1 | 2 | 46 | 511, 525, 525 |
| 11 | 864b1 | \(-6\) | 81 | 933, 946, 946 |
| 11 | 864b1 | 2 | 77 | 884, 898, 898 |
| 11 | 864c1 | 2 | 58 | 656, 669, 669 |
| 13 | 864a1 | 2 | 34 | 338, 350, 351 |
| 13 | 864b1 | \(-6\) | 39 | 393, 406, 406 |
| 13 | 864c1 | \(-6\) | 37 | 371, 384, 384 |
| 13 | 864c1 | 2 | 38 | 382, 395, 395 |

The preceding-height controls apply to the real-valued support envelope. They use the admissible-prime primorial as a lower bound and do not require a represented radical, a power, or an exact equality. All original positions with exponent multiples of \(4,3,p\) transfer to the signed equation with the same height and prime support. [Explicit inequality, Conjecture 1.2(3)](https://publi.math.unideb.hu/paper/2303/download/10_5486_PMD_2019_8397.pdf#page=2)
