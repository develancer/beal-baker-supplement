\\ twistlib.gp -- the 5-adic method for one twist E of x^2 + y^3 = z^11.
\\ Regions of j (the argument of Lemma 6.1): I.a  j in j1 + 25 Z_5 (j1 = jbar + 5k, jbar not 0, 3 mod 5, G_jbar mod 5
\\ squarefree), and II  j = 1728 - 25 eps r^2 (eps in {1, 2}, r in Z_5), discs r = r1 mod 5 (r1 in {1, 2, 5}).
read("scripts/disc5lib.gp");
read("scripts/gen11lib.gp");
read("output/fields11_data.gp");
A11c = [0,-1,1,-10,-20];
\\ Q_5-factors of G_j0 (monic integral) as integer polynomials (truncations of factorpadic at precision Nf)
qfactors(j0, Nf = 40) = { my(fa = factorpadic(fibre(j0), 5, Nf)); if(vecmax(fa[,2]) > 1, error("qfactors: repeated factor")); apply(g -> Pol(apply(c -> truncate(c), Vec(g)), x), Vec(fa[,1])); }
\\ residue-field data at a place: [E over k_v, #A~(k_v), T~]
zinit(nf, v) = { my(modpr = nfmodprinit(nf, v), one = nfmodpr(nf, 1, modpr), E5 = ellinit(A11c, one), N = ellcard(E5)); if(N % 25 == 0 && 0, error()); [E5, N, [5*one, 5*one], modpr]; }
cprime(Z, pt) = { my(Q = ellmul(Z[1], pt, Z[2] / 5)); for(c = 0, 4, if(ellmul(Z[1], Z[3], c) == Q, return(c))); error("cprime: not in <T~>"); }
\\ fibre points at place k over j0 with: [xi, eta, mu5-class, factor index, residue point, c']
fibpoints2(D, k, j0, facs, Zk, Nprec = 50) = {
  my(nf = D[1], v = D[2][k], LI = D[4][k], G = fibre(j0), rts = urroots(nf, v, G, Nprec, Nprec + 40), out = List(), modpr = Zk[4]);
  foreach(rts, xi,
    my(bx0 = subst(bx, x, xi), vb = nfeltval(nf, bx0, v));
    if(vb > 5, error("fibpoints2: b(xi) has large valuation ", vb));
    my(eta = yfib(xi, j0));
    if(nfeltval(nf, xi, v) < 0 || nfeltval(nf, eta, v) < 0, error("fibpoints2: non-integral point"));
    if(nfeltval(nf, eta^2 + eta - gA(xi), v) < Nprec - 2*vb - 2, error("fibpoints2: not on A to precision"));
    my(f = fTf(xi, eta), vf = nfeltval(nf, f, v));
    if(vf + LI[2] + 1 > Nprec - 2*vb - 2, error("fibpoints2: precision too low for the class"));
    my(cl = fifclass(nf, LI, f));
    my(vals = apply(g -> my(w = subst(g, x, xi)); if(w == 0, oo, nfeltval(nf, w, v)), facs));
    my(idx = [i | i <- [1..#facs], vals[i] >= 30]);
    if(#idx != 1 || vecmax([vals[i] | i <- [1..#facs], i != idx[1]]) >= 20, error("fibpoints2: factor label ambiguous ", vals));
    my(pt = [nfmodpr(nf, xi, modpr), nfmodpr(nf, eta, modpr)]);
    listput(out, [xi, eta, cl, idx[1], pt, cprime(Zk, pt)]));
  Vec(out);
}
\\ one disc: admissible tuples and the two tests.  Fs = gsel5full output, Sm = localised Sel^psihat matrix,
\\ Zs = residue data, muv = Z/5 scalars (0 = unknown -> row dropped unless the Img row vanishes)
disctest2(D, Sm, Fs, Zs, muv, j0, label, verbose = 1) = {
  my(nk = #D[2], facs = qfactors(j0), fdeg = apply(poldegree, facs), rk = matrank(Sm));
  my(pts = vector(nk, k, fibpoints2(D, k, j0, facs, Zs[k])));
  my(cand = vector(nk, k, [P | P <- pts[k], fdeg[P[4]] == D[2][k].f]));
  my(Img = Fs[1], rows = [1..#Img[,1]], keep = List());
  \\ Z/5 rows: keep row k if muv[k] != 0, or if the row of Img vanishes (then the requirement is c' = 0)
  for(k = 1, nk, if(muv[k] != 0 || Img[k,] == 0 * Img[k,], listput(keep, k)));
  for(r = nk + 1, #rows, listput(keep, r));
  keep = Vec(keep);
  my(ImgK = matrix(#keep, #Img, a, b, Img[keep[a], b]), rkF = matrank(ImgK));
  my(ntup = 0, hitsMU = List(), hitsF = List());
  forvec(ix = vector(nk, k, [1, max(1, #cand[k])]),
    if(vecmin(apply(z -> #z, cand)) == 0, break);
    my(fs = vector(nk, k, cand[k][ix[k]][4]));
    if(#Set(fs) < nk, next);
    ntup++;
    my(cmu = concat(vector(nk, k, cand[k][ix[k]][3])));
    if(matrank(concat(Sm, Mod(cmu~, 5))) == rk,
      listput(hitsMU, ix);
      my(z = vector(nk, k, (if(muv[k] != 0, muv[k], 1) * cand[k][ix[k]][6]) % 5));
      my(full = concat(z, cmu), fk = vector(#keep, a, full[keep[a]]));
      if(matrank(concat(ImgK, Mod(fk~, 5))) == rkF, listput(hitsF, [ix, vector(nk, k, cand[k][ix[k]][5])]))));
  if(verbose, print(label, " (j0 = ", j0, "): Q_5-factor degrees ", vecsort(fdeg), "; K_v-points per place ", apply(z -> #z, pts), ", candidates ", apply(z -> #z, cand), "; admissible tuples ", ntup, "; in the image of Sel^psihat: ", #hitsMU, "; of Sel^5: ", #hitsF));
  [ntup, Vec(hitsMU), Vec(hitsF), cand];
}
\\ the list of discs for a twist: jbars (region I.a residues) and region II flag
disclist(jbars, regII) = {
  my(L = List());
  foreach(jbars, jb, for(k = 0, 4, listput(L, [jb + 5*k, Str("I.a disc j = ", jb + 5*k, " + 25Z_5")])));
  if(regII, for(eps = 1, 2, foreach([1, 2, 5], r1, listput(L, [1728 - 25*eps*r1^2, Str("II disc eps = ", eps, ", r = ", r1, " + 5Z_5 (j = 1728 - 25 eps r^2)")]))));
  Vec(L);
}
\\ set-up of all Selmer data for a twist
twistsetup(Kpol) = {
  my(D = sel5setup(subst(Kpol, x, y)), bnf = D[1]);
  print("  bnfinit (GRH) ", D[6], " s; Cl(K) = ", bnf.cyc, "; places above 5 (e, f): ", apply(v -> [v.e, v.f], D[2]), "; above 11: ", apply(v -> [v.e, v.f], D[3]));
  my(S = sel5(D), ks = [1..#D[2]], Sm = selmat5(S, ks));
  print("  Sel^psihat = K(S,5): dimension ", #S[1], "; localisation at 5 of rank ", matrank(Sm), " in dimension ", vecsum(apply(v -> v.f, D[2])), " (+ ", #D[2], " valuation rows)");
  my(Fs = gsel5full(D, S));
  my(Zs = vector(#D[2], k, zinit(bnf, D[2][k])));
  my(cT = vector(#D[2], k, cprime(Zs[k], Zs[k][3])));
  my(zT = Fs[4], muv = vector(#D[2], k, if(cT[k] % 5, lift(Mod(zT[k], 5) / cT[k]), 0)));
  print("  #A~(k_v) = ", apply(Z -> Z[2], Zs), "; c'(T) = ", cT, "; Z/5 classes of T = ", zT, "; scalars mu_v = ", muv);
  [D, S, Sm, Fs, Zs, muv];
}
\\ classes of a K-point (xi, eta) at the places above 5: [mu5 vector, c' vector, residue points]
kpointdata(TS, xi, eta) = {
  my(D = TS[1], Zs = TS[5], nf = D[1], nk = #D[2]);
  my(cmu = concat(vector(nk, k, fifclass(nf, D[4][k], fTf(xi, eta)))));
  my(pts = vector(nk, k, [nfmodpr(nf, xi, Zs[k][4]), nfmodpr(nf, eta, Zs[k][4])]));
  [cmu, vector(nk, k, cprime(Zs[k], pts[k])), pts];
}
\\ the K-points over a rational j (roots of G_j in K)
kpoints(TS, j0) = { my(nf = TS[1][1], G = fibre(j0), r = nfroots(nf, G / content(G))); apply(xi -> [xi, yfib(xi, j0)], r); }
\\ the known-point lemma (the paper 3.5): Sigma meet Theta = <delta(T)> and g not in Sigma + Theta, for the
\\ K-point (xi, eta) with parameter sigma: sigma = j (dsig = 1) or sigma = r with j = 1728 - 25 eps r^2
\\ (dsig = dj/dr at the point, a 5-adic number given as a rational approximation).
knownlemma(TS, xi, eta, dsig) = {
  my(D = TS[1], Fs = TS[4], nf = D[1], P5 = D[2], nk = #P5, Img = Fs[1], zT = Fs[4]);
  my(rkS = matrank(Img), nrow = #Img[,1]);
  my(cT = vector(nk, k, fifclass(nf, D[4][k], 1/11)));
  my(sz = vector(nk, k, 1 + P5[k].f), off = vector(nk, k, nk + sum(i = 1, k - 1, sz[i])));
  my(Th = matrix(nrow, nk));
  for(k = 1, nk, Th[k, k] = zT[k]; for(i = 1, sz[k], Th[off[k] + i, k] = cT[k][i]));
  Th = Mod(Th, 5);
  my(dTh = vector(nk, k, Th[,k] != 0 * Th[,k]));
  my(rkTh = matrank(Th), rkSum = matrank(concat(Img, Th)));
  print("   known-point lemma: dim Sigma = ", rkS, ", dim Theta = ", rkTh, " (local classes of T non-zero at each place: ", dTh, "), dim(Sigma + Theta) = ", rkSum, " -> dim(Sigma meet Theta) = ", rkS + rkTh - rkSum);
  my(jxy = (ax + bx * 'Y) / (x - 16)^11);
  my(djdx = subst(subst(deriv(jxy, x), 'Y, eta), x, xi), djdy = subst(subst(deriv(jxy, 'Y), 'Y, eta), x, xi));
  my(dydx = (3*xi^2 - 2*xi - 10) / (2*eta + 1));
  my(gam = 1 / ((2*eta + 1) * (djdx + djdy * dydx)), lam = gam * dsig);
  my(vl = vector(nk, k, nfeltval(nf, lam, P5[k])));
  print("   v(d log / d sigma) at the places above 5: ", vl);
  if(#Set(vl) != 1 || vl[1] < 0 || vl[1] > 1, print("   (valuations not uniform or out of range: lemma not applicable as implemented)"); return(0));
  my(tt = 5^(1 - vl[1]) * lam, g = vector(nrow, r, 0));
  for(k = 1, nk,
    my(w = sum(i = 0, 40, polcoeff(Wser, i, 'z) * tt^i), cl = fifclass(nf, D[4][k], w));
    for(i = 1, sz[k], g[off[k] + i] = cl[i]));
  my(ok1 = (rkS + rkTh - rkSum == 1) && vecmin(dTh) == 1, ok2 = matrank(concat(concat(Img, Th), Mod(g~, 5))) > rkSum);
  print("   tangent class g = ", g, "; g outside Sigma + Theta: ", ok2, "; lemma applies: ", ok1 && ok2);
  ok1 && ok2;
}
\\ variant of the known-point lemma with the product Sel^psihat' (+) Sel^psihat (which contains Sel^5) in place of
\\ Sel^5: no use of the joint condition at 11.  Needs: the localisation of the product at 5 is injective,
\\ Sigma_prod meet Theta = <delta(T)>, g outside Sigma_prod + Theta.
knownlemma_prod(TS, xi, eta, dsig) = {
  my(D = TS[1], Sm = TS[3], Fs = TS[4], nf = D[1], P5 = D[2], nk = #P5, zT = Fs[4], clv = Fs[7], idx = Fs[9]);
  my(nz = #idx, nmu = matsize(Sm)[1], nb = matsize(Sm)[2]);
  \\ Sel^psihat' basis: the characters b = e_i (i = 1..nz) on the 5-parts of Cl_m; values at Frob_v
  my(Z = matrix(nk, nz, k, i, clv[k][idx[i]] % 5));
  my(Img = Mod(matconcat([Z, matrix(nk, nb); matrix(nmu, nz), lift(Sm)]), 5), rkS = matrank(Img));
  my(nrow = nk + nmu, cT = vector(nk, k, fifclass(nf, D[4][k], 1/11)));
  my(sz = vector(nk, k, 1 + P5[k].f), off = vector(nk, k, nk + sum(i = 1, k - 1, sz[i])));
  my(Th = matrix(nrow, nk));
  for(k = 1, nk, Th[k, k] = zT[k]; for(i = 1, sz[k], Th[off[k] + i, k] = cT[k][i]));
  Th = Mod(Th, 5);
  my(rkTh = matrank(Th), rkSum = matrank(concat(Img, Th)));
  my(jxy = (ax + bx * 'Y) / (x - 16)^11);
  my(djdx = subst(subst(deriv(jxy, x), 'Y, eta), x, xi), djdy = subst(subst(deriv(jxy, 'Y), 'Y, eta), x, xi));
  my(gam = 1 / ((2*eta + 1) * (djdx + djdy * (3*xi^2 - 2*xi - 10) / (2*eta + 1))), lam = gam * dsig);
  my(vl = vector(nk, k, nfeltval(nf, lam, P5[k])));
  if(#Set(vl) != 1 || vl[1] < 0 || vl[1] > 1, print("   (valuations not uniform: not applicable)"); return(0));
  my(tt = 5^(1 - vl[1]) * lam, g = vector(nrow, r, 0));
  for(k = 1, nk, my(w = sum(i = 0, 40, polcoeff(Wser, i, 'z) * tt^i), cl = fifclass(nf, D[4][k], w)); for(i = 1, sz[k], g[off[k] + i] = cl[i]));
  my(inj = (rkS == nz + nb), meet = rkS + rkTh - rkSum, gout = matrank(concat(concat(Img, Th), Mod(g~, 5))) > rkSum);
  print("   product version: dim of the product = ", nz + nb, ", its localisation at 5 has rank ", rkS, " (injective: ", inj, "); dim(Sigma meet Theta) = ", meet, "; g outside Sigma + Theta: ", gout, "; lemma applies: ", inj && meet == 1 && gout);
  inj && meet == 1 && gout;
}
\\ the known-point lemma with Sel^psihat alone (mu_5 rows only).  Valid when Sel^psi(A/K) = 0, which follows from
\\ dim Sel^psihat = 6 + #S (Cassels' formula, the paper 7.2): then B(K) = psi(A(K)), psihat(B(K)) = 5A(K), and
\\ A(K)/5A(K) injects into Sel^psihat.
knownlemma_mu(TS, xi, eta, dsig) = {
  my(D = TS[1], Sm = TS[3], nf = D[1], P5 = D[2], nk = #P5, nmu = matsize(Sm)[1]);
  my(Img = Sm, rkS = matrank(Img));
  my(cT = vector(nk, k, fifclass(nf, D[4][k], 1/11)));
  my(sz = vector(nk, k, 1 + P5[k].f), off = vector(nk, k, sum(i = 1, k - 1, sz[i])));
  my(Th = matrix(nmu, nk));
  for(k = 1, nk, for(i = 1, sz[k], Th[off[k] + i, k] = cT[k][i]));
  Th = Mod(Th, 5);
  my(dTh = vector(nk, k, Th[,k] != 0 * Th[,k]), rkTh = matrank(Th), rkSum = matrank(concat(Img, Th)));
  my(jxy = (ax + bx * 'Y) / (x - 16)^11);
  my(djdx = subst(subst(deriv(jxy, x), 'Y, eta), x, xi), djdy = subst(subst(deriv(jxy, 'Y), 'Y, eta), x, xi));
  my(gam = 1 / ((2*eta + 1) * (djdx + djdy * (3*xi^2 - 2*xi - 10) / (2*eta + 1))), lam = gam * dsig);
  my(vl = vector(nk, k, nfeltval(nf, lam, P5[k])));
  if(#Set(vl) != 1 || vl[1] < 0 || vl[1] > 1, print("   (valuations not uniform: not applicable)"); return(0));
  my(tt = 5^(1 - vl[1]) * lam, g = vector(nmu, r, 0));
  for(k = 1, nk, my(w = sum(i = 0, 40, polcoeff(Wser, i, 'z) * tt^i), cl = fifclass(nf, D[4][k], w)); for(i = 1, sz[k], g[off[k] + i] = cl[i]));
  my(inj = (rkS == matsize(Sm)[2]), meet = rkS + rkTh - rkSum, gout = matrank(concat(concat(Img, Th), Mod(g~, 5))) > rkSum);
  my(ok = inj && vecmin(dTh) == 1 && meet == 1 && gout);
  print("   mu_5-only version: dim Sel^psihat = ", matsize(Sm)[2], ", localisation rank ", rkS, "; delta_v(T) != 0 at each place: ", dTh, "; dim(Sigma meet Theta) = ", meet, "; v(dlog/dsigma) = ", vl, "; g outside Sigma + Theta: ", gout, "; lemma applies: ", ok);
  ok;
}
