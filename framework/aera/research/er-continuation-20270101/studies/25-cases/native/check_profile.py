"""Offline tests for factor records, clipped activation inequalities and dense-return derivatives."""
from fractions import Fraction as Q
from itertools import product
from math import prod
import sympy as S

if not __debug__:
    raise RuntimeError('Run without -O')

def factor_change(old,new):
    """Decompose one five-factor share difference in source order."""
    if len(old)!=5 or len(new)!=5:
        raise ValueError('Require five factors')
    return tuple((new[k]-old[k])*prod(new[:k])*prod(old[k+1:]) for k in range(5))

def longest_chain(rows,error=0):
    """Use exact (current, successor) observations. Return row indices in increasing order of increment."""
    if error<0:raise ValueError('Error bound must be nonnegative')
    obs=[]
    for i,(a,b) in enumerate(rows):
        if not 0<=a<=1 or not 0<=b<=1:raise ValueError('Activation outside [0,1]')
        obs.append((a,b-a,i))
    obs.sort()
    paths=[]
    for k,(a,d,i) in enumerate(obs):
        parents=[paths[j] for j in range(k) if d-obs[j][1]>2*error]
        paths.append(max(parents,key=len,default=())+(i,))
    return max(paths,key=len,default=())

def step(a,s,b):
    return min(1,max(0,(1-s)*a+b))

def zero(expr):
    assert S.expand(expr)==0,expr

f=S.symbols('f:5'); F=S.symbols('F:5')
zero(sum(factor_change(f,F))-prod(F)+prod(f))
p,q,r=S.symbols('p q r')
zero((q-p)+(r-q)-(r-p))
assert sum(factor_change((1,0,1,1,0),(1,1,1,1,1)))==1
print('PASS five-factor finite difference including zeros and telescoping history')

# Exact test grid probes clipping, including reversed raw slopes. No grid value is used as a rate law.
levels=[Q(i,4) for i in range(5)]
states=[(a,step(a,s,b)-a,s,b) for a,s,b in product(levels,range(4),[Q(i,2) for i in range(-2,9)])]
hits=0
for a,d,s,b in states:
    for A,D,T,B in states:
        if a>=A and d>D:
            assert all((b-B)-z*(s-T)>=d-D for z in (a,A))
            hits+=1
assert hits>0
S1,S2,G,H,W,g,h,w,z=S.symbols('S1 S2 G H W g h w z')
zero((G+W)-(g+w)-z*((G+H)-(g+h))-((1-z)*(G-g)-z*(H-h)+W-w))
print('PASS signed clip bound at both endpoints on',hits,'ordered comparisons and exact propensity identity')

# A reference order-type test for all 0<L<U. No physical amplitude is selected.
U,L=S.symbols('U L',positive=True)
delta=S.Symbol('delta',positive=True)
zero((U-(L+delta)).subs(U,L+delta))
rows=[(U,U),(U,L),(L,U)]
assert [S.simplify((b-a).subs(U,L+delta)) for a,b in rows]==[0,-delta,delta]
assert longest_chain([(1,1),(1,0),(0,1)])==(1,0)
assert len(longest_chain([(1,1),(1,0),(0,1)],Q(1,2)))==1
assert longest_chain([])==()
print('PASS reference order requires two different effective rate pairs and handles equality at the error margin')

A,y,C,R,P,g,U,t=S.symbols('A y C R P g U t')
# Vary the preceding slice alone in the tangent direction. The curve on the torus can have higher order terms.
R0=R+t**2*S.Symbol('u')
P0=P+t+t**2*S.Symbol('v')
g0=g+t**2*S.Symbol('w')
Y=(A-y*R0**2-C*g0**2)*R0-P0
a=U*R0**2; b=U*Y**2
for expr in (a,b,b-a):
    target=0 if expr==a else -2*U*Y.subs(t,0)
    zero(S.diff(expr,t).subs(t,0)-target)
print('PASS bridge tangent, successor and increment derivatives. No numerical run certifies dense returns.')
