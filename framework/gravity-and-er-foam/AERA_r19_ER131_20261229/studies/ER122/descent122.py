"""ER122. Finite point/fibre comparison only. No operational transition presumed."""
from pathlib import Path
from itertools import permutations, product
import json

def verify(r10,folder=None):
    if not __debug__: raise RuntimeError('Enable assertions')
    root=Path(folder or Path(__file__).resolve().parent)
    raw=(root/'contact.json').read_bytes()
    data=json.loads(raw)
    assert data['construction']['shared_state_label']=='N'
    assert data['construction']['identifications']==['l_12 ~ r_11']
    assert data['construction']['fusion_relation_nonempty']
    assert not data['construction']['empty_set_mutated']
    nodes={seed.name:H for H,seed in r10['s2'].items()}
    cells={H:data['input_'+('A' if seed.chirality=='L' else 'B')]['matrix']
           for H,seed in r10['s2'].items()}
    assert set(cells)==set(product(range(2),repeat=2))
    # The R01 alignment convention is inherited from ER120-121.
    ports={H:[(H,i,j,0) for i,j in product(range(2),repeat=2) if mat[i][j]=='N']
           for H,mat in cells.items()}
    assert all(len(p)==2 for p in ports.values())
    pairs={e:(ports[nodes[a]][k],ports[nodes[b]][l]) for e,a,k,b,l in r10['ep']}
    assert pairs['p1']==(((0,0),0,1,0),((0,1),0,0,0))
    assert len(set(sum(pairs.values(),())))==8
    def mate(z):return z[:3]+(1-z[3],)
    def projection(z):
        for e,ends in pairs.items():
            if z in ends:return e
        return z
    images={H:{projection((H,i,j,z)) for i,j,z in product(range(2),repeat=3)}
            for H in cells}
    assert len(set.union(*images.values()))==28
    for e,(a,b) in pairs.items():
        assert images[a[0]]&images[b[0]]=={e}
        assert a[1:]==(b[1],1-b[2],b[3])
        assert projection(mate(a))!=projection(mate(b))
        assert sum(e in image for image in images.values())==2
    # Records store original ordered arguments. Changing the local view
    # never reverses the original relation, edits the word, or moves a mark.
    def view(w,side):
        e,ends,word,source=w
        x=ends[side]
        return w,side,x,mate(x)
    def change(s):
        w,side,x,t=s
        assert s==view(w,side)
        return view(w,1-side)
    # Repeated indices allowed, maps between the two charts are exact.
    views=set()
    for word in permutations(pairs):
        for e,ends in pairs.items():
            w=e,ends,word,raw if e=='p1' else tuple(r10['ep'])
            for side in range(2):
                s=view(w,side)
                t=change(s)
                assert change(t)==s
                assert t[0] is s[0] and t[1]!=s[1]
                assert t[2]==(t[3][0],s[2][1],1-s[2][2],0)
                assert t[3]==(t[2][0],s[3][1],1-s[3][2],1)
                assert projection(s[2])==projection(t[2])==e
                assert (e,projection(s[3]))!=(e,projection(t[3]))
                for j,k in product(range(2),repeat=2):
                    step=lambda a,target:view(a[0],target)
                    assert step(step(s,j),k)==step(s,k)
                views.add(s)
    assert len(views)==24*4*2
    print('PASS all four overlaps are singletons. Across 24 formal registration orders and both views, the reciprocal seam presentation preserves the original ordered record in 192 cases. Distinct global arms remain different.')
    # Exact readout descent on the space of all oriented seam views:
    # A source readout determines the desired target iff every source
    # readout class has a single actual output under the transition.
    def multiplicities(source,target):
        outputs={}
        for s in views: outputs.setdefault(source(s),set()).add(target(change(s)))
        return len(outputs),{len(o) for o in outputs.values()}
    coords=lambda s:s[3][1:3]
    mark=lambda s:s[3]
    rowcoords=lambda s:(s[3][0][0],)+coords(s)
    history=lambda s:s[0][2]
    assert multiplicities(coords,coords)==(4,{1})
    assert multiplicities(coords,mark)==(4,{2})
    assert multiplicities(rowcoords,mark)==(8,{1})
    assert multiplicities(mark,history)==(8,{24})
    assert multiplicities(lambda s:s[0][0],mark)==(4,{2})
    for s in views:
        r,i,j=rowcoords(s)
        c=1^i^j^r
        assert s[3]==((r,c),i,j,1)
        assert mark(change(s))==((r^i,c^(1-i)),i,1-j,1)
    print('PASS full R10 chart over all directed roles. Coordinates determine opposite coordinates but leave two host choices. One host-row bit recovers the opposite tag. The whole tag admits all 24 formal words.')
