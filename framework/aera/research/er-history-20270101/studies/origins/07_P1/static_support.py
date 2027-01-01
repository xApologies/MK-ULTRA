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
assert search("bond weights",M,c,5)[:2]==(5,56)
k,count,groups = search("zero-sum site memory",A.T.row_join(s.ones(24,1)),c.col_join(s.zeros(1,1)),5)
assert (k,count)==(5,1) and groups==[[2],[5,6,7,8],[14],[17,18,19,20],[22]]
w = s.Matrix([4, s.Rational(115,8), s.Rational(396,29), s.Rational(17449,232), -s.Rational(3110,29)])
assert sum(w)==0 and A[:,[g[0] for g in groups]]*w==c
D = A*B
assert search("signed transfers",D.T,c,5)[:2]==(0,0)
idx = [0,1,2,3,4,9]
assert D[:,idx].det()!=0
print("six-bond basis", [edges[i] for i in idx], "static coefficients for C0", list(D[:,idx].inv()*c))
# A gradient is constrained by circulation. No bond is a bridge.
assert all((B[:,[i for i in range(33) if i!=j]]).rank()==23 for j in range(33))
J = [0,1,8,9,10,11]
U = (A*L)[:,J]
assert U.det()!=0
W = B.T[:,J]*U.inv()
assert D*W == s.eye(6)
assert sum(any(W[i,:]) for i in range(33))==11
print("gradient basis on sites",J,"uses at most 11 nonzero bond differences")

# Test every possible six-edge gradient support.
cycles=[sum(1<<i for i,a in enumerate(v) if a) for v in B.nullspace()]
nonzero=[i for i in range(33) if any(D[:,i])]
assert len(nonzero)==27
G=A*L
surviving=0
for chosen in combinations(nonzero,6):
    mask=sum(1<<i for i in chosen)
    if any((mask & cycle).bit_count()==1 for cycle in cycles):
        continue
    components=list(range(24))
    for i,(j,k) in enumerate(edges):
        if mask & (1<<i):
            continue
        u,v=components[j],components[k]
        if u!=v:
            components=[u if a==v else a for a in components]
    if any(components[edges[i][0]]==components[edges[i][1]] for i in chosen):
        continue
    surviving+=1
    S=s.zeros(24,24)
    for j,a in enumerate(components):
        S[j,a]=1
    cols=(G*S)[:,sorted(set(components))]
    assert cols.rank() < cols.row_join(c).rank()
print("six-edge gradient candidate supports",surviving,"static covers 0")
