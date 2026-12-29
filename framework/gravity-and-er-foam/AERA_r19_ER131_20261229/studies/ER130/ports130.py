"""Section, closure and domain tests. No operator on physical states is assumed."""
from itertools import product
from collections import Counter

def check(t):
    pi,g=t.pi,t.g
    a,b,q,u,v=t.a,t.b,t.q,t.u,t.v
    assert {a,b}==q
    # Neighborhood-indexed partial operations on tagged occurrences.
    T={i:{pi[j]:j for j in g[i]} for i in g}
    assert all(len(T[i])==len(g[i])==3 for i in g)
    assert T[t.u0][q]==a and T[b][v]==t.v0 and v not in T[a]
    assert T[a][u]==t.u0 and u not in T[b]
    assert set(T[a]).isdisjoint(T[b])
    # One-step strong observation refinement of the quotient, then stability.
    ids={i:pi[i] for i in g}
    numbers=[len(set(ids.values()))]
    for turn in (1,2):
        signatures={i:(ids[i],frozenset((j,ids[z]) for j,z in T[i].items())) for i in g}
        ids={i:k for k,s in enumerate(set(signatures.values())) for i in g if signatures[i]==s}
        numbers.append(len(set(ids.values())))
    assert numbers==([15,16,16] if t.hosts=='AB' else [28,32,32])
    print(f'PASS {t.hosts}. Future-equivalence refinement of tagged steps by target. Class counts {numbers}.')
    # Enumerate every position-preserving map. The only nontrivial fibers have two members.
    ports=sorted(i for i in g if len(pi[i])==2)
    count=Counter()
    for values in product(*(sorted(pi[i]) for i in ports)):
        C={i:i for i in g}; C.update(zip(ports,values))
        count['maps']+=1
        assert all(pi[C[i]]==pi[i] for i in g)
        if any(C[C[i]]!=C[i] for i in g):continue
        count['idem']+=1
        assert (C[a]==b)==(C[a]==C[b]==b)
        assert not (C[a]==b and C[b]==a)
        # C after a raw partial map never fills a hole in its domain.
        closed={i:{j:C[z] for j,z in T[i].items()} for i in g}
        assert all(set(closed[i])==set(T[i]) for i in g)
        assert (v in closed[closed[t.u0][q]])==(C[a]==b)
        count['handoff']+=int(C[a]==b)
        mirror={a:b,b:a}
        local_equivariant=all(mirror[C[i]]==C[mirror[i]] for i in q)
        assert local_equivariant==(C[a]==a and C[b]==b)
        # Test the stronger selector assumption on ALL seams.
        if not all(len({C[i] for i in K})==1 for K in t.S):continue
        count['section']+=1
        kept=set(C.values())
        assert len(kept)==len(t.Q)
        row={pi[i]:{pi[j] for j in g[i]&kept} for i in kept}
        assert (u in row[q])==(C[a]==a)
        assert (q in row[v])==(C[b]==b)
        assert (u in row[q])!=(q in row[v])
        assert row[v]==({t.x,t.y}|({q} if C[b]==b else set()))
        assert (row[v]&(t.F|t.S))==({q} if C[b]==b else set())
        count['from_a']+=int(u in row[q])
        assert sum(map(len,row.values()))//2==12*len(t.hosts)-3*len(t.S)
        pushed={(C[i],C[j]) for i in g for j in g[i]}
        assert len(pushed)==24*len(t.hosts)
        assert sum(j not in g[i] for i,j in pushed)==6*len(t.S)
    m=len(t.S)
    assert count==dict(maps=4**m,idem=3**m,handoff=3**(m-1),section=2**m,from_a=2**(m-1))
    print(f"PASS {t.hosts}. {count['maps']} maps, {count['idem']} idempotents, {count['handoff']} with provisional a sent to b. Only identity on the pair commutes with the swap among idempotents.")
    print(f"PASS {t.hosts}. {count['section']} sections, each keeps exactly one required ordered read under induced incidence. {12*len(t.hosts)-3*m} undirected edges remain, {3*m} lost or reassigned.")

def descent():
    # Directly compare existence of a well-defined partial next map on
    # closed classes against the equation in ER130, including domain.
    domain=range(3)
    total=consistent=strict=0
    for C in product(domain,repeat=3):
        if any(C[C[i]]!=C[i] for i in domain):continue
        for U in product([None,*domain],repeat=3):
            total+=1
            V=[None if j is None else C[j] for j in U]
            agrees=all(len({V[i] for i in domain if C[i]==k})==1 for k in set(C))
            test=all((U[i] is None)==(U[C[i]] is None) for i in domain)
            test=test and all(V[i]==V[C[i]] for i in domain if U[i] is not None)
            assert agrees==test
            consistent+=int(test)
            strict+=int(all(u==v for u,v in zip(U,V)))
    assert total==640
    print(f'PASS Partial map test on three states. {total} pairs of maps, {consistent} factor through closure, {strict} give directly stabilized outputs. These are separate tests.')

