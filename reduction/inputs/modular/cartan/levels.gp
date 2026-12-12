\\ Exact newform enumeration for Freitas–Naskrecki–Stoll, Lemma 2.3.
\\ See ../../../fns-assignment.md for projective inertia at 3 and the twist by chi_12.
checkLevels() = {
  my(models = [
    [0,0,1,0,-7], [1,-1,0,12,8], [0,1,0,-2,0], [0,0,0,3,0],
    [0,0,0,-3,6], [0,0,0,-24,48], [0,0,0,24,-16], [0,0,0,-9,0]
  ]);
  my(labels = ["27a1", "54a1", "96a1", "288a1", "864a1", "864b1", "864c1", "288d1"]);
  my(twists = [1,-1,2,-2,3,-3,6,-6]);
  my(levels = [3,6,9,18,27,54,96,288,864]);
  my(dimensions = [0,0,0,0,1,2,2,5,16]);
  my(curves = List());
  for(i = 1, #models, for(j = 1, #twists,
    my(d = twists[j], E = ellinit(models[i]));
    if(d != 1, E = elltwist(E, quaddisc(d)));
    listput(curves, [i, d, ellglobalred(E)[1], E]);
  ));
  my(rational = 0, quadratic = 0, surplus = 0);
  for(i = 1, #levels,
    my(N = levels[i], space = mfinit([N,2],0), eigen = mfeigenbasis(space));
    my(bound = mfsturm([N,2]), size = 0, matchesAtLevel = List());
    for(j = 1, #eigen,
      my(form = eigen[j], degree = poldegree(mfparams(form)[4]));
      size += degree;
      if(degree == 1,
        my(coefficients = mfcoefs(form,bound), match = []);
        for(k = 1, #curves,
          my(curve = curves[k]);
          if(curve[3] == N && concat([0], ellan(curve[4],bound)) == coefficients,
            match = [curve[1], curve[2]]; break;
          );
        );
        if(!#match, error("Unmatched rational newform at level ", N));
        if(match[1] == #models,
          if(N != 288, error("Extra rational family at level ", N));
          surplus++;
        );
        listput(matchesAtLevel, [labels[match[1]], match[2]]);
        rational++,
        if(N != 864 || bound != 288 || degree != 2 ||
           mfcoef(form,5)^2 != 13 || mfcoef(form,7)^2 != 13,
          error("Unexpected irrational newform at level ", N));
        my(a = mfcoefs(form,bound));
        for(n = 1, bound,
          my(v = a[n+1], conjugate = if(type(v) == "t_POLMOD", trace(v)-v, v));
          if(conjugate != kronecker(12,n)*v,
            error("Quadratic twist identity failed at index ", n));
        );
        quadratic++;
      );
    );
    if(size != dimensions[i] || size != mfdim(space),
      error("Incomplete newspace enumeration at level ", N));
    print([N, bound, size, Vec(matchesAtLevel)]);
  );
  if(rational != 22 || quadratic != 2 || surplus != 1,
    error("Unexpected total number of newforms"));
  print("22 rational forms, 2 quadratic orbits, and 1 surplus 288d1 form.");
};

iferr(checkLevels(); quit(0), message, print(message); quit(1));
quit(1)
