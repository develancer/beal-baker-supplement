# Section 3 · the signed (3,5,7) equation

The proof excludes nonzero pairwise coprime integers satisfying \(X^5+Y^3=Z^7\). It follows the degree-seven specialization of \(\Phi(T)=15T^7-35T^6+21T^5\) at \(t=X^5/Z^7\).

| Step | Written proof and replay |
| --- | --- |
| Irreducibility | The local calculation at 7 leaves three possible factorizations. A separate descent rules out each one. [Proof and 106 arithmetic checks](full/irreducibility/proof.md) |
| Field enumeration | The local types and discriminants constrain a bounded Hunter census. Every surviving field is pure or the specified exceptional degree-seven field. [Coverage proof and commands](full/hunter/README.md) |
| Six pure fields | The ordered-root cover gives a point on a Fano quotient over \(\mathbb Q(\sqrt{-7})\). The rank bound and paired-disc argument give only \(t=0,1,\infty\). [Ordered-root cover](full/fano-bridge.md) · [Written proof](full/pure/proof.md) · [Arithmetic replay](full/pure/README.md) |
| Exceptional field | The global fifth-power class has incompatible local characters at 11 and 19. [Derivation and commands](exceptional.md) |

From the supplement root, `make septic JOBS=8 WORK=.replay/septic` runs the arithmetic for all four steps. The [pure-field replay guide](full/pure/README.md) explains the download needed by this command. The written proofs and the [Lean input guide](../formal/README.md) are available directly in the checkout.
