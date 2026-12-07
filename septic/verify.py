#!/usr/bin/env python3
"""Replay of Jaswal §3.6 over the two fixed residue algebras. Standard library only."""
from collections import Counter
from itertools import permutations, product
from math import comb, gcd
import json


# Polynomials are in ascending order, with the empty tuple for zero.
def trim(coeffs, p=None):
    a = [c % p for c in coeffs] if p else list(coeffs)
    while a and not a[-1]:
        a.pop()
    return tuple(a)


def multiply(a, b):
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return tuple(out)


def divide(a, monic, p=None):
    assert monic[-1] == 1
    a = list(trim(a, p))
    out = [0] * max(0, len(a) - len(monic) + 1)
    while len(a) >= len(monic):
        n = len(a) - len(monic)
        out[n] = a[-1]
        for i, c in enumerate(monic):
            a[n+i] -= out[n]*c
            if p:
                a[n+i] %= p
        while a and not a[-1]:
            a.pop()
    return tuple(out), tuple(a)


def factor(poly, p):
    """Monic trial division; every composite of degree <= 7 has a factor of degree <= 3."""
    rem = trim(poly, p)
    factors = []
    for d in (1, 2, 3):
        for tail in product(range(p), repeat=d):
            if len(rem)-1 < 2*d:
                return factors + ([rem] if len(rem) > 1 else [])
            g = tail + (1,)
            quotient, remainder = divide(rem, g, p)
            while not remainder:
                factors.append(g)
                rem = quotient
                quotient, remainder = divide(rem, g, p)
                if len(rem) == 1:
                    return factors
    return factors + ([rem] if len(rem) > 1 else [])


def poly_power(a, n, g, p):
    result = (1,)
    while n:
        if n & 1:
            result = divide(multiply(result, a), g, p)[1]
        a = divide(multiply(a, a), g, p)[1]
        n //= 2
    return result


def eval_mod(g, s, p):
    value = 0
    for c in reversed(g):
        value = (s*value+c) % p
    return value


def c_normalized(t):
    # t = X^5/Z^7. U denotes beta/Z.
    return (-15**6*t, 0, 0, 0, 0, 315, -35, 1)


H = (35, 35, 0, 35, 50, 6, -2, 1)
F11 = ((3, 1), (9, 3, 1), (7, 6, 3, 3, 1))
F19 = ((14, 1), (2, 2, 1), (5, 4, 1), (5, 16, 1))
# Each pair is a different prime of E over the same prime of F.
PLACES11 = ((0, -3), (0, 3), (1, 3), (1, -3), (2, -3), (2, 3))


def norm_character11(g, w, z):
    d = len(g)-1
    a = ((35+w)*pow(2, -1, 11)) % 11
    norm = pow(-z, d, 11) * eval_mod(g, a, 11) % 11
    # V = z*(u-a). N(u-a) = (-1)^d g(a); the fifth-power symbol equals N(V)^2.
    # In residue degree d the printed primitive root is 4^d in F11.
    return [pow(4, d*k, 11) for k in range(5)].index(pow(norm, 2, 11))


# Common field k = F19[w]/(w^2-3), with w the image of the specified sqrt(-35).
def add19(u, v):
    return ((u[0]+v[0]) % 19, (u[1]+v[1]) % 19)


def mul19(u, v):
    a, b = u
    c, d = v
    return ((a*c+3*b*d) % 19, (a*d+b*c) % 19)


def conj19(u):
    return (u[0], -u[1] % 19)


def pow19(u, e):
    value = (1, 0)
    while e:
        if e & 1:
            value = mul19(value, u)
        u = mul19(u, u)
        e //= 2
    return value


def eval19(poly, u):
    value = (0, 0)
    for c in reversed(poly):
        value = add19(mul19(value, u), (c, 0))
    return value


SQRT19 = (0, 1)
ZETA19 = ((7,-4), (2,-1), (7,4), (2,1), (7,4), (7,4), (7,4))
# Ordered residues of varpi = (a + b*w)/d from the ideal generators in Table 2.
VARPI19 = tuple(mul19((a,b), (pow(d,-1,19),0)) for a,b,d in
                ((-8,-1,4),(-8,1,4),(-4,1,4),(1,1,7),(5,0,1),(1,-1,7),(-4,-1,4)))
PAIRS19 = ((0,1), (2,6), (3,5))
A19 = mul19((35,1), (pow(2,-1,19),0))


def character19(unit, i):
    assert unit != (0,0)
    return [pow19(ZETA19[i], j) for j in range(5)].index(pow19(unit, 72))


def qroot(g):
    roots = [u for u in product(range(19), repeat=2) if eval19(g, u) == (0,0)]
    assert len(roots) == 2 and roots[1] == conj19(roots[0]) and roots[0] != roots[1]
    return roots


def beta_rows19(factors, singular):
    # The multiset of Frobenius orbits, with all seven multiplicities, is charpoly.
    if singular:
        assert Counter(len(f)-1 for f in factors) == {1:5, 2:1}
        assert sum(f == (0,1) for f in factors) == 5
        nonzero = next(g for g in factors if len(g) == 3)
        for i, j in PAIRS19:
            for u in qroot(nonzero):
                row = [(0,0)]*7
                row[i], row[j] = u, conj19(u)
                yield row
        return
    root = next(-g[0] % 19 for g in factors if len(g) == 2)
    quadpairs = [qroot(g) for g in factors if len(g) == 3]
    for permuted in permutations(quadpairs):
        for chosen in product(*permuted):
            row = [(root,0)]*7
            for (i,j), u in zip(PAIRS19, chosen):
                row[i], row[j] = u, conj19(u)
            yield row


def lambda_row19(beta_over_z, z):
    out = []
    for i, u in enumerate(beta_over_z):
        # Frobenius may change the normalized beta; w is the chosen common coordinate.
        unit = mul19((z,0), add19(u, mul19((-1,0), A19)))
        if unit == (0,0):
            # sigma(V) = z*w when V vanishes in this residue field.
            assert character19(mul19((z,0), SQRT19), i) == character19((15,0), i) == 0
            out.append(-1)
        else:
            out.append(character19(unit, i))
    return tuple(out)


PRINT11 = set("003241 020220 031212 114302 131331 142323 203434 220413 242442 "
              "303003 314040 331024 414114 420101 442130".split())
PRINT19 = set("*024222 0*24222 1212311 1231033 2433043 2441034 31*4220 "
              "310422* 312*202 31202*2 4313341 4342314".split())


def row_string(row):
    return "".join("*" if v == -1 else str(v) for v in row)


def local_rows(p):
    degrees = [1,2,4] if p == 11 else [1,2,2,2]
    reduced = factor(H, p)
    assert set(reduced) == set(F11 if p == 11 else F19)
    assert sorted(len(f)-1 for f in reduced) == degrees
    res_z0 = factor((-15**6,0,0,0,0,0,0,1), p)
    assert len({pow(x,7,p) for x in range(1,p)}) == p-1
    assert sorted(len(f)-1 for f in res_z0) == ([1,3,3] if p == 11 else [1,6])
    powers5, powers3 = [{pow(x,n,p) for x in range(p)} for n in (5,3)]
    loose, actual, normalized = set(), set(), []
    boundary = {}
    for t in range(p):
        factors = factor(c_normalized(t),p)
        if t in (0,1):
            boundary[str(t)] = factors
        if t:
            if sorted(len(f)-1 for f in factors) != degrees:
                continue
            assert len(set(factors)) == len(factors)
        elif p == 11:
            simple_linear = [f for f,n in Counter(factors).items() if len(f) == 2 and n == 1]
            assert len(simple_linear) == 2
            continue
        if t == 1:
            raise AssertionError("the triple-root stratum matched the residue degrees")
        normalized.append(t)
        if p == 11:
            orbits = sorted(factors, key=len)
        else:
            normalized_beta = list(beta_rows19(factors, t == 0))
        for z in range(1,p):
            if p == 11:
                rows = {tuple(norm_character11(orbits[i],w,z) for i,w in PLACES11)}
            else:
                rows = {lambda_row19(beta,z) for beta in normalized_beta}
            loose.update(rows)
            if (t*z**7) % p in powers5 and ((1-t)*z**7) % p in powers3:
                actual.update(rows)
    # Separate witnesses for exclusion of the repeated root case t=1.
    b1 = Counter(boundary["1"])
    if p == 11:
        assert sum(len(f) == 2 and n == 1 for f,n in b1.items()) == 2
    else:
        assert any(len(f) == 5 and n == 1 for f,n in b1.items())
    assert normalized == ([3,7,8] if p == 11 else [0,14,17])
    assert {row_string(r) for r in loose} == (PRINT11 if p == 11 else PRINT19)
    assert len(actual) == (3 if p == 11 else 12)
    return actual, {"t":normalized, "boundary_factors":boundary,
                    "z_zero_factor_degrees":sorted(len(f)-1 for f in res_z0),
                    "unrestricted_rows": sorted(row_string(r) for r in loose),
                    "true_power_rows": sorted(row_string(r) for r in actual)}


# Table 5, p. 68. Coefficients of A_j, B_j start with the constant term.
GENERATORS = (
    ((9194535,70875,-543515,10388350,2005360,-679280,238525),
     (152425,414785,-403795,513138,173444,-56478,15281)),
    ((1080415,-1111425,1313130,777245,-86275,17990,7945),
     (-725865,19005,152360,-913757,-187469,64388,-21717)),
    ((5628140,3178875,-1765610,7623490,1848035,-601825,193480),
     (1212260,-304885,225990,1355872,207199,-73209,28918)),
    ((32947915,-1110515,-1795500,35921655,6742890,-2317595,821905),
     (-1219435,-1700125,1433320,-2640321,-825330,262643,-75717)),
    ((6692105,11651780,7852285,4238255,2147600,-509915,167125),
     (1085175,713650,-1268215,-633345,433154,-111527,12333)),
    ((541100,181825,-326690,996135,233625,-78995,24675),
     (-154070,-12985,52330,-170341,-40883,13267,-4253)),
    ((5257945,6746845,-4848025,-10552500,-1329405,487830,-217735),
     (-1080135,-1713215,-1647825,-979712,-103017,20742,-18743)),
    ((1064245,-424095,-295225,2108750,421120,-144060,49595),
     (35,-100065,-46355,-127418,-27276,8456,-3157)),
    ((1456945,-19810,-524790,1977395,496405,-148365,50155),
     (119525,101290,-95660,176223,55957,-17073,4513)),
    ((1025045,828135,7315,1357405,1367485,-210,43225),
     (121765,22505,-62345,146867,103085,-32522,19335)),
    ((10112795,4856460,-1735265,3756095,1007790,-316995,96775),
     (280245,1090110,912145,1055507,177112,-50225,23401)),
    ((481530,1984465,-696465,-3410890,-388955,153160,-67235),
     (-247310,388395,540615,-50820,-159191,48192,-8561)),
    ((481530,1984465,-696465,-3410890,-388955,153160,-67235),
     (247310,-388395,-540615,50820,159191,-48192,8561)),
    ((5457795,31479035,49625275,26935790,1745765,-313320,478905),
     (4240705,5869535,-1385115,-4128516,-444401,190570,-83033)),
    ((5457795,31479035,49625275,26935790,1745765,-313320,478905),
     (-4240705,-5869535,1385115,4128516,444401,-190570,83033)),
    ((624820,178535,-25830,618240,397425,-42840,-37625),
     (-90510,-66255,17210,-110536,-84365,-6720,2461)),
)


PRINT_L11 = ((0,4,3,3,3,4,1,0,2,1,0,2,3,0,1,1),
             (3,4,1,1,3,3,0,4,2,3,0,3,2,1,0,1),
             (4,2,4,2,3,4,3,3,1,4,1,2,1,3,2,2),
             (1,3,1,1,4,3,1,3,3,4,4,1,2,2,3,3),
             (1,2,0,4,1,0,3,2,4,0,3,4,2,4,2,2),
             (1,0,3,0,2,4,4,4,3,0,2,2,4,2,4,0))
PRINT_L19 = ((2,2,3,1,2,3,1,1,1,4,0,3,4,0,4,4),
             (1,1,4,1,0,4,2,4,0,2,0,2,4,2,0,2),
             (2,4,0,0,4,0,1,2,3,2,1,2,2,2,3,4),
             (2,4,1,1,2,0,3,4,2,0,4,0,2,4,4,4),
             (1,3,4,2,0,2,0,3,1,2,4,0,0,2,3,3),
             (0,1,0,4,0,2,4,1,4,0,2,4,0,3,3,1),
             (3,0,1,2,3,2,4,1,3,2,1,3,3,2,3,0))
# Source (3.20),(3.21), in the order constant, alpha, gamma, rho.
AFF11 = ((0,0,-1,-1),(2,0,1,1),(4,1,1,1),(3,-1,-1,-1),(4,3,2,2),(3,2,3,3))
AFF19 = ((0,0,-1,1),(0,0,3,2),(3,1,0,-1),(1,-1,3,0),
         (3,-1,0,-1),(3,2,-1,0),(3,1,0,-1))
DEN = 506030


def gen19(a, b, x):
    pair = add19(eval19(a,x), mul19(SQRT19,eval19(b,x)))
    return mul19(pair, (pow(DEN,-1,19),0))


def character_matrices():
    m11 = []
    for (i,w), zeta in zip(PLACES11,(4,4,5,5,3,3)):
        g = F11[i]
        d = len(g)-1
        assert pow(2,(11**d-1)//5,11) == zeta and w*w % 11 == -35 % 11
        row = []
        for a,b in GENERATORS:
            coef = [pow(DEN,-1,11)*(aa+w*bb) for aa,bb in zip(a,b)]
            residue = divide(coef,g,11)[1]
            assert residue, "a printed generator is a nonunit above 11"
            symbol = poly_power(residue,(11**d-1)//5,g,11)
            row.append([(pow(zeta,k,11),) for k in range(5)].index(symbol))
        m11.append(tuple(row))
    assert tuple(m11) == PRINT_L11, tuple(map(row_string,m11))
    m19 = []
    for i, x in enumerate(VARPI19):
        assert eval19(H,x) == (0,0) and pow19(ZETA19[i],5) == (1,0)
        assert len({pow19(ZETA19[i],a) for a in range(5)}) == 5
        row = []
        for a,b in GENERATORS:
            residue = gen19(a,b,x)
            assert residue != (0,0), "a printed generator is a nonunit above 19"
            row.append(character19(residue,i))
        m19.append(tuple(row))
    assert tuple(m19) == PRINT_L19, tuple(map(row_string,m19))
    for i,j in PAIRS19:
        assert VARPI19[j] == conj19(VARPI19[i]) and VARPI19[i] != VARPI19[j]
    assert VARPI19[4] == (5,0) and pow19(SQRT19,19) == conj19(SQRT19)
    return m11, m19


def affine_coefficients(matrix, expected):
    c0 = (1,1,0,3,1,0,1,0,0,0,0,0,4,0,0,1)
    coeffs = []
    for row in matrix:
        cst = sum(a*b for a,b in zip(row,c0))
        coeffs.append(tuple(c % 5 for c in (cst,row[10],row[11]-row[12],row[13]-row[14])))
    assert coeffs == [tuple(c % 5 for c in row) for row in expected]
    return coeffs


def affine_value(coeffs, triple):
    return tuple(sum(c*t for c,t in zip(row,(1,)+triple)) % 5 for row in coeffs)


def source_model(rows11, rows19):
    # Sec. 2.3 t=32/81. b/D is the normalized beta = 15*theta at Z=1.
    # Exact remainder in Z[T] checks the exhibited representative in the fixed field.
    b = (115715,42145,-63415,34715,15815,-5028,1183)
    d = 7229
    c_high = (1,-35,315,0,0,0,0,-4500000)
    assert 4500000*81 == 15**6*32
    for poly in (H, tuple(reversed(c_high))):
        # A divisor of T^(53^7)-T has irreducible factors of degree 1 or 7.
        assert poly_power((0,1),53**7,poly,53) == (0,1)
        assert all(eval_mod(poly,s,53) for s in range(53))
    value = (1,)
    for k,c in enumerate(c_high[1:],1):
        value = list(multiply(value,b)) or [0]
        value[0] += c*d**k
        value = divide(value,H)[1]
    assert value == ()
    # Scaling (18,9) by (147^7,147^5) absorbs the defect 9^7-18^5 = 3^10*7^2
    # into a cube. This gives an actual imprimitive integer triple on A_(32/81).
    scale = 147
    x, y, z = 18*scale**7, 3**15*7**24, 9*scale**5
    assert gcd(x,y,z) == z > 1 and x**5+y**3 == z**7 and 81*x**5 == 32*z**7
    assert (x*y*z) % 11 and (x*y*z) % 19
    at11 = []
    for (i,w) in PLACES11:
        g = F11[i]
        residue = [z*pow(d,-1,11)*c for c in b]
        residue[0] -= z*(35+w)*pow(2,-1,11)
        symbol = poly_power(divide(residue,g,11)[1],(11**(len(g)-1)-1)//5,g,11)
        at11.append([(pow(4,(len(g)-1)*k,11),) for k in range(5)].index(symbol))
    beta = [mul19(eval19(b,x), (pow(d,-1,19),0)) for x in VARPI19]
    at19 = lambda_row19(beta,z)
    assert tuple(at11) in rows11 and at19 in rows19
    assert row_string(at11) == "203434" and row_string(at19) == "2433043"
    return {"normalized_beta_numerator_low_first":b,"denominator":d,"X":x,"Y":y,"Z":z,
            "gcd":gcd(x,y,z),"row11":row_string(at11),"row19":row_string(at19)}


def dyadic_degrees():
    phi = (0, 0, 0, 0, 0, 21, -35, 15)
    shifted = tuple(sum(phi[j] * comb(j, i) for j in range(i, 8)) - (i == 0)
                    for i in range(8))
    assert shifted == (0, 0, 0, 35, 105, 126, 70, 15)

    def degrees(*polynomials):
        return sorted(len(g) - 1 for f in polynomials for g in factor(f, 2))

    result = {
        "Z even": degrees((-1, 0, 0, 0, 0, 0, 0, 1)),
        "X even": degrees((-1, 0, 0, 0, 0, 1), phi[5:]),
        "Y even": degrees((-1, 0, 0, 1), shifted[3:]),
    }
    assert result == {"Z even": [1, 3, 3], "X even": [1, 2, 4], "Y even": [1, 2, 4]}
    return result


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so assertion checks execute.")
    rows11, out11 = local_rows(11)
    rows19, out19 = local_rows(19)
    strong19 = {tuple(max(0,v) for v in row) for row in rows19}
    assert len(strong19) == 9
    fake11 = []
    for i,w in PLACES11:
        d = len(F11[i])-1
        v = (-(35+w)*pow(2,-1,11)) % 11
        fake11.append([pow(4,d*k,11) for k in range(5)].index(pow(v,2*d,11)))
    assert row_string(fake11) == "433443" and row_string(fake11) not in PRINT11
    # X=0, Y=Z=1 mod 11 and beta=(0,0,0) solves the root equation, but has charpoly T^7.
    assert c_normalized(0)[0] == 0 and trim(c_normalized(0),11) != (0,0,0,0,0,0,0,1)
    l11, l19 = character_matrices()
    a11, a19 = affine_coefficients(l11,AFF11), affine_coefficients(l19,AFF19)
    assert {(u[3]-u[0]) % 5 for u in rows11} == {2}
    assert {(v[2]-v[4]) % 5 for v in strong19} == {0,1,3,4}
    assert [(a-b) % 5 for a,b in zip(a11[3],a11[0])] == [3,4,0,0]
    assert [(a-b) % 5 for a,b in zip(a19[2],a19[4])] == [0,2,0,0]
    triples = list(product(range(5),repeat=3))
    fit11 = {tr for tr in triples if affine_value(a11,tr) in rows11}
    fit19 = {tr for tr in triples if affine_value(a19,tr) in strong19}
    loose19 = {tr for tr in triples if any(all(v == -1 or v == x for v,x in zip(row,affine_value(a19,tr)))
                                          for row in rows19)}
    assert len(fit11) == 15 and len(fit19) == 9 and fit19 == loose19 and not fit11 & fit19
    return {"source":"Jaswal, 25 September 2026, Lemma 3.11, Table 2, Table 5, (3.16)-(3.23)",
            "dyadic_degrees":dyadic_degrees(),
            "p11":out11,"p19":out19,"p19_exact":sorted(row_string(r) for r in strong19),
            "negative_control_componentwise_root_at_11":row_string(fake11),
            "generator_units_checked":len(GENERATORS)*(len(l11)+len(l19)),
            "direct_L11_rows":list(map(row_string,l11)),"direct_L19_rows":list(map(row_string,l19)),
            "affine_coefficients_constant_alpha_gamma_rho":{"11":a11,"19":a19},
            "source_model_control":source_model(rows11,rows19),
            "class_count":len(triples),"passing_11":len(fit11),"passing_19":len(fit19),
            "passing_both":len(fit11 & fit19)}


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
