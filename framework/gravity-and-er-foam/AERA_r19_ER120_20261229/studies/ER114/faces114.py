"""ER114. Conditional bottom-face placement of the registered square.
Position P1 at the origin. Enumerate oriented face diagonals. A step d
from p to q fixes both occupied corners as an unordered set. Faithfulness
requires four seam points and eight occupied points all distinct.
"""
from itertools import combinations, product
from collections import Counter

def count(dim,period=None):
    axes=range(dim)
    origin=(0,)*dim
    steps=tuple(d for d in product((-1,0,1),repeat=dim) if sum(map(abs,d))==2)
    assert len(steps)==4*len(list(combinations(axes,2)))
    def add(x,d):
        return tuple((i+j)%period if period else i+j for i,j in zip(x,d))
    def sub(x,d):
        return tuple((i-j)%period if period else i-j for i,j in zip(x,d))
    # With period >=3 the residues of the possible steps are distinct.
    targets={sub(origin,d):d for d in steps}
    assert len(targets)==len(steps)
    counts=Counter()
    closed=noreverse=faithful=0
    for a,b,c in product(steps,repeat=3):
        p=add(origin,a)
        q=add(p,b)
        r=add(q,c)
        if r not in targets: continue
        d=targets[r]
        assert add(r,d)==origin
        closed+=1
        cycle=(a,b,c,d)
        points=[origin,p,q,r]
        occupied=[add(x,tuple(v if i==j else 0 for j in axes))
                  for x,u in zip(points,cycle) for i,v in enumerate(u) if v]
        if period is None and dim==3 and len(set(points))==4:
            collisions=tuple(i for i in range(4) if any(cycle[i-1][j]*cycle[i][j]<0 for j in axes))
            counts[len(set(occupied)),collisions]+=1
        injective=len(set(points+occupied))==12
        reversal=any(u[i]*v[i]<0 for u,v in zip(cycle,cycle[1:]+cycle[:1]) for i in axes)
        if reversal:assert not injective
        else:noreverse+=1
        if injective:faithful+=1
        if period is None and dim==3:
            assert any(all(u[i] for u in cycle) for i in axes)
            assert reversal
        if period is None and dim==4:
            opposite=(c==sub(origin,a) and d==sub(origin,b))
            disjoint=all(a[i]*b[i]==0 for i in axes)
            assert injective==(opposite and disjoint)
    if period is None and dim==3:
        assert counts=={(6,(0,2)):48,(6,(1,3)):48,(5,(0,1,2,3)):120,(4,(0,1,2,3)):48}
        print("PASS 264 closed paths with distinct seam images in dimension 3. At most 6 occupied images. The 96 maximizers split 48/48 by the opposed pair of reversals.")
    return closed,noreverse,faithful

def verify():
    if not __debug__:raise RuntimeError("Enable assertions.")
    for dim,period,expected in [(3,None,(540,0,0)),(4,None,(3384,96,96)),(3,4,(768,60,60))]:
        result=count(dim,period)
        assert result==expected
        print(f"PASS dimension {dim}, period {period}. Closed, without reversals, faithful: {result}.")

if __name__=='__main__':verify()
