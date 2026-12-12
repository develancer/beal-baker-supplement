# The fourth, cubic and thirteenth power under the explicit inequality

No positive primitive equality satisfying the strict explicit Baker inequality on its own powered terms can have three distinct exponent positions divisible by \(4,3,13\). This covers all placements and arbitrary positive integer multiples of the displayed marks. Setting the corresponding bases to the complementary powers leaves the powered terms and their prime support unchanged. Sign changes on the cubic or thirteenth term give \(u^4+v^3=c^{13}\). If a positive base is one, the other powers would differ by one, or the total would be two. Neither can occur with these marks by Mihăilescu's theorem and direct arithmetic. [P7337 interval caps and source assumptions](../three-base-frobenius-support/proof.md) · [Mihăilescu, 2004](https://doi.org/10.1515/crll.2004.048)

The strict Baker and fixed-curve argument supplies the following inclusive caps for \(|c|\), taking the largest of the three placement caps for each row.

| \(E\) | Frey twist \(d\) | Maximum \(|c|\) | Terminal signed bases |
|---|---:|---:|---:|
| 864a1 | 2 | 134,217,727 | 0 |
| 864b1 | \(-6\) | 2,519,987,149 | 0 |
| 864c1 | \(-6\) | 779,763,583 | 0 |
| 864c1 | 2 | 1,401,782,511 | 0 |

The two methods agree on 1,336 complete sets of allowed projected signed base residues, including the eight rows at modulus 72. At each auxiliary prime through 1009 distinct from the mark, the good case requires one untwisted trace whose quadratic twist matches the target modulo the mark. The powered value is taken in its actual class modulo the twelfth powers. The zero class uses the nodal trace. The native method enumerates residues in a fixed wheel and checks its progressions. The independent method recovers the raw masks from the FNS rows and point counts, then combines successive residues by CRT before testing the remaining moduli. Both methods agree on the exact signed lists. The four thirteenth-power rows cover 9,671,501,932 labelled signed bases. [Complete comparison and processes](run-v1/manifest.json) · [Published FNS lemmas at the thirteenth mark](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=36)

The same methods compare \(2\le |c|\le2^{35}\) on the four non-CM rows at 11 in the domain \(u^4+v^3=c^{11}\). Here the base interval is imposed directly. The signed survivor counts are 4, 6, 1, and 30 in rows \((864\mathrm{a}1,2),(864\mathrm{b}1,-6),(864\mathrm{b}1,2),(864\mathrm{c}1,2)\) respectively. These 41 bases are the complete necessary residue lists in that range. The pilot compared 65,520 labelled signed bases across all eight rows, with an independent direct interval traversal as a further control. [Ordered full lists](run-v1/full-survey.stdout)
