"""ER100. Reversible, one-bit cube support, all supported walks admitted.
Compare a fine cycle-space rank and the contracted graph on every edge mask.
Run with Python 3.10+, no other packages. No embedding or physical rates.
"""
from itertools import product,combinations
V=list(product((0,1),repeat=3))
E=[(i,j) for i,j in combinations(range(8),2) if sum(u!=v for u,v in zip(V[i],V[j]))==1]
Z={e for e in E if V[e[0]][2]!=V[e[1]][2]}
def components(edges):
    lab=list(range(8))
    for i,j in edges:
        a,b=lab[i],lab[j]
        lab=[a if x==b else x for x in lab]
    return len(set(lab))
def check(t,msg):
    if not t:raise AssertionError(msg)
    print('PASS',msg)
counts=[0]*4
winners=set()
for mask in product((0,1),repeat=12):
    F=frozenset(e for e,v in zip(E,mask) if v)
    H=F-Z
    c,h=components(F),components(H)
    # Cycle ranks subtract because the kernel of the vertical readout is
    # precisely the space of cycles supported on H, including isolated sites.
    rank=(len(F)-8+c)-(len(H)-8+h)
    if not 0<=rank<=3 or (rank==3)!=(Z<=F and h==2):
        raise AssertionError((F,rank))
    counts[rank]+=1
    if rank==3:winners.add(F)
minimal={F for F in winners if not any(G<F for G in winners)}
check(sum(counts)==4096 and len(winners)==25,'rank three exactly on 25 of the 4096 possible reversible supports')
check(len(minimal)==16 and all(len(F)==10 and Z<=F for F in minimal),
      'sixteen inclusion-minimal supports: four vertical contacts and two horizontal trees')
print('Counts for rank 0, 1, 2 and 3:',*counts)
