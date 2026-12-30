"""ER148. Exact graph and ledger tests for the diagonal-preserving branch.
All integer flow and balance entries are multipliers of a single formal d>0.
No numerical transfer size, actual support, History or identity is selected.

Run beside contact127.py and records, or pass the directory containing both.
Only the Python 3 standard library is required. Use without -O.
"""
from collections import Counter, deque
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
import json, runpy, sys

if not __debug__:
    raise ValueError("Run with assertions enabled")
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
with redirect_stdout(StringIO()):
    r7,r10=[runpy.run_path(str(base/'records'/f'R{j}_verifier.py.txt')) for j in ('07','10')]
r=json.loads((base/'records/contact.json').read_text(encoding='utf8'))
build=runpy.run_path(str(base/'contact127.py'))['build']

def shortest(G,start,end):
    """Every shortest path, determined by descending BFS distance."""
    dist={end:0}
    todo=deque([end])
    while todo:
        y=todo.popleft()
        for x in G[y]:
            if x not in dist:
                dist[x]=dist[y]+1
                todo.append(x)
    def paths(x):
        if x==end:
            yield (x,)
        else:
            for y in G[x]:
                if dist[y]+1==dist[x]:
                    for rest in paths(y):
                        yield (x,)+rest
    return list(paths(start)) if start in dist else []

def pairs(path):
    return tuple(zip(path,path[1:]))

def support(flow):
    return frozenset(frozenset(e) for e,k in flow.items() if k)

def pathflow(path):
    return Counter(pairs(path))

def audit(t):
    G=t.G
    q,u,v=t.q,t.u,t.v
    am,bm=t.pi['A',1,0,1],t.pi['B',1,1,1]
    U,V={u,am},{v,bm}
    A={t.pi['A',i,i,0] for i in (0,1)}
    B={t.pi['B',i,1-i,0] for i in (0,1)}
    assert G[q]==A|B|{u,v}
    star={q}|G[q]
    direct=(u,q,v)
    other=t.S-{q}
    assert U|V|A|B<=t.F
    assert not (G[am]&star or G[bm]&star or G[am]&G[bm])
    # Opposite corners are constrained only within each layer of each host.
    # Equality of net changes is equivalent to preserving initial equalities.
    diagonal={(t.pi[h,i,j,k], t.pi[h,1-i,1-j,k])
              for h in t.hosts for i,j,k in product((0,1), repeat=3)}
    # Given a support of changed coordinates, remove classes forced to zero.
    free=set(star)
    while True:
        new=free-{a for a,b in diagonal if b not in free}
        if free==new:break
        free=new
    assert free==A|B
    assert all((a,b) in diagonal for P in (A,B) for a in P for b in P if a!=b)
    assert all((a in A)==(b in A) for a,b in diagonal if a in free)
    assert len(A)==len(B)==2
    # Closed counting sum fixes one combination of the two equal pairs.
    def net(flow):
        ledger=Counter()
        for (i,j),k in flow.items():
            assert j in G[i] and k>0
            ledger[i]-=k
            ledger[j]+=k
        return {i:k for i,k in ledger.items() if k!=0}
    def shift(src,dst):
        assert len(src)==len(dst) and src.isdisjoint(dst)
        return {i:(-1 if i in src else 1) for i in src|dst}
    def check(flow,want):
        assert net(flow)==want
        assert all(want.get(a,0)==want.get(b,0) for a,b in diagonal)
        assert sum(want.values())==0 and set(want)<=t.F
    goal=shift(U,V)
    # Exact diagonal retention rules out every individual positive cube edge.
    for i in G:
        for j in G[i]:
            z=net({(i,j):1})
            assert any(z.get(a,0)!=z.get(b,0) for a,b in diagonal)
    print('PASS',t.hosts,'star. Opposite-pair and total constraints leave one lower net direction. No legal single-edge change under strict diagonal equality.')

    # Star plus the mates alone isolates both mates. At least two more sites
    # are necessary, one from each of their disjoint neighbor sets.
    choices=Counter()
    for i,j in product(G[am],G[bm]):
        keep=star|{am,bm,i,j}
        gg={x:G[x]&keep for x in keep}
        P=shortest(gg,am,bm)
        assert len(keep)==11 and len(P)==4 and all(len(p)==7 for p in P)
        assert all(q in p for p in P)
        for p in P:check(pathflow(direct)+pathflow(p),goal)
        choices[bool(keep&other)]+=1
    assert sum(choices.values())==9
    assert choices[False]==(9 if t.hosts=='AB' else 4)
    print('PASS',t.hosts,'9 minimal induced extensions of the star. Extensions avoiding other registered seams:',choices[False])

    # Positive net at two sinks, negative at two sources, all magnitudes d.
    # A connected support contains an am-bm path. Equality in the distance
    # bound forces precisely that shortest path. Each disconnected support
    # must balance each component. The two pairings give the lower bounds
    # below (extra zero-divergence components can only add edges).
    paths={(i,j):shortest(G,i,j) for i in U for j in V}
    def distance(i,j):return len(paths[i,j][0])-1
    assert paths[u,v]==[direct]
    assert len(paths[u,bm])==len(paths[am,v])==6
    assert (distance(u,v),distance(am,bm),distance(u,bm),distance(am,v))==(2,6,4,4)
    assert min(distance(u,v)+distance(am,bm),distance(u,bm)+distance(am,v))==8
    candidates=paths[am,bm]
    assert len(candidates)==(36 if t.hosts=='AB' else 40)
    via=[p for p in candidates if q in p]
    bypass=[p for p in candidates if q not in p]
    assert len(via)==36
    use=Counter((u in p,v in p) for p in via)
    assert use==Counter({(True,True):4,(True,False):8,(False,True):8,(False,False):16})
    upper_only=[p for p in via if not set(p)&other]
    if t.hosts=='ABCD':
        assert len(upper_only)==16
        assert Counter((u in p,v in p) for p in upper_only)==Counter({i:4 for i in product((False,True),repeat=2)})
        P3,P2,P4=t.pi['A',1,0,0],t.pi['D',0,0,0],t.pi['B',1,1,0]
        assert len(bypass)==4
        assert all(tuple(i for i in p if i in other)==(P3,P2,P4) for p in bypass)
    else:
        assert not bypass
    print('PASS',t.hosts,'mate shortest paths via q. Neither u nor v: 16. Only u: 8. Only v: 8. Both: 4. Additional shortest bypasses:',len(bypass))

    # At six edges, all four changed sites must lie on the same mate
    # geodesic. Cut balance along that path determines its flow uniquely.
    six=set()
    for p in candidates:
        if u not in p or v not in p:continue
        assert p[2:5]==direct and not set(p)&other
        f=pathflow(p)+pathflow(direct)
        assert tuple(f[e] for e in pairs(p))==(1,1,2,2,1,1)
        check(f,goal)
        assert len(support(f))==6
        six.add(support(f))
    assert len(six)==4
    for i,j in product((0,1),repeat=2):
        p=(am,t.pi['A',i,i,1],u,q,v,t.pi['B',j,1-j,1],bm)
        assert support(pathflow(p)) in six
    print('PASS',t.hosts,'minimum connected support 6. Exactly 4 supports. Successive multiples of d: 1 1 2 2 1 1.')

    # Insist instead on net d on BOTH marked arcs. Subtracting that path
    # leaves an am-bm flow using neither marked edge. It needs >=6 further
    # edges. At equality it must be a shortest mate path avoiding both arcs.
    prescribed=pathflow(direct)
    eight=set()
    kinds=Counter()
    for p in candidates:
        if support(pathflow(p))&support(prescribed):continue
        f=pathflow(p)+prescribed
        assert tuple(f[e] for e in pairs(direct))==(1,1)
        assert len(support(f))==8 and all(k==1 for k in f.values())
        check(f,goal)
        eight.add(support(f))
        if q in p:
            assert set(p)&set(direct)=={q}
            kinds['shared q only' if not set(p)&other else 'shared q plus other seams']+=1
        else:
            assert set(p).isdisjoint(direct)
            kinds['disjoint bypass']+=1
    assert len(eight)==(16 if t.hosts=='AB' else 20)
    assert kinds==({'shared q only':16} if t.hosts=='AB' else
                   {'shared q only':4,'shared q plus other seams':12,'disjoint bypass':4})
    print('PASS',t.hosts,'minimum support 8 with exactly d on each marked arc.',sorted(kinds.items()))

    # Three atomic packets of four one-d arms. White labels below name
    # ledger endpoints only. Each packet must separately be authorized.
    packets=[
      ((u,t.pi['A',0,0,1],t.pi['A',0,0,0]),
       (am,t.pi['A',1,1,1],t.pi['A',1,1,0])),
      ((t.pi['A',0,0,0],q,t.pi['B',0,1,0]),
       (t.pi['A',1,1,0],q,t.pi['B',1,0,0])),
      ((t.pi['B',0,1,0],t.pi['B',0,1,1],v),
       (t.pi['B',1,0,0],t.pi['B',1,0,1],bm))]
    cumulative=Counter()
    for i,((p,r),src,dst) in enumerate(zip(packets,[U,A,B],[A,B,V]),1):
        f=pathflow(p)+pathflow(r)
        assert len(support(f))==4 and not (set(p)|set(r))&other
        check(f,shift(src,dst))
        cumulative.update(f)
        check(cumulative,shift(U,dst))
        if i==2:
            # Swapping the two targets at q changes the per-origin pairing
            # but leaves all per-edge amounts equal.
            crossed=pathflow((p[0],q,r[-1]))+pathflow((r[0],q,p[-1]))
            assert crossed==f
    assert net(cumulative)==goal
    print('PASS',t.hosts,'three four-edge packets. Cumulative shifts: -U+A, -U+B, -U+V. Null coordinates unchanged at boundaries. Crossed and direct origin assignments have identical middle edge amounts.')

for chart in build(r,r7,r10):audit(chart)
