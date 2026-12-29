"""ER116. Static R10 registration eligibility under fixed local order.
Only event labels are compared across prefixes. These are not
physical generators, Bandwidth valuations or probabilities.
"""
from collections import Counter
from itertools import permutations, product

EVENTS = frozenset((1,2,3,4))
WORDS = tuple(permutations(sorted(EVENTS)))
HOST_PAIRS = ((1,3),(1,4),(2,4),(2,3))

def prefixes(words):
    data = {}
    for w in words:
        for k in range(5):
            after = data.setdefault(w[:k], set())
            if k<4:after.add(w[k])
    return data


def verify():
    if not __debug__:raise RuntimeError("Enable assertions.")
    ordinary=prefixes(WORDS)
    assert len(ordinary)==65
    assert all(val==EVENTS-set(h) for h,val in ordinary.items())
    eligible=sum(1 in v for v in ordinary.values())
    assert eligible==16
    print("PASS unrestricted registration order, 65 prefixes. P1 can be added at 16. Every other unused registration stays eligible.")

    # 0 reverses the displayed comparison, 1 uses it, None omits it.
    acyclic=checked=0
    gains=Counter()
    initial=Counter()
    for signs in product((0,1,None), repeat=4):
        edges={(a,b) if s else (b,a) for (a,b),s in zip(HOST_PAIRS,signs) if s is not None}
        valid={w for w in WORDS if all(w.index(a)<w.index(b) for a,b in edges)}
        if not valid:continue
        acyclic+=1
        table=prefixes(valid)
        for h,now in table.items():
            pred={j:{a for a,b in edges if b==j and a not in h} for j in EVENTS-set(h)}
            assert now=={j for j,p in pred.items() if not p}
            if 1 not in now:continue
            later=table[h+(1,)]
            assert now-later=={1}
            assert later-now=={j for j,p in pred.items() if p=={1}}
            assert later-now<={3,4}
            assert (2 in now)==(2 in later)
            Gain=tuple(sorted(later-now))
            gains[Gain]+=1
            if not h:initial[Gain]+=1
            checked+=1
        if signs==(1,1,0,0):
            assert table[()]=={1} and table[1,]=={3,4}
        if signs==(1,1,0,1):
            assert table[()]=={1} and table[1,]=={4}
    assert acyclic==79 and set(initial)=={(),(3,),(4,),(3,4)}
    print('PASS',acyclic,'acyclic local order systems and',checked,'legal P1 additions. Gains without a changed law:',sorted(gains.items()))
    print('PASS initially eligible P1. Gains by partial order specification:',sorted(initial.items()))
    # Pure language comparison with a prescribed observation point.
    # The missing word is a diagnostic only, not a proposal for the square.
    for w in WORDS:
        altered=prefixes(tuple(z for z in WORDS if z!=w))
        common=ordinary.keys()&altered.keys()
        choices={h for h in common if ordinary[h]!=altered[h]}
        assert choices=={w[:2]}
        assert ordinary[w[:2]]-altered[w[:2]]=={w[2]}
        if w==(1,4,3,2):
            assert ordinary[1,4]=={2,3} and altered[1,4]=={2}
    print('PASS 24 single-word exclusions from complete orders. First difference at the two-letter prefix in every case.')
    # Beyond the local-order hypothesis, a single fixed language can
    # disable P4. Both example words are R10 orders. The subset is an
    # illustrative language only, never a physical selection.
    masks=((1,2,3,4),(4,3,2,1))
    table=prefixes(masks)
    assert table[()]=={1,4} and table[1,]=={2}
    print('PASS two-word example. A fixed non-order-only language can lose P4 and gain P2 after P1.')

if __name__=='__main__':verify()
