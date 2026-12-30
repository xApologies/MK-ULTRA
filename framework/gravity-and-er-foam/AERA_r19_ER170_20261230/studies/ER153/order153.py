"""ER153. Local orders on the four arms of P1.

Test assumptions: one distinct occurrence ID per arm, matching metadata,
History restriction by deleting IDs outside a region. No occurrence or
law of restriction is asserted to be active in the registered state.
The full 27-chart parity presentation is conditional.
"""
from itertools import product, combinations, permutations
from collections import Counter

def add(v,w):
    return tuple(i+j for i,j in zip(v,w))

def cube(o):
    return {add(o,d) for d in product(range(2),repeat=3)}

def restrict(word,part):
    return tuple(i for i in word if i in part)

def order(seq,bits):
    return tuple(pair[::-1] if b else pair for b,pair in zip(bits,seq))

def codeword(w,pairs):
    return tuple(w.index(i)>w.index(j) for i,j in pairs)

names=('s','t','b0','b1')
ring=tuple(zip(names,names[1:]+names[:1]))
opposite=(('s','b0'),('t','b1'))
all_words=tuple(permutations(names))
charts={o:cube(o) for o in product(range(3),repeat=3)}
for q in product((1,2),repeat=3):
    sites={k:add(q,d) for k,d in zip(names,((0,-1,0),(1,0,0),(0,1,0),(-1,0,0)))}
    visible={o:frozenset(k for k,p in sites.items() if p in C) for o,C in charts.items()}
    assert max(map(len,visible.values()))==2
    assert Counter(V for V in visible.values() if len(V)==2)=={frozenset(e):2 for e in ring}
    for i,j in ring:
        pair=[o for o,V in visible.items() if {i,j}==V]
        assert {o[2] for o in pair}=={q[2]-1,q[2]}
        assert {sum(o)%2 for o in pair}=={0,1}
    outcomes=Counter()
    for signs in product((0,1),repeat=4):
        edges=order(ring,signs)
        edgeword={frozenset(e):e for e in edges}
        words={o:edgeword.get(V,tuple(sorted(V))) for o,V in visible.items()}
        # Check all pair restrictions. Triple consistency follows by
        # restricting equal subwords further, also tested directly below.
        for n in (2,3):
            for T in combinations(charts,n):
                overlap=frozenset.intersection(*(visible[o] for o in T))
                assert len({restrict(words[o],overlap) for o in T})==1
        extensions=[w for w in all_words if all(restrict(w,V)==words[o] for o,V in visible.items())]
        assert (not extensions)==(len(set(signs))==1)
        outcomes[len(extensions)]+=1
    assert outcomes=={0:2,1:8,2:4,4:2}
print('PASS Eight interior P1 placements. All 16 arm-order patterns agree on every pair and triple restriction. Numbers with 0, 1, 2, 4 global words are 2, 8, 4, 2.')
# Optional extra comparisons supplied by a larger organization. No unit
# chart contains either opposite pair. Opposite comparisons are extra data.
for m in range(3):
    for extra in combinations(opposite,m):
        C=Counter(codeword(w,ring+extra) for w in all_words)
        assert len(C)==(14,18,24)[m]
        assert max(C.values())==(4,2,1)[m]
print('PASS Adding 0, 1 or 2 specified opposite comparisons yields 14, 18 or 24 distinguishable views of the 24 possible global words.')
