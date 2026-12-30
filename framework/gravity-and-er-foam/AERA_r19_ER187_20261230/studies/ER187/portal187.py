"""ER187 diagnostics on the cited graph and finite sets. No P1 data are inferred."""
from itertools import product
from collections import Counter
from pathlib import Path
import json
from test186 import graph
from partitions186 import partitions
here=Path(__file__).resolve().parent

def subsets(xs):
    xs=tuple(sorted(xs))
    return [frozenset(x for x,t in zip(xs,bits) if t) for bits in product((0,1),repeat=len(xs))]

def fine():
    q,edges=graph()
    assert len(set(edges.values()))==8
    assert all(x!=y for x,y in edges.values())
    # Only equality of ordered fine endpoint types is necessary in this test.
    names=sorted(edges)
    typed=[t for t in partitions(len(names)) if all(c!=d or edges[p]==edges[r]
           for p,c in zip(names,t) for r,d in zip(names,t))]
    assert typed==[tuple(range(8))]
    print('PASS Among 4140 partitions exactly one respects parallel fine types. No reverse can replace a token under this comparison.')
    for merge01,merge23 in product((0,1),repeat=2):
        def cls(p):
            return {'p10':'p01' if merge01 else 'p10','p32':'p23' if merge23 else 'p32'}.get(p,p)
        cases=survives=equal=sole=new=0
        for F in subsets(names):
            m={x:{cls(p) for p in F if edges[p][0]==x} for x in q}
            for p in F:
                x,y=edges[p]
                a,b=m[x],m[y]
                cases+=1
                survives+=cls(p) in b
                equal+=a==b
                sole+=len(a)>1 and len(b)==1 and b<a
                new+=bool(b-a)
        assert cases==1024
        assert (survives,equal,sole,new)==(128*(merge01+merge23),64*merge01+32*merge23,
                                           32*(merge01+merge23),608-96*merge01-64*merge23)
        print('PASS Coarse mergers',merge01,merge23,'over',cases,'uses. Used class present, equal sets, strict drop to singleton, new class:',survives,equal,sole,new)

def history():
    q,E=graph()
    # The prefix contains an already executed token that cannot be the next token.
    def walk(h):
        x='r1'
        for p in h:
            if E[p][0]!=x:return None
            x=E[p][1]
        return x
    L=('p10','p01')
    R=('p12','p21')
    assert walk(L)==walk(R)=='r1'
    assert walk(L[:1]*2) is None and walk(L[:1]+('p01',))=='r1'
    # If all words containing the old symbol are removed, a literal prefix cannot pass.
    W={h[:j] for h in [L,R] for j in range(3)}
    short={h for h in W if 'p10' not in h}
    assert not any(('p10',p) in short for p in E)
    assert ('p10','p01') in W
    # Distinct prefixes, equal endpoint. Same family on both sides in each test.
    results=Counter()
    for chosen in subsets((L+('p10',),L+('p12',),R+('p10',),R+('p12',))):
        family=W|chosen
        assert all(walk(h) and all(h[:k] in family for k in range(len(h)+1)) for h in family)
        reads=tuple(int(h+('p10',) in family) for h in (L,R))
        results[reads]+=1
    assert results==Counter({x:4 for x in product((0,1),repeat=2)})
    # A parent joint append retains internal witnesses without inventing extra parent steps.
    joint=('joint',('p10','p01'))
    prefix=('prior',)
    assert (prefix+(joint,))[-1][1]==L and prefix+(joint,)!=prefix+L
    print('PASS Prefix tests. 16 shared families yield each pair of membership answers four times. Parent joint append differs from a two-token path.')

def marks():
    # Two candidates in each of two classes. These are abstract witnesses, not graph vertices.
    W=subsets(range(4))
    project=lambda s:{x//2 for x in s}
    K={0,1}
    rows=Counter()
    for a,b in product(W,repeat=2):
        pre,post=project(a),project(b)
        assert bool(a&K)==(0 in pre) and bool(b&K)==(0 in post)
        sat={x for x in range(4) if x//2 in pre}
        assert (a==sat)==all((x in a)==(y in a) for x in range(4) for y in range(4) if x//2==y//2)
        if b<=a:
            assert post<=pre
            assert not (0 not in pre and 0 in post)
            assert (post=={0} and len(pre)>1)==(bool(b&K) and bool(a-K) and not (b-K))
            rows['restrict']+=1
            rows['unique']+=post=={0} and len(pre)>1
        if 0 not in pre and 0 in post:assert b&K-a
        for p in a:
            a1=a-{p}
            assert (project(a1)!=pre)==(not any(t//2==p//2 for t in a1))
        rows['all']+=1
    assert rows=={'all':256,'restrict':81,'unique':15}
    print('PASS Marked class test. 256 paired subsets, 81 restrictions, 15 previously multiple cases become uniquely marked, zero first permissions by deletion.')
    return rows

def check():
    fine()
    history()
    marks()
    model=json.loads((here/'qmo/QMO-AST-DM-WL-001_HISTORY_LEDGER_OPERATIVE_CORRIDOR_MASK.json').read_text(encoding='utf8'))
    assert model['status']=='SOURCE_MATCHED_WORK_LAYER_TYPED_CANDIDATE_NOT_PARENT_PROMOTED'
    runtime=(here/'qmo/transduction_runtime_v0_1.py.txt').read_text(encoding='utf8')
    assert 'SCHEMA_LEVEL_UNTIL_INSTANCE_GENERATORS_ARE_LOADED' in runtime and '"mutation_performed":False' in runtime
    print('PASS Source scope. Work-layer mask remains conditional. The cited query surface supplies no instantiated P1 generator.')
if __name__=='__main__':check()
