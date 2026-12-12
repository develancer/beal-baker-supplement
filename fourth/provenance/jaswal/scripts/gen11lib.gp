\\ gen11lib.gp -- the full 5-Selmer group Sel^5(A/K) (general number of places above 11); same method as
\\ joint11lib.gp, with the modulus m = product of all places above 11 and the local
\\ generators at v | 11 chosen = 1 modulo all other places above 11.
if(type(tamelog) != "t_CLOSURE", read("scripts/joint11lib.gp"));
gsetup11(bnf) = {
  my(S11 = idealprimedec(bnf, 11), m = idealfactorback(bnf, S11), bnr = bnrinit(bnf, m, 1), cyc = bnr.cyc);
  my(gens = bnr.gen, n11 = #S11);
  foreach(gens, g, foreach(S11, v, if(idealval(bnf, g, v), error("generator not coprime to m"))));
  foreach(S11, v, if(v.f != 1, error("residue degree > 1 above 11 not implemented")));
  \\ psi o N on generators (only components with 5 | cyc_i carry order-5 characters)
  my(bT = vector(#gens, i, if(cyc[i] % 5 == 0, psi11(idealnorm(bnf, gens[i])), 0)));
  my(bad = vector(#gens, i, if(cyc[i] % 5, psi11(idealnorm(bnf, gens[i])), 0)));
  if(bad != 0 * bad, error("psi o N non-trivial on a generator of order prime to 5"));
  my(loc = vector(n11, k, my(v = S11[k], M = matrix(n11, 2), vals = vector(n11));
    for(i = 1, n11, M[i, 1] = S11[i]; M[i, 2] = 1; vals[i] = 1);
    vals[k] = 2;
    my(u = nfbasistoalg(bnf, idealchinese(bnf, M, vals)));
    if(res11(bnf, v, u) != 2, error("unit generator"));
    my(M2 = M, vals2 = vector(n11, i, 1)); M2[k, 2] = 2; vals2[k] = lr_unif11(bnf, v);
    my(pi = nfbasistoalg(bnf, idealchinese(bnf, M2, vals2)));
    if(nfeltval(bnf, pi, v) != 1, error("uniformiser"));
    for(i = 1, n11, if(i != k && nfeltval(bnf, pi - 1, S11[i]) < 1, error("uniformiser not 1 mod other places")));
    my(au = bnrisprincipal(bnr, u, 0), api = bnrisprincipal(bnr, idealdiv(bnf, pi, v), 0));
    [[u, -au], [pi, -api]]));
  [S11, bnr, bT, loc, cyc];
}
\\ Sel^5 as in sel5full, general.  Returns [Img, Loc, Ker, zT, bT, lam, clv, bnr, cyc5idx, nrowsZ5]
gsel5full(D, S, verbose = 1) = {
  my(bnf = D[1], P5 = D[2], ks = [1..#P5], Sm = selmat5(S, ks));
  my(J = gsetup11(bnf), S11 = J[1], bnr = J[2], bT = J[3], loc = J[4], cyc = J[5]);
  my(idx = [i | i <- [1..#cyc], cyc[i] % 5 == 0], nz = #idx);
  my(eqT = List());
  for(k = 1, #S11, foreach(loc[k], W, listput(eqT, [k, chv(bT, W[2]), tamelog(bnf, S11[k], 1/11, W[1])])));
  my(lam = 0); foreach(eqT, e, if(e[3] % 5, lam = lift(Mod(e[2], 5) / e[3]); break));
  my(okT = 1); foreach(eqT, e, if((e[2] - lam * e[3]) % 5, okT = 0));
  if(verbose, print("  T at the places above 11 [place, beta_T(Art_v(w)), log(1/11, w)_v]: ", Vec(eqT), "; lambda = ", lam, ", consistent: ", okT));
  if(!okT || lam == 0, error("gsel5full: the equations for T are inconsistent"));
  my(gens = S[1], nb = #gens, rows = List());
  for(k = 1, #S11, foreach(loc[k], W, listput(rows, concat(vector(nz, i, W[2][idx[i]] % 5), vector(nb, s, -lam * tamelog(bnf, S11[k], gens[s], W[1]))))));
  my(Mj = Mod(matconcat(Vec(rows)~), 5), Ker = matker(Mj));
  my(clv = vector(#P5, k, bnrisprincipal(bnr, P5[k], 0)));
  my(Z5rows = matrix(#P5, nz + nb, k, c, if(c <= nz, clv[k][idx[c]] % 5, 0)));
  my(nmu = matsize(Sm)[1], MUrows = concat(matrix(nmu, nz), lift(Sm)));
  my(Loc = Mod(matconcat([Z5rows; MUrows]), 5), Img = Loc * Ker);
  my(zT = vector(#P5, k, chv(bT, clv[k])));
  if(verbose, print("  Sel^psihat' = Hom(Cl_K(m), Z/5): Cl_K(m) = ", cyc, " (dimension ", nz, "); joint conditions of rank ", matrank(Mj), "; dim Sel^5 = ", matsize(Ker)[2], "; image at 5 of rank ", matrank(Img), " in ", #P5, " + ", nmu, " rows; its projection to the psihat rows has rank ", matrank(Mod(MUrows, 5) * Ker)));
  [Img, Loc, Ker, zT, bT, lam, clv, bnr, idx, #P5];
}
