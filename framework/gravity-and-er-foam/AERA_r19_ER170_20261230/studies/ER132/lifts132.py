"""ER132. Exact registration lifts and three conditional tests. Standard library only."""
from itertools import permutations, combinations, product
from collections import Counter

P=frozenset(range(1,5))
def words(s):
    for k in range(len(s)+1):
        yield from permutations(sorted(s),k)
def subsets(s):
    xs=sorted(s)
    return [frozenset(z) for k in range(len(xs)+1) for z in combinations(xs,k)]

def register(t,r10):
    # Limited to one-time, port-disjoint registration, with both layers retained.
    assert t.hosts=='ABCD'
    pairs={i+1:frozenset(p) for i,p in enumerate([
        (('A',0,1,0),('B',0,0,0)), (('D',0,0,0),('C',0,1,0)),
        (('A',1,0,0),('D',1,1,0)), (('B',1,1,0),('C',1,0,0))])}
    assert set(pairs.values())==t.S and pairs[1]==t.q
    hosts={'q11':'A','q12':'B','q22':'C','q21':'D'}
    def translate(s,k):
        # In the R10 verifier k=0,1 enumerate null ports. No ordering
        # of the filled sites is needed to identify any seam.
        h=hosts[s]
        return sorted(x for x in t.g if x[0]==h and x[-1]==0 and t.pi[x] not in t.F)[k]
    for name,s,i,d,j in r10['ep']:
        assert {translate(s,i),translate(d,j)}==pairs[int(name[1:])]
    def pi(S,p):
        return next((pairs[i] for i in S if p in pairs[i]),frozenset([p]))
    QS={s:{pi(s,p) for p in t.g} for s in subsets(P)}
    assert QS[P]==t.Q
    for s,classes in QS.items():
        assert len(classes)==32-len(s) and set.union(*map(set,classes))==set(t.g)
        _,lower,labels=r10['quotient'](list(r10['s2'].values()),[r10['ep'][i-1] for i in sorted(s)])
        assert len(lower)==16-len(s)
        assert {frozenset(translate(*x) for x in c) for c in lower if len(c)==2}=={pairs[i] for i in s}
        assert all(len(c)==1 for c in lower if any(labels[x]=='E' for x in c))
    # In the free path base the second component of an arrow is an ordered suffix.
    def step(point,h,r):
        S=frozenset(h)
        assert point in QS[S] and len(set(h+r))==len(h+r)
        T=S|set(r)
        images={pi(T,p) for p in point}
        assert len(images)==1
        return images.pop(),h+r
    count=Counter()
    count['base_paths']=sum(1 for s in QS for r in words(P-s))
    facts=Counter()
    for h in words(P):
        S=frozenset(h)
        rows=list(words(P-S))
        if 1 in S:assert all(1 not in r for r in rows)
        for r in rows:
            # For a prefix of r, the complementary suffix is the unique
            # factor. Check the action on every starting class.
            for p in QS[S]:
                y=step(p,h,r)
                for j in range(len(r)+1):
                    assert step(*step(p,h,r[:j]),r[j:])==y
                if not r:
                    assert y==(p,h)
                    count['states']+=1
                if p in t.F or p==t.q:
                    assert y[0]==p
                if p==t.u:
                    assert y[0] not in {t.q,t.v}
                if h==(1,):count['from_p1']+=1
                count['all']+=1
                if len(r)==1:
                    count['edges']+=1
                    if r==(1,):count['p1']+=1
            if len(r)!=1:continue
            # Now change ONLY the base. Project exact extensions to subset
            # inclusions. Over an inclusion two suffix orders can compete.
            # Each competing word containing r[0] must have a unique
            # factor after the given extension, with the exact word preserved.
            competitors=[w for w in rows if r[0] in w]
            universal=True
            for w in competitors:
                suffixes=[v for v in words(P-S-set(r)) if set(r+v)==set(w)]
                factors=[v for v in suffixes if r+v==w]
                assert len(factors)==int(w[:1]==r)
                universal &= len(factors)==1
            assert universal==(len(h)==3)
            facts['covers']+=1
            facts['universal']+=universal
            if r==(1,):
                facts[len(h)]+=1
                facts['p1univ']+=universal
                facts['p1weighted']+=universal*len(QS[S])
    assert count==dict(base_paths=168,states=1884,all=7928,edges=1916,p1=479,from_p1=496)
    assert [facts[k] for k in range(4)]==[1,3,6,6]
    assert [facts[k] for k in ('covers','universal','p1univ','p1weighted')]==[64,24,6,174]
    print('PASS R10 order and position. 168 base paths including units, 1884 states, 7928 lifted arrows including units, 1916 elementary lifts.')
    print('PASS All prefix factorizations. 479 fresh P1 position lifts. From the word (P1), 496 lifts. No registered seam separates and no filled address moves.')
    print('PASS Projection to subset inclusions retaining exact words. Universal one-step appends 24/64, P1 appends 6/16 or 174/479 with position included.')

def seam(t,r7):
    a,b=t.a,t.b
    assert a!=b and t.pi[a]==t.pi[b]==t.q
    assert t.v0 in t.g[b] and t.v0 not in t.g[a]
    assert t.u0 in t.g[a] and t.u0 not in t.g[b]
    mirror={p:r7['M_raw'](p[:3])+(0,) for p in (a,b)}
    total=[{a:b,b:other} for other in (a,b)]
    assert [f for f in total if set(f.values())=={a,b}]==[mirror]
    assert mirror[mirror[a]]==a and mirror[a]==b
    assert (a,('e','e'))!=(a,())
    # fixed exit target v. A single definedness answer at q has to be constant.
    ports={a,b}
    domains=subsets(ports)
    assert [d for d in domains if (a in d)==(b in d)]==[frozenset(),frozenset(ports)]
    raw={p for p in ports if t.v0 in t.g[p]}
    assert raw=={b} and a not in raw
    # Enumerate all relations on external roles. Retain exact arrival a.
    rels=subsets(set(product(ports,repeat=2)))
    ok=[R for R in rels if any((a,j) in R and j in raw for j in ports)]
    assert len(ok)==8 and all((a,b) in R for R in ok)
    assert set.intersection(*map(set,ok))=={(a,b)}
    assert all(((a,b) in R)==(R in ok) for R in rels)
    assert len([R for R in ok if {(mirror[i],mirror[j]) for i,j in R}==R])==2
    print('PASS',t.hosts,'external roles. Of 16 relations, 8 allow a to reach the b-only exit in one intervening action, exactly those containing (a,b). The raw exit does not descend. The mirror is the only bijective extension.')

def controls():
    # Wide subcategories of the three-object chain with singleton fibers.
    # f:U->Q, g:Q->V, c:U->V. Units are always present.
    Z={(0,0),(1,1),(2,2)}
    order=((0,1),(1,2),(0,2))
    table=[]
    for bits in product((0,1),repeat=3):
        allowed=Z|{e for e,yes in zip(order,bits) if yes}
        closed=all((a,d) in allowed for a,b in allowed for c,d in allowed if b==c)
        assert closed==(bits!=(1,1,0))
        if closed:table.append(bits)
    assert len(table)==7 and sum(g for f,g,c in table)==3
    print('PASS Support after the initially full step. Columns f g c and admission of the next g.')
    for f,g,c in table:print(f,g,c,'yes' if g else 'no')
    assert (1,0,1) in table and (0,1,0) in table
    generated=[(f,g,c) for f,g,c in table if c==f*g]
    assert {(f,g) for f,g,c in generated}==set(product((0,1),repeat=2))
    schedules=[(S,T) for S,T in product(table,repeat=2) if S[0]]
    shrinking=[(S,T) for S,T in schedules if all(j<=i for i,j in zip(S,T))]
    assert [(len(rows),sum(T[1] for S,T in rows)) for rows in (schedules,shrinking)]==[(21,9),(13,3)]
    print('PASS Generated-only supports give all four f/g outcomes. Of 21 schedules starting with f available, 9 permit g afterward. With nested support, 3 of 13.')

