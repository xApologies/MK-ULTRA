"""ER120. Finite gluing and typed relational representation tests only.
Bits enumerate all possible Boolean records and are not physical values.
"""
from itertools import product
from pathlib import Path
import json

def verify():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    source=json.loads((Path(__file__).resolve().parent/'contact.json').read_text(encoding='utf-8'))
    source_labels={}
    for side in ('A','B'):
        rec=source['input_'+side]
        for i,j in product((1,2),repeat=2):
            v=rec['name'].lower()+'_'+str(i)+str(j)
            source_labels[v]=rec['matrix'][i-1][j-1]
    a,b=(source['input_'+s]['interface_locus'] for s in ('A','B'))
    witness=source['construction']
    assert witness['identifications']==[a+' ~ '+b]
    q='q'
    pi={v:(q if v in (a,b) else v) for v in source_labels}
    vertices=set(pi.values())
    assert len(vertices)==7 and source_labels[a]==source_labels[b]==witness['shared_state_label']=='N'
    support=lambda h:{v for v,active in h.items() if active}
    # Enumerate record predicates on the eight source occurrences. Only
    # records that agree on the two marked occurrences descend unchanged.
    admitted=0; both_zero=0
    for values in product((False,True),repeat=len(source_labels)):
        f=dict(zip(source_labels,values))
        g={pi[v]:value for v,value in f.items()}
        extends=all(g[pi[v]]==f[v] for v in f)
        assert extends==(f[a]==f[b])
        if not extends:continue
        admitted+=1
        assert support(g)=={pi[v] for v in support(f)}
        if not f[a]:
            assert not f[b] and not g[q]
            both_zero+=1
    assert (admitted,both_zero)==(128,64)
    # The quotient receives all vertices, so there is no modification
    # of its support preserving both pullbacks.
    for data in product((False,True),repeat=len(vertices)):
        g=dict(zip(sorted(vertices),data))
        assert any(g[pi[v]] for v in source_labels)==bool(support(g))
    print('PASS 256 Boolean source records, 128 descend, 64 descend with both marks zero. No extra site support from strict descent.')
    # External witness retains its ordered arguments. Role union and signed
    # incidence in the direct image are different mathematical observations.
    assert witness['fusion_relation_nonempty'] and not witness['empty_set_mutated']
    r=witness['fusion_relation']
    slots={a:(r,1),b:(r,2)}
    projected={w:{slots[v] for v in slots if pi[v]==w} for w in vertices}
    assert support(projected)=={q} and projected[q]=={(r,1),(r,2)}
    assert slots[a]!=slots[b]
    assert (pi[a],pi[b])==(q,q)
    assert not any(int(pi[b]==w)-int(pi[a]==w) for w in vertices)
    assert {pi[v] for v,val in source_labels.items() if val=='E'}.isdisjoint(support(projected))
    print('PASS role union retains two ordered arguments at the single null. Direct edge is a loop with zero signed incidence.')
    # Local gadget in 34.214. Ignore all unrelated vertices. This orientation
    # encodes dependency on the arguments. It is not a physical approach path.
    p1,p2,statement='p1','p2','statement'
    external={p1,p2,r,statement}
    def reachable(edges,start):
        seen={start}
        while True:
            more=seen|{y for x,y in edges if x in seen}
            if more==seen:return seen
            seen=more
    for s,t,n in [(a,b,6),(q,q,5)]:
        edges={(s,p1),(t,p2),(p1,r),(p2,r),(r,statement)}
        V={s,t}|external
        assert len(V)==n and len(edges)==5
        # Connected after forgetting arrows, acyclic with these arrows.
        undirected=edges|{(y,x) for x,y in edges}
        assert reachable(undirected,r)==V
        assert all(x not in reachable(edges,y) for x,y in edges)
        induced={(x,y) for x,y in undirected if x in external and y in external}
        assert len(induced)==6 and reachable(induced,r)==external
        assert {x for x,y in induced if y==r}==external-{r}
        if s!=t:assert t not in reachable(edges,s) and s not in reachable(edges,t)
    print('PASS relation presentation has 6 vertices before and 5 after endpoint identification, 5 directed incidences in either case. The four external nodes induce a connected undirected star.')
    # Conditional coarse support test. Suppose every extra node is mapped
    # to q, the direct endpoints keep zero, and support uses existential image.
    # Test all formal supports and compare positive vs signed summation.
    marked={q}|external
    projection={v:q for v in marked}
    surviving=0
    for flags in product((False,True),repeat=len(external)):
        values=dict(zip(sorted(external),flags))
        values[q]=False
        image={projection[v] for v in marked if values[v]}
        assert (q in image)==any(flags)
        assert (q in image)==(sum(flags)>0)
        if q not in image:surviving+=1
    assert surviving==1
    canceled=[v for v in product((-1,0,1),repeat=len(external)) if any(v) and sum(v)==0]
    assert len(canceled)==18
    print('PASS if all four external nodes project to q, exactly 1 of 16 supports leaves q unsupported under existential image. Signed tests have 18 nontrivial zero sums out of 81 arrays.')
if __name__=='__main__':verify()
