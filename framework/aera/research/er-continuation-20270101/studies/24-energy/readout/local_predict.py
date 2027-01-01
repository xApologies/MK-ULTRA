"""Exact D2 readout from signed site work and local fields. No selected constants.
Rows have keys -2,-1,0,1. Inner keys -1,0,1,2 mean sites i-1,i,i+1,i+2.
The two outer times need only the central sites. Work is central-time S_i,S_{i+1}
in the symmetric wave balance divided by h^2. Index +1 is the decision cut.
Inputs must be exact real numeric values. Sign, History and binding checks
that require external measurements remain the caller's responsibility.
"""
import sympy as s

def _number(x):
    q=s.sympify(x)
    if q.is_number is not True or q.is_real is not True or q.has(s.Float):
        raise ValueError('Use exact real numbers')
    return q

def _ratio(a,b):
    b=s.simplify(b)
    if b.is_zero is not False:raise ValueError('Singular work or field read')
    return s.simplify(a/b)

def forces(X,work):
    """Return (current force, preceding force, determinant), current refers to t=0."""
    f=lambda t,j:_number(X[t][j])
    g=lambda t,j:f(t,j)-f(t,j+1)
    z=lambda t,j:3*(2*f(t,j)-f(t-1,j)-f(t+1,j))
    h=lambda t,j:g(t,j-1)+g(t,j)
    a,b,d,e=h(-1,0),-h(0,0),h(-1,1),-h(0,1)
    det=s.simplify(a*e-b*d)
    p,q=map(_number,work)
    L=12*p+g(-1,-1)*z(0,0)-g(0,-1)*z(-1,0)
    B=12*q-g(-1,1)*z(0,1)+g(0,1)*z(-1,1)
    return _ratio(e*L-b*B,det),_ratio(a*B-d*L,det),det

def read(X,work):
    """Return (preceding strength, current strength) in units u^2, before decision."""
    r,b,_=forces(X,work)
    pair=tuple(_ratio(weighted,_number(X[t][0])-_number(X[t][1])) for t,weighted in [(-1,b),(0,r)])
    if not all(v.is_positive is True for v in pair):
        raise ValueError('Outside positive branch')
    return pair

def advance(r,b,gap,A,y,C):
    return s.simplify((A-y*r**2-C*gap**2)*r-b)

def predict(X,work,coeff):
    """Return (decision-cut strength, successor strength), using no data after decision."""
    A,y,C=map(_number,coeff)
    if any(v.is_positive is not True for v in (A-2,y,C)):
        raise ValueError('Require the positive reference branch of D2')
    b,r=map(s.sqrt,read(X,work))
    ans=[]
    for t in (0,1):
        gap=_number(X[t][0])-_number(X[t][1])
        b,r=r,advance(r,b,gap,A,y,C)
        if r.is_positive is not True:raise ValueError('Outside positive branch')
        ans.append(s.simplify(r**2))
    return tuple(ans)
