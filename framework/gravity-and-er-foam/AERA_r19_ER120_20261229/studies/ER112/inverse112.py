"""Exact checks of ER112 pages 3 and 5-8. No calibration or numerical fit.
Integer ranks denote order types, never a physical test point.
"""
from itertools import product, permutations
from collections import Counter
from response112 import P, step, pairs, hosts, k


def weak_orders(n):
    for ranks in product(range(n), repeat=n):
        if set(ranks)==set(range(max(ranks)+1)):
            yield ranks


def sign(a):
    return (a>0)-(a<0)


def extrema():
    # For all simple undirected positive supports on four vertices and all
    # weak orders of x, a nonflat component contains a site where the ratio
    # reaches |k|. Edge magnitudes cannot alter this sign argument.
    edges=tuple((i,j) for i in range(4) for j in range(i+1,4))
    counts=Counter()
    for keep in product((False,True),repeat=len(edges)):
        for val in weak_orders(4):
            directions=[set() for i in val]
            for (i,j),used in zip(edges,keep):
                if used and val[i]!=val[j]:
                    d=sign(val[i]-val[j])
                    directions[i].add(d)
                    directions[j].add(-d)
            if any(directions):
                assert any(s=={1} for s in directions)
                assert any(s=={-1} for s in directions)
                counts['nonflat']+=1
            else:
                counts['flat']+=1
    assert sum(counts.values())==64*75
    print('PASS stress maximum over 64 positive edge supports and 75 weak site orders.',sorted(counts.items()))


def through():
    # Derive load, signed storage and smaller absolute amount as linear
    # forms on the two unknown positive magnitudes in each nonzero sector.
    for i,j in product((-1,0,1),repeat=2):
        U=P('first') if i else P(0)
        V=P('second') if j else P(0)
        incoming,outgoing=i*U,j*V
        load=U+V
        change=incoming-outgoing
        if i*j<=0:
            # equality since i and -j have common weak sign
            assert (i or -j)*change==load
        else:
            assert i==j
            assert i*load+change==2*incoming
            assert i*load-change==2*outgoing
            # U >= V or V >= U, respectively, including ties
            assert load-i*change==2*V
            assert load+i*change==2*U
    print('PASS all 9 pairs of current signs. Strict stress gap, smaller magnitude and direction-dependent inversion.')


def inverse():
    X={h:P(h) for h in hosts}
    a={e:P('a'+e) for e in pairs}
    Y,J=step(X,a)
    S=X['A']-Y['A']
    db=Y['B']-X['B']
    dd=Y['D']-X['D']
    dc=Y['C']-X['C']
    t=J['AB']
    assert S==db+dd+dc
    assert (t,S-t-dd,S-t,t-db)==tuple(J[e] for e in pairs)
    # Cross-multiply the loop inverse by the product of affinities.
    def except_edge(omit):
        v=P(1)
        for e in pairs:
            if e!=omit:v=v*a[e]
        return v
    r1,r2,r3,r4=map(except_edge,pairs)
    assert t*(r1+r2+r3+r4)==S*(r3+r2)+db*r4-dd*r2
    # Direct and cross-multiplied series forms, before any divisions.
    for e,f,d in [('AB','BC',db),('AD','DC',dd)]:
        c=a[e]+a[f]
        rhs=k*a[e]*a[f]*(X['A']-X['C'])
        assert c*J[e]==rhs+a[e]*d
        assert c*J[f]==rhs-a[f]*d
    # For balanced branches currents p,q have one common weak sign.
    for sign_both in (-1,1):
        U,V=P('abs_B'),P('abs_D')
        p,q=sign_both*U,sign_both*V
        assert p*(2*U+2*V)==(p+q)*2*U
    print('PASS square inverse with unequal storage, both eliminations, balanced stress ratio for either common sign.')


def endpoint_order():
    # j=(t,S-t-dD,S-t,t-dB): its four inequalities place t between
    # two lower and two upper endpoints. Covers ties and empty intervals.
    # The same interval calculation for z uses 0,O-M,I,O as endpoints.
    n=0
    for a,b,c,d,t in weak_orders(5):
        by_edges=(t>=a and t>=b and t<=c and t<=d)
        assert by_edges==(max(a,b)<=t<=min(c,d))
        n+=1
    assert n==541
    # Symbolically fill the four origin-to-destination entries.
    M,I,O,z=map(P,('old','receipt','release','attribution'))
    cells=((z,I-z),(O-z,M-O+z))
    assert tuple(map(sum,cells))==(I,M)
    assert tuple(map(sum,zip(*cells)))==(O,M+I-O)
    print('PASS 541 weak orders of interval endpoints and candidate. Origin and destination sums match.')


def flips():
    orders=list(weak_orders(3))
    for prior,alt,remaining in orders:
        changed=(prior>remaining)!=(alt>remaining)
        assert changed==(min(prior,alt)<=remaining<max(prior,alt))
    print('PASS strict flip window over all 13 weak orders of the two stress contributions and residual threshold.')


def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    extrema()
    through()
    inverse()
    endpoint_order()
    flips()


if __name__=='__main__':verify()
