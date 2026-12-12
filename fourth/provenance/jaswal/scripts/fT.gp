\\ fT.gp -- the function f_T on A = X_0(11) with divisor 5(T) - 5(O), T = (5, 5), normalised to be monic in xy
default(nbthreads, 1);
A = ellinit([0,-1,1,-10,-20]);
g3 = x^3 - x^2 - 10*x - 20;
T = [5, 5];
{
\\ y as a power series in s = x - 5 near T (2y + 1 = 11 != 0 at T)
my(N = 12, ys = 5 + O('s^N));
for(k = 1, N, ys = ys - (ys^2 + ys - subst(g3, x, 5 + 's)) / (2*ys + 1));
ys = ys + O('s^N);
\\ unknowns c0, c1, c2, c3; f = x*y + c3 x^2 + c2 y + c1 x + c0
my(xs = 5 + 's, cols = [1, xs, ys, xs^2], rhs = xs*ys);
my(M = matrix(5, 4, i, j, polcoeff(truncate(cols[j] + O('s^5)), i - 1, 's)), b = vectorv(5, i, -polcoeff(truncate(rhs + O('s^5)), i - 1, 's)));
my(c = matinverseimage(M, b));
if(#c == 0 || M * c != b, error("no solution with a 5-fold zero"));
if(#matker(M), error("solution not unique"));
fT = x*y + c[4]*x^2 + c[3]*y + c[2]*x + c[1];
print("f_T = ", fT);
\\ check: the norm of f_T to Q(x) (y -> -1 - y) should be (x - 5)^5 (x - x(-T))^0 ... i.e. N(f_T) has zeros only at x = 5
my(fc = subst(fT, y, -1 - y), Nf = lift(Mod(fT * fc, y^2 + y - g3)));
print("norm of f_T to Q(x): ", factor(Nf));
write("output/fT_data.gp", "fT = ", fT, ";");
}
\\ delta(-T) = f_T(-T) and delta(T) = 1/f_T(-T)
mT = ellneg(A, T); vmT = subst(subst(fT, x, mT[1]), y, mT[2]);
print("-T = ", mT, ", f_T(-T) = ", vmT, " = ", factor(vmT));
\\ values at the other rational torsion points
foreach([ellmul(A,T,2), ellmul(A,T,3)], P, print("f_T(", P, ") = ", factor(subst(subst(fT, x, P[1]), y, P[2]))));
\\ the reduction mod 5: f_T has 5-integral coefficients?
print("denominators of f_T: ", denominator(content(fT)));
