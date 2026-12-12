# The conductor-288 and irrational level-864 cases in the Frey assignment

Let \(p\ge11\) be prime and let \(u,v,c\) be pairwise coprime integers with \(u^4+v^3=c^p\) and \(|u|,|v|,|c|>1\), as in Section 2. Apply Freitas–Naskręcki–Stoll (FNS) to \((u^2,v,c)\). Proposition 2.4 gives irreducibility, using Lemma 8.1 at \(p=13\). In the proof of Lemma 2.3, the conductor calculation and level lowering leave weight-two newforms at levels \(2^r3^s\) with \(r\in\{0,1,5\}\) and \(s\in\{1,2,3\}\). We give a separate argument for the irrational orbits and include one additional rational isogeny class, \(288\mathrm d1\colon y^2=x^3-9x\). [FNS, published article](https://doi.org/10.1112/S0010437X19007693) · [Final author version, Lemma 2.3 and Proposition 2.4](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=5) · [Cremona 288d1](https://www.lmfdb.org/EllipticCurve/Q/288d1/)

The rational systems at the nonempty levels are represented by the following quadratic twists. The other four levels \(3,6,9,18\) have zero newspace. Level 864 also has the two degree-two orbits over \(\mathbb Q(\sqrt{13})\) discussed by FNS.

| Level | Rational representatives, up to isogeny | Sturm bound |
| --- | --- | ---: |
| 27 | \(27\mathrm a1\) | 6 |
| 54 | \(54\mathrm a1\) twisted by \(1,-3\) | 18 |
| 96 | \(96\mathrm a1\) twisted by \(1,-1\) | 32 |
| 288 | \(288\mathrm a1\) twisted by \(1,3\), \(96\mathrm a1\) twisted by \(3,-3\), and \(288\mathrm d1\) | 96 |
| 864 | Each of \(864\mathrm a1,864\mathrm b1,864\mathrm c1\) twisted by \(1,-1,3,-3\) | 288 |

The full reduction and arithmetic replays run the enumeration. Run it on its own from the supplement root with PARI/GP.

~~~sh
gp -q -f reduction/inputs/modular/cartan/levels.gp
~~~

The script checks the newspace dimensions and compares each rational form with the candidate elliptic curves through the Sturm bound. It gives 22 rational forms and two quadratic orbits. Exactly one form requires \(288\mathrm d1\) after testing the eight squareclasses \(d\in\{\pm1,\pm2,\pm3,\pm6\}\). The script uses the models in Lemma 2.3 and \(y^2=x^3-9x\). [FNS, equations of the seven models](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=6)

The extra curve is the 3-twist of \(y^2=x^3-x\), which has discriminant 64 and good reduction at 3. Its mod-\(p\) representation therefore has trivial projective inertia at 3, as does each of its quadratic twists. For the Frey curve \(F\colon y^2=x^3+3vx-2u^2\), we have \(\Delta(F)=-1728c^p\) and \(j(F)=1728v^3/c^p\). The two possibilities for \(c\) give nontrivial projective inertia in both cases.

- If \(3\nmid c\), then \(F\) has \(3\)-adically integral \(j\) and potentially good reduction. Its \(p\)-adic inertia image is finite and reduction modulo \(p\) is injective on that image, since \(1+pM_2(\mathbb Z_p)\) is torsion-free for odd \(p\). If the reduced image were scalar, the unramified cyclotomic determinant would force it to be contained in \(\{\pm I\}\). Killing inertia over the maximal unramified field would then give good reduction at ramification index \(e\le2\). The displayed discriminant has valuation \(3e\) there, and an isomorphic good model requires \(12\mid 3e\), since Weierstrass changes of variables alter the valuation by a multiple of twelve. This is impossible. [Serre–Tate, good reduction criterion](https://doi.org/10.2307/1970722)
- If \(3\mid c\), then \(3\nmid v\) by coprimality. Now \(-v_3(j)=p v_3(c)-3>0\), and a quadratic twist is a split Tate curve with parameter \(Q\) of that valuation. Over the maximal unramified field, \(\mu_p\) is present and \(Q^{1/p}\) has nonintegral valuation. Inertia thus moves \(Q^{1/p}\) by a nontrivial factor in \(\mu_p\). In the Tate basis given by \(\mu_p\) and \(Q^{1/p}\), this is a nontrivial unipotent matrix and has nontrivial projective image. Quadratic twisting multiplies the action by scalars, so the same projective conclusion holds for \(F\). [Tate uniformization](https://people.math.harvard.edu/~ctm/home/text/others/tate/tate-unif/tate-unif.pdf)

The projective comparison thus excludes \(288\mathrm d1\) for every \(p\) in our range.

## The two irrational orbits

Let \(f\) be a normalized representative of either orbit, with coefficients \(a_n\). The script checks \(a_5^2=a_7^2=13\). If a Frey twist matches \(f\) modulo a prime above \(p\), then at \(q=5,7\) its trace modulo \(p\) is represented by an integer \(m\) with \(m^2\le4q\) at good reduction, or by \(m=\pm(q+1)\) at multiplicative reduction. Indeed, the twist is unramified at \(q\), and if \(q\mid c\) the Frey model has unit \(c_4=-144v\) and discriminant valuation \(p v_q(c)\), so the latter trace follows from the Tate curve. In both cases \(p\mid m^2-13\). At 5 the possible absolute values of \(m\) are \(0,1,2,3,4,6\), leaving \(p\in\{13,23\}\). At 7 they are \(0,1,2,3,4,5,8\), leaving \(p\in\{13,17\}\). Hence \(p=13\).

Let \(\sigma\) be the nonidentity automorphism of \(\mathbb Q(\sqrt{13})\), and let \(\chi(n)=\left(\frac{12}{n}\right)\) be the primitive quadratic character of conductor 12. Using \(\sigma(x)=\operatorname{Tr}(x)-x\) in the quadratic field, the script checks
\[
  \sigma(a_n)=\chi(n)a_n \qquad (1\le n\le288).
\]
This proves \(f^\sigma=f\otimes\chi\) by the Sturm bound. Indeed, each translation by \(t=r/12\) with integral \(r\) normalizes \(\Gamma_0(864)\). Conjugating a matrix with entries \(A,B,C,D\) by this translation gives entries \(A+tC,B+t(D-A)-t^2C,C,D-tC\), which are integral since \(144\mid C\) and \(A\equiv D\bmod12\). The latter congruence follows because every unit modulo 12 squares to one. The translations preserve cuspidality, and the sum of \(f(z+r/12)\) weighted by \(\chi(r)\) over residues modulo 12, divided by the Gauss sum, has coefficients \(\chi(n)a_n\). Thus both forms have weight two and level 864.

The unique prime over 13 is ramified, so \(\sigma\) acts trivially on the residue field. Write \(\rho\) for the action on the 13-torsion of the matching Frey twist. At every prime \(q\nmid 6\cdot13c\) with \(\chi(q)=-1\), the trace of \(\rho(\mathrm{Frob}_q)\) vanishes modulo 13. By Chebotarev applied to the finite image of \((\rho,\chi)\), the same holds for every \(g\) with \(\chi(g)=-1\). Complex conjugation \(\tau\) acts with determinant \(-1\) and squares to the identity, so we may take \(\rho(\tau)=\operatorname{diag}(1,-1)\) over \(\mathbb F_{13}\). Since \(\chi\) is even, both \(\rho(g)\) and \(\rho(\tau g)\) have trace zero. Thus both diagonal entries of \(\rho(g)\) vanish. Every element of \(\ker\chi\) is a product of two elements outside it and therefore acts diagonally. This puts the image in the normalizer of a split Cartan.

For any prime \(\ell\mid c\), coprimality gives \(v_\ell(j(F))=v_\ell(1728)-13v_\ell(c)<0\). Such a prime exists since \(|c|>1\). The twist has the same \(j\), so cannot have CM. This contradicts [Balakrishnan, Dogra, Müller, Tuitman and Vonk, Annals of Mathematics 189 (2019), Theorem 1.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v189-n3-p06-s.pdf#page=4), which excludes a split Cartan normalizer at 13 for a non-CM elliptic curve over \(\mathbb Q\).

## The resulting assignment

The remaining rational forms give the original seven representatives. Equal newforms give the same semisimplified residual representation, and the Frey representation is irreducible. Composing the twists on the target and the Frey curve only multiplies squareclasses in \(\{\pm1,\pm2,\pm3,\pm6\}\).

For \(p=13\), Lemma 8.2 supplies the subsequent CM exclusion, with the symplectic statement expressed using \(96\mathrm a2\). The rational 2-isogeny to \(96\mathrm a1\) reverses symplectic type modulo 13. For \(p=11\), the CM exclusion used in the fourth-power argument is the calculation of §7.1. The GRH-dependent class groups of Theorem 7.1 concern its remaining curves. [FNS, Lemmas 8.1 and 8.2](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=36) · [FNS, §7.1](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=23)

In the irreducibility argument of Proposition 2.4, the integral \(j\)-invariant case also includes \(p=37\). The two rational 37-isogeny values \(-7\cdot11^3\) and \(-7\cdot137^3\cdot2083^3\) both have valuation one at 7. For the Frey curve, coprimality gives either a nonnegative multiple of three or a negative multiple of 37 for \(v_7(j)\). This excludes both values. [Lemos, §2](https://arxiv.org/pdf/1702.01985#page=5) · [FNS, Proposition 2.4](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=7)
