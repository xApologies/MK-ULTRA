"""ER113: conditional contrast identities for a fixed four-site interaction square.
All comparisons are symbolic or combinatorial. They supply no native activation,
orientation, physical coefficients, domain, or proof of admissibility.
"""
from collections import defaultdict
from itertools import product


class P(dict):
    """Sparse polynomials with integer coefficients and named indeterminates."""
    def __init__(self,x):
        if isinstance(x,str):x={(x,):1}
        if isinstance(x,int):x={():x}
        super().__init__((m,c) for m,c in x.items() if c)
    def __neg__(self):return P({m:-c for m,c in self.items()})
    def __add__(self,y):
        out=defaultdict(int,self)
        for m,c in P(y).items():out[m]+=c
        return P(out)
    __radd__=__add__
    def __sub__(self,y):return self+(-P(y))
    def __rsub__(self,y):return P(y)+(-self)
    def __mul__(self,y):
        out=defaultdict(int)
        for m,c in self.items():
            for n,d in P(y).items():out[tuple(sorted(m+n))]+=c*d
        return P(out)
    __rmul__=__mul__


V='ABCD'
E=('AB','DC','AD','BC')
K=P('kappa')


def step(X,a):
    F={e:K*a[e]*(X[e[0]]-X[e[1]]) for e in E}
    Y=dict(X)
    for e in E:
        i,j=e
        Y[i]-=F[e]
        Y[j]+=F[e]
    assert sum(Y.values())==sum(X.values())
    return Y,F


def signs(bits):
    f=dict(zip(V,bits))
    return tuple(f[i]^f[j] for i,j in E)


def after(a,par):
    return {e:(1-a[e] if bit else a[e]) for e,bit in zip(E,par)}


def coupled():
    X={u:P('x'+u) for u in V}
    a={e:P('a'+e) for e in E}
    ap={e:P('alt'+e) for e in E}
    Y,F=step(X,a)
    Yp,Fp=step(X,ap)
    z1,z2,z3,z4=(K*(ap[e]-a[e])*(X[e[0]]-X[e[1]]) for e in E)
    assert [Fp[e]-F[e] for e in E]==[z1,z2,z3,z4]
    assert [Yp[u]-Y[u] for u in V]==[-z1-z3,z1-z4,z4+z2,z3-z2]
    count=0
    # Compare all formal first flip patterns. Actual thresholds can restrict them.
    for f in product((0,1),repeat=4):
        b=after(a,signs(f))
        Z,J=step(Y,b)
        for fp in product((0,1),repeat=4):
            bp=after(ap,signs(fp))
            Zp,Jp=step(Yp,bp)
            for e,i,j in zip(E,signs(f),signs(fp)):
                term=(-1)**i*(ap[e]-a[e])
                assert bp[e]-b[e]==(term if i==j else 1-2*b[e]-term)
            d4=K*(bp['BC']*(z1-2*z4-z2)+(bp['BC']-b['BC'])*(Y['B']-Y['C']))
            d2=K*(bp['DC']*(z3-2*z2-z4)+(bp['DC']-b['DC'])*(Y['D']-Y['C']))
            assert d4==Jp['BC']-J['BC'] and d2==Jp['DC']-J['DC']
            assert Zp['C']-Z['C']==z4+z2+d4+d2
            count+=1
    assert count==256
    print('PASS coupled P1-P4 response, P2 correction, first C contribution and parity over 256 formal comparisons.')


def isolation():
    changes={signs(v) for v in product((0,1),repeat=4)}
    assert changes=={p for p in product((0,1),repeat=4) if sum(p)%2==0}
    for zero_cos in product((0,1),repeat=4):
        observable={tuple(d and not z for d,z in zip(p,zero_cos)) for p in changes}
        assert ((1,0,0,0) in observable)==(not zero_cos[0] and any(zero_cos[1:]))
    # lambda_k = change of affinity times the absolute incoming difference.
    a,b,c,d=map(P,'abcd')
    u,v,w,z=a+c,a+d,d+b,c+b
    assert u+w==v+z
    # Parametrize all solutions at prescribed stress changes u,v,w,z by a.
    assert (a,w-v+a,u-a,v-a)==(a,b,c,d)
    print('PASS sign-only isolation iff P1 cosine is nonzero and another vanishes, in the unrestricted binary model.')
    print('PASS four stress variations and their one-dimensional ambiguity at fixed stresses.')


def loops():
    # Exact free-group cancellation. No rotation or angle samples.
    def inv(word):return tuple(-x for x in reversed(word))
    def mul(*words):
        reduced=[]
        for w in words:
            for letter in w:
                if reduced and reduced[-1]==-letter:reduced.pop()
                else:reduced.append(letter)
        return tuple(reduced)
    R=dict(zip(V,[(1,),(2,),(3,),(4,)]))
    g1,g2,g3,g4=(mul(R[j],inv(R[i])) for i,j in E)
    assert mul(g4,g1)==mul(g2,g3)
    h1,h2,h3,h4=( (t,) for t in range(1,5) )
    H=mul(inv(mul(h2,h3)),h4,h1)
    assert mul(inv(h4),h2,h3,H)==h1
    # The frame residual D=R_v^(-1) G_uv R_u is gauge invariant.
    u,v,g,hu,hv=((t,) for t in range(1,6))
    up,vp,gp=mul(hu,u),mul(hv,v),mul(hv,g,inv(hu))
    assert mul(inv(vp),gp,up)==mul(inv(v),g,u)
    assert mul(inv(v),mul(v,inv(u)),u)==()
    # Same-axis diagnostic, with U=beta+gamma. Trig addition expanded
    # as formal polynomials. No map from the native orientation is assumed.
    cU,sU,ca,sa=map(P,('cosU','sinU','cosa','sina'))
    old=cU*ca+sU*sa
    new=cU*ca-sU*sa
    assert new-old==-2*sU*sa
    print('PASS frame residual, synchronized square, general based-loop inversion and signed same-axis cosine identity.')


def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    coupled()
    isolation()
    loops()


if __name__=='__main__':verify()
