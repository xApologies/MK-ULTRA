"""Conditional role projections on the three admitted mixed relations.
Each role appears once per active parent block. These masks count roles,
not basin values, physical units, or available P1 generators.
"""
from itertools import product
from collections import Counter
from math import comb,prod

S,B,U,E=1,2,4,8
ROLES=(S,B,U)
EDGES=(S|B,S|U,B|U)
HEADS=(S|B|E,S|U,B|U)

def view(word):
    return tuple(tuple(a & e for a in word if a&e) for e in HEADS)

def decode(logs):
    """Return a parent support word, or None on inconsistent logs. No E here."""
    if len(logs)!=3:
        return None
    ptr=[0]*3
    sizes=list(map(len,logs))
    word=[]
    while ptr!=sizes:
        first=[logs[i][ptr[i]] if ptr[i]<sizes[i] else 0 for i in range(3)]
        # Each role must occur in both of its incident first entries.
        active=sum(r for r in ROLES if all(a&r for a,e in zip(first,EDGES) if e&r))
        if not active:
            return None
        for i,e in enumerate(EDGES):
            if active&e:
                if first[i]!=active&e:
                    return None
                ptr[i]+=1
        word.append(active)
    return tuple(word)

def gap_count(logs,ties=False):
    """Allow a standalone X refresh E and optionally an E sharing a parent
    block with U. E is visible only at X. Other E sharing is outside the test.
    """
    x,left,right=logs
    if any(z not in (S,B,S|B,E) for z in x):
        return 0
    core=decode((tuple(z for z in x if z!=E),left,right))
    if core is None:
        return 0
    def gaps(w,skip):
        counts=[0]
        for a in w:
            if a==skip:counts[-1]+=1
            else:counts.append(0)
        return counts
    es,us=gaps(x,E),gaps(core,U)
    assert len(es)==len(us)
    def count(e,u):
        if not ties:
            return comb(e+u,u)
        return sum(comb(e,j)*comb(e+u-j,e) for j in range(min(e,u)+1))
    return prod(count(e,u) for e,u in zip(es,us))

def small_words(symbols,n):
    for m in range(n+1):
        yield from product(symbols,repeat=m)

def expanded(n,ties):
    # A tie contributes two units so the enumeration takes whole view fibers.
    yield ()
    for a in range(1,9+int(ties)):
        a=E|U if a==9 else a
        w=2 if a==(E|U) else 1
        if w<=n:
            for tail in expanded(n-w,ties):
                yield (a,)+tail

def run():
    assert view((S,B))[1:]==view((B,S))[1:]==view((B|S,))[1:]
    assert decode(((S,B),(U,S),(B,U))) is None
    count=0
    for w in small_words(range(1,8),6):
        assert decode(view(w))==w
        count+=1
    print('PASS',count,'endpoint support words through 6 blocks decoded exactly.')
    choices=[tuple(small_words([r for r in ROLES if r&e]+[e],3)) for e in EDGES]
    accepted={logs:decode(logs) for logs in product(*choices) if decode(logs) is not None}
    # Every nonempty parent block touches at least 2 logs. Total local length
    # <= 9 implies parent length <= 4.
    actual={view(w):w for w in small_words(range(1,8),4) if max(map(len,view(w)))<=3}
    assert actual==accepted
    print('PASS',prod(map(len,choices)),'candidate triples through 3 entries per log,',len(accepted),'accepted.')
    for ties in (False,True):
        counts=Counter(view(w) for w in expanded(5,ties))
        assert all(gap_count(logs,ties)==v for logs,v in counts.items())
        print('PASS E and U', 'ties allowed' if ties else 'distinct blocks',
              sum(counts.values()),'words of expanded length at most 5,',
              len(counts),'views,',sum(v>1 for v in counts.values()),'ambiguous, maximum multiplicity',max(counts.values()))
    assert view((E,U))==view((U,E))==view((E|U,))
if __name__=='__main__':
    run()
