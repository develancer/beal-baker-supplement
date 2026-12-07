\\ twistrun.gp -- driver: Selmer data, all discs, and the known points of a twist.
\\ known = list of rational j-invariants of known K-points (canonical point, isogenous curves).
read("scripts/twistlib.gp");
\\ region and parameter of a rational j: [region, disc label, dsig] with dsig = dj/dsigma (sigma = j or r)
jregion(j0, eps0 = 0) = {
  if(valuation(j0, 5) < 0, return(["cusp", "", 0]));
  my(jb = lift(Mod(j0, 5)));
  if(jb != 3, return(["I.a", Str("I.a disc j = ", lift(Mod(j0, 25)), " + 25Z_5"), 1]));
  my(w = (1728 - j0) / 25, ve = valuation(w, 5));
  if(valuation(1728 - j0, 5) % 2, return(["bad", "", 0]));
  \\ 1728 - j0 = 25 eps r^2
  my(eps = if(issquare(Mod(w / 5^ve, 5)), 1, 2), rr = polrootspadic(25*eps*x^2 - (1728 - j0), 5, 40));
  my(r = rr[1], rt = truncate(r), r1 = lift(Mod(rt, 5)));
  my(lab = if(r1 == 0, Str("II disc eps = ", eps, ", r = 5 + 5Z_5 (j = 1728 - 25 eps r^2)"), Str("II disc eps = ", eps, ", r = ", min(r1, 5 - r1), " + 5Z_5 (j = 1728 - 25 eps r^2)")));
  ["II", lab, -50 * eps * rt];
}
runtwist(label, Kpol, jbars, regII, known, binfile) = {
  print("== ", label, " =="); my(TS = twistsetup(Kpol), D = TS[1], Sm = TS[3], Fs = TS[4], Zs = TS[5], muv = TS[6]);
  my(kinfo = List());
  foreach(known, j0,
    my(kp = kpoints(TS, j0), reg = jregion(j0));
    foreach(kp, P, my(dd = kpointdata(TS, P[1], P[2]));
      print("  known K-point over j = ", j0, " (", reg[2], "): mu5 class in the image of Sel^psihat: ", matrank(concat(Sm, Mod(dd[1]~, 5))) == matrank(Sm), "; c' = ", dd[2]);
      listput(kinfo, [j0, P, reg, dd])));
  my(res = List());
  foreach(disclist(jbars, regII), dsc, my(t0 = getabstime(), r = disctest2(D, Sm, Fs, Zs, muv, dsc[1], dsc[2]));
    listput(res, [dsc[2], r[1], #r[2], #r[3], r[3], r[4]]));
  print("\nsummary [disc, admissible tuples, in Sel^psihat image, in Sel^5 image]:");
  foreach(res, r, print("  ", r[1..4]));
  \\ surviving tuples: match with known points (same disc, same residue points and same mu5 classes)
  my(allok = 1);
  foreach(res, r, if(r[4] == 0, next);
    foreach(r[5], h,
      my(ix = h[1], cand = r[6], nk = #ix, cl = concat(vector(nk, k, cand[k][ix[k]][3])), rp = vector(nk, k, cand[k][ix[k]][5]));
      my(match = [K | K <- Vec(kinfo), K[3][2] == r[1] && K[4][1] == cl && K[4][3] == rp]);
      print("  surviving tuple in ", r[1], ": matches known point(s) over j = ", apply(K -> K[1], match));
      if(#match != 1, allok = 0; print("     NOT a single known point: open"); next);
      my(K = match[1]);
      print("  known-point lemma for j = ", K[1], ":");
      if(!knownlemma(TS, K[2][1], K[2][2], K[3][3]), allok = 0; print("     lemma does not apply: open"))));
  print("\n", label, ": all discs closed except the known points, each the only point of its disc: ", allok);
  writebin(binfile, [Vec(res), Vec(kinfo), allok]);
  allok;
}
