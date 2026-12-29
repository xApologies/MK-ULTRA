"""Independent ER97 checks. Requires Python 3.10+ and SymPy. No observations supplied.
Run as python component_checks.py. No physical state is assigned.
"""
import sympy as sp
from itertools import combinations

bead = [(i, (i + 1) % 9) for i in range(9)]
bead += [(0, 9), (2, 10), (4, 11), (9, 10), (10, 11), (11, 9)]
ext = [(0, 12), (2, 14), (4, 16)]
closed = bead + [(i+12,j+12) for i,j in bead] + ext

def adj(n, edges, generic=False):
    W = sp.zeros(n)
    for i,j in edges:
        W[i,j] = W[j,i] = sp.Symbol(f'w_{i}_{j}', positive=True) if generic else sp.S.One
    return W

def E(i,j):
    return adj(24, [(i,j)])

def check(condition, name):
    if not condition:
        raise AssertionError(name)
    print(f'PASS   {name}')

# Free covector test for arbitrary positive weights on closed edges.
# s has units inverse to W. M changes only covectors, never the response.
O = adj(24,closed,True)
x,y = sp.symbols('wX wY',positive=True)
gain = sp.Symbol('gain',real=True)
s = sp.Symbol('s',real=True)
X,Y = O + x*E(1,15),O + y*E(1,13)
Id = sp.eye(24)
a,b = Id[:,13]-Id[:,19],Id[:,17]-Id[:,19]
K = a*b.T-b*a.T
M = Id+s*K*O
check(K.T==-K and K*O*K==sp.zeros(24), 'skew and independent support')
check((M*(Id-s*K*O)-Id).expand().is_zero_matrix, 'inverse at every s')
check((sp.ones(1,24)*M-sp.ones(1,24)).expand().is_zero_matrix,'column sums preserved')
check(all(M[i,:]==Id[i,:] for i in (0,1,2,4,12,14,15,16)), 'all ER96 bridge and first-bead ring inputs preserved')
check((M.T*O*M-O).expand().is_zero_matrix,'entire closed metric preserved')
check((M.T*X*M-X).expand().is_zero_matrix,'entire first-open metric preserved')
v = Id[:,1]
check((M.T*Y*M-Y-s*y*(v*b.T*O+O*b*v.T)).expand().is_zero_matrix,'exact changed-partner tensor difference')
U = sp.Matrix(24,2,lambda i,j: sp.Symbol(f'u{i}_{j+1}',real=True))
Q = U.T * (M.T*(Y-X)*M-(Y-X)) * U
delta = b.T*O*U
check(sp.expand(Q[0,1]-s*y*(U[1,0]*delta[1]+U[1,1]*delta[0]))==0,'mixed coefficient on both marks')
# Entire drive record fixed, site-potential readout. Arbitrary common reference.
ones = sp.ones(24,1)
ref = sp.Matrix(sp.symbols('ref1 ref2'))
shifted_U = U + ones*ref.T
for name,Dw in [('closed A',O),('opening L',X-O),('mixed h',Y-X)]:
    d = U.T*Dw*ones
    k = (ones.T*Dw*ones)[0]
    difference = shifted_U.T*Dw*shifted_U - U.T*Dw*U
    expected = d*ref.T+ref*d.T+k*ref*ref.T
    check((difference-expected).expand().is_zero_matrix,'common reference transformation for '+name)
check(sp.expand(k-2*(y-x))==0 and
      (d.subs({x:y})-y*(U[13,:]-U[15,:]).T).expand().is_zero_matrix,
      'equal-weight contrast and disappearance of quadratic term')
# The following lines only reproduce the old unit calculation and test algebra.
B = adj(12,bead)
D = sp.diag(*list(B*sp.ones(12,1)))-B
J = sp.zeros(12,2)
J[0,0]=J[0,1]=-1
J[2,0]=J[4,1]=1
# y_0=0 is a chart for differences. Both physical offsets per mark remain symbolic.
V = sp.zeros(1,2).col_join(D[1:,1:].inv()*J[1:,:])
check(D*V==J, 'both bead profiles by exact elimination')
qa = sp.Matrix(1,2,sp.symbols('q1 q2'))
ta = sp.Matrix(1,2,sp.symbols('t1 t2'))
H = (V + sp.ones(12,1)*(qa+ta)).col_join(-V + sp.ones(12,1)*(qa-ta))
A = adj(24,closed)
Mp = Id+s*K*A
Hp = Mp*H
z = sp.Matrix([2,1])
def mixed(R):
    return gain*(R.T*(E(1,13)-E(1,15))*R)[0,1]
check((b.T*A*H+sp.Matrix([[16,32]])/33).expand().is_zero_matrix, 'arc coefficient on the unit example')
check(sp.expand(mixed(H)-sp.Rational(10,33)*gain*(H[1,:]*z)[0])==0, 'ER96 baseline h with free offsets')
check(sp.expand(mixed(H+ones*ref.T)-mixed(H)-gain*sp.Rational(10,33)*(ref.T*z)[0])==0,
      'unit replay depends only on the common reference evaluated on Z')
check(sp.expand(mixed(Hp)-(1-sp.Rational(8,5)*s)*mixed(H))==0, 'ER97 changed-readout h, same drives and response')
check((Mp*sp.ones(24,1)-sp.ones(24,1)).expand().is_zero_matrix,'unit replay also preserves constant responses')
# Independent all-pairs distance check on the unit example. All undirected paths allowed.
def distance(n,edges):
    d = [[0 if i==j else float('inf') for i in range(n)] for j in range(n)]
    for i,j in edges:
        d[i][j]=d[j][i]=1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                d[i][j]=min(d[i][j],d[i][k]+d[k][j])
    return d
d0 = distance(12,bead)
for name,t in [('O',None),('X',15),('Y',13)]:
    graph = closed + ([(1,t)] if t is not None else [])
    d = distance(24,graph)
    count = sum(d[i+p][j+p]==d0[i][j] for i,j in combinations(range(12),2) for p in (0,12))
    check(count==132,f'{name} preserves all 132 same-bead distances')
    if t is not None:
        gaps = [abs(d0[i][1]-d0[j-12][t-12]) for i,j in ext]
        check(gaps==([2,0,2] if t==15 else [0,0,0]),f'{name} excursion mismatches {gaps}')
