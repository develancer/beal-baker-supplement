# Independent target-first census of the signed repeated-prime family

Every recorded row covers the primitive signed equation \(x^r+y^r=z^q\) with distinct odd primes \(r,q\ge5\), \(x\le y\), \(xy\ne0\), \(z>0\) and \(\max(|x|^r,|y|^r,z^q)\le2^{120}\). The full computation found zero primitive triples in all 756 exponent pairs. It covered 1,541 weak factor lines in 779 disjoint slices. [Complete coverage and hit list](run/full/result.json) · [Read-only audit](run/full/audit.json)

The equality requires \(S=x+y>0\), since \(x^r>-y^r\) implies \(x>-y\) for odd \(r\). In particular \(y>0\). Also \(\gcd(x,y)=1\) for a primitive triple, since every common prime would divide \(z^q\) and hence \(z\). The identity
\[
  \frac{(S-y)^r+y^r}{S}\equiv r y^{r-1}\pmod S
\]
follows by expanding the numerator. Thus each prime \(\ell\mid S\) with \(\ell\ne r\) has valuation zero in this quotient. Its valuation in \(S\) has to be a multiple of \(q\). The necessary line bank is \(S=r^j u^q\), where \(j\ge0\), \(u\ge1\) and \(r\nmid u\). Also \(S\mid z^q\), so each target base is divisible by \(u r^{\lceil j/q\rceil}\). This uses a weaker condition on the ramified factor than the exact valuation formula in the other enumeration.

For \(N=\lfloor(2^{120})^{1/r}\rfloor\), the complete signed half-line for a fixed \(S\) is
\[
   S-N\le x\le\lfloor S/2\rfloor,\qquad
   y=S-x,\qquad 1\le S\le2N .
\]
This covers both negative and positive \(x\) under the ordered-summand convention. Let \(V(x)=x^r+(S-x)^r\). For \(x<S/2\), the inequality \(S-x>|x|\) makes \(V'(x)=r(x^{r-1}-(S-x)^{r-1})<0\). Consequently \(V\) decreases strictly through the integer interval, with the highest value at \(S-N\) and the lowest at \(\lfloor S/2\rfloor\). The raw stride multiples of \(z\) go from the first positive multiple through the exact \(q\)-th root of the smaller of \(2^{120}\) and the highest line value. The driver excludes every target below the lowest line value by an exact integer-root bracket.

For a sparse target range the checker inverts each \(z^q\) by binary search. For a dense range it walks increasing \(z\) and decreasing \(x\) together. At each target it moves \(x\) only while \(V(x)<z^q\). All larger \(x\) are then too small, and a strict excess at the current \(x\) also rules out all smaller \(x\). The pointer starts at the right endpoint and never revisits an \(x\). Either mode retains exact equalities and applies the nonzero and gcd tests. All powers for these decisions are GMP integers, and every argument determining a signed half-line is rechecked with Python integer powers. The target order and widened line bank are independent of scanning \(x\) and testing whether its power sum has an exact \(q\)-th root. [Independent implementation](invert.cpp) · [Line and coverage checker](run.py)

If \(r>120\), the nonzero signed repeated bases have absolute value 1. The only possible positive sum is 2, which cannot equal \(z^q\) with \(q\ge5\). If \(q>120\), then \(z=1\). Two positive repeated powers sum to at least 2, and the difference of two different positive \(r\)-th powers is at least \(2^r-1\). These same arguments explain why a unit target is excluded, even though its possible value is tested inside the finite bank. Every admissible nonunit mark pair therefore lies in the exact roster of distinct primes at least 5 through 113.

A repeated mark on both positive summands gives \(x,y>0\). A repeated mark on one summand and on the total gives \(x<0<y\) after moving the former across the equality. The independent census includes both by the same signed interval. The other summand order follows by exchange. For an identity with negative \(z\), simultaneous negation gives the positive normalization since all powers here are odd. Extracting a marked power from an original exponent preserves each term's prime support.

## Controls and verified coverage

A separate literal complement lookup compares all 36 cases at the three small height caps. In particular it finds \(4^5+4^5=2^{11}\) at and above the inclusive cap \(2^{11}\) in the all-gcd reference only. The kernel tests include both signs on \(x\), even and odd \(S\), the strict rejection of a near-boundary non-target, and an exact signed hit on the term-height boundary at \(6^5\) which disappears below it. The gcd and zero-base rejections are also exercised explicitly. The exact quotient at \(r=5,x=-1,y=6\) is 1555. The three timing pilots traverse the entire selected rows \((5,7),(7,5),(11,5)\) at \(2^{120}\). [All small controls](run/controls/result.json) · [Complete timing pilots](run/pilot/result.json)

| Scope | Labels | Weak lines | Raw stride targets | Targets below the line | Inverse targets | Line evaluations | Primitive hits |
|---|---:|---:|---:|---:|---:|---:|---:|
| Small controls | 36 | 48 | 85 | 1 | 84 | 120 | 0 |
| Full-height pilot | 3 | 81 | 66,532,694 | 7,256,443 | 59,276,251 | 11,202,391 | 0 |
| Full census | 756 | 1,541 | 277,781,758 | 21,371,632 | 256,410,126 | 11,454,503 | 0 |

The full run recorded 675 lines handled by binary inversion, 415 by merging and 451 with no targets in the exact range. It took 1.015 seconds with eight workers. The 783 compiler, control and search process receipts all record exit zero and empty stderr. [Full runtime](run/full/terminal.json) · [Commands and source digests](run/full/start.json)

Of the 798 equality evaluations there are 796 zero-coordinate cases and two imprimitive diagonal cases. The former can be reconstructed without enumeration because \(x=0\) requires \(y=S\) and \(q\mid j\), in addition to \(x=0\) lying in the signed interval. For a diagonal, the identity \(z^q=2x^r\) forces \(x=2^a t^q\) with \(t\) odd. The weak-line divisibility gives \(q\mid a+1\), and the target gives \(q\mid ra+1\), so \(r\equiv1\bmod q\). Checking the finite bounds on \(a,t\) identifies the two diagnostic witnesses \(x=y=16,z=512\) and \(x=y=512,z=1048576\), both with \(r=11,q=5\). This checks every rejection count without requiring a complete all-gcd search outside the weak bank. [Valuation reconstruction](rejections.py) · [Exact diagnostic witnesses](rejections.json)

The standalone exact calculation supports E2 for the complete finite primitive scope. A separate complete generator can support E3 by comparison. These finite conclusions concern the specified cap.

## Replay

Run from the repository root with fresh destinations. The option --resume-from OLD_DIRECTORY reuses only complete slices with identical scope, command, source and binary digests. A verified primitive hit would record its exact signed and powered coordinates and terminate remaining search processes.

~~~sh
/usr/bin/python3 -I -B artifacts/m2/t1073-repeated-primes-factor-lines/independent/run.py controls /tmp/t1073-inverse-controls-fresh --workers 4
/usr/bin/python3 -I -B artifacts/m2/t1073-repeated-primes-factor-lines/independent/run.py pilot /tmp/t1073-inverse-pilot-fresh --workers 3
timeout --signal=TERM --kill-after=5 3800s /usr/bin/python3 -I -B artifacts/m2/t1073-repeated-primes-factor-lines/independent/run.py full /tmp/t1073-inverse-full-fresh --workers 8
/usr/bin/python3 -I -B artifacts/m2/t1073-repeated-primes-factor-lines/independent/run.py audit artifacts/m2/t1073-repeated-primes-factor-lines/independent/run/full
/usr/bin/python3 -I -B artifacts/m2/t1073-repeated-primes-factor-lines/independent/rejections.py
~~~
