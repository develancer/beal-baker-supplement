#!/usr/bin/env python3
"""Independent FP323 checker: exact integer modular and polynomial arithmetic.
No producer code or historical arithmetic engine is imported.
"""
import argparse
import copy
from fractions import Fraction
from functools import lru_cache
import gzip
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import sys
import time
import zlib
import subprocess

sys.set_int_max_str_digits(0)


class Invalid(ValueError):
    pass


def need(condition,message):
    if not condition:
        raise Invalid(message)


def integer(x,lower=None,upper=None):
    need(type(x) is int,"strict integer")
    need(lower is None or x >= lower,"integer lower bound")
    need(upper is None or x <= upper,"integer upper bound")
    return x


def same(a,b,path="$"):
    need(type(a) is type(b),path+": type")
    if type(b) is dict:
        need(set(a) == set(b),path+": keys")
        for k in b:
            same(a[k],b[k],path+"."+k)
    elif type(b) is list:
        need(len(a) == len(b),path+": length")
        for i,(x,y) in enumerate(zip(a,b)):
            same(x,y,path+"["+str(i)+"]")
    else:
        need(a == b,path+": value")


def keys(x,names):
    need(type(x) is dict and set(x) == set(names),"exact keys")


def qq(x):
    need(type(x) is list and len(x) == 2,"rational pair")
    a,b = integer(x[0]),integer(x[1],1)
    need(math.gcd(a,b) == 1,"reduced rational")
    return Fraction(a,b)


def kval(x):
    need(type(x) is list and len(x) == 2,"quadratic coefficient")
    return tuple(qq(c) for c in x)


ZERO = (Fraction(0),Fraction(0))
ONE = (Fraction(1),Fraction(0))


def kadd(a,b):
    return a[0]+b[0],a[1]+b[1]


def kmul(a,b):
    return a[0]*b[0]-7*a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def kinv(a):
    norm = a[0]*a[0]+7*a[1]*a[1]
    need(norm != 0,"nonzero quadratic denominator")
    return a[0]/norm,-a[1]/norm


def kpower(a,n):
    result = ONE
    for _ in range(n):
        result = kmul(result,a)
    return result


def kjson(a):
    return [[x.numerator,x.denominator] for x in a]


def prime(p):
    return type(p) is int and p >= 2 and all(p % d for d in range(2,math.isqrt(p)+1))


def valuation_integer(x,p):
    need(x != 0,"nonzero valuation")
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


@lru_cache(maxsize=None)
def delta_root(p,residue,exponent):
    need(prime(p) and exponent >= 1 and (residue*residue+7) % p == 0 and (2*residue) % p,"simple labelled root")
    root,modulus = residue,p
    for _ in range(1,exponent):
        correction = (-(root*root+7)//modulus*pow(2*root,-1,p)) % p
        root += correction*modulus
        modulus *= p
        need((root*root+7) % modulus == 0,"complete Hensel root identity")
    return root


def integral_numerator(a):
    denominator = math.lcm(a[0].denominator,a[1].denominator)
    return int(a[0]*denominator),int(a[1]*denominator),denominator


def kvaluation(a,p,root):
    if a == ZERO:
        return None
    u,v,D = integral_numerator(a)
    bound = valuation_integer(u*u+7*v*v,p)
    residue = (u+v*delta_root(p,root,bound+1)) % (p**(bound+1))
    need(residue != 0,"norm-certified own valuation")
    return valuation_integer(residue,p)-valuation_integer(D,p)


def kreduce(a,p,root,exponent):
    v = kvaluation(a,p,root)
    need(v is None or v >= 0,"own integral coefficient")
    u,w,D = integral_numerator(a)
    allowance = valuation_integer(D,p)
    extra = p**allowance
    numerator = (u+w*delta_root(p,root,exponent+allowance)) % (p**(exponent+allowance))
    need(numerator % extra == 0,"exact denominator cancellation")
    return numerator//extra*pow(D//extra,-1,p**exponent) % (p**exponent)


def monomials(degree):
    return [(a,b,degree-a-b) for a in range(degree+1) for b in range(degree+1-a)]


def mod_product(a,b,modulus):
    if not a:
        return []
    columns = list(zip(*b))
    return [[sum(x*y for x,y in zip(row,column)) % modulus for column in columns] for row in a]


def unit_rows(matrix,width,p,modulus,expected=None):
    """Complete unit-pivot normalization, retaining all pre-pivot entries."""
    need(all(len(row) == width for row in matrix),"complete rectangular matrix")
    rows = [[integer(x) % modulus for x in row] for row in matrix]
    pivots,units = [],[]
    for column in range(width):
        position = len(pivots)
        pivot = next((i for i in range(position,len(rows)) if rows[i][column] % p),None)
        if pivot is None:
            continue
        rows[position],rows[pivot] = rows[pivot],rows[position]
        unit = rows[position][column]
        units.append(unit)
        inverse = pow(unit,-1,modulus)
        rows[position] = [x*inverse % modulus for x in rows[position]]
        for i in range(len(rows)):
            if i != position:
                factor = rows[i][column]
                if factor:
                    rows[i] = [(x-factor*y) % modulus for x,y in zip(rows[i],rows[position])]
        pivots.append(column)
        if len(pivots) == len(rows):
            break
    rank = len(pivots)
    need(all(not any(row) for row in rows[rank:]),"nonzero nonunit residual: no certified rank lift")
    need(expected is None or rank == expected,"complete expected unit rank")
    basis = rows[:rank]
    need(all(basis[i][pivot] == int(i == j) for i in range(rank) for j,pivot in enumerate(pivots)),"whole identity pivot minor")
    return basis,pivots,units


def kernel_rows(matrix,width,p,modulus,rank=None):
    basis,pivots,units = unit_rows(matrix,width,p,modulus,rank)
    free = [j for j in range(width) if j not in pivots]
    kernel = []
    for column in free:
        row = [0]*width
        row[column] = 1
        for i,pivot in enumerate(pivots):
            row[pivot] = -basis[i][column] % modulus
        need(all(sum(a*b for a,b in zip(source,row)) % modulus == 0 for source in matrix),"full kernel identity")
        kernel.append(row)
    return kernel,basis,pivots,units


class Quotient:
    def __init__(self,curve,degree,p,modulus):
        self.degree,self.p,self.modulus = degree,p,modulus
        self.monomials = monomials(degree)
        self.index = {m:i for i,m in enumerate(self.monomials)}
        self.relation_monomials = monomials(degree-4)
        relations = []
        for shift in self.relation_monomials:
            row = [0]*len(self.monomials)
            for mono,c in curve.items():
                row[self.index[tuple(x+y for x,y in zip(shift,mono))]] = c % modulus
            relations.append(row)
        self.relations = relations
        self.normalized,self.pivots,self.units = unit_rows(relations,len(self.monomials),p,modulus,len(relations))
        self.free = [j for j in range(len(self.monomials)) if j not in self.pivots]
        self.basis_monomials = [self.monomials[j] for j in self.free]
        self.reduction = []
        for j in range(len(self.monomials)):
            row = [0]*len(self.monomials);row[j] = 1
            self.reduction.append(self.reduce_dense(row))

    def reduce_dense(self,row):
        need(len(row) == len(self.monomials),"entire homogeneous coordinates")
        work = list(row)
        for pivot,relation in zip(self.pivots,self.normalized):
            c = work[pivot]
            if c:
                work = [(x-c*y) % self.modulus for x,y in zip(work,relation)]
        return [work[j] % self.modulus for j in self.free]

    def reduce(self,poly):
        row = [0]*len(self.monomials)
        for m,c in poly.items():
            row[self.index[m]] = c % self.modulus
        return self.reduce_dense(row)


class ClassArithmetic:
    def __init__(self,curve,p,exponent):
        self.p,self.modulus = p,p**exponent
        self.quotients = {d:Quotient(curve,d,p,self.modulus) for d in (4,6,12)}
        q = self.quotients
        need([len(q[d].free) for d in (4,6,12)] == [14,22,46],"whole selected quotient dimensions")
        self.mu = [[list(q[12].reduction[q[12].index[tuple(x+y for x,y in zip(a,b))]]) for b in q[6].basis_monomials] for a in q[6].basis_monomials]
        self.sparse_mu = [[[(k,c) for k,c in enumerate(row) if c] for row in plane] for plane in self.mu]
        self.identity = [[int(i == j) for j in range(22)] for i in range(22)]

    def multiplication_matrix(self,a):
        need(len(a) == 22,"complete A6 element")
        result = [[0]*46 for _ in range(22)]
        for i,value in enumerate(a):
            if value:
                for j,row in enumerate(self.sparse_mu[i]):
                    for k,c in row:
                        result[j][k] += value*c
        return [[x % self.modulus for x in row] for row in result]

    def product(self,left,right,rank):
        rows = []
        for a in left:
            rows.extend(mod_product(right,self.multiplication_matrix(a),self.modulus))
        basis,pivots,units = unit_rows(rows,46,self.p,self.modulus,rank)
        return {"basis":basis,"pivots":pivots,"units":units,"row_count":len(rows)},rows

    def colon(self,multipliers,space,dimension):
        annihilator,_,_,_ = kernel_rows(space,46,self.p,self.modulus,len(space))
        constraints = []
        for value in multipliers:
            matrix = self.multiplication_matrix(value)
            for row in annihilator:
                constraints.append([sum(a*b for a,b in zip(v,row)) % self.modulus for v in matrix])
        kernel,basis,pivots,units = kernel_rows(constraints,22,self.p,self.modulus,22-dimension)
        return {"basis":kernel,"constraint_basis":basis,"pivots":pivots,"units":units,
                "row_count":len(constraints),"annihilator":annihilator},constraints

    def addflip(self,left,right):
        product,_ = self.product(left,right,30)
        small,_ = self.colon(self.identity,product["basis"],6)
        # Kernel normalization is the specified FREE-column identity convention.
        small_basis = small["basis"]
        section = small_basis[0]
        principal,_ = self.product([section],self.identity,22)
        output,_ = self.colon(small_basis,principal["basis"],14)
        final = output["basis"]
        return {"product":product,"small":small,"small_basis":small_basis,"section":section,
                "principal":principal,"output":output,"basis":final}


def signed_chain(multiplier):
    integer(multiplier,1)
    nodes = [{"id":0,"coefficient":0,"parents":None},{"id":1,"coefficient":1,"parents":None},
             {"id":2,"coefficient":-1,"parents":[1,0]}]
    accumulator,sign = 1,1
    for bit in bin(multiplier)[3:]:
        node = {"id":len(nodes),"coefficient":-2*nodes[accumulator]["coefficient"],"parents":[accumulator,accumulator]}
        nodes.append(node);accumulator=node["id"];sign=-sign
        if bit == "1":
            other = 2 if sign < 0 else 1
            node = {"id":len(nodes),"coefficient":-(nodes[accumulator]["coefficient"]+nodes[other]["coefficient"]),"parents":[accumulator,other]}
            nodes.append(node);accumulator=node["id"];sign=-sign
    if sign < 0:
        nodes.append({"id":len(nodes),"coefficient":-nodes[accumulator]["coefficient"],"parents":[accumulator,0]})
        accumulator = len(nodes)-1
    need(nodes[accumulator]["coefficient"] == multiplier,"exact positive final coefficient")
    for row in nodes[2:]:
        need(row["coefficient"] == -sum(nodes[j]["coefficient"] for j in row["parents"]),"every signed parent identity")
    return nodes,accumulator


PACKAGE = Path("artifacts/m2/t323-prime29-class-arithmetic-v1")
OLD_PACKAGE = Path("artifacts/m2/t322-paired-chabauty-certificate-lemma-v1")
INPUT_HASH = "ba8c968a7b48c485ebc59f784822d32ee656f022a23e7959c27941ec35232277"
CLASS_NAMES = ["P","R","v0","v1"]
POINT_NAMES = ["W"]+CLASS_NAMES


def normal_record(rows,width,p,modulus,rank=None):
    basis,pivots,_ = unit_rows(rows,width,p,modulus,rank)
    return {"source_nrows":len(rows),"ncols":width,"rank":len(basis),"pivots":pivots,"basis":basis}


def product_record(record):
    return {"source_nrows":record["row_count"],"ncols":46,"rank":len(record["basis"]),
            "pivots":record["pivots"],"basis":record["basis"]}


def colon_records(record):
    pivots = record["pivots"]
    free = [j for j in range(22) if j not in pivots]
    constraint = {"source_nrows":record["row_count"],"ncols":22,"rank":len(pivots),
                  "pivots":pivots,"basis":record["constraint_basis"]}
    kernel = {"source_nrows":len(free),"ncols":22,"rank":len(free),
              "pivots":free,"basis":record["basis"]}
    return constraint,kernel


def evaluation_kernel(point,engine):
    p,M = engine.p,engine.modulus
    values = [math.prod(pow(x,a,M) for x,a in zip(point,m)) % M for m in engine.quotients[6].basis_monomials]
    kernel,_,pivots,_ = kernel_rows([values],22,p,M,1)
    free = [j for j in range(22) if j not in pivots]
    return {"source_nrows":21,"ncols":22,"rank":21,"pivots":free,"basis":kernel}


def polynomial_product(a,b,modulus=None):
    result = {}
    for m,c in a.items():
        for n,d in b.items():
            key = tuple(x+y for x,y in zip(m,n))
            result[key] = result.get(key,0)+c*d
    if modulus is not None:
        result = {m:c % modulus for m,c in result.items()}
    return {m:c for m,c in result.items() if c}


def zero_space(engine,ell):
    lin = {tuple(int(i == j) for i in range(3)):c for j,c in enumerate(ell) if c}
    square = polynomial_product(lin,lin,engine.modulus)
    rows = []
    for m in engine.quotients[4].basis_monomials:
        rows.append(engine.quotients[6].reduce({tuple(x+y for x,y in zip(m,n)):c for n,c in square.items()}))
    return normal_record(rows,22,engine.p,engine.modulus,14)


def embedding(engine,w0,point,W):
    up,uw = evaluation_kernel(point,engine),evaluation_kernel(W,engine)
    prod,_ = engine.product(w0["basis"],up["basis"],37)
    colon,_ = engine.colon(uw["basis"],prod["basis"],14)
    constraints,output = colon_records(colon)
    return {"U_P":up,"U_W":uw,"product":product_record(prod),"constraints":constraints,"output":output}


def addflip_record(engine,left,right,node):
    r = engine.addflip(left,right)
    constraints,small = colon_records(r["small"])
    outconstraints,out = colon_records(r["output"])
    return {"id":node["id"],"left":node["parents"][0],"right":node["parents"][1],
            "coefficient":node["coefficient"],"product":product_record(r["product"]),
            "sum_constraints":constraints,"sum":small,"section":r["section"],
            "section_product":product_record(r["principal"]),
            "output_constraints":outconstraints,"output":out}


def residue_equality(engine,left,zero):
    p = engine.p
    left = [[x % p for x in row] for row in left]
    zero = [[x % p for x in row] for row in zero]
    need(engine.modulus == p,"equality is ONLY a residue-field predicate")
    section = left[0]
    need(any(section),"primitive terminal section remains nonzero")
    prod,_ = engine.product([section],zero,14)
    colon,_ = engine.colon(left,prod["basis"],1)
    constraints,kernel = colon_records(colon)
    return {"prime":p,"section":section,"product":product_record(prod),"constraints":constraints,"kernel":kernel}


def chain_record(engine,residue_engine,w0,initial,multiplier):
    plan,terminal = signed_chain(multiplier)
    bases = {0:w0["basis"],1:initial["basis"]}
    rows = []
    for node in plan[2:]:
        left,right = node["parents"]
        record = addflip_record(engine,bases[left],bases[right],node)
        bases[node["id"]] = record["output"]["basis"]
        rows.append(record)
    return {"nodes":rows,"terminal":terminal,
            "equality":residue_equality(residue_engine,bases[terminal],bases[0])}


def kpoint(value):
    need(type(value) is list and len(value) == 3,"whole projective point")
    return [kval(x) for x in value]


def kevaluate(poly,point):
    result = ZERO
    for m,c in poly.items():
        term = c
        for x,e in zip(point,m):
            term = kmul(term,kpower(x,e))
        result = kadd(result,term)
    return result


def reduce_point(point,p,root,exponent):
    D = math.lcm(*(x.denominator for a in point for x in a))
    e = valuation_integer(D,p)
    need(point[0] == ONE,"selected original point X is exactly one")
    modulus = p**(exponent+e)
    delta = delta_root(p,root,exponent+e)
    raw = [(int(D*a)+int(D*b)*delta) % modulus for a,b in point]
    common = min(valuation_integer(x,p) if x else exponent+e for x in raw)
    need(common <= e,"clearing denominator protects all requested digits")
    M = p**exponent
    primitive = [(x//(p**common)) % M for x in raw]
    pivot = next((j for j,x in enumerate(primitive) if x % p),None)
    need(pivot is not None,"primitive own point")
    inverse = pow(primitive[pivot],-1,M)
    normalized = [x*inverse % M for x in primitive]
    return normalized,{"denominator":D,"extra_precision":e,"delta_lift":delta,"raw":raw,
                       "common_valuation":common,"pivot":pivot}


def modular_value(curve,point,modulus):
    return sum(c*math.prod(pow(x,a,modulus) for x,a in zip(point,m)) for m,c in curve.items()) % modulus


def source_geometry(sources,model):
    integral = sources["good_models"]["core"]["integral_models"][model]
    source = sources["curve"]["models"][model]
    need(integral["index"] == source["index"] == model,"same original model index")
    scale = qq(integral["scale"])
    need(scale > 0 and scale == Fraction(integer(integral["clearing_denominator"],1),integer(integral["content"],1)),"exact integral model scaling")
    rawcurve = {}
    for row in source["equation"]:
        need(type(row) is list and len(row) == 4,"original quartic coefficient")
        m = tuple(integer(x,0,4) for x in row[:3]);need(sum(m) == 4 and m not in rawcurve,"quartic monomial uniqueness")
        rawcurve[m] = kval(row[3])
    curve = {}
    need(len(integral["equation"]) == 15,"all integral quartic coefficients")
    for m,row in zip(monomials(4),integral["equation"]):
        need(type(row) is list and len(row) == 5 and tuple(row[:3]) == m,"canonical integral equation order")
        c = Fraction(integer(row[3])),Fraction(integer(row[4]))
        need(c == tuple(scale*x for x in rawcurve.get(m,ZERO)),"whole original-to-integral coefficient identity")
        curve[m] = c
    point_source = sources["points"]["models"][model]
    points = {"W":kpoint(sources["W"]["models"][model]["point"]),
              "P":kpoint(point_source["known_points"][0]["point"]),
              "R":kpoint(point_source["R"]["point"]),
              "v0":kpoint(point_source["infinity7"][0]["point"]),
              "v1":kpoint(point_source["infinity7"][1]["point"])}
    for point in points.values():
        need(point[0] == ONE and kevaluate(curve,point) == ZERO,"exact original point membership and chart")
    return curve,points


def label_record(sources,model,root,p,exponent,multiplier,checkpoint=None):
    exact_curve,exact_points = source_geometry(sources,model)
    modulus,delta = p**exponent,delta_root(p,root,exponent)
    curve = {m:kreduce(c,p,root,exponent) for m,c in exact_curve.items()}
    points,lifts = {},{}
    for name in POINT_NAMES:
        points[name],lifts[name] = reduce_point(exact_points[name],p,root,exponent)
        need(modular_value(curve,points[name],modulus) == 0,"complete modular curve membership")
    pivot = next(j for j,x in enumerate(points["W"]) if x % p)
    need(points["W"][pivot] == 1,"first unit W coordinate normalized")
    second = next(j for j in range(3) if j != pivot)
    ell = [0,0,0];ell[second] = 1;ell[pivot] = -points["W"][second] % modulus
    need(sum(a*b for a,b in zip(ell,points["W"])) % modulus == 0,"own line through W")
    engine = ClassArithmetic(curve,p,exponent)
    residual = ClassArithmetic({m:c % p for m,c in curve.items()},p,1)
    for degree in (4,6,12):
        need(engine.quotients[degree].free == residual.quotients[degree].free,"same integral and residue quotient coordinates")
    quotients = {}
    for degree,q in engine.quotients.items():
        quotients[str(degree)] = {"degree":degree,"monomials":[list(m) for m in q.monomials],
            "relations":normal_record(q.relations,len(q.monomials),p,modulus,len(q.relations)),"free_columns":q.free}
    w0 = zero_space(engine,ell)
    embeddings,chains = {},{}
    for name in CLASS_NAMES:
        embeddings[name] = embedding(engine,w0,points[name],points["W"])
        chains[name] = chain_record(engine,residual,w0,embeddings[name]["output"],multiplier)
        if checkpoint:
            checkpoint(model,root,name,{"embedding":embeddings[name],"chain":chains[name]})
        print("completed model=%d root=%d class=%s" % (model,root,name),flush=True)
    return {"model":model,"root":root,"delta_lift":delta,"modulus":modulus,
        "curve":[list(m)+[curve[m]] for m in monomials(4)],"points":points,"point_lifts":lifts,"ell":ell,
        "quotients":quotients,"mu":engine.mu,"w0":w0,"embeddings":embeddings,"chains":chains}


def conjugation_records(sources,records):
    curves,points = zip(*(source_geometry(sources,i) for i in (0,1)))
    need(all(curves[1][m] == (c[0],-c[1]) for m,c in curves[0].items()),"whole exact source conjugate curves")
    permutation = []
    for name in CLASS_NAMES:
        target = [(a,-b) for a,b in points[0][name]]
        matches = [j for j,n in enumerate(CLASS_NAMES) if points[1][n] == target]
        need(len(matches) == 1,"unique literal conjugate class label")
        permutation.append(matches[0])
    need(sorted(permutation) == list(range(4)),"whole four-class permutation")
    need(points[1]["W"] == [(a,-b) for a,b in points[0]["W"]],"own W conjugacy")
    lookup = {(r["model"],r["root"]):r for r in records}
    result = []
    for lkey,rkey in (((0,14),(1,15)),((0,15),(1,14))):
        left,right = lookup[lkey],lookup[rkey]
        for key in ("modulus","curve","ell","quotients","mu","w0"):
            same(left[key],right[key],"conjugation."+key)
        for name,target in [("W","W")]+[(n,CLASS_NAMES[permutation[j]]) for j,n in enumerate(CLASS_NAMES)]:
            same(left["points"][name],right["points"][target],"conjugate point")
            for key in ("denominator","extra_precision","raw","common_valuation","pivot"):
                same(left["point_lifts"][name][key],right["point_lifts"][target][key],"conjugate point lift")
            extra = left["point_lifts"][name]["extra_precision"]
            need((left["point_lifts"][name]["delta_lift"]+right["point_lifts"][target]["delta_lift"]) % (left["modulus"]*29**extra) == 0,"extended labelled root conjugation")
            if name != "W":
                for key in ("embeddings","chains"):
                    same(left[key][name],right[key][target],"complete conjugate "+key)
        need((left["delta_lift"]+right["delta_lift"]) % left["modulus"] == 0,"opposite labelled delta roots")
        result.append({"left":list(lkey),"right":list(rkey),"class_permutation":permutation,"equal":True})
    return result


def reconstruct(context,mode,checkpoint=None):
    need(mode in ("pilot","full"),"trusted explicit mode")
    fixed = context["input"]
    labels = fixed["pilot_labels"] if mode == "pilot" else fixed["labels"]
    records = [label_record(context["sources"],model,root,fixed["prime"],fixed["exponent"],fixed["multiplier"],checkpoint) for model,root in labels]
    return {"schema":"t323-km-certificate-v1","mode":mode,"prime":fixed["prime"],
        "exponent":fixed["exponent"],"multiplier":fixed["multiplier"],"labels":records,
        "conjugation":[] if mode == "pilot" else conjugation_records(context["sources"],records)}


def pilot_projection(certificate):
    need(certificate["mode"] == "full" and [(r["model"],r["root"]) for r in certificate["labels"]] == [(0,14),(0,15),(1,14),(1,15)],"whole full projection scope")
    result = copy.deepcopy(certificate)
    result["mode"],result["labels"],result["conjugation"] = "pilot",result["labels"][:1],[]
    return result


def canonical(obj):
    return (json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=True,allow_nan=False)+"\n").encode("utf-8")


def no_duplicates(pairs):
    result = {}
    for key,value in pairs:
        need(key not in result,"duplicate JSON key")
        result[key] = value
    return result


def parse_json(raw):
    def bad(x):
        raise Invalid("nonintegral JSON scalar "+x)
    return json.loads(raw.decode("utf-8"),object_pairs_hook=no_duplicates,parse_float=bad,parse_constant=bad)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def path_inside(root,name):
    need(type(name) is str and not Path(name).is_absolute(),"relative recorded path")
    path = (root/name).resolve()
    need(path.is_relative_to(root),"bound path within repository")
    return path


def check_binding(root,record,parse=False):
    keys(record,["path","bytes","sha256"])
    integer(record["bytes"],0)
    need(type(record["sha256"]) is str and len(record["sha256"]) == 64,"SHA256 encoding")
    raw = path_inside(root,record["path"]).read_bytes()
    need(len(raw) == record["bytes"] and digest(raw) == record["sha256"],"whole source byte binding: "+record["path"])
    return parse_json(raw) if parse else None


def validate_sources(sources):
    schemas = {"curve":"t239-genus3-model-v1","W":"t241-infinity-basepoints-v1",
               "good_models":"t243-certified-jacobian-reductions-v1","points":"t253-remaining-boundary-points-v1",
               "classes":"t254-boundary-subgroup-images-v1"}
    need(set(sources) == set(schemas),"all five whole accepted sources")
    for key,schema in schemas.items():
        need(sources[key]["schema"] == schema,"exact source schema "+key)
    same(sources["classes"]["class_labels"],["P-W","R-W","v0-W","v1-W"])
    for model in (0,1):
        for key in ("curve","W","points","classes"):
            need(len(sources[key]["models"]) == 2 and integer(sources[key]["models"][model]["index"],0,1) == model,"source model coverage")
        raw = sources["points"]["models"][model]
        need(len(raw["known_points"]) == 2 and len(raw["infinity7"]) == 2,"complete actual point lists")
        same([r["label"] for r in raw["known_points"]],["P","W"])
        W = sources["W"]["models"][model]["point"]
        same(W,raw["known_points"][1]["point"])
        bound = sources["classes"]["models"][model]
        same(W,bound["base"]["point"])
        values = [raw["known_points"][0]["point"],raw["R"]["point"]]+[r["point"] for r in raw["infinity7"]]
        need(len(bound["classes"]) == 4,"all four actual class records")
        for j,(point,record) in enumerate(zip(values,bound["classes"])):
            need(integer(record["class_index"],0,3) == j,"original class index")
            same(point,record["point"])
        for point in [W]+values:
            kpoint(point)  # Encoding only; metadata does not evaluate points.
        integral = sources["good_models"]["core"]["integral_models"]
        need(len(integral) == 2 and integral[model]["index"] == model,"two entire integral model records")


def load_inputs(input_path):
    """Metadata only: hashes, complete ledgers and source associations; no geometry."""
    input_path = Path(input_path).resolve()
    root = input_path.parents[3]
    raw = input_path.read_bytes()
    need(digest(raw) == INPUT_HASH,"fixed selected input bytes")
    fixed = parse_json(raw)
    need(fixed["schema"] == "t323-km-input-v1","selected input schema")
    for key,value in (("prime",29),("exponent",8),("multiplier",39069),("task_id",323),("attempt_id",282)):
        same(fixed[key],value)
    same(fixed["labels"],[[0,14],[0,15],[1,14],[1,15]])
    same(fixed["pilot_labels"],[[0,14]]);same(fixed["class_labels"],CLASS_NAMES)
    claims = check_binding(root,fixed["accepted_inputs"],True)
    pins = check_binding(root,fixed["input_pins"],True)
    need(type(claims) is list and type(pins) is list,"complete ledger and inventory")
    inventory = {}
    for record in pins:
        need(record["path"] not in inventory,"unique pin path")
        check_binding(root,record)
        inventory[record["path"]] = record
    required = [str(OLD_PACKAGE/name) for name in ("accepted-inputs.json","input-pins.json","manifest.json","final-review.md","statement-e1.txt","scope-e1.txt","SHA256SUMS")]
    need(all(path in inventory for path in required),"complete preceding closure bindings")
    old_claims = check_binding(root,inventory[str(OLD_PACKAGE/"accepted-inputs.json")],True)
    old_pins = check_binding(root,inventory[str(OLD_PACKAGE/"input-pins.json")],True)
    need(len(claims) == len(old_claims)+1,"entire old premises plus new C421")
    same(claims[:-1],old_claims)
    for record in old_pins:
        need(record["path"] in inventory,"retained inherited pin")
        same(inventory[record["path"]],record)
    need(len({integer(c["id"]) for c in claims}) == len(claims),"unique whole claim IDs")
    last = claims[-1]
    need(last["id"] == 421 and last["evidence_level"] == "E1","whole C421 premise")
    for field,name in (("statement","statement-e1.txt"),("scope","scope-e1.txt")):
        need(last[field].strip() == path_inside(root,str(OLD_PACKAGE/name)).read_text().strip(),"whole accepted C421 "+field)
    sources = {}
    for name,record in fixed["source_files"].items():
        # The immutable input directly binds each WHOLE source even if redundant
        # inventory membership is absent; listed bindings are additionally checked.
        if record["path"] in inventory:
            same(record,inventory[record["path"]])
        sources[name] = check_binding(root,record,True)
    validate_sources(sources)
    return {"input":fixed,"input_sha256":digest(raw),"sources":sources,"root":root,
            "premise_count":len(claims),"pin_count":len(pins)}


def write_json(path,obj):
    Path(path).write_bytes(canonical(obj))


def write_compressed(path,obj):
    raw = canonical(obj)
    packed = gzip.compress(raw,mtime=0)
    Path(path).write_bytes(packed)
    return {"payload_bytes":len(raw),"payload_sha256":digest(raw),"compressed_bytes":len(packed),"compressed_sha256":digest(packed)}


def read_certificate(path):
    packed = Path(path).read_bytes()
    decoder = zlib.decompressobj(16+zlib.MAX_WBITS)
    raw = decoder.decompress(packed)+decoder.flush()
    need(decoder.eof and not decoder.unused_data and not decoder.unconsumed_tail,"one complete gzip stream")
    obj = parse_json(raw)
    need(canonical(obj) == raw,"whole canonical JSON bytes")
    return obj,raw


def compare_certificate(path,expected):
    received,raw = read_certificate(path)
    same(received,expected)
    need(raw == canonical(expected),"entire canonical payload equality")


def compare_after_persist(expected,candidate,out,pilot=None):
    bindings = write_compressed(out/"independent-certificate.json.gz",expected)
    # No candidate byte has been opened by the reconstruction or caller.
    compare_certificate(candidate,expected)
    if expected["mode"] == "full":
        need(pilot is not None,"full verification requires entire external pilot")
        projection = pilot_projection(expected)
        write_compressed(out/"pilot-projection.json.gz",projection)
        compare_certificate(pilot,projection)
    write_compressed(out/"certificate.json.gz",expected)
    return bindings


def reference_tensor(curve,engine):
    """Slow dictionary-convolution polynomial reduction, independent of μ lookup."""
    M = engine.modulus
    q6,q12 = engine.quotients[6],engine.quotients[12]
    relation = [{m:c for m,c in zip(q12.monomials,row) if c} for row in q12.normalized]
    pivots = [q12.monomials[j] for j in q12.pivots]
    def reduce(poly):
        poly = dict(poly)
        for mono,row in zip(pivots,relation):
            scalar = poly.get(mono,0) % M
            for m,c in row.items():
                poly[m] = (poly.get(m,0)-scalar*c) % M
        need(all(poly.get(m,0) % M == 0 for m in pivots),"reference eliminates every relation pivot")
        return [poly.get(m,0) % M for m in q12.basis_monomials]
    return [[reduce(polynomial_product({a:1},{b:1},M)) for b in q6.basis_monomials] for a in q6.basis_monomials]


SAGE_REFERENCE = r'''import json,sys
from sage.all import GF,PolynomialRing,matrix,vector
p=5;F=GF(p);R=PolynomialRing(F,names=('X','Y','Z'));X,Y,Z=R.gens()
H=X**3*Z+Y**4+Y*Z**3
def mons(d): return [(a,b,d-a-b) for a in range(d+1) for b in range(d+1-a)]
def term(m): return X**m[0]*Y**m[1]*Z**m[2]
def basis(A,n):
 A=matrix(F,A) if A else matrix(F,0,n)
 E=A.echelon_form();return E[:A.rank(),:]
def null(A,n):
 A=basis(A,n);ps=list(A.pivots());fs=[j for j in range(n) if j not in ps];ans=[]
 for j in fs:
  r=[F(0)]*n;r[j]=F(1)
  for i,k in enumerate(ps):r[k]=-A[i,j]
  ans.append(r)
 return matrix(F,ans) if ans else matrix(F,0,n)
Q={}
for d in (4,6,12):
 ms=mons(d);rows=[[((term(m)*H)).monomial_coefficient(term(n)) for n in ms] for m in mons(d-4)]
 rel=basis(rows,len(ms));ps=list(rel.pivots());fs=[j for j in range(len(ms)) if j not in ps]
 Q[d]=(ms,rel,ps,fs)
def reduce(h,d):
 ms,rel,ps,fs=Q[d];v=vector(F,[h.monomial_coefficient(term(m)) for m in ms])
 for i,j in enumerate(ps):v-=v[j]*rel.row(i)
 return vector(F,[v[j] for j in fs])
def pol(v,d):
 ms,rel,ps,fs=Q[d];return sum((c*term(ms[j]) for c,j in zip(v,fs)),R.zero())
E=matrix.identity(F,22)
mu=[[reduce(pol(E.row(i),6)*pol(E.row(j),6),12) for j in range(22)] for i in range(22)]
def product(A,B):return basis([reduce(pol(a,6)*pol(b,6),12) for a in A.rows() for b in B.rows()],46)
def colon(A,B):
 K=null(B,46);rows=[]
 for e in A.rows():
  T=matrix(F,[reduce(pol(s,6)*pol(e,6),12) for s in E.rows()])
  rows+=list((K*T.transpose()).rows())
 return null(rows,22)
def ev(P):return null([[term(Q[6][0][j])(*P) for j in Q[6][3]]],22)
W=[1,0,0];P=[0,0,1]
w0=basis([reduce(Y**2*term(Q[4][0][j]),6) for j in Q[4][3]],22)
emb=colon(ev(W),product(w0,ev(P)))
def af(A,B):
 prod=product(A,B);small=colon(E,prod);sec=matrix(F,[small.row(0)]);pr=product(sec,E);out=colon(small,pr)
 return {'product':prod,'small':small,'section_product':pr,'output':out}
neg=af(emb,w0);double=af(emb,emb);triple=af(double['output'],neg['output'])
def data(x):
 if isinstance(x,dict):return {k:data(v) for k,v in x.items()}
 if isinstance(x,list):return [data(v) for v in x]
 if hasattr(x,'rows'):return [[int(c) for c in row] for row in x.rows()]
 return [int(c) for c in x]
out={'mu':data(mu),'w0':data(w0),'embedding':data(emb),'negative':data(neg),'double':data(double),'triple':data(triple)}
open(sys.argv[1],'w').write(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n')
'''


def self_test(out):
    checks = []
    def positive(name,predicate=True):
        need(predicate,"generic positive "+name)
        checks.append({"name":name,"kind":"positive","passed":True})
    def rejects(name,fn):
        try:
            fn()
        except (Invalid,ValueError,TypeError,KeyError,IndexError):
            checks.append({"name":name,"kind":"negative","passed":True})
            return
        raise Invalid("generic mutation was accepted: "+name)
    try:
        # Tiny exact ring checks precede the larger polynomial prototype.
        for p in (5,7):
            M=p**2
            kernel,rows,pivots,_=kernel_rows([[1,1]],2,p,M,1)
            need(kernel == [[M-1,1]] and pivots == [0],"kernel is free-column normalized")
            positive("free-column kernel mod"+str(M))
            basis,pivots,_=unit_rows([[p,1],[0,0]],2,p,M,1)
            need(basis == [[p,1]] and pivots == [1],"pre-pivot nonunit retained")
            positive("nonzero pre-pivot multiple mod"+str(M))
            rejects("nonunit residual diag(1,p) mod"+str(M),lambda p=p,M=M:unit_rows([[1,0],[0,p]],2,p,M,1))
            rejects("nonunit pivot mod"+str(M),lambda p=p,M=M:kernel_rows([[p]],1,p,M,1))
        for value in (1,2,3,4,5,19,71):
            plan,terminal=signed_chain(value)
            need(plan[terminal]["coefficient"] == value and plan[2]["coefficient"] == -1,"signed chain reference")
        positive("positive chain, explicit negative input, zero fixed node and parent signs")
        rejects("zero scalar not in positive chain domain",lambda:signed_chain(0))
        rejects("negative scalar not in positive chain domain",lambda:signed_chain(-3))
        rejects("boolean scalar",lambda:signed_chain(True))
        for p,r in ((11,2),(11,9)):
            d=delta_root(p,r,4)
            need((d*d+7) % p**4 == 0 and d % p == r,"own unrelated root lift")
            zero=kreduce(ZERO,p,r,3);need(zero == 0,"exact zero reduction")
            x=(Fraction(-r),Fraction(1))
            v=kvaluation(x,p,r);need(v >= 1,"own cancellation")
            y=(x[0]/p,x[1]/p)
            need(kreduce(y,p,r,3)*p % p**3 == kreduce(x,p,r,3),"signed denominator cancellation")
            point=[ONE,y,ZERO]
            reduced,proof=reduce_point(point,p,r,3)
            need(proof["denominator"] == p and proof["extra_precision"] == 1 and reduced[0] == 1,"point denominator witnesses")
        positive("norm-bounded labelled lifts, zero, signed cancellation and point denominators")
        rejects("nonintegral own scalar",lambda:kreduce((Fraction(1,11),Fraction(0)),11,2,3))
        rejects("noncanonical QQ",lambda:qq([2,2]))
        rejects("bool rational",lambda:qq([True,1]))
        rejects("nonsimple/nonroot label",lambda:delta_root(11,1,3))
        curve={(3,0,1):1,(0,4,0):1,(0,1,3):1}
        p=5;engine=ClassArithmetic(curve,p,2);field=ClassArithmetic(curve,p,1)
        # Smoothness is an elementary hand reference: HX=3X²Z. HX=0
        # forces X=0 or Z=0; H=0 then the other partial is nonzero.
        for X in range(p):
            for Y in range(p):
                for Z in range(p):
                    if (X,Y,Z)!=(0,0,0) and modular_value(curve,[X,Y,Z],p)==0:
                        need(any(v%p for v in (3*X*X*Z,4*Y**3+Z**3,X**3+3*Y*Z*Z)),"toy smoothness hand/reference")
        positive("unrelated smooth quartic over F5 with multiplicity-three line divisor")
        same(engine.mu,reference_tensor(curve,engine))
        # Bilinear product on unrelated dense vectors versus slow convolution.
        a=[(3*i+2)%25 for i in range(22)];b=[(i*i+7)%25 for i in range(22)]
        pa={m:c for m,c in zip(engine.quotients[6].basis_monomials,a)}
        pb={m:c for m,c in zip(engine.quotients[6].basis_monomials,b)}
        slow=engine.quotients[12].reduce(polynomial_product(pa,pb,25))
        fast=mod_product([b],engine.multiplication_matrix(a),25)[0]
        same(slow,fast);positive("all484 tensor products and dense polynomial convolution reference")
        W,P=[1,0,0],[0,0,1];ell=[0,1,0]
        w0=zero_space(engine,ell)
        ep=embedding(engine,w0,P,W)
        ew=embedding(engine,w0,W,W)
        zero_normal=normal_record(ew["output"]["basis"],22,p,25,14)
        same(zero_normal["basis"],w0["basis"])
        positive("P=W embedding, including coincident divisor multiplicities")
        neg=engine.addflip(ep["output"]["basis"],w0["basis"])
        inverse=engine.addflip(ep["output"]["basis"],neg["basis"])
        residue_equality(field,inverse["basis"],w0["basis"])
        residue_equality(field,ew["output"]["basis"],w0["basis"])
        positive("explicit zero and input plus inverse identities")
        chain=chain_record(engine,field,w0,ep["output"],3)
        # div(Y/Z)=3P-3W on this smooth toy, hence this is a hand-derived
        # 3-torsion reference, including every actual addflip rank and constraint.
        positive("complete lifted 3-chain agrees with exact div(Y/Z)=3(P-W)")
        rejects("residue equality never evaluated over Z/25",lambda:residue_equality(engine,w0["basis"],w0["basis"]))
        rejects("nonzero input fails zero-class test",lambda:residue_equality(field,ep["output"]["basis"],w0["basis"]))
        badpoint=[1,1,1]
        rejects("changed point curve membership",lambda:need(modular_value(curve,badpoint,25)==0,"point not on curve"))
        # Independent Sage finite-field polynomial and linear algebra reference.
        reference_dir=out/"sage-reference";reference_dir.mkdir()
        source=reference_dir/"reference.py";source.write_text(SAGE_REFERENCE)
        destination=reference_dir/"result.json"
        sage=Path(".tools/mamba-root/envs/beal-sage/bin/python").resolve()
        need(sage.exists(),"installed exact Sage reference interpreter")
        command=[str(sage),"-I","-B",str(source.resolve()),str(destination.resolve())]
        write_json(reference_dir/"command.json",{"argv":command,"cwd":os.getcwd(),"independent_reference":True})
        started=time.monotonic()
        run=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=240)
        (reference_dir/"stdout.txt").write_bytes(run.stdout);(reference_dir/"stderr.txt").write_bytes(run.stderr)
        write_json(reference_dir/"execution.json",{"returncode":run.returncode,"elapsed_seconds":time.monotonic()-started,"source_sha256":digest(source.read_bytes())})
        need(run.returncode==0,"independent Sage reference completed")
        reference=parse_json(destination.read_bytes())
        fw0=zero_space(field,ell);fep=embedding(field,fw0,P,W)
        fneg=field.addflip(fep["output"]["basis"],fw0["basis"])
        fdouble=field.addflip(fep["output"]["basis"],fep["output"]["basis"])
        ftriple=field.addflip(fdouble["basis"],fneg["basis"])
        same(reference["mu"],field.mu);same(reference["w0"],fw0["basis"]);same(reference["embedding"],fep["output"]["basis"])
        for name,r in (("negative",fneg),("double",fdouble),("triple",ftriple)):
            for key,value in (("product",r["product"]["basis"]),("small",r["small"]["basis"]),("section_product",r["principal"]["basis"]),("output",r["basis"])):
                same(reference[name][key],value)
        positive("independent installed Sage exact-field quotient/embedding/negative/double/triple KM reference")
        # Whole finite schema fixture; every record contains the full genuine
        # unrelated toy matrices. Four labels/classes test serialization scope.
        quotient_records={}
        for d,q in engine.quotients.items():
            quotient_records[str(d)]={"degree":d,"monomials":[list(m) for m in q.monomials],"relations":normal_record(q.relations,len(q.monomials),5,25,len(q.relations)),"free_columns":q.free}
        sample={"model":0,"root":14,"delta_lift":2,"modulus":25,
            "curve":[list(m)+[curve.get(m,0)] for m in monomials(4)],
            "points":{n:list(P if n!='W' else W) for n in POINT_NAMES},
            "point_lifts":{n:{"denominator":1,"extra_precision":0,"delta_lift":2,"raw":list(P if n!='W' else W),"common_valuation":0,"pivot":2 if n!='W' else 0} for n in POINT_NAMES},
            "ell":ell,"quotients":quotient_records,"mu":engine.mu,"w0":w0,
            "embeddings":{n:copy.deepcopy(ep) for n in CLASS_NAMES},"chains":{n:copy.deepcopy(chain) for n in CLASS_NAMES}}
        expected={"schema":"t323-km-certificate-v1","mode":"full","prime":5,"exponent":2,"multiplier":3,"labels":[],"conjugation":[]}
        for model,root in ((0,14),(0,15),(1,14),(1,15)):
            r=copy.deepcopy(sample);r["model"],r["root"]=model,root;expected["labels"].append(r)
        for a,b in (([0,14],[1,15]),([0,15],[1,14])):
            expected["conjugation"].append({"left":a,"right":b,"class_permutation":[0,1,2,3],"equal":True})
        fixture=out/"fixture-full.json.gz";write_compressed(fixture,expected)
        pilot=out/"fixture-pilot.json.gz";write_compressed(pilot,pilot_projection(expected))
        checked=out/"whole-positive";checked.mkdir()
        compare_after_persist(expected,fixture,checked,pilot)
        positive("entire typed canonical payload and full pilot projection")
        # Reuse one transient mutation file; all mutations recorded by name and
        # complete positive source fixture remains stored. No skipped mutations.
        def mutation(name,path,value=None,delete=False,append=False):
            candidate=copy.deepcopy(expected);target=candidate
            for key in path[:-1]:target=target[key]
            if delete:del target[path[-1]]
            elif append:target[path[-1]].append(value)
            else:target[path[-1]]=value
            rejects(name,lambda:same(candidate,expected))
        mutation("mode scope",["mode"],"pilot")
        mutation("modular exponent",["exponent"],1)
        mutation("global multiplier sign",["multiplier"],-3)
        mutation("omit second-model label",["labels",3],delete=True)
        mutation("duplicate label",["labels"],copy.deepcopy(expected["labels"][0]),append=True)
        mutation("bool model",["labels",0,"model"],False)
        mutation("own root label",["labels",1,"root"],14)
        mutation("changed integral coefficient",["labels",0,"curve",0,3],9)
        mutation("source point changed",["labels",0,"points","P",0],1)
        mutation("denominator allowance",["labels",0,"point_lifts","P","extra_precision"],1)
        mutation("common point valuation",["labels",0,"point_lifts","P","common_valuation"],1)
        mutation("labelled delta witness",["labels",0,"point_lifts","P","delta_lift"],3)
        mutation("wrong line",["labels",0,"ell",0],1)
        mutation("omitted quotient relation",["labels",0,"quotients","12","relations","basis",0],delete=True)
        mutation("changed quotient free-column",["labels",0,"quotients","6","free_columns",0],999)
        mutation("missing tensor product",["labels",0,"mu",0,0],delete=True)
        mutation("changed tensor product",["labels",0,"mu",1,2,0],17)
        mutation("zero w0 pivot",["labels",0,"w0","basis",0,expected["labels"][0]["w0"]["pivots"][0]],0)
        mutation("incomplete embedding constraints",["labels",0,"embeddings","P","constraints","source_nrows"],188)
        mutation("kernel free-column identity changed",["labels",0,"embeddings","P","output","basis",0,ep["output"]["pivots"][0]],2)
        for key in ("product","sum_constraints","sum","section_product","output_constraints","output"):
            mutation("changed node "+key+" rank",["labels",0,"chains","P","nodes",0,key,"rank"],0)
        mutation("wrong addflip sign",["labels",0,"chains","P","nodes",0,"coefficient"],1)
        mutation("wrong parent",["labels",0,"chains","P","nodes",0,"right"],1)
        mutation("zero section",["labels",0,"chains","P","nodes",0,"section"],[0]*22)
        mutation("nonprimitive kernel section",["labels",0,"chains","P","nodes",0,"sum","basis",0],[5*x%25 for x in chain["nodes"][0]["sum"]["basis"][0]])
        mutation("omitted chain node",["labels",0,"chains","P","nodes",0],delete=True)
        mutation("omitted class",["labels",0,"chains","v1"],delete=True)
        mutation("changed terminal node",["labels",0,"chains","P","terminal"],0)
        mutation("equality falsely over lifted ring",["labels",0,"chains","P","equality","prime"],25)
        mutation("equality kernel omitted",["labels",0,"chains","P","equality","kernel","basis",0],delete=True)
        mutation("incomplete equality constraints",["labels",0,"chains","P","equality","constraints","source_nrows"],447)
        mutation("changed conjugacy permutation",["conjugation",0,"class_permutation"],[0,1,3,2])
        mutation("full-only class output corruption",["labels",3,"chains","v1","nodes",1,"output","basis",0,0],999)
        # Missing candidate still leaves independently reconstructed entire file.
        missing=out/"missing-candidate";missing.mkdir()
        try:compare_after_persist(expected,out/"does-not-exist.gz",missing,pilot)
        except FileNotFoundError:pass
        else:raise Invalid("missing candidate accepted")
        need((missing/"independent-certificate.json.gz").exists(),"persisted before attempted candidate open")
        positive("whole independent object persisted before any candidate read")
        corrupted=copy.deepcopy(pilot_projection(expected));corrupted["labels"][0]["mu"][0][0][0]+=1
        badpilot=out/"bad-pilot.json.gz";write_compressed(badpilot,corrupted)
        rejects("whole pilot arithmetic mutation",lambda:compare_certificate(badpilot,pilot_projection(expected)))
        rejects("duplicate JSON keys",lambda:parse_json(b'{"x":1,"x":1}'))
        rejects("floating JSON number",lambda:parse_json(b'{"x":1.0}'))
        rejects("nonfinite JSON",lambda:parse_json(b'{"x":NaN}'))
        rejects("extra whole field",lambda:same(dict(expected,extra=1),expected))
        bad=out/"noncanonical.json.gz";bad.write_bytes(gzip.compress(json.dumps(expected).encode(),mtime=0))
        rejects("noncanonical JSON bytes",lambda:read_certificate(bad))
        bad.write_bytes(fixture.read_bytes()+gzip.compress(b'{}',mtime=0))
        rejects("extra gzip member",lambda:read_certificate(bad))
        # Strict bindings on unrelated files, without opening the actual input.
        metadata=out/"metadata";metadata.mkdir();metadata=metadata.resolve()
        (metadata/"blob").write_bytes(b'unchanged\n');record={"path":"blob","bytes":10,"sha256":digest(b'unchanged\n')}
        check_binding(metadata,record)
        rejects("stale byte binding",lambda:check_binding(metadata,dict(record,bytes=9)))
        rejects("stale digest binding",lambda:check_binding(metadata,dict(record,sha256='0'*64)))
        rejects("path escape",lambda:check_binding(metadata,dict(record,path='../blob')))
        rejects("bool byte count",lambda:check_binding(metadata,dict(record,bytes=True)))
        positive("strict complete source bindings on independent metadata fixture")
        result={"schema":"t323-checker-controls-v1","passed":True,"positive_count":sum(x["kind"]=="positive" for x in checks),
                "negative_count":sum(x["kind"]=="negative" for x in checks),"skipped_count":0,"checks":checks}
        write_json(out/"result.json",result)
        print(json.dumps({k:result[k] for k in ("passed","positive_count","negative_count","skipped_count")}),flush=True)
    except BaseException as error:
        write_json(out/"result.json",{"schema":"t323-checker-controls-v1","passed":False,"checks":checks,"error_type":type(error).__name__,"error":str(error)})
        raise


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",type=Path)
    parser.add_argument("--mode",choices=("pilot","full"))
    parser.add_argument("--certificate",type=Path)
    parser.add_argument("--pilot",type=Path)
    parser.add_argument("--out-dir",type=Path,required=True)
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--metadata-only",action="store_true")
    args=parser.parse_args()
    if args.self_test:
        if args.input or args.mode or args.certificate or args.pilot or args.metadata_only:parser.error("self-test has only unrelated fixtures")
    elif args.metadata_only:
        if not args.input or args.mode or args.certificate or args.pilot:parser.error("metadata-only needs only input")
    else:
        if not args.input or not args.mode or not args.certificate:parser.error("actual checker needs input, trusted mode and certificate")
        if (args.mode=="full") != bool(args.pilot):parser.error("full mode requires pilot; pilot mode omits it")
    out=args.out_dir.resolve();out.mkdir(parents=True,exist_ok=False)
    write_json(out/"environment.json",{"argv":sys.argv,"cwd":os.getcwd(),"executable":sys.executable,"python":sys.version,"platform":platform.platform()})
    if args.self_test:
        self_test(out);return
    context=load_inputs(args.input)
    metadata={"schema":"t323-checker-metadata-v1","status":"PASS","input_sha256":context["input_sha256"],
        "premise_count":context["premise_count"],"pin_count":context["pin_count"],"source_files":context["input"]["source_files"],
        "accepted_inputs":context["input"]["accepted_inputs"],"input_pins":context["input"]["input_pins"]}
    write_json(out/"metadata.json",metadata)
    if args.metadata_only:
        write_json(out/"result.json",metadata);print("metadata PASS",flush=True);return
    checkpoint_dir=out/"checkpoints";checkpoint_dir.mkdir()
    def checkpoint(model,root,name,record):
        write_compressed(checkpoint_dir/("model%d-root%d-%s.json.gz"%(model,root,name)),record)
        write_json(out/"checkpoint.json",{"model":model,"root":root,"class":name,"status":"class_complete"})
    expected=reconstruct(context,args.mode,checkpoint)
    bindings=compare_after_persist(expected,args.certificate,out,args.pilot)
    result={"schema":"t323-checker-result-v1","status":"PASS","mode":args.mode,
        "input_sha256":context["input_sha256"],"whole_payload_equal":True,"independent_written_before_producer_read":True,
        "label_count":len(expected["labels"]),"chain_count":4*len(expected["labels"]),
        "node_count":sum(len(chain["nodes"]) for label in expected["labels"] for chain in label["chains"].values()),
        "certificate":bindings,"residue_equality_only":True}
    write_json(out/"verification.json",result);write_json(out/"result.json",result)
    write_json(out/"checkpoint.json",{"status":"PASS","mode":args.mode,"completed_labels":len(expected["labels"])})
    print(json.dumps(result,sort_keys=True),flush=True)


if __name__ == "__main__":
    main()
