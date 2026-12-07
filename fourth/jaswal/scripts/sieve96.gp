\\ sieve96.gp -- Selmer sieve for the surviving tuple of 96a1 in the disc j = 11 + 25Z_5 without a known point.
read("scripts/twistrun.gp");
read("scripts/sievelib5.gp");
main() = {
  my(TS = twistsetup(K96a1), D = TS[1], S = TS[2], Sm = TS[3], Fs = TS[4], Zs = TS[5], muv = TS[6], nf = D[1]);
  my(r = disctest2(D, Sm, Fs, Zs, muv, 11, "disc j = 11 + 25Z_5"), cand = r[4], nk = #D[2]);
  my(E = ellinit([0,1,0,-2,0]));
  \\ controls: the Selmer elements of the known points must pass the sieve at every prime (their j is rational)
  my(known = [[21952/9, "P(21952/9)"], [140608/3, "P(140608/3)"]]);
  my(ctrl = List());
  foreach(known, K0, my(kp = kpoints(TS, K0[1])[1], dd = kpointdata(TS, kp[1], kp[2]), a = lift(matsolve(Sm, Mod(dd[1]~, 5))));
    listput(ctrl, [K0[2], a, K0[1]]));
  my(sig = List());
  foreach(r[3], h, my(ix = h[1], c = concat(vector(nk, k, cand[k][ix[k]][3])), a = lift(matsolve(Sm, Mod(c~, 5))));
    listput(sig, [Str("tuple ", ix), a]));
  print("Selmer elements (exponent vectors over the generators of K(S,5)): tuples ", Vec(sig), "; controls ", Vec(ctrl));
  forprime(l = 7, 400, if(l == 11, next);
    my(W = [w | w <- idealprimedec(nf, l), (idealnorm(nf, w) - 1) % 5 == 0]);
    if(#W == 0, next);
    my(line = Str("l = ", l, " (places with 5 | N(w)-1: degrees ", apply(w -> w.f, W), ", all places ", apply(w -> w.f, idealprimedec(nf, l)), "):"));
    foreach(sig, s, my(al = sieveprime(nf, S[1], s[2], l, E)); line = Str(line, " ", s[1], " -> ", if(type(al) == "t_VEC", #al, "skip"), " allowed", if(type(al) == "t_VEC" && #al <= 6, Str(" ", al), "")));
    foreach(ctrl, s, my(al = sieveprime(nf, S[1], s[2], l, E));
      my(jr = lift(Mod(numerator(s[3]), l) / Mod(denominator(s[3]), l)));
      line = Str(line, "; ", s[1], ": j mod l = ", jr, " allowed: ", if(type(al) == "t_VEC", setsearch(Set(al), jr) > 0, "skip")));
    print(line));
}
main();
