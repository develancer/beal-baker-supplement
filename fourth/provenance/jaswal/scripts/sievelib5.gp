\\ sievelib5.gp -- a Selmer sieve at auxiliary primes l (not 2, 3, 5, 11) for one element sigma of Sel^psihat(B/K)
\\ (given by its exponent vector a over the generators of K(S,5)).
\\ If P in A(K) has delta(P) = sigma and j(P) = j0 in Q, then for every place w | l with 5 | N(w) - 1 the class of the
\\ reduction P~_w in A~(k_w)/5 under f_T (P~ != T~, O~: f_T(P~) mod k_w^x5; T~: class of 1/11; O~: trivial) equals
\\ the class of sigma at w (good reduction, w not above 5 or 11: the local Kummer map factors through the reduction).
\\ P~_w lies in the fibre of j~ over jbar = j0 mod l.  jbar = oo means l | c, impossible when a_l(E) != +-(l+1) mod 11.
\\ When G_jbar mod l is squarefree, the fibre over j0 is etale over Z_l, so x(P~_w) has degree exactly f_w over F_l and
\\ distinct places use distinct irreducible factors of G_jbar mod l (as in the refinement after Proposition 4.9, at 5); otherwise only "some point of the
\\ fibre in A~(k_w)" is required.  Classes are compared in mu_5(k_w) after raising to the power (N(w) - 1)/5.
fe_one(nf, modpr) = nfmodpr(nf, 1, modpr);
\\ class of sigma at w as an element of mu_5(k_w)
sigclass(nf, gens, a, w, modpr) = {
  my(bid = idealstar(nf, w, 2), N = idealnorm(nf, w), g = nfmodpr(nf, bid.gen[1], modpr), e = 0);
  for(s = 1, #gens, if(a[s] % 5, e += a[s] * ideallog(nf, gens[s], bid)[1]));
  (g^(e % (N - 1)))^((N - 1) / 5);
}
\\ j-value of the rational torsion points (for x = 16 handling): 2T = (16, -61); 3T = (16, 60) is the cusp 0
\\ fibre points over jbar in A~(k_w): list of [x, y]
fibre_kw(nf, modpr, one, jb, l) = {
  my(G = Pol(apply(c -> (c % l) * one, Vec(substpol(Fxj, jj, jb))), x), out = List());
  if(G == 0, error("fibre_kw: G vanishes identically"));
  foreach(polrootsmod(G), xb,
    my(gx = xb^3 - xb^2 - 10*xb - 20, ys = polrootsmod('Y^2 + 'Y - gx));
    my(A0 = subst(ax, x, xb) * one, B0 = subst(bx, x, xb) * one, D0 = (xb - 16)^11);
    foreach(ys, yb, if(A0 + B0 * yb - jb * D0 == 0 && !(xb == 16 * one && yb == 60 * one), listput(out, [xb, yb]))));
  Vec(out);
}
ptclass_kw(P, N, one) = {
  my(xb = P[1], yb = P[2]);
  if(xb == 5 * one && yb == 5 * one, return((one / 11)^((N - 1) / 5)));     \\ T~ : class of T = 1/11
  my(f = xb * yb - 4 * xb^2 + 30 * xb - 4 * yb - 55);
  if(f == 0, error("ptclass_kw: f_T vanishes at a point other than T~"));
  f^((N - 1) / 5);
}
\\ degree of an element of k_w over F_l
fedeg(z, l, f) = { for(d = 1, f, if(f % d == 0 && z^(l^d) == z, return(d))); f; }
\\ the sieve at one prime l.  Returns the list of allowed jbar (including "oo" if allowed).
sieveprime(nf, gens, a, l, E, verbose = 0) = {
  my(W = [w | w <- idealprimedec(nf, l), (idealnorm(nf, w) - 1) % 5 == 0]);
  if(#W == 0, return(0));
  my(allw = idealprimedec(nf, l));
  if(vecmax(apply(w -> w.e, allw)) > 1, return(0));
  my(data = vector(#W, k, my(w = W[k], modpr = nfmodprinit(nf, w)); [w, modpr, fe_one(nf, modpr), idealnorm(nf, w), sigclass(nf, gens, a, w, modpr)]));
  my(allowed = List());
  \\ jbar = oo
  my(al = ellap(E, l)); if((al - (l + 1)) % 11 == 0 || (al + (l + 1)) % 11 == 0, listput(allowed, "oo"));
  for(jb = 0, l - 1,
    my(Gb = Pol(apply(c -> Mod(c, l), Vec(substpol(Fxj, jj, jb))), x), sqf = (poldegree(gcd(Gb, deriv(Gb))) == 0));
    my(facs = if(sqf, factormod(Gb)[,1], 0), ok = 1);
    \\ per place: the set of admissible factor indices (squarefree case) or a boolean
    my(opts = vector(#W));
    for(k = 1, #W,
      my(dk = data[k], w = dk[1], f = w.f, pts = fibre_kw(nf, dk[2], dk[3], jb, l), good = List());
      foreach(pts, P,
        if(sqf && fedeg(P[1], l, f) != f, next);
        if(ptclass_kw(P, dk[4], dk[3]) != dk[5], next);
        if(sqf, for(i = 1, #facs, if(subst(lift(facs[i]), x, P[1]) == 0, listput(good, i))), listput(good, 0)));
      opts[k] = Set(Vec(good));
      if(#opts[k] == 0, ok = 0; break));
    if(!ok, next);
    \\ bijection constraint (squarefree case): a system of distinct representatives
    if(sqf, ok = sdr(opts));
    if(ok, listput(allowed, jb)));
  if(verbose, print("  l = ", l, ": places with 5 | N(w)-1: ", #W, " (degrees ", apply(w -> w.f, W), "); allowed jbar: ", Vec(allowed)));
  Vec(allowed);
}
\\ system of distinct representatives for a list of sets (small; backtracking)
sdr(opts) = sdr_rec(opts, 1, []);
sdr_rec(opts, k, used) = {
  if(k > #opts, return(1));
  foreach(opts[k], i, if(!setsearch(Set(used), i), if(sdr_rec(opts, k + 1, concat(used, [i])), return(1))));
  0;
}
