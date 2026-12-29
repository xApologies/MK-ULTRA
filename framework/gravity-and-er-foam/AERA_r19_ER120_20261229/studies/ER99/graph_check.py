"""ER99. Conditional tests of period labels and normalized operators. Python 3.10+, SymPy."""
import sympy as s

def check(name, ok):
    if not ok:
        raise AssertionError(name)
    print("PASS  ",name)

# ER84 p.3. Signed counts on permanent ports and the two successive optional contacts.
I5 = s.eye(5)
B = I5[:,1:] - I5[:,0]*s.ones(1,4)
J = s.Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,1]])
u = s.Matrix([0,0,1,-1])
check("independent signed counts on five labels", B.rank()==4 and s.ones(1,5)*B==s.zeros(1,4))
check("the three-count projection drops one coordinate",
      J.rank()==3 and J*u==s.zeros(3,1) and B*u==I5[:,3]-I5[:,4])

# Two symbolic rows of arbitrary forms, each with a separate optional label.
a,b,c,d=s.symbols('a b c d')
D = s.Matrix([[a,b,1,0],[c,d,0,1]])
check("no flat direction left after both optional tests",
      s.eye(4)[:2,:].col_join(D).det()==1)

# Degree vectors of connected symmetric graphs. Site i unchanged, site j gains w.
di,dj,w = s.symbols('di dj w',positive=True)
check("one positive contact breaks proportionality of degrees",
      s.Matrix([[di,di],[dj,dj+w]]).det()==di*w)

# Reconstruct the ER90 unit comparison. Numerical inputs only replay the original graph.
bead=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
edges=bead+[(i+12,j+12) for i,j in bead]+[(12,0),(14,2),(16,4)]
I=s.eye(24)
C=s.Matrix.hstack(*[I[:,j]-I[:,i] for i,j in edges])
U=s.zeros(33,4)
U[-2,0]=U[-1,1]=1
L=C*C.T
P=s.zeros(1,4).col_join(-L[1:,1:].inv()*C[1:,:]*U)
H=U+C.T*P
K0=H.T*H
check("closed optimum and rank",C*H==s.zeros(24,4) and K0.rank()==2)
D0=s.Matrix.vstack(*[s.eye(4)[k,:]+P[1,:]-P[j,:] for j,k in [(15,2),(13,3)]])
check("ER90 p.3 contact drops with unmerged labels",
      1241*D0==s.Matrix([[-511,-365,1241,0],[-511,-195,0,1241]]))
check("positive comparison on the full phase space",
      (K0+D0.T*D0).is_positive_definite is True and D0*u==s.Matrix([1,-1]))
check("merged ER90 common direction", D0*J.T*s.Matrix([17,0,7])==s.zeros(2,1))
degrees=[]
for k in [None,15,13]:
    G=L
    if k is not None:
        x=I[:,k]-I[:,1]
        G=L+x*x.T
    deg=G.diagonal().T
    mass=s.diag(*deg)
    A=mass.inv()*G
    check("normalized kernel and natural mass for partner "+str(k),
          A.rank()==23 and A.T*deg==s.zeros(24,1) and A.T*mass==mass*A)
    degrees.append(deg)
check("no common fixed positive mass for the three normalized slices",
      s.Matrix.hstack(*degrees).rank()==3)
