"""Symbolic identities and exact uniform Newton polygon inequalities used in local-types.md."""
from sympy import I, Poly, diff, discriminant, expand, symbols
from fractions import Fraction
from math import comb
T,V,W,h,u,b,l=symbols('T V W h u b l'); phi=15*T**7-35*T**6+21*T**5;F=phi-h

def same(x,y): assert expand(x-y)==0,(x,y)

def coeff(f,k):return Poly(f,W).nth(k)

def hull(name,first,heights,vertices):
    # Heights A*r+B are affine. All inequalities are checked at the initial
    # parameter and on their linear coefficients. This covers unbounded r.
    def H(k,r):a,z=heights[k];return a*r+z
    def slope(a,b,r):return Fraction(H(b,r)-H(a,r),b-a)
    def bound(fn,strict):
        x,y=fn(first),fn(first+1);assert (x>0 if strict else x>=0) and y>=x,name
    for a,b,c in zip(vertices,vertices[1:],vertices[2:]):bound(lambda r:slope(b,c,r)-slope(a,b,r),True)
    for a,b in zip(vertices,vertices[1:]):
        for k in heights:
            if a<k<b:bound(lambda r:(H(k,r)-H(a,r))-(k-a)*slope(a,b,r),False)
    assert tuple(sorted(heights))[::len(heights)-1]==(vertices[0],vertices[-1]);


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    assert __debug__
    g=h*V**7-21*V**2+35*V-15
    same(diff(phi,T),105*T**4*(T-1)**2);same(-V**7*F.subs(T,1/V),g)
    same(V*diff(g,V)-7*g,105*(V-1)**2);same(F.subs(T,1+W),1-h+35*W**3+105*W**4+126*W**5+70*W**6+15*W**7)
    same(discriminant(F,T),-3**6*5**6*7**7*h**4*(h-1)**2)
    G=15*V**7-35*l*V**6+21*l**2*V**5-u;same(l**7*F.subs({T:V/l,h:u/l**7}),G);same(diff(G,V),105*V**4*(V-l)**2)
    G=15*l**2*V**7-35*l*V**6+21*V**5-u;same(F.subs({T:l*V,h:l**5*u})/l**5,G);same(diff(G,V),105*V**4*(l*V-1)**2)
    same(coeff(G.subs(V,b+W),5),21-210*l*b+315*l**2*b**2);same(coeff(G.subs(V,b+W),6),35*l*(-1+3*l*b));
    f=-u*V**7+21*V**2-105*V+135;same(V**7*F.subs({T:3/V,h:3**5*u})/3**5,f);same(7*f-V*diff(f,V),105*(V-3)**2)
    s=F.subs({T:1+l*V,h:1-l**3*u})/l**3;same(s,15*l**4*V**7+70*l**3*V**6+126*l**2*V**5+105*l*V**4+35*V**3+u);same(diff(s,V),105*V**2*(1+l*V)**4)
    same(g.subs(V,I),6+(35-h)*I);same(diff(g,V).subs(V,I),7*(5-h-6*I));same(F.subs(T,2),351+1-h);same(diff(F,T).subs(T,2),1680)
    assert [b**4*(b-1)**2%7 for b in range(2,7)]==[2,2,1,4,4]
    for p in (3,5,7):
        assert all(comb(p,j)%p==0 and comb(p,j)%(p*p) for j in range(1,p));assert min(p*p,4*p-2)>2*p
    # F9=F3[i], i^2=-1
    def mul(a,b):return ((a[0]*b[0]-a[1]*b[1])%3,(a[0]*b[1]+a[1]*b[0])%3)
    assert [mul((2,0),mul((2,e),(2,e))) for e in range(3)]==[(2,0),(0,2),(0,1)]
    for eta in (2,3,4):
        x=pow(eta,-1,5);assert ((x-1)**2*pow(eta*x**3,-1,5)-(1-eta)**2)%5==0
    assert {pow(a,2,7) for a in range(1,7)}=={1,2,4} and {pow(a,4,7) for a in range(1,7)}=={1,2,4}
    assert {pow(a,3,7)*j%7 for a in range(1,7) for j in (1,2,4)}==set(range(1,7))
    hull('7|X',1,{0:(5,0),5:(0,1),6:(0,1),7:(0,0)},[0,5,7]);hull('7|Y',1,{0:(3,0),3:(0,1),4:(0,1),5:(0,1),6:(0,1),7:(0,0)},[0,3,7]);
    hull('5|Y',1,{0:(3,0),3:(0,1),4:(0,1),5:(0,0),6:(0,1),7:(0,1)},[0,3,5,7]);hull('5|X negative cluster',1,{5:(0,0),6:(1,1),7:(2,1)},[5,7]);
    hull('5|Z',1,{0:(-7,0),5:(0,0),6:(0,1),7:(0,1)},[0,7]);hull('3|Z',1,{0:(-7,0),5:(0,1),6:(0,0),7:(0,1)},[0,7]);
    hull('9|X',2,{0:(5,0),5:(0,1),6:(0,0),7:(0,1)},[0,5,6,7]);hull('3|Y',1,{0:(3,0),3:(0,0),4:(0,1),5:(0,2),6:(0,0),7:(0,1)},[0,3,6,7]);
    for e in (3,5,7):hull('split normal form',2,{0:(1,0),**{j:(0,1) for j in range(1,e)},e:(0,0)},[0,1,e]);
    print('Local cover identities, residue labels and unbounded affine Newton polygon inequalities verified.')
if __name__=='__main__':main()
