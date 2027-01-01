"""Exact signed finite-difference test. The caller must establish D2 and the reference independently."""
from pathlib import Path
import csv
import sympy as S
def recover(x,rows):
    """Return (y, s, b) for exact inputs or None if all rows are uninformative.
    Each supplied tuple is previous, current, following normalized amplitude and current signed field gap.
    With symbolic input the result is conditional on nonzero divisors and the stated sign checks.
    """
    x=S.sympify(x)
    if x.has(S.Float):raise TypeError('Use exact inputs')
    if x.is_positive is False or (1-x).is_positive is False:raise ValueError('Invalid reference')
    val=None
    for row in rows:
        old,r,new,g=map(S.sympify,row)
        if any(v.has(S.Float) for v in (old,r,new,g)): raise TypeError('Use exact inputs')
        if S.cancel(r)==0:
            if S.cancel(old+new)!=0:raise ValueError('Broken zero return')
            continue
        D=S.cancel(x*x-r*r+(1-x*x)*g*g/9)
        N=S.cancel((old+new)/r-2/x+(2/x-x-1)*g*g/9)
        if D==0:
            if N!=0:raise ValueError('Inconsistent zero-contrast row')
            continue
        if val is None:val=S.cancel(N/D)
        elif S.cancel(N-val*D)!=0:raise ValueError('Conflicting rows')
    if val is None:return None
    b=S.cancel(2/x-x-1-val*(1-x*x))
    if val.is_positive is False or b.is_positive is False:raise ValueError('Not in positive reference sector')
    return val,S.cancel(x**3*val),b

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    x,y,t,u,g,z=S.symbols('x y t u g z',positive=True)
    A=2/x+y*x*x
    b=2/x-x-1-y*(1-x*x)
    C=b/9
    J=lambda r,d:A-y*r*r-C*d*d
    D=x*x-t*t+(1-x*x)*g*g/9
    N=J(t,g)-2/x+(2/x-x-1)*g*g/9
    assert S.cancel(N-y*D)==0
    M=S.Matrix([[1,-1,-9],[1,-x*x,0],[1,-t*t,-g*g]])
    assert S.expand(M.det()**2-81*D**2)==0
    assert S.cancel((J(u,g)-J(t,g))/(t*t-u*u)-y)==0
    print('PASS paired equal-gap formula and complete determinant test')
    source=Path(__file__).resolve().parents[1]/'input/joint_history.csv'
    rr={(int(r['n']),int(r['j'])):r for r in csv.DictReader(source.open())}
    R=lambda n,j:1 if int(rr[n,j]['Q']) else x
    rows=[(R(n-1,j),R(n,j),R(n+1,j),int(rr[n,j]['gap_over_h'])) for n in range(1,17) for j in range(6)]
    assert len(rows)==96 and recover(x,rows) is None
    print('PASS 96 symbolic positive-reference rows. No coefficient recovered for any reference x.')
    altered=(1,t,t*J(t,0)-1,0)
    independent=(u,z,z*J(z,g)-u,g)
    inv=recover(x,[rows[0],rows[1],altered,independent])
    assert all(S.cancel(c-d)==0 for c,d in zip(inv,(y,x**3*y,b)))
    for bad in [[(1,x,1+t,0)],[(1,0,1,0)],[altered,(u,z,z*J(z,g)-u+t,g)]]:
        try:recover(x,bad)
        except ValueError:pass
        else:raise AssertionError('Invalid input was accepted')
    print('PASS independent symbolic rows recover true ratios. Inconsistent signs, zero return and conflicting rows rejected.')
