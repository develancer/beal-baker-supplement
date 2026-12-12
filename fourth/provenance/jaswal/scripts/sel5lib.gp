\\ sel5lib.gp -- the Selmer group of the 5-isogeny psihat : B -> A over a number field K without 5th roots of
\\ unity, where A = X_0(11) = 11a1 : y^2 + y = x^3 - x^2 - 10x - 20, T = (5, 5) (rational, order 5, generating the
\\ cuspidal group C), psi : A -> B = A/C (= 11a2), psihat its dual, ker(psihat) = psi(A[5]) = mu_5 (Galois module).
\\
\\ Kummer map (identified with K^x/K^x5 through the Weil pairing with T):
\\     delta : A(K)/psihat(B(K)) -> K^x/K^x5,   P |-> f_T(P),  f_T = x y - 4 x^2 + 30 x - 4 y - 55,
\\ div(f_T) = 5(T) - 5(O), f_T monic in x*y (so that delta(O) = 1: f_T ~ -t^-5 at O and -1 is a 5th power).
\\ delta(-T) = f_T(-T) = -11, delta(T) = 1/11.
\\ Sel(K) := { alpha in K^x/K^x5 : alpha_v in the local image for every place v }.
\\ Local images: v | 5: the unit classes O_v^x K_v^x5/K_v^x5 (A has good ordinary
\\ reduction, ker psihat is connected); v | 11: all of K_v^x/K_v^x5; other finite v: unramified classes; v infinite:
\\ H^1 = 0.  Hence Sel(K) = K(S,5), S = places above 11, and the local images at 5 and 11 are checked by sampling.
\\ Fifth-power classes: at v | 5 unramified (e = 1), 1 + v^2 consists of 5th powers; class of b =
\\ (v(b) mod 5, coordinates mod 5 of the 5-part of ideallog(b / 5^v(b)) in (O/v^2)^x).  At v | 11: 1 + v consists
\\ of 5th powers; class = (v(b) mod 5, discrete log mod 5 of b / pi^v(b) in (O/v)^x).
default(nbthreads, 1);
read("scripts/lroots.gp");
A11 = ellinit([0,-1,1,-10,-20]);
gA(t) = t^3 - t^2 - 10*t - 20;
fTf(X, Y) = X*Y - 4*X^2 + 30*X - 4*Y - 55;

fiflocinit(nf, pr) = {
  my(p = pr.p, e = pr.e, N = if(p == 5, floor(5*e/4) + 1, 1));
  my(pi = lr_unif(nf, pr));
  my(bid = idealstar(nf, idealpow(nf, pr, N), 2));
  my(keep = [k | k <- [1..#bid.cyc], bid.cyc[k] % 5 == 0]);
  [pr, N, pi, bid, keep];
}
fifclass(nf, LI, a) = {
  my(pr = LI[1], vv = nfeltval(nf, a, pr));
  my(un = nfeltmul(nf, a, nfeltpow(nf, LI[3], -vv)));
  my(lg = ideallog(nf, un, LI[4]));
  concat([vv % 5], vector(#LI[5], k, lg[LI[5][k]] % 5));
}
fifclass_famat(nf, LI, fa) = {
  my(pr = LI[1], vv = 0);
  for(m = 1, #fa[,1], vv += fa[m,2] * nfeltval(nf, fa[m,1], pr));
  my(un = if(vv, matconcat([fa; [LI[3], -vv]]), fa));
  my(lg = ideallog(nf, un, LI[4]));
  concat([vv % 5], vector(#LI[5], k, lg[LI[5][k]] % 5));
}
\\ the power series w(z) = -z^5 f_T(P(z)) for P(z) in the formal group (z = -x/y); w in 1 + z Z[[z]]
{
my(fp = ellformalpoint(A11, 80, 'z));
Wser = truncate(-('z)^5 * fTf(fp[1], fp[2]) + O('z^75));
if(polcoeff(Wser, 0, 'z) != 1, error("Wser normalisation"));
}
formalclass(nf, LI, z0) = {
  my(m = nfeltval(nf, z0, LI[1]), nt = ceil((LI[2] + 1) / m) + 1);
  if(nt > 74, error("formalclass: series too short"));
  my(w = sum(i = 0, nt, polcoeff(Wser, i, 'z) * z0^i));
  fifclass(nf, LI, w);
}
henselY(nf, pr, g, y1, M) = {
  my(yv = y1);
  for(it = 1, 200,
    my(h = yv^2 + yv - g);
    if(h == 0 || nfeltval(nf, h, pr) >= M, return(yv));
    yv = yv - h / (2*yv + 1);
    yv = lr_red(nf, yv, pr, M + 5));
  error("henselY: no convergence");
}
\\ class of f_T at an approximate point (x0, y0) of A(K_v), v-integral, known to precision prec
ptclass(nf, LI, x0, y0, prec) = {
  my(f = fTf(x0, y0), vf = if(f == 0, oo, nfeltval(nf, f, LI[1])));
  if(vf + LI[2] + 1 > prec, error("ptclass: precision"));
  fifclass(nf, LI, f);
}
\\ local image at LI by sampling (formal points, Hensel lifts of residue points with 2y+1 != 0, T).
\\ Returns [matrix whose columns are classes, rank, expected rank]
locimage5(nf, LI, want, ntries = 4000) = {
  my(pr = LI[1], pi = LI[3], n = poldegree(nf.pol), M = Mat(fifclass(nf, LI, 1/11)~), rk, modpr = nfmodprinit(nf, pr));
  rk = matrank(Mod(M, 5));
  my(goodx = List());
  \\ residue points are enumerated only for small residue fields (q <= 3125); formal-group points alone already
  \\ span the local image at v | 5 (delta_v is injective on the formal group modulo level 2)
  if(pr.p^pr.f <= 3125,
    my(reps = lr_reps(nf, pr));
    foreach(reps, r, my(xt = nfmodpr(nf, r, modpr), rhs = xt^3 - xt^2 - 10*xt - 20);
      foreach(reps, s2, my(yt = nfmodpr(nf, s2, modpr)); if(yt^2 + yt == rhs && 2*yt + 1 != 0, listput(goodx, [r, s2])))));
  for(t = 1, ntries,
    if(rk >= want, break);
    my(u = nfbasistoalg(nf, vectorv(n, i, random(5) - 2)) + 1 + random(3), ty = t % 2, vec = 0);
    if(ty == 0,
      my(m = 1 + random(LI[2] + 2), z0 = u * pi^m);
      if(nfeltval(nf, z0, pr) >= 1, vec = formalclass(nf, LI, z0)));
    if(ty == 1 && #goodx,
      my(gp0 = goodx[1 + random(#goodx)], m = 1 + random(LI[2] + 2), x0 = gp0[1] + u * pi^m, Mp = 3 * LI[2] + 10);
      my(y0 = henselY(nf, pr, gA(x0), gp0[2], Mp));
      vec = ptclass(nf, LI, x0, y0, Mp));
    if(vec != 0,
      my(M2 = concat(M, vec~));
      if(matrank(Mod(M2, 5)) > rk, M = M2; rk++)));
  [M, rk, want];
}
\\ set-up: Kpol in variable y.  bnfinit (GRH), S = primes above 11, local data at v | 5 and v | 11.
sel5setup(Kpol) = {
  my(t0 = getabstime(), bnf = bnfinit(Kpol, 1), t1 = getabstime());
  my(S5 = idealprimedec(bnf, 5), S11 = idealprimedec(bnf, 11));
  my(LI5 = apply(v -> fiflocinit(bnf, v), S5), LI11 = apply(v -> fiflocinit(bnf, v), S11));
  if(#nfrootsof1(bnf) && nfrootsof1(bnf)[1] % 5 == 0, error("5th roots of unity in K"));
  [bnf, S5, S11, LI5, LI11, (t1 - t0) / 1000.];
}
\\ generators of K(S,5), S = primes above 11, as factored elements (compact S-units), when 5 does not divide h
kS5gens(D) = {
  my(bnf = D[1]);
  if(bnf.no % 5 == 0, error("5 divides the class number: add generators for Cl_S[5]"));
  my(U = bnfunits(bnf, D[3]), g = Vec(apply(g -> if(type(g) == "t_MAT", g, Mat([g, 1])), U[1])));
  \\ the last generator is the torsion unit (-1), a 5th power: dropped
  g[1..#g-1];
}
\\ the Selmer group data: [gens, class vectors at v | 5 (cols5[s][k]), class vectors at v | 11, local image checks]
sel5(D) = {
  my(t0 = getabstime(), bnf = D[1], gens = kS5gens(D), nb = #gens);
  my(cols5 = vector(nb, s, vector(#D[2], k, fifclass_famat(bnf, D[4][k], gens[s]))));
  my(cols11 = vector(nb, s, vector(#D[3], k, fifclass_famat(bnf, D[5][k], gens[s]))));
  print("  K(S,5) has ", nb, " generators; class vectors: ", (getabstime() - t0)\1000, " s");
  my(img5 = vector(#D[2], k, locimage5(bnf, D[4][k], D[2][k].f)));
  my(img11 = vector(#D[3], k, locimage5(bnf, D[5][k], 2)));
  print("  local images at the places above 5: dims ", vector(#D[2], k, img5[k][2]), " (expected ", vector(#D[2], k, D[2][k].f), "); above 11: ", vector(#D[3], k, img11[k][2]), " (expected 2 = everything); ", (getabstime() - t0)\1000, " s");
  [gens, cols5, cols11, img5, img11];
}
\\ matrix over F_5 whose columns are the localisations at the places ks above 5 of the generators of Sel = K(S,5)
selmat5(S, ks) = Mod(matconcat(vector(#S[1], s, concat(vector(#ks, i, S[2][s][ks[i]]))~)), 5);
