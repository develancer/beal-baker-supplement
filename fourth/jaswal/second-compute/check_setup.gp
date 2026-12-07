\\ check_setup.gp -- separately written consistency checks of the input data (own code).
default(nbthreads, 1);
read("second-compute/data.gp");
D11 = (x - 16)^11;
\\ 1. F(x,J) from a, b by eliminating y: N(u - b y) = u^2 + u b - b^2 g3 with u = J D - a; F = -N/D.
u = J*D11 - aF;
Nrm = u^2 + u*bF - bF^2*g3;
Fc = -Nrm / D11;
print("1. F from a,b is a polynomial: ", type(Fc) == "t_POL" && denominator(content(Fc)) == 1, "; equals FNS (7.4): ", Fc == F74);
\\ 2. j at the rational torsion points: expected the three j-invariants with a rational 11-isogeny: -32768, -121, -24729001
jat(X, Y) = (subst(aF, x, X) + subst(bF, x, X) * Y) / (X - 16)^11;
print("2. j(5,5) = ", jat(5, 5), ", j(5,-6) = ", jat(5, -6), ", F(16, J) = ", factor(subst(F74, x, 16)));
\\ 3. norm of f_T to Q(x): alpha = x - 4, beta = -4x^2 + 30x - 55; N = -alpha^2 g3 - alpha beta + beta^2
al = x - 4; be = -4*x^2 + 30*x - 55;
print("3. N(f_T) = ", factor(-al^2*g3 - al*be + be^2), ";  f_T(5,5) = ", fT(5,5), ", f_T(5,-6) = ", fT(5,-6), ", f_T(16,-61) = ", fT(16,-61), ", f_T(16,60) = ", fT(16,60));
\\ 4. fibres over 0 and 1728
print("4. F(x,0) = ", factor(subst(F74, J, 0)), "\n   F(x,1728) = ", factor(subst(F74, J, 1728)));
\\ 5. the fields: fibre over j(E) irreducible, isomorphic to FNS Table 5
{
for(i = 1, #WE, my(E = ellinit(WE[i][2]), jE = E.j, G = subst(F74, J, jE));
  G = G / content(G);
  my(fa = factor(G), iso = nfisisom(KT5[i][2], G / pollead(G)));
  print("5. ", WE[i][1], ": conductor ", ellglobalred(E)[1], ", j = ", jE, ", fibre factor degrees ", apply(poldegree, fa[,1]~), ", isomorphic to FNS Table 5 field: ", #iso > 0,
        ";  a_5(E) = ", ellap(E, 5), "; FNS Table-5 poly disc v_5 = ", valuation(poldisc(KT5[i][2]), 5), ", v_11 = ", valuation(poldisc(KT5[i][2]), 11), ", disc/2^a3^b11^c = ", poldisc(KT5[i][2]) / (2^valuation(poldisc(KT5[i][2]),2) * 3^valuation(poldisc(KT5[i][2]),3) * 11^valuation(poldisc(KT5[i][2]),11))));
}
\\ 6. G_j mod 5 for j = 0..4
for(jb = 0, 4, my(G = Mod(1,5)*subst(F74, J, jb), fa = factor(G)); print("6. G_", jb, " mod 5: degrees ", apply(poldegree, fa[,1]~), " mult ", fa[,2]~, "; squarefree: ", vecmax(fa[,2]) == 1));
\\ 7. H6 := squarefree part of F(x,1728); H6 mod 5
{
my(fa = factor(subst(F74, J, 1728)), H6 = fa[1,1]);
print("7. H6 mod 5: ", factor(Mod(1,5)*H6), "; disc v_5 = ", valuation(poldisc(H6), 5));
}
