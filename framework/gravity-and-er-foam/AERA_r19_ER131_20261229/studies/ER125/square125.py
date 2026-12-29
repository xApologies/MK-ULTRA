"""Exhaust the fixed R10 registry. No physical schedules or mutable port assignments."""
from itertools import permutations,combinations,product
from collections import Counter,defaultdict

def check(d):
    edges=d['ep']
    assert edges==[('p1','q11',0,'q12',0), ('p2','q21',0,'q22',0),
                   ('p3','q11',1,'q21',1), ('p4','q12',1,'q22',1)]
    hosts=('q11','q12','q22','q21')
    E=tuple(e[0] for e in edges)
    p1,p2,p3,p4=E
    ends={i:{(a,k),(b,l)} for i,a,k,b,l in edges}
    star={a:frozenset(i for i in E if any(x==a for x,k in ends[i])) for a in hosts}
    assert star['q12']=={p1,p4}
    assert set.union(*ends.values())==set(product(hosts,(0,1)))
    assert all(ends[i].isdisjoint(ends[j]) for i,j in combinations(E,2))
    def at(w,a):return tuple(i for i in w if i in star[a])
    def local(w):return tuple(at(w,a) for a in hosts)
    def Q(w):
        _,classes,labels=d['quotient'](list(d['s2'].values()),edges,[E.index(i) for i in w])
        partition=frozenset(frozenset(cl) for cl in classes)
        assert len(partition)==16-len(w)
        assert all(len({labels[z] for z in cl})==1 for cl in partition)
        assert all((frozenset(ends[e]) in partition)==(e in w) for e in E)
        assert all(labels[z]=='N' for e in w for z in ends[e])
        return partition
    words=tuple(w for k in range(5) for w in permutations(E,k))
    assert len(words)==65
    qs={w:Q(w) for w in words}
    # The signature of the exact structural future includes each legal remaining
    # word and its resulting tagged partition. Every repeated-edge word fails.
    future={w:frozenset((t,qs[w+t]) for t in words if set(t).isdisjoint(w)) for w in words}
    for w,z in combinations(words,2):
        assert (future[w]==future[z])==(qs[w]==qs[z])==(set(w)==set(z))
    assert len(set(future.values()))==16
    assert len({star['q12'].difference(w) for w in words})==4
    after=[w for w in words if p1 in w]
    assert len(after)==49 and len({future[w] for w in after})==8
    assert {star['q12'].difference(w) for w in after}=={frozenset(),frozenset({p4})}
    before=[w for w in after if p4 not in w]
    assert len(before)==11 and len({future[w] for w in before})==4
    assert {at(w,'q12') for w in before}=={(p1,)}
    assert {star['q12'].difference(w) for w in before}=={frozenset({p4})}
    assert {w[-1] for w in before}=={p1,p2,p3}
    print('PASS 65 ordered prefixes give 16 structural futures. The 49 containing P1 give 8. All 11 containing P1 without P4 have the same B word and pending B seam, across 4 structural futures.')
    full=[w for w in words if len(w)==4]
    assert len(full)==24 and len({qs[w] for w in full})==1
    assert Counter(w[-1] for w in full)=={e:6 for e in E}
    assert Counter(at(w,'q12') for w in full)=={(p1,p4):12,(p4,p1):12}
    assert sum(w.index(p1)<w.index(p4) for w in full)==12
    assert sum(w.index(p4)==w.index(p1)+1 for w in full)==6
    assert len({(w, w.index(p1)) for w in full})==24
    assert all(sum(set(ends[x])==group for group in qs[w])==1 for w in full for x in E)
    print('PASS 24 full words give one tagged partition. P1 precedes P4 in 12, follows P4 in 12 and immediately precedes it in 6. B ports remain fixed.')
    fibers=defaultdict(set)
    for w in full:fibers[local(w)].add(w)
    assert len(fibers)==14 and Counter(map(len,fibers.values()))=={1:8,2:4,4:2}
    # Independent second check of the local-observation partition by adjacent swaps.
    disjoint={frozenset((i,j)) for i,j in combinations(E,2) if not any({i,j}<=star[a] for a in hosts)}
    assert disjoint=={frozenset((p1,p2)),frozenset((p3,p4))}
    def orbit(w):
        todo=[w];seen=set()
        while todo:
            a=todo.pop()
            if a in seen:continue
            seen.add(a)
            for i in range(3):
                if frozenset(a[i:i+2]) in disjoint:
                    todo.append(a[:i]+a[i:i+2][::-1]+a[i+2:])
        return seen
    assert all(orbit(w)==fibers[local(w)] for w in full)
    # This is an observer comparison only. Exact histories remain separate.
    x=(p3,p4,p2,p1);y=(p3,p4,p1,p2)
    assert local(x)==local(y) and x[-1]!=y[-1]
    assert at(x,'q12')==at(y,'q12')==(p4,p1)
    a=(p3,p1,p2,p4);b=(p3,p2,p1,p4)
    assert local(a)==local(b) and a[-2]!=b[-2]
    print('PASS All four host subsequences form 14 classes, sizes 1/2/4 in 8/4/2 cases. Swaps of disjoint-host neighbors give the same classes. Immediate global precedence can differ within a class.')
    def decides(read,query):
        return all(read(w)!=read(z) or query(w)==query(z) for w,z in combinations(full,2))
    for read,test in [(lambda w:qs[w],(False,False)),(lambda w:at(w,'q12'),(True,False)),
                      (local,(True,False)),(lambda w:w,(True,True))]:
        assert (decides(read,lambda w:w.index(p1)<w.index(p4)),
                decides(read,lambda w:w.index(p4)==w.index(p1)+1))==test
    # Compare the receipt at the instant P1 was processed to the current B state.
    # Even a full immutable prefix ending with P1 cannot tell which later events ran.
    cut=lambda w:w[:w.index(p1)+1]
    assert cut((p1,))==cut((p1,p4)) and at((p1,),'q12')!=at((p1,p4),'q12')
    print('PASS Local versus exact order predicates checked on every full-word pair. Even a frozen complete prefix ending at P1 cannot report activity after that prefix by itself.')

