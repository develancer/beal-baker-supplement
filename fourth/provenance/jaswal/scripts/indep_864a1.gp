\\ indep_864a1.gp -- an independent re-implementation of the disc test for 864a1 (mu_5 part), using p-adic
\\ arithmetic in Q_5 and in Q_5^5 = Q_5[w]/(T5) (unramified), instead of the global field with ideallog:
\\  - the places above 5 are the Galois orbits of the roots of the defining polynomial of K in Q_5 and Q_5^5
\\    (found by padicappr from the roots mod 5);
\\  - unit classes are computed as (u^(q-1) - 1)/5 mod 5 in O_v/5 (a different coordinate system; rank tests are
\\    coordinate-free);
\\  - fibre points are found by padicappr, and grouped into Q_5-factors by the Frobenius orbits of their reductions.
\\ Only the S-unit generators (bnfunits, GRH) are shared with the main computation.
default(nbthreads, 1);
read("output/fields11_data.gp");
read("output/jmap11_data.gp");
fTf(X, Y) = X*Y - 4*X^2 + 30*X - 4*Y - 55;
Npr = 60;
T5 = lift(ffinit(5, 5, 'w));
Kpol = K864a1;           \\ in x
\\ roots of a polynomial h (in x, rational coefficients) in Q_5 (as t_PADIC) and in Q_5^5 (as Mod(poly in w with padic coeffs, T5)), not in Q_5
roots5(h) = {
  my(r1 = polrootspadic(h, 5, Npr));
  my(rb = polrootsmod(h, [T5, 5]), r5 = List());
  foreach(rb, a, my(al = lift(lift(a)));
    if(poldegree(al, 'w) >= 1,
      my(aa = Mod(al * (1 + O(5^Npr)), T5), s = padicappr(h, aa));
      if(#s != 1, error("roots5: not a simple root mod 5"));
      listput(r5, s[1])));
  [r1, Vec(r5)];
}
\\ Frobenius on a residue: w -> w^5
resid(z) = Mod(Pol(apply(c -> Mod(truncate(c), 5), Vec(lift(z))), 'w), Mod(T5, 5));
frobres(r) = r^5;
orbits(rts) = {
  my(n = #rts, used = vector(n), out = List());
  for(i = 1, n, if(used[i], next);
    my(o = List([i]), r = resid(rts[i]), s = frobres(r));
    used[i] = 1;
    while(s != r, for(k = 1, n, if(!used[k] && resid(rts[k]) == s, used[k] = 1; listput(o, k))); s = frobres(s));
    listput(out, Vec(o)));
  Vec(out);
}
\\ valuation of a p-adic polmod / padic
pval(z) = if(type(z) == "t_POLMOD", my(c = Vec(lift(z))); vecmin(apply(t -> if(t == 0, oo, valuation(t, 5)), c)), if(z == 0, oo, valuation(z, 5)));
\\ unit class: [v mod 5, coordinates of (u^(q-1) - 1)/5 mod 5]
uclass(z, f) = {
  my(vv = pval(z), u = z / 5^vv, q = 5^f, a = (u^(q - 1) - 1) / 5);
  if(f == 1, return([vv % 5, lift(Mod(truncate(a), 5))]));
  my(c = Vec(lift(a))); c = concat(vector(5 - #c, i, 0), c);  \\ pad to 5 coordinates (leading coeff first)
  concat([vv % 5], apply(t -> lift(Mod(truncate(t), 5)), c));
}
\\ evaluate a global element (polmod in y) or famat at the embedding y -> r
evalemb(g, r) = {
  if(type(g) == "t_MAT", return(prod(i = 1, #g[,1], evalemb(g[i,1], r)^g[i,2])));
  if(type(g) == "t_COL", g = nfbasistoalg(NFK, g));
  if(type(g) == "t_POLMOD", g = lift(g));
  if(type(g) == "t_POL", subst(g, variable(g), r), g + 0 * r);
}
main() = {
  my(DS = read("output/sel5_864a1.bin"), S = DS[2], gens = S[1]);
  NFK = DS[1][1];
  if(subst(NFK.pol, variable(NFK.pol), x) != Kpol, error("defining polynomial"));
  my(KR = roots5(Kpol), r1 = KR[1], orb = orbits(KR[2]));
  print("roots of the defining polynomial of K: ", #r1, " in Q_5, ", #KR[2], " in Q_5^5 \\ Q_5 in orbits of sizes ", apply(o -> #o, orb));
  \\ embeddings: places 1, 2 (Q_5), places 3, 4 (one root per orbit)
  my(emb = [[r1[1], 1], [r1[2], 1], [KR[2][orb[1][1]], 5], [KR[2][orb[2][1]], 5]]);
  \\ Selmer generators: local class vectors
  my(cols = vector(#gens, s, concat(vector(4, k, uclass(evalemb(gens[s], emb[k][1]), emb[k][2])))));
  my(Sm = Mod(matconcat(apply(c -> c~, cols)), 5), rk = matrank(Sm));
  print("rank of the localisation of the 8 generators at the places above 5: ", rk);
  my(vT = concat(vector(4, k, uclass(1/11 + O(5^Npr) + 0*emb[k][1], emb[k][2]))));
  print("delta(T) = 1/11 in the span: ", matrank(concat(Sm, Mod(vT~, 5))) == rk);
  \\ disc test
  my(res = List());
  foreach([4, 9, 14, 19, 24, -216], j0,
    my(G = subst(Fxj, jj, j0), GR = roots5(G), g1 = GR[1], g5 = GR[2], og = orbits(g5));
    my(pcl(xi, f) = my(eta = (j0 * (xi - 16)^11 - subst(ax, x, xi)) / subst(bx, x, xi)); uclass(fTf(xi, eta), f));
    my(c1 = apply(xi -> pcl(xi, 1), g1));
    my(c5 = vector(#og, i, apply(k -> pcl(g5[k], 5), og[i])));
    my(nt = 0, hits = 0);
    for(a = 1, 2, for(b = 1, 2, if(a == b, next);
      for(o3 = 1, 2, my(o4 = 3 - o3);
        for(i3 = 1, #c5[o3], for(i4 = 1, #c5[o4],
          nt++;
          my(vec = concat([c1[a], c1[b], c5[o3][i3], c5[o4][i4]]));
          if(matrank(concat(Sm, Mod(vec~, 5))) == rk, hits++))))));
    print("j0 = ", j0, ": Q_5-roots ", #g1, ", Q_5^5-roots outside Q_5 ", #g5, " (orbits ", apply(o -> #o, og), "); tuples ", nt, ", in the span of the Selmer group: ", hits);
    listput(res, [j0, nt, hits]));
  res;
}
main();
