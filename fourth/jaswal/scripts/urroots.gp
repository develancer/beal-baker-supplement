\\ urroots.gp -- roots of a monic polynomial h in Z[x] (all roots integral) in the completion K_v of a number
\\ field K (variable y) at an UNRAMIFIED prime v = pr above p, returned as elements of O_K approximating the roots.
\\ Method: successive approximation with residue-field root finding.  A node (c, k) is the disc c + p^k O_v.  Put
\\ H(X) = h(c + p^k X) and mu = min_i v(coeff_i H); the roots of h in the disc correspond to the roots X in O_v of
\\ H / p^mu, whose reductions are roots of the reduction Hbar (a non-zero polynomial over k_v).  For each root rbar
\\ of Hbar in k_v: if it is simple, Hensel's lemma gives exactly one root of H/p^mu in the residue class, and Newton's
\\ method from c + p^k r converges to it; if it is multiple, the node (c + p^k r, k + 1) is explored.  Roots of
\\ Hbar outside k_v correspond to no K_v-rational root.  Each returned root xi satisfies v(h(xi)) - v(h'(xi)) >= Nprec
\\ and v(h(xi)) > 2 v(h'(xi)), so the true root rho has v(xi - rho) >= Nprec (Hensel).
\\ Arithmetic modulo p^m O_K (lr_modp); valuations below e*m = m are exact.
default(nbthreads, 1);
if(type(lr_modp) != "t_CLOSURE", read("scripts/lroots.gp"));
urroots(nf, pr, h, Nprec, m = 120, kmax = 60) = {
  my(p = pr.p, cap = m, modpr = nfmodprinit(nf, pr), d = poldegree(h, x));
  if(pr.e != 1, error("urroots: ramified prime"));
  if(pollead(h) != 1 || denominator(content(h)) != 1, error("urroots: h must be monic in Z[x]"));
  my(hp = deriv(h, x), work = List([[Mod(0, nf.pol), 0]]), roots = List());
  while(#work,
    my(node = work[#work]); listpop(work);
    my(c = node[1], k = node[2]);
    if(k > kmax, error("urroots: depth exceeded"));
    \\ H(X) = h(c + p^k X): coefficients via Taylor expansion at c
    my(H = vector(d + 1, i, my(t = i - 1, D = h); for(s = 1, t, D = deriv(D, x) / s); lr_modp(nf, lr_eval(nf, D, c, p, m) * p^(k*t), p, m)));
    my(vs = vector(d + 1, i, lr_val(nf, H[i], pr, cap)), mu = vecmin(vs));
    if(mu >= cap - 5, error("urroots: precision m too small"));
    my(Hb = Pol(vector(d + 1, i, nfmodpr(nf, H[d + 2 - i] / p^mu, modpr)), x));
    my(fa = factormod(Hb));
    for(i = 1, #fa[,1],
      if(poldegree(fa[i,1]) != 1, next);
      my(rb = -polcoeff(fa[i,1], 0) / polcoeff(fa[i,1], 1), r = Mod(lift(nfbasistoalg(nf, nfmodprlift(nf, rb, modpr))), nf.pol));
      my(c1 = lr_modp(nf, c + p^k * r, p, m));
      if(fa[i,2] >= 2, listput(work, [c1, k + 1]); next);
      \\ simple root: Newton
      my(xi = c1);
      for(it = 1, 400,
        my(hv = lr_eval(nf, h, xi, p, m), hpv = lr_eval(nf, hp, xi, p, m));
        my(a = lr_val(nf, hv, pr, cap), v1 = lr_val(nf, hpv, pr, cap));
        if(v1 >= cap, error("urroots: derivative vanishes to precision"));
        if(a - v1 >= Nprec && a > 2 * v1, break);
        if(a >= cap, error("urroots: precision m too small for Nprec"));
        xi = xi - hv / hpv; xi = lr_modp(nf, lr_red(nf, xi, pr, cap), p, m);
        if(it == 400, error("urroots: Newton did not converge")));
      listput(roots, xi)));
  Vec(roots);
}
