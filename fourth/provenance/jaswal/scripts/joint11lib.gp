\\ joint11lib.gp -- the full 5-Selmer group Sel^5(A/K) inside Sel^{psihat'}(B'/K) (+) Sel^{psihat}(B/K).
\\ A[5] = C (+) M, so H^1(K, A[5]) = H^1(K, Z/5) (+) H^1(K, mu_5) and delta_5(P) = (delta_{psihat'}(P), delta_{psihat}(P)).
\\ The local images of [5] and of the product of the two isogeny images agree at every place except v | 11
\\.  At v | 11, A is a Tate curve over K_v with both C and M non-toric (A/C and A/M have type
\\ I_1 while A has I_5), and the image W_v of A(K_v)/5 is the image of H^1(K_v, mu_tor) = K_v^x/5:
\\     W_v = { (beta, alpha) : beta(Art_v(w)) = lambda * log (alpha, w)_v  for all w in K_v^x },
\\ with ( , )_v the tame symbol raised to (q_v - 1)/5, log = discrete log base zeta = 4 in F_11^x (zeta = 2^2,
\\ 2 a primitive root mod 11), and one constant lambda in (Z/5)^x for both places above 11 (the toric line is defined
\\ over Q_11).  lambda is fixed by delta_5(T) = (psi o N, 1/11) in W_v, where psi(n) = log_2(n mod 11) mod 5 and the
\\ identification ker psihat' = Z/5 is chosen so that delta_{psihat'}(T) = psi o N (the order-5 character of
\\ conductor 11 restricted to K).
\\ Ray class characters: Cl_K(m), m = product of the primes above 11, cyc [10, 10]; chi_b(a) = b . cl(a) mod 5.
\\ Local Artin map at v | 11 (normalisation: prime ideals map to arithmetic Frobenius, as in bnrisprincipal):
\\ for w in K^x with w = 1 mod v' (the other place above 11): Art_v(w) = cl( (w) v^-v(w) )^-1.
default(nbthreads, 1);
lg11(r) = znlog(Mod(r, 11), Mod(2, 11));            \\ discrete log base 2 in F_11^x, in Z/10
psi11(n) = lg11(n % 11) % 5;
\\ residue in F_11 of a v-unit a (element or famat) at v | 11, as an integer 1..10
fe2int(g) = { my(q = g.pol); if(type(q) == "t_POL", q = polcoef(q, 0)); lift(Mod(q, g.p)); }
res11(nf, v, a) = {
  if(v.f != 1 || v.p != 11, error("res11: residue field must be F_11"));
  my(bid = idealstar(nf, v, 2), l = ideallog(nf, a, bid), g = fe2int(nfmodpr(nf, bid.gen[1], nfmodprinit(nf, v))));
  lift(Mod(g, 11)^l[1]);
}
\\ log of the tame symbol (a, w)_v^2 (in Z/5, base zeta = 4); a element or famat, w element
tamelog(nf, v, a, w) = {
  my(fa = if(type(a) == "t_MAT", a, Mat([a, 1])));
  my(va = sum(m = 1, #fa[,1], fa[m,2] * nfeltval(nf, fa[m,1], v)), vw = nfeltval(nf, w, v));
  if(va == 0 && vw == 0, return(0));
  \\ t = (-1)^(va vw) a^vw w^(-va), a v-unit
  my(t = Mat([w, -va]));
  if(vw != 0, t = matconcat([matconcat([fa[,1], fa[,2] * vw]); t]));
  if((va * vw) % 2, t = matconcat([t; [-1, 1]]));
  my(r = res11(nf, v, t));
  lg11(r) % 5;   \\ log_4 (r^2) = log_2(r) mod 5
}
joint11setup(bnf) = {
  my(S11 = idealprimedec(bnf, 11), m = idealmul(bnf, S11[1], S11[2]), bnr = bnrinit(bnf, m, 1));
  if(bnr.cyc != [10, 10], error("unexpected ray class group ", bnr.cyc));
  \\ psi o N on the generators
  my(gens = bnr.gen);
  foreach(gens, g, if(idealval(bnf, g, S11[1]) || idealval(bnf, g, S11[2]), error("generator not coprime to m")));
  my(bT = vector(#gens, i, psi11(idealnorm(bnf, gens[i]))));
  \\ local generators at each v | 11: [w, class of a_w in Cl_m]
  my(loc = vector(2, k, my(v = S11[k], vp = S11[3 - k]);
    my(u = idealchinese(bnf, [v, 1; vp, 1], [2, 1]));
    u = nfbasistoalg(bnf, u);
    if(res11(bnf, v, u) != 2, error("unit generator"));
    my(pi = idealchinese(bnf, [v, 2; vp, 1], [nfbasistoalg(bnf, v.gen[2]) * 0 + lr_unif11(bnf, v), 1]));
    pi = nfbasistoalg(bnf, pi);
    if(nfeltval(bnf, pi, v) != 1 || nfeltval(bnf, pi - 1, vp) < 1, error("uniformiser"));
    my(au = bnrisprincipal(bnr, u, 0), api = bnrisprincipal(bnr, idealdiv(bnf, pi, v), 0));
    [[u, -au], [pi, -api]]));
  [S11, bnr, bT, loc];
}
lr_unif11(nf, v) = { my(a = nfbasistoalg(nf, v.gen[2])); if(nfeltval(nf, a, v) != 1, a = a + 11); if(nfeltval(nf, a, v) != 1, error("unif")); a; }
\\ character value b . cl mod 5
chv(b, cl) = (sum(i = 1, #b, b[i] * cl[i])) % 5;
\\ the full 5-Selmer group from the psihat-Selmer data (D, S of sel5lib) : returns a structure
\\ [Img (20 x dim Sel^5 over F_5: rows = Z/5 classes at the 4 places above 5, then the 16 mu_5 coordinates),
\\  Ker (Sel^5 as (b, a) vectors), zT (Z/5 classes of T at 5), bT, lambda, Frobenius classes clv, bnr]
sel5full(D, S, verbose = 1) = {
  my(bnf = D[1], ks = [1..#D[2]], Sm = selmat5(S, ks));
  my(J = joint11setup(bnf), S11 = J[1], bnr = J[2], bT = J[3], loc = J[4]);
  my(eqT = List());
  for(k = 1, 2, foreach(loc[k], W, listput(eqT, [k, chv(bT, W[2]), tamelog(bnf, S11[k], 1/11, W[1])])));
  my(lam = 0); foreach(eqT, e, if(e[3] % 5, lam = lift(Mod(e[2], 5) / e[3]); break));
  my(okT = 1); foreach(eqT, e, if((e[2] - lam * e[3]) % 5, okT = 0));
  if(!okT || lam == 0, error("sel5full: the equations for T are inconsistent"));
  my(gens = S[1], nb = #gens, rows = List());
  for(k = 1, 2, foreach(loc[k], W, listput(rows, concat(vector(2, i, W[2][i] % 5), vector(nb, s, -lam * tamelog(bnf, S11[k], gens[s], W[1]))))));
  my(Mj = Mod(matconcat(Vec(rows)~), 5), Ker = matker(Mj));
  my(P5 = D[2], clv = vector(#P5, k, bnrisprincipal(bnr, P5[k], 0)));
  my(Z5rows = matrix(#P5, 2 + nb, k, c, if(c <= 2, clv[k][c] % 5, 0)));
  my(MUrows = concat(matrix(16, 2), lift(Sm)));
  my(Loc = Mod(matconcat([Z5rows; MUrows]), 5), Img = Loc * Ker);
  my(zT = vector(#P5, k, chv(bT, clv[k])));
  if(verbose, print("Sel^5: lambda = ", lam, ", joint conditions of rank ", matrank(Mj), ", dim Sel^5 = ", matsize(Ker)[2], ", image at 5 of rank ", matrank(Img), " in dimension 20 (4 Z/5 rows, 16 mu_5 rows of which 4 are valuations)"));
  [Img, Loc, Ker, zT, bT, lam, clv, bnr];
}
