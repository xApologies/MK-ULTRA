"""Exact r19 two-slice modal storage on the six-site comparison."""
from collections import Counter
from csv import DictReader
from itertools import product
from pathlib import Path
import sympy as S
if not __debug__:
    raise RuntimeError("Enable assertions")
base=Path(__file__).resolve().parents[1]/'input'
def rows(name):
    with (base/name).open(newline='') as f:
        return list(DictReader(f))
J={(int(a['n']),int(a['j'])):a for a in rows('joint_history.csv')}
assert len(J)==108
def get(n,j,col):
    return S.Integer(J[n%18,j%6][col])
def q(n,j):return get(n,j,'H_over_h')
def pi(n,j):return q(n,j)-q(n-1,j)
def gap(n,j,k):return q(n,j)-q(n,k)
def V(n,j):return (q(n+1,j)-q(n-1,j))/2
x=S.Symbol('x',positive=True)
def K(n,j,k):
    assert abs(k-j)==1
    return (x**2 if (min(j,k)-n)%3==1 else S.Integer(1))/3
def T(n,j):return pi(n,j)**2/2
def bond(n,j,k):
    return K(n-1,j,k)*gap(n-1,j,k)*gap(n,j,k)/2
def B(n,j):return (bond(n,j,j-1)+bond(n,j,j+1))/2
def flux(n,j,k):return K(n,j,k)*gap(n,j,k)*(V(n,j)+V(n,k))/2
def zero(expr):assert S.expand(expr)==0,expr
# D2 equals the saved branch. A positive angular norm implies both weak gaps vanish.
I=S.eye(6)
D=S.Matrix(6,6,lambda i,j:int(i==j)-int((i+1)%6==j))
M=2*I-D.T*D/3
G=[I.row_join(S.zeros(6)),S.zeros(6).row_join(I)]
C=S.zeros(0,12)
for n in range(6):
    if n>1:G.append(M*G[-1]-G[-2])
    C=C.col_join((D*G[n])[[j for j in range(6) if (j-n)%3==1],:])
    assert C.rank()==[2,4,6,7,8,9][n]
W=S.Matrix(12,3,lambda i,j:[1,i//6,q(i//6,i%6)][j])
assert C*W==S.zeros(12,3) and W.rank()==3
print('PASS common-bridge rank 9. Constant, drift and q span the aligned field kernel')
eps=S.Rational(3,4)   # crossing amount for a single unweighted unit amplitude
u,v=S.symbols('assigned_in assigned_out')
E=S.Rational
for n,j in J:
    p=(j-n)%3
    assert (-1)**n*pi(n,j)==(1,-2,1)[p]
    assert (-1)**n*pi(n+1,j)==(-1,-1,2)[p]
    assert pi(n,j)!=0
    zero(pi(n+1,j)-pi(n,j)+sum(K(n,j,k)*gap(n,j,k) for k in (j-1,j+1)))
    assert T(n,j)/eps==[E(2,3),E(8,3),E(2,3)][p]
    assert B(n,j)/eps==[1,0,1][p]
    assert 4*(T(n,j)+B(n,j))==get(n,j,'C_in_units36')
    assert 4*flux(n,j,j+1)==get(n,j,'F_to_jplus1_units36')
    assert 4*flux(n,j,j-1)==get(n,j,'sent_to_jminus1_units36')
    assert 4*(T(n,j)+B(n,j)-flux(n,j,j-1))==get(n,j,'held_units36')
    zero(T(n+1,j)-T(n,j)+sum(K(n,j,k)*gap(n,j,k)*V(n,j) for k in (j-1,j+1)))
    for k in (j-1,j+1):
        d=K(n,j,k)*gap(n,j,k)
        zero((K(n,j,k)-K(n-1,j,k))*gap(n-1,j,k)*gap(n,j,k))
        zero(bond(n+1,j,k)-bond(n,j,k)-d*(V(n,j)-V(n,k)))
        a,b=bond(n,j,k),bond(n+1,j,k)
        fa=d*V(n,j)-v*b+u*a
        fb=-d*V(n,k)-(1-v)*b+(1-u)*a
        zero(fa+fb)
        zero(fa.subs({u:E(1,2),v:E(1,2)})-flux(n,j,k))
        if d==0: assert a==b==fa==0
        if p==0:
            assert V(n,j)==0 and pi(n+1,j)==-pi(n,j) and pi(n+2,j)==2*pi(n+1,j)
            if k==j-1:
                assert b==0 and a==2*eps
                zero(T(n,j)+u*a-fa-2*eps/3)
            else:
                assert a==0 and b==2*eps
                zero(fa+2*v*eps)
    if p==1:assert B(n,j)==0
for n in range(18):
    assert sum(pi(n,j) for j in range(6))==0
    assert sum(T(n,j)+B(n,j) for j in range(6))==9
print('PASS all 108 counts. Kinetic retention 2/3 independent of arbitrary endpoint allocation and verified signed reread')
# Angle pair. In unweighted per-slot momenta P, right multiplication by C maps the pair.
C=S.Matrix([[2,0],[-1,S.sqrt(3)],[-1,-S.sqrt(3)]])/S.sqrt(2)
s,a,b,h=S.symbols('s a b h',real=True)
f=s*S.ones(3,1)+C*S.Matrix([a,b])
for p in (S.Integer(1),-S.Integer(2),-S.Integer(1),S.Integer(2)):
    P=p*f
    assert (C.T*P/(3*p)).applyfunc(S.expand)==S.Matrix([a,b])
    assert (P.dot(P)/6).diff(a).subs({a:0,b:0})==0
    assert (P.dot(P)/6).diff(b).subs({a:0,b:0})==0
    assert P.applyfunc(lambda w:w**2/6).jacobian([a,b]).subs({a:0,b:0,s:h}).rank()==2
    A=C*2; B=C*p
    assert A.T*B-B.T*A==S.zeros(2)
print('PASS class momentum inverse, rank two in indexed energy at nonzero scalar and zero in its sum')
# A static comparison relabeling only. w0+w1+w2=3.
w0,w1,l=S.symbols('w0 w1 l')
w=[w0,w1,3-w0-w1]
def Q(i,t):
    return S.Integer(0) if i==t else 1+l*(w[t]-w[3-i-t])
for i in range(3):
    zero(sum(Q(i,t) for t in range(3))-2)
    assert S.solve(sum(Q(t,i) for t in range(3))-2*w[i],l)==[E(2,3)]
l=E(2,3)
rules=rows('decisions.csv')
for case in range(1,8):
    R=[r for r in rules if int(r['row'])==case]
    N=Counter((int(r['s']),int(r['r'])) for r in R)
    moves=Counter((int(r['s']),int(r['r'])) for r in R if r['next']=='M')
    assert len(R)==18 and set(N)==set(product(range(3),repeat=2))
    assert [key for key in N if N[key]==moves[key]]==[(0,2)]
    for j,n in product(range(3),repeat=2):
        p=(j-n)%3
        i=(2-j)%3
        total=0
        for t in range(3):
            r=(t+n)%3
            assert N[p,r]==2-int(i==t)+int(p==1)
            assert moves[p,r]==int(p!=2)
            stock=Q(i,t)+(1+int(p==1))*w[t]
            total+=stock
            held=stock-moves[p,r]*w[t]
            if N[p,r]==moves[p,r]:zero(held)
            nxt=Q(i,t)+(1+int((p-1)%3==1))*w[t]
            zero(nxt-held-moves[(p+1)%3,r]*w[t])
            assert stock.subs({w0:1,w1:1})==N[p,r]
        zero(total-get(n,j,'C_in_units36'))
print('PASS alternative static allocation on all seven tables. This changes local class kinetic readings')
