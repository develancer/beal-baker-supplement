\\ checks_regII.gp -- numerical check of the constancy lemma in region II (j = 1728 - 25 eps r^2, discs r = r1 mod 5)
\\ for K_96a1: for each place above 5, the multiset of (residue point, class) over the fibre is the same for several
\\ r in each disc; points are matched branch by branch by 5-adic closeness (v(x - x') >= 2); in the disc r = 0 mod 5
\ the two branches through a ramification point are themselves close, and then all close points must share the class.
read("scripts/twistrun.gp");
main() = {
  my(TS = twistsetup(K96a1), D = TS[1], Zs = TS[5], nf = D[1], nk = #D[2], ok);
  foreach([[1, [1, 6, -4, 11, 26]], [1, [2, 7, -3, 12, 27]], [1, [5, 10, -5, 15, 30]], [2, [1, 6, -4]]], R,
    my(eps = R[1], rs = R[2]); ok = 1;
    my(ref = List());
    for(k = 1, nk, my(j0 = 1728 - 25*eps*rs[1]^2, facs = qfactors(j0)); listput(ref, fibpoints2(D, k, j0, facs, Zs[k])));
    for(i = 2, #rs,
      my(j0 = 1728 - 25*eps*rs[i]^2, facs = qfactors(j0));
      for(k = 1, nk, my(pts = fibpoints2(D, k, j0, facs, Zs[k]), v = D[2][k]);
        if(#pts != #ref[k], ok = 0; print("  count mismatch"));
        foreach(pts, P, my(Q = [R0 | R0 <- ref[k], nfeltval(nf, R0[1] - P[1], v) >= 2]);
          \\ in the disc r = 0 mod 5 both branches through a ramification point are 5-adically close: require that
          \\ every close reference point has the class of P
          if(#Q == 0 || #[R0 | R0 <- Q, R0[3] != P[3]] > 0, ok = 0; print("  eps = ", eps, " r = ", rs[i], " place ", k, ": ", #Q, " close points, classes ", apply(R0 -> R0[3], Q), " vs ", P[3])))));
    print("eps = ", eps, ", r in ", rs, ": branch-by-branch classes constant: ", ok));
}
main();
