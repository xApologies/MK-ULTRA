"""Exact fixed-sector checks. Weighted arc coordinates remove all square roots."""
import sympy as s
from sympy import Rational as Q
if not __debug__:raise RuntimeError('Use assertions')
# r19 Fig. 2.1. These inputs are only the archived example.
n=32
speed=Q(13,25)
W=s.zeros(n)
for i in range(n):
    for k in (1,-1,2,-2):W[i,(i+k)%n]=1 if abs(k)==1 else Q(1,5)
I=s.eye(n)
d=W*s.ones(n,1)
A=speed**2*(s.diag(*d)-W)
P=I-A/2
assert 2*speed**2*max(d)<4
assert P==P.T and min(P)>=0 and P*s.ones(n,1)==s.ones(n,1)
arcs=[(i,j)for i in range(n)for j in range(n)if P[i,j]]
m=len(arcs);index={e:h for h,e in enumerate(arcs)}
# Change basis |i,j> to sqrt(Pij) |i,j>. Inner product becomes diagonal R.
R=s.SparseMatrix(m,m,{(h,h):P[i,j]for h,(i,j)in enumerate(arcs)})
T=s.SparseMatrix(m,n,{(h,i):1 for h,(i,j)in enumerate(arcs)})
S=s.SparseMatrix(m,m,{(h,index[j,i]):1 for h,(i,j)in enumerate(arcs)})
Tstar=T.T*R
U=S*(2*T*Tstar-s.eye(m))
assert Tstar*T==I and Tstar*S*T==P and U.T*R*U==R
assert Tstar*(U*U+s.eye(m))==2*P*Tstar*U
assert Tstar*U*T==P
assert T.row_join(S*T).rank()==2*n-1
assert Tstar*(U**2)*T==2*P*P-I
print('PASS r19 Figure 2.1. 32 sites, 160 directed records with holds, cyclic subspace dimension 63. Exact norm, one-step compression and operator recurrence on every input.')
# In the span of T v and S T v, writing p=1-d/2 for a modal eigenvalue d.
p=s.symbols('p',real=True)
B=s.Matrix([[0,-1],[1,2*p]])
G=s.Matrix([[1,p],[p,1]])
assert (B.T*G*B-G).applyfunc(s.expand)==s.zeros(2)
assert s.simplify(B+B.inv()-2*p*s.eye(2))==s.zeros(2)
a,b=s.symbols('a b',real=True)
co=G.inv()*s.Matrix([a,b])
assert s.simplify((co.T*G*co)[0]-(a*a+b*b-2*p*a*b)/(1-p*p))==0
# Signed incidence lift. Both signs of a singular value give the same cosine.
h=s.symbols('h',real=True)
assert s.trigsimp(s.expand_trig(s.cos(2*s.asin(h/2)))-(1-h*h/2))==0
print('PASS symbolic modal isometry, invariant scaling and signed incidence phase identity.')
