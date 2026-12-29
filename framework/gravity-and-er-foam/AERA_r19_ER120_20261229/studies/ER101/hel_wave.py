"""ER101. The admitted graph equation on a conditional eight-site domain.
The variable k_ij is GraphSpeed**2 * W_ij. No choice of either factor.
Checks use the induced site response to a symbolic difference in one entry.
The basis column denotes division by that nonzero difference, not a physical
source or an assertion that the input lies in an actual Helicon sector.
Python 3.10+, SymPy.
"""
from itertools import combinations,product
import sympy as s

def check(ok,txt):
    if not ok:raise AssertionError(txt)
    print("PASS",txt)
def eq(x,y):
    return s.cancel(x-y)==0
def mat_eq(A,B):
    return all(eq(x,0) for x in A-B)
def step(K):
    return 2*s.eye(8)-s.diag(*(K*s.ones(8,1)))+K
def word(K):
    M=step(K)
    R=[s.zeros(8,1),s.eye(8)[:,0]]
    for _ in range(3):
        R.append((M*R[-1]-R[-2]).applyfunc(s.expand))
    return R[2:]

V=range(8)
edges=[(a,b) for a,b in combinations(V,2) if (a^b).bit_count()==1]
K=s.zeros(8)
for a,b in edges:
    K[a,b]=K[b,a]=s.Symbol('k_%d%d'%(a,b), nonnegative=True)
one,two,three=word(K)
check(eq(one[5],0) and eq(two[5],K[0,4]*K[4,5]+K[0,1]*K[1,5]),
      'first arrival 000 to 101 is the sum of the two exact products')
check(all(eq(one[i],K[i,0]) for i in V if i!=0),'only registered neighbors respond on the first update')
# Every support tests the logical statement, without encoding absent edges as fitted weights.
counts=[0,0,0]
for bit in product(range(2),repeat=len(edges)):
    A={e for e,d in zip(edges,bit) if d}
    via=[i for i in V if (0,i) in A and (i,5) in A]
    via_terms=int({(0,4),(4,5)}<=A)+int({(0,1),(1,5)}<=A)
    if len(via)!=via_terms:raise AssertionError((A,via))
    counts[len(via)]+=1
check(counts==[2304,1536,256],'all 4096 masks: 2304 with neither product, 1536 with one, 256 with both')

a,b,e,o=s.symbols('a b e o',positive=True)
G=s.zeros(8)
for i,j in edges:
    t=(e if (i//2).bit_count()%2==0 else o) if i^j==1 else (a if i%2==0 else b)
    G[i,j]=G[j,i]=t
one,two,three=word(G)
U=2-2*a-e
B=2-2*a-o
check(eq(one[0],U) and eq(two[6],2*a**2) and eq(three[6],2*a**2*(2*U+B)) and eq(two[5],a*o+e*b),
      'four occupied-site readings from the homogeneous wave recurrence')
def inverse(r,t,v,z):
    """r=first at 000, t=second at 110, v=third at 110, z=second at 101.
    Algebraic candidate only, check signs, prerequisites and all residuals.
    Strictly positive, exact SymPy data on the declared symmetric family.
    """
    aa=s.sqrt(t/2)
    ee=2-r-2*aa
    oo=s.cancel(2-2*aa-(v/t-2*r))
    bb=s.cancel((z-aa*oo)/ee)
    return aa,bb,ee,oo
rec=inverse(one[0],two[6],three[6],two[5])
check(all(eq(v,w) for v,w in zip(rec,(a,b,e,o))),'all four independent effective weights recovered with positive square root')
check(eq(two[5].subs(a,0),e*b) and eq(two[5].subs(e,0),a*o),'when one first edge vanishes the remaining product alone controls the target')
# Signed occupied contrasts, with entries ordered by the corresponding vertical pairs.
u=[0,6,5,3]
f=[4,2,1,7]
C=G.extract(u,f)
D=s.diag(*list((G*s.ones(8,1)).extract(u,[0])))
J=s.ones(2,2)
check(C==(a*J).row_join(e*s.eye(2)).col_join((o*s.eye(2)).row_join(b*J)),
      'occupied to background block has the stated horizontal and vertical entries')
check(eq(C.det(),e*o*(e*o-4*a*b)),'possible background cancellation requires a singular coupling block')
A,L=s.symbols('A L')
contrast=s.Matrix([A,A,L,L])
check(mat_eq(C.T*contrast,s.Matrix([2*a*A+o*L]*2+[e*A+2*b*L]*2)),
      'forcing a zero background requires the two amplitude balances')
check(eq((4*a*b-e*o).subs(o,2*a+e-2*b),(2*a+e)*(2*b-e)),
      'equal degree and cancellation force both weight relations')
q=s.Matrix([1,1,-1,-1])
rule={e:2*b,o:2*a}
check(C.T.subs(rule)*q==s.zeros(4,1) and mat_eq(D.subs(rule)*q,2*(a+b)*q),
      'signed contrast is an exact occupied-only eigenvector on the exceptional family')
check((C.subs(rule)).rank()==3 and eq(two[5].subs(rule),2*(a**2+b**2)),
      'the exceptional mode is unique up to scale while both structural response products stay positive')

