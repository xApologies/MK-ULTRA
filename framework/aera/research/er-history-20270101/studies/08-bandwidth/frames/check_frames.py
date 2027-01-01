"""Exact tests of frame covariance, temporal information and opposite D2 bond signs.

Angles in the comparison take integer sixths of a turn. The noncommuting
unit test uses exact quarter turns to check multiplication order only.
"""
from fractions import Fraction as F
from itertools import permutations, product
import sympy as S

# Test the group identities on independent incident and frame rotations.
I=S.eye(3)
X=S.Matrix([[1,0,0],[0,0,-1],[0,1,0]])
Y=S.Matrix([[0,0,1],[0,1,0],[-1,0,0]])
assert X*Y!=Y*X
for Z in (X,Y):assert Z.T*Z==I and Z.det()==1
A=[I,X,Y,X*Y,Y*X]
for u,v,G,h,k in product(A,repeat=5):
    U,V=h*u,k*v
    new=k*G*h.T
    assert V.T*new*U==v.T*G*u
    assert new==V*(v.T*G*u)*U.T
    # One independent material comparator transported with both endpoints.
    ref=X*Y
    assert U.T*(k*ref*h.T).T*V==u.T*ref.T*v
print('PASS noncommuting relative frame and independent comparator identities')

sites=range(6)
def rho(s,j,n):return (-2*s*j-n)%6
def connection(f):return [(f[(j+1)%6]-f[j])%6 for j in sites]
def state(s,n):return [rho(s,j,n) for j in sites]
def rel(u,v):return [(y-x)%6 for x,y in zip(u,v)]
def wave(s,j,n):return (2,1,-1,-2,-1,1)[rho(s,j,n)]
def gap(s,j,n):return wave(s,j,n)-wave(s,j+1,n)
def vel(s,j,n):return F(wave(s,j,n+1)-wave(s,j,n-1),2)
def flux(s,j,n):
    # On zero-gap bonds the coefficient cancels. The others have K=1/3.
    return F(gap(s,j,n),6*9)*(vel(s,j,n)+vel(s,j+1,n))
def material_sign(s,j,n):
    # R(-120 degrees) gives negative sine, R(+120 degrees) positive.
    return {2:1,4:-1}[(rho(s,j+1,n)-rho(s,j,n))%6]

h=[4*j%6 for j in sites]
assert h==rel(state(1,0),state(-1,0))
assert len(set(h))==3 and [j for j in sites if h[j]==0]==[0,3]
for n in range(-18,19):
    pos,neg=state(1,n),state(-1,n)
    assert rel(pos,neg)==h
    assert rel(state(1,0),pos)==rel(state(-1,0),neg)==[(-n)%6]*6
    assert rel(connection(pos),connection(neg))==connection(h)
    for j in sites:
        for s in (-1,1):
            assert material_sign(s,j,n)==-s
            assert flux(s,j,n)==-flux(-s,-j-1,n)
            assert wave(s,j,n+1)+wave(s,j,n-1)==wave(s,j,n)
            assert flux(s,j,n)==F(-s,12)*int(gap(s,j,n)!=0)
assert all(wave(1,j,0)==wave(-1,j,0) for j in sites)
assert all(gap(1,j,0)==gap(-1,j,0) for j in sites)
assert [36*flux(1,j,0) for j in sites]==[-3,0,-3]*2
assert [36*flux(-1,j,0) for j in sites]==[3,0,3]*2
assert [36*(flux(1,j-1,0)-flux(1,j,0)) for j in sites]==[0,-3,3]*2
print('PASS static local equivalence, equal present fields and strengths, opposite currents, nonzero divergence')

# Refine a simultaneous field readout into local re-expressions in every
# possible one-pass order. These are algebraic schedules, not admissions.
def at(f,g,m):
    f[m]=(f[m]-1)%6
    g[(m-1)%6]=(g[(m-1)%6]-1)%6
    g[m]=(g[m]+1)%6
    assert g==connection(f)
for schedule in permutations(sites):
    p=state(1,0); r=state(-1,0); a=connection(p); b=connection(r)
    for m in schedule:
        at(p,a,m);at(r,b,m)
        assert rel(p,r)==h and rel(a,b)==connection(h)
        assert rel(state(1,0),p)==rel(state(-1,0),r)
    assert p==state(1,1) and r==state(-1,1)
print('PASS every prefix of 720 algebraic one-pass schedules, including incident connections')
