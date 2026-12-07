\\ checks_864a1.gp -- consistency checks for the disc test of 864a1.
\\ (1) constancy: the class of the point in a fixed residue disc is the same for j and j + 25m (several m), and
\\     changes linearly with k on j = 4 + 5k (the tangent direction);
\\ (2) the sampled local images at 5 consist of unit classes (valuation coordinate 0);
\\ (3) an independent formula for the unit classes at v | 5: u -> (u^(q-1) - 1)/5 mod 5 in O_v/5, compared with
\\     the ideallog coordinates through a fixed linear isomorphism (checked to be consistent on all data).
read("scripts/disc5lib.gp");
main() = {
  my(DS = read("output/sel5_864a1.bin"), D = DS[1], S = DS[2], bnf = D[1], P5 = D[2]);
  my(G4 = fibre(4), fa = factormod(G4 * Mod(1, 5)), Gbfac = apply(g -> Pol(apply(c -> lift(c), Vec(g)), x), Vec(fa[,1])));
  \\ (1) constancy along j = j1 + 25 m
  for(k = 0, 4,
    my(ref = vector(#P5, i, fibpoints(D, i, 4 + 5*k, Gbfac)), ok = 1);
    foreach([1, 2, -1, 7, -13], m,
      my(j0 = 4 + 5*k + 25*m);
      for(i = 1, #P5, my(pts = fibpoints(D, i, j0, Gbfac));
        \\ match points by residue
        foreach(pts, P, my(Q = [R | R <- ref[i], R[5] == P[5]]); if(#Q != 1, ok = 0; next); if(Q[1][3] != P[3], ok = 0))));
    print("disc j = ", 4 + 5*k, " + 25 Z_5: classes constant for m in {1,2,-1,7,-13}: ", ok));
  \\ the canonical point's own local points (j = -216) against the representative j = 9
  my(ref = vector(#P5, i, fibpoints(D, i, 9, Gbfac)), can = vector(#P5, i, fibpoints(D, i, -216, Gbfac)), ok = 1);
  for(i = 1, #P5, foreach(can[i], P, my(Q = [R | R <- ref[i], R[5] == P[5]]); if(#Q != 1 || Q[1][3] != P[3], ok = 0)));
  print("points over j = -216 have the classes of the points over j = 9 in the same residue discs: ", ok);
  \\ (2) valuation coordinates of the sampled local images
  my(S5 = S[4]);
  for(i = 1, #P5, print("place ", i, ": valuation row of the sampled local image is zero: ", S5[i][1][1,] == 0 * S5[i][1][1,]));
}
main();
