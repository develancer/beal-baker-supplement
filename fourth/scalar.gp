/* Read this file, then call scalar_scan(limit).
   Enumerate short curves by j and their finite-field twists. */

t1121_fixed_degree(curve, q, tr) = {
  my(order = znorder(Mod(tr, 11)/2));
  my(divisor = elldivpol(curve, 11, 'x));
  if(10 % order || poldegree(divisor) != 60 ||
     poldegree(gcd(divisor, deriv(divisor))) != 0,
    error("invalid eleven-division input", [q, tr]));
  my(variable = Mod('x, divisor));
  my(degree = poldegree(gcd(divisor, lift(variable^(q^order) - variable))));
  if(degree != 5 && degree != 60,
    error("unexpected fixed abscissa degree", [q, tr, degree]));
  return(degree);
};

t1121_zero_allowed(q, d, tr) = (q % 11 == 1 && (tr - 2*kronecker(-3*d, q)) % 11 == 0);

t1121_base_mark(A, B, q, d) = {
  my(v = Mod(A, q)/(3*d^2), u_squared = Mod(-B, q)/(2*d^3));
  my(W = v^3 + u_squared^2);
  if(W == 0, error("singular short model in good residue calculation", [q, A, B]));
  return(lift(W^(11*(q-1)/gcd(12, q-1))));
};

t1121_curve(A, B, q) = {
  my(curve = ellinit([A, B], q));
  if(!#curve, error("unexpected singular short model", [q,A,B]));
  return(curve);
};

t1121_matching_class(A, B, j, q, d, tr, wanted) = {
  if(tr % 121 != wanted % 121 ||
     kronecker(lift(Mod(-B, q)/(2*d^3)), q) == -1,
    return([]));
  my(curve = t1121_curve(A, B, q), tag);
  if(t1121_fixed_degree(curve, q, tr) != 60, return([]));
  if(!A,
    tag = lift(Mod(B,q)^((q-1)/gcd(6,q-1))),
    if(!B,
      tag = lift(Mod(A,q)^((q-1)/gcd(4,q-1))),
      tag = kronecker(lift(Mod(B,q)/A),q)
    )
  );
  return([j, tag, tr, t1121_base_mark(A, B, q, d)]);
};

t1121_classes(q, d, wanted) = {
  my(classes = List(), generator = lift(znprimroot(q)), j_axis = 1728 % q);
  my(A, B, ratio, tr, found);
  for(k = 0, gcd(6,q-1)-1,
    B = lift(Mod(generator,q)^k);
    tr = ellap(t1121_curve(0,B,q), q);
    found = t1121_matching_class(0, B, 0, q, d, tr, wanted);
    if(#found, listput(classes, found))
  );
  for(k = 0, gcd(4,q-1)-1,
    A = lift(Mod(generator,q)^k);
    tr = ellap(t1121_curve(A,0,q), q);
    found = t1121_matching_class(A, 0, j_axis, q, d, tr, wanted);
    if(#found, listput(classes, found))
  );
  for(j = 1, q-1,
    if(j == j_axis, next);
    ratio = Mod(j,q)/(1728-j);
    A = lift(3*ratio);
    B = lift(2*ratio);
    tr = ellap(t1121_curve(A,B,q), q);
    found = t1121_matching_class(A, B, j, q, d, tr, wanted);
    if(#found, listput(classes, found));
    found = t1121_matching_class(A*generator^2%q, B*generator^3%q, j, q, d, -tr, wanted);
    if(#found, listput(classes, found))
  );
  return(vecsort(Vec(classes)));
};

scalar_scan(limit) = {
  if(type(limit) != "t_INT" || limit < 5 || limit > 65537, error("invalid prime cutoff"));
  my(targets = [[-3,6],[-24,48],[24,-16]], rows = [[1,2],[2,-6],[2,2],[3,2]]);
  my(scalar_primes = vector(#targets, i, List()));
  my(target, q, tr, degree, row, pair);
  for(i = 1, #targets,
    target = targets[i];
    forprime(q = 5, limit,
      if(q == 11, next);
      tr = ellap(t1121_curve(target[1],target[2],q), q);
      degree = 0;
      if((tr^2-4*q) % 121 == 0,
        degree = t1121_fixed_degree(t1121_curve(target[1],target[2],q),q,tr)
      );
      if(degree == 60, listput(scalar_primes[i], [q,tr]));
      print([0,i-1,q,tr,degree])
    )
  );
  for(i = 1, #rows,
    row = rows[i];
    for(j = 1, #scalar_primes[row[1]],
      pair = scalar_primes[row[1]][j];
      q = pair[1];
      tr = pair[2];
      print([1,i-1,q,t1121_zero_allowed(q,row[2],tr),t1121_classes(q,row[2],tr)])
    )
  );
};
