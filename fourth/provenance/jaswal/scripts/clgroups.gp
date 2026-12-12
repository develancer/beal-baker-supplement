\\ clgroups.gp -- class groups (GRH) of the five fields K_E, E in {54a1, 96a1, 864a1, 864b1, 864c1}, and the
\\ decomposition of 5 and 11; j-invariants of the curves isogenous to E (they give further K-points of X_0(11)
\\ with rational j); a_5 and #A~(k_v) for the residue degrees occurring.
default(nbthreads, 1);
read("output/fields11_data.gp");
L = [["54a1", K54a1, [1,-1,0,12,8]], ["96a1", K96a1, [0,1,0,-2,0]], ["864a1", K864a1, [0,0,0,-3,6]], ["864b1", K864b1, [0,0,0,-24,48]], ["864c1", K864c1, [0,0,0,24,-16]]];
A = ellinit([0,-1,1,-10,-20]);
{
foreach(L, C,
  my(t0 = getabstime(), bnf = bnfinit(subst(C[2], x, y), 1), E = ellinit(C[3]));
  my(iso = ellisomat(E));
  my(js = apply(c -> ellinit(c[1]).j, iso[1]));
  print(C[1], ": Cl(K) = ", bnf.cyc, ", signature ", bnf.sign, ", 5 = ", apply(v -> [v.e, v.f], idealprimedec(bnf, 5)), ", 11 = ", apply(v -> [v.e, v.f], idealprimedec(bnf, 11)), " (", (getabstime() - t0), " ms)");
  print("   a_5(E) = ", ellap(E, 5), "; j-invariants in the isogeny class of E: ", js, "; mod 5: ", apply(j -> if(denominator(j) % 5, Mod(j, 5), "inf"), js));
  foreach(Set(apply(v -> v.f, idealprimedec(bnf, 5))), f, my(n = ellcard(ellinit([0,-1,1,-10,-20], ffgen([5, f], 'a)))); print("   #A~(F_5^", f, ") = ", n, " = ", factor(n))));
}
