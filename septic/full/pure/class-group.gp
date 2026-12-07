\\ The common absolute field of the two oriented octads. The exact
\\ isomorphisms from the octad resolvents are in the order certificate.
default(nbthreads, 1);
default(realbitprecision, 256);
setrand(1);
checkClassGroup() = {
  my(f=Polrev([288,-2400,7120,-7896,910,5236,1050,-16106,25565,-22602,13034,-5012,1239,-182,22,-6,1]));
  if(!polisirreducible(f), error("octad field polynomial"));
  my(N=nfinit(f));
  if(N.disc!=2^24*3^12*5^4*7^14 || N.sign!=[0,8], error("wrong degree-16 octad field"));
  my(B=bnfinit(N,1));
  if(B.clgp[1]!=1, error("nontrivial class group candidate"));
  \\ Flag 1 certifies that the computed group surjects onto the class group.
  if(bnfcertify(B,1)!=1, error("unconditional class group certification failed"));
  print("Common degree-16 octad field: class group is trivial (bnfcertify flag 1)");
};
iferr(checkClassGroup(), e, print(e); quit(1));
quit(0);
