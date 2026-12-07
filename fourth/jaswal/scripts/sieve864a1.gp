\\ sieve864a1.gp -- cross-check: the Selmer sieve at auxiliary primes applied to the tuple of 864a1 in the disc
\\ j = 14 + 25Z_5 (excluded in the main argument by the joint condition at 11), with the canonical point's
\\ Selmer element as a control.
read("scripts/twistrun.gp");
read("scripts/sievelib5.gp");
main() = {
  my(TS = twistsetup(K864a1), D = TS[1], S = TS[2], Sm = TS[3], Fs = TS[4], Zs = TS[5], muv = TS[6], nf = D[1]);
  my(r = disctest2(D, Sm, Fs, Zs, muv, 14, "disc j = 14 + 25Z_5"), cand = r[4], nk = #D[2]);
  my(E = ellinit([0,0,0,-3,6]));
  my(hit = r[2][1], c = concat(vector(nk, k, cand[k][hit[k]][3])), a = lift(matsolve(Sm, Mod(c~, 5))));
  my(kp = kpoints(TS, -216)[1], dd = kpointdata(TS, kp[1], kp[2]), a0 = lift(matsolve(Sm, Mod(dd[1]~, 5))));
  print("sigma (j = 14 mod 25 tuple): ", a, "; control (canonical point): ", a0);
  forprime(l = 7, 400, if(l == 11, next);
    my(W = [w | w <- idealprimedec(nf, l), (idealnorm(nf, w) - 1) % 5 == 0]);
    if(#W == 0, next);
    my(al = sieveprime(nf, S[1], a, l, E), al0 = sieveprime(nf, S[1], a0, l, E), jr = lift(Mod(-216, l)));
    if(type(al) != "t_VEC", next);
    print("l = ", l, " (degrees of places with 5 | N(w)-1: ", apply(w -> w.f, W), "): allowed for sigma: ", #al, if(#al <= 6, Str(" ", al), ""), "; control j = -216 mod l = ", jr, " allowed: ", setsearch(Set(al0), jr) > 0));
}
main();
