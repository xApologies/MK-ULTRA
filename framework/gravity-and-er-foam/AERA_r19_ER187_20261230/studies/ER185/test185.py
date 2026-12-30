"""ER185. Exact finite profile, restriction and permission tests. No physical generator."""
from itertools import combinations,product,permutations
from collections import Counter,defaultdict
from pathlib import Path
import json
import cradle185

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

def references():
    q=base/'qmo'
    a=json.loads((base/'records/FINITE_RELATIONAL_QUOTIENT_MODEL.json').read_text(encoding='utf8'))
    edges={p['portal']:(p['source'],p['target']) for p in a['bandwidth']['bus_edges']}
    coarse=a['resolution']['coarse_example']
    fine=a['resolution']['fine_example']
    assert len(edges)==8 and len(fine)==len(set(fine.values()))==6
    assert {p for p,(x,y) in edges.items() if coarse[x]==coarse[y]}=={'p01','p10','p23','p32','p45'}
    assert all(fine[x]!=fine[y] for x,y in edges.values())
    h=a['history']['same_endpoint_distinct_history']
    assert h['history_a']==[] and h['history_b']==['p01','p10']
    assert edges['p01']==('r0','r1') and edges['p10']==('r1','r0') and h['endpoint']=='r0'
    print('PASS R63. Five of eight bus edges preserve coarse readout, zero preserve the fine state. Empty word and return checked.')
    z=json.loads((base/'records/R65test.json').read_text(encoding='utf8'))['T6_rainbow_road_action']['sample']
    import ast
    a,b=[ast.literal_eval(z[k]['target']) for k in ['12','23']]
    assert {k for k,o in z.items() if o['admissible']}=={'12','23'}
    assert all(r[:2]==('b','b') for r in a[:3]+b[:3])
    assert sum(x!=y for x,y in zip(a,b))==2
    assert json.loads((base/'records/R66test.json').read_text(encoding='utf8'))['T2_r65_cover_correction']['status']=='PASS_CORRECTION'
    e=(q/'E033_HISTORY_CONDITIONED_CONNECTION_THEOREM.md').read_text(encoding='utf8')
    import re
    seen=re.findall(r'Hor_oper\^\w+ = \{([^}]+)\}',e)
    f,c=[set(v.split(', ')) for v in seen]
    assert c-f=={'corridor'} and f<=c
    print('PASS R65, R66 and E033. The archived E033 diagnostic adds corridor. No P1 identification.')
    cradle185.run(q)

def subsets(elements):
    return [frozenset(t) for n in range(len(elements)+1) for t in combinations(elements,n)]

def read_and_permission():
    # Three symbols denote possible marked lifts, independent of the physical model.
    allsets=subsets(('i','j','k'))
    masks=Counter()
    for marks,m0,m1 in product(allsets,repeat=3):
        x,y=marks&m0,marks&m1
        assert x^y==marks&(m0^m1)
        assert bool((m1-m0)&marks)==bool(y-x)
        if x==y:masks['same']+=1
        elif x and y:masks['both enabled']+=1
        elif y:masks['opens']+=1
        else:masks['closes']+=1
    assert sum(masks.values())==512
    print('PASS 512 comparisons of formal marked sets and permissions.',dict(sorted(masks.items())))
    # Exhaust all partial maps on two labels. None means undefined.
    maps=list(product((None,0,1),repeat=2))
    def compose(g,x):return None if x is None else g[x]
    distinguish=hidden=0
    for p,p2,j in product(maps,repeat=3):
        a,b=[tuple(compose(j,t) for t in z) for z in (p,p2)]
        assert (a==b)==all(compose(j,x)==compose(j,y) for x,y in zip(p,p2))
        if set(j)=={0,1}: assert (a==b)==(p==p2)
        if p!=p2:
            if a==b:hidden+=1
            else:distinguish+=1
    assert hidden>0 and distinguish>0
    print('PASS 729 directed comparisons including partiality.',distinguish,'different maps distinguished,',hidden,'different maps hidden.')
    # For fixed available endpoint records, an input through them alone cannot vary.
    # An extra parent field may or may not affect the output.
    results=Counter()
    for table in product((0,1),repeat=4):
        for local in (0,1):
            y0,y1=(table[2*local+i] for i in (0,1))
            results['constant' if y0==y1 else 'sensitive']+=1
    assert results=={'constant':16,'sensitive':16}
    print('PASS All binary decisions on a local label and another parent field. Both constant and sensitive responses exist.')
    # Unchanged final label vs every-prefix witness in the two-mark test.
    words=returns=0
    for n in range(10):
        for w in product((0,1),repeat=n):
            h=[0]
            for a in w:h.append(h[-1]^a)
            assert (not any(h))==(not any(w))
            if h[-1]==0 and any(h):returns+=1
            words+=1
    print('PASS',words,'two-mark words,',returns,'returns with a failed prefix.')

if __name__=='__main__':
    references()
    read_and_permission()
    print('PASS ER185 conditional checks only. No new coefficient or P1 transition.')

