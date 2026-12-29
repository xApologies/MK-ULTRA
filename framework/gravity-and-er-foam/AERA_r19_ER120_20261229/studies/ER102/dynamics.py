"""ER102. Exact witnesses for the two-profile comparison and changing masks.
No field, matching, or actual changes of graph are presumed physically admitted.
"""
from itertools import permutations, product
from collections import Counter
import sympy as s

def check(test,msg):
    if not test: raise AssertionError(msg)
    print('PASS',msg)
def zero(a):return all(s.expand(x)==0 for x in a)
V=tuple(range(8))
U=(0,5,6,3)
B=(4,1,2,7)
edges={(i,j) for i in U for j in B if (i^j).bit_count()==1}
J=s.Matrix(8,2,lambda i,j:s.Rational(int(int(i).bit_count()%2==j),2))
X=s.Matrix([[0,1],[1,0]])
R=s.eye(2)-X
d,r,t=s.symbols('d r t',positive=True)
K=s.Matrix([[r,t,d-r-t,0],[r,t,0,d-r-t],[d-2*r,0,r,r],[0,d-2*t,t,t]])
check(K*s.ones(4,1)==K.T*s.ones(4,1)==d*s.ones(4,1),
      'every row and column of the independent product family sums to d')
check(all(K[i,j]==0 for i,u in enumerate(U) for j,v in enumerate(B) if (u,v) not in edges)
      and (K[0,0]*K[1,0],K[0,1]*K[1,1])==(r**2,t**2),
      'the two attained products are the squares of r and t on the cube')
check(s.expand((r+t)**2-4*r*t-(r-t)**2)==0,'the square bound uses exact nonnegative squares')
check(all(all(x.is_nonnegative for x in K.subs({r:i,t:j})) for i,j in product([0,d/2],repeat=2)),
      'all corners of the closed product domain have nonnegative weights')
cyc=(0,2,3,1)
sides=tuple(frozenset((cyc[i-1],cyc[i%4])) for i in (1,2,3,4))
A,C,F,h=s.symbols('A C F h',positive=True)
base=(0,A,F,C)
full=(h,A-h,F+h,C-h)
m=(C,A,A+F,F+C)
def build(lo,hi):
    W=s.zeros(8)
    for i,j in edges:
        if (i^j)==1: w=d-m[cyc.index(i//2)]
        else:w=(lo if i%2==0 else hi)[sides.index(frozenset((i//2,j//2)))]
        W[i,j]=W[j,i]=w
    return W
graphs=[build(lo,hi) for lo,hi in product([base,full],repeat=2)]
check(all(zero((d*s.eye(8)-W)*J-J*d*R) for W in graphs),
      'four connected support witnesses have exactly the same two-profile wave operator')
check(all(tuple(W[i,i^1] for i in U)==tuple(graphs[0][i,i^1] for i in U) for W in graphs),
      'the four witnesses agree even on all four vertical strengths')
check({(W[0,4]!=0,W[1,5]!=0) for W in graphs}==set(product([False,True],repeat=2)),
      'the named horizontal links are independently present or absent')
check(all(zero((2*s.eye(8)-(d*s.eye(8)-W1))*(2*s.eye(8)-(d*s.eye(8)-W0))*J
               -J*(2*s.eye(2)-d*R)**2) for W0,W1 in product(graphs,repeat=2)),
      'ordered products of any two such steps restrict to the same update')
# The isolated position part of the complement is outside the comparison range.
check(all((s.eye(8)-J*J.T)[:,i].dot((s.eye(8)-J*J.T)[:,i])==s.Rational(3,4) for i in V),
      'a unit localized difference has three quarters of its squared norm outside the lift')
# For a normalized row, a probability distribution on opposite-parity
# neighbors swaps the two classes. Verify every possible row support.
for u in V:
    nbrs=[u^k for k in (1,2,4)]
    for mask in range(1,8):
        row=s.zeros(1,8)
        for i,j in enumerate(nbrs):
            if (mask>>i)&1: row[j]=s.Symbol('v%d'%j,positive=True)
        if not zero(row*J-sum(row)*J[u,:]*X):raise AssertionError((u,mask))
check(True,'normalized rows exchange the two profiles on every nonempty one-bit row')
matchings=[set(zip(U,p)) for p in permutations(B) if set(zip(U,p))<=edges]
def support(a,b):
    return {e for e in edges if (e[0]^e[1])==1 or
            (a,b)[e[0]%2]!=sides.index(frozenset(i//2 for i in e))}
def balanced(S):return set().union(*(m for m in matchings if m<=S))==S
choices={p:support(*p) for p in product(range(-1,4),repeat=2)}
ok={key for key,val in choices.items() if balanced(val)}
check(len(ok)==21 and len(set(choices)-ok)==4,'matching cover independently selects 21 static supports')
def closure(i,arcs):
    R={i}
    for _ in V:R|={b for a,b in arcs if a in R}
    return R
def strongly(arcs,vertices):
    return all(set(vertices)<=closure(i,arcs) for i in vertices)
stats=Counter()
forks=Counter()
confined=[]
for p,q in product(choices,repeat=2):
    arcs=choices[p]|{(b,a) for a,b in choices[q]}
    all_signs=all(strongly({(i,j) for i,j in arcs if i%2==j%2==z},V[z::2]) for z in range(2))
    if not strongly(arcs,V):confined.append((p,q))
    stats[(p in ok and q in ok,all_signs)]+=1
    if p in ok and q in ok:
        forks[tuple((0,i) in arcs and (i,5) in arcs for i in (4,1))]+=1
check(len(confined)==4 and all(p not in ok and q not in ok for p,q in confined),
      'all four common-cut schedules fail the equal-degree condition in both slots')
check(stats=={(True,True):325,(True,False):116,(False,True):116,(False,False):68},
      '441 balanced pairs and 441 two-way layer pairs overlap on exactly 325')
check(forks=={(True,True):289,(True,False):68,(False,True):68,(False,False):16},
      'balanced pairs allow 289 both, 68 each single and 16 neither')

