"""Rebuild each image of the maximal ring in the coefficient lattice."""
import gzip
from collections import Counter
import itertools
import json
import math
from pathlib import Path
from sage.all import QQ, ZZ, PolynomialRing, matrix
HERE=Path(__file__).resolve().parent

def polynomial(variables,terms,modulus=None):
    cleaned={}
    for exponents,c in terms.items():
        c=int(c)
        if modulus is not None: c%=modulus
        if c: cleaned[tuple(map(int,exponents))]=c
    return {'variables':list(variables),'terms':[[list(e),cleaned[e]] for e in sorted(cleaned,reverse=True)]}


def polynomial_from_sage(poly,variables,indices,modulus=None):
    terms={tuple(int(exponents[i]) for i in indices):c for exponents,c in poly.dict().items()}
    return polynomial(variables,terms,modulus)


def valuation(value,p):
    value=abs(int(value))
    if value==0: return 'infinity'
    result=0
    while value%p==0: result+=1;value//=p
    return result


def periods(component,residual,derivatives,modulus):
    n=component['degree']; p=component['p']
    if modulus==p:
        active={i for e,c in residual['terms'] for i in range(n) if e[i]}
        return [p if i in active else 1 for i in range(n)]
    if p==3 and modulus==9:
        return [3 if not derivative['terms'] else 9 for derivative in derivatives]
    if p==2 and modulus==8: return [8]*n
    raise ValueError('undeclared modulus')


def basis_arithmetic(component):
    f,e=component['f'],component['e']; n=f*e
    B0=PolynomialRing(QQ,'u'); u=B0.gen()
    phi=B0(component['base_polynomial'])
    B=B0.quotient(phi,'ubar'); ubar=B.gen()
    S=PolynomialRing(B,'pi'); pi=S.gen()
    rel=S([B(row) for row in component['relative_polynomial']])
    O=S.quotient(rel,'pibar'); pibar=O.gen()
    basis=[O(ubar**i)*pibar**j for i,j in component['basis_exponents']]
    def vector(value):
        lifted=value.lift()
        return [int(lifted[j].lift()[i]) for i,j in component['basis_exponents']]
    tables=[]
    for left in basis:
        columns=[vector(left*right) for right in basis]
        tables.append([[columns[j][i] for j in range(n)] for i in range(n)])
    matrices=[matrix(ZZ,entry) for entry in tables]
    gram=matrix(ZZ,n,n,lambda i,j:(matrices[i]*matrices[j]).trace())
    disc=int(gram.det())
    exponent=valuation(disc,component['p'])
    if exponent!=component['discriminant_exponent']:
        raise ArithmeticError('basis discriminant mismatch '+component['id'])
    coeffvals=[]
    for row in component['relative_polynomial']:
        nonzero=[valuation(v,component['p']) for v in row if v]
        coeffvals.append(min(nonzero) if nonzero else 'infinity')
    return tables,[[int(v) for v in row] for row in gram.rows()],disc,exponent,coeffvals


def universal(component):
    n=component['degree']; f=component['f']
    names=['b'+str(i) for i in range(n)]+['T','u','pi']
    R=PolynomialRing(QQ,len(names),names=names)
    variables=R.gens(); bs=variables[:n]; T,u,pi=variables[n:]
    phi=sum(c*u**i for i,c in enumerate(component['base_polynomial']))
    rel=sum(sum(c*u**i for i,c in enumerate(row))*pi**j
            for j,row in enumerate(component['relative_polynomial']))
    alpha=sum(bs[k]*u**i*pi**j for k,(i,j) in enumerate(component['basis_exponents']))
    relative=rel.resultant(T-alpha,pi)
    absolute=phi.resultant(relative,u)
    if absolute.degree(T)!=n: raise ArithmeticError('norm degree')
    if any(c.denominator()!=1 for c in absolute.coefficients()):
        raise ArithmeticError('nonintegral characteristic polynomial')
    outnames=names[:n+1]; indices=range(n+1)
    allterms=polynomial_from_sage(absolute,outnames,indices)
    residual=polynomial_from_sage(absolute,outnames,indices,component['p'])
    derivatives=[polynomial_from_sage(absolute.derivative(b),outnames,indices,component['p']) for b in bs]
    C=PolynomialRing(ZZ,n,names=names[:n])
    coefficients=[]
    for texp in range(n-1,-1,-1):
        terms={tuple(int(v) for v in exps[:n]):ZZ(c) for exps,c in absolute.dict().items()
               if exps[n]==texp}
        coefficients.append(C(terms))
    return allterms,residual,derivatives,coefficients


def component_record(component,modulus):
    tables,gram,disc,exponent,coeffvals=basis_arithmetic(component)
    generic,residual,derivatives,coefficients=universal(component)
    per=periods(component,residual,derivatives,modulus)
    image=set()
    for coordinates in itertools.product(*(range(v) for v in per)):
        image.add(tuple(int(poly(*coordinates))%modulus for poly in coefficients))
    return {key:component[key] for key in ['id','p','e','f','degree']} | {
      'modulus':modulus,'coordinate_periods':per,'coordinate_count':math.prod(per),
      'conceptual_coordinate_count':modulus**component['degree'],
      'multiplication_matrices':tables,'trace_gram':gram,'basis_discriminant':disc,
      'discriminant_exponent':exponent,'relative_coefficient_valuations':coeffvals,
      'universal_charpoly':generic,'residual_charpoly':residual,
      'residual_coordinate_derivatives':derivatives,'image':[list(row) for row in sorted(image)]}


def product_polynomials(left,right,modulus):
    left=(1,)+tuple(left); right=(1,)+tuple(right)
    result=[0]*(len(left)+len(right)-1)
    for i,a in enumerate(left):
        for j,b in enumerate(right): result[i+j]+=a*b
    return tuple(v%modulus for v in result[1:])


def algebra_record(algebra,components,modulus):
    current={()}
    disc=1; exponent=0;rank=0
    for name in algebra['components']:
        component=components[name]
        current={product_polynomials(a,b,modulus) for a in current for b in component['image']}
        disc*=component['basis_discriminant'];exponent+=component['discriminant_exponent']
        rank+=component['degree']
    if rank!=7 or exponent!=algebra['discriminant_exponent']:
        raise ArithmeticError('algebra rank/discriminant mismatch')
    return {'id':algebra['id'],'p':algebra['p'],'modulus':modulus,
      'components':algebra['components'],'rank':rank,'conceptual_coordinate_count':modulus**rank,
      'product_basis_discriminant':disc,'discriminant_exponent':exponent,
      'image':[list(row) for row in sorted(current)]}


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    m=json.loads((HERE/'models.json').read_text()); params=json.load(gzip.open(HERE/'parameters.json.gz'))
    moduli={2:8,3:9,5:5,7:7}
    components={v['id']:component_record(v,moduli[v['p']]) for v in m['components']}
    algebras={v['id']:algebra_record(v,components,moduli[v['p']]) for v in m['algebras']}
    tables={v['id']:v for v in params['local_tables']}; groups={v['id']:v for v in m['groups']}
    assert set(tables)==set(groups) and len(algebras)==26
    for name,g in groups.items():
        algebra_ids=[v['id'] for v in m['algebras'] if (v['p'],v['discriminant_exponent'])==(g['p'],g['discriminant_exponent'])]
        assert set(algebra_ids)==set(g['algebras']) and tables[name]['modulus']==moduli[g['p']]
        image={tuple(x) for h in algebra_ids for x in algebras[h]['image']}; stored={tuple(x) for x in tables[name]['rows']}
        assert image<=stored, (name,len(image-stored)); ds=g['local_divisors']
        assert all(tables[name]['modulus']%d==0 for d in ds) and all(all(x%d==0 for x,d in zip(row,ds)) for row in image)
        print(name,'actual',len(image),'allowed',len(stored),flush=True)
    expected={''.join(map(str,exps)) for exps in itertools.product((2,4,6),(4,6),(5,7))}; assert {v['id'] for v in params['jobs']}==expected
    for j in params['jobs']:
        a,b,c=map(int,j['id']); ids=['p2e0',f'p3e{a}',f'p5e{b}',f'p7e{c}']; assert ids==j['groups'] and j['target_discriminant']==-3**a*5**b*7**c
        assert j['divisors']==[math.prod(groups[n]['local_divisors'][i] for n in ids) for i in range(7)]
        assert j['trace_coefficient_values']==[t for t in range(4) if not t%j['divisors'][0]]
    # Upper bound on an entire 96-norm block before narrowing a diagnostic count to int64.
    maxima={}
    for key in ('p5e4','p5e6','p7e5','p7e7'):
        c=Counter((row[0],row[6]) for row in tables[key]['rows'] if row[0]<=3);maxima[key]=max(c.values())
    assert maxima=={'p5e4':16,'p5e6':5,'p7e5':6,'p7e7':1}
    possibilities=math.prod(((1<<i)+34)//35 for i in (8,12,16,20,18))
    assert 192*16*6*possibilities==7313173218105753600<2**63
    print('All integral coefficient images, divisors, trace restrictions and twelve discriminants verified.')

if __name__=='__main__': main()
