"""Six-site D2 twist certificate, by exact reduction of a rational identity.
Only Python standard library. No physical parameters are chosen here.
"""
from math import isqrt
from functools import cache
from itertools import combinations_with_replacement
if not __debug__:
    raise RuntimeError("Enable assertions")

p = 1000003
assert p % 4 == 3 and all(p % a for a in range(2, isqrt(p)+1))

class F:
    """a+b*i over the prime field, i squared equals -1."""
    __slots__ = ("a","b")
    def __init__(self,a,b=0):
        self.a,self.b=a%p,b%p
    def __add__(s,t):
        if type(t) is int: return F(s.a+t,s.b)
        return F(s.a+t.a,s.b+t.b)
    __radd__=__add__
    def __neg__(s): return F(-s.a,-s.b)
    def __sub__(s,t): return s+-t
    def __rsub__(s,t): return -s+t
    def __mul__(s,t):
        if type(t) is int: return F(s.a*t,s.b*t)
        return F(s.a*t.a-s.b*t.b,s.a*t.b+s.b*t.a)
    __rmul__=__mul__
    def inv(s):
        return F(s.a,-s.b)*pow(s.a*s.a+s.b*s.b,-1,p)
    def __truediv__(s,t): return s*(F(t) if type(t) is int else t).inv()
    def __rtruediv__(s,t): return s.inv()*t
    def __bool__(s): return bool(s.a or s.b)
    def __eq__(s,t): return not (s-t)
    def __hash__(s): return hash((s.a,s.b)) if s.b else hash(s.a)
    def __repr__(s): return f'({s.a},{s.b})'

# Algebraic evaluation point outside the physical range.
x,y=F(2),F(230)
b=(1-x)*(1+2/x-y*(1+x))
C=b/9
A=2+y*x*x+2*(1-x)/x
assert b and C
mass=[b/3]*6+[F(1)]*6
U=[F(j) for j in [2,-1,-1]*2]+[F(1),x,F(1)]*2
def mt(v):
    return [-a for a in v[1:6]+v[:1]]+v[7:12]+v[6:7]
def grad(v): return [v[j]-v[(j+1)%6] for j in range(6)]
def div(v): return [v[j]-v[j-1] for j in range(6)]
def add(*vs): return [sum(c) for c in zip(*vs,strict=True)]
def scale(s,v): return [s*j for j in v]
def diff(v,w): return add(v,scale(-1,w))
def omega(u,v):
    w,z=mt(u[12:]),mt(v[12:])
    return sum(mass[i]*(w[i]*v[i]-u[i]*z[i]) for i in range(12))
def step(u):
    q,w=u[:12],u[12:]
    R,g=q[6:],grad(q)
    field=diff(scale(2,q[:6]),scale(F(1)/3,div([r*r*d for r,d in zip(R,g)])))
    links=[A*r-y*r*r*r-C*r*d*d for r,d in zip(R,g)]
    return mt(diff(field+links,mt(w)))+q
ref=U+U
assert step(ref)==ref
def shift(v): return diff(step(add(ref,v)),ref)

# A cubic map is recovered exactly by central differences at 1 and 2.
def even(v): return scale(F(1)/2,add(shift(v),shift(scale(-1,v))))
def odd(v): return scale(F(1)/2,diff(shift(v),shift(scale(-1,v))))
def linear(v): return scale(F(1)/6,diff(scale(8,odd(v)),odd(scale(2,v))))
def cubic(v): return diff(odd(v),linear(v))
def B(v,w): return scale(F(1)/2,diff(diff(even(add(v,w)),even(v)),even(w)))
def six_C(v,w,z):
    return diff(add(cubic(add(v,w,z)),cubic(v),cubic(w),cubic(z)),
                add(cubic(add(v,w)),cubic(add(v,z)),cubic(add(w,z))))

# These factors only supply trial roots, independently verified below.
roots=[-F(a) for a in [10092,344135,144222,224549,357393,578894]]
for a,d in [(452759,548517),(472047,719454),(809619,602366),(911357,416449),
            (87510,927165),(329910,520403),(597842,601732),(679691,467693)]:
    c=pow(4*d-a*a,(p+1)//4,p)
    roots += [F(-a,c)/2,F(-a,-c)/2]
assert len(set(roots))==22 and not {F(1),F(-1)}.intersection(roots)
lam=[]
for a in roots:
    if a not in lam:
        assert 1/a in roots
        lam.extend([a,1/a])
N=range(22)
for k in range(1,5):
    for I in combinations_with_replacement(N,k):
        t=F(1)
        for i in I:t*=lam[i]
        if t==1:
            assert all(I.count(i)==I.count(i^1) for i in I)
print("PASS 11 reciprocal pairs, no extra resonances through degree four")

def eliminate(mat):
    a=[row.copy() for row in mat]
    n=len(a)
    pivots=[]
    det=F(1)
    for j in range(n):
        l=len(pivots)
        k=next((i for i in range(l,n) if a[i][j]),None)
        if k is None: continue
        if l!=k:
            det=-det
            a[l],a[k]=a[k],a[l]
        det*=a[l][j]
        a[l]=scale(a[l][j].inv(),a[l])
        for i in range(n):
            if i!=l and a[i][j]:
                a[i]=diff(a[i],scale(a[i][j],a[l]))
        pivots.append(j)
    return a,pivots,det if len(pivots)==n else F(0)
Id=[[F(int(i==j)) for i in range(24)] for j in range(24)]
T=[list(row) for row in zip(*map(linear,Id))]
def eigenvalue_vector(a):
    mat=[diff(row,scale(a,e)) for row,e in zip(T,Id)]
    rows,piv,_=eliminate(mat)
    assert len(piv)==23
    j=next(j for j in range(24) if j not in piv)
    v=Id[j].copy()
    for r,k in enumerate(piv):v[k]=-rows[r][j]
    assert linear(v)==scale(a,v) and sum(v[:6])==sum(v[12:18])==0
    return v
E=list(map(eigenvalue_vector,lam))
for i in N[::2]:
    E[i+1]=scale(omega(E[i],E[i+1]).inv(),E[i+1])
def proj(i,v): return (-1 if i%2==0 else 1)*omega(E[i^1],v)
assert all(proj(i,E[j])==int(i==j) for i in N for j in N)
print("PASS 22 eigenvectors span the mean-free two-slice space in symplectic pairs")

@cache
def H(i,j):
    v=B(E[i],E[j])
    a=lam[i]*lam[j]
    out=add(*(scale(proj(k,v)/(a-lam[k]),E[k]) for k in N))
    assert diff(scale(a,out),linear(out))==v
    return out

def entry(i,j):
    k=j^1
    v=add(six_C(E[i],E[j],E[k]),
          scale(4,add(B(E[i],H(j,k)),B(E[j],H(i,k)),B(E[k],H(i,j)))))
    return proj(i,v)/lam[i]/(1+int(i==j or i==k))

twist=[[entry(i,j) for j in N[::2]] for i in N[::2]]
assert twist==[list(row) for row in zip(*twist)]
assert all(entry(i^1,j)==-twist[i//2][j//2] for i in N[::2] for j in N[::2])
det=eliminate(twist)[2]
print("PASS symmetric matrix, opposite rows change sign. Determinant (real, imaginary) mod",p,det)
assert det and not det.b
assert det==F(565757)

# At fixed x the translated tangent is affine in y. Recover its derivative.
y,b,C,A=y+1,b-(1-x*x),C-(1-x*x)/9,A+x*x
assert step(ref)==ref
slope=[diff(linear(e),scale(l,e)) for e,l in zip(E,lam)]
# In the old basis the tangent is diag(lam)+eta*slope_matrix.
rows=[[proj(i,col) for col in slope] for i in N]
def log_jet(j):
    v=[Id[j][:22]]
    r=[lam[j]]
    for h in range(1,12):
        u=[sum(x*y for x,y in zip(row,v[-1])) for row in rows]
        r.append(u[j])
        for k in range(1,h):
            u=diff(u,scale(r[k],v[h-k]))
        v.append([F(0) if k==j else u[k]/(r[0]-lam[k]) for k in N])
    # coefficients of r'/r through degree ten
    out=[]
    for h in range(11):
        out.append(((h+1)*r[h+1]-sum(out[k]*r[h-k] for k in range(h)))/r[0])
    return out
ldet=eliminate([log_jet(j) for j in N[::2]])[2]
print("PASS logarithmic frequency derivative determinant mod",p,ldet)
assert ldet==F(772798)
