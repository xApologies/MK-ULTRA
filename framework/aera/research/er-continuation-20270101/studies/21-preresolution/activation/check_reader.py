"""Compare supplied opening, closure and neighbor triples in received order."""
import sympy as s
from fractions import Fraction as F
import itertools,csv
from pathlib import Path
def prepare(triple):
    p,q,r=map(F,triple)
    return 1-p-q,p+r
def apply(a,t):
    slope,u=prepare(t)
    return max(F(0),min(F(1),slope*a+u))
def run(a,xy):
    a=F(a)
    if not 0<=a<=1:raise ValueError('initial activation outside [0,1]')
    for t in xy:a=apply(a,t)
    return a
def compare(a,X,Y,suffix=()):
    """Return exact XY and YX outputs and difference after common suffix."""
    suffix=tuple(suffix)
    l=run(a,(X,Y)+suffix)
    r=run(a,(Y,X)+suffix)
    return l,r,l-r
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    a,b,x,y,u,v,p,q,r,t=s.symbols('a b x y u v p q r t')
    def step(a,p,q,r):return (1-p-q)*a+p+r
    assert s.expand(step(a,p,q,r)-step(a,p+t,q-t,r-t))==0
    X=lambda z:(1-x)*z+u
    Y=lambda z:(1-y)*z+v
    assert s.expand(Y(X(a))-X(Y(a))-x*v+y*u)==0
    assert s.expand(step(Y(X(a)),p,q,r)-step(X(Y(a)),p,q,r)-(1-p-q)*(x*v-y*u))==0
    print('PASS direct rate ambiguity, interior swap determinant and propagation through a shared context')
    # Endpoints of activation domain and signed forcing controls. No rates selected for the wave.
    triples=tuple(itertools.product((0,1),(0,1),(-1,0,1)))
    for X,Y in itertools.product(triples,repeat=2):
        for a in (F(0),F(5,8),F(1)):
            L,H,d=compare(a,X,Y)
            for z in triples:
                m,c=prepare(z)
                A=m*L+c
                B=m*H+c
                dl,dh,d1=compare(a,X,Y,(z,))
                same=A==B or max(A,B)<=0 or min(A,B)>=1
                assert (d1==0)==same
                eta=F(0) if A==B else d1/(A-B)
                assert 0<=eta<=1 and d1==eta*m*d
    print('PASS clipped suffix cases and exact erasure criterion')
    h=s.Symbol('h',positive=True)
    for order in [(4,1),(4,3)]:
        C=[F(z,36) for z in [5,8,5,5,8,5]]
        for j in order:C[j]-=F(1,12);C[j-1]+=F(1,12)
        assert C[1]==C[2]
        for k,j in [(1,0),(2,3)]:
            assert s.expand(h*abs(C[j]-C[k])-h/12)==0
            assert s.cancel(h*(C[j]-C[k])/h)==(1 if order[-1]==1 else -1)*s.Rational(1,12)
    print('PASS equal endpoint stresses and opposite signed incoming sums under isolated pair conditions')
    with (Path(__file__).resolve().parents[1]/'exposure/results.csv').open() as f:rows=list(csv.DictReader(f))
    for mode,N,M in [('endpoint',0,0),('second_and_end',6,0),('debits',16,6),('all',24,6)]:
        z={d['word']:F(d['candidate_strength']) for d in rows if d['schedule']==mode}
        swaps=[(i,j) for i,j in itertools.combinations(z,2) if any(i[:k]+i[k:k+2][::-1]+i[k+2:]==j for k in range(5))]
        assert len(swaps)==30
        donors=[(i,j) for i,j in swaps if i[:2]==j[:2][::-1] and set(i[:2])==set('14')]
        assert len(donors)==6
        assert sum(z[i]!=z[j] for i,j in swaps)==N and sum(z[i]!=z[j] for i,j in donors)==M
    print('PASS 30 adjacent swaps. Pooled strength changes for 0, 6, 16, 24 swaps. Of six donor swaps, 0, 0, 6, 6.')

