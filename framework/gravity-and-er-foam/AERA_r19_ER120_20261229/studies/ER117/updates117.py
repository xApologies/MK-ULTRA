"""ER117. Finite tests of projection, no shortcuts, feedback and containment.
The symbols in the tests represent equality and incidence only.
"""
from itertools import product
from structure117 import subsets,hosts,touch,ports,alphabet

def port_routes(S,host):
    # Contract each internal two-port crossing to a symbolic edge. Incidence
    # identifications link ports without any internal traversal. Exclude
    # host's own internal segment to enumerate entirely exterior detours.
    graph={(h,p):set() for h in hosts for p in ports[h]}
    def link(a,b,mark):
        graph[a].add((b,mark));graph[b].add((a,mark))
    for h in hosts:
        if h!=host:link((h,ports[h][0]),(h,ports[h][1]),h)
    for i in S:
        link(*touch(i),None)
    start,end=[(host,p) for p in ports[host]]
    def paths(here,past,marks):
        if here==end:
            yield marks; return
        for dest,mark in graph[here]:
            if dest not in past:
                yield from paths(dest,past|{dest},marks+((mark,) if mark else ()))
    return list(paths(start,{start},()))

def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    for S,h in product(subsets,hosts):
        routes=port_routes(S,h)
        if S!=alphabet:assert not routes
        else:assert len(routes)==1 and sorted(routes[0])==sorted(set(hosts)-{h})
    print('PASS 64 host/register checks. Exterior route between distinct ports only on full square, crossing each other host once.')

    # Independently enumerate equivalence patterns of the three preimages
    # over a small additive test space. The general argument uses cancellation.
    U=range(3); injective=merged=0
    for f in product(U,repeat=3):
        for left,right,self_term in product(U,repeat=3):
            args=tuple((u-self_term)%3 for u in (left,right,left+right))
            values=tuple(f[k] for k in args)
            common=len(set(values))==1
            # Reconstructing one of the original values is not enough.
            assert common==all(u in {v for v in U if f[v]==values[0]} for u in args)
            if len(set(f))==3:
                assert common==(left==right==0)
                injective+=1
            if values[0]==values[1] and values[2]!=values[0]:merged+=1
            z=(args[0]+right)%3
            assert (f[z]==values[0])==(z in {u for u in U if f[u]==values[0]})
    assert injective==162 and merged>0
    print('PASS 729 projection cases including',injective,'injective cases and',merged,'equal tagged results inconsistent with the combined sum.')

    # Attachment (set), activation and occupation must not be conflated.
    triples=0
    for offered,chosen,survived in product(subsets,repeat=3):
        if survived<=chosen<=offered:
            assert survived<=offered
            triples+=1
    assert triples==4**4
    assert all(any(s<=c for c in subsets if c<=o)==(s<=o) for s,o in product(subsets,repeat=2))
    print('PASS',triples,'nested candidate/choice/survivor triples in the four-label comparison. No survival assumed.')

    # Fixed incoming B. The remaining inputs are arbitrary two-symbol
    # surrogates for O, C and E (or P). Exhaust every single-valued rule.
    entries=list(product(('alpha','beta'),repeat=3))
    effects=[[0]*8 for k in range(8)]
    for output in product(('allow','deny'),repeat=len(entries)):
        table=dict(zip(entries,output))
        for i,x in enumerate(entries):
            for j,y in enumerate(entries):
                if table[x]!=table[y]:
                    assert x!=y
                    effects[i][j]+=1
    assert all((0<effects[i][j]<256 if i!=j else effects[i][j]==0)
               for i,j in product(range(8),repeat=2))
    print('PASS all 256 two-answer functions of three two-valued arguments at fixed B. Equal input forces equal answer. A difference of input alone is inconclusive.')

