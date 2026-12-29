"""ER98 | Exact checks for transient signed returns on the closed graph.
Run with python -B relaxation_check.py and SymPy 1.12 or later. No external files.
The source graph is ER87 p. 2. The unit case uses ER93 p. 3 with the optional contact absent.
No input is inferred by requiring the output of a switch or an observed h.
"""
import sympy as s


def check(name, ok):
    if not ok:
        raise AssertionError(name)
    print("PASS  ", name)


def zero(matrix):
    return matrix.applyfunc(s.cancel) == s.zeros(*matrix.shape)


# 1. Symbolic derivation. T collects the two columns of the signed contact basis.
T = s.Matrix([[-1,-1],[1,0],[0,1]])
e = s.ones(3,1)
check("balanced coordinates exhaust three balanced contacts",
      T.rank() == 2 and e.T*T == s.zeros(1,2))

# Interior port potentials on A and B. KA and KB are inverse-Laplacian
# port blocks E^T D^+ E. bA and bB are the site-imbalance responses.
def symmetric(name):
    a,b,c,d,f,g = s.symbols(name+'0:6')
    return s.Matrix([[a,b,c],[b,d,f],[c,f,g]])


KA,KB = symmetric('A'),symmetric('B')
R = s.diag(*s.symbols('r0:3',positive=True))
bA,bB = s.Matrix(s.symbols('u0:3')),s.Matrix(s.symbols('v0:3'))
z = s.Matrix(s.symbols('x0:2'))
qA,qB = s.symbols('qA qB')
X = T*z
UA = bA + KA*X + e*qA
UB = bB - KB*X + e*qB
Z = T.T*(KA+KB+R)*T
check("contact signs and cancellation of both offsets",
      zero(T.T*(R*X - UB + UA) - (Z*z - T.T*(bB-bA))))
check("quadratic form of the contact resistance contribution",
      s.expand((z.T*(T.T*R*T)*z)[0]
               -sum(R[i,i]*X[i]**2 for i in range(3))) == 0)

# 2. All positive O weights. Three interior rows on the outer ring of B
# between ports 0,2,4. alpha,beta,gamma are resistance fractions in (0,1).
alpha,beta,gamma = s.symbols('alpha beta gamma', positive=True)
u,v = s.Matrix(s.symbols('h2_1:3')),s.Matrix(s.symbols('h4_1:3'))
h1 = alpha*u
h3 = (1-beta)*u + beta*v
h5 = (1-gamma)*v
F = s.Matrix.hstack(h3-h1,h5-h1)
factor = (1-alpha)*(1-beta)*(1-gamma) + alpha*beta*gamma
check("strict determinant factor on three internal ring arcs",
      s.expand(F.det() - factor*s.Matrix.hstack(u,v).det()) == 0)

# Degree-two harmonic subdivision at each marked internal site.
a,b = s.symbols('r_left r_right',positive=True)
m = u + a/(a+b)*(v-u)
check("harmonic resistance interpolation", zero((m-u)/a+(m-v)/b))

# 3. ER93 p. 3 replay. Use only the unit closed graph O for this test.
ring = [(i,(i+1)%9) for i in range(9)]
bead = ring + [(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
contacts = [(12,0),(14,2),(16,4)]
edges = bead + [(i+12,j+12) for i,j in bead] + contacts


def incidence(n,edge_list):
    B = s.zeros(n,len(edge_list))
    for p,(i,j) in enumerate(edge_list):
        B[i,p],B[j,p] = 1,-1
    return B


def solve_balanced(L,loads):
    # Difference chart. No physical zero enters computed currents.
    V = s.zeros(1,loads.cols).col_join(L[1:,1:].inv()*loads[1:,:])
    if L*V != loads:
        raise AssertionError("incompatible component loads")
    return V


B = incidence(24,edges)
Bi = incidence(12,bead)
L,D = B*B.T,Bi*Bi.T
E = s.eye(12)[:,[0,2,4]]
H = solve_balanced(D,E*T)
Z0 = T.T*T + 2*T.T*E.T*H
check("ER93 p. 3 independent unit contact matrix",
      33*Z0 == s.Matrix([[130,73],[73,146]]))

# Test the entire balanced site space, not just two chosen responses.
# Q columns are coordinate vectors, not initial physical assignments.
Q = s.eye(12)[:,1:] - s.eye(12)[:,0]*s.ones(1,11)
C = s.diag(Q,Q)
Ffull = B.T * solve_balanced(L,C)
drive = H.T*(C[12:,:]-C[:12,:])
Zout = Z0.inv()*drive
check("site balance in all 22 independent internal contrasts", B*Ffull == C)
check("contact balance on each bead",e.T*Ffull[-3:,:] == s.zeros(1,22))
check("two-bead prediction equals full graph on all balanced profiles",
      Ffull[-3:,:] == T*Zout)
check("equal-bead symmetry kills the contact transfer",
      Ffull[-3:,:11] + Ffull[-3:,11:] == s.zeros(3,11))

# Minimal support family [-a-b,a,b] on local ring sites [1,3,5] of B.
U = s.eye(12)[:,[3,5]]-s.eye(12)[:,[1,1]]
Y = s.zeros(12,2).col_join(U)
check("all three contacts initially quiet", B[:,-3:].T*Y==s.zeros(3,2))
K = H.T*U
check("reciprocity and interior interpolation",
      K == F.subs(dict(zip([alpha,beta,gamma,*u,*v],
          [s.Rational(1,2),s.Rational(1,2),s.Rational(1,5),*H[2,:],*H[4,:]]))))
M = Z0.inv()*K
A = B.T*solve_balanced(L,Y)
check("full-rank transfer from internal deviations with quiet contacts",
      M.det()>0 and A[-3:,:]==T*M and B*A==Y)
check("this accumulated current is not a full site circulation",
      (B*A).rank()==2 and e.T*A[-3:,:]==s.zeros(1,2))
scale = s.symbols('scale',positive=True)
check("uniform conductivity scale cancels from integrated transfer",
      zero((Z0/scale).inv()*(K/scale)-M))

print("ER93 unit graph only. Per incoming contrasts on B at 1,3,5:")
print("Residual drive matrix",K)
print("Return coordinates",M)
print("Determinant of the coordinate map",M.det())
print("No physical SiteCont, History, absolute drive, or metric value is assigned.")
