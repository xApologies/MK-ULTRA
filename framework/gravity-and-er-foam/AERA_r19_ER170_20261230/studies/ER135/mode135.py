"""Exact combinatorial checks for ER135. Comparison charts are not physical kernels."""
from itertools import permutations,product
from collections import Counter
from fractions import Fraction
from contact127 import subsets,distances

def simple_bypasses(G,u,q,v):
    # One fixed orientation, u-q-v, followed by a simple path from v back to u.
    active={q,v}
    counts=Counter()
    def visit(vertex):
        if vertex==u:
            counts[len(active)]+=1
            return
        for y in G[vertex]-active:
            active.add(y)
            visit(y)
            active.remove(y)
    visit(v)
    return counts

def port_labels(t,r7):
    a,b=t.a,t.b
    def label(l,p):
        _,r,c,z=p
        return l[r][c]^z
    cases=[]
    for X,Y in product([r7['L'],r7['R']],repeat=2):
        if label(X,a)==label(Y,b)==0:
            assert label(X,t.u0)==label(Y,t.v0)==1
            cases.append((X,Y))
    assert cases==[(r7['L'],r7['R'])]
    assert t.pi[a]==t.pi[b]==t.q and t.q not in t.F
    assert t.u!=t.v and {t.u,t.v}<=t.F

def chart(t,r7):
    port_labels(t,r7)
    G,u,q,v=t.G,t.u,t.q,t.v
    assert all(x in G[y] and ((x in t.F)!=(y in t.F)) for x in G for y in G[x])
    assert len(distances(G,q))==len(G)
    # Under any probability row with this support the external parity flips.
    epsilon={x:(1 if x in t.F else -1) for x in G}
    for x in G:
        assert {epsilon[y] for y in G[x]}=={-epsilon[x]}
    pairs=[(j,k) for j in G[u] for k in G[j]]
    assert len(pairs)==12 and len({k for j,k in pairs})==7
    assert [(j,k) for j,k in pairs if k==v]==[(q,v)]
    assert len(G[u])==3 and len(G[q])==6
    support=Counter()
    for U in subsets(list(G[u])):
        if U:
            for V in subsets(list(G[q])):
                if V:
                    support[q in U, v in V]+=1
                    assert all(epsilon[z]==-epsilon[u] for z in U)
                    assert all(epsilon[z]==-epsilon[q] for z in V)
    assert support=={(1,1):128,(1,0):124,(0,1):96,(0,0):93}
    assert sum(support.values())==441
    print('PASS',t.hosts,'port labels force the original diagonal pair in the fixed two-seed chart.')
    print('PASS',t.hosts,'full graph',len(G),'vertices,',sum(map(len,G.values()))//2,
          'edges. 12 walks, 7 endpoints. 441 directed row supports:',128,124,96,93)
    cut=t.F|t.S
    thin={x:G[x]&cut for x in cut}
    assert thin[u]==thin[v]=={q}
    assert {x for x in thin if {u,v}&thin[x]}=={q}
    iso={x for x in thin if not thin[x]}
    assert len(iso)==(2 if t.hosts=='AB' else 0)
    assert set(distances(thin,q))==cut-iso
    assert not simple_bypasses(thin,u,q,v)
    # Deleting q tests whether a simple cycle can contain the specified turn.
    H={x:y-{q} for x,y in G.items() if x!=q}
    circles=simple_bypasses(G,u,q,v)
    if t.hosts=='AB':
        assert not circles and v not in distances(H,u)
    else:
        assert distances(H,u)[v]==10
        assert circles=={12:64,14:448,16:1488,18:2720,20:2832,22:1408,24:256}
        assert sum(circles.values())==9216
    print('PASS',t.hosts,'restricted graph',len(thin),'positions,',len(iso),
          'isolates, two leaf rows. Simple cycles through u-q-v, full:',dict(sorted(circles.items())),', restricted: 0.')
    # Exhaust all flip patterns on q and its six neighbors. None changes the pair inputs.
    # This checks which algebraic proof applies, not the physical attainability of flips.
    other=G[q]-{u,v}
    assert len(other)==4
    branch=Counter()
    for S in subsets([q,u,v,*other]):
        toggled={x for x in G[q] if (x in S)!=(q in S)}
        if not {u,v}<=toggled:branch['common row']+=1
        else:branch[len(toggled)]+=1
        if len(S)<=1:
            if {u,v}<=toggled:
                assert S=={q} and len(toggled)==6
                assert Fraction(2,len(toggled))**2==Fraction(1,9)
            else:assert not {u,v}<=toggled
    assert branch=={'common row':96,2:2,3:8,4:12,5:8,6:2}
    assert sum(n for k,n in branch.items() if k not in (2,3))==118
    print('PASS',t.hosts,'128 local flip patterns. 96 common-row, 22 with at least four complements on the both-toggle branch, 10 outside this quarter bound proof.')

def register(r10):
    seams=[e[0] for e in r10['ep']]
    assert len(set(seams))==4
    words={w for n in range(1,5) for w in permutations(seams,n) if 'p1' in w}
    assert [sum(len(w)==i for w in words) for i in range(1,5)]==[1,6,18,24]
    nexts={w:{w+(p,) for p in seams if p not in w} for w in words}
    assert all(a<=words for a in nexts.values())
    row={w:{w} for w in words}
    ranks=[];counts=[]
    for k in range(5):
        assert all(len(v)==len(w)+k and v[:len(w)]==w for w,Y in row.items() for v in Y)
        # Prefix uniqueness implies disjoint column supports. Nonzero rows are independent.
        assert sum(map(len,row.values()))==len(set().union(*row.values()))
        ranks.append(sum(bool(t) for t in row.values()))
        counts.append(sum(map(len,row.values())))
        row={w:{v for s in Y for v in nexts[s]} for w,Y in row.items()}
    assert ranks==[49,25,7,1,0] and counts==[49,33,18,6,0]
    print('PASS one-use P1 append register, powers 0 through 4. Nonzero counts',counts,'ranks',ranks)

def middle():
    # Separate existential projections can create a false path on collapsed records.
    possible=['q after input 1','q after input 2']
    outcomes=Counter()
    for arrival,departure in product(list(subsets(possible)), repeat=2):
        coarse=bool(arrival and departure)
        exact=bool(arrival&departure)
        outcomes[coarse,exact]+=1
    assert outcomes=={(False,False):7,(True,False):2,(True,True):7}
    # Check the support consequence when all representatives agree on exit existence.
    # Two x states, two y states, one z state. Each relation is a binary support.
    n=0
    for mask in product((0,1),repeat=6):
        first=[set(j for j in range(2) if mask[i*2+j]) for i in range(2)]
        second=set(j for j in range(2) if mask[4+j])
        if bool(first[0])!=bool(first[1]) or len(second)==1:continue
        result=[bool(row&second)for row in first]
        assert result==[bool(first[0]) and bool(second)]*2
        n+=1
    assert n==20
    assert all(not(p[0]==1 and p[1]==2) for p in permutations(range(3)) if all(p[p[i]]==i for i in range(3)))
    print('PASS 16 two-record joins. 9 coarse positives, 7 exact positives. 20 uniform-support tests. One addressed involution cannot send u to q and q to v.')

