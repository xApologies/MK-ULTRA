"""ER101. Recheck permission after each step on all ordered pairs of
ER100 reversible rank-three masks. Conditional model only. Each successful
one-bit move advances one slot with no waits. One fixed pair repeats.
No numerical transition coefficients occur. Python 3.10+.
"""
from itertools import product, pairwise
from collections import Counter
from fractions import Fraction

def check(ok, msg):
    if not ok: raise AssertionError(msg)
    print('PASS',msg)

cols=(0,2,3,1)  # 00,10,11,01 as integers
C=set(cols)
V=set(range(8))  # bits x,y,z, with z least significant
E=tuple(frozenset((a,b)) for a,b in pairwise(cols+cols[:1]))
patterns=list(product(range(-1,4),repeat=2)) # missing side in lower and upper squares, -1 means none
def mask(f,i,j):
    if (i^j).bit_count()!=1: return False
    if i^j==1: return True
    missing=f[i%2]
    return missing<0 or E[missing]!=frozenset([i//2,j//2])

def reachable(start,D):
    reached={start}
    while True:
        more={b for a,b in D if a in reached}-reached
        if not more:return reached
        reached.update(more)

def strong(S,D):
    return all(S<=reachable(i,D) for i in S)

def add(a,b):return tuple(x+y for x,y in zip(a,b))

def cycles(D):
    """Project each simple directed cycle in the start component."""
    zero=(0,0,0,0)
    def walk(p,t):
        a=p[-1]
        for u,v in D:
            if u!=a:continue
            s=add(t,tuple((v%2-u%2)*int(a//2==j) for j in cols))
            if v==p[0]:yield s
            elif v>p[0] and v not in p:yield from walk(p+[v],s)
    return {r for a in V for r in walk([a],zero)}

def rank(rows):
    basis={}
    for row in sorted(rows):
        r=list(map(Fraction,row))
        for i in range(4):
            if not r[i]:continue
            if i not in basis:
                basis[i]=[v/r[i] for v in r]
                break
            r=[v-r[i]*c for v,c in zip(r,basis[i])]
    return len(basis)

def layer(a,b,z):
    return {(i//2,j//2) for i,j in graph(a,b) if i%2==j%2==z}

def graph(a,b):
    return {(i,j) for i in V for j in V if mask((a,b)[i.bit_count()%2],i,j)}

def barriers(D):
    return {frozenset(S) for S in E if not any(u in S and v not in S for u,v in D)}

bad=[]
for i,j in product(range(-1,4),repeat=2):
    d=layer((i,-1),(j,-1),0)
    blocked=(i>=0 and j>=0 and (i-j)%4==2)
    if strong(C,d)==blocked or len(barriers(d))!=int(blocked):
        raise AssertionError((i,j,d))
    if blocked:bad.extend(barriers(d))
check(len(bad)==4 and set(bad)==set(E),'each layer has 21 strong patterns and four different one-way cuts')
stats=Counter()
routes=Counter()
static=Counter()
ex=[]
for a,b in product(patterns,repeat=2):
    D=graph(a,b)
    first=mask(a,0,4) and mask(b,4,5)
    second=mask(a,0,1) and mask(b,1,5)
    if ((0,4) in D and (4,5) in D)!=first or ((0,1) in D and (1,5) in D)!=second:
        raise AssertionError('bad fork')
    routes[(first,second)]+=1
    if a==b:static[(first,second)]+=1
    reaches=reachable(0,D)
    S=reaches&reachable(0,{(j,i) for i,j in D})
    arcs={(i,j) for i,j in D if i in S and j in S}
    L=[layer(a,b,z) for z in range(2)]
    # Every projected simple cycle in the start component is a difference
    # of two based returns: splice it into a path out and back, or pad
    # the comparison by vertical backtracks with the same even length.
    ts=cycles(arcs)
    dim=rank(ts)
    if any(sum(t)!=0 for t in ts):raise AssertionError('net layer change')
    strong_both=all(strong(C,d) for d in L)
    cut=barriers(L[0]) & barriers(L[1])
    if (dim,len(S))!=((1,4) if cut else (3,8)):raise AssertionError((a,b,dim,S))
    # To realize a positive and a negative record for every column pair
    # each horizontal layer must be strongly connected. In the strong case,
    # from base 000 one can reach any pair in the bottom layer, cross up,
    # traverse the top, return down and get back to 000.
    for z in (0,1):
        for T in barriers(L[z]):
            # Lower sink: net upward load there is nonnegative.
            if not all((-1)**z * sum(t[i] for i,c in enumerate(cols) if c in T)>=0 for t in ts):
                raise AssertionError('inconsistent one-way cut')
    stats[(dim,strong_both)]+=1
    if a==(0,2) and b==(2,0):ex.append((a,b,reaches,S,first,second))
check(static=={(True,True):16,(True,False):4,(False,True):4,(False,False):1},
      '25 static masks: 16 both routes, four per single route, one neither')
check(routes=={(True,True):400,(True,False):100,(False,True):100,(False,False):25},
      '625 ordered mask pairs: 400 both, 100 per single route, 25 neither')
check(stats=={(3,True):441,(3,False):180,(1,False):4},'equal-length rank and two-sided accessibility for every schedule')
check(ex[0][2]==ex[0][3]=={0,1,2,3} and ex[0][-2:]==(False,False),
      'opposite side omissions at matching parity confine 000 to x=0 and prevent 101 forever')
print('Classes (difference rank, both layers strongly connected):', sorted(stats.items()))

