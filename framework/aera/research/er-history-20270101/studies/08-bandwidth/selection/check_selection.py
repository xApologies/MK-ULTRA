"""Closed one-turn paths at all phases, weighted trace count and exact return-law test."""
from itertools import combinations
from collections import Counter
from math import comb,factorial
import sympy as S
from fractions import Fraction as F
def zero(q):
    t=S.factor(q)
    assert t==0,t
a,b=S.symbols('a b',real=True)
def right(v):return (-v[1],v[0]-v[1])
G=a*a-a*b+b*b
data=[(a,b),right((a,b)),right(right((a,b)))]
A=[(2*u-v)**2/G for u,v in data]
C=[(7*u*u-10*u*v+7*v*v)/G for u,v in data]
zero(sum(A)-6)
zero(sum(q*q for q in A)-18)
zero(sum(A[i]*A[i-1] for i in range(3))-9)
for i in range(3):
    zero(C[i]+A[(i+1)%3]-8)
    zero(C[i]-A[i]-2-A[i-1])
    zero(A[i]*(A[i]-3)**2-S.prod(A))
    zero(4-A[i]-(3*data[i][1]**2)/G)
# Relative gross weights for a move followed by an opposite-residue wait.
Pc=S.prod(A)
zero(S.prod(C)-200+Pc)
zero(S.prod(2+q for q in A)-50-Pc)
for i in range(3):
    r=A[i]/C[i]
    w=(C[(i+1)%3]-A[(i+1)%3])/C[(i+1)%3]
    zero(r*w-(25*A[i]-Pc)/(200-Pc))
print('PASS arbitrary pure phase, stock identities, cubic relation, and edge-pair products')
r0,r1,r2,w0,w1,w2,z,t=S.symbols('r0 r1 r2 w0 w1 w2 z t')
B=r0*w1+r1*w2+r2*w0
V=w0*w1*w2
U=r0*r1*r2
T=S.Matrix([[0,z*r0,w0],[w1,0,z*r1],[z*r2,w2,0]])
zero((S.eye(3)-t*T).det()-(1-t*t*z*B-t**3*(V+z**3*U)))
counts=[]
for k in (0,1,2):
    m=6-3*k
    l=k+2
    counts.append(F(18*factorial(m+k+l-1),factorial(m)*factorial(k)*factorial(l)))
assert counts==[63,360,45]
# Directly count all move triples from every reduced root, no determinant algorithm.
direct=Counter()
for moves in combinations(range(18),6):
    for start in range(3):
        actions=[0,0,0]
        s=start
        waits=[0,0,0]
        for i in range(18):
            if i in moves:
                actions[s]+=1
                s=(s+1)%3
            else:
                waits[s]+=1
                s=(s-1)%3
        assert s==start and all(waits[i]==2+actions[i-1] for i in range(3))
        direct[tuple(actions)]+=1
assert sum(direct.values())==3*comb(18,6)
u,v,w=S.symbols('u v w')
dtotal=u+v+w
product=u*v*w
h=63*dtotal**6+360*dtotal**3*product+45*product**2
assert S.Poly(h,u,v,w).as_dict()==dict(direct)
print('PASS trace formula on all',sum(direct.values()),'unrestricted six-move words across three reduced roots')
delta=(360*dtotal**3*product+90*product**2)/h
zero(u*h.diff(u)/h-((6-3*delta)*u/dtotal+delta))
p,q,g=S.symbols('p q g')
zero((6-3*g)*(25*q-p)/(150-3*p)+g-q-(q-2)*(p-25*g)/(50-p))
rho=p*(50+p)*(200-p)/(27*(50-p)**3)
zero(rho-(p*(50+p)/(200-p)**2)/((150-3*p)/(200-p))**3)
assert F(25*6*54*200,27*46**3)<1
assert S.Poly(6*t*(63+360*t+45*t**2)-360*t-90*t*t,t).all_coeffs()[:-1]==[270,2070,18]
print('PASS consistency defect, strict exclusion for nonzero product, and zero-edge return limit')
# Positive circulation decomposition, all pure phases.
for s0 in range(3):
    # Six round trips from residue s0, with two separated wait tours.
    word='MW'*3+'WWW'+'MW'*3+'WWW'
    assert len(word)==18 and 'WWWWWW' not in word*2
    s=s0
    moving=[0]*3
    holding=[0]*3
    for ch in word:
        if ch=='M':moving[s]+=1;s=(s+1)%3
        else:holding[s]+=1;s=(s-1)%3
    assert moving[s0]==6 and all(holding[i]==2+moving[i-1] for i in range(3))
print('PASS constructive all-phase 18-step transport independent of the word-product hypothesis')
# Before normalization, a retained survival factor can change the phase test.
f=(360*t+90*t**2)/(63+360*t+45*t**2)
num,den=S.fraction(S.cancel(S.diff(f,t)))
assert all(k>0 for k in S.Poly(num,t).all_coeffs())
assert all(k>0 for k in S.Poly(den,t).all_coeffs())
M=S.symbols('M:3')
B0=S.symbols('B:3',positive=True)
h=S.symbols('h')
Z=[B0[i-2]/(M[i-2]-h) for i in range(3)]
for i in range(3):
    zero(Z[i]*Z[(i+1)%3]*B0[i]/(M[i]-h)-S.prod(B0)/S.prod(k-h for k in M))
print('PASS varying primitive survival, monotonicity and required relative acceptance masses')
