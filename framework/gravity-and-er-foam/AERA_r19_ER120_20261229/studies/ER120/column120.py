"""Complementary lift of the two P1 marks. No ER edge assumption."""
from pathlib import Path
from itertools import product
import json
def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    data=json.loads((Path(__file__).resolve().parent/'contact.json').read_text(encoding='utf-8'))
    V={}
    for s in ('A','B'):
        obj=data['input_'+s]
        for i,j,z in product((0,1),repeat=3):
            name=obj['name'].lower()+'_'+str(i+1)+str(j+1)
            V[name,z]=(obj['matrix'][i][j]=='E')!=bool(z)
    a,b=((data['input_'+s]['interface_locus'],0) for s in ('A','B'))
    mate=lambda p:(p[0],1-p[1])
    u,v=mate(a),mate(b)
    assert data['construction']['identifications']==[a[0]+' ~ '+b[0]]
    assert a==('l_12',0) and b==('r_11',0) and not V[a] and not V[b] and V[u] and V[v]
    for merge_upper in (False,True):
        def proj(y):
            if y==b:return a
            if merge_upper and y==v:return u
            return y
        Q={proj(y) for y in V}
        M={x:{proj(mate(y)) for y in V if proj(y)==x} for x in Q}
        assert len(Q)==15-int(merge_upper)
        assert M[a]=={proj(u),proj(v)} and all(V[x] for x in M[a])
        assert all((x in M[y])==(y in M[x]) for x,y in product(Q,repeat=2))
        assert sum(len(row) for row in M.values())==(14 if merge_upper else 16)
        assert sum(all(proj(mate(y))==x for y in (a,b)) for x in Q)==int(merge_upper)
        if merge_upper:
            mbar={x:next(iter(row)) for x,row in M.items()}
            assert all(len(row)==1 for row in M.values())
            assert all(proj(mate(y))==mbar[proj(y)] for y in V)
            assert all(mbar[mbar[x]]==x for x in Q)
        else:
            assert {x for x in Q if len(M[x])!=1}=={a}
    print('PASS 15-site quotient. Both upper mates are filled. Only q has two partners, and none of the 15 possible values satisfies both tags. The 14-site control additionally merging the upper pair admits the involution.')
if __name__=='__main__':verify()
