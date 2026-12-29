"""Symbolic controls for the reconstructed H-v2 manifold source.
Integer coefficients only. No assignment to a gain, level or load.
"""
from collections import defaultdict


class P(dict):
    def __init__(self,value):
        if isinstance(value,int):value={():value}
        if isinstance(value,str):value={(value,):1}
        super().__init__((m,c) for m,c in value.items() if c)

    def __add__(self,x):
        out=defaultdict(int,self)
        for k,v in P(x).items():out[k]+=v
        return P(out)

    __radd__=__add__

    def __neg__(self):
        return P({k:-v for k,v in self.items()})

    def __sub__(self,x):return self+(-P(x))
    def __rsub__(self,x):return P(x)+(-self)

    def __mul__(self,x):
        out=defaultdict(int)
        for k,v in self.items():
            for j,w in P(x).items():
                out[tuple(sorted(k+j))]+=v*w
        return P(out)

    __rmul__=__mul__


def verify():
    if not __debug__:raise RuntimeError('Enable asserts.')
    N,O,dN,dO,L,h,r,x,y,u,v=map(P,'NOabLhrxyuv')
    # A context comparison, before any division.
    assert (N+dN)*(1+O)-N*(1+O+dO)==(1+O)*dN-N*dO
    assert (N+h*L)*(1+O)-N*(1+O+L)==L*(h*(1+O)-N)
    # Adjacent cells with r copies, chirality x,y and loads u,v.
    raw=(r*y*v)*(1+r*u)-(r*x*u)*(1+r*v)
    assert raw==r*(y*v-x*u+r*u*v*(y-x))
    # Equal nonzero loads reveal a chirality contrast.
    assert (r*y*u)*(1+r*u)-(r*x*u)*(1+r*u)==r*u*(1+r*u)*(y-x)
    # Equal and opposite co-located contributions cancel in the numerator.
    assert x*u+(-x)*u==P(0)
    # Equal source magnitudes can give opposite signed entries.
    assert (-N)*(-N)==N*N
    print('PASS source intervention, equal-load contrast, co-located cancellation and repeated-input identity.')


if __name__=='__main__':verify()
