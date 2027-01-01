"""Exact two-site response for all third windings on the unit comparison cell."""
from itertools import combinations
import sympy as S

if not __debug__:
    raise SystemExit("Run without -O.")

bead = [(i, (i+1)%9) for i in range(9)] + [(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
edges = bead + [(i+12,j+12) for i,j in bead] + [(12,0),(14,2),(16,4)]
I = S.eye(24)
B = S.Matrix.hstack(*(I[:,i]-I[:,j] for i,j in edges))
U = S.Matrix.hstack(*B.nullspace())  # cycle basis
P = U*(U.T*U).inv()*U.T
r = P[:, -2:]
F = S.Matrix.hstack(*B[:12,:15].nullspace())
N = S.diag(F,F).col_join(S.zeros(3,8))
assert U.cols == 10 and N.cols == 8 and r.T*N == S.zeros(2,8)
assert r[:15,:] == -r[15:30,:]
assert r[4,:] == S.Matrix([[0,S.Rational(4,73)]])
assert P[4,4] == P[19,19] == S.Rational(397,2409)

def rows(H):
    A = [S.zeros(H.cols) for i in range(24)]
    for e,(i,j) in enumerate(edges):
        M = H[e,:].T*H[e,:]/2
        A[i] += M
        A[j] += M
    return A

def vec(M):
    return S.Matrix([M[0,0],M[0,1],M[1,1]])

pairs = set(combinations(range(24),2))
L = set(range(5,9))
R = set(range(17,21))
chains = set(combinations(sorted(L),2)) | set(combinations(sorted(R),2))
cross = {(i,i+12) for i in range(12) if i not in L} | {(i,j) for i in L for j in R}
A = rows(r)
G = vec(r.T*r)
candidates = {(i,j) for i,j in pairs if vec(A[i]-A[j]).cross(G) == S.zeros(3,1)}
assert candidates == chains | cross
assert all(A[i] == A[j] for i,j in candidates)
# A shared row in the full ten-dimensional cycle basis gives equality for any mark.
full = rows(U)
assert {(i,j) for i,j in pairs if full[i] == full[j]} == chains
# Antisymmetric third circulation makes all cross comparisons invisible.
anti = rows(r.row_join(F.col_join(-F).col_join(S.zeros(3,4))))
assert all(anti[i] == anti[j] for i,j in cross)
# For each cross candidate at least one internal cycle on the left distinguishes.
for i,j in cross:
    assert any(rows(N[:,k])[i] != rows(N[:,k])[j] for k in range(4))
print("pairs always visible / always invisible / winding-dependent:",
      len(pairs-candidates),len(chains),len(cross))

a,b,c,x = S.symbols('a b c x', positive=True)
for i,j in sorted(chains):
    idx = 4 if i in L else 19
    m = 1 if j-i == 1 else 2
    affected = [e for e,edge in enumerate(edges) if i in edge or j in edge]
    # All cycle flows are constant along the chain.
    assert all(U[e,:] == U[idx,:] for e in affected)
    def resistance(y,z,t):
        vals = {i:y,j:z}
        return sum(2/(vals.get(u,t)+vals.get(v,t)) for u,v in edges[idx:idx+5])
    assert S.cancel(resistance(a,b,c)-resistance(b,a,c)) == 0
    assert S.cancel(resistance(1+x,1-x,1)-5-2*m*x*x/(4-x*x)) == 0
print("finite swaps and resistance changes checked for all 12 chain pairs")
# A direct non-unit solve, tested on the complete cycle basis, hence all marks.
for i,j in ((5,6),(5,8),(17,18),(17,20)):
    idx = 4 if i in L else 19
    m = 1 if j-i == 1 else 2
    for eps in (S.Rational(1,7),S.Rational(2,7)):
        p = S.ones(24,1) + eps*(I[:,i]-I[:,j])
        resist = S.diag(*(2/(p[u]+p[v]) for u,v in edges))
        exact = U*(U.T*resist*U).inv()*U.T
        delta = 2*m*eps**2/(4-eps**2)
        assert exact == P - delta/(1+delta*P[idx,idx])*P[:,idx]*P[idx,:]
print("rank-one update checked by 8 independent weighted cycle solves")
