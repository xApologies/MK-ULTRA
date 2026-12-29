"""Conditional diagnostic. Place full seed lifts into a common cube.
No identification of cube vertices with physical ER addresses is assumed.
"""
from itertools import permutations, product
from collections import defaultdict
from pathlib import Path
from json import loads

def verify():
    if not __debug__: raise RuntimeError("Enable assertions.")
    data=loads(Path(__file__).with_name('contact.json').read_text(encoding='utf-8-sig'))
    Q=tuple(product((0,1),repeat=3))
    pair={}
    field={}
    for t,k in enumerate('AB'):
        rows=data['input_'+k]['matrix']
        pair[t]=tuple((i,row.index('N'),0) for i,row in enumerate(rows))
        field[t]=tuple(int(rows[x][y]=='E')^z for x,y,z in Q)
        assert all(field[t][Q.index(v)]==0 for v in pair[t])
    assert pair=={0:((0,1,0),(1,0,0)),1:((0,0,0),(1,1,0))}
    adj=lambda i,j:sum(x!=y for x,y in zip(Q[i],Q[j]))==1
    # Every automorphism is a translation and axis permutation because every
    # vertex is fixed by its distances to a chosen corner and its neighbors.
    maps=set()
    layers=set()
    for axes in permutations(range(3)):
        for flip in Q:
            f=tuple(Q.index(tuple(x[a]^b for a,b in zip(axes,flip))) for x in Q)
            assert len(set(f))==8
            assert all(adj(i,j)==adj(f[i],f[j]) for i,j in product(range(8),repeat=2))
            maps.add(f)
            if all(Q[i][2]==Q[j][2] for i,j in enumerate(f)):layers.add(f)
    assert (len(maps),len(layers))==(48,8)
    for group,expected in [(maps,(2688,768)),(layers,(64,0))]:
        charts=defaultdict(list)
        for t in (0,1):
            for f in group:
                a,b=[f[Q.index(v)] for v in pair[t]]
                charts[t,a,b].append(tuple(field[t][f.index(i)] for i in range(8)))
        n=unique=0
        for p,q,r,s in product(range(8),repeat=4):
            # p=P1 A0-B0, q=P2 C0-D0, r=P3 A1-D1, s=P4 B1-C1
            entries=charts[0,p,r],charts[1,p,s],charts[0,q,s],charts[1,q,r]
            if not all(entries):continue
            assert len(set().union(*entries))==1
            m=1
            for cells in entries:m*=len(cells)
            n+=m
            if len({p,q,r,s})==4:unique+=m
        assert (n,unique)==expected,(n,unique,expected)
        print(f'PASS common-cube placement test |G|={len(group)}. {n} placements, {unique} with distinct seam images. All projected masks coincide.')

if __name__=='__main__':verify()
