\\ disc5lib.gp -- Selmer-group Chabauty at 5 for X_0(11) over K = K_E with the psihat-descent (kernel mu_5).
\\
\\ Setting: a solution attached to E gives P in A(K) with j(P) = j0 in Q, and 5 does not
\\ divide c; the Frey curve has good reduction at 5 with a_5 = +-a_5(E), so j0 mod 5 lies in a set J5(E) of
\\ residues (for 864a1: {4}).  For j1 in J5(E) with G_{j1} mod 5 squarefree and j1 not 0, 1728 mod 5, the
\\ K_v-points over any j0 in j1 + 5 Z_5 lie in the residue discs of the k_v-points of the reduction over j1, one in
\\ each, and delta_v is constant on j0 in j1' + 25 Z_5 (constancy lemma: j - j(P) is a uniformiser of the residue
\\ disc, so v(j(P') - j(P)) >= 2 gives P' - P in the formal group at level 2, which lies in psihat(B(K_v))).
\\ So the discs are j1' + 25 Z_5, j1' = j1 + 5k, k = 0..4.
\\ Tuples: P induces an isomorphism K (x) Q_5 = prod_v K_v -> Q_5-algebra of the fibre, so P_v is a root of an
\\ irreducible Q_5-factor g of G_{j0} with Q_5[x]/g = K_v, distinct places using distinct factors.  The Q_5-factor
\\ of a root is read off from its reduction (the factors of G_{j1} mod 5, squarefree).
if(type(fTf) != "t_CLOSURE", read("scripts/sel5lib.gp"));
if(type(urroots) != "t_CLOSURE", read("scripts/urroots.gp"));
read("output/jmap11_data.gp");
fibre(j0) = subst(Fxj, jj, j0);
yfib(xx, j0) = (j0 * (xx - 16)^11 - subst(ax, x, xx)) / subst(bx, x, xx);

\\ the points of A(K_v) over j0 (v = D[2][k], unramified) with their classes; returns a list of
\\ [xi, eta, class vector, index of the mod-5 factor of G_{j1} containing the reduction, reduction of P]
fibpoints(D, k, j0, Gbfac, Nprec = 40) = {
  my(nf = D[1], v = D[2][k], LI = D[4][k], G = fibre(j0), rts = urroots(nf, v, G, Nprec, Nprec + 40), out = List(), modpr = nfmodprinit(nf, v));
  foreach(rts, xi,
    my(bx0 = subst(bx, x, xi), vb = nfeltval(nf, bx0, v));
    if(vb > 5, error("fibpoints: b(xi) has large valuation ", vb));
    my(eta = yfib(xi, j0));
    my(vx = nfeltval(nf, xi, v), vy = nfeltval(nf, eta, v));
    if(vx < 0 || vy < 0, error("fibpoints: non-integral point"));
    \\ check the point is on A to the working precision
    if(nfeltval(nf, eta^2 + eta - gA(xi), v) < Nprec - 2*vb - 2, error("fibpoints: not on A to precision"));
    my(f = fTf(xi, eta), vf = nfeltval(nf, f, v));
    if(vf + LI[2] + 1 > Nprec - 2*vb - 2, error("fibpoints: precision too low for the class"));
    my(cl = fifclass(nf, LI, f));
    my(xt = nfmodpr(nf, xi, modpr), yt = nfmodpr(nf, eta, modpr), idx = 0);
    for(i = 1, #Gbfac, if(subst(Gbfac[i], x, xt) == 0, idx = i));
    if(idx == 0, error("fibpoints: reduction not a root of the factors"));
    listput(out, [xi, eta, cl, idx, [xt, yt]]));
  Vec(out);
}

\\ tuple test for one disc.  facdeg: degrees of the factors of G_{j1} mod 5; places: D[2].  A tuple assigns to
\\ each place v a point whose factor has degree f_v, distinct places distinct factors.
disctest(D, Sm, j0, Gbfac, label, verbose = 1) = {
  my(nk = #D[2], rk = matrank(Sm), pts = vector(nk, k, fibpoints(D, k, j0, Gbfac)));
  my(fdeg = apply(poldegree, Gbfac));
  \\ candidates per place: points whose factor has degree f_v
  my(cand = vector(nk, k, [P | P <- pts[k], fdeg[P[4]] == D[2][k].f]));
  if(verbose, print(label, " (j0 = ", j0, "): K_v-points per place ", apply(z -> #z, pts), ", candidates ", apply(z -> #z, cand)));
  my(ntup = 0, hits = List());
  forvec(ix = vector(nk, k, [1, #cand[k]]),
    my(fs = vector(nk, k, cand[k][ix[k]][4]));
    if(#Set(fs) < nk, next);
    ntup++;
    my(vec = concat(vector(nk, k, cand[k][ix[k]][3])));
    if(matrank(concat(Sm, Mod(vec~, 5))) == rk, listput(hits, [ix, vec])));
  if(verbose, print("   tuples ", ntup, ", in the Selmer image: ", #hits));
  [ntup, Vec(hits), cand];
}
