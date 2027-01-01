"""Exact checks of the paired historical law and the orientation exclusion.
Python 3 with SymPy and NumPy, run with -I -B. No files or network needed.
"""
from itertools import product
import numpy as np
import sympy as sy

# Full affinity update on a 2 x 2 x 2 cube, all 256 subsets.
# Include a second check of all 4^3 periodic singletons and adjacent doublets.
# Use integer 4*a with intra-pair r = 1/2 as in Science 01.
# kappa=1/h is the derived upper bound in the example, not a physical choice.
def checks(n):
    coords = list(product(range(n), repeat=3))
    N = len(coords)
    parity = np.array([(-1)**sum(p) for p in coords], dtype=np.int64)
    G = np.zeros((N,N), dtype=np.int64)
    for i,p in enumerate(coords):
        for k,sgn in product(range(3),[-1,1]):
            q = list(p)
            q[k] = (q[k]+sgn)%n
            G[i,coords.index(tuple(q))]=1
    degree = int(sum(G[0]))
    assert np.all(G.sum(axis=1)==degree)
    assert np.all((parity[:,None]+parity[None,:])*G==0)
    h = degree+1
    # With beta=1/2, rho=d/(2h). Keep thresholds symbolic d < S_c/delta < h.
    assert (h+degree)*degree < 2*h*h
    layer = np.array([1,-1], dtype=np.int64)
    adj = np.kron(G,np.ones((2,2),dtype=np.int64))+np.kron(np.eye(N,dtype=np.int64),np.array([[0,1],[1,0]]))
    cos2 = np.kron(G, np.outer(layer,layer)) # twice cosine on each admitted edge
    W = adj*(2+cos2)
    lift = np.kron(np.eye(N,dtype=np.int64),np.ones((2,1),dtype=np.int64))
    assert np.array_equal(W @ lift, lift @ (4*G+2*np.eye(N,dtype=np.int64)))
    def cuts():
        if n==2:
            for mask in product(range(2),repeat=N):
                yield np.array(mask,dtype=np.int64)
        else:
            yield from np.eye(N,dtype=np.int64)
            for i,j in zip(*np.nonzero(np.triu(G))):
                z=np.zeros(N,dtype=np.int64)
                z[i]=z[j]=1
                yield z
    # Exact integer stresses from site differences before reduction.
    count=0
    observed=set()
    for U in cuts():
        count+=1
        observed.add(tuple(int(U[i]^U[j]) for i,j in zip(*np.nonzero(np.triu(G)))))
        x=U*parity
        C=np.kron(x,layer)
        stress4=(W*np.abs(C[:,None]-C[None,:])).sum(axis=1)
        k=G@U
        assert np.array_equal(stress4, np.repeat(np.where(U,4*h+2*k,4*k),2))
        assert np.array_equal((stress4>4*degree).astype(int),U.repeat(2))
        assert np.all(stress4[U.repeat(2)>0]>=4*h)
        c=1-2*(stress4>4*degree).astype(int)
        Wnew=adj*(2+cos2*np.outer(c,c))
        p=np.arange(2*N)^U.repeat(2)
        assert np.array_equal(Wnew,W[p][:,p])
        assert np.array_equal(Wnew@lift,W@lift)
        # Independent finite-step check. Scale C^+ by 4h.
        Cp=4*h*C+(W @ C)-W.sum(axis=1)*C
        assert np.array_equal(Cp, np.kron(2*(G @ x),layer))
        assert np.max(abs(Cp))<=2*degree
        S2=(Wnew*np.abs(Cp[:,None]-Cp[None,:])).sum(axis=1)
        assert np.max(S2)<=4*2*degree*(h+degree)
        assert np.max(S2)<16*h*h
    if n==2:
        assert len(observed)==1<<(N-1)
    # The stacked difference matrices on the difference amplitudes have full rank.
    # Capturing every center as an exact unit row avoids floating point ranks.
    rows=set()
    for i in range(N):
        z=np.ones(N,dtype=np.int64)
        z[i]=-1
        diff=G*(1-np.outer(z,z))//2
        for j in np.flatnonzero(G[i]):
            rows.add(tuple(diff[j]))
        for j in np.flatnonzero(G[i]):
            H=np.ones(N,dtype=np.int64)
            H[j]=-1
            z2=z*H
            pair=G*(1-np.outer(z2,z2))//2
            recovered=(diff+G*(1-np.outer(H,H))//2-pair)
            assert recovered[i,j]==2 and recovered[j,i]==2 and np.count_nonzero(recovered)==2
    assert len(rows)==N and rows==set(map(tuple,np.eye(N,dtype=np.int64)))
    print(f'{N} pairs, degree {degree}, {count} initial subsets, positive common space {N-1}.')
checks(2)
checks(4)
# Symbolic threshold scope and the shared-direction multiplier.
d,k=sy.symbols('d k',positive=True)
h=d+1
rho=1-k*(h-d/2)
assert sy.simplify((h+d)*rho.subs(k,1/h)-h+(3*d+2)/(2*h))==0
assert sy.solve(((h+d)*rho-h).subs(d,6),k)==[sy.Rational(3,26)]
s,x,y=sy.symbols('s x y',real=True)
assert sy.expand((1-k*x)**2-(2-s*s*x)*(1-k*x)+1-k*k*x*x-s*s*x*(1-k*x))==0
# Cauchy identity used in the site-flip count.
w=sy.symbols('w:4',positive=True)
g=sy.symbols('g:4',nonnegative=True)
lhs=sum(w)*sum(a*b*b for a,b in zip(w,g))-sum(a*b for a,b in zip(w,g))**2
rhs=sum(w[i]*w[j]*(g[i]-g[j])**2 for i in range(4) for j in range(i))
assert sy.expand(lhs-rhs)==0
print('Flip-count stress inequality, torus interval and distinct update polynomials checked.')
def skew(v):
    a,b,c=v
    return sy.Matrix([[0,-c,b],[c,0,-a],[-b,a,0]])
v=sy.Matrix(sy.symbols('v0:3',real=True))
b=sy.symbols('b',real=True)
B=b*sy.eye(3)+skew(v)
assert sy.expand(B.det()-b*(b*b+v.dot(v)))==0
J=[skew(sy.eye(3)[:,i]) for i in range(3)]
assert J[0]*J[1]-J[1]*J[0]==J[2]
X=sy.Matrix(3,3,sy.symbols('t:9'))
m=sy.Matrix.vstack(*( (j*X-X*j).reshape(9,1) for j in J)).jacobian(list(X))
assert m.rank()==8 and m.nullspace()[0]==sy.eye(3).reshape(9,1)
print('Variable-profile curvature determinant and scalar commutant checked.')
