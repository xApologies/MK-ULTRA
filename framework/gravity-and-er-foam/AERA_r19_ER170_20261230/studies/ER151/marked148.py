"""R16-R31 conditional diagnostics on a four-address White square.

No G_n spacing is assigned to a physical transfer. The sign criterion used
to replay the archived counts compares the sums of the two diagonal pairs.
For the second move compare to the original sign throughout. This convention
recovers the published histograms without proving a unique off-diagonal rule.
"""
from itertools import product, permutations
from collections import Counter

# order 00,01,10,11. An opposite corner is i ^ 3.
EDGES = frozenset((i, i ^ bit) for i in range(4) for bit in (1,2))
AUT = [p for p in permutations(range(4))
       if all((p[i],p[j]) in EDGES for (i,j) in EDGES)]

def sign(x):
    value = x[0]+x[3]-x[1]-x[2]
    return (value>0)-(value<0)

def defect(x):
    return abs(x[0]-x[3])+abs(x[1]-x[2])

def transfers(x,n):
    for i,j in EDGES:
        for r in range(1,min(x[i],n-x[j])+1):
            y=list(x)
            y[i]-=r
            y[j]+=r
            yield (i,j,r),tuple(y)

def winners(x,n,reference):
    scored={}
    for move,y in transfers(x,n):
        scored[move] = (defect(y),sign(y)!=reference,move[2])
    best=min(scored.values())
    return {m for m in scored if scored[m]==best}

def count_orbits(moves,group):
    assert all((p[i],p[j],r) in moves for p in group for i,j,r in moves)
    return len({min((p[i],p[j],r) for p in group) for i,j,r in moves})

def check(n=7):
    before=Counter()
    after=Counter()
    for a,b in product(range(n+1),repeat=2):
        if a==b: continue
        x=(a,b,b,a)
        G=[p for p in AUT if all(x[p[i]]==x[i] for i in range(4))]
        assert len(G)==4
        moves=dict(transfers(x,n))
        assert all(defect(y)==2*r for (i,j,r),y in moves.items())
        best=winners(x,n,sign(x))
        r=count_orbits(best,G)
        assert r==1+int(0<min(a,b) and max(a,b)<n and abs(a-b)>1)
        assert len(best)==4*r and all(m[2]==1 for m in best)
        for q in range(4):
            H=[p for p in G if p[q]==q]
            active={m for m in best if q in m[:2]}
            assert len(H)==2 and count_orbits(best,H)==2*r
            assert count_orbits(active,H)==r
            for k in (q^1,q^2):
                adj=[p for p in H if p[k]==k]
                assert len(adj)==1 and count_orbits(best,adj)==4*r
        before[len(best),r,2*r]+=1
        for i,j,d in best:
            y=moves[i,j,d]
            rev=(j,i,d)
            par=(i^3,j^3,d)
            repair={m for m,z in transfers(y,n) if defect(z)==0}
            assert repair=={rev,par}
            assert {m for m in repair if m[0]==j}=={rev}
            next_best=winners(y,n,sign(x))
            assert next_best==({rev,par} if x[i]<x[j] or x[i]-x[j]>2*d else {rev})
            Ghist=[p for p in G if p[i]==i and p[j]==j]
            assert count_orbits(next_best,Ghist)==len(next_best)
            after[r,len(next_best)]+=1
    assert sum(before.values())==n*(n+1)
    assert before[8,2,4]==max(0,n-2)*max(0,n-3)
    if n==7:
        assert before=={(4,1,2):36,(8,2,4):20}
        assert after=={(1,1):32,(1,2):112,(2,1):32,(2,2):128}
        print('PASS G7 seeds by (best moves, unmarked classes, classes fixing one corner):',sorted(before.items()))
        print('PASS G7 first moves by (unmarked classes, optimal exact repair count):',sorted(after.items()))
        print('PASS R31 replay on initially single-class seeds: 8 reverse only, 28 reverse or parallel.')
        print('PASS No exact one-edge repair continues onward through the recipient.')
if __name__=='__main__':
    for size in range(1,13):
        check(size)
    print('PASS Four-address diagnostic G_n for n from 1 through 12.')
