"""ER175. Exhaustive return paths in the inherited three-state comparison.

The observer gets the exposed endpoint after the first block and the last
ReplayRecord, with the final marked state fixed at a. The complete prefixes
stay intact. A receipt table or a selected History class is additional input.
All positive supports are logical possibilities in the stated comparison,
not fitted probabilities or a claim about the sectors realized at P1.
"""
from dataclasses import replace
from itertools import product
from collections import defaultdict
from pathlib import Path
import runpy
import csv

ROOT=Path(__file__).resolve().parent

def check():
    if not __debug__: raise ValueError("Enable assertions")
    loader=runpy.run_path(str(ROOT/'common175.py'))['load_sources']
    m,start,states,kernel,decl=loader()
    labels=decl.block
    edges=list(product(labels,repeat=2))
    assert all(kernel[i][j]>0 for i,j in edges)
    supports=[]
    for take in product([0,1],repeat=len(edges)):
        r=tuple(e for e,b in zip(edges,take) if b)
        if {x for x,y in r}==set(labels):
            supports.append(replace(decl,admitted_edges=r,positive_edges=r))
    assert len(supports)==343
    def block(c,w):
        x=m.assemble(c,states,tuple(w),decl.bandwidth_protocol)
        assert m.validate_configuration(x,states)
        assert x.marked==c.marked=='u' and x.edges==c.edges
        assert x.history[:-1]==c.history and x.history[-1].primitive_path==tuple(w)
        for v in ('v','w'):
            assert dict(x.nodes)[v]==dict(start.nodes)[v]
        for v,key in x.nodes:
            a,b=states[dict(start.nodes)[v]],states[key]
            assert (a.chirality,a.layer)==(b.chirality,b.layer)
        return x
    def required(w):return set(zip(w,w[1:]))
    def options(c,sector):
        return frozenset(''.join(w) for w in m.enumerate_events(c,states,kernel,sector))
    # Precompute the exact allowed paths from each marked label under every
    # covering support with the unchanged source kernel and block horizon.
    table={}
    for k in labels:
        initial=block(start,'aa'+k)
        for sec in supports:
            row=options(initial,sec)
            assert row=={k+i+j for i,j in edges if required(k+i+j)<=set(sec.admitted_edges)}
            table[k,sec]=row
    classes=defaultdict(list)
    for j,k,l in product(labels,repeat=3):
        p='a'+j+k
        r=k+l+'a'
        mid=block(start,p)
        end=block(mid,r)
        assert m.endpoint_key(end)==m.endpoint_key(start)
        view=(m.endpoint_key(mid),end.history[-1],m.endpoint_key(end))
        for sec in supports:
            if p not in table['a',sec] or r not in table[k,sec]:continue
            assert required(p)|required(r) <= set(sec.admitted_edges)
            assert options(end,sec)==table['a',sec]
            classes[view].append((p,sec,end))
    assert len(classes)==9
    with (ROOT/'return_paths.tsv').open(encoding='utf-8') as f:
        index=list(csv.DictReader(f,delimiter='\t'))
    assert len(index)==27
    seen={}
    for view,items in classes.items():
        r=''.join(view[1].primitive_path)
        assert r not in seen
        assert len({p for p,s,c in items})==3
        assert len({c.history[-2] for p,s,c in items})==3
        assert len({c.history for p,s,c in items})==3
        unique={sec for _,sec,_ in items}
        intersection=set.intersection(*(set(sec.admitted_edges) for sec in unique))
        assert intersection==required(r)
        choices=frozenset.intersection(*(table['a',sec] for sec in unique))
        assert choices=={w for w in options(start,decl) if required(w)<=intersection}
        for end in {c for p,s,c in items}:
            for w in choices:
                mid=block(end,w[:2])   # inspect the primitive prefix separately
                out=block(end,w)
                assert m.endpoint_key(out)==m.endpoint_key(start)
                assert end.history[-1]==out.history[-2] and end.history[-2]==out.history[-3]
        seen[r]=(len(items),len(unique),','.join(sorted(choices)) or 'none')
        exported=[z for z in index if z['exposed_block']==r]
        assert len(exported)==3
        assert {z['earlier_block'] for z in exported}=={p for p,s,c in items}
        for z in exported:
            p=z['earlier_block']
            assert int(z['compatible_table_count'])==sum(w==p for w,s,c in items)
            assert set(z['required_edges'].split())=={x+y for x,y in required(p)|required(r)}
            assert z['guaranteed_next_given_exposed_block']==seen[r][2]
    assert sum(k for k,_,_ in seen.values())==1364
    assert {r for r,(_,_,w) in seen.items() if w not in ('aaa','none')}=={'aba','aca'}
    assert {r for r,(_,_,w) in seen.items() if w=='aaa'}=={'aaa','baa','caa'}
    assert seen['aba']==(200,112,'aba') and seen['aca']==(200,112,'aca')
    assert not frozenset.intersection(*(table['a',sec] for sec in supports))
    print('PASS All 27 four-edge returns, 343 covering relations and 1,364 compatible path and relation pairs. Each exposed record class has three possible preceding blocks.')
    print('Observed block | pairs | distinct relations | common two-edge paths')
    for r in sorted(seen):print(r,*seen[r],sep=' | ')
    print('PASS Both unmarked site labels survive, including at the intermediate step of every common word. The last two blocks of the full record retain predecessor order.')
    return seen

if __name__=='__main__':check()
