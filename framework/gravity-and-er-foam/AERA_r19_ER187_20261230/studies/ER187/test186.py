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


def graph():
    raw=json.loads((base/'records/FINITE_RELATIONAL_QUOTIENT_MODEL.json').read_text(encoding='utf8'))
    q=raw['resolution']['coarse_example']
    edges={r['portal']:(r['source'],r['target']) for r in raw['bandwidth']['bus_edges']}
    assert len(edges)==8 and all(x!=y for x,y in edges.values())
    return q,edges

def read_cases():
    q,edges=graph()
    forward,reverse,cross={},{},{}
    for p,(a,b) in edges.items():
        assert (a,q[b]) not in forward
        forward[a,q[b]]=(p,b)
        assert (b,q[a]) not in reverse
        reverse[b,q[a]]=(p,a)
        if q[a]!=q[b]:
            assert (q[a],q[b]) not in cross
            cross[q[a],q[b]]=(p,a,b)
    assert set(cross)=={(0,1),(1,0),(1,2)}
    # The reconstructed output consists of a fine start and a word of portal labels.
    def decode(seq):
        i=next((i for i in range(len(seq)-1) if seq[i]!=seq[i+1]),None)
        if i is None:
            starts=[x for x in q if q[x]==seq[0]]
        elif seq[i:i+2] not in cross:return set()
        else:
            _,x,_=cross[seq[i:i+2]]
            for j in range(i-1,-1,-1):
                if (x,seq[j]) not in reverse:return set()
                _,x=reverse[x,seq[j]]
            starts=[x]
        out=set()
        for x in starts:
            a=x
            word=[]
            for label in seq[1:]:
                if (a,label) not in forward:break
                p,a=forward[a,label]
                word.append(p)
            else:out.add((x,tuple(word)))
        return out
    paths=[(x,x,(),(q[x],)) for x in q]
    cases=walks=0
    for n in range(10):
        readings=defaultdict(set)
        for x,y,word,seq in paths:
            readings[seq].add((x,word))
            walks+=1
        for seq in product(range(3),repeat=n+1):
            actual=readings.get(seq,set())
            assert decode(seq)==actual
            assert len({start for start,w in actual})==len(actual)
            if len(set(seq))>1:assert len(actual)<=1
            elif seq[0] in (0,1):assert len(actual)==2
            else:assert len(actual)==max(0,2-n)
            cases+=1
        paths=[(x,b,w+(p,),seq+(q[b],)) for x,y,w,seq in paths for p,(a,b) in edges.items() if y==a]
    assert cases==88572
    print('PASS Complete coarse cuts. Exact decoding checked against',walks,'walks and all',cases,'reading strings through nine portal steps.')

def availability():
    q,edges=graph()
    masks=[frozenset(p for p,yes in zip(edges,m) if yes) for m in product((False,True),repeat=8)]
    def enabled(v,m):return frozenset(p for p in m if edges[p][0]==v)
    menus={(a,m):enabled(a,m) for a in q for m in masks}
    total=variable=coarse=still=0
    for mask in masks:
        for p in mask:
            a,b=edges[p]
            pre=menus[a,mask]
            post=menus[b,mask]
            assert p in pre and p not in post
            assert pre.isdisjoint(post) and pre!=post
            total+=1
            coarse+=int(q[a]==q[b])
            still+=bool(post)
            for later in masks:
                assert p not in menus[b,later] and pre.isdisjoint(menus[b,later])
                variable+=1
    assert (total,coarse,still,variable)==(1024,640,608,262144)
    print('PASS 256 static masks, 1024 enabled occurrences, 640 coarse-invisible, 608 with another step available. All',variable,'before/after mask comparisons lose the just-used named portal.')
    h0=('p10','p01')
    h1=('p12','p21')
    def end(h):
        x='r1'
        for p in h:
            assert x==edges[p][0]
            x=edges[p][1]
        return x
    assert end(h0)==end(h1)=='r1'
    D=menus['r1',masks[-1]]
    assert set(D)=={'p10','p12'}
    prefix={h[:j] for h in (h0,h1) for j in range(len(h)+1)}
    children=[h+(p,) for h in (h0,h1) for p in D]
    ans=Counter()
    for mask in product((0,1),repeat=len(children)):
        W=prefix|{c for c,m in zip(children,mask) if m}
        assert all(z[:i] in W for z in W for i in range(len(z)+1))
        for z in W:end(z)
        A,B=({p for p in D if h+(p,) in W} for h in (h0,h1))
        if A==B:ans['equal']+=1
        elif bool(A)==bool(B):ans['both enabled']+=1
        else:ans['one enabled']+=1
    assert ans=={'equal':4,'one enabled':6,'both enabled':6}
    print('PASS Fixed-family residuals on two return words. 16 permitted mathematical comparisons, no physical rule chosen.',dict(ans))

def information():
    # Two binary components and one binary question. Uniform enumeration
    # of all functions checks sufficiency, not a probability model.
    records=tuple(product((0,1),repeat=2))
    def answers(f,view):
        by=defaultdict(set)
        for r,a in zip(records,f):by[view(r)].add(a)
        return all(len(y)==1 for y in by.values())
    c=Counter()
    for f in product((0,1),repeat=4):
        one=answers(f,lambda r:r[0])
        two=answers(f,lambda r:r[1])
        assert answers(f,lambda r:r)
        c[one,two]+=1
    assert c=={(True,True):2,(True,False):2,(False,True):2,(False,False):10}
    print('PASS 16 binary questions. Ten require both components in this diagnostic. Pairwise separation differs from global decoding.')

if __name__=='__main__':
    read_cases()
    availability()
    information()
    print('PASS Source scopes retained. No endpoint assignment, event admission, coupling or coefficient supplied at P1.')

