"""Exact, read-only three-snapshot predictor. Each input vector has six site amounts in ring order."""
import sympy as S

def predict(oldest,previous,now):
    """Project the stated pure-wave branch. No current, phase or future inputs."""
    if any(len(v)!=6 for v in (oldest,previous,now)):raise ValueError('Need three six-site slices')
    h=[list(map(S.sympify,v)) for v in (oldest,previous,now)]
    def eq(x,y):return S.simplify(x-y)==0
    def require(ok,text):
        if not ok:raise ValueError(text)
    avg=[sum(col)/3 for col in zip(*h)]
    d=[[S.simplify(row[j]-avg[j]) for j in range(6)] for row in h]
    a=[S.simplify(S.sqrt(S.Rational(2,3)*sum(row[j]**2 for row in d))) for j in range(6)]
    require(a[0].is_positive is True and all(eq(z,a[0]) for z in a),'No common nonzero oscillation amplitude')
    for row in d:
        require(all(eq(row[j],row[j+3]) for j in range(3)) and eq(sum(row),0),'Not a centered antipodal pattern')
    shifts=[k for k in (-1,1) if all(eq(d[i][j],d[i-1][(j-k)%6]) for i in (1,2) for j in range(6))]
    require(len(shifts)==1,'Need a unique advancing pattern')
    k=shifts[0]
    send=[S.simplify(a[j]-d[0][j]) for j in range(6)]
    receive=[S.simplify(a[j]-d[2][j]) for j in range(6)]
    require(all(eq(receive[j],send[(j+k)%6]) for j in range(6)),'Inconsistent destinations')
    require(all(x.is_nonnegative is True for x in send),'Negative movement')
    # j is the positive bond start. A position offset is not counted as transferable.
    signed=[-send[(j+1)%6] if k==1 else send[j] for j in range(6)]
    stock=[3*a[j]+d[2][j] for j in range(6)]
    require(all((stock[j]-send[j]).is_nonnegative is True for j in range(6)),'Insufficient wave amount')
    return {'shift':k,'send':send,'receive':receive,'signed':signed,'oscillation':a[0],
            'fraction':[S.simplify(m/c) for m,c in zip(send,stock)],
            'next':[S.simplify(h[2][j]+receive[j]-send[j]) for j in range(6)]}
