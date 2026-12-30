"""Counterpart of a q-star relay if exact opposite pairs are protected on both upper faces. Chart only."""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
import runpy, sys, json
from collections import deque
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
with redirect_stdout(StringIO()):
    r7,r10=[runpy.run_path(str(base/'records'/f'R{j}_verifier.py.txt')) for j in ['07','10']]
    data=json.loads((base/'records/contact.json').read_text(encoding='utf8'))
    build=runpy.run_path(str(base/'contact127.py'))['build']
    T=list(build(data,r7,r10))[-1]
q=T.q
u,v=T.u,T.v
w,z=T.pi['A',1,0,1],T.pi['B',1,1,1]
assert q==T.pi['A',0,1,0]==T.pi['B',0,0,0]
F=T.G[q]|{q}
assert {u,v}<=F and F.isdisjoint({w,z})
assert {u,v,w,z}<=T.F
def counts(src,dst,skip=()):
    todo=deque([src])
    D={src:0}
    C={src:1}
    while todo:
        i=todo.popleft()
        for j in T.G[i]:
            if j in skip:continue
            if j not in D:
                D[j]=D[i]+1
                C[j]=0
                todo.append(j)
            if D[j]==D[i]+1:C[j]+=C[i]
    return D[dst],C[dst]
pairs=[(u,v),(u,z),(w,v),(w,z)]
print("   distances and multiplicities, u and mate to v and mate:", [counts(a,b) for a,b in pairs])
print("   excluding q:",[counts(a,b,{q}) for a,b in pairs])
print("   each endpoint to q:",[counts(a,q) for a in [u,w,v,z]])
assert [counts(a,b) for a,b in pairs]==[(2,1),(4,6),(4,6),(6,40)]
assert [counts(a,b,{q}) for a,b in pairs]==[(10,64),(8,16),(8,16),(6,4)]
assert counts(w,q,{u})==counts(q,z,{v})==(3,4)
assert counts(w,q,{u}|(T.S-{q}))==counts(q,z,{v}|(T.S-{q}))==(3,2)
def paths(src,dst,hops,avoid):
    if not hops:
        if src==dst:yield [src]
        return
    for j in T.G[src]-avoid:
        for p in paths(j,dst,hops-1,avoid|{src}):
            yield [src]+p
route_count=0
for left in paths(w,q,3,{u}):
    for right in paths(q,z,3,{v}):
        assert set(left)&set(right)=={q}
        actions=[(u,q),*zip(left,left[1:]),(q,v),*zip(right,right[1:])]
        assert len(actions)==8
        # Symbolic counts of one common increment per edge under two possible pairings.
        def trace(cross):
            at={j:set() for j in T.Q}
            at[u]={'u'}
            at[w]={'w'}
            snapshots=[]
            for i,(a,b) in enumerate(actions):
                label=('u' if i==0 else 'w') if i<4 else ('u' if (i==4)!=cross else 'w')
                at[a].remove(label)
                at[b].add(label)
                snapshots.append({j:len(s) for j,s in at.items()})
            return snapshots,at
        a,s=trace(False)
        b,t=trace(True)
        assert a==b and s[v]=={'u'} and t[v]=={'w'}
        assert a[3][q]==2 and a[-1][q]==0
        assert all(a[-1][j]==int(j in (v,z)) for j in T.Q)
        route_count+=1
assert route_count==16
print('PASS opposite partners outside the star, shortest route counts, 16 pairs of disjoint arms apart from q and indistinguishable scalar prefixes with distinct receiver ancestry.')
