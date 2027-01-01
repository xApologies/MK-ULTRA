"""Exact return rank at the unit ER98–99 cell. Python 3 and SymPy.
Run with assertions enabled. No repository files needed.
"""
from itertools import combinations
import sympy as s
if not __debug__:raise RuntimeError('Use assertions')
bead=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
edges=bead+[(i+12,j+12) for i,j in bead]+[(12,0),(14,2),(16,4)]
I=s.eye(24)
B=s.Matrix.hstack(*(I[:,i]-I[:,j] for i,j in edges))
D=B[1:,:]
P=s.eye(33)-D.T*(D*D.T).inv()*D
r=P[:,-2:]
F=s.Matrix.hstack(*B[:12,:15].nullspace())
N=s.diag(F,F).col_join(s.zeros(3,8))
T=B.applyfunc(abs)/2
def dyad(H):return s.Matrix([[x*x,y*y,x*y,x*z,y*z,z*z] for x,y,z in H.tolist()])
def to_sym(c):
    a,b,c12,c13,c23,d=c
    return s.Matrix([[a,c12,c13],[c12,b,c23],[c13,c23,d]])
def flat(A):return s.Matrix([A[0,0],A[1,1],A[0,1],A[0,2],A[1,2],A[2,2]])
def cycle(verts):
    v=s.zeros(15,1)
    for i,j in zip(verts,verts[1:]+verts[:1]):
        if (i,j) in bead:v[bead.index((i,j))]=1
        else:v[bead.index((j,i))]=-1
    return v
loops=[(9,10,11),(0,1,2,10,9),(2,3,4,11,10),(4,5,6,7,8,0,9,11)]
C=s.Matrix.hstack(*(cycle(v) for v in loops))
w=s.Matrix([5,5,5,5,62,62,62,62,62,57,0,-57,-47,-47,-104])
assert F*s.Matrix([62,-47,-47,-104])==w
def classify():
    assert P==P.T==P**2 and P.rank()==10
    assert B*N==s.zeros(24,8) and r.T*N==s.zeros(2,8)
    assert r.row_join(N).rank()==10 and N.rank()==8
    assert C.T*w==66*s.Matrix([-3,0,0,8]) and (C.T*F).det()!=0
    assert dyad(r.row_join(s.zeros(33,1)))[-3:,:3].rank()==3
    # Every group of mutually parallel internal directions forms a forest.
    groups={tuple(r[j,:]/next(t for t in r[j,:] if t!=0)) for j in range(15)}
    for line in groups:
        idx=[j for j in range(15) if s.Matrix([line,list(r[j,:])]).det()==0]
        assert B[:,idx].rank()==len(idx)
    print('cycle decomposition, bridge span and',len(groups),'internal direction forests verified')
    z=s.Matrix(s.symbols('p q u v'))
    A=T[:12,:]*dyad(r.row_join((F*z).col_join(s.zeros(18,1))))
    A=A.applyfunc(s.expand)
    assert all(A[i,:]==A[5,:] for i in [6,7,8])
    A=A[[0,1,2,3,4,5,9,10,11],:]
    assert A[:,:3].rank()==3
    # Eliminate the first three columns by independent left null rows.
    R=s.Matrix.hstack(*A[:,:3].T.nullspace()).T*A[:,3:]
    R=R.applyfunc(s.expand)
    R=R[[k for k in range(R.rows) if R[k,:]!=s.zeros(1,3)],:]
    assert R.shape==(6,3)
    polys=[s.Poly(R[list(seq),:].det(),*z).primitive()[1].as_expr() for seq in combinations(range(6),3)]
    for j in range(4):
        # Four projective charts. Earlier variables vanish and the first nonzero one is one.
        fs=[p.subs({**{x:0 for x in z[:j]},z[j]:1}) for p in polys]
        # Unused variable keeps the last constant-only chart an ordinary polynomial ideal.
        gb=s.groebner(fs,*list(z[j+1:])+[s.Symbol('unused')],order='grevlex',domain=s.QQ)
        generators=[p.as_expr() for p in gb.polys]
        target=[z[1]+s.Rational(47,62),z[2]+s.Rational(47,62),z[3]+s.Rational(52,31)] if j==0 else [s.S.One]
        assert set(generators)==set(target)
        print('exact rational chart',j,generators)
    for m in (0,1,-1,2):
        H=r.row_join(w.col_join(m*w).col_join(s.zeros(3,1)))
        A=T*dyad(H)
        assert A.rank()==(5 if m==-1 else 6)
        a=s.Matrix([73,0,146,2,0,0])
        b=s.Matrix([73*m,0,146*m,-2,0,0])
        assert A[:12,:].rank()==5 and A[:12,:]*a==s.zeros(12,1)
        assert A[12:,:]*b==s.zeros(12,1)
        if m==-1:
            X=s.Matrix([[73,73,1],[73,0,0],[1,0,0]])
            assert X.det()==0 and X.rank()==2 and s.trace(H.T*H*X)==0
            assert X*s.Matrix([0,1,-73])==s.zeros(3,1)
            assert dyad(H).rank()==6
    print('exceptional winding, missing transverse polarization and unconstrained edge rank verified')
def lift():
    # The third mark is a test of one internal period, not a selection of physical space.
    H=r.row_join(P[:,0])
    C0=H.T*H
    A=(T*dyad(H)).T
    assert A.rank()==6 and C0.det()>0
    B0=A.T*(A*A.T).inv()
    assert A*B0==s.eye(6)
    P0=s.ones(24)/24
    L=B*B.T
    Lplus=(L+P0).inv()-P0
    for i in range(6):
        Y=to_sym(s.eye(6)[:,i])
        S=Y-s.trace(C0.inv()*Y)*C0/3
        h=-B0*flat(S)
        p=(I-P0)*h
        assert s.ones(1,24)*p==s.zeros(1,1)
        dC=to_sym(A*p)
        assert dC-s.trace(C0.inv()*dC)*C0/3==-S
        assert -L*(-Lplus*p)==p
    print('six inverse columns, fixed density shear and conservative flux preimages verified')
if __name__=='__main__':classify();lift()
