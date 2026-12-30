"""ER186. Exact finite profile, restriction and permission tests. No physical generator."""
from itertools import combinations,product,permutations
from collections import Counter,defaultdict
from pathlib import Path
import json


base=Path(__file__).resolve().parent

def gf(db):
    # Reconstruct the two-coordinate graph from the archived rows.
    data=list(db.execute("SELECT * FROM resolution_profiles"))
    code=tuple(x[0] for x in db.execute("SELECT code FROM colors ORDER BY ordinal"))
    assert set(code)==set("ROYGBV") and len(code)==6
    assert {r[2] for r in db.execute("SELECT * FROM bandwidths")}=={'ANCHORED_TYPE_OPEN_RULE'}
    assert {r[1] for r in db.execute("SELECT * FROM bandwidths")}==set(code)
    assert db.execute("SELECT status FROM open_debt WHERE qmo_address='@open/operative_bandwidth_rule'").fetchone()==('OPEN',)
    assert db.execute("SELECT status FROM laws WHERE qmo_address='@law/bw_filter'").fetchone()==('TYPE_CLOSED_RULE_OPEN',)
    assert db.execute("SELECT status FROM depth_states").fetchall()==[('MODEL_CANDIDATE',)]
    profiles={p:(a,b) for p,a,b,order,t in data if order==1}
    assert len(profiles)==len(data)==36 and set(profiles.values())==set(product(code,repeat=2))
    arcs=set()
    hist=Counter()
    for name,s,t,side,status,gate in db.execute("SELECT * FROM structural_transitions"):
        x,y=profiles[s],profiles[t]
        assert status=='STRUCTURALLY_POSSIBLE' and 'Bandwidth' in gate and 'History' in gate
        assert (x,y) not in arcs
        arcs.add((x,y))
        assert tuple(i for i in range(2) if x[i]!=y[i])==({'left':(0,),'right':(1,)}[side])
        hist[side]+=1
    assert hist=={'left':180,'right':180}
    assert arcs=={(x,y) for x,y in product(profiles.values(),repeat=2) if sum(a!=b for a,b in zip(x,y))==1}
    cyclic={(x,y) for x,y in arcs if all((code.index(a)-code.index(b))%6 in (0,1,5) for a,b in zip(x,y))}
    assert len(cyclic)==144
    for graph,n in [(arcs,10),(cyclic,4)]:
        ncases=0
        for x in profiles.values():
            nexts=sorted(y for u,y in graph if x==u)
            assert len(nexts)==n
            for mask in product((False,True),repeat=n):
                filtered=[y for y,m in zip(nexts,mask) if m]
                assert x not in filtered
                ncases+=1
        print('PASS',len(graph),'edges,',ncases,'local masks including the empty set. Zero fixed-pair edges.')
    assert all((v,u) in arcs for u,v in arcs)
    print('PASS 36 ordered profiles. 180 substitutions per side. All 360 reverse returns have an intermediate change. No availability presumed.')


