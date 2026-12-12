\\ basics11.gp -- X_0(11) = 11a1, its 5-isogenies, the j-map, the fibre polynomial, and the fields K_E.
default(nbthreads, 1);
A = ellinit([0,-1,1,-10,-20]);
print("11a1: conductor ", ellglobalred(A)[1], ", Tamagawa at 11: ", ellglobalred(A)[3], ", torsion ", elltors(A));
print("a_5 = ", ellap(A, 5), ", a_11 = ", ellap(A, 11), ", group of the reduction mod 5: ", ellgroup(A, 5));
iso = ellisomat(A);
print("isogeny matrix: ", iso[2]);
for(k = 1, #iso[1], my(c = iso[1][k]); print("  curve ", k, ": ", c));
T = [5, 5];
print("order of T = (5,5): ", ellorder(A, T), "; multiples kT, k = 1..5: ", vector(5, k, ellmul(A, T, k)));
Q1 = ellisogeny(A, T); B = ellinit(Q1[1]);
print("B = A/<T>: ", Q1[1], ", conductor ", ellglobalred(B)[1], ", Tamagawa ", ellglobalred(B)[3], ", torsion ", elltors(B)[1]);
Cc = [0,-1,1,0,0]; B2 = ellinit(Cc); print("11a3 = ", Cc, ": torsion ", elltors(B2), ", Tamagawa ", ellglobalred(B2)[3]);
d5 = elldivpol(A, 5); print("5-division polynomial: ", factor(d5));
\\ the mu_5 subgroup: roots of 5x^2 + 5x - 29 (x-coordinates of a subgroup of order 5 over Q(zeta_5)?)
{
my(nf = nfinit(polcyclo(5, t)), r = nfroots(nf, 5*x^2 + 5*x - 29));
print("roots of 5x^2+5x-29 in Q(zeta_5): ", #r);
}
\\ the j-map of FNS: j = (a(x) + b(x) y)/(x - 16)^11
ax = 743*x^11 + 21559874*x^10 + 19162005343*x^9 + 2536749758583*x^8 + 82165362766027*x^7 + 576036867160006*x^6 - 1895608370650736*x^5 - 14545268641576841*x^4 + 420015065507429*x^3 + 74593328129816300*x^2 + 108160113602504237*x - 39176677684144739;
bx = (x^5 + 4518*x^4 + 1304157*x^3 + 65058492*x^2 + 271927184*x - 707351591) * (x^5 + 192189*x^4 + 3626752*x^3 - 3406817*x^2 - 37789861*x - 37315543);
\\ q-expansion check (modular parametrization of 11a1, which is X_0(11); PARI's elltaniyama has y = -q^-3 + ...,
\\ so the FNS j-map corresponds to the point -P: j_FNS(x, y) = j(x, -1 - y) in PARI's parametrization)
{
my(N = 300, ty = elltaniyama(A, N), xq = subst(ty[1], x, 'q), yq = subst(ty[2], x, 'q));
print("x(q) = ", xq + O('q^1), ", y(q) = ", yq + O('q^0));
my(jt = ellj('q + O('q^(N-40))));
my(j1 = (subst(ax, x, xq) + subst(bx, x, xq) * yq) / (xq - 16)^11);
my(j2 = (subst(ax, x, xq) + subst(bx, x, xq) * (-1 - yq)) / (xq - 16)^11);
print("with y(q): j - j(q) = O(q^", valuation(j1 - jt, 'q), ");  with -1 - y(q): j - j(q) = ", if(j2 - jt == 0, "0", Str("O(q^", valuation(j2 - jt, 'q), ")")), " to the precision of the series (", serprec(j2 - jt, 'q), ")");
}
\\ Why a finite check proves the identity: a(x) + b(x)y and j(q)(x-16)^11 both lie in L(23 O) + (functions with
\\ poles only at O)... see the paper; here we record the precision reached.
print("a(16) + b(16)*60 = ", subst(ax, x, 16) + subst(bx, x, 16) * 60, ";  a(16) + b(16)*(-61) = ", subst(ax, x, 16) + subst(bx, x, 16) * (-61));
g3 = x^3 - x^2 - 10*x - 20;
Dx = (x - 16)^11;
\\ N(jD - a - b y) over y (y^2 + y = g3, conjugate y' = -1 - y): u^2 + u b - b^2 g3 with u = jD - a
Nxj = (jj*Dx - ax)^2 + (jj*Dx - ax)*bx - bx^2*g3;
Fxj = -Nxj / Dx;
print("F(x, j) = -N/(x-16)^11 is a polynomial: ", type(Fxj) == "t_POL", "; degree ", poldegree(Fxj, x), " in x, ", poldegree(Fxj, jj), " in j; leading coefficient in x: ", pollead(Fxj, x));
fns74 = (x^4 - 52820*x^3 + 1333262*x^2 + 4971236*x + 9789217)^3 + (1486*x^11 + 43119747*x^10 + 38323813979*x^9 + 5072626276355*x^8 + 164063633585170*x^7 + 1134855511654843*x^6 - 4074814667347831*x^5 - 29669709666741936*x^4 + 6839041777752481*x^3 + 159480622275659333*x^2 + 199736619430410535*x - 104748564078368391)*jj - (x - 16)^11*jj^2;
print("F equals FNS (7.4): ", Fxj == fns74);
fibpol(j0) = subst(Fxj, jj, j0);
G0 = fibpol(0); G1728 = fibpol(1728);
print("fibre over j = 0: ", factor(G0));
print("fibre over j = 1728: ", factor(G1728));
Ls = [["54a1",[1,-1,0,12,8]],["96a1",[0,1,0,-2,0]],["864a1",[0,0,0,-3,6]],["864b1",[0,0,0,-24,48]],["864c1",[0,0,0,24,-16]]];
fns = [x^12 - 6*x^10 + 6*x^9 - 6*x^8 - 126*x^7 + 104*x^6 + 468*x^5 + 258*x^4 - 456*x^3 - 1062*x^2 - 774*x - 380,  x^12 - 4*x^11 - 264*x^7 + 66*x^6 - 132*x^5 - 2112*x^4 - 1320*x^3 - 660*x^2 - 6240*x - 8007,  x^12 - 6*x^11 + 110*x^9 - 132*x^8 - 528*x^7 + 1100*x^6 + 330*x^5 - 2508*x^4 + 2134*x^3 - 594*x^2 + 456*x - 371,  x^12 - 6*x^11 + 22*x^9 + 99*x^8 - 396*x^7 + 440*x^6 - 132*x^5 - 6501*x^4 + 33506*x^3 - 23760*x^2 - 92418*x + 193081,  x^12 - 44*x^9 - 264*x^8 - 264*x^7 - 2266*x^6 - 4488*x^5 - 264*x^4 - 17644*x^3 - 7128*x^2 + 144*x - 15191];
{
for(i = 1, #Ls, my(L = Ls[i], E = ellinit(L[2]), jE = E.j, G = fibpol(jE));
  G = G / content(G); my(fa = factor(G));
  print(L[1], ": conductor ", ellglobalred(E)[1], ", j = ", jE, " = ", factor(jE), "; a_5 = ", ellap(E, 5), "; fibre: factor degrees ", apply(poldegree, fa[,1]~), " mult ", fa[,2]~);
  print("   v_5(j) = ", valuation(jE, 5), ", v_5(j - 1728) = ", valuation(jE - 1728, 5));
  if(#fa[,1] == 1 && fa[1,2] == 1,
    my(Gm = poltomonic(G), nf = nfinit([Gm, 10^6]));
    print("   disc = ", factor(nf.disc), ", signature ", nf.sign, ", maximal order certified: ", nfcertify(nf));
    print("   5 = ", apply(P -> [P.e, P.f], idealprimedec(nf, 5)), ";  11 = ", apply(P -> [P.e, P.f], idealprimedec(nf, 11)), "; 2 = ", apply(P -> [P.e, P.f], idealprimedec(nf, 2)), "; 3 = ", apply(P -> [P.e, P.f], idealprimedec(nf, 3)));
    print("   isomorphic to the field of FNS Table 5: ", #nfisisom(Gm, fns[i]) > 0);
    my(pr = polredbest(Gm)); print("   polredbest: ", pr);
    write("output/fields11_data.gp", "G", L[1], " = ", G, ";");
    write("output/fields11_data.gp", "K", L[1], " = ", pr, ";")));
}
write("output/jmap11_data.gp", "ax = ", ax, ";");
write("output/jmap11_data.gp", "bx = ", bx, ";");
write("output/jmap11_data.gp", "Fxj = ", Fxj, ";");
