"""ER123. Exact controls for a fixed marked frame and conditional History access.
All finite examples are algebraic tests. No primitive transition is declared
available and no test graph, location readout or frame is assigned to Genesis.
"""
from itertools import permutations, product

# Encode each signed permutation matrix by its rows. Entry -2 means
# row (0,-1,0). Only determinant +1 is retained, so no reflections enter.
I=(1,2,3)

def basis():
    for p in permutations(I):
        sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        for a,b,c in product((-1,1),repeat=3):
            if sign*a*b*c==1:
                yield (p[0]*a,p[1]*b,p[2]*c)

def mul(a,b):
    return tuple((b[i-1] if i>0 else -b[-i-1]) for i in a)

def inv(a):
    q=[None]*3
    for j,i in enumerate(a,1):q[abs(i)-1]=j if i>0 else -j
    return tuple(q)

def product_on_path(edges):
    g=I
    for e in edges:g=mul(e,g)
    return g

def act(h,G):
    return tuple(mul(mul(h[(x+1)%4],g),inv(h[x])) for x,g in enumerate(G))

def verify():
    if not __debug__:raise RuntimeError("Enable assertions.")
    R=tuple(basis())
    assert len(set(R))==len(R)==24
    assert all(mul(t,inv(t))==mul(inv(t),t)==I for t in R)
    assert all(mul(a,b) in R for a,b in product(R,repeat=2))
    # Independent four-vertex loop, marked vertex 0. The test checks
    # covariance on both synchronized (k=I) and independent connections.
    # The latter do not impose global synchronization.
    marked=lambda t:(t,I,I,I)
    reduced=lambda q,G:act(tuple(inv(t) for t in q),G)
    count=changed=0
    for k in R:
        D=(I,I,I,k)
        family=set()
        for t in R:
            rho=marked(t)
            G=act(rho,D)
            loop=product_on_path(G)
            assert loop==mul(mul(t,k),inv(t))
            assert reduced(rho,G)==D
            family.add((rho,G))
            for u in R:
                h=marked(mul(u,inv(t)))
                rho2=tuple(mul(a,b) for a,b in zip(h,rho))
                G2=act(h,G)
                assert rho2==marked(u) and G2==act(rho2,D)
                assert reduced(rho2,G2)==D
                loop2=product_on_path(G2)
                assert loop2==mul(mul(h[0],loop),inv(h[0]))
                if k==I:assert loop==loop2==I
                count+=1
                changed+=int(loop!=loop2)
        assert len(family)==len(R)
    assert count==24**3
    assert changed==10944
    print('PASS 13824 marked-frame comparisons on an auxiliary four-cycle. Every reduced edge stays fixed. The raw based loop differs in 10944 comparisons. All synchronized loops are identity.')
    # Histories are formal rotation words. This checks composition only;
    # the admitted step relation of a native instance remains unspecified.
    history={}
    for t,u,v in product(R,repeat=3):
        g=mul(u,inv(t))
        h=mul(v,inv(u))
        assert mul(h,g)==mul(v,inv(t))
        history.setdefault((t,v),set()).add(((t,u),(u,v)))
    assert len(history)==576 and all(len(w)==24 for w in history.values())
    print('PASS 13824 two-step words. Each of 576 ordered frame endpoint pairs admits 24 distinct formal words with the same net frame action.')
    # Conditional information test. Data that are constant throughout a
    # comparison can be suppressed. Each endpoint predicate then sees
    # either its old input repeated, or two distinct values before/after.
    # Enumerating all two-input value tables covers any such predicate.
    predicates=tuple(product((0,1),repeat=2))
    def counts(modes):
        n=preserve=shift=0
        for du,dv in modes:
            for r,s in product(predicates,repeat=2):
                p,q=(r[0],s[0]),(r[du],s[dv])
                n+=1
                preserve+=int(sum(p)==sum(q)==1)
                shift+=int(p==(1,0) and q==(0,1))
        return n,preserve,shift
    assert counts(((0,0),(1,0),(0,1)))==(48,16,0)
    assert counts(((1,1),))==(16,4,1)
    print('PASS exclusive-location tests. No shift among 48 table cases where at most one endpoint input changes. If both can distinguish the new record, one of 16 table pairs assigns a u-to-v shift, without establishing any physical readout.')

if __name__=='__main__':verify()
