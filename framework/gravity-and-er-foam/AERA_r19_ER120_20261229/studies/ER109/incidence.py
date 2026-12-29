"""ER109. Exact support checks on the fixed B chart and null-only quotient.
No update is inserted into the physical event language.
"""
from itertools import product,combinations
from collections import Counter, defaultdict
from fractions import Fraction

def rank(matrix):
    A=[list(map(Fraction,row)) for row in matrix]
    i=0
    for j in range(len(A[0])):
        k=next((k for k in range(i,len(A)) if A[k][j]),None)
        if k is None:continue
        A[i],A[k]=A[k],A[i]
        A[i]=[v/A[i][j] for v in A[i]]
        for k in range(len(A)):
            if k!=i:
                A[k]=[a-A[k][j]*b for a,b in zip(A[k],A[i])]
        i+=1
    return i

def check():
    if not __debug__:raise RuntimeError("Enable Python assertions.")
    # R10 contact registration. Each seam entry identifies the same numbered
    # port in two hosts of opposite type, using the ER107 chart convention.
    hands={'A':0,'B':1,'C':0,'D':1}
    reg={1:('A','B',0),2:('D','C',0),3:('A','D',1),4:('B','C',1)}
    nulls={(s,(i,1^hands[s]^i)):p for p,(a,b,i) in reg.items() for s in (a,b)}
    occ=[(s,x) for s in hands for x in product(range(2),repeat=2) if (s,x) not in nulls]
    assert len(occ)==8 and len(nulls)==8
    U=('B',(0,1))
    V=('B',(1,0))
    def one(x,y):return sum(a!=b for a,b in zip(x,y))==1
    edges=[((s,x),(s,y)) for s in hands for x,y in combinations(product(range(2),repeat=2),2) if one(x,y)]
    assert len(edges)==16 and all((x in occ)!=(y in occ) for x,y in edges)
    ring=set((x,nulls[y]) if x in occ else (y,nulls[x]) for x,y in edges)
    assert len(ring)==16
    print("PASS 16 chart edges. Every edge joins an occupied and a null address, including after gluing. No occupied pair is a chart edge.")
    stars={x:{p for y,p in ring if y==x} for x in occ}
    assert stars[U]==stars[V]=={1,4}
    for x,y in combinations(occ,2):
        assert (stars[x]==stars[y])==(x[0]==y[0])
    # An artificial two-incidence walk through a seam, not a declared event.
    for p,(a,b,i) in reg.items():
        before=[x for x in occ if x[0]==a and p in stars[x]]
        after=[x for x in occ if x[0]==b and p in stars[x]]
        assert len(before)==len(after)==2
        assert len(list(product(before,after)))==4
    print("PASS each cross-host two-incidence comparison gives all four pairings. Both B corners see the same seams P1 and P4.")
    # Readout variants. The first forgets the occupied address and keeps
    # only seam IDs, while the second keeps the type of each local incidence.
    byhost=defaultdict(list)
    for x in occ: byhost[tuple(sorted(stars[x]))].append(x)
    assert sorted(map(len,byhost.values()))==[2]*4
    role={(x,p):('I' if reg[p][2]==x[1][0] else 'O') for x,p in ring}
    assert (role[U,1],role[U,4])==('I','O')
    assert (role[V,1],role[V,4])==('O','I')
    assert len({tuple(sorted((p,role[x,p]) for p in stars[x])) for x in occ})==8
    print("PASS 4 seam-only star signatures for 8 single-site changes. There are 8 signatures if incident I/O roles are retained with seam IDs.")
    # Conditional diagnostic on unweighted counts of occupied occurrences
    # incident at each marked seam, not an assumption of physical coupling.
    D=[[int(p in stars[x]) for x in occ] for p in [1,4,2,3]]
    assert rank(D)==3
    assert [a-b+c-d for a,b,c,d in zip(*D)]==[0]*8
    assert all(D[i][j]==D[i][j+1] for i in range(4) for j in range(0,8,2))
    typed=[[int(p in stars[x] and role[x,p]==r) for x in occ] for p in [1,4,2,3] for r in ('I','O')]
    assert rank(typed)==6
    print("PASS rank of the optional incident count matrix is 3. Keeping I/O counts separately gives rank 6, still noninjective for general joint changes.")
    def resolution_counts(assignment):
        return tuple(sum(int(p in stars[x] and role[x,p]==r) for x in assignment)
                     for p in [1,4,2,3] for r in ('I','O'))
    AC=[x for x in occ if x[0] in 'AC' and x[1][0]==0]
    BD=[x for x in occ if x[0] in 'BD' and x[1][0]==0]
    assert len(AC)==len(BD)==2 and resolution_counts(AC)==resolution_counts(BD)
    print("PASS two joint upper-row changes on A,C and on B,D give the same unsigned I/O counts by seam.")
    dirs=tuple(product(('u','v'),('+','-')))
    stats=Counter()
    for bits in product((0,1),repeat=4):
        active={a for a,b in zip(dirs,bits) if b}
        places={a[0] for a in active}
        stats[len(places),len(active)]+=1
    assert stats=={(0,0):1,(1,1):4,(1,2):2,(2,2):4,(2,3):4,(2,4):1}
    print("PASS 16 signed move subsets. 1 empty, 6 specify a single tile, 9 admit both tiles. Only 4 specify one signed move.")
    return D,typed

if __name__=='__main__':check()
