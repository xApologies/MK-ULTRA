"""ER154. A conditional recovery test using R34 incident-update subwords.
One tile changes per event. IDs are distinct and coordinate-free in time,
sites known. Retained records are complete endpoint subwords, no more and
no less. No other order data or event legality assumed. The five-site scope
is {s,t,b0,b1,u}. Histories at hidden sites and joint events lie outside.
"""
from collections import Counter
from itertools import permutations, combinations, groupby
from math import factorial, prod, comb

arms=('s','t','b0','b1')
slots=arms+('u',)
spokes=tuple(('u',a) for a in arms)
mixed=(('b1','s'),('b0','t'))
hosts=(('s','t'),('b0','b1'))
opposites=(('s','b0'),('t','b1'))

def log(w,edges):
    return tuple(tuple(i for i,a in w if a in e) for e in edges)

def singleton(w,edges):
    # Each successive event pair appears together in some retained log.
    return all(any(a in e and b in e for e in edges)
               for (_,a),(_,b) in zip(w,w[1:]))

def multiplicities(w):
    # Each u event occurs in every spoke. Its copies must be identified
    # by the same ID. It separates gaps in every endpoint subword.
    gaps=[Counter()]
    for _,a in w:
        if a=='u':gaps.append(Counter())
        else:gaps[-1][a]+=1
    star=prod(factorial(sum(g.values()))//prod(factorial(v) for v in g.values()) for g in gaps)
    both=prod(comb(sum(g.values()),g['b1']+g['s']) for g in gaps)
    # The ring X,Y,A,B is K2,2 on opposite pairs. All comparisons of
    # one event from each side are known. Same-side runs stay fixed as
    # event sets. Each run is a free shuffle of two named-site subwords.
    def side(a):
        if a=='u':return None
        return 0 if a in opposites[0] else 1
    ring=1
    for key,run in groupby((a for _,a in w),key=side):
        if key is not None:
            g=Counter(run)
            ring*=comb(sum(g.values()),g[opposites[key][0]])
    return star,both,ring

for scope in (slots,slots+('s','u')):
    # Permute all event IDs even if the same tile changes twice.
    words=list(permutations(enumerate(scope)))
    edgesets=(spokes,spokes+mixed,spokes+mixed+hosts,spokes+mixed+hosts+opposites)
    hist=[]
    for k,edges in enumerate(edgesets):
        views=Counter(log(w,edges) for w in words)
        for w in words:
            n=views[log(w,edges)]
            assert (n==1)==singleton(w,edges)
            if k<3:assert n==multiplicities(w)[k]
        hist.append((len(views),views and Counter(views.values())[1],max(views.values())))
        if len(scope)==5:
            print('PASS',len(edges),'R34 edge subwords on 120 five-event orders. Fiber size to number of views:',dict(sorted(Counter(views.values()).items())))
    assert hist[-1]==(len(words),len(words),1)
    if len(scope)==5:assert hist==[(16,0,24),(36,8,6),(78,48,4),(120,120,1)]
    print('PASS',len(words),'orders on',len(scope),'event IDs. Counts (views, singleton views, max fiber):',hist)

# Membership in both groups is a present incidence claim, not a chronology.
# A complete star can certify a token at either endpoint under a matched,
# exhaustive endpoint incidence convention. With unknown optional edges,
# hiding both endpoints makes the presence of that token indistinguishable.
for edges in (mixed,mixed+hosts):
    counts=Counter()
    for n in range(6):
        for S in combinations(slots,n):
            known=tuple(i for i,e in enumerate(edges) if set(S)&set(e))
            views={tuple(mask>>i&1 for i in known) for mask in range(1<<len(edges))}
            assert (len(views)==2**len(edges))==(len(known)==len(edges))
            if len(known)==len(edges):counts[n]+=1
    assert counts==({2:4,3:8,4:5,5:1} if edges==mixed else {2:2,3:6,4:5,5:1})
    print('PASS Complete incidence lists covering',len(edges),'tested boundaries, by number of inspected sites:',dict(sorted(counts.items())))
