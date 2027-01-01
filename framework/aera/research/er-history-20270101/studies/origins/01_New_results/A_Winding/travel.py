"""Numerical cross-check of the conditional long-wave trial, plus an exact low-degree TT test.
Run next to winding.py. No external files or arbitrary physical speed required.
"""
from winding import B,r,P,T,dyad,edges,s
import numpy as np, itertools as it
if not __debug__:raise RuntimeError('Enable assertions')
def tt_spaces():
    x=s.Matrix(s.symbols('x y z'))
    for d in range(4):
        powers=[s.prod(x[i] for i in p) for p in it.combinations_with_replacement(range(3),d)]
        blocks=[]
        for b in range(5):
            v=[s.Integer(i==b) for i in range(5)]
            a,c,e,f,g=v
            M=s.Matrix([[a,c,e],[c,f,g],[e,g,-a-f]])
            blocks += [m*M*x for m in powers]
        coefficients={}
        for j,vec in enumerate(blocks):
            for i,v in enumerate(vec):
                for k,val in s.Poly(v,*x).terms():
                    coefficients.setdefault((i,k),[0]*len(blocks))[j]=val
        dim=len(blocks)-s.Matrix(list(coefficients.values())).rank()
        print('degree',d,'TT symbol nullity',dim)
        assert dim==[0,0,0,5][d]
tt_spaces()
D=np.array(B[1:,:],float)
d=np.eye(33)[:,[31,32,0]]
R=np.array(P,float)@d
def power(A,p):
    l,V=np.linalg.eigh(A);assert np.all(l>0)
    return (V*l**p)@V.T
def cone(w):
    assert np.min(w)>0
    b=D*w
    rem=d-D.T@np.linalg.solve(b@D.T,b@d)
    return rem.T@(w[:,None]*rem)
def flat(A):return A[(0,1,0,0,1,2),(0,1,1,2,2,2)]
C=R.T@R
isq=power(C,-.5); sq=power(C,.5)
M=np.array(T,float)
A=np.array(T*dyad(r.row_join(P[:,0])),float).T
J=A.T@np.linalg.inv(A@A.T)
def metric(w):
    c=isq@cone(w)@isq
    return np.linalg.det(c)**(1/3)*np.linalg.inv(c)
def memory(H):
    q=-J@flat(sq@H@sq)
    return q-q.mean()
def screen(x):
    x=x/np.linalg.norm(x)
    # Hopf pair with the source sign, including the second pole.
    if x[2]<-0.999999999:
        a,b=0.,1.
    else:
        a=np.sqrt((1+x[2])/2)
        b=(x[0]-1j*x[1])/(2*a)
    m=np.array([b*b-a*a,1j*(b*b+a*a),2*a*b])
    Q=np.outer(m,m)/np.sqrt(2)
    U=np.array([Q.real,-Q.imag])
    assert np.linalg.norm(U@x)<1.e-11 and np.linalg.norm(np.trace(U,axis1=1,axis2=2))<1.e-11
    assert np.allclose(np.einsum('aij,bij->ab',U,U),np.eye(2))
    return U
def acoustic(k):
    G=np.array(B*B.T,complex)
    for (i,j),t in zip(edges,d@k):
        G[i,j]=-np.exp(1j*t);G[j,i]=G[i,j].conjugate()
    l,V=np.linalg.eigh(G)
    return l[0],V[:,0],G
errors=[];grads=[]
for direction in [[1,0,0],[0,1,0],[0,0,1],[0,0,-1],[1,2,3],[-2,3,1],[2,3,-4]]:
    n=np.array(direction,float)/np.linalg.norm(direction)
    U=screen(n)
    for H in U:
        p=memory(H);w=M.T@p
        assert abs(p.sum())<1.e-10
        eps=1.e-5
        yp,ym=metric(1+eps*w),metric(1-eps*w)
        delta=(yp-ym)/(2*eps)
        errors.append(np.linalg.norm(delta-H))
        assert np.linalg.norm(delta-H)<2.e-7
        assert abs(np.linalg.det(yp)-1)<1.e-11
    # For each k the unit cell eigenvector is the same on both internal channels.
    # Check the spatial eigenproblem. This leaves the physical c_A and clock free.
    v=[]
    for t in [.08,.04,.02]:
        k=t*isq@n
        lam,q,G=acoustic(k)
        assert lam>0 and abs(q.mean())>0.15
        for H in U:
            wave=np.outer(q,H.ravel())
            grads.append(np.linalg.norm(G@wave-lam*wave))
        v.append(abs(24*lam/t**2-1))
    assert v[2]<v[0]*.09 and v[2]<1.e-4
    print('unit axis',direction,'cone errors',*[format(x,'.4g') for x in v])
assert max(grads)<1.e-11
print('14 shape directions. Maximum centered derivative error',format(max(errors),'.3g'))
print('spatial eigenmode residual < 1e-11. Both polarizations use the same branch.')
