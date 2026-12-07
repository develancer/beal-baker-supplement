# The signed septic equation

Let \(X,Y,Z\) be nonzero, pairwise coprime integers satisfying \(X^5+Y^3=Z^7\). The proof uses the specialization of \(\Phi(T)=15T^7-35T^6+21T^5\) at \(t=X^5/Z^7\). The complete argument is in Section 3 of the paper and the following supplements.

1. The factorization at \(7\) leaves three possible proper partitions. The written descents and accompanying exact checks eliminate the partition \((2,5)\) when \(7\mid X\), \((3,4)\) when \(7\mid Y\), and \((1,6)\) otherwise. [Irreducibility proof](irreducibility/proof.md)
2. At \(2\) the only possible unramified degree profiles are \((1,3,3)\) and \((1,2,4)\). The remaining local algebras occur at \(3,5,7\). The discriminants and a bounded integral generator put the field in a complete Hunter search. Every qualifying field is pure or the specified exceptional degree-seven field. [Local proofs and field enumeration](hunter/README.md)
3. A pure field forces a rational original parameter on a Fano quotient over \(\mathbb Q(\sqrt{-7})\). The descent and exact \(29\)-adic calculation give only \(0,1,\infty\), which are excluded by \(XYZ\ne0\). [Specialization argument](fano-bridge.md) · [Pure-field proof and replay](pure/README.md)
4. The last field gives a fifth-power class satisfying two incompatible residue-character conditions. [Exceptional-field proof and replay](../README.md)

From the verification supplement directory, `make septic JOBS=8 WORK=/path/to/replay-work` runs the arithmetic for these four parts. For the Lean sign transfer, separability, fixed-field residue terms and the logical assembly, run `formal/check.sh` with the pinned mathlib environment prepared. The full computational proof uses exact integer and finite-field operations, certified maximal orders and class groups, and a finite-precision \(29\)-adic certificate with a proved error bound. See each component's guide for its dependencies and individual commands.
