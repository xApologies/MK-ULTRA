"""Screened direction and two-slice D2 rank tests. Standard Python plus SymPy.
The finite-field machinery for the rotating derivative is adapted from
aera_ER_Return.zip, stability/check_twist.py, in the preceding study.
The rational identity witness has no physical interpretation.
"""
from math import isqrt
from itertools import product,combinations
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
def odd(v): return scale(F(1)/2,diff(shift(v),shift(scale(-1,v))))
def linear(v): return scale(F(1)/6,diff(scale(8,odd(v)),odd(scale(2,v))))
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

# Simultaneous half-turn splits the six-site state into two sectors.
# Within a parity sector use three current and three preceding bridge rows.
def parity(i):
    for sig in [1,-1]:
        if all(E[i][j+3]==sig*E[i][j] for j in [*range(3),*range(6,9),*range(12,15),*range(18,21)]):
            return sig
    raise AssertionError('mixed parity')
assert all(parity(i)==parity(i^1) for i in N)
even=[i for i in N[::2] if parity(i)==1]
odd=[i for i in N[::2] if parity(i)==-1]
assert len(even)==5 and len(odd)==6
rows=(6,7,8,18,19,20)
def check(pairs):
    n=0
    for ss in product(range(2),repeat=len(pairs)):
        V=[E[i+j] for i,j in zip(pairs,ss,strict=True)]
        for rr in combinations(rows,len(pairs)):
            det=eliminate([[v[r] for r in rr] for v in V])[2]
            assert det
            n+=1
    return n
assert (check(even),check(odd))==(192,64)
print('PASS all 192 even and 64 odd mode minors, covering 2048 reciprocal selections')
# The even plus odd basis change places each opposite-pair sum on one
# even coordinate and each difference on one odd coordinate.
import sympy as s
I=s.eye(6)
U=I.row_join(I).col_join(I.row_join(-I))
assert U.T*U==2*s.eye(12)
for j in range(12):
    col=U[:,j]
    assert sum(bool(z) for z in col[:6])==sum(bool(z) for z in col[6:])==1
print('PASS deleting any one physical coordinate leaves five complete sum/difference pairs')
a,t=s.symbols('a t', real=True)
g=s.Matrix(s.symbols('g0:3'))
v=s.Matrix(s.symbols('v0:3'))
d=s.Matrix(s.symbols('d0:3'))
m=s.Matrix([[0,-g[2],g[1]],[g[2],0,-g[0]],[-g[1],g[0],0]])
B=a*s.eye(3)+t*m
Q=B.T*B
Q0=(a*a+t*t*g.dot(g))*s.eye(3)-t*t*g*g.T
assert (Q-Q0).applyfunc(s.expand)==s.zeros(3)
def loading(w):return s.trace(Q)-(w.T*Q*w)[0]
L=2*a*a+t*t*(g.dot(g)+g.dot(v)**2)
assert s.expand(loading(v)-L-(a*a+t*t*g.dot(g))*(1-v.dot(v)))==0
assert s.expand(loading(v)-loading(-v))==0
h=s.symbols('h')
assert s.expand(loading(v+h*d).diff(h).subs(h,0)+2*(a*a+t*t*g.dot(g))*v.dot(d)-2*t*t*g.dot(v)*g.dot(d))==0
w=s.Matrix(s.symbols('w0:3'))
assert s.expand(g.dot(w.cross(v))-w.dot(v.cross(g)))==0
print('PASS screened directional load, reversal, tangent derivative and common rotation rows')
e=s.Matrix([s.sqrt(3)/2,s.Rational(1,2),0])
f=s.Matrix([s.sqrt(3)/2,-s.Rational(1,2),0])
assert s.expand(loading(e)-loading(f)-s.sqrt(3)*t*t*g[0]*g[1])==0
print('PASS reflected strong-visit contrast for a bound phase plane')
