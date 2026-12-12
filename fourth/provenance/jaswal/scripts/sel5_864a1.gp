\\ sel5_864a1.gp -- the psihat-Selmer group of X_0(11) over K = K_864a1 (GRH), its image at 5, positive controls.
read("scripts/sel5lib.gp");
read("output/fields11_data.gp");
read("output/fT_data.gp");
read("output/jmap11_data.gp");
{
my(t0 = getabstime(), D = sel5setup(subst(K864a1, x, y)), bnf = D[1]);
print("K_864a1: bnfinit (GRH) ", D[6], " s; class group ", bnf.cyc, "; unit rank ", #bnf.fu, "; torsion ", bnf.tu[1], "; signature ", bnf.sign);
for(k = 1, #D[2], my(v = D[2][k]); print("  place above 5 no. ", k, ": e = ", v.e, ", f = ", v.f));
for(k = 1, #D[3], my(v = D[3][k]); print("  place above 11 no. ", k, ": e = ", v.e, ", f = ", v.f));
my(S = sel5(D), ks = [1..#D[2]], Sm = selmat5(S, ks), rk = matrank(Sm), dS = #S[1]);
my(inS(vec) = matrank(concat(Sm, Mod(vec~, 5))) == rk);
print("  Sel = K(S,5): dimension ", dS, "; image at the places above 5: rank ", rk, " in a space of dimension ", vecsum(apply(v -> 1 + v.f, D[2])), " (valuation coordinates included; the unit part has dimension ", vecsum(apply(v -> v.f, D[2])), ")");
\\ the valuation coordinates of Selmer elements at v | 5 are 0 by construction
my(vT = concat(vector(#ks, k, fifclass(bnf, D[4][k], 1/11))));
print("  delta(T) = 1/11: class at 5 = ", vT, "; in the image of Sel: ", inS(vT));
\\ the canonical point: the K-point of A over j(864a1) = -216
my(rts = nfroots(bnf, subst(G864a1, x, x)));
print("  roots of the fibre polynomial over j = -216 in K: ", #rts);
foreach(rts, xi,
  my(yv = (-216*(xi-16)^11 - subst(ax, x, xi)) / subst(bx, x, xi));
  if(yv^2 + yv != gA(xi), error("canonical point not on A"));
  my(f = fTf(xi, yv), fa = idealfactor(bnf, f), bad = 0);
  for(i = 1, #fa[,1], if(fa[i,2] % 5 && fa[i,1].p != 11, bad = 1));
  my(vc = concat(vector(#ks, k, fifclass(bnf, D[4][k], f))));
  print("  canonical point: f_T in K(S,5): ", !bad, "; class at 5 = ", vc, "; in the image of Sel: ", inS(vc));
  writebin("output/canon_864a1.bin", [xi, yv]));
print("  kernel of the localisation at 5 (exponent vectors over the generators): ", lift(matker(Sm)));
print("  total time ", (getabstime() - t0) \ 1000, " s");
writebin("output/sel5_864a1.bin", [D, S]);
}
