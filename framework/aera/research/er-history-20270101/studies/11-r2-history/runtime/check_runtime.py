"""Exact identities for the reconstructed constant-surface pair. Standard library only."""
from fractions import Fraction as F
from itertools import product
k=F(3,25)
def step(a,b,q):return (a-q*(a-b),b+q*(a-b))
def invert(x,y,q):
    d=(x-y)/(1-2*q)
    return ((x+y+d)/2,(x+y-d)/2)
for a,b,s in product([0,1,3,5,8],repeat=3):
    q=k*F(s,8)
    x,y=step(a,b,q)
    assert F(19,25)<=1-2*q<=1
    assert x+y==a+b and x-y==(a-b)*(1-2*q)
    assert invert(x,y,q)==(a,b)
    assert q*x+q*y==q*a+q*b
    assert a*a+b*b-x*x-y*y==2*q*(1-q)*(a-b)**2
    assert step(b,a,q)==(y,x)
print('PASS 125 rational controls. Pair inverse, exchange sum invariance, swapping and squared-norm loss.')
for m in range(1,4):
    assert 4*(1-(1-2*k)**m)<3
    x,y=F(8),F(5)
    for _ in range(m):x,y=step(x,y,k)
    assert x-y==3*(1-2*k)**m
    assert F(8)-x<3
assert 4*(1-(1-2*k)**3)==F(35064,15625)
assert 8*k==F(24,25)<3 and 3*k==F(9,25)<3
print('PASS first exchange and all three cycles together cannot send three net units from an eight-unit donor under the archived fixed-channel comparison.')
