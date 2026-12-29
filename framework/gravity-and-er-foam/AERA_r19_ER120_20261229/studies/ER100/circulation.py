"""Signed closed flow and its conditional directed realization on one mote.
A basis vector is a coordinate in an integer module, never an assigned rate.
Python 3.10+, SymPy. No files or network required.
"""
from itertools import combinations, product
import sympy as s

def check(ok,msg):
    if not ok: raise AssertionError(msg)
    print('PASS',msg)

V=list(product(range(2),repeat=3))
U=[v for v in V if sum(v)%2==0]
F=[(a,b) for a,b in combinations(V,2) if sum(x!=y for x,y in zip(a,b))==1]
# Horizontal orientation occupied to background, vertical up.
E=[(a,b) if a in U or a[2]!=b[2] else (b,a) for a,b in F]
d=s.Matrix(8,12,lambda i,j:int(V[i]==E[j][1])-int(V[i]==E[j][0]))
I=s.eye(12)
def invariance(g):
    return s.Matrix.vstack(*(I[i,:]-I[E.index((g(a),g(b))),:] for i,(a,b) in enumerate(E)))
r=invariance(lambda a:(1-a[0],1-a[1],a[2]))
p=invariance(lambda a:(a[1],a[0],a[2]))
R=d.col_join(r)
K=R.col_join(p)
check((12-d.rank(),12-R.rank(),12-K.rank())==(5,3,1),'current dimensions without symmetry, with half-turn, with exchange')
ax,ay,bx,by=s.symbols('a_x a_y b_x b_y')
q=ax+ay
def flow(a,b):
    if a[2]!=b[2]:return q if sum(a[:2])%2 else -q
    return [[ax,ay],[bx,by]][a[2]][int(a[0]==b[0])]
J=s.Matrix([flow(a,b) for a,b in E])
check(set(R*J)=={0,-ax-ay+bx+by,ax+ay-bx-by},'half-turn equations reduce to the equality of the two layer sums')
Kflow=J.subs({ay:ax,bx:ax,by:ax})
check(all(x==0 for x in K*Kflow) and set(Kflow)=={ax,2*ax,-2*ax},
      'axis exchange forces the signed ratio on all twelve interfaces')
# Partial counterexample: q=0 despite a nonzero horizontal circulation.
J0=J.subs({ay:-ax,bx:0,by:0})
check(not any(R*J0) and any(J0) and all(not x for x,(a,b) in zip(J0,E) if a[2]!=b[2]),
      'proper half-turn alone permits a horizontal current with no vertical current')
# Sign-only model. Positive entries specify allowed directions, not rates.
arcs=[(a,b) if x.coeff(ax)>0 else (b,a) for x,(a,b) in zip(Kflow,E)]
out={v:[y for x,y in arcs if v==x] for v in V}
check(all(len(out[v])==(2 if v in U else 1) for v in V),'minimal positive-direction model has two exits or one')
check(all(sorted(c for b in out[a] for c in out[b])==sorted(c for c in U if c[2]!=a[2]) for a in U),
      'each occupied endpoint reaches both opposite occupied endpoints with unique intermediate')
# Enumerate all simple directed cycles and project to column counts.
cols=list(product(range(2),repeat=2))
def tag(a,b):
    return (b[2]-a[2])*s.eye(4)[:,cols.index(a[:2])] if b[2]!=a[2] else s.zeros(4,1)
def cycles(path):
    for v in out[path[-1]]:
        if v==path[0]:yield path+[v]
        elif v>path[0] and v not in path:yield from cycles(path+[v])
C=[p for a in V for p in cycles([a])]
T=s.Matrix.hstack(*(sum((tag(u,v) for u,v in zip(p,p[1:])),s.zeros(4,1)) for p in C))
check(len(C)==6 and T.rank()==3 and T.col_join(s.Matrix([[len(p)-1 for p in C]])).rank()==3,
      'six simple directed cycles span rank three, the step count is already a linear function of their marks')
check(all(4*(T[1,i]+T[2,i])==len(c)-1 and sum(T[:,i])==0 for i,c in enumerate(C)),
      'signed upward total on odd columns equals one quarter of every closed length')
check(all((a in U)==(b[2]==a[2]) for a,b in arcs),
      'outgoing steps alternate horizontal and vertical')
# All four oriented squares, as closed walks from the SAME occupied starting site
# after adjoining a common tour through the occupied sites. This also tests the
# stronger exact difference lattice at a common length and starting vertex.
def totals(start,n):
    paths={(start,(0,0,0,0))}
    increments={(a,b):tuple(map(int,tag(a,b))) for a,b in arcs}
    for _ in range(n):
        paths={(b,tuple(x+y for x,y in zip(t,increments[a,b]))) for a,t in paths for b in out[a]}
    return {t for v,t in paths if v==start}
check(all(len(totals(a,8))==6 for a in U),'from a fixed occupied start the eight-step directed returns have six distinct records')
for a in U:
    rows=sorted(totals(a,8))
    diff=s.Matrix.hstack(*(s.Matrix(t)-s.Matrix(rows[0]) for t in rows[1:]))
    if diff.rank()!=2 or not any(abs(diff[[0,1],list(j)].det())==1 for j in combinations(range(diff.cols),2)):
        raise AssertionError('difference lattice')
check(True,'same-start, same-length differences span the full two-dimensional integral contrast lattice')

