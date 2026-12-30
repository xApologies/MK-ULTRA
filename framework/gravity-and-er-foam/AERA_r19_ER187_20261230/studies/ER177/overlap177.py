"""ER177. Tests on the projected label domain, not assignments to P1.

Run without -O. A pair is the ordered argument list used by its upper
profile. The lower X edge has its own orientation. Sections use the
conditional conventions of ER153–176. No choice of physical law is made.
"""
from collections import defaultdict,Counter
from itertools import product, permutations
from math import factorial
if not __debug__:
    raise RuntimeError("Assertions required.")
C=tuple('ROYGBV')
labels=tuple(product(C,repeat=4))
def triple(q):
    a,b,c,d=q
    return ((a,b),(a,d),(c,b))
def components(domain,charts):
    """Finest shared value independently determined from each chart."""
    adj=defaultdict(set)
    for q in domain:
        row={(i,triple(q)[i]) for i in charts}
        for v in row:
            adj[v].update(row)
    seen=set()
    groups=[]
    for v in adj:
        if v in seen:
            continue
        block=set()
        todo=[v]
        while todo:
            w=todo.pop()
            if w not in block:
                block.add(w)
                todo.extend(adj[w]-block)
        seen|=block
        groups.append(frozenset(block))
    return groups
assert len(set(map(triple,labels)))==len(labels)==1296
single=[q for q in labels if len(set(triple(q)))==1]
assert len(single)==36
for charts,n in [((0,1),6),((0,2),6),((1,2),1),((0,1,2),1)]:
    groups=components(labels,charts)
    assert len(groups)==n
    assert all(len(g)==36*len(charts)//n for g in groups)
    if n>1:
        slot=0 if 1 in charts else 1
        assert all(len({pair[slot] for i,pair in g})==1 for g in groups)
    print('Full independent lower labels. Local shared components for',
          ''.join('AXY'[i] for i in charts),n)
strict=components(single,(0,1,2))
assert len(strict)==36 and all(len(g)==3 for g in strict)
assert len({(x,y) for q in labels for x,y in [triple(q)[1:]]})==36**2
print('Strict equal-pair restriction. AXY shared components',len(strict))

def neighbors(x):
    i=C.index(x)
    return {C[(i+1)%len(C)],C[(i-1)%len(C)]}
count=Counter()
for f in product(C,repeat=len(C)):
    inv=len(set(f))==len(C)
    active=all(x!=y for x,y in zip(C,f))
    adjacent=all(y in neighbors(x) for x,y in zip(C,f))
    count['total']+=1;count['everywhere_changed']+=active
    count['permutations']+=inv;count['derangements']+=inv and active
    count['neighbor']+=adjacent;count['neighbor_permutations']+=inv and adjacent
    if adjacent:
        sign=tuple((C.index(y)-C.index(x))%6 for x,y in zip(C,f))
        assert inv==(sign[0]==sign[2]==sign[4] and sign[1]==sign[3]==sign[5])
assert count==dict(total=6**6,everywhere_changed=5**6,permutations=factorial(6),
                   derangements=265,neighbor=64,neighbor_permutations=4)
print('All total label maps F(s). Optional neighbor restriction uses the cyclic candidate only.',dict(count))
single_set=set(single)
obs=Counter()
for q in labels:
    a,b,c,d=q
    A,X,Y=triple(q)
    for r in C:
        if r==a:
            continue
        q1=(r,b,c,d)
        assert triple(q1)==((r,b),(r,d),Y)
        obs['s_only']+=1
        obs['s_neighbor']+=r in neighbors(a)
        if q in single_set:
            assert q1 not in single_set and (a,b,r,d) not in single_set
            assert (r,b,r,d) in single_set
            obs['strict_joint']+=1
            obs['strict_joint_neighbor']+=r in neighbors(a)
assert obs==dict(s_only=6480,s_neighbor=2592,strict_joint=180,strict_joint_neighbor=72)
print('Projected transitions at fixed t. Strict joint changes the b0 label as well.',dict(obs))
