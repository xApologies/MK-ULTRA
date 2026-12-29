"""ER112. Exact checks of two balance diagrams and a conditional boundary lift.

Use directed net orientation P1=A->B, P2=D->C, P3=A->D, P4=B->C.
The tagged q,r in the refinement are bookkeeping endpoints of a proposed
path, never new density-bearing nulls. Incidence signs are combinatorial.
No flux law, activation, coefficient, or physical domain is supplied.
"""
from fractions import Fraction
from itertools import permutations, product
from collections import Counter


def incidence(hosts, edges):
    # Rows give incoming net minus outgoing net at each host.
    return tuple(tuple(int(y == z)-int(x == z) for x,y in edges)
                 for z in hosts)


def colsum(rows):
    return tuple(map(sum,zip(*rows)))


def mul(matrix,vector):
    return tuple(sum(a*b for a,b in zip(row,vector)) for row in matrix)


def rank(rows):
    rows = [list(map(Fraction,row)) for row in rows]
    i=0
    for j in range(len(rows[0])):
        k=next((k for k in range(i,len(rows)) if rows[k][j]),None)
        if k is None:
            continue
        rows[i],rows[k]=rows[k],rows[i]
        for k in range(i+1,len(rows)):
            c=rows[k][j]/rows[i][j]
            rows[k]=[x-c*y for x,y in zip(rows[k],rows[i])]
        i+=1
    return i


def square(ep=None):
    edges=('AB','DC','AD','BC')
    if ep is not None:
        names={'q11':'A','q12':'B','q22':'C','q21':'D'}
        assert [(p,names[x]+names[y],i,j) for p,x,i,y,j in ep]==[
            ('p1','AB',0,0),('p2','DC',0,0),
            ('p3','AD',1,1),('p4','BC',1,1)]
    D=incidence('ABCD',edges)
    assert D==((-1,0,-1,0),(1,0,0,-1),(0,1,0,1),(0,-1,1,0))
    assert colsum(D)==(0,)*4
    # Two coefficient vectors for formal branch currents x and y.
    via_B,via_D=(1,0,0,1),(0,1,1,0)
    assert mul(D,via_B)==mul(D,via_D)==(-1,0,1,0)
    cycle=tuple(x-y for x,y in zip(via_B,via_D))
    assert cycle==(1,-1,-1,1)
    assert rank(D)==3 and mul(D,cycle)==(0,)*4
    # Any one measured edge current resolves the sole net-current ambiguity.
    basis=tuple(tuple(int(i==j) for i in range(4)) for j in range(4))
    assert all(rank(D+(e,))==4 for e in basis)
    # All 16 edge supports. For unrestricted signed balances, omission of
    # any edge makes the remaining columns independent.
    sizes=Counter()
    for keep in product((False,True),repeat=4):
        sub=tuple(tuple(x for x,k in zip(row,keep) if k) for row in D)
        nullity=sum(keep)-rank(sub)
        assert nullity==int(all(keep))
        sizes[nullity]+=1
    assert sizes=={0:15,1:1}
    print('PASS square in P1,P2,P3,P4 order. Rank 3, net-current ambiguity (1,-1,-1,1).')
    print('PASS 16 supports. A single independently fixed edge current, including a justified zero, removes that ambiguity.')


def refinement():
    # Internal flow with incoming and outgoing boundary currents:
    # columns [in, q->u, u->r, q->v, v->r, out].
    F=incidence('quvr',('Aq','qu','ur','qv','vr','rC'))
    assert colsum(F)==(1,0,0,0,0,-1)
    # Algebraic coefficient vectors of total J and the free split t.
    # [J,t,t,J-t,J-t,J]. Nonnegative if J>=0 and 0<=t<=J.
    total=(1,0,0,1,1,1)
    split=(0,1,1,-1,-1,0)
    assert rank(F)==4 and rank((total,split))==2
    assert mul(F,total)==mul(F,split)==(0,)*4
    # Holding the external current determines exactly one fewer free variable.
    assert rank(F+((1,0,0,0,0,0),))==5
    print('PASS diamond. Boundary sum cancels all internal arcs. Balanced flows have free split t and J-t at fixed J.')


def support():
    # Topological diagnostic on every directed four-vertex support.
    # Allowed arcs may carry zero. No magnitudes are assigned. For one net
    # source q and one sink r a positive transfer is feasible, given only these
    # incidence conditions, iff there is no q-side cut without an exit.
    V='quvr'
    E=tuple(permutations(V,2))
    paths=('qr','qur','qvr','quvr','qvur')
    cuts=({'q'},{'q','u'},{'q','v'},{'q','u','v'})
    counts=Counter()
    for bits in product((False,True),repeat=len(E)):
        arcs={e for e,b in zip(E,bits) if b}
        exits=all(any(a in S and b not in S for a,b in arcs) for S in cuts)
        feasible=[p for p in paths if set(zip(p,p[1:]))<=arcs]
        assert exits==bool(feasible)
        if not feasible:
            counts['no_path']+=1
            continue
        # Each simple path supports a formal transfer J by itself.
        D=incidence(V,E)
        for p in feasible:
            chosen=set(zip(p,p[1:]))
            assert mul(D,tuple(int(e in chosen) for e in E))==(-1,0,0,1)
        if ('q','r') in arcs:
            assert 'qr' in feasible
            counts['bypass_allowed']+=1
        else:
            assert all(p[1] in 'uv' for p in feasible)
            first=frozenset(p[1] for p in feasible)
            counts['first_' + ''.join(sorted(first))]+=1
    assert sum(counts.values())==4096 and counts['first_u']==counts['first_v']
    print('PASS 4096 four-vertex directed supports. Boundary cuts agree with simple path existence.',sorted(counts.items()))
    print('Scope: nonnegative flow with no other sources, sinks or storage. A supporting path is no proof of event order.')


def verify(ep=None):
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    square(ep)
    refinement()
    support()


if __name__=='__main__':
    verify()
