"""Exact-word observability under explicit ER154 log assumptions.
Every event ID is distinct and changes a single site. No order is chosen.
"""
from itertools import permutations,product,combinations
from collections import Counter
arms=('s','t','b0','b1')
sites=arms+('u',)
spokes=tuple(('u',a) for a in arms)
mixed=(('b1','s'),('b0','t'))
hosts=(('s','t'),('b0','b1'))
opposite=(('s','b0'),('t','b1'))
scopes=(spokes,spokes+mixed,spokes+mixed+hosts,spokes+mixed+hosts+opposite)
def logs(w,D,E):
    return tuple(tuple(i for i in w if D[i] in e) for e in E)
def trace(w,D,labels):
    return tuple(labels[D[i]] for i in w if labels[D[i]] is not None)
def seen(E,x,y):
    return any(x in e and y in e for e in E)
def separates(E,f):
    return all(seen(E,a,b) or (f[a] is not None and f[b] is not None and f[a]!=f[b])
               for a,b in combinations(arms,2))
# Ignore u code: it is universal to all four spokes, hence placeable.
# None means no route symbol for that arm. Nonempty symbols are formal.
alphabet=(None,0,1,2,3)
for k,E in enumerate(scopes):
    words=list(permutations(range(5)))
    signatures={w:logs(w,sites,E) for w in words}
    assert len(set(signatures.values()))==(16,36,78,120)[k]
    tally=Counter()
    for a in product(alphabet,repeat=4):
        f=dict(zip(sites,a+(None,)))
        n=len({(sig,trace(w,sites,f)) for w,sig in signatures.items()})
        assert (n==120)==separates(E,f)
        if n==120:tally[len(set(a)-{None})]+=1
    assert min(tally)==(4,2,2,0)[k]
    print('PASS',len(E),'logs, all 625 arm encodings. Sufficient counts by number of distinct nonempty symbols:',sorted(tally.items()))
# Repeated site visits, exact mixed lists, spokes and binary parent projection.
def restore(obs,branch,D):
    # u events are common and the gap index is visible in each spoke.
    gaps={}
    ordered_u=tuple(e for e in obs[0] if D[e]=='u')
    for l in obs[:4]:
        assert tuple(i for i in l if D[i]=='u')==ordered_u
        g=0
        for i in l:
            if D[i]=='u':g+=1
            else:gaps[i]=g
    out=[]
    streams=list(map(iter,obs[4:]))
    tag=iter(branch)
    for g in range(len(ordered_u)+1):
        for _ in range(sum(i==g for i in gaps.values())):
            e=next(streams[next(tag)])
            assert gaps[e]==g
            out.append(e)
        if g<len(ordered_u):out.append(ordered_u[g])
    assert all(next(it,None) is None for it in streams+[tag])
    return tuple(out)
for D in (sites,sites+('s','u')):
    branch={p:i for i,e in enumerate(mixed) for p in e}
    branch['u']=None
    tally=Counter()
    for w in permutations(range(len(D))):
        obs=logs(w,D,scopes[1])
        assert restore(obs,trace(w,D,branch),D)==w
        tally[obs]+=1
    print('PASS Exact mixed-stream inverse on',sum(tally.values()),'orders and',len(tally),'endpoint observations.')
# Variable-length encodings of the two branches. Test a finite family.
codes=[w for k in range(4) for w in product('ab',repeat=k)]
inputs=[w for k in range(6) for w in product((0,1),repeat=k)]
tot=Counter()
for x,y in product(codes,repeat=2):
    outputs={(w.count(0),w.count(1),sum(((x,y)[i] for i in w),())) for w in inputs}
    assert (len(outputs)==len(inputs))==(x+y!=y+x)
    tot[x+y!=y+x]+=1
print('PASS 225 ordered pairs of branch codewords. Noncommuting:',tot[True], 'commuting:',tot[False],'. Checked all branch words through length five with known counts.')

