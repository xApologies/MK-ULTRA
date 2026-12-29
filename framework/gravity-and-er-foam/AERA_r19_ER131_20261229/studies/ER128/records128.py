"""Static reconstruction only. A bit records a chart label, never a value of X_occ."""
from itertools import product
from contact127 import subsets, distances

def check(t,archive):
    pi,G,F,Q,S=t.pi,t.G,t.F,t.Q,t.S
    q,u,v,x,y=t.q,t.u,t.v,t.x,t.y
    # Two diagonal choices per host. Sum here is binary XOR.
    def fill(tag,seeds):
        h,r,c,z=tag
        return seeds[h]^r^c^z
    compatible=[]
    for signs in product((0,1),repeat=len(t.hosts)):
        seed=dict(zip(t.hosts,signs))
        if all(len({fill(a,seed) for a in p})==1 for p in S):
            compatible.append({pi[a] for a in pi if fill(a,seed)})
    assert len(compatible)==2 and F in compatible and Q-F in compatible
    fixed=[D for D in compatible if q not in D]
    assert fixed==[F]
    assert [D for D in compatible if not D&S]==[F]
    assert {p for p,d in distances(G,q).items() if d%2}==F
    print(f'PASS {t.hosts}. Of {2**len(t.hosts)} layer choices, 2 agree at the joins. Fixing q as N selects exactly the inherited E/N pattern.')
    def tagged(a):
        h,i,j,z=a
        col=tuple('E' if pi[h,i,j,k] in F else 'N' for k in (0,1))
        return (a,col,pi[h,i,j,1-z])
    eta=archive['construction']['fusion_relation']
    # At other seams only the retained pair of source references is asserted.
    def report(p):
        return ('E' if p in F else 'N',frozenset(tagged(a) for a in p),eta if p==q else None)
    T={p:report(p) for p in Q}
    def mates(p):return {m for a,col,m in T[p][1]}
    assert T[q][0]=='N' and T[q][2]==eta and mates(q)=={u,v}
    assert {m for a,col,m in T[q][1] if a[0]=='B'}=={v}
    assert mates(x)=={pi['B',0,1,0]} and mates(y)=={pi['B',1,0,0]}
    assert all(mates(i)<=F and T[i][0]=='N' for i in (q,x,y))
    assert {i for i in G[v] if len(T[i][1])==2}=={q}
    assert all(mates(p) for p in G[v])
    # A global archive indexed by anchor can be restricted to any two regions.
    # Enumerate every pair of subsets of the four-address closed v star.
    def grab(U):return {(p,T[p]) for p in U}
    star=G[v]|{v}
    count=0
    for U in subsets(star):
        for V in subsets(star):
            assert grab(U)|grab(V)==grab(U|V)
            assert grab(U)&grab(V)==grab(U&V)
            count+=1
    assert count==256
    fragments={h:{r for r in T[q][1] if r[0][0]==h} for h in 'AB'}
    assert fragments['A']!=fragments['B'] and fragments['A']|fragments['B']==T[q][1]
    print(f'PASS {t.hosts}. Tagged columns recover 2, 1, 1 mates over q, x, y. All {count} pairs of local archive restrictions agree and recombine.')

