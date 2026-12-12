\\ export.gp -- separately written global data for Proposition 6.4: the K-points over the ten known j, d log/dj, the j-expansion of the
\\ formal logarithm along the fibre, and S-units (S = places above 11), written as a Python data file.
default(nbthreads, 1);
sv = varhigher("sv");      \\ series variable (sigma = j - j0)
nv = varlower("nv");       \\ number field generator theta
gx = x^3 - x^2 - 10*x - 20;
a = 743*x^11 + 21559874*x^10 + 19162005343*x^9 + 2536749758583*x^8 + 82165362766027*x^7 + 576036867160006*x^6 - 1895608370650736*x^5 - 14545268641576841*x^4 + 420015065507429*x^3 + 74593328129816300*x^2 + 108160113602504237*x - 39176677684144739;
b = (x^5 + 4518*x^4 + 1304157*x^3 + 65058492*x^2 + 271927184*x - 707351591)*(x^5 + 192189*x^4 + 3626752*x^3 - 3406817*x^2 - 37789861*x - 37315543);
F = (x^4 - 52820*x^3 + 1333262*x^2 + 4971236*x + 9789217)^3 + (1486*x^11 + 43119747*x^10 + 38323813979*x^9 + 5072626276355*x^8 + 164063633585170*x^7 + 1134855511654843*x^6 - 4074814667347831*x^5 - 29669709666741936*x^4 + 6839041777752481*x^3 + 159480622275659333*x^2 + 199736619430410535*x - 104748564078368391)*J - (x - 16)^11*J^2;
Fx = deriv(F, x); FJ = deriv(F, J);
\\ the fields: FNS Table 5; for 864a1 (FNS polynomial has 5 | index) a generator of the same field with 5 not dividing the discriminant
f864a1 = x^12 - 6*x^11 + 110*x^9 - 132*x^8 - 528*x^7 + 1100*x^6 + 330*x^5 - 2508*x^4 + 2134*x^3 - 594*x^2 + 456*x - 371;
p864a1 = x^12 - 162*x^11 + 80520*x^10 - 1404018*x^9 - 4026132*x^8 + 192636972*x^7 - 1441670428*x^6 - 6974261514*x^5 + 130417471140*x^4 - 925769649618*x^3 - 4988502096930*x^2 + 34838654746068*x - 91334072920979;
{KE = [["54a1", x^12 - 6*x^10 + 6*x^9 - 6*x^8 - 126*x^7 + 104*x^6 + 468*x^5 + 258*x^4 - 456*x^3 - 1062*x^2 - 774*x - 380],
      ["96a1", x^12 - 4*x^11 - 264*x^7 + 66*x^6 - 132*x^5 - 2112*x^4 - 1320*x^3 - 660*x^2 - 6240*x - 8007],
      ["864a1", p864a1],
      ["864b1", x^12 - 6*x^11 + 22*x^9 + 99*x^8 - 396*x^7 + 440*x^6 - 132*x^5 - 6501*x^4 + 33506*x^3 - 23760*x^2 - 92418*x + 193081],
      ["864c1", x^12 - 44*x^9 - 264*x^8 - 264*x^7 - 2266*x^6 - 4488*x^5 - 264*x^4 - 17644*x^3 - 7128*x^2 + 144*x - 15191]];}
JL = [[9261/8, -132651/2, -1167051/512], [21952/9, 7301384/3, 97336/81, 140608/3], [-216], [-13824], [1536]];
DEG = 12;   \\ number of terms of the j-expansion
out = "kdata.py";
cf(z, P) = my(l = Vecrev(lift(z))); l = concat(l, vector(poldegree(P) - #l, i, 0)); Str("[", strjoin(apply(c -> Str("'", c, "'"), l), ","), "]");
{
write1(out, "D = {}\n");
print("864a1: working polynomial generates the FNS field: ", #nfisisom(f864a1, p864a1) > 0, ", v5(disc) = ", valuation(poldisc(p864a1), 5));
for(i = 1, 5, my(lab = KE[i][1], P = KE[i][2], Pn = subst(P, x, nv), nf = nfinit(Pn), pts = List());
  print("\n== ", lab, ": v5(poldisc) = ", valuation(poldisc(P), 5));
  foreach(JL[i], j0,
    my(G = subst(F, J, j0), em = nfisincl(G, P));
    if(#em != 1, error("not exactly one root"));
    my(xi = Mod(subst(em[1], x, nv), Pn));
    my(bxi = subst(b, x, xi), eta = (j0*(xi - 16)^11 - subst(a, x, xi))/bxi);
    my(oncurve = (eta^2 + eta - subst(gx, x, xi) == 0), jchk = ((subst(a, x, xi) + bxi*eta)/(xi - 16)^11 == j0));
    my(fx = subst(subst(Fx, J, j0), x, xi), fj = subst(subst(FJ, J, j0), x, xi), dxdj = -fj/fx, lamj = dxdj/(2*eta + 1));
    \\ cross-check with d j/dx along A (chain rule through y)
    my(jxy = (a + b*'Y)/(x - 16)^11, djdx = subst(subst(deriv(jxy, x), 'Y, eta), x, xi) + subst(subst(deriv(jxy, 'Y), 'Y, eta), x, xi)*(3*xi^2 - 2*xi - 10)/(2*eta + 1));
    my(chk2 = (lamj == 1/((2*eta + 1)*djdx)));
    \\ j-expansion: X(sv) root of F(X, j0 + sv) with X(0) = xi; log L(sv) = int X'/(2Y+1)
    my(Fs = subst(F, J, j0 + sv), Fxs = subst(Fx, J, j0 + sv), X = xi + O(sv^(DEG + 1)));
    for(it = 1, 6, X = X - subst(Fs, x, X)/subst(Fxs, x, X));
    my(res = subst(Fs, x, X));
    my(Jv = j0 + sv, Yv = (Jv*(X - 16)^11 - subst(a, x, X))/subst(b, x, X), dL = deriv(X, sv)/(2*Yv + 1));
    my(C = vector(DEG, k, polcoeff(dL, k - 1, sv)/k));
    my(curvechk = valuation(Yv^2 + Yv - subst(gx, x, X), sv));
    print("  j0 = ", j0, ": on A ", oncurve, ", j(P0) = j0 ", jchk, ", dlog/dj agrees with chain rule ", chk2, ", series residual valuation ", valuation(res, sv), ", Y on A to order ", curvechk, ", C_1 = lambda_j ", C[1] == lamj);
    listput(pts, Str("{'j0':'", j0, "','xi':", cf(xi, P), ",'eta':", cf(eta, P), ",'lamj':", cf(lamj, P), ",'C':[", strjoin(apply(c -> cf(c, P), C), ","), "]}")));
  \\ S-units
  my(bnf = bnfinit(Pn, 1), S = idealprimedec(bnf, 11), U = bnfunits(bnf, S)[1], ok = 1, us = List());
  print("  Cl(K) (GRH) = ", bnf.cyc, "; #S = ", #S, "; generators returned: ", #U, " (expected #S + 6 + torsion = ", #S + 7, ")");
  for(k = 1, #U - 1, my(M = U[k], el = M[,1], ex = M[,2], fac = List());
    \\ check the S-unit property: valuations of the factored element vanish at every prime outside S
    my(pr = Set());
    for(m = 1, #el, my(fa = idealfactor(bnf, el[m])); for(r = 1, #fa[,1], pr = setunion(pr, [fa[r,1]])));
    foreach(pr, q, if(q.p != 11, my(vq = sum(m = 1, #el, ex[m]*nfeltval(bnf, el[m], q))); if(vq != 0, ok = 0)));
    for(m = 1, #el, listput(fac, Str("(", cf(nfbasistoalg(bnf, el[m]), P), ",", ex[m], ")")));
    listput(us, Str("[", strjoin(Vec(fac), ","), "]")));
  my(tor = U[#U]); print("  last generator (torsion): ", if(type(tor) == "t_MAT", tor, tor));
  print("  all ", #U - 1, " non-torsion generators are S-units (valuation 0 at every prime not above 11): ", ok);
  write1(out, Str("D['", lab, "'] = {'fK':", cf(Mod(x, P), P), ",'P':", Str("[", strjoin(apply(c -> Str("'", c, "'"), Vecrev(P)), ","), "]"), ",'pts':[", strjoin(Vec(pts), ","), "],'sunits':[", strjoin(Vec(us), ","), "]}\n"));
);
}
