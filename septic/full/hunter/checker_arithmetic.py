"""Independent exact arithmetic for T361. No computer algebra imports."""
from fractions import Fraction as Q
from math import gcd, isqrt


class CheckError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise CheckError(message)


def exact_equal(a,b,path="certificate"):
    require(type(a) is type(b),path+": type mismatch")
    if isinstance(b,dict):
        require(set(a)==set(b),path+": key set mismatch")
        for key in b:
            exact_equal(a[key],b[key],path+"."+key)
    elif isinstance(b,list):
        require(len(a)==len(b),path+": length mismatch")
        for i,(u,v) in enumerate(zip(a,b)):
            exact_equal(u,v,path+"["+str(i)+"]")
    else:
        require(a==b,path+": value mismatch")


def rational(pair):
    require(isinstance(pair,list) and len(pair)==2 and all(type(x) is int for x in pair),"rational pair")
    a,b=pair
    require(b>0 and gcd(a,b)==1,"noncanonical rational")
    return Q(a,b)


def encoded(q):
    q=Q(q)
    return [q.numerator,q.denominator]


def trim(a):
    a=list(a)
    while a and not a[-1]:
        a.pop()
    return a


def add(a,b):
    c=[0]*max(len(a),len(b))
    for i,v in enumerate(a): c[i]+=v
    for i,v in enumerate(b): c[i]+=v
    return trim(c)


def scale(a,c):
    return trim([v*c for v in a])


def mul(a,b):
    if not a or not b: return []
    c=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): c[i+j]+=u*v
    return trim(c)


def derivative(a):
    return [i*a[i] for i in range(1,len(a))]


def remainder(a,b,p=None):
    a=trim(a)
    b=trim(b)
    require(bool(b),"polynomial division by zero")
    while len(a)>=len(b):
        shift=len(a)-len(b)
        if p is None:
            coefficient=Q(a[-1],b[-1])
        else:
            coefficient=a[-1]*pow(b[-1],-1,p)%p
        for i,v in enumerate(b):
            a[shift+i]-=coefficient*v
            if p is not None: a[shift+i]%=p
        a=trim(a)
    return a


def gcd_poly(a,b,p):
    a=trim([v%p for v in a]); b=trim([v%p for v in b])
    while b: a,b=b,remainder(a,b,p)
    return [v*pow(a[-1],-1,p)%p for v in a] if a else []


def quotient_mul(a,b,f,p=None):
    c=mul(a,b)
    n=len(f)-1
    require(f[-1]==1,"monic quotient required")
    for k in range(len(c)-1,n-1,-1):
        v=c[k]
        if v:
            for i in range(n): c[k-n+i]-=v*f[i]
    c=c[:n]+[0]*max(0,n-len(c))
    return [v%p for v in c] if p is not None else c


def quotient_pow(a,exponent,f,p=None):
    require(exponent>=0,"negative polynomial exponent")
    result=[1]+[0]*(len(f)-2)
    while exponent:
        if exponent&1: result=quotient_mul(result,a,f,p)
        exponent//=2
        if exponent: a=quotient_mul(a,a,f,p)
    return result


def prime_trial(p):
    require(type(p) is int and p>=2,"prime integer required")
    if p==2: return True
    if p%2==0: return False
    return all(p%d for d in range(3,isqrt(p)+1,2))


def prime_divisors(n):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0: n//=p
        p+=1
    if n>1: out.append(n)
    return out


def irreducible_mod(f,p):
    require(p<=100000 and prime_trial(p),"irreducibility prime outside checked bound")
    n=len(f)-1
    f=[v%p for v in f]
    require(f[-1]==1 and n>=1,"modular monic degree")
    x=[0,1]+[0]*max(0,n-2)
    x=quotient_pow(x,1,f,p)
    powers=[x]
    for _ in range(n): powers.append(quotient_pow(powers[-1],p,f,p))
    if powers[-1]!=x: return False
    return all(len(gcd_poly(f,add(powers[n//q],scale(x,-1)),p))==1 for q in prime_divisors(n))


def determinant(a):
    a=[row[:] for row in a]
    n=len(a)
    if not n: return 1
    divisor=1; sign=1
    for k in range(n-1):
        pivot=next((i for i in range(k,n) if a[i][k]),None)
        if pivot is None: return 0
        if pivot!=k: a[k],a[pivot]=a[pivot],a[k]; sign=-sign
        for i in range(k+1,n):
            for j in range(k+1,n):
                value=a[i][j]*a[k][k]-a[i][k]*a[k][j]
                if isinstance(value,int) and isinstance(divisor,int):
                    require(value%divisor==0,"Bareiss exact division")
                    a[i][j]=value//divisor
                else: a[i][j]=Q(value)/divisor
            a[i][k]=0
        divisor=a[k][k]
    return sign*a[-1][-1]


def inverse(a):
    n=len(a)
    a=[[Q(v) for v in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(a)]
    for k in range(n):
        pivot=next((i for i in range(k,n) if a[i][k]),None)
        require(pivot is not None,"singular matrix")
        a[k],a[pivot]=a[pivot],a[k]
        z=a[k][k]; a[k]=[v/z for v in a[k]]
        for i in range(n):
            if i!=k and a[i][k]:
                z=a[i][k]; a[i]=[v-z*w for v,w in zip(a[i],a[k])]
    return [row[n:] for row in a]


def transpose(a): return [list(row) for row in zip(*a)]


def matvec(a,b): return [sum(v*w for v,w in zip(row,b)) for row in a]


def power_traces(f,maximum):
    n=len(f)-1
    a=list(reversed(f[:-1]))
    traces=[n]
    for k in range(1,maximum+1):
        value=sum(a[i-1]*traces[k-i] for i in range(1,min(k,n+1)))
        if k<=n: value+=k*a[k-1]
        traces.append(-value)
    return traces


def discriminant(f):
    n=len(f)-1
    require(n>=1 and f[-1]==1,"monic discriminant")
    traces=power_traces(f,2*n-2)
    return determinant([[traces[i+j] for j in range(n)] for i in range(n)])


def tensor_mul(t,a,b,p=None):
    n=len(t)
    result=[0]*n
    for i,u in enumerate(a):
        if u:
            for j,v in enumerate(b):
                if v:
                    uv=u*v
                    for k,w in enumerate(t[i][j]):
                        if w: result[k]+=uv*w
    return [v%p for v in result] if p is not None else result


def tensor_pow(t,a,e,one,p=None):
    result=one[:]
    while e:
        if e&1: result=tensor_mul(t,result,a,p)
        e//=2
        if e: a=tensor_mul(t,a,a,p)
    return result
