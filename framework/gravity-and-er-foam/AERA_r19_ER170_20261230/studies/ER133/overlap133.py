"""ER133. Exact finite comparisons. No generator or rate is chosen."""
from collections import Counter, defaultdict
from itertools import permutations, combinations, product
from math import factorial, prod

P=frozenset(range(1,5))

def words(s):
    for k in range(len(s)+1):
        yield from permutations(sorted(s),k)

def subsets(s):
    xs=list(s)
    return [frozenset(z) for k in range(len(xs)+1) for z in combinations(xs,k)]

def stars(t,r7):
    def M(p):
        return r7['M_raw'](p[:3])+(p[3],)
    A,B=({p for p in t.g if p[0]==h} for h in 'AB')
    def image(D):
        return {t.pi[x] for x in D}
    assert image(A)&image(B)=={t.q}
    assert t.v in image(B)-image(A) and t.u in image(A)-image(B)
    assert {M(p) for p in A}==B and all(M(M(p))==p!=M(p) for p in A|B)
    assert {p for p in A if t.pi[p]==t.pi[M(p)]}=={t.a}
    assert M(t.a)==t.b and M(t.u0)==t.v0
    X,Y=[image(t.g[a]) for a in (t.a,t.b)]
    assert X|Y==t.G[t.q] and not X&Y and len(X)==len(Y)==3
    assert X=={t.u,t.pi['A',0,0,0],t.pi['A',1,1,0]}
    assert Y=={t.v,t.pi['B',0,1,0],t.pi['B',1,0,0]}
    mirror={t.pi[p]:t.pi[M(p)] for p in t.g[t.a]|t.g[t.b]}
    assert set(mirror)==X|Y and {mirror[x] for x in X}==Y
    assert all(mirror[mirror[x]]==x!=mirror[x] for x in X|Y)
    assert Counter(sum(x==y for x,y in zip(X,f)) for f in permutations(Y))=={0:6}
    def compare(S,T):
        c=Counter()
        for a,b in product(subsets(S),subsets(T)):
            m={mirror[x] for x in a}==b
            c['total']+=1
            c['mirror']+=m
            c['fixed']+=a==b
            c['both']+=m and a==b
            c['same_and_v']+=a==b and t.v in a
            c['both_and_v']+=m and a==b and t.v in a
            c['v_count',int(t.v in a)+int(t.v in b)]+=1
        return c
    c=compare(X,Y)
    assert [c[k] for k in ('total','mirror','fixed','both')]==[64,8,1,1]
    assert [c['v_count',n] for n in range(3)]==[32,32,0]
    d=compare(X|Y,X|Y)
    assert [d[k] for k in ('total','mirror','fixed','both','same_and_v','both_and_v')]==[4096,64,64,8,32,4]
    print('PASS',t.hosts,'one shared image q. Of 8 raw A sites only a keeps its image under the mirror. All 6 arm bijections move every receiver.')
    print('PASS',t.hosts,'64 arm support pairs. 8 mirror matches, 1 equal pair (empty). On hypothetical common stars 4096 pairs, 64 equal, 8 equal and mirror matched.')

def register(t,r10):
    assert t.hosts=='ABCD'
    names={'q11':'A','q12':'B','q22':'C','q21':'D'}
    def port(s,k):
        return sorted(p for p in t.g if p[0]==names[s] and p[-1]==0 and t.pi[p] not in t.F)[k]
    edges={int(e[1:]):(port(s,k),port(d,j)) for e,s,k,d,j in r10['ep']}
    pairs={i:frozenset(z) for i,z in edges.items()}
    assert set(pairs.values())==t.S and edges[1]==(t.a,t.b)
    def project(s,p):
        return next((pairs[i] for i in s if p in pairs[i]),frozenset([p]))
    def swap(p):
        h,i,j,k=p
        return dict(A='B',B='A',C='D',D='C')[h],i,1-j,k
    sigma={i:next(j for j in P if {swap(p) for p in a}==pairs[j]) for i,a in pairs.items()}
    assert sigma=={1:1,2:2,3:4,4:3}
    assert all(tuple(map(swap,edges[i]))==edges[i][::-1] for i in (1,2))
    def active(w):
        return tuple(sigma[i] for i in w)
    c=Counter()
    rows=defaultdict(list)
    anchors={'A':t.a,'B':t.b}
    # A display decodes to the same q, ordered P1 witness and exact word.
    def decode(state):
        p,h=state
        assert 1 in h and project(set(h),p)==t.q
        return t.q,edges[1],h
    def redisplay(state,d):
        return anchors[d],decode(state)[-1]
    def lift(state,r):
        p,h=state
        assert len(set(h+r))==len(h+r) and set(h+r)<=P
        return state,r,(p,h+r)
    def translate(arrow,d):
        x,r,y=arrow
        return redisplay(x,d),r,redisplay(y,d)
    def compose(ab,bc):
        x,r,b=ab
        b2,s,z=bc
        assert b==b2
        return x,r+s,z
    for h in words(P):
        if 1 not in h:continue
        s=frozenset(h)
        A,B=({project(s,p) for p in t.g if p[0]==i} for i in 'AB')
        assert A&B=={t.q} and t.v in B-A and t.u in A-B
        assert all(len(project(s,p))==1 for p in t.g[t.a]|t.g[t.b])
        k=len(h)
        c['start',k]+=1
        c['active_starts']+=active(h)==h
        x,y=(t.a,h),(t.b,h)
        for r in words(P-s):
            ar,br=lift(x,r),lift(y,r)
            assert translate(ar,'B')==br and translate(br,'A')==ar
            assert decode(ar[0])==decode(br[0]) and decode(ar[2])==decode(br[2])
            assert decode(br[2])[0]==t.q!=t.v
            c['arrow',k]+=1
            c['active_arrows']+=(active(h),active(r))==(h,r)
            c['active_full']+=len(h+r)==4 and active(h+r)==h+r
            c['unit']+=not r
            if len(r)==1:rows[s,r[0]].append(h)
            for j in range(len(r)+1):
                first=lift(x,r[:j])
                last=lift(first[2],r[j:])
                assert compose(first,last)==ar
                assert compose(translate(first,'B'),translate(last,'B'))==br
                c['splits']+=1
    assert [c['start',k] for k in range(1,5)]==[1,6,18,24]
    assert [c['arrow',k] for k in range(1,5)]==[16,30,36,24]
    assert (c['unit'],c['active_starts'],c['active_arrows'],c['active_full'])==(49,3,4,0)
    assert Counter(map(len,rows.values()))=={1:3,2:6,6:3}
    assert sum(map(len,rows.values()))==33 and len(rows)==12
    assert {(1,2),(2,1)}==set(rows[frozenset([1,2]),3])
    assert prod(sum(len(set(bits))==1 for bits in product((0,1),repeat=len(z))) for z in rows.values())==2**12
    print('PASS 49 starts. 106 pairs of lifts at q, 49 units, 57 nonempty, 33 elementary, 0 to v.',c['splits'],'splits with composition and inverse checks.')
    print('PASS 12 subset/step groups of 33 elementary rows. Exactly 2^12 of 2^33 binary masks factor through those groups.')
    print('PASS Active square reflection fixes 3 starts and 4 pairs of words, no complete order. P1 and P2 reverse parent slots.')

def matching():
    # Check equality of decoded records, allowing parallel arrows.
    # Keys are abstract. The values do not implement physical admission.
    n=0
    for size in range(5):
        for a,b in product(product('ab',repeat=size),repeat=2):
            count=sum(all(a[i]==b[j] for i,j in enumerate(p)) for p in permutations(range(size)))
            expected=prod(factorial(m) for m in Counter(a).values()) if Counter(a)==Counter(b) else 0
            assert count==expected
            n+=1
    assert n==341
    # Four separately matching projections can fail jointly.
    a={('v','alpha','m','W'),('v','beta','n','W')}
    b={('v','alpha','n','W'),('v','beta','m','W')}
    assert all({x[i] for x in a}=={y[i] for y in b} for i in range(4)) and not a&b
    print('PASS Matching count for',n,'pairs of equal-length two-key lists up to length four. Separate projections can all agree with no joint match.')
    # Conditional groupoid illustration. Two representatives on each side.
    # Test the action of Aut(B) on every partial exit table into two records.
    G=list(permutations(range(2)))
    consistent=0
    for f in product((None,'alpha','beta'),repeat=2):
        results={tuple(f[t[x]] for x in range(2)) for t in G}
        invariant=all(f[k[x]]==f[x] for k in G for x in range(2))
        assert (len(results)==1)==invariant==(f[0]==f[1])
        consistent+=invariant
    assert consistent==3
    print('PASS 3 of 9 conditional partial exit tables are connector-independent, including the nowhere-defined table.')


    # Finite illustration of page 11 in a product of a base chain U -> V -> W
    # and the one-object category of self-maps of a two-element set.
    # Over each base arrow, the four possible maps give all arrows.
    maps=list(product(range(2),repeat=2))
    identity=(0,1)
    def compose(g,f):
        return tuple(g[i] for i in f)
    def factors(h,mu):
        return {k for k in maps if compose(k,mu)==h}
    def universal(mu):
        # Both post-dependencies, id_V and V -> W, have the same test.
        return all(len(factors(h,mu))==1 for h in maps)
    assert {mu for mu in maps if universal(mu)}==set(G)
    tests=0
    for t in G:
        inv=next(k for k in G if compose(k,t)==compose(t,k)==identity)
        assert {compose(mu,t) for mu in maps}==set(maps)
        for mu in maps:
            nu=compose(mu,t)
            assert compose(nu,inv)==mu and universal(nu)==universal(mu)
            for h in maps:
                assert factors(h,nu)==factors(compose(h,inv),mu)
                tests+=1
    assert tests==32
    print('PASS All 32 conditional factor-set comparisons preserve the unique-factorization test after a reversible change of source.')
