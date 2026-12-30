"""Exact state-level compatibility test for the archived R63 comparison.
The symbols encode joint equality of two endpoint readings on six fine labels.
They are neither a choice of P1 map nor an assignment of any physical parameter.
"""
from pathlib import Path
import json
from collections import Counter

def partitions(n, start=(0,)):
    if len(start)==n:
        yield start
        return
    for a in range(max(start)+2):
        yield from partitions(n,start+(a,))

def test(path):
    sample=json.loads(Path(path).read_text(encoding="utf8"))
    nodes=tuple('r'+str(i) for i in range(6))
    coarse=tuple(sample['resolution']['coarse_example'][v] for v in nodes)
    assert coarse==(0,0,1,1,2,2)
    directed=[(nodes.index(e['source']),nodes.index(e['target'])) for e in sample['bandwidth']['bus_edges']]
    assert sorted(directed)==[(0,1),(1,0),(1,2),(2,1),(2,3),(3,2),(3,4),(4,5)]
    def factors(outer,through):
        return all(through[i]!=through[j] or outer[i]==outer[j] for i in range(6) for j in range(6))
    def unchanged(t,edges):
        return sum(t[i]==t[j] for i,j in edges)
    all_reads=tuple(partitions(6))
    assert len(all_reads)==203 and len(set(all_reads))==203
    totals=Counter()
    reconstruct=Counter()
    through_coarse=Counter()
    mutual=[]
    for t in all_reads:
        a,b,c,d,e=(x==y for x,y in zip(t,t[1:]))
        k=unchanged(t,directed)
        assert k==2*(a+b+c)+d+e
        totals[k]+=1
        if factors(coarse,t):
            assert not b and not d
            assert k==2*(a+c)+e
            reconstruct[k]+=1
        if factors(t,coarse):
            assert a and c and e and k>=5
            through_coarse[k]+=1
        if factors(t,coarse) and factors(coarse,t):mutual.append(t)
    assert mutual==[coarse]
    assert sum(reconstruct.values())==8 and sum(through_coarse.values())==5
    print('PASS R63 state-level restriction comparison. 203 equality patterns. Edge count -> pattern count:',dict(sorted(totals.items())))
    print('PASS Coarse pair determined by endpoints, 8 patterns:',dict(sorted(reconstruct.items())))
    print('PASS Endpoints determined by coarse pair, 5 patterns:',dict(sorted(through_coarse.items())))
    print('PASS Exactly one equality pattern with mutual determination, 5 candidate edges. No fixed witness or operative membership assumed.')
if __name__=='__main__':
    test(Path(__file__).resolve().parent/'records'/'FINITE_RELATIONAL_QUOTIENT_MODEL.json')
