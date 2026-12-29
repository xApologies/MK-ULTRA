"""Conditional R35 ordered profile compatibility, no basin placement selected.
Only the coarse pair field is considered. History and availability are separate.
"""
from collections import Counter
from itertools import product

BASINS=tuple('ROYGBV')


def decorations(edges,anchors):
    return {(i,j):(anchors[i],anchors[j]) for i,j in edges}


def recover(edges,table):
    # The same occupied occurrence must have one coarse label wherever
    # read, regardless of whether it appears first or second.
    if set(edges)!=set(table):return None
    labels={}
    for i,j in edges:
        x,y=table[i,j]
        for v,c in ((i,x),(j,y)):
            if c not in BASINS or c!=labels.setdefault(v,c):return None
    return labels


def verify(r):
    if not __debug__:raise RuntimeError('Enable assertions.')
    all_edges=set()
    vertices={(s.name,k) for s in r['s2'].values() for k in (2,3)}
    for _,a,i,b,j in r['ep']:
        A=((a,2),(a,3))
        B=((b,2),(b,3))
        edges=set(product(A,B))|set(product(B,A))
        assert len(edges)==8 and not edges&all_edges
        all_edges.update(edges)
        assert all(sum(t in edge for edge in edges)==4 for t in A+B)
    assert len(all_edges)==32
    assert all(sum(t in edge for edge in all_edges)==8 for t in vertices)
    # Last seam is isomorphic to any other for this incidence check.
    distinct=Counter()
    for colors in product(BASINS,repeat=4):
        assignment=dict(zip(A+B,colors))
        table=decorations(edges,assignment)
        assert recover(edges,table)==assignment
        for i,j in product(A,B):
            assert table[i,j]==table[j,i][::-1]
        n=len(set(table.values()))
        distinct[n]+=1
        assert (n==8)==(len(set(colors))==4)
        # Mutate any one endpoint entry on a single ordered pair. The
        # other incidences still force the original anchor.
        for e in edges:
            for k in range(2):
                entry=list(table[e])
                entry[k]=BASINS[(BASINS.index(entry[k])+1)%len(BASINS)]
                changed=table.copy()
                changed[e]=tuple(entry)
                assert recover(edges,changed) is None
    assert sum(distinct.values())==1296 and distinct[8]==360
    print('PASS conditional 8-entry ordered profile tables:',sum(distinct.values()),
          'consistent assignments,',distinct[8],'with all 8 distinct.')
    print('PASS conditional occupied-corner profile incidences per anchor: 4 in one seam and 8 in the complete square. No boundary or basin assignment inferred.')
    # Bipartition by diagonally opposite hosts. This is forced by the
    # four R10 contacts for the hypothesis of all mixed profiles.
    U={v for v in vertices if v[0] in ('q11','q22')}
    V=vertices-U
    assert len(U)==len(V)==4 and all_edges==set(product(U,V))|set(product(V,U))
    from itertools import combinations
    options=[set(c) for k in range(1,5) for c in combinations(BASINS,k)]
    assert len(options)==56
    maxall=0
    maxseparated=0
    for X,Y in product(options,repeat=2):
        p,q,t=len(X),len(Y),len(X&Y)
        n=len(set(product(X,Y))|set(product(Y,X)))
        assert n==2*p*q-t*t and t>=max(0,p+q-6)
        assert (n==28)==(p==q==4 and t==2)
        maxall=max(maxall,n)
        # All individual seams fully separated requires disjoint labels
        # across opposite parts and two distinct labels per host.
        if t==0 and min(p,q)>=2:maxseparated=max(maxseparated,n)
    assert maxall==28 and maxseparated==18
    print('PASS all',len(options)**2,'pairs of coarse label sets. Maximum',maxall,
          'distinct ordered profiles across 32 turns, or',maxseparated,
          'when all four seams are each fully distinguishable internally.')
