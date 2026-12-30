"""ER181 information tests. These finite sets and orders are not P1 laws."""
from itertools import permutations,product
from collections import Counter

def closure():
    # Exhaust all idempotent self maps on four points and binary components.
    n=4
    points=range(n)
    cases=0
    for c in product(points,repeat=n):
        if any(c[c[x]]!=c[x] for x in points): continue
        for d in product((0,1),repeat=n):
            change=tuple(d[x]!=d[c[x]] for x in points)
            readable=all(c[x]!=c[y] or change[x]==change[y]
                         for x in points for y in points)
            assert readable== (not any(change))
            assert readable==all(d[x]==d[c[x]] for x in points)
            cases+=1
    print('PASS',cases,'idempotent map and binary component pairs on a stable four-point domain.')

def delimiters():
    # c0<c1<c2<c3 represent cuts, e,f can each lie in one of three gaps.
    # Union arbitrary extra strict edges among internal nodes c1,c2,e,f.
    nodes=tuple('12ef')
    edges=set(permutations(nodes,2))-{('1','2'),('2','1')}
    edges=sorted(edges)
    posets=set()
    linearizations=[s for s in permutations(nodes) if s.index('1')<s.index('2')]
    for mask in product((0,1),repeat=len(edges)):
        p={(a,b) for (a,b),flag in zip(edges,mask) if flag}|{('1','2')}
        for t in nodes:
            p.update({(x,y) for x,y in product(nodes,repeat=2)
                      if (x,t) in p and (t,y) in p})
        if not any(x==y for x,y in p): posets.add(frozenset(p))
    counts=Counter()
    for p in posets:
        allowed=[s for s in linearizations if all(s.index(x)<s.index(y) for x,y in p)]
        q=p|{('0',x) for x in '12ef3'}|{(x,'3') for x in '12ef'}
        for effect in 'ef':
            observed={sum(s.index(u)<s.index(effect) for u in '12') for s in allowed}
            predicted={k for k in range(3) if
                       (effect,str(k)) not in q and (str(k+1),effect) not in q}
            assert observed==predicted
            certain={k for k in range(3) if
                     (str(k),effect) in q and (effect,str(k+1)) in q}
            assert certain==(predicted if len(predicted)==1 else set())
            counts[len(predicted)]+=1
    print('PASS',len(posets),'orders with four ordered cuts and two internal effects.')
    print('Possible slots per effect',sorted(counts.items()))

def verify():
    if not __debug__:raise ValueError('Enable assertions')
    closure()
    delimiters()

if __name__=='__main__':verify()
