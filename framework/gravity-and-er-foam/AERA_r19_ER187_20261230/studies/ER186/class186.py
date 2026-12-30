"""Diagnostic quotient test on the archived graph. No operative equivalence assumed."""
from collections import Counter
from partitions186 import partitions
from test186 import graph

def compare():
    read,edges=graph()
    tokens=tuple(sorted(edges))
    endpairs={p:tuple(read[x] for x in edges[p]) for p in tokens}
    following={p:tuple(r for r in tokens if edges[r][0]==edges[p][1]) for p in tokens}
    def survivors(labels):
        return {p:frozenset(r for r in following[p] if labels[p]==labels[r]) for p in tokens}
    coarse=survivors(endpairs)
    assert {k:sorted(v) for k,v in coarse.items() if v}=={
        'p01':['p10'],'p10':['p01'],'p23':['p32'],'p32':['p23']}
    count=Counter()
    preserving=Counter()
    for pattern in partitions(len(tokens)):
        labels=dict(zip(tokens,pattern))
        replace=survivors(labels)
        n=sum(bool(r) for r in replace.values())
        count[n]+=1
        assert not replace['p45']
        if all(labels[p]!=labels[r] or endpairs[p]==endpairs[r] for p in tokens for r in tokens):
            preserving[n]+=1
            assert all(replace[p]<=coarse[p] for p in tokens)
    assert sum(count.values())==4140
    assert preserving=={0:1,2:2,4:1}
    print('PASS All 4140 portal partitions. Number of used tokens with some next replacement -> patterns:',dict(sorted(count.items())))
    print('PASS Four equivalences preserve both ordered coarse readings. Possible replacement counts:',dict(sorted(preserving.items())),'. No P1 quotient selected.')
if __name__=='__main__':
    compare()
