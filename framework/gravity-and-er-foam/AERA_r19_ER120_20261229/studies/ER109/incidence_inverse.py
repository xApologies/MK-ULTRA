"""Conditional readout checks. No dynamics, edge, color path, or visit is assumed."""
from itertools import product, combinations
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def verify():
    checked = 0
    for n in range(2,6):
        vertices = range(n)
        pairs = tuple(combinations(vertices,2))
        for active in product((False,True),repeat=len(pairs)):
            checked += 1
            edges = [e for e,used in zip(pairs,active) if used]
            star = {v:{e for e in edges if v in e} for v in vertices}
            for u,v in pairs:
                if star[u] and star[u]==star[v]:
                    assert star[u]=={(u,v)}  # the pair is a full K2 component
    print('PASS star inverse on',checked,'labeled simple graphs with two through five vertices.')
    # All ordered profile pairs are tests of information content only.
    colors = 'ROYGBV'
    counts = Counter()
    for a,b,c,d in product(colors,repeat=4):
        counts[a!=c,b!=d]+=1
    assert counts=={(False,False):36,(True,False):180,(False,True):180,(True,True):900}
    print('PASS ordered-profile differences:',sorted(counts.items()))
    print('A change in an ordered entry refers to an anchor, not to a first visit.')


if __name__=='__main__':
    verify()
