\\ global.gp -- separately written global data for the five fields K_E (own code):
\\   * a defining polynomial fpol of K_E (from FNS Table 5; polredabs if 5 or a sieve prime divides its discriminant)
\\   * generators of O_{K,S}^x modulo torsion (S = primes above 11) from bnfinit(.,1).fu and bnfsunit (the main program
\\     used bnfunits), with an exact check that they are S-units and an unconditional check (fifth-power residue
\\     characters at auxiliary primes) that no non-trivial product of them is a fifth power in K
\\   * the K-points of A over the known rational j (nfroots of the fibre polynomial)
\\ Output: second-compute/global_<E>.txt, read by the Python scripts.
default(nbthreads, 1);
read("second-compute/data.gp");
jrel(xx, yy, j0) = subst(aF, x, xx) + subst(bF, x, xx) * yy - j0 * (xx - 16)^11;
KNOWN = [[9261/8, -132651/2, -1167051/512], [21952/9, 7301384/3, 97336/81, 140608/3], [-216], [-13824], [1536]];
SIEVEL = [31, 71, 191, 311];
{
for(i = 1, 5,
  my(lab = KT5[i][1], f0 = KT5[i][2], fpol = f0);
  if(poldisc(fpol) % 5 == 0 || sum(k = 1, #SIEVEL, poldisc(fpol) % SIEVEL[k] == 0), fpol = subst(F74, J, ellinit(WE[i][2]).j); fpol = fpol / content(fpol); if(!#nfisisom(f0, fpol), error("iso")));
  if(poldisc(fpol) % 5 == 0, error("5 divides disc"));
  my(badl = [l | l <- SIEVEL, poldisc(fpol) % l == 0]);
  my(bnf = bnfinit(subst(fpol, x, y), 1), nf = bnf.nf);
  my(S = idealprimedec(nf, 11), su = bnfsunit(bnf, S));
  my(fu = bnf.fu, sg = su[1]);
  my(gens = concat(apply(g -> nfbasistoalg(nf, g), Vec(fu)), apply(g -> nfbasistoalg(nf, g), Vec(sg))));
  my(r = #gens);
  \\ exact S-unit check: every prime in the factorisation of (g) lies above 11
  my(okS = 1);
  foreach(gens, g, my(fa = idealfactor(nf, g)); for(k = 1, #fa[,1], if(fa[k,1].p != 11, okS = 0)));
  \\ saturation at 5: fifth-power residue characters at primes q with N(q) = 1 mod 5
  my(M = matrix(0, r), rk = 0, used = List(), q = 7);
  while(rk < r && q < 20000,
    q = nextprime(q + 1);
    if(q == 11 || nfdisc(nf.pol) % q == 0, next);
    foreach(idealprimedec(nf, q), P,
      my(Nq = idealnorm(nf, P));
      if((Nq - 1) % 5, next);
      my(modpr = nfmodprinit(nf, P), row = vector(r));
      my(z0 = 0);
      \\ fixed generator of mu_5(k_P): h^((Nq-1)/5) for the first h giving a non-trivial value
      for(t = 2, 1000, my(w = nfmodpr(nf, t + y, modpr)^((Nq - 1)/5)); if(w != w^0, z0 = w; break));
      if(z0 == 0, next);
      for(s = 1, r, my(w = nfmodpr(nf, gens[s], modpr)^((Nq - 1)/5), e = -1);
        for(k = 0, 4, if(z0^k == w, e = k; break));
        if(e < 0, error("not a 5th root of unity"));
        row[s] = e);
      my(M2 = if(#M[,1] == 0 && matsize(M)[1] == 0, Mat(row), matconcat([M; row])));
      if(matrank(Mod(M2, 5)) > rk, M = M2; rk++; listput(used, [q, P.f]))));
  my(p5 = apply(P -> [P.e, P.f], idealprimedec(nf, 5)));
  print(lab, ": fpol = ", fpol, "\n   sieve primes dividing disc(fpol): ", badl, "; h (GRH, bnfinit) = ", bnf.no, "; #S = ", #S, "; r = #gens = ", r, " (expected 6 + #S = ", 6 + #S, ")",
        "; S-unit check: ", okS, "; rank of 5th-power characters: ", rk, " using primes (q, f) ", Vec(used), "; 5 = ", p5);
  my(fn = Str("second-compute/global_", lab, ".txt"));
    my(F = fileopen(fn, "w"));
  filewrite(F, Str("label ", lab));
  filewrite(F, Str("fpol ", Vecrev(fpol)));
  filewrite(F, Str("p5 ", p5));
  for(s = 1, r, my(g = lift(gens[s]), c = Vecrev(subst(g, y, x), 12)); filewrite(F, Str("gen ", c)));
  \\ known points
  foreach(KNOWN[i], j0,
    my(G = subst(F74, J, j0)); G = G / content(G);
    my(rts = nfroots(nf, G));
    filewrite(F, Str("known ", j0, " ", #rts));
    foreach(rts, xr,
      my(X = Mod(lift(xr), nf.pol), Y = (j0 * (X - 16)^11 - subst(aF, x, X)) / subst(bF, x, X));
      if(Y^2 + Y - subst(g3, x, X) != 0, error("known point not on A"));
      if(jrel(X, Y, j0) != 0, error("relation"));
      filewrite(F, Str("kx ", Vecrev(subst(lift(X), y, x), 12)));
      filewrite(F, Str("ky ", Vecrev(subst(lift(Y), y, x), 12)));
      \\ global f_T(P) and its ideal factorisation (support)
      my(fv = fT(X, Y), fa = idealfactor(nf, fv));
      filewrite(F, Str("kf ", Vecrev(subst(lift(fv), y, x), 12)));
      print("   known point over j = ", j0, ": x in K, f_T(P) has support at primes above ", Set(vector(#fa[,1], k, fa[k,1].p)), " with exponents ", fa[,2]~)));
  fileclose(F));
}
