\\ padic_cross.gp -- cross-check of the Q_5-factorisation of G_j at the disc representatives (PARI factorpadic,
\\ a different algorithm from the separately written Frobenius-orbit computation), with ramification of each factor read
\\ off from a global approximation (Krasner) via idealprimedec.
default(nbthreads, 1);
read("second-compute/data.gp");
{
my(reps = [1, 6, 11, 16, 21, 2, 7, 12, 17, 22, 4, 9, 14, 19, 24, 1703, 1628, 1103, 1678, 1528, 478, 426, -4672, -11072]);
foreach(reps, j1,
  my(G = subst(F74, J, j1), fa = factorpadic(G, 5, 60), info = List());
  for(i = 1, #fa[,1],
    my(g = fa[i,1], d = poldegree(g), gz = Pol(apply(c -> truncate(c), Vec(g)), x));
    \\ global approximation: gz itself (monic integer polynomial congruent to g mod 5^60); irreducible over Q_5
    \\ by Krasner for the precision used; its 5-adic splitting type
    my(nf = nfinit([gz, [5]]), P = idealprimedec(nf, 5));
    listput(info, [d, fa[i,2], apply(p -> [p.e, p.f], P)]));
  print("j1 = ", j1, ": Q_5-factors [degree, multiplicity, (e,f) of the factor's field] ", Vec(info)));
}
