"""Exact maximal-local-basis arithmetic and certificate predicates for T361."""
import importlib.util
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb

_spec=importlib.util.spec_from_file_location("t361_checker_arithmetic",Path(__file__).with_name("checker_arithmetic.py"))
A=importlib.util.module_from_spec(_spec); _spec.loader.exec_module(A)
require=A.require


def vp(value,p):
    value=Q(value)
    if not value: return None
    num=abs(value.numerator); den=value.denominator; answer=0
    while num%p==0: num//=p; answer+=1
    while den%p==0: den//=p; answer-=1
    return answer


def at_least(value,bound): return value is None or value>=bound


class LocalField:
    def __init__(self,model):
        self.model=model
        self.p=model["p"]; self.e=model["e"]; self.f=model["f"]
        self.n=self.e*self.f
        require(model["degree"]==self.n,"local degree")
        require(model["basis_exponents"]==[[i,j] for j in range(self.e) for i in range(self.f)],"local basis")
        q=model["base_polynomial"]; r=model["relative_polynomial"]
        require(len(q)==self.f+1 and q[-1]==1,"local base monicity")
        require(len(r)==self.e+1 and r[-1]==[1]+[0]*(self.f-1),"local relative monicity")
        require(all(len(v)==self.f for v in r),"local relative coefficient width")
        require(A.irreducible_mod(q,self.p),"base residue field irreducibility")
        if self.e>1:
            require(all(c%self.p==0 for v in r[:-1] for c in v),"relative Eisenstein divisibility")
            require(any(c%(self.p**2) for c in r[0]),"relative Eisenstein constant")
        @lru_cache(None)
        def monomial(i,j):
            if i<self.f and j<self.e:
                out=[0]*self.n; out[j*self.f+i]=1; return tuple(out)
            out=[0]*self.n
            if i>=self.f:
                for k,c in enumerate(q[:-1]):
                    if c:
                        for h,v in enumerate(monomial(i-self.f+k,j)): out[h]-=c*v
            else:
                for l,coefficients in enumerate(r[:-1]):
                    for k,c in enumerate(coefficients):
                        if c:
                            for h,v in enumerate(monomial(i+k,j-self.e+l)): out[h]-=c*v
            return tuple(out)
        self.tensor=[]
        for left in range(self.n):
            row=[]
            for right in range(self.n):
                row.append(list(monomial(left%self.f+right%self.f,left//self.f+right//self.f)))
            self.tensor.append(row)
        self.one=[1]+[0]*(self.n-1)
        self.pi=[0]*self.n
        if self.e==1: self.pi[0]=self.p
        else: self.pi[self.f]=1
        mult_pi=A.transpose([self.mul(self.pi,[int(i==j) for i in range(self.n)]) for j in range(self.n)])
        self.pi_inverse=A.matvec(A.inverse(mult_pi),self.one)
        self.q=q
        self.residues=list(product(range(self.p),repeat=self.f))
        trace=[sum(self.tensor[i][j][j] for j in range(self.n)) for i in range(self.n)]
        gram=[[sum(self.tensor[i][j][k]*trace[k] for k in range(self.n)) for j in range(self.n)] for i in range(self.n)]
        self.discriminant=A.determinant(gram)
        require(vp(self.discriminant,self.p)==model["discriminant_exponent"],"local maximal-basis discriminant")

    def mul(self,a,b): return A.tensor_mul(self.tensor,a,b)

    def power(self,a,n): return A.tensor_pow(self.tensor,a,n,self.one)

    @lru_cache(None)
    def pi_power(self,k): return self.power(self.pi if k>=0 else self.pi_inverse,abs(k))

    def valuation(self,a):
        vals=[self.e*v+i//self.f for i,c in enumerate(a) if (v:=vp(c,self.p)) is not None]
        return min(vals) if vals else None

    def reduce_integer_coordinates(self,a,precision):
        modulus=self.p**precision
        answer=[]
        for c in a:
            c=Q(c)
            require(c.denominator%self.p!=0,"nonintegral local coordinate")
            answer.append(c.numerator*pow(c.denominator,-1,modulus)%modulus)
        return answer

    def residue(self,a):
        require(at_least(self.valuation(a),0),"nonintegral local residue")
        return self.reduce_integer_coordinates(a,1)[:self.f]

    def lift(self,residue):
        require(len(residue)==self.f and all(type(x) is int and 0<=x<self.p for x in residue),"residue-field digit")
        return list(residue)+[0]*(self.n-self.f)

    def eval(self,polynomial,a):
        out=[0]*self.n
        for coefficient in reversed(polynomial):
            out=self.mul(out,a)
            if isinstance(coefficient,(int,Q)): out[0]+=coefficient
            else: out=[u+v for u,v in zip(out,coefficient)]
        return out

    def normalized_shift(self,f,center,depth):
        """All exact coefficients of f(center+pi^depth X)/pi^m."""
        degree=len(f)-1
        center_powers=[self.power(center,i) for i in range(degree+1)]
        coefficients=[]
        for j in range(degree+1):
            value=[0]*self.n
            for i in range(j,degree+1):
                c=f[i]*comb(i,j)
                for h,v in enumerate(center_powers[i-j]): value[h]+=c*v
            coefficients.append(self.mul(value,self.pi_power(depth*j)))
        values=[self.valuation(v) for v in coefficients]
        common=min(v for v in values if v is not None)
        normalized=[self.mul(v,self.pi_power(-common)) for v in coefficients]
        require(all(at_least(self.valuation(v),0) for v in normalized),"normalization nonintegral")
        residual=[self.residue(v) for v in normalized]
        require(any(any(v) for v in residual),"zero normalized residual")
        return common,normalized,residual

    def residual_eval(self,polynomial,at):
        out=[0]*self.f
        for coefficient in reversed(polynomial):
            out=A.quotient_mul(out,at,self.q,self.p)
            out=[(u+v)%self.p for u,v in zip(out,coefficient)]
        return out

    def residual_roots(self,polynomial):
        roots=[]
        for r in self.residues:
            if any(self.residual_eval(polynomial,r)): continue
            for j in range(1,len(polynomial)):
                coefficient=[0]*self.f
                for i in range(j,len(polynomial)):
                    power=A.quotient_pow(r,i-j,self.q,self.p)
                    term=A.quotient_mul(polynomial[i],power,self.q,self.p)
                    coefficient=[(a+comb(i,j)*b)%self.p for a,b in zip(coefficient,term)]
                if any(coefficient):
                    roots.append((list(r),j)); break
            else: raise A.CheckError("zero residual polynomial")
        return roots

    def refined_root(self,f,center,precision,origin,origin_depth):
        require(len(center)==self.n,"refined root width")
        require(at_least(self.valuation(center),0),"refined root nonintegral")
        require(at_least(self.valuation([a-b for a,b in zip(center,origin)]),origin_depth),"refined root leaves certified ball")
        derivative=A.derivative(f)
        v=self.valuation(self.eval(f,center)); d=self.valuation(self.eval(derivative,center))
        require(d is not None,"zero derivative at refined center")
        require(precision>d,"Hensel precision must exceed derivative valuation")
        require(at_least(v,precision+d),"insufficient Hensel/root precision")
        return {"value_valuation":v,"derivative_valuation":d,"precision":precision}


def product_determinant(fields,centers):
    require(sum(field.n for field in fields)==7 and len(fields)==len(centers),"local product dimensions")
    blocks=[]
    for field,center in zip(fields,centers):
        columns=[field.one]
        for _ in range(1,7): columns.append(field.mul(columns[-1],center))
        blocks.extend(A.transpose(columns))
    return A.determinant(blocks)


def verify_local_record(record,identity,coefficients_desc,models,fields=None):
    fields=fields or {m["id"]:LocalField(m) for m in models["components"]}
    f=list(reversed(coefficients_desc)); disc=A.discriminant(f)
    require(disc!=0,"inseparable local input")
    valuations={p:vp(disc,p) for p in [2,3,5,7]}
    maxima={p:max(0,max((valuations[p]-a["discriminant_exponent"])//2 for a in models["algebras"] if a["p"]==p)) for p in valuations}
    expected_roots={}; root_centers={}
    require(type(record.get("roots")) is dict,"local root records")
    require(set(record["roots"])==set(fields),"all local components required")
    for name,field in fields.items():
        root_record=record["roots"][name]
        precision=root_record.get("coordinate_precision")
        require(type(precision)is int and precision>=field.e*(maxima[field.p]+1),"component determinant precision too low")
        depth_bound=field.e*valuations[field.p]+1
        leaves=[]; centers=[]
        require(type(root_record.get("leaves")) is list,"root leaves")
        def visit(node,center,depth):
            require(depth<=depth_bound,"root tree exceeds proven finite depth")
            common,_,residual=field.normalized_shift(f,center,depth)
            roots=field.residual_roots(residual)
            require(type(node.get("children")) is list and len(node["children"])==len(roots),"missing/extra local root branch")
            children=[]
            for child,(digit,multiplicity) in zip(node["children"],roots):
                next_center=[a+b for a,b in zip(center,field.mul(field.pi_power(depth),field.lift(digit)))]
                if multiplicity==1:
                    index=len(leaves)
                    require(index<len(root_record["leaves"]),"missing local Hensel leaf")
                    leaf=root_record["leaves"][index]
                    refined=[A.rational(q) for q in leaf["center"]]
                    d=field.valuation(field.eval(A.derivative(f),refined))
                    require(d is not None,"zero derivative in Hensel leaf")
                    minimum=max(precision,depth+1,d+1)
                    needed=leaf.get("coordinate_precision")
                    require(type(needed)is int and needed>=minimum,"leaf precision too low")
                    values=field.refined_root(f,refined,needed,next_center,depth+1)
                    expected_leaf={"center":[A.encoded(q) for q in refined],
                                   "ball_center":[A.encoded(q) for q in next_center],"ball_depth":depth+1,
                                   "coordinate_precision":needed,"derivative_valuation":d,
                                   "value_valuation":values["value_valuation"]}
                    A.exact_equal(leaf,expected_leaf,"local leaf")
                    leaves.append(expected_leaf); centers.append(refined)
                    children.append({"digit":digit,"multiplicity":multiplicity,"leaf":index})
                else:
                    require("node" in child,"multiple root branch omitted")
                    children.append({"digit":digit,"multiplicity":multiplicity,
                                     "node":visit(child["node"],next_center,depth+1)})
            expected={"center":[A.encoded(q) for q in center],"depth":depth,"content_valuation":common,
                      "residual_coefficients":residual,"children":children}
            A.exact_equal(node,expected,"local tree node")
            return expected
        tree=visit(root_record["tree"],[0]*field.n,0)
        expected={"component_id":name,"coordinate_precision":precision,"depth_bound":depth_bound,
                  "tree":tree,"leaves":leaves}
        A.exact_equal(root_record,expected,"local component "+name)
        expected_roots[name]=expected; root_centers[name]=centers
    products=[]
    for model in models["algebras"]:
        p=model["p"]; d=model["discriminant_exponent"]; D=valuations[p]
        require(d==sum(fields[name].model["discriminant_exponent"] for name in model["components"]),"local product discriminant")
        result={"algebra_id":model["id"],"polynomial_discriminant_valuation":D,"algebra_discriminant_valuation":d}
        if D<d or (D-d)%2:
            result.update({"kind":"discriminant_obstruction","isomorphic":False})
        else:
            index=(D-d)//2; modulus=p**(index+1)
            counts=[len(root_centers[name]) for name in model["components"]]
            tuples=[list(t) for t in product(*(range(n) for n in counts))]
            residues=[]
            fs=[fields[name] for name in model["components"]]
            for choice in tuples:
                centers=[root_centers[name][j] for name,j in zip(model["components"],choice)]
                for field,name,j in zip(fs,model["components"],choice):
                    require(expected_roots[name]["leaves"][j]["coordinate_precision"]>=field.e*(index+1),"determinant precision one too low")
                det=Q(product_determinant(fs,centers))
                require(det.denominator%p!=0,"local determinant nonintegral")
                residue=det.numerator*pow(det.denominator,-1,modulus)%modulus
                if residue: require(vp(residue,p)==index,"local determinant contradicts discriminant index")
                residues.append(residue)
            result.update({"kind":"all_root_tuples","index_valuation":index,"modulus":modulus,
                           "root_counts":counts,"tuples":tuples,"determinant_residues":residues,
                           "isomorphic":any(residues)})
        products.append(result)
    obstructions=[p for p in [2,3,5,7] if not any(r["isomorphic"] for r,m in zip(products,models["algebras"]) if m["p"]==p)]
    expected={"id":identity,"coefficients_desc":coefficients_desc,"roots":expected_roots,
              "products":products,"obstructions":obstructions}
    A.exact_equal(record,expected,"local field "+identity)
    return expected
