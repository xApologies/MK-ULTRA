"""Independent tree recursion check. NumPy, double precision. All powers of signed coupling stripped."""
import numpy as np
D=np.diag([-1.,1.,1.,1.])
def sub(S):
    a=S
    while a:
        yield a
        a=(a-1)&S
def tree(pk,hs,scalar,m):
    # all signed momenta. Last, outgoing scalar is the amputated root.
    allmask=2**len(pk)-1
    P={i:sum((D@pk[j] for j in range(len(pk)) if i&(1<<j)),np.zeros(4)) for i in range(allmask+1)}
    # Pure gravity currents. H covariant, G inverse, B first kind and A second kind Christoffels / i.
    H={};G={0:D};A={};B={}
    for s in range(1,allmask+1):
        v=P[s]
        G[s]=np.zeros((4,4))
        if s & (s-1)==0:
            H[s]=hs[s.bit_length()-1]
        else:
            # omit G_s and H_s. Both enter only the linear wave term at this order.
            C=sum((np.einsum('ab,bij->aij',G[a],B[s^a]) for a in sub(s) if a!=s),np.zeros((4,4,4)))
            R=-np.einsum('a,aij->ij',v,C)+np.einsum('j,aia->ij',v,C)
            for a in sub(s):
                if a==s: continue
                R+=np.einsum('ajb,bia->ij',A[a],A[s^a])-np.einsum('aab,bji->ij',A[a],A[s^a])
            H[s]=-2*R/(v@D@v)
            assert np.linalg.norm(v@D@(H[s]-D*np.trace(D@H[s])/2))<1e-7*(1+np.linalg.norm(H[s]))
        G[s]=-sum(D@H[a]@G[s^a] for a in sub(s))
        B[s]=(np.einsum('i,aj->aij',v,H[s])+np.einsum('j,ai->aij',v,H[s])-np.einsum('a,ij->aij',v,H[s]))/2
        A[s]=sum(np.einsum('ab,bij->aij',G[s^a],B[a]) for a in sub(s))
    # First order in the scalar field suffices for exactly two external scalars.
    phi={0:1.}
    for s in range(1,allmask+1):
        y=0.
        for a in sub(s):
            v=P[s^a]+D@scalar
            y-= (v@G[a]@v)*phi[s^a]
            for c in sub(a):
                y+=np.einsum('ij,kij,k',G[a^c],A[c],v)*phi[s^a]
        if s==allmask:
            return y
        v=P[s]+D@scalar
        phi[s]=y/(v@D@v+m*m)
def pol(a,b,cross=False):
    return (np.outer(a,b)+np.outer(b,a) if cross else np.outer(a,a)-np.outer(b,b))/np.sqrt(2.)
def process(t,pure=False,m=3.):
    b=2.
    E=np.hypot(b,m)
    Z=0.5
    co,si=(1-Z**2)/(1+Z**2),2*Z/(1+Z**2)
    time,x,y,z=np.eye(4)
    scalar=E*time-b*x
    K=b*(time+x)
    Erest=np.sqrt((E+b)**2-2*t*(E+b))
    bs=(Erest**2-m*m)/(2*Erest)
    boost=np.eye(4)
    boost[0,0]=boost[3,3]=(E+b-t)/Erest
    boost[0,3]=boost[3,0]=-t/Erest
    L=boost@(bs*(time+co*x+si*y))
    f=pol(y,z)
    g=D@boost@pol(co*y-si*x,z)@boost.T@D
    pk=[-K,L]
    hs=[f,g]
    if t:
        pk.append(t*(time+z))
        hs.append(pol(x,y,True) if not pure else np.outer(D@(time+z),x)+np.outer(x,D@(time+z)))
    q=scalar-sum(pk)
    assert abs(q@D@q+m*m)<1e-10
    ampl=tree(pk,hs,-scalar,m)
    r=m*m*Z*Z/(E+b)**2
    expected=(E+b)**2*(1+r*r)/(4*Z*Z*(1+r))
    soft=-b*(1+b/E)*2*si*co/(2*np.sqrt(2))
    return ampl,expected,soft
if __name__=='__main__':
    h,expected,soft=process(0.)
    assert abs(h-expected)<1e-10
    print('hard ++',h,'  soft coefficient',soft)
    print('emitted energy   t M5/M4        absolute error      |t M5 gauge/M4|')
    prev=np.inf
    for t in [1e-1,1e-2,1e-3,1e-4,1e-5]:
        a=t*process(t)[0]/h
        e=abs(a-soft)
        gauge=abs(t*process(t,True)[0]/h)
        print(f'{t:10g}       {a: .10f}      {e:.5g}         {gauge:.5g}')
        assert e<prev/5 and e<3*t and gauge<1e-7
        prev=e
    print("Massless phase selected in the common action. Couplings stripped as above.")
    h,expected,soft=process(0.,m=0.)
    assert abs(h-expected)<1e-10 and abs(h-16)<1.e-10
    assert abs(soft+1.92/np.sqrt(2))<1.e-12
    print('hard ++',h,'  soft coefficient',soft)
    print('emitted energy   t M5/M4        absolute error      |t M5 gauge/M4|')
    for t in [1e-1,1e-2,1e-3,1e-4,1e-5]:
        ratio=t*process(t,m=0.)[0]/h
        gauge=abs(t*process(t,True,m=0.)[0]/h)
        print(f'{t:10g}       {ratio: .10f}      {abs(ratio-soft):.5g}         {gauge:.5g}')
        assert abs(ratio-soft)<3*t and gauge<1.e-7
