\\ types5.gp -- the Q_5-isomorphism type of the fibre of j : X_0(11) -> P^1 over the representatives of the
\\ 5-adic regions of good j-values: degrees and ramification of the irreducible factors
\\ of G_j over Q_5, compared with K_864a1 (x) Q_5 = Q_5 x Q_5 x Q_{5^5} x Q_{5^5}.
default(nbthreads, 1);
read("output/jmap11_data.gp");
ftype(j0) = {
  my(G = subst(Fxj, jj, j0), fa = factorpadic(G, 5, 30), out = List());
  for(i = 1, #fa[,1], my(g = fa[i,1], d = poldegree(g));
    \\ ramification index of the field of a root: via the Newton polygon of g(x + c) is awkward; use the
    \\ discriminant valuation of the (monic, integral) factor: v_5(disc) = 0 iff unramified with a 5-integral basis
    my(gl = Pol(apply(c -> truncate(c), Vec(g)), x));
    listput(out, [d, fa[i,2], valuation(poldisc(gl), 5)]));
  vecsort(Vec(out));
}
{
print("region I.a (j = j1 mod 5, j1 = 1, 2, 4; fibre type constant on j1 + 5 Z_5 when G_{j1} mod 5 is squarefree):");
for(j1 = 0, 4, my(G = subst(Fxj, jj, j1), Gb = G * Mod(1, 5), fa = factormod(Gb));
  print("  j = ", j1, ": G_j mod 5 factor degrees ", apply(poldegree, fa[,1]~), " multiplicities ", fa[,2]~, "; Q_5-type [deg, mult, v5(disc)] ", ftype(j1)));
print("region II (j = 1728 - 25 eps r^2): ");
for(eps = 1, 2, for(r = 1, 3, my(j0 = 1728 - 25*eps*r^2); print("  eps = ", eps, ", r = ", r, ": ", ftype(j0))));
print("  eps = 1, r = 5: ", ftype(1728 - 25*25)); print("  eps = 2, r = 5: ", ftype(1728 - 50*25));
print("region I.b (j = 125 t^3):");
for(t = 1, 5, print("  t = ", t, ": ", ftype(125*t^3)));
print("the canonical point j = -216: ", ftype(-216));
}
