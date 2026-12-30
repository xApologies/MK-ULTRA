"""ER134. Comparisons on the inherited square and finite tests of the lemmas."""
from itertools import permutations, product
from collections import Counter
from math import comb, factorial

def interface(t,record):
    A={p for p in t.g if p[0]=='A'}
    B={p for p in t.g if p[0]=='B'}
    a,b=t.a,t.b
    assert {t.pi[p] for p in A}&{t.pi[p] for p in B}=={t.q}
    assert t.pi[a]==t.pi[b]==t.q and a!=b and t.u!=t.v
    # Decode the same reference from two displays. Ordered parents do not move.
    eta=record['construction']['fusion_relation']
    common=(t.q,'N',(a,b),eta)
    displays={a:common,b:common}
    assert displays[a]==displays[b]
    assert common!=(t.q,'N',(b,a),eta)
    assert t.pi[a[:3]+(1,)]==t.u and t.pi[b[:3]+(1,)]==t.v
    # Partial external data at the pair. Undefined here is mathematical
    # undefinedness, never a value stored inside the null.
    outcomes=(None,'first','second')
    ok=actual=0
    for x,y in product(outcomes,repeat=2):
        candidates=[v for v in outcomes if v==x and v==y]
        assert len(candidates)==int(x==y)
        ok+=bool(candidates)
        actual+=bool(candidates and candidates[0] is not None)
    assert (ok,actual)==(3,2)
    # Exhaust the binary decorations on the two lower layers.
    lower=sorted(p for p in A|B if p[-1]==0)
    unique=0
    for values in product((0,1),repeat=len(lower)):
        d=dict(zip(lower,values))
        joined={t.pi[p]:d[p] for p in lower}
        factors=all(joined[t.pi[p]]==d[p] for p in lower)
        assert factors==(d[a]==d[b])
        unique+=factors
    assert unique==128
    print('PASS',t.hosts,'the common record descends. Source role and partner fail. 128 of 256 binary decorations descend. Two absent answers give no state.')

def compare(t,r10):
    names={'q11':'A','q12':'B','q21':'D','q22':'C'}
    def port(s,k):
        return sorted(p for p in t.g if p[0]==names[s] and p[-1]==0 and t.pi[p] not in t.F)[k]
    edges={int(n[1:]):(port(h,i),port(g,j)) for n,h,i,g,j in r10['ep']}
    seams={j:frozenset(z) for j,z in edges.items()}
    assert edges[1]==(t.a,t.b) and set(seams.values())==t.S
    P=frozenset(seams)
    inc={h:{j for j in P if h in {p[0] for p in seams[j]}} for h in 'AB'}
    assert inc=={'A':{1,3},'B':{1,4}}
    def words(s):
        for k in range(len(s)+1):
            yield from permutations(sorted(s),k)
    W=[w for w in words(P) if 1 in w]
    fresh=[w for w in W if w[-1]==1]
    def installed(w):
        return frozenset(seams[i] for i in w)
    def orders(w):
        return tuple(tuple(i for i in w if i in inc[h]) for h in 'AB')
    def timed(w):
        return tuple((k,i) for k,i in enumerate(w,1) if i in inc['A']|inc['B'])
    def reconstruct(w):
        full=dict(timed(w))
        return tuple(full.get(k,2) for k in range(1,len(w)+1))
    def profile(L,key):
        c=Counter(map(key,L))
        return len(c),sum(n*n for n in c.values())
    assert len(W)==49 and len(fresh)==16
    assert profile(W,installed)==(8,697)
    assert profile(W,lambda w:(installed(w),orders(w)))==(18,215)
    classes=Counter((installed(w),orders(w)) for w in W)
    assert Counter(classes.values())=={1:7,2:3,3:4,4:2,8:2}
    assert profile(W,timed)==(38,71)
    assert profile(W,lambda w:(len(w),timed(w)))==(49,49)
    assert all(w==reconstruct(w) for w in W)
    assert profile(fresh,installed)==profile(fresh,lambda w:(installed(w),orders(w)))==(8,52)
    assert profile(fresh,timed)==(16,16)
    assert orders((2,3,1))==orders((3,2,1))
    assert timed((1,))==timed((1,2))
    print('PASS Common profile counts (classes, ordered pairs). Installed (8,697), plus local orders (18,215), positions alone (38,71), positions plus length (49,49).')
    ext={w:{w+r for r in words(P-set(w))} for w in W}
    assert sum(map(len,ext.values()))==106
    def prefix(w,z):
        return w==z[:len(w)]
    counts=Counter()
    for a,b in product(W,repeat=2):
        same=installed(a)==installed(b)
        joint=ext[a]&ext[b]
        assert bool(joint)==(prefix(a,b) or prefix(b,a))
        assert same==(set(a)==set(b))
        if same:
            counts[len(a)]+=1
            assert bool(joint)==(a==b)
        if a in fresh and b in fresh:
            assert bool(joint)==(a==b)
            counts['fresh_miss']+=a!=b
        counts['equal']+=a==b
        counts['extend_A']+=a!=b and prefix(a,b)
        counts['extend_B']+=a!=b and prefix(b,a)
        counts['incompatible']+=not joint
    assert [counts[k] for k in range(1,5)]==[comb(3,k-1)*factorial(k)**2 for k in range(1,5)]==[1,12,108,576]
    assert [counts[k] for k in ('equal','extend_A','extend_B','incompatible','fresh_miss')]==[49,57,57,2238,240]
    print('PASS All 2401 pairs. 49 identical, 57 proper prefixes in each direction, 2238 without common extension. All 648 same-set mismatches and 240 unequal fresh pairs remain incompatible.')
    # Groupoid of presentations over the decoder. These pairs are comparisons.
    # The registration fiber itself is discrete.
    D=list(product('AB',W))
    arrows={(x,y) for x,y in product(D,repeat=2) if x[1]==y[1]}
    assert len(D)==98 and len(arrows)==196
    assert sum(x[0]=='A' and y[0]=='B' for x,y in arrows)==49
    for x,y in arrows:
        assert (y,x) in arrows and (x,x) in arrows
        for y0,z in arrows:
            if y==y0: assert (x,z) in arrows
    # Even retaining both tags, a positive append cannot be invertible.
    assert all(a==b for a in W for b in ext[a] if a in ext[b])
    print('PASS 98 formal displays, 196 directed pairs in the decoder groupoid, 49 A-to-B pairs. No positive registration has an append inverse.')

def relations():
    # All thin tables over one comparison step, two starts and one fixed target.
    # Id_U, id_V and f are the only dependencies. No generator is assigned at P1.
    starts=('x','y')
    targets=('z',)
    sw={'x':'y','y':'x','z':'z'}
    results=set()
    examined=closed=0
    for xy,yx,xz,yz in product((False,True),repeat=4):
        R={(p,p) for p in starts+targets}
        R.update(p for p,flag in zip([('x','y'),('y','x'),('x','z'),('y','z')],(xy,yx,xz,yz)) if flag)
        examined+=1
        if any((a,d) not in R for a,b in R for c,d in R if b==c):continue
        closed+=1
        def row(x):
            return {y for a,y in R if a==x}
        def col(x):
            return {y for y,a in R if a==x}
        assert (row('x')==row('y'))==(xy and yx)==(col('x')==col('y'))
        if xy and yx:assert xz==yz
        if any((sw[x],sw[y]) not in R for x,y in R):continue
        assert xy==yx and xz==yz
        results.add((xy,xz))
    assert examined==16 and closed==12 and results==set(product((False,True),repeat=2))
    print('PASS 16 formal relation tables, 12 closed under composition, 4 also display-invariant. Connector and fixed exit vary independently.')
    # Nonthin counterexample. A singleton and a two-element set admit
    # maps both ways with no two-sided inverse.
    A=(0,)
    B=(0,1)
    for t,s in product(product(B,repeat=len(A)),product(A,repeat=len(B))):
        assert tuple(s[t[i]] for i in A)==A
        assert tuple(t[s[i]] for i in B)!=B
    # Hom(x,z) and Hom(y,z) each have two arrows labelled modulo 2 at
    # both targets. Composition adds labels. Test every family of bijections.
    coherent=[]
    for phi in product(list(permutations((0,1))),repeat=2):
        if all(phi[w][mu^g]==(phi[z][mu]^g)
               for z,w,mu,g in product((0,1),repeat=4)):
            t=phi[1][0]
            assert all(phi[z][mu]==(mu^t) for z,mu in product((0,1),repeat=2))
            coherent.append(t)
    assert sorted(coherent)==[0,1]
    print('PASS Mutual reachability need not be invertibility. Exactly 2 of 4 two-target bijection families are coherent, one per source isomorphism.')

def frames():
    # Noncommutative illustration on three sites with the middle one marked.
    # Permutations model only the group laws, not a physical orientation alphabet.
    G=list(permutations(range(3)))
    e=G[0]
    def mul(a,b):
        return tuple(a[i] for i in b)
    def inv(a):
        return tuple(a.index(i) for i in range(3))
    def transform(state,h):
        rho,C=state
        return (tuple(mul(H,r) for H,r in zip(h,rho)),
                tuple(mul(mul(h[j+1],C[j]),inv(h[j])) for j in range(2)))
    def reduced(state):
        rho,C=state
        return tuple(mul(mul(inv(rho[j+1]),C[j]),rho[j]) for j in range(2))
    # Normalize source frames to identities. Vary both reduced edges,
    # the target middle frame and both raw target edges independently.
    n=matches=0
    for a,b in product(G,repeat=2):
        src=((e,e,e),(a,b))
        images={transform(src,(e,g,e)) for g in G}
        assert len(images)==len(G)
        for g,c,d in product(G,repeat=3):
            dst=((e,g,e),(c,d))
            same=reduced(src)==reduced(dst)
            assert same==(dst in images)==(transform(src,(e,g,e))==dst)
            matches+=same
            n+=1
    assert (n,matches)==(7776,216)
    # Check arbitrary input frames too. The unique site transformation is
    # obtained by division. It is supported on the mark iff others agree.
    for rho,r in product(product(G,repeat=3),repeat=2):
        h=tuple(mul(y,inv(x)) for x,y in zip(rho,r))
        assert tuple(mul(k,x) for k,x in zip(h,rho))==r
        assert (h[0]==h[2]==e)==(rho[0]==r[0] and rho[2]==r[2])
    print('PASS Algebraic frame test. 216 of 7776 normalized two-edge pairs match. All 46656 ordered pairs of frame triples verify unique multipliers and mark support.')

