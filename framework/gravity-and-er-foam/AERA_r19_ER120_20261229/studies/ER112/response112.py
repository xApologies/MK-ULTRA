"""ER112. Polynomial identities for the scoped historical continuity family.

No value is assigned to any coupling, site quantity, angle or threshold.
These checks concern two simultaneous evaluations on a common four-edge
interaction square. They do not assert that the hypotheses are realized.
"""

from itertools import product
from collections import defaultdict


class P:
    """Tiny sparse ring of polynomials in named commuting symbols over Z."""
    def __init__(self, value):
        if isinstance(value, P):
            self.coef = value.coef
        elif isinstance(value, str):
            self.coef = {(value,): 1}
        elif isinstance(value, int):
            self.coef = {(): value} if value else {}
        else:
            self.coef = {k: v for k, v in value.items() if v}

    def __add__(self, y):
        out = defaultdict(int, self.coef)
        for k,v in P(y).coef.items():
            out[k] += v
        return P(out)

    __radd__ = __add__

    def __neg__(self):
        return P({k:-v for k,v in self.coef.items()})

    def __sub__(self, y):
        return self + (-P(y))

    def __rsub__(self, y):
        return P(y) - self

    def __mul__(self, y):
        out = defaultdict(int)
        for a, c in self.coef.items():
            for b, d in P(y).coef.items():
                out[tuple(sorted(a+b))] += c*d
        return P(out)

    __rmul__ = __mul__

    def __eq__(self, y):
        return self.coef == P(y).coef


# A,B,C,D are the four host labels. P1, P2, P3, P4 use R10 order.
hosts = 'ABCD'
pairs = ('AB', 'DC', 'AD', 'BC')
k = P('kappa')


def step(X, a):
    """Compute current from the common old state before updating any endpoint."""
    out = X.copy()
    J = {}
    for ij in pairs:
        i,j = ij
        J[ij] = k*a[ij]*(X[i]-X[j])
        out[i] -= J[ij]
        out[j] += J[ij]
    assert sum(out.values()) == sum(X.values())
    return out, J


def after_flip(a, f):
    """Use fixed mismatch during the update, with supplied endpoint flips."""
    return {ij: (1-a[ij] if f[ij[0]] != f[ij[1]] else a[ij]) for ij in pairs}


def verify():
    if not __debug__:
        raise RuntimeError('Run with Python assertions enabled.')
    X = {i:P('C_'+i) for i in hosts}
    a = {e:P('a_'+e) for e in pairs}
    Y,J = step(X,a)
    # Instantaneous throughput elimination with possible storage at B.
    x,y = a['AB'],a['BC']
    storage = Y['B']-X['B']
    assert storage == J['AB']-J['BC']
    weighted = k*x*y*(X['A']-X['C'])
    assert (x+y)*J['BC'] == weighted-y*storage
    assert (x+y)*J['AB'] == weighted+x*storage
    # Signed pairing identity; a closed pointwise stationary state with
    # nonnegative affinities and common nonzero k has no pair currents.
    lhs = sum(X[i]*(Y[i]-X[i]) for i in hosts)
    rhs = -k*sum(a[e]*(X[e[0]]-X[e[1]])*(X[e[0]]-X[e[1]]) for e in pairs)
    assert lhs == rhs
    print('PASS one simultaneous update: closed total, B storage/throughput identities and signed pairing.')

    # A contrast of P1 affinity alone. Incoming C identical in both contexts.
    alt = dict(a, AB=P('a_AB_alt'))
    Yp,Jp = step(X,alt)
    xi = k*(alt['AB']-a['AB'])*(X['A']-X['B'])
    assert xi == Jp['AB']-J['AB']
    assert [Yp[i]-Y[i] for i in hosts] == [-xi,xi,P(0),P(0)]
    assert Jp['BC']==J['BC']
    g = Y['B']-Y['C']
    cases=0
    for bits in product((0,1),repeat=4):
        # Formal comparison over all decisions. Actual threshold tests can
        # restrict this set. C and D see no changed old-state stress term.
        f=dict(zip(hosts,bits))
        second=after_flip(a,f)
        Z,K=step(Y,second)
        b=second['BC']
        for dA,dB in product((0,1),repeat=2):
            fp=dict(f,A=f['A']^dA,B=f['B']^dB)
            secondp=after_flip(alt,fp)
            Zp,Kp=step(Yp,secondp)
            bp=secondp['BC']
            assert bp-b == (1-2*b)*dB
            assert Kp['DC']==K['DC']
            answer=Zp['C']-Z['C']
            assert answer==Kp['BC']-K['BC']==k*(bp*xi+(bp-b)*g)
            if dB:
                assert answer==k*((1-b)*xi-(2*b-1)*g)
            else:
                assert answer==k*b*xi
            cases+=1
    assert cases==64
    print('PASS isolated AB-affinity contrast: zero first C response, exact second BC response,')
    print('     unchanged DC contribution and cancellation formula in all 64 formal flip comparisons.')

    # A different intervention changes the initial A value only. This need
    # not be an allowed fixed-total comparison. Both two-edge routes respond.
    eps=P('epsilon')
    U,_ = step(dict(X,A=X['A']+eps),a)
    assert U['C']==Y['C']
    r={e:P('second_'+e) for e in pairs}
    T,_=step(Y,r)
    V,_=step(U,r)
    assert V['C']-T['C']==k*k*eps*(a['AB']*r['BC']+a['AD']*r['DC'])
    print('PASS changing A alone with common roundwise affinities includes both B and D channels.')
    print('Scope: algebra on a fixed symmetric interaction square, no admission, angle or schedule inferred.')


if __name__=='__main__':
    verify()
