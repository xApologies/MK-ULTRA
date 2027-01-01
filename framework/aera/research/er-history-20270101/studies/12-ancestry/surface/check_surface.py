"""Rational controls on the reconstructed surface and identical preparations. Uses the standard library."""
from fractions import Fraction as F
from itertools import product
# All coefficients below are literals from the pinned runner and pipeline input.
epsilon=F(1,10**12)
def norm(v):
    lo,hi=min(v),max(v)
    return tuple((x-lo)/(hi-lo) if hi-lo>=epsilon else F(0) for x in v)
def bdy(p):
    d=[abs(a-b) for a,b in zip(p,p[1:])]
    return tuple([d[0]]+[(a+b)/2 for a,b in zip(d,d[1:])]+[d[-1]])
controls=list(product([F(0),F(1,2),F(1)],repeat=4))
for p in controls:
    assert norm(bdy(p))==norm(bdy(tuple(1-x for x in p)))
    assert norm(p)==norm(tuple(F(9,10)*x+1 for x in p))
    for q in controls:
        assert norm(tuple(x+y for x,y in zip(p,q)))==norm(tuple(x+y+F(89,100) for x,y in zip(p,q)))
print('PASS 81 reflected persistence fields and 6561 normalized sums under uniform inherited corridor shift.')
def update(shell,m,strength):
    d=[F(0)]*len(shell)
    for i in range(len(d)-1):
        q=strength/6*(1+(m[i]+m[i+1])/F(20))*(shell[i]-shell[i+1])
        d[i]-=q;d[i+1]+=q
    return [a+b for a,b in zip(shell,d)]
def calc(t):
    z=(t*F(94,100)*F(90,100)*F(86,100)+F(14,100))*F(86,100)
    v=F(78,100)*z+F(22,100)
    assert 0<z<v<1
    a=F(30,100)/6*(1+z/20)
    h=F(32,100)/6
    b=h*(1+v/20)
    q=update([1,0,0,0],[z,0,0,0],F(30,100))
    r=update(q,[v,0,0,0],F(32,100))
    assert r==[1-a-b+2*a*b,a+b-2*a*b-a*h,a*h,0]
    assert sum(r)==1 and r[0]>r[1]>r[2]>epsilon>r[3]
    return r
low,high=calc(F(9,10)),calc(F(1))
assert high[0]<low[0] and high[1]>low[1] and high[2]>low[2] and high[3]==low[3]
# Clipped product before the cube root. Strict ordering suffices to compare normalized entries.
l,h=[[max(x,epsilon)/20 for x in shell] for shell in (low,high)]
assert h[0]<l[0] and h[1]>l[1] and h[2]>l[2] and h[3]==l[3] and h[0]>F(1,1000) and h[3]<F(1,10**9)
print('PASS exact inherited-ray control. Fixed floor, smaller maximum, both interior shell values larger. R1 changes strictly.')
