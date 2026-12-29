"""Local order gluing on the R10 square. These are structural
registrations, with each host imposing its two-event strict order.
No permission for a transfer or for that order is postulated.
"""
from itertools import product, permutations
from collections import Counter

def verify():
    if not __debug__: raise RuntimeError('Enable Python assertions.')
    pairs=((1,3),(1,4),(2,4),(2,3))  # hosts A, B, C, D
    words=tuple(permutations((1,2,3,4)))
    order=lambda w:tuple(int(w.index(i)<w.index(j)) for i,j in pairs)
    groups={}
    def enabled(prefix,edges):
        return {p for p in (1,2,3,4) if p not in prefix and
                all(u in prefix for u,v in edges if v==p)}
    def extend(prefix,edges):
        if len(prefix)==4:return {prefix}
        return set().union(*(extend(prefix+(x,),edges) for x in enabled(prefix,edges)))
    for bits in product((0,1),repeat=4):
        edges=tuple((u,v) if b else (v,u) for b,(u,v) in zip(bits,pairs))
        ext={w for w in words if order(w)==bits}
        assert ext==extend((),edges)
        groups[bits]=ext
        if not ext:
            assert {a for a,b in edges}=={b for a,b in edges}=={1,2,3,4}
            continue
        prefixes={w[:k] for w in ext for k in range(4)}
        for h in prefixes:
            nxt={w[len(h)] for w in ext if w[:len(h)]==h}
            assert nxt==enabled(h,edges)
        # A subset of hosts may keep the same local order and still
        # allow several possible next registration letters globally.
        assert any(w[:2]==(1,4) for w in ext)==(bits[:3]==(1,1,0))
        assert all(w[:2]==(1,4) for w in ext)==(bits==(1,1,0,1))
    assert Counter(map(len,groups.values()))=={0:2,1:8,2:4,4:2}
    assert groups[1,1,0,0]=={(1,3,4,2),(1,4,3,2)}
    assert groups[1,1,0,1]=={(1,4,2,3)}
    assert {b for b,v in groups.items() if not v}=={(0,1,0,1),(1,0,1,0)}
    print('PASS 16 local order signatures. 2 cyclic, 8 unique, 4 double and 2 quadruple extensions, giving 24 registration words.')
    print('PASS structural prefix P1,P4 possible exactly at 1100 and 1101, forced among all extensions only at 1101.')

if __name__=='__main__':verify()
