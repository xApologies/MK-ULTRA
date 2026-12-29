"""ER119. Conditional checks on the two complementary cubes at P1.
The sets below are graph subsets, not assignments of physical organization.
No coefficient, state change at a null or admissible traversal is introduced.
"""
from itertools import combinations, permutations, product
from pathlib import Path
from collections import Counter
import json

V=frozenset(product((0,1),repeat=3))
def dist(x,y):return sum(a!=b for a,b in zip(x,y))
def subsets(S):
    for n in range(len(S)+1):
        for t in combinations(S,n):
            yield frozenset(t)
def components(S,nb):
    unseen=set(S);out=[]
    while unseen:
        group={unseen.pop()};stack=list(group)
        while stack:
            add=unseen & nb[stack.pop()]
            unseen-=add;group|=add;stack.extend(add)
        out.append(frozenset(group))
    return out

def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    r=json.loads((Path(__file__).parent/'contact.json').read_text(encoding='utf-8'))
    assert r['construction']['identifications']==['l_12 ~ r_11']
    nb={x:{v for v in V if dist(x,v)==1} for x in V}
    raw={};ports={};upper={}
    for h in 'AB':
        rec=r['input_'+h]
        z=rec['interface_locus']
        p=(int(z[-2])-1,int(z[-1])-1,0)
        F=frozenset((i,j,k) for i,j,k in V if (rec['matrix'][i][j]=='E')!=bool(k))
        assert p not in F and len(F)==4
        p1=(1-p[0],1-p[1],0)
        L={x for x in F if x[2]==0}
        u=p[:2]+(1,);v=p1[:2]+(1,)
        raw[h]=F;ports[h]=p;upper[h]=u
        assert nb[p]==L|{u} and nb[p1]==L|{v} and F==L|{u,v}
        assert all(not nb[x]&F for x in F)
        assert all(len(components(S,nb))==len(S) for S in subsets(F))
        # r19 34.1829. A coarse column with one filled and one empty entry
        # forgets which level contains the filled site. Its sign, if retained,
        # remains attached to that entry. This is not a permission to reorder.
        columns=tuple(product((0,1),repeat=2))
        fiber=[frozenset(c+(z,) for c,z in zip(columns,heights))
               for heights in product((0,1),repeat=len(columns))]
        assert len(fiber)==16 and F in fiber
        connected=[S for S in fiber if len(components(S,nb))==1]
        assert connected==[frozenset(c+(t,) for c in columns) for t in (0,1)]
        assert Counter(len(components(S,nb)) for S in fiber)=={1:2,2:12,4:2}
        assert sum(p not in S for S in fiber)==8
        assert [S for S in connected if p not in S]==[connected[1]]
        assert all(not (p not in S and L&S) for S in connected)
        # Footprints of the two lower ports in arbitrary raw shell subsets.
        footprints=Counter()
        for S in subsets(F):
            a,b=nb[p]&S,nb[p1]&S
            assert (a!=b)==bool({u,v}&S)
            assert (len(a)!=len(b))==(len({u,v}&S)==1)
            assert a&L==b&L
            if len(S)==3:footprints[len(a),len(b)]+=1
        assert footprints=={(2,2):2,(2,3):1,(3,2):1}
        # A cube isometry fixing p permutes its three incident directions.
        # Coordinates relative to p are only a device for enumerating this group.
        def transform(x,perm):
            return tuple(x[j]^p[j]^p[i] for i,j in enumerate(perm))
        def fixed(group):
            return {x for x in F if all(transform(x,g)==x for g in group)}
        group=list(permutations(range(3)))
        for g in group:
            assert {transform(x,g) for x in F}==F
            assert transform(p,g)==p
            assert all(dist(x,y)==dist(transform(x,g),transform(y,g)) for x,y in combinations(V,2))
        assert fixed(group)=={v} and dist(v,p)==3
        chart=[g for g in group if g[2]==2]
        assert fixed(chart)=={u,v}
        assert all(any(transform(x,g)!=x for g in chart) for x in L)
        # The hypothetical connected supersets include graph vertices outside
        # raw occupancy. They are diagnostic only.
        C=[S for S in subsets(V-{p}) if S>=F and len(components(S,nb))==1]
        assert Counter(map(len,C))=={6:3,7:1}
        assert [S for S in C if p1 not in S]==[V-{p,p1}]
    print('PASS 16 column orderings per host give 2, 12, 2 supports with 1, 2, 4 components. None connected holding the lower null and any lower filled corner.')
    print('PASS two source cubes. Each full shell complement of a singleton core gives counts (2,2) twice, (2,3) or (3,2) once. All 16 shell subsets per host checked.')
    print('PASS pointed cube fixed occupied sites. Antipode only without a marked layer, two upper mates with a marked lower face. No selection rule inferred.')
    print('PASS all graph supersets of four filled sites omitting port 0. Three connected six-site sets and one seven-site set. Omitting both ports leaves one connected superset.')

    for sync in (False,True):
        # The registered lift glues only the lower port. The alternative
        # product after gluing additionally identifies the upper mates.
        q=('q',);m=('m',)
        def image(h,x):
            if x==ports[h]:return q
            if sync and x==upper[h]:return m
            return (h,x)
        host={h:{image(h,x) for x in V} for h in 'AB'}
        shared=host['A']&host['B']
        assert shared==({q,m} if sync else {q})
        A,B=host['A']-shared,host['B']-shared
        W=host['A']|host['B']
        F={image(h,x) for h in 'AB' for x in raw[h]}
        graph={x:set() for x in W}
        for h in 'AB':
            for x in V:
                graph[image(h,x)].update(image(h,y) for y in nb[x])
        assert (len(W),sum(map(len,graph.values()))//2,len(F))==((14,23,7) if sync else (15,24,8))
        assert all(not graph[x]&F for x in F)
        assert set(components(W-shared,graph))=={frozenset(A),frozenset(B)}
        assert len(components(W-{q},graph))==(1 if sync else 2)
        assert len(graph[q])==(5 if sync else 6)
        cnt=Counter()
        for S in subsets(W-{q}):
            if not S&A or not S&B or len(components(S,graph))!=1:continue
            assert sync and m in S
            if F<=S:cnt[len(S)]+=1
        assert cnt==({11:9,12:6,13:1} if sync else {})
        if sync:
            assert graph[q]&host['A']&host['B']=={m}
            # Removing all lower ports on both hosts leaves a connected
            # full raw superset only by including four additional vertices.
            other={image(h,(1-x[0],1-x[1],0)) for h,x in ports.items()}
            only=W-{q}-other
            assert len(only-F)==4 and len(components(only,graph))==1
    print('PASS P1 lower-only and product-after-gluing graphs (vertices, edges, occupied) = (15,24,8) and (14,23,7). No occupied edges in either.')
    print('PASS all q-avoiding subsets. A connected set reaching both exclusive sides requires the shared upper mate. With all raw filled sites retained, product graph has 9, 6, 1 connected supersets of sizes 11, 12, 13.')
if __name__=='__main__':verify()
