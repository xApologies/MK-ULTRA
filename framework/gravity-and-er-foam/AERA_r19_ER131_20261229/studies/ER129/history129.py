"""Ordered-history comparison on the joined star. No transfer is postulated."""
from collections import Counter, defaultdict
from itertools import permutations, product

def arcs(w):
    return tuple(zip(w,w[1:]))

def counts(w):
    return frozenset(Counter(arcs(w)).items())

def walk(u,q,v,order):
    return (u,q)+tuple(a for j in order for a in (j,q))+(v,)

def check(t):
    u,q,v=t.u,t.q,t.v
    arms=t.G[q]-{v}
    assert len(arms)==5 and u in arms
    p=next(iter(arms-{u}))
    w1,w2=walk(u,q,v,(p,u)),walk(u,q,v,(u,p))
    c={(u,q):2,(q,u):1,(q,p):1,(p,q):1,(q,v):1}
    assert Counter(arcs(w1))==Counter(arcs(w2))==c
    assert w1[-3:]==(u,q,v) and w2[-3:]==(p,q,v)
    # Both the whole chart and the induced subgraph on fills and seams
    # contain the entire six-arm star, with all other edges ignored here.
    assert (arms|{v})<=t.F and q in t.S
    # Examine every ordered sequence with 0 to 5 return excursions,
    # repetitions allowed. Check origins on each count fiber.
    by_count=defaultdict(set)
    total=0
    for size in range(6):
        for order in product(arms,repeat=size):
            w=walk(u,q,v,order)
            a=arcs(w)
            assert w[0]==u and w[-1]==v and v not in w[:-1]
            assert all(j in t.G[i] for i,j in a)
            assert {j for i,j in a if i==v}==set()
            assert {i for i,j in a if j==v}=={q}
            assert {j for i,j in a[:1] if i==q}==set()
            assert {i for i,j in a[:1] if j==q}=={u}
            assert (w[-3:]==(u,q,v))==(w[-3]==u)
            by_count[counts(w)].add(w[-3])
            total+=1
    assert total==3906 and len(by_count)==252
    for signature,origins in by_count.items():
        departing={j for (i,j),m in signature if i==q and j!=v and m>0}
        assert origins==(departing or {u})
    all_once={walk(u,q,v,order) for order in permutations(arms)}
    assert len(all_once)==120
    assert len({counts(w) for w in all_once})==1
    assert Counter(w[-3] for w in all_once)=={j:24 for j in arms}
    assert sum(w[-3:]==(u,q,v) for w in all_once)==24
    print(f'PASS {t.hosts}. Two displayed words, all {total} walks with up to five excursions, {len(by_count)} count classes. Exact possible origins and first-arrival directions confirmed.')
    print(f'PASS {t.hosts}. One excursion per arm other than v. 120 orders, one directed count record, five immediate origins, 24 immediate u-q-v passages.')
    # At event level the incoming view yields the desired operand pairs.
    a1,a2=arcs((u,q,v))
    assert ((a1[1],a1[0]),(a2[1],a2[0]))==((q,u),(v,q))
    assert v in set(a2)-set(a1) and set(a1)&set(a2)=={q}
    print(f'PASS {t.hosts}. First edge endpoints alone omit the successor v value needed for the direct second self term.')

