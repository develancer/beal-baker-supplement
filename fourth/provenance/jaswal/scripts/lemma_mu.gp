\\ lemma_mu.gp -- the known-point lemma with Sel^psihat alone, for all known points of the five twists; and the
\\ check dim Sel^psihat = 6 + #(places above 11), i.e. Sel^psi(A/K) = 0 by Cassels' formula.
read("scripts/twistrun.gp");
main() = {
  my(C = [["54a1", K54a1, [9261/8, -132651/2, -1167051/512]], ["96a1", K96a1, [21952/9, 7301384/3, 97336/81, 140608/3]], ["864a1", K864a1, [-216]], ["864b1", K864b1, [-13824]], ["864c1", K864c1, [1536]]], allok = 1);
  foreach(C, c, print("== ", c[1]); my(TS = twistsetup(c[2]), D = TS[1], dS = matsize(TS[3])[2], nS = #D[3]);
    print("  dim Sel^psihat = ", dS, ", 6 + #S = ", 6 + nS, ": Sel^psi(A/K) = 0: ", dS == 6 + nS); if(dS != 6 + nS, allok = 0);
    foreach(c[3], j0, my(reg = jregion(j0)); foreach(kpoints(TS, j0), P, print("  known point over j = ", j0, " (", reg[2], "):"); if(!knownlemma_mu(TS, P[1], P[2], reg[3]), allok = 0))));
  print("\nmu_5-only lemma applies to every known point, and Sel^psi = 0 for every field: ", allok);
}
main();
