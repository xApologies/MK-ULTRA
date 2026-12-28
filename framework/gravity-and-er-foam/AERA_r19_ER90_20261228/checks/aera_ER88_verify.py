#!/usr/bin/env python3
"""aera ER88 | Python 3.10+ | standard library, exact arithmetic.

Run without arguments. The checks use illustrative finite supports, exact
bookkeeping identities and the labelled ER85 graph. No physical recovery
rule, graviton identification or fitted speed is supplied. See the note for
the general proofs. Link endpoint numbers refer only to this graph.
"""
from fractions import Fraction as F
from itertools import product

def require(ok, detail):
    if not ok:
        raise ValueError(detail)

def budget_margin(room, need, held, reusable):
    """One fixed additive budget. Inputs must have common units."""
    require(0 <= need <= room and 0 <= held <= room and
            0 <= reusable <= min(need, held), 'invalid budget')
    return (room - held) - (need - reusable)

def support_test(after_X, after_Y):
    """Each iterable contains the tip sets of all admitted outcomes.
    () is an admitted closed outcome. An empty list has no continuation.
    Endpoint eligibility counts joint openings, unique selection does not.
    """
    def row(outcomes, old, other):
        events = set(map(frozenset, outcomes))
        return (not any(old in e for e in events) and any(other in e for e in events),
                events == {frozenset([other])})
    a,b = row(after_X,15,13),row(after_Y,13,15)
    return (a[0] and b[0], a[1] and b[1])

def recovery(graph, start, released):
    """Return possible recovery, inevitable recovery, worst steps if inevitable.
    Use a full finite context graph. An edge must represent an actual step.
    A released vertex offers the old contact again. No fairness assumption.
    """
    G = {k:set(v) for k,v in graph.items()}
    require(start in G and set(released) <= G.keys()
            and all(v <= G.keys() for v in G.values()), 'unlisted context')
    seen={start}
    while True:
        nxt=seen.union(*(G[k] for k in seen))
        if nxt==seen:
            break
        seen=nxt
    # The least fixed point for universal release excludes a dead end.
    guaranteed=set(released)
    for d in range(len(G)+1):
        if start in guaranteed:
            return True,True,d
        add={k for k,v in G.items() if v and v<=guaranteed} - guaranteed
        if not add:
            break
        guaranteed |= add
    return bool(seen & set(released)),False,None

def access_checks():
    count=0
    for room in range(9):
        for need,held in product(range(room+1),repeat=2):
            for reuse in range(min(need,held)+1):
                margin=budget_margin(room,need,held,reuse)
                require((margin<0)==(held-reuse>room-need), 'blocking criterion')
                if reuse==held:
                    require(margin>=0, 'reusable reservation')
                count+=1
    print(count,'small budget cases. Equality passes and reusable capacity is counted once.')
    data=[([(13,)],[(15,)],(True,True)),
          ([(13,),()],[(15,)],(True,False)),
          ([(13,),(17,)],[(15,)],(True,False)),
          ([(13,15)],[(15,)],(False,False)),
          ([],[(15,)],(False,False)),
          ([(13,),(15,)],[(13,),(15,)],(False,False))]
    for a,b,res in data:
        require(support_test(a,b)==res,'contact set')
    for g,res in [({0:[1],1:[2],2:[]},(True,True,2)),
                  ({0:[0,2],2:[]},(True,False,None)),
                  ({0:[1,2],1:[],2:[]},(True,False,None)),
                  ({0:[0],2:[]},(False,False,None)),
                  ({0:[1,2],1:[2],2:[1]},(True,True,2))]:
        require(recovery(g,0,{2})==res,'release timing')
    print('Contact, waiting, simultaneous opening, other endpoint, dead end and recovery checks passed.')

# Each tuple is tail, head, increment, weight. Ground site 0.
base=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
def graph(p, x, y):
    E=[(a+k,b+k,0,F(1)) for a,b in base for k in (0,12)]
    E+=[(12,0,0,F(1)),(14,2,p[0],F(1)),(16,4,p[1],F(1))]
    E.extend((j,1,p[2],F(w)) for j,w in ((15,x),(13,y)) if w)
    return E
def solve_gram(E):
    M=[[F(0)]*25 for _ in range(24)]
    for a,b,d,w in E:
        M[a][a]+=w
        M[b][b]+=w
        M[a][b]-=w
        M[b][a]-=w
        M[a][-1]+=w*d
        M[b][-1]-=w*d
    for i in range(1,24):
        pivot=M[i][i]
        require(pivot>0,'grounded Laplacian')
        M[i]=[v/pivot for v in M[i]]
        for j in range(1,24):
            if j!=i and M[j][i]:
                m=M[j][i]
                M[j]=[u-m*v for u,v in zip(M[j],M[i])]
    return [F(0)]+[row[-1] for row in M[1:]]
def energy(E,v):
    div=[F(0)]*24
    total=F(0)
    for a,b,d,w in E:
        drop=d+v[b]-v[a]
        total+=w*drop**2
        div[a]-=w*drop
        div[b]+=w*drop
    require(not any(div),'site imbalance at candidate minimizer')
    return total
def scalar_checks():
    # Equalities for whole cycles follow from the common minimizer.
    # For switching, the mean form is a rigorous lower bound in the stated
    # stable interval. This is not the value of the periodic correction.
    p=(1,2,1)
    O=graph(p,0,0)
    X=graph(p,1,0)
    v=solve_gram(O)
    drop=lambda j:p[2]+v[1]-v[j]
    require((drop(15),drop(13))==(0,F(20,73)),'drops')
    repeat=energy(O,v)
    require(energy(X,v)==repeat==F(66,73),'repeat solution')
    paths=[(1,0,12,13),(1,2,14,13)]
    available={frozenset([a,b]) for a,b,d,w in O if w==1}
    used=[frozenset(pair) for row in paths for pair in zip(row,row[1:])]
    require(set(used)<=available and len(set(used))==6,'disjoint paths')
    a,b=F(2,3),F(1,4)
    simple=a*b/(a+b)*drop(13)**2
    mean=graph(p,F(1,4),F(1,4))
    exact=energy(mean,solve_gram(mean))
    require(simple==F(800,58619) and exact-repeat>=simple>0,'elementary bound')
    require(exact==F(4379662,4769311),'mean solution')
    require(exact/repeat-1==F(2470400,157387263)>F(1569,100000),'relative bound')
    print('Repeat-X leading form:',repeat)
    print('Switch mean lower bound:',exact,'; elementary gap:',simple)
    print('Relative lower bound (scalar form):',exact/repeat-1)
    q=(17,0,7)
    v=solve_gram(graph(q,0,0))
    for x,y in [(0,0),(1,0),(0,1)]:
        require(energy(graph(q,x,y),v)==102,'common positive direction')
    print('Both histories give 102 on (17,0,7). A single rescaling cannot reconcile them.')

if __name__=='__main__':
    access_checks()
    scalar_checks()
    print('ER88 exact checks passed. Physical selection remains conditional.')
