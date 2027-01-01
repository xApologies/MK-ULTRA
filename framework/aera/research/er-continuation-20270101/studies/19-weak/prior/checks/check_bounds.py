"""Arithmetic guard checks on the effective stability proof. The analysis is in normal_form.md."""
import sympy as s
from math import comb
if not __debug__:raise RuntimeError('Enable assertions')
q=s.Rational
d=11
b,n,v,u,w=s.symbols('b n v u w',positive=True)
assert s.simplify(1-b/(2*b-1)-(b-1)/(2*b-1))==0
assert d*q(2,16*d)/(1-q(2,16*d))<q(1,4)
assert 1+q(1,12)+q(1,12)**2<q(11,10)
assert q(11,10)**2/(1-q(11,20))<4
assert s.sqrt(d)*(q(1,96*d)+q(1,96*d)**2)<1
assert q(5,16)+q(1,4)<q(3,4)
# Coefficient majorization at a range of orders, in addition to the symbolic bound.
p=[1]
for k in range(1,40):
    p=[sum(p[i-j] for j in (0,1,2) if 0<=i-j<len(p)) for i in range(len(p)+2)]
    assert all(a<=comb(k+i-1,i)<=(k+i)**i for i,a in enumerate(p))
# Mixed product estimate for circulating currents and site-invariant error norm.
eta=s.symbols('eta',positive=True)
assert s.expand((1+eta)**2*(3+2*eta)**2-9-((2*eta+eta**2)*(3+2*eta)**2+2*eta*(3+2*eta)+6*eta))==0
assert s.expand(u*u-u*(u-v)+(u-v)**2-(u*u-u*v+v*v))==0
assert max(i*i-i*j+j*j for i in [-1,1] for j in [-1,1])==3
# Spectral and sign convention on a chronological pair.
Q=[2,-1,-1]
def h(j,n):return (-1)**int(n%2)*Q[(j-n)%3]
for j in range(6):
    for m in range(6):
        assert h(j,m-1)*h(j+1,m)-h(j,m)*h(j+1,m-1)==-3
print('PASS majorant, geometric tail and first-exit arithmetic. All chronological areas are -3')
print('PASS site norm and mean-current envelopes. Nonlinear theorem requires the stated spectral hypotheses')
