"""Conditional tests of the implication, of source rows and of the chart.
Finite records below are comparison cases, never a selection of physical edges.
"""
from itertools import product
from collections import Counter
from contact127 import subsets

def permission():
    # The only assertion about enabling used here is the one-way implication.
    cases={bits:{b for b in (False,True) if not b or all(bits)}
           for bits in product((False,True),repeat=4)}
    assert Counter(map(len,cases.values()))=={1:15,2:1}
    assert cases[(True,)*4]=={False,True}
    assert all(ans=={False} for bits,ans in cases.items() if not all(bits))
    print('PASS 34.653 alone. 15 patterns veto traversal. Passing all four tests leaves both answers compatible with the implication.')

def project(t):
    q,u,v,pi=t.q,t.u,t.v,t.pi
    # A position quotient is not a traversal operation.
    assert t.a!=t.b and q==pi[t.a]==pi[t.b]
    assert len({u,q,v})==3
    assert {(pi[i],pi[j]) for i,j in [(t.a,t.b),(t.b,t.a)]}=={(q,q)}
    direct={(t.u0,t.a),(t.b,t.v0)}
    assert all(j in t.g[i] for i,j in direct)
    assert not [(i,j,k) for i,j in direct for l,k in direct if j==l]
    assert {(pi[i],pi[j]) for i,j in direct}=={(u,q),(q,v)}
    # No retained edge has two filled endpoints on the original cube chart.
    for host in t.hosts:
        arcs=[(pi[i],pi[j]) for i in t.g if i[0]==host for j in t.g[i]]
        assert len(arcs)==24
        assert all((i in t.F)!=(j in t.F) for i,j in arcs)
    L,R=({pi[i] for i in t.g[j]} for j in [t.a,t.b])
    assert L=={u,pi['A',0,0,0],pi['A',1,1,0]}
    assert R=={v,pi['B',0,1,0],pi['B',1,0,0]}
    assert not L&R and L|R==t.G[q] and L|R<=t.F
    pairs=list(product(subsets(L),subsets(R)))
    assert len(pairs)==64
    assert [(a,b) for a,b in pairs if a==b]==[(set(),set())]
    assert len({frozenset(a|b) for a,b in pairs})==64
    print(f'PASS {t.hosts}. P1 projects to (q,q) as an ordered pair. Granted column steps compose only in the projected example. Across 64 host row pairs only the two empty rows agree.')

def rows(t):
    # Each eligible token is associated to a fixed receiver and one source.
    # A second copy tests parallel edges, never a presumption about tag count.
    for i,expected in [(t.q,6),(t.v,3)]:
        names=t.G[i]
        assert len(names)==expected
        for copies in (1,2):
            tokens=[(j,k) for j in names for k in range(copies)]
            count=equal=proper=0
            for status in product(range(3),repeat=len(tokens)):
                # 0 inactive, 1 allowed but unused, 2 used.
                A={token for token,c in zip(tokens,status) if c>=1}
                O={token for token,c in zip(tokens,status) if c==2}
                active={j for j,k in A}
                occupied={j for j,k in O}
                assert O<=A and occupied<=active<=names
                covered=all(any((j,k) in O for k in range(copies)) for j in active)
                assert covered==(occupied==active)
                if covered:
                    equal+=1
                    proper+=int(O!=A)
                count+=1
            # Per source: all inactive, or at least one token used.
            assert count==3**(copies*expected)
            assert equal==(1+3**copies-2**copies)**expected
            assert proper==equal-2**(copies*expected)
            assert bool(proper)==(copies>1)
            print(f"PASS {t.hosts} at {'q' if i==t.q else 'v'}, {copies} token(s) per source. {count} records, {equal} equal rows, {proper} equal with different token sets.")
    restricted=t.G[t.v]&(t.S|t.F)
    assert restricted=={t.q}
    for A in subsets(restricted):
        for O in subsets(A):
            if O:assert O==A=={t.q}
    # Even restricting to full-chart rows with one used q input, x and y
    # can be retained independently under subgraph inclusion alone.
    assert {frozenset(A-{t.q}) for A in subsets(t.G[t.v]) if t.q in A}=={
        frozenset(B) for B in subsets({t.x,t.y})}
    print(f'PASS {t.hosts}. Under inclusion alone, a used q input at v leaves four possible full-chart active lists. On fills and seams it forces the unique row containing q.')

