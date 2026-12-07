\\ discs5_864a1.gp -- the disc test at 5 for E = 864a1: j0 in 4 + 5 Z_5, discs 4 + 5k + 25 Z_5, k = 0..4.
read("scripts/disc5lib.gp");
{
my(DS = read("output/sel5_864a1.bin"), D = DS[1], S = DS[2], ks = [1..#D[2]], Sm = selmat5(S, ks));
print("dim Sel = ", #S[1], "; rank of its image at the places above 5: ", matrank(Sm));
my(G4 = fibre(4), fa = factormod(G4 * Mod(1, 5)), Gbfac = Vec(fa[,1]));
if(vecmax(fa[,2]) > 1, error("G_4 mod 5 not squarefree"));
print("G_4 mod 5: factor degrees ", apply(poldegree, Gbfac));
\\ reductions: lift the F_5 factors to polynomials over k_v via substitution (their coefficients are in F_5)
Gbfac = apply(g -> Pol(apply(c -> lift(c), Vec(g)), x), Gbfac);
my(res = List());
for(k = 0, 4,
  my(j0 = 4 + 5*k, t0 = getabstime());
  \\ Gbfac as integer polynomials; fibpoints evaluates them at FFELT reductions
  my(r = disctest(D, Sm, j0, Gbfac, Str("disc j = ", j0, " + 25 Z_5")));
  print("   (", (getabstime() - t0) \ 1000, " s)");
  listput(res, [j0, r[1], #r[2], r[2]]));
print("\nsummary [j1, tuples, tuples in the Selmer image]:");
foreach(res, r, print("  ", r[1..3]));
foreach(res, r, if(r[3], print("hits at j1 = ", r[1], ": ", r[4])));
writebin("output/discs5_864a1.bin", Vec(res));
}
