"""Compare views of the R10 construction. These are orders, not causal schedules."""
from itertools import permutations,product,combinations
from collections import Counter

def check(d,dist):
    rows=d['ep']; events=tuple(r[0] for r in rows)
    assert events==('p1','p2','p3','p4')
    names=('q11','q12','q22','q21')
    stars=tuple(tuple(e for e,a,_,b,_ in rows if s in (a,b)) for s in names)
    assert stars==(('p1','p3'),('p1','p4'),('p2','p4'),('p2','p3'))
    words=list(permutations(events))
    parts=[]
    def project(h,ids):return tuple(e for e in h if e in ids)
    def fullview(h):return tuple(project(h,ids) for ids in stars)
    for w in words:
        _,classes,_=d['quotient'](list(d['s2'].values()),rows,[events.index(e) for e in w])
        parts.append(d['normalized'](classes))
    assert all(p==parts[0] for p in parts)
    def acyclic(edges):
        left=set(events)
        while left:
            roots=left-{y for x,y in edges if x in left}
            if not roots:return False
            left-=roots
        return True
    counts=Counter(fullview(w) for w in words)
    hist=Counter()
    cyclic=[]
    for family in product(*(permutations(s) for s in stars)):
        for p,q in combinations(family,2):
            joint=set(p)&set(q)
            assert project(p,joint)==project(q,joint)
        n=counts[family]
        assert acyclic(family)==bool(n)
        assert n==sum(all(w.index(x)<w.index(y) for x,y in family) for w in words)
        hist[n]+=1
        if not n:cyclic.append(family)
    assert hist=={0:2,1:8,2:4,4:2}
    cycle=('p1','p4','p2','p3','p1')
    o=set(zip(cycle,cycle[1:]))
    assert {frozenset(x) for x in cyclic}=={frozenset(o),frozenset((y,x) for x,y in o)}
    print('PASS R10. One underlying tagged quotient. The 16 local families have 0, 1, 2, 4 global extensions in 2, 8, 4, 2 cases. The two directed cycles fail exactly.')
    def split(read):return Counter(read(w) for w in words)
    def dec(read,ans):
        return all(read(w)!=read(z) or ans(w)==ans(z) for w,z in combinations(words,2))
    B=stars[1]
    loc=lambda w:project(w,B)
    ranks=lambda w:tuple((w.index(e),e) for e in B)
    prefix=lambda w:w[:1+max(w.index(e) for e in B)]
    assert Counter(split(loc).values())=={12:2}
    assert Counter(split(ranks).values())=={2:12}
    assert Counter(split(prefix).values())=={1:20,2:2}
    before=lambda w:w.index('p1')<w.index('p4')
    imm=lambda w:w.index('p1')+1==w.index('p4')
    assert dec(loc,before) and not dec(loc,imm)
    assert dec(ranks,imm) and dec(prefix,imm)
    assert not dec(fullview,imm)
    for b in permutations(B):
        assert len({prefix(w) for w in words if loc(w)==b})==11
    for w in words:
        entries={(w.index(e),e) for star in stars for e in star}
        assert len(entries)==4 and tuple(e for _,e in sorted(entries))==w
    print('PASS B order alone has 2 readings, adding original positions gives 12, supplying both full prefixes gives 22. The globally validated positions at all four hosts recover all 24 words.')
    reads=[]
    for r in range(6):
        allowed={e for e in events if dist[e]<=r}
        read=lambda w:project(w,allowed)
        reads.append(len(split(read)))
        assert dec(read,before)==(r>=3) and dec(read,imm)==(r>=5)
    assert reads==[1,1,1,6,6,24]
    print('PASS Comparison graph. Distances from v to P1–P4 are 1, 5, 3, 3. Keeping only incident event order in balls of radii 0–5 gives 1, 1, 1, 6, 6, 24 readings.')

