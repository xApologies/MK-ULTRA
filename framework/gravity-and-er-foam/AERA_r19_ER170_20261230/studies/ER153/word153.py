"""ER153 | Conditional common-word test. Each distinct inherited event is
address-bound, occurs once and restricts to charts containing that address.
No event, ordering or History restriction is assigned to the actual P1.
Digits 0 and 1 abbreviate the registered b0 and b1 positions.
"""
from itertools import combinations,product,permutations
from collections import Counter

def restrict(word,slots):
    return ''.join(x for x in word if x in slots)

def extensions(words):
    """Count linear extensions from the local precedence constraints."""
    tokens=set().union(*map(set,words))
    order=set(pair for w in words for pair in zip(w,w[1:]))
    def count(left):
        if not left:return 1
        starts=left-{j for i,j in order if i in left}
        return sum(count(left-{i}) for i in starts)
    return count(tokens)

def analyse(hosts,expected):
    pool=set().union(*map(set,hosts))
    direct=Counter(tuple(restrict(w,h) for h in hosts) for w in permutations(pool))
    totals=Counter()
    # Local comparisons on all pairs of chart intersections.
    for words in product(*[permutations(h) for h in hosts]):
        if any(restrict(words[i],hosts[j])!=restrict(words[j],hosts[i])
               for i,j in combinations(range(len(hosts)),2)):continue
        w=tuple(''.join(k) for k in words)
        k=extensions(w)
        assert direct[w]==k
        if not k and len(hosts)==5:
            assert (all(w[i][0]=='u' for i in (0,1,2,4)) or all(w[i][-1]=='u' for i in (0,1,2,4)))
            assert tuple(t.replace('u','') for t in w[:4]) in [('st','1s','t0','01'),('ts','s1','0t','10')]
        totals[k]+=1
    assert totals==expected
    print('PASS Local supports',','.join(hosts),'pairwise matches',sum(totals.values()),'by 0/1/2/4 common orders',*(totals[k] for k in (0,1,2,4)))

analyse(('st','1s','0t','01'),{0:2,1:8,2:4,4:2})
analyse(('stu','1su','0tu','01'),{0:30,1:48,2:24,4:6})
analyse(('stu','1su','0tu','01','01u'),{0:4,1:48,2:24,4:6})

# Every possible cube sees a subset of one of the four triples.
# Adding copies and subwords from a full sliding cover changes no local
# compatibility test after the four triples and B have been included.
positions={'s':(0,-1,0),'t':(1,0,0),'0':(0,1,0),'1':(-1,0,0),'u':(0,0,1)}
for q in product((1,2),repeat=3):
    actual={k:tuple(x+y for x,y in zip(q,p)) for k,p in positions.items()}
    hyperedges={frozenset(k for k,p in actual.items() if all(0<=v-m<=1 for v,m in zip(p,a))) for a in product(range(3),repeat=3)}
    assert {h for h in hyperedges if not any(h<g for g in hyperedges)}==set(map(frozenset,('stu','1su','0tu','01u')))
print('PASS The four triples are all maximal token supports in the sliding cover for every interior placement.')
