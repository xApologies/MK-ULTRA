"""Control for the historical H2 reconstruction. Closed 32^3 N6 stencil.
Candidate counts concern graph positions only. This file alone does not test positive weights, a second
use of this operator or a physical identity of addresses.
"""
from itertools import product, combinations
from collections import Counter
from sympy import symbols, Matrix, expand, ones, zeros, diag

def check(ok, title):
    if not ok:raise AssertionError(title)
    print('PASS', title)

def label(p):return sum((a%2)*k for a,k in zip(p,(4,2,1)))
def neighbors(p,L):
    for i in range(3):
        for step in (-1,1):
            q=list(p)
            q[i]+=step
            if 0<=q[i]<L:yield tuple(q)

def count(L):
    sizes=Counter()
    edges=Counter()
    via=Counter()
    for p in product(range(L),repeat=3):
        u=label(p)
        sizes[u]+=1
        for q in neighbors(p,L):
            v=label(q)
            if p<q:edges[tuple(sorted((u,v)))]+=1
            if u==0:
                for t in neighbors(q,L):
                    if label(t)==5:via[v]+=1
    return sizes,edges,via

if __name__=='__main__':
    size,E,T=count(32)
    check(size=={v:4096 for v in range(8)},'each of the eight parity classes has 4096 sites')
    check(sum(E.values())==95232 and E=={(i,j):7936 for i,j in combinations(range(8),2) if (i^j).bit_count()==1},
          '95232 candidate links project onto twelve one-bit pairs with 7936 links each')
    check(E[0,1] and E[4,5] and not E[0,7] and not E[3,4],
          'both vertical candidates present, both body diagonals absent')
    check(T=={1:15376,4:15376},'two-step N6 candidate words from class 000 to class 101 split evenly')
    c=symbols('c0:32',nonnegative=True)
    w=[x+y for x,y in zip(c,c[1:])]
    r=[x+y for x,y in zip([0]+w,w+[0])]
    check(expand(sum(r[::2])-sum(r[1::2]))==0,'directional totals agree after summing each line by parity')
    # Equal class totals would give the same K for each r_i. The left side
    # would then equal K while its right side is nonpositive, forcing K=0.
    check(expand(3*r[0]-3*r[1]+2*r[2]-r[3]+c[1]+c[4])==0,
          'line certificate forces common parity total to vanish for nonnegative site conductivities')
    check(expand(sum(r)-2*c[0]-2*c[-1]-4*sum(c[1:-1]))==0,
          'zero total forces every nonnegative line conductivity to vanish')
    # A small symbolic symmetric control for the mean composition formula.
    n=6
    J=Matrix(n,2,lambda i,j: int(i%2==j))
    P=J.T/3
    I=diag(*([1]*n))
    Q=I-J*P
    H=Matrix(n,n,lambda i,j:w[min(i,j)] if abs(i-j)==1 else 0)
    M=I-diag(*(H*ones(n,1)))+H
    check(P*J==diag(1,1) and Q==Q.T and Q*Q==Q,'class averaging and orthogonal projection identities')
    B=Q*M*J
    check((P*M*M*J-(P*M*J)**2-B.T*B/3).applyfunc(expand)==zeros(2),
          'symbolic line check for the positive two-use defect of a frozen symmetric stencil')
