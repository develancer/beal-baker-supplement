\\ lroots.gp -- roots of a polynomial h in Q[x] in the completion K_v of a number field K (variable y)
\\ at a prime v = pr above p, returned as elements of O_K that approximate the roots v-adically.
\\
\\ Method (standard successive approximation).  Scale h so that its roots in K_v-bar are v-integral
\\ (substitution x -> pi^s x, s <= 0).  Explore discs c + pi^k O_v: by the Newton polygon of
\\ h(c + pi^k X), whose X^i-coefficient is pi^(k i) h^[i](c) (h^[i] the Hasse derivatives), the number N0 of
\\ roots (in K_v-bar, with multiplicity) in the disc is the largest index i at which k i + v(h^[i](c)) is
\\ minimal.  Discs with N0 = 0 are discarded.  If N0 = 1 the disc contains exactly one root, which is then
\\ K_v-rational, and Newton's method converges to it from c (Hensel's lemma for the rescaled polynomial,
\\ whose linear coefficient dominates).  Discs with N0 >= 2 are split into the q = #(O/v) sub-discs
\\ c + r pi^k + pi^(k+1) O_v, r running over lifts of the residue field; every K_v-rational root lies in one
\\ of them.  An error is raised if a disc with N0 >= 2 survives to depth kmax.
\\ Arithmetic: elements of O_K modulo p^m O_K (integral-basis coordinates mod p^m); a valuation computed
\\ from such a representative is exact when it is < e m, and is otherwise reported as >= e m.
\\ Each returned root xi satisfies v(h(xi)) - v(h'(xi)) >= Nprec and v(h(xi)) > 2 v(h'(xi)), so the true
\\ root rho has v(xi - rho) >= Nprec (Hensel).
default(nbthreads, 1);

lr_unif(nf, pr) = { my(p = pr.p, a = if(pr.e > 1, nfbasistoalg(nf, pr.gen[2]), p)); if(nfeltval(nf, a, pr) != 1, a = nfbasistoalg(nf, pr.gen[2]) + p); if(nfeltval(nf, a, pr) != 1, error("uniformizer")); Mod(lift(a), nf.pol); }
lr_reps(nf, pr) = {
  my(q = pr.p^pr.f, modpr = nfmodprinit(nf, pr), seen = Map(), reps = List(), n = poldegree(nf.pol));
  listput(reps, Mod(0, nf.pol)); mapput(seen, Str(nfmodpr(nf, 0, modpr)), 1);
  forvec(v = vector(n, i, [0, pr.p - 1]),
    my(a = nfbasistoalg(nf, v~), r = Str(nfmodpr(nf, a, modpr)));
    if(!mapisdefined(seen, r), mapput(seen, r, 1); listput(reps, Mod(lift(a), nf.pol)); if(#reps == q, break)));
  if(#reps != q, error("residue representatives"));
  Vec(reps);
}
\\ reduce an element of K with denominator prime to p (or integral) modulo p^m O_K
lr_modp(nf, a, p, m) = {
  my(c = nfalgtobasis(nf, a), d = denominator(c));
  if(d % p == 0, error("lr_modp: denominator divisible by p"));
  c = c * d; c = c * lift(Mod(1/d, p^m)); c = apply(z -> z % p^m, c);
  Mod(lift(nfbasistoalg(nf, c)), nf.pol);
}
lr_val(nf, a, pr, cap) = { if(a == 0, return(cap)); my(v = nfeltval(nf, a, pr)); min(v, cap); }
lr_red(nf, a, pr, M) = { my(X = matrix(1, 2)); X[1,1] = pr; X[1,2] = M; Mod(lift(nfbasistoalg(nf, idealchinese(nf, X, [a]))), nf.pol); }
\\ evaluate a polynomial (coefficients: integral elements of K, as polmods) at c, reducing mod p^m
lr_eval(nf, P, c, p, m) = { my(d = poldegree(P, x), r = Mod(0, nf.pol)); forstep(i = d, 0, -1, r = lr_modp(nf, r * c + polcoeff(P, i, x), p, m)); r; }

lroots(nf, pr, h, Nprec, m = 150, kmax = 400, wantdepth = 0) = {
  my(p = pr.p, e = pr.e, cap = e * m, pi = lr_unif(nf, pr), reps = lr_reps(nf, pr), d = poldegree(h, x));
  h = h / content(h);
  my(vals = vector(d + 1, i, my(a = polcoeff(h, i - 1, x)); if(a == 0, oo, nfeltval(nf, a, pr))));
  \\ minimal valuation of a root = minus the slope of the last segment of the Newton polygon
  \\ = min over k < d of (v_k - v_d)/(d - k)
  my(smin = oo);
  for(k = 1, d, if(vals[k] < oo, smin = min(smin, (vals[k] - vals[d + 1]) / (d + 1 - k))));
  my(s = min(0, floor(smin)));
  \\ hs(X) = pi^(-s d) h(pi^s X), integral; coefficients reduced mod p^m
  my(hs = sum(i = 0, d, polcoeff(h, i, x) * pi^(s * (i - d)) * x^i));
  hs = Pol(apply(a -> lr_modp(nf, a, p, m), Vec(hs)), x);
  my(H = vector(d + 1, i, my(k = i - 1); sum(j = k, d, binomial(j, k) * polcoeff(hs, j, x) * x^(j - k))));
  my(Hp = deriv(hs, x));
  my(work = List([[Mod(0, nf.pol), 0]]), roots = List(), nodes = 0);
  while(#work,
    my(node = work[#work]); listpop(work); nodes++;
    my(c = node[1], k = node[2]);
    if(k > kmax, error("lroots: depth ", kmax, " exceeded (multiple root?)"));
    my(w = vector(d + 1, i, k * (i - 1) + lr_val(nf, lr_eval(nf, H[i], c, p, m), pr, cap)));
    my(mn = vecmin(w), N0 = 0); for(i = 1, d + 1, if(w[i] == mn, N0 = i - 1));
    if(mn >= cap, error("lroots: precision m too small"));
    if(N0 == 0, next);
    if(N0 == 1,
      my(xi = c);
      for(it = 1, 400,
        my(hv = lr_eval(nf, hs, xi, p, m), hpv = lr_eval(nf, Hp, xi, p, m));
        my(a = lr_val(nf, hv, pr, cap), v1 = lr_val(nf, hpv, pr, cap));
        if(v1 >= cap, error("lroots: derivative vanishes to precision"));
        if(a - v1 >= Nprec && a > 2 * v1, break);
        if(a >= cap, error("lroots: precision m too small for Nprec"));
        xi = xi - hv / hpv; xi = lr_modp(nf, lr_red(nf, xi, pr, cap), p, m);
        if(it == 400, error("lroots: Newton did not converge")));
      listput(roots, [xi, k]); next);
    foreach(reps, r, listput(work, [lr_modp(nf, c + r * pi^k, p, m), k + 1])));
  \\ undo the scaling x -> pi^s x: roots multiply by pi^s, separation depths shift by s
  my(out = apply(r -> [r[1] * pi^s, r[2] + s], Vec(roots)));
  if(wantdepth, out, apply(r -> r[1], out));
}
lroots_check(nf, pr, h, rts) = {
  my(ok = 1, hp = deriv(h, x), prec = []);
  foreach(rts, xi, my(a = nfeltval(nf, subst(h, x, xi), pr), b = nfeltval(nf, subst(hp, x, xi), pr)); if(!(a > 2*b), ok = 0); prec = concat(prec, [a - b]));
  [ok, prec];
}
