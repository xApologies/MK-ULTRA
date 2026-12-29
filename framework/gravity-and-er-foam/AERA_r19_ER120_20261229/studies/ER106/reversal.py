"""Two exact conditional checks for ER106. No action declared executable.

1. For owner-hand labels, the identity/mirror registry is fixed pointwise.
2. Compare reversal of a directed turn to planar reversal on one local Q2.
"""
from itertools import permutations, product

Q = tuple(product(range(2), repeat=2))


def null(h, k):
    return k, 1 ^ h ^ k


def anchor(h, a):
    return a, h ^ a


def near(u, v):
    return sum(a != b for a,b in zip(u,v)) == 1


def sign(u, v, w):
    return ((v[0]-u[0])*(w[1]-v[1]) -
            (v[1]-u[1])*(w[0]-v[0]))


def compatible(h, k):
    # Isomorphisms taking the exit null at height k to the entrance at k.
    ans=[]
    for values in permutations(Q):
        f=dict(zip(Q, values))
        if f[null(h,k)]!=null(1-h,k):
            continue
        if not all(near(u,v)==near(f[u],f[v]) for u,v in product(Q,repeat=2)):
            continue
        assert f[null(h,1-k)]==null(1-h,1-k)
        assert {f[anchor(h,a)] for a in (0,1)}=={anchor(1-h,a) for a in (0,1)}
        ans.append(f)
    return ans


def chart_checks():
    for h, k in product(range(2),repeat=2):
        options = compatible(h, k)
        assert len(options)==2
        for f in options:
            det=sign(f[0,0],f[1,0],f[0,1])
            assert abs(det)==1
            reflected=all(f[r,c]==(r,1-c) for r,c in Q)
            assert (det == -1)==reflected
            assert all(f[f[v]]==v for v in Q)==reflected
            assert all(f[f[f[f[v]]]]==v for v in Q)
            inv={v:u for u,v in f.items()}
            assert inv in compatible(1-h,k)
            for a in (0,1):
                u,v,w = null(h,1-k),anchor(h,a),null(h,k)
                # Arriving at the identified seam reverses the order of
                # the two null endpoints in the next ordered turn.
                assert sign(f[w],f[v],f[u]) == -det * sign(u,v,w)
                assert (f[v][0] == a) == reflected
    print('PASS opposite-hand marked square isomorphisms and ordered-turn reversal')


def registry():
    square=[(s,v) for s in range(4) for v in Q]
    h={z:z[0]%2 for z in square}
    internal=[(x,y) for x,y in product(square,repeat=2)
              if x[0]==y[0] and near(x[1],y[1])]
    seams=[((s,null(s%2,s%2)),((s+1)%4,null(1-s%2,s%2))) for s in range(4)]
    assert len(internal)==32 and len(seams)==4
    assert all(h[x]!=h[y] for x,y in seams)
    arrows=internal+seams+[(y,x) for x,y in seams]
    actions={}
    for x,y in arrows:
        good=[b for b in range(2) if h[x]^b==h[y]]
        assert good == [h[x]^h[y]]
        actions[x,y]=good[0]
    # A directed path product is its accumulated exchange parity.
    # Explore all reachable (vertex,parity) from each starting vertex.
    for start in square:
        seen=set()
        stack=[(start,0)]
        while stack:
            x,d=stack.pop()
            if (x,d) in seen:
                continue
            seen.add((x,d))
            stack.extend((y,d^b) for (u,y),b in actions.items() if x==u)
        assert seen=={(x,h[start]^h[x]) for x in square}
    print('PASS all finite tagged walks telescope on owner hand, both seam orders included')


if __name__=='__main__':
    chart_checks()
    registry()
