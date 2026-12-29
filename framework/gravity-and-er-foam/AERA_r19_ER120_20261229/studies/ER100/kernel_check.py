"""ER100 equations 7, 10, 11a, 11b, 14, 16, 17. Symbolic checks.
None of these variables is assigned a calibrated value. Boundary substitutions
test unreachable states, equality thresholds, and saturation. Python + SymPy.
"""
from itertools import product
import sympy as s

def check(ok,msg):
    if not ok: raise AssertionError(msg)
    print("PASS",msg)

def zero(expr):
    return s.expand(expr)==0
def zero_mat(M):
    return all(zero(x) for x in M)

u=s.Matrix(s.symbols('u:3'))
c=s.Symbol('c')
U=s.Matrix([[0,-u[2],u[1]],[u[2],0,-u[0]],[-u[1],u[0],0]])
D=c*s.eye(3)+U
Q=D.T*D
check(zero_mat(Q-(c**2+u.dot(u))*s.eye(3)+u*u.T),'dual curvature Gram identity')
v=s.Matrix(s.symbols('v:3'))
check(zero(v.dot(v)*s.trace(Q)-v.dot(Q*v)-(2*c**2+u.dot(u))*v.dot(v)-u.dot(v)**2),
      'directional load with unit-sphere restriction left homogeneous')

V=list(product((0,1),repeat=3))
occ=lambda v:sum(v)%2==0
p=s.symbols('p0 p1')
r=s.symbols('r0 r1')
def weight(a,b):
    if sum(x!=y for x,y in zip(a,b))!=1:return s.S.Zero
    x=(p if occ(a) else r)[a[2]]
    return x if a[2]!=b[2] else (1-x)/2
A=s.Matrix(8,8,lambda i,j:weight(V[i],V[j]))
unit=s.ones(8,1)
check(zero_mat(A*unit-unit),'one-step row normalization for all layer parameters')
def M(a,l,b):
    return sum(weight(a,k)*weight(k,b) for k in V if k[2]==l)
for a in V:
    if not occ(a):continue
    z=a[2]
    if not zero(sum(M(a,1-z,b) for b in V)-p[z]):raise AssertionError('vertical first')
    if not zero(M(a,1-z,a)-p[z]*r[1-z]):raise AssertionError('vertical repeat')
    for b in V:
        if occ(b) and b[2]!=z:
            if not zero(2*M(a,z,b)-(1-p[z])*r[z]):raise AssertionError('horizontal first')
            if not zero(2*M(a,1-z,b)-p[z]*(1-r[1-z])):raise AssertionError('vertical first crossing')
check(True,'all occupied starts, odd-layer exits and vertical returns obey the decoding identities')
for z in (0,1):
    lost={p[z]:1,p[1-z]:0}
    if any((M(a,l,b).subs(lost)).has(r[z]) for a in V if occ(a) for l in range(2) for b in V):
        raise AssertionError('unreachable row should be invisible')
    if any(weight(a,b).subs(lost)!=0 for a in V if occ(a) for b in V if not occ(b) and b[2]==z):
        raise AssertionError('background is reachable')
check(True,'the exceptional layer has no incoming path from occupied sites and leaves its parameter free')

P,R=s.symbols('p r')
B=A.subs({p[0]:P,p[1]:P,r[0]:R,r[1]:R})
C=B.xreplace({P:R,R:P})
check(zero_mat(B*B-C*C) and zero_mat(B.T-C) and zero_mat(B.T*unit-unit),
      'swapped vertical parameters transpose the one-step kernel and preserve its exact square')
for i,a in enumerate(V):
    for j,b in enumerate(V):
        if occ(a)!=occ(b):value=0
        elif a[2]!=b[2]:value=((1-P)*R+P*(1-R))/2
        else:value=(1-P)*(1-R)/2+int(i==j)*P*R
        if not zero((B*B)[i,j]-value):raise AssertionError((a,b))
        if sum(x!=y for x,y in zip(a,b))==1:
            delta=(P-R) if a[2]!=b[2] else (R-P)/2
            if not zero((B-C)[i,j]-(1 if occ(a) else -1)*delta):raise AssertionError((a,b))
check(True,'all 64 two-step entries and all directed nearest-neighbor differences agree with the proof')
check(zero_mat((B-C)*unit),'the antisymmetric difference is divergence-free')
f=B.subs({P:0,R:1})
check(f!=f.T and f*f==f.T*f.T and all(sum(int(x!=0) for x in f.row(i))==(2 if occ(a) else 1)
                                      for i,a in enumerate(V)),
      'opposite directed supports have identical endpoint weights and the predicted exit counts')

pi,gplus,gminus,F,a,m,b=s.symbols('pi gplus gminus F a m b')
check(zero((1-pi)**2-pi**2-(1-2*pi)),'binary mismatch difference')
check(zero((1-gplus-gminus)*a+gplus+F-(a+gplus*(1-a)-gminus*a+F)),
      'affine reduction before clipping')
check(zero(m*b+b-b*(m+1)) and zero((m+1).subs(m,1-gplus-gminus)-(2-gplus-gminus)),
      'interior return factor and sum of propensities')
check(zero((m*b+b).subs(m,-1)) and zero((m+b).subs({m:-1,b:1})),
      'endpoint and interior closures at saturation of both unit propensity bounds')

