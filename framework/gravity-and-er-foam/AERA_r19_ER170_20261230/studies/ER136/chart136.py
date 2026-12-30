"""ER136. Exact graph reconstruction and conditional direction matching.
No weights, intrinsic path, rule of motion or actual LocalDirs are assigned.
"""
from collections import Counter
from itertools import combinations, permutations, product
from contact127 import distances

axes = (0,1,2)
perms = tuple(permutations(axes))

def ball(G,q,k):
    keep={x for x,d in distances(G,q).items() if d<=k}
    return {x:G[x]&keep for x in keep}

def is_auto(G,map_vertex):
    return (set(map_vertex.values())==set(G) and
            all({map_vertex[z] for z in G[x]}==G[map_vertex[x]] for x in G))

def graph_test(t,r10):
    assert t.hosts=='ABCD'
    names=dict(q11='A',q12='B',q21='D',q22='C')
    ports={h:sorted(x for x in t.g if x[0]==h and x[3]==0 and t.pi[x] not in t.F)
           for h in t.hosts}
    seams={p:frozenset((ports[names[h]][i], ports[names[k]][j]))
           for p,h,i,k,j in r10['ep']}
    assert set(seams.values())==t.S and seams['p1']==t.q
    u,q,v=t.u,t.q,t.v
    cases={}
    for n in range(4):
        for extra in combinations(('p2','p3','p4'), n):
            reg=frozenset(('p1',)+extra)
            pi={x:frozenset([x]) for x in t.g}
            for p in reg:
                for x in seams[p]: pi[x]=seams[p]
            G={x:set() for x in pi.values()}
            for x in t.g:
                G[pi[x]].update(pi[y] for y in t.g[x])
            S={x for x in G if len(G[x])==6}
            assert S=={seams[p] for p in reg}
            assert G[q]==t.G[q] and {u,v}<=G[q]
            # Induced balls carry no host labels or outside degrees.
            H1=ball(G,q,1)
            H2=ball(G,q,2)
            H3=ball(G,q,3)
            assert len(H1)==7 and len(H2)==13
            assert all(H1[x]=={q} for x in H1[q])
            for y in H1[q]-{u}:
                assert is_auto(H1,{x:y if x==v else v if x==y else x for x in H1})
            # In the radius-two ball the two triples are intrinsic.
            def side(x):return {x}|{y for y in H2[q]-{x} if (H2[x]&H2[y])-{q}}
            A=side(u)
            B=H2[q]-A
            assert A=={pi[x] for x in t.g[t.a]} and B=={pi[x] for x in t.g[t.b]}
            assert all(side(x)==A for x in A) and all(side(x)==B for x in B)
            assert all(len(H2[y])==2 for y in set(H2)-H2[q]-{q})
            # At distance three we can see every edge of a distance-two vertex.
            identified={x for x in B if all(len(H3[y])!=6 for y in H3[x]-{q})}
            assert identified==({v} if 'p4' in reg else B)
            # Every B axis permutation fixing b acts on the two-ball. If P4 is
            # absent, it acts on the full graph too. This proves the lower bounds.
            orbit2=set()
            for perm in perms:
                def act(x):
                    if x[0]!='B':return x
                    return ('B',)+tuple(t.b[i+1]^x[j+1]^t.b[j+1] for i,j in enumerate(perm))
                def mv(z):
                    b=[x for x in z if x[0]=='B']
                    return pi[act(b[0])] if b else z
                assert mv(q)==q and mv(u)==u
                assert is_auto(H2,{x:mv(x) for x in H2})
                orbit2.add(mv(v))
                if 'p4' not in reg:
                    assert is_auto(G,{x:mv(x) for x in G})
            assert orbit2==B
            # In the induced fills-and-seams restriction all q leaves except u
            # can be exchanged independently. The two-ball detects their degrees.
            keep=t.F|S
            restricted={x:G[x]&keep for x in keep}
            R2=ball(restricted,q,2)
            leaves={x for x in R2[q]-{u} if len(R2[x])==1}
            assert v in leaves and len(leaves)==5-2*len(reg&{'p3','p4'})
            for y in leaves:
                assert is_auto(restricted,{x:y if x==v else v if x==y else x for x in keep})
            cases[reg]=(len(identified),len(leaves))
    assert len(cases)==8
    words=[w for n in range(1,5) for w in permutations(seams,n) if 'p1' in w]
    assert len(words)==49
    for subset,expect_full,expect_restricted in [
            (words,{1:38,3:11},{1:30,3:16,5:3}),
            ([w for w in words if w[-1]=='p1'],{1:11,3:5},{1:8,3:6,5:2})]:
        full,thin=zip(*(cases[frozenset(w)] for w in subset))
        assert Counter(full)==expect_full and Counter(thin)==expect_restricted
    print('PASS q and incoming u marked. Eight registration sets. Full induced balls give 5, 3, then 1 or 3 possible v images. P4 alone suffices at radius three.')
    print('PASS fills and seams only. The v orbit has size 1, 3 or 5. Among 49 words, singleton counts are 38 full and 30 restricted. Among 16 ending in P1, 11 and 8.')

def direction_test(t,r7):
    a,b=t.a,t.b
    def reflect(x):return r7['M_raw'](x[:3])+(x[3],)
    def arms(x):
        return tuple(x[:i]+(1-x[i],)+x[i+1:] for i in (1,2,3))
    A,B=arms(a),arms(b)
    assert set(A)==t.g[a] and set(B)==t.g[b]
    assert reflect(a)==b and tuple(map(reflect,A))==B
    assert (A[2],B[2])==(t.u0,t.v0)
    # R07 preserves the ordering of the incidence. Reversal is a different map.
    mirrored=tuple(t.pi[reflect(x)] for x in (t.u0,a))
    assert mirrored==(t.v,t.q) and mirrored[::-1]==(t.q,t.v)
    def diff(y,x):return tuple(j-i for i,j in zip(x[1:],y[1:]))
    def det(cols):
        (a,b,c),(d,e,f),(g,h,i)=cols
        return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
    incomingA=[diff(a,x) for x in A]
    outgoingB=[diff(y,b) for y in B]
    assert det(incomingA)==det(outgoingB)==1
    assert incomingA[2]==(0,0,-1) and outgoingB[2]==(0,0,1)
    D=(1,-1,1)
    def mirror(d):return tuple(x*y for x,y in zip(D,d))
    def minus(d):return tuple(-x for x in d)
    assert [minus(mirror(d)) for d in incomingA]==outgoingB
    # Compare total bijections across hosts with separately declared reverse rows.
    counts=Counter()
    for f,g in product(perms,repeat=2):
        reciprocal=all(g[f[i]]==i for i in axes)
        covariant=(f==g)
        proper=(det([outgoingB[j] for j in f])==det(incomingA)
                and det([minus(incomingA[j]) for j in g])==det(list(map(minus,outgoingB))))
        if reciprocal:
            assert covariant==all(f[f[i]]==i for i in axes)
            counts['reciprocal',f[2]]+=1
            if covariant:counts['mirror',f[2]]+=1
            if proper:counts['proper',f[2]]+=1
            if proper and covariant:
                assert f==g==axes
                counts['all',f[2]]+=1
    assert [[counts[name,i] for i in axes] for name in ('reciprocal','mirror','proper','all')]==[
        [2,2,2],[1,1,2],[1,1,1],[0,0,1]]
    print('PASS 36 pairs of cross-host arm permutations. Six reciprocal, four also mirror covariant, three reciprocal and proper, one satisfying all three conditions.')

def check(t,r7,r10):
    graph_test(t,r10)
    direction_test(t,r7)
