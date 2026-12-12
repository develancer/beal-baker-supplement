\\ export_tables11.gp -- readable data for p = 11: the image Sigma of K(S,5) = Sel(K) at the places above 5 in an
\\ explicit basis, and the class sets at the representatives of the discs of the disc test.
\\ Run from p11/, for E in 54a1, 96a1, 864a1, 864b1, 864c1:
\\     echo 'E="864c1"; read("scripts/export_tables11.gp")' | gp -q -D nbthreads=1 -D parisizemax=4000000000
\\ Writes ../tables/prop-sel11/sigma_<E>.txt and ../tables/prop-disc11/class_sets_<E>.txt.  The Selmer data and the
\\ classes are computed by the functions of the disc test (twistlib.gp: twistsetup, disctest2, at the same precision).
\\ The generators of K(S,5) are PARI's bnfunits output, which cert/saturation.gp proves to be a basis of K(S,5).
default(nbthreads, 1);
read("scripts/twistrun.gp");
{
my(args = if(E == "54a1", [K54a1, [2], 0], if(E == "96a1", [K96a1, [1], 1], if(E == "864a1", [K864a1, [4], 0], if(E == "864b1", [K864b1, [1], 1], [K864c1, [1], 1])))));
my(TS = twistsetup(args[1]), D = TS[1], S = TS[2], Sm = lift(TS[3]), nf = D[1].nf, ks = [1..#D[2]], t0 = getabstime());
my(fs = Str("../tables/prop-sel11/sigma_", E, ".txt"), w = s -> write(fs, s));
system(Str("mkdir -p ../tables/prop-sel11 ../tables/prop-disc11; rm -f ", fs));
w(Str("# p = 11, K = K_", E, ": the Selmer group Sel(K) = K(S,5) (S the primes above 11) and its image Sigma at the places above 5."));
w(Str("# K = Q[y]/(F(y)), F = ", nf.pol));
w("# Local coordinates.  At a place v | 5 (unramified), with uniformizer pi_v, the class of b in K_v^x/K_v^x5 is");
w("#   ( v(b) mod 5 , the coordinates mod 5 of the discrete logarithm of b/pi_v^v(b) in (O_K/v^2)^x ),");
w("# with respect to the generators listed below, keeping the components whose order is divisible by 5.");
for(k = 1, #ks, my(LI = D[4][k], pr = LI[1], bid = LI[4], keep = LI[5]);
  w(Str("place ", k, ": prime above 5 with e = ", pr.e, ", f = ", pr.f, "; N = ", LI[2], "; pi_v = ", lift(nfbasistoalg(nf, LI[3])),
        "; (O_K/v^N)^x has invariants ", bid.cyc, "; components kept: ", keep));
  for(i = 1, #keep, w(Str("   g_", keep[i], " (order ", bid.cyc[keep[i]], ") = ", lift(nfbasistoalg(nf, bid.gen[keep[i]]))))));
w(Str("# The ", #S[1], " generators of K(S,5), in factored form [base element, exponent] (polynomials in y):"));
for(s = 1, #S[1], my(fa = S[1][s]); w(Str("gen ", s, " = ", vector(#fa[,1], m, [lift(nfbasistoalg(nf, fa[m,1])), fa[m,2]]))));
w(Str("# Sigma: the images of the generators at the places above 5 (coordinates concatenated in place order; rank ", matrank(Mod(Sm, 5)), ");"));
w(Str("# block lengths per place: ", vector(#ks, k, 1 + #D[4][k][5])));
for(c = 1, #Sm[1,], w(Str("sigma ", c, " = ", Sm[,c]~)));
my(fc = Str("../tables/prop-disc11/class_sets_", E, ".txt"));
system(Str("rm -f ", fc));
write(fc, Str("# p = 11, K = K_", E, ": for each disc, the points of A(K_v) over the representative j_D whose Q_5-factor has degree f_v"));
write(fc, Str("# (candidates), each with its class (coordinates of ../prop-sel11/sigma_", E, ".txt) and the index of its Q_5-factor of G_11(x, j_D);"));
write(fc, "# compatible tuples use distinct factors at distinct places; then the compatible tuples whose class tuple lies in Sigma.");
foreach(disclist(args[2], args[3]), dsc,
  my(t1 = getabstime(), r = disctest2(D, TS[3], TS[4], TS[5], TS[6], dsc[1], dsc[2], 0), cand = r[4]);
  write(fc, Str("disc \"", dsc[2], "\": j_D = ", dsc[1], "; compatible tuples ", r[1]));
  for(k = 1, #ks, write(fc, Str("   place ", k, " (f = ", D[2][k].f, "): ", #cand[k], " candidates [class, factor]: ", vector(#cand[k], i, [cand[k][i][3], cand[k][i][4]]))));
  write(fc, Str("   compatible tuples with class tuple in Sigma: ", #r[2], if(#r[2], Str(" ", apply(ix -> concat(vector(#ks, k, cand[k][ix[k]][3])), r[2])), "")));
  print(E, ": ", dsc[2], " done (", (getabstime() - t1) \ 1000, " s)"));
}
