\\ a5check.gp -- traces of Frobenius of all elliptic curves over F_5, by j-invariant: which j in F_5 admit a
\\ curve with a_5 = +-1 (the Frey curve of a solution attached to 864a1 must have a_5 = +-1, see the paper)
default(nbthreads, 1);
{
my(tab = Map());
forvec(v = vector(5, i, [0, 4]),
  my(E = iferr(ellinit(v, 5), err, 0));
  if(E == 0, next);
  my(j = lift(E.j), a = lift(ellap(E)) );
  a = centerlift(Mod(ellap(E), 1000)); \\ ellap over F_5 returns an integer
  my(s = if(mapisdefined(tab, j), mapget(tab, j), Set())); mapput(tab, j, setunion(s, Set([ellap(E)]))));
for(j = 0, 4, print("j = ", j, ": traces ", if(mapisdefined(tab, j), mapget(tab, j), "none")));
}
