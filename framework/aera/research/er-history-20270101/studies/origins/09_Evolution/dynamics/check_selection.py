"""Offline exact checks. Parameters in finite test cases are diagnostics only."""
from fractions import Fraction as F
from itertools import product, combinations
import sympy as s

# Q 66199-66239. Enumerate parallel, antiparallel and orthogonal three-site cases.
def step(edges,C,signs,k,threshold):
    n=len(C)
    def affinities(z):
        return {(i,j):F(1+z[i]*z[j]*c,2) for i,j,c in edges}
    def degree(W):
        return [sum(v for ij,v in W.items() if i in ij) for i in range(n)]
    W=affinities(signs)
    deg=degree(W)
    if k*max(deg)>1:
        return None
    S=[F(0)]*n
    Y=list(C)
    for (i,j),weight in W.items():
        f=weight*(C[j]-C[i])
        Y[i]+=k*f
        Y[j]-=k*f
        S[i]+=abs(f)
        S[j]+=abs(f)
    new=tuple((-z if stress>threshold else z) for z,stress in zip(signs,S))
    Wnew=affinities(new)
    assert sum(Y)==sum(C)
    left=sum(x*x-y*y for x,y in zip(C,Y))
    right=sum((1-k*d)*(x-y)**2 for d,x,y in zip(deg,C,Y))
    for (i,j),weight in W.items():
        right+=k*weight*((C[i]-Y[j])**2+(C[j]-Y[i])**2)
    assert left==right>=0
    if not left and k*max(degree(Wnew))<=1:
        assert W==Wnew
    return tuple(Y),new,W,Wnew,S,left

count=saturated=0
for cos in product([-1,0,1],repeat=3):
    edges=[(i,j,c) for (i,j),c in zip(combinations(range(3),2),cos)]
    for k,C,threshold in product([F(1,2),F(2,3),F(1),F(2)],product([0,1,2],repeat=3),[0,1]):
        # Signs are absorbed into the chosen cosine data.
        result=step(edges,C,(1,1,1),k,threshold)
        if result is None:
            continue
        Y,signs,W,Wnew,S,loss=result
        count+=1
        if not loss and Y!=C and W==Wnew:
            saturated+=1
assert saturated>0
print('Exact variance and simultaneous flips:',count,'steps,',saturated,'nonconstant equality cases with fixed affinity')

# Six vertices, no prescribed sequence. All measurements are rational.
k=F(1,3)
r=1-k/2
edges=[(0,1,1),(0,2,0),(1,2,0),(0,3,0),(0,4,0),(0,5,0)]
z=(-3,1,2)
D=F(sum(map(abs,z)),2)
for start,stop in product([0,1],[0,1,2,7,12,None]):
    C=(3,3,3,0,4,5)
    signs=(1,2*start-1,1,1,1,1)
    threshold=D*r**stop if stop is not None else F(0)
    for n in range(19):
        Y,new,W,Wnew,S,loss=step(edges,C,signs,k,threshold)
        assert C==(3,3,3)+tuple(3+r**n*x for x in z)
        assert S[0]==D*r**n and S[1]==S[2]==0
        assert W[0,1]==(start+(n if stop is None else min(n,stop)))%2
        assert Wnew[0,1]==(start+((n+1) if stop is None else min(n+1,stop)))%2
        assert all(v==F(1,2) for key,v in W.items() if key!=(0,1))
        assert all(v==F(1,2) for key,v in Wnew.items() if key!=(0,1))
        C,signs=Y,new
print('Autonomous six-site histories: 12 exact cases, including threshold equality and zero threshold')

w,c=s.symbols('w c',positive=True)
for m in range(2,7):
    n=3+m
    e=s.eye(n)
    b=e[:,0]-e[:,1]
    H=s.Matrix.hstack(*[e[:,j]-e[:,3] for j in range(4,n)])
    for bit in (0,1):
        A=s.zeros(n)
        for i,j in [(0,2),(1,2)]+[(0,j) for j in range(3,n)]:
            A[i,j]=A[j,i]=s.S.Half
        A[0,1]=A[1,0]=bit
        D=s.diag(*list(A*s.ones(n,1)))
        L=D-A
        assert w*L*H==w*H/2
        assert D.inv()*L*H==H
        K=s.Matrix.vstack(*(b.T*L**t for t in range(n)))
        assert n-K.rank()==m and K*H==s.zeros(n,m-1)
        assert K*s.ones(n,1)==s.zeros(n,1)
T=s.Matrix([[2-c*c*w/2,-1],[1,0]])
assert T.det()==1 and T.trace()==2-c*c*w/2
print('Two invariant ordinary and normalized eigenvectors for three leaves. Maximal common dimensions checked for 2 to 6 leaves.')

a,d,u,v=s.symbols('a d u v',positive=True)
h=s.symbols('h')
p=(a+h*u)/(a+h*u+d-h*v)
assert s.simplify(s.diff(p,h).subs(h,0)-(d*u+a*v)/(a+d)**2)==0
# Protection and monotone occupancy. Correlated flips on an entire matching
# can preserve the operator on a field even with nonzero endpoint drops.
# Each marginal monotone in the same direction then forces zero derivative.
def lap4(pair):
    I=s.eye(4)
    return sum(((I[:,i]-I[:,j])*(I[:,i]-I[:,j]).T for i,j in pair),s.zeros(4))
U=lap4([(0,2),(1,3)])
V=lap4([(0,3),(1,2)])
f=s.Matrix([1,1,-1,-1])
assert U*f==V*f and U*f!=s.zeros(4,1)
assert s.diff((p*U+(1-p)*V)*f,h)==s.zeros(4,1)
assert s.simplify(s.diff(1-p,h).subs(h,0)+(d*u+a*v)/(a+d)**2)==0
print('Monotone rate derivative, plus a coordinated matching illustrating the opposite-sign exception')
# Classify all 16 binary arrays without relying on a switching ansatz.
Q=s.Matrix([[1,0],[1,0],[0,1],[0,1]])
counts={}
for mask in product(range(2),repeat=4):
    B=s.Matrix(2,2,mask)
    A=s.zeros(2).row_join(B).col_join(B.T.row_join(s.zeros(2)))
    L=s.diag(*list(A*s.ones(4,1)))-A
    for degree in range(3):
        if L*Q==Q*degree*s.Matrix([[1,-1],[-1,1]]):
            counts.setdefault(degree,[]).append(tuple(B))
assert {k:len(v) for k,v in counts.items()}=={0:1,1:2,2:1}
assert set(counts[1])=={(1,0,0,1),(0,1,1,0)}
G=s.Matrix([[-d,d],[a,-a]])  # D to X closes each diagonal.
for mask,opening,closing in [(s.Matrix([1,0]),a,d),(s.Matrix([0,1]),d,a)]:
    assert G*mask==opening*(s.ones(2,1)-mask)-closing*mask
assert s.simplify(2*w*w*(a/(a+d)-d/(a+d))-2*w*w*(a-d)/(a+d))==0
print('All 16 cross-cell arrays classified. Both matchings and their complementary generator tested.')

# Sign-preserving cell updates give only cuts on the cell graph.
cuts=set()
for flags in product((0,1),repeat=4):
    cuts.add(tuple(flags[i]^flags[(i+1)%4] for i in range(4)))
assert cuts=={mask for mask in product((0,1),repeat=4) if sum(mask)%2==0}
edges=[(i,j,1) for i in range(2) for j in range(2,6)]
C=(1,1,2,2,0,0)
signs=(1,-1)*3
for n in range(10):
    Y,new,W,Wnew,S,loss=step(edges,C,signs,F(1,2),F(1,4))
    assert all(new[i]==-new[i+1] for i in (0,2,4))
    assert all((W[e]!=Wnew[e])==(n==2) for e in W)
    assert S==[2*F(1,2)**n]*2+[F(1,2)**n]*4
    C,signs=Y,new
assert s.Matrix([[2,-1,-1],[-1,1,0],[-1,0,1]]).eigenvals()=={0:1,1:1,3:1}
print('Cycle criterion and exact stress-selected two-bond exchange at depth two passed')
