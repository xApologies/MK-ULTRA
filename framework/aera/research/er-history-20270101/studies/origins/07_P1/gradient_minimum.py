"""Exact support calculation from the 24-site control. Requires SymPy and Python 3."""
from itertools import combinations
from math import gcd
import sympy as s

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def independent_columns(H):
    # Rows are dyads of corrected marks in the fixed coordinate order.
    return s.Matrix([[x*x, y*y, z*z, x*y, x*z, y*z] for x,y,z in H.tolist()])


def primitive(v):
    m = s.ilcm(*[x.q for x in v])
    u = [int(m*x) for x in v]
    g = gcd(*u)
    if not g:
        return ()
    if next(x for x in u if x) < 0:
        g = -g
    return tuple(x//g for x in u)


def rank(rows):
    """Echelon reduction using arbitrary precision integers."""
    pivots = {}
    for row in rows:
        for i in range(len(row)):
            if not row[i]:
                continue
            if i not in pivots:
                pivots[i] = row
                break
            p = pivots[i]
            row = tuple(a*p[i]-b*row[i] for a,b in zip(row,p))
    return len(pivots)


def search(name, rows, target, limit):
    groups = {}
    for i in range(rows.rows):
        direction = primitive(rows[i,:])
        if direction:
            groups.setdefault(direction,[]).append(i)
    c = primitive(target)
    for k in range(1,limit+1):
        cases = hits = 0
        for sub in combinations(groups,k):
            cases += 1
            # At minimal support, selected rows must be independent.
            if rank(sub+(c,)) <= k and rank(sub)==k:
                if not hits:
                    first = [groups[r] for r in sub]
                hits += 1
        print(name, "directions",len(groups),"size",k,"subsets",cases,"minimal covers",hits)
        if hits:
            print("first groups",first)
            return k,hits,first
    return 0,0,[]


bead = [(i,(i+1)%9) for i in range(9)] + [(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
edges = bead + [(i+12,j+12) for i,j in bead] + [(12,0),(14,2),(16,4)]
B = s.zeros(24,33)
for e,(i,j) in enumerate(edges):
    B[i,e], B[j,e] = 1,-1
d = s.zeros(33,3)
for j,e in enumerate([31,32,0]):
    d[e,j] = 1
L = B*B.T
R = d-B.T*(L+s.ones(24)/24).inv()*B*d
C = R.T*R
assert B*R == s.zeros(24,3) and C.det()>0
M = independent_columns(R)
A = (B.applyfunc(abs)*M/2).T
c = s.Matrix([C[0,0],C[1,1],C[2,2],C[0,1],C[0,2],C[1,2]])
assert A*s.ones(24,1)==c
# Split by bead. Local component labels use root site IDs.
from itertools import product
U=A*L
scale=s.ilcm(*[q.q for q in U])
G=[tuple(int(scale*x) for x in row) for row in U.T.tolist()]
target=primitive(c)
def connected_groups():
    groups=[[] for _ in range(10)]
    for k in range(10):
        for chosen in combinations(range(15),k):
            a=list(range(12))
            for i,(j,l) in enumerate(bead):
                if i in chosen:
                    continue
                u,v=a[j],a[l]
                if u!=v:
                    a=[u if t==v else t for t in a]
            if any(a[bead[i][0]]==a[bead[i][1]] for i in chosen):
                continue
            groups[k].append(tuple(a))
    return groups


def local(labels,offset):
    cols={}
    for i,v in enumerate(labels):
        j=v+offset
        row=G[i+offset]
        if j in cols:
            row=tuple(x+y for x,y in zip(cols[j],row))
        cols[j]=row
    return tuple(offset+labels[i] for i in (0,2,4)),cols

def covered(values):
    rows=list(values)[1:]
    return rank(rows+[target])==rank(rows)

def test_lower():
    groups=connected_groups()
    print([len(g) for g in groups])
    first=[[local(g,0) for g in row] for row in groups]
    second=[[local(g,12) for g in row] for row in groups]
    pairs=hits=joins=0
    for i in range(10):
        for j in range(10-i):
            for (a,left),(b,right) in product(first[i],second[j]):
                pairs+=1
                cols=left|right
                if not covered(cols.values()):
                    continue
                hits+=1
                budget=9-i-j
                assert budget<3
                # To maximize available differences use the full bridge budget.
                for uncut in combinations(range(3),3-budget):
                    joins+=1
                    merged=cols.copy()
                    identities=list(range(24))
                    for edge in uncut:
                        x,y=identities[a[edge]],identities[b[edge]]
                        if x!=y:
                            merged[x]=tuple(z+w for z,w in zip(merged[x],merged.pop(y)))
                            identities=[x if t==y else t for t in identities]
                    assert not covered(merged.values())
    print('bead pairs',pairs,'preliminary hits',hits,'bridges checked',joins)
test_lower()
J=[[1],[3],[5],[6,7,8],[17],[18,19,20]]
S=s.zeros(24,6)
for j,sites in enumerate(J):
    for i in sites: S[i,j]=1
V=B.T*S
assert sum(any(V[i,:]) for i in range(33))==10
assert (U*S).det()!=0
print('transfer support', [e for i,e in enumerate(edges) if any(V[i,:])])
