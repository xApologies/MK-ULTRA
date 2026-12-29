"""Exact inverse for ER100 (11c)-(11e), with no fixed physical scale.

Call recover(rows) with a nested dictionary {occupied_start: {occupied_end: exact_weight}}.
A site key is an (x,y,z) tuple of zeros and ones. Include the complete four by
four block of two-step weights. Use integers, fractions or SymPy rationals
and exact algebraic numbers. This function is for known entries. The proof
with free symbols is in weights.py. A branch failure rejects this comparison
only. It says nothing about general native admission or other geometries.
"""
from itertools import product
import sympy as s

sites=list(product((0,1),repeat=3))
occupied=[v for v in sites if sum(v)%2==0]
def exact(val):
    # Convert numbers without parsing user strings.
    if isinstance(val,(str,bytes,float)):
        raise TypeError('Use exact numbers, without strings or floats.')
    x=s.sympify(val,strict=True)
    if x.has(s.Float) or x.is_number is not True or x.is_real is not True:
        raise ValueError('A real exact number is required.')
    return x

def check_positive(x):
    if s.simplify(x).is_positive is not True:
        raise ValueError('Strict positivity failed or could not be certified.')

def recover(rows):
    if set(rows)!=set(occupied) or any(set(rows[v])!=set(occupied) for v in occupied):
        raise ValueError('Supply all ordered occupied endpoint pairs.')
    t={v:{w:exact(rows[v][w]) for w in occupied} for v in occupied}
    U,F={},{}
    for z in range(2):
        v,w=[v for v in occupied if v[2]==z]
        U[z]=2*t[v][w]
        F[z]=t[v][v]-t[v][w]
        for a in (U[z],F[z],1-U[z],1-F[z]):
            check_positive(a)
    k=s.sqrt(F[0]*F[1]/(U[0]*U[1]))
    p,r={},{}
    for z in range(2):
        f=F[1-z]
        p[z]=s.simplify(k*(1-U[z]-f)/(f+k*(1-f)))
        check_positive(p[z])
        check_positive(1-p[z])
        r[z]=s.simplify(1-U[z]/(1-p[z]))
        check_positive(r[z])
        check_positive(1-r[z])
    def odds(x): return x/(1-x)
    if s.simplify(odds(p[0])*odds(p[1])-odds(r[0])*odds(r[1]))!=0:
        raise ValueError('The odds products disagree.')
    # Compute W/H0, never an absolute strength.
    Hratio=[s.S.One,s.simplify(odds(p[0])/odds(r[1]))]
    Vratio=[2*odds(p[0]),2*odds(r[0])]
    def ratio(v,w):
        if sum(x!=y for x,y in zip(v,w))!=1:return s.S.Zero
        return Hratio[v[2]] if v[2]==w[2] else Vratio[sum(v[:2])%2]
    R=s.Matrix(8,8,lambda i,j:ratio(sites[i],sites[j]))
    A=s.diag(*(1/d for d in R*s.ones(8,1)))*R
    B=A*A
    for v in occupied:
        for w in occupied:
            if s.simplify(B[sites.index(v),sites.index(w)]-t[v][w])!=0:
                raise ValueError('Forward projection disagrees with at least one supplied pair.')
    return {'site_order':tuple(sites),'W_over_H0':R,'A':A,'p':p,'r':r}

