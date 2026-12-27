"""Science 01, 2026-12-26. Python 3.11+, NumPy. Run from the kit root.
No archived programs loaded. Files are created exclusively to protect saved runs."""
import os
os.environ.update(OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OMP_NUM_THREADS="1")
import numpy as np
import csv,sys,hashlib,json,itertools
from pathlib import Path
if not __debug__ or len(sys.argv)!=2: raise ValueError("check.py NEW_OUTPUT_DIRECTORY, assertions enabled")
out=Path(sys.argv[1]); out.mkdir(exist_ok=True,parents=True)
def save(name, data):
    with (out/(name+'.json')).open('x',encoding='utf8',newline='\n') as f:
        json.dump(data,f,indent=2,allow_nan=False,default=lambda x:x.item())
        f.write('\n')
def table(name,rows):
    with (out/(name+'.tsv')).open('x',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(rows)
def test(x,y=0,tol=2e-12):
    err=float(np.max(abs(np.asarray(x)-y)))
    assert err<=tol, (err,tol)
    return err
norm=np.linalg.norm
def trace_radius(x):return (abs(x)+np.sqrt(x*x-4))/2 if abs(x)>2 else 1.
def T(a):return np.array([[a,-1.],[1.,0.]])
def period(a,b,word):
    f=np.eye(2)
    for letter in word:f=T(a if letter=='A' else b)@f
    return f
def kernels():
    rows=[]
    for p in (1.,.25,2/3):
        a=0.;pr=cur=1.;path=[]
        for n in range(5):
            path.append((a,cur))
            pr,cur=cur,2*cur-pr-.5*a*cur
            a=np.clip(a+p*(1-a)-(1/3 if p==2/3 else p)*a,0.,1.)
        test(path[2][1],1-.5*p)
        rows.append(dict(opening=p,activation_amplitude=path))
    for rho in (0.,.5):
        Q=sum(rate*(np.eye(4)[np.arange(4)^mask]-np.eye(4)) for mask,rate in [(1,1-rho),(2,1-rho),(3,rho)])
        d,v=np.linalg.eigh(Q)
        P=(v*np.exp(d))@v.T
        test(P.sum(0),1);assert P.min()>0
        f=np.array([1.,-1.,-1.,1.])
        test(P@f,np.exp(-4*(1-rho))*f)
        test(P[0,1]+P[0,3],(1-np.exp(-2))/2)
        rows.append(dict(rho=rho,lag=1,Q=Q.tolist(),kernel=P.tolist(),parity_correlation=f@P@f/4))
    save('selector',rows)
# offset generator uses only one orientation of each bond
def offsets(st):
    eye=np.eye(3,dtype=int)
    for i,x in enumerate(eye):
        yield x,1/3 if st==18 else 1.
        if st==12:yield 2*x,.2
        if st==18:
            for y in eye[:i]:
                for sign in (1,-1):yield x+sign*y,1/6
def symbol(k,st):
    y=np.sin(k/2)**2
    z=4*y.sum(axis=0)
    if st==12:z+=.8*(np.sin(k)**2).sum(axis=0)
    if st==18:z-=8/3*(y[0]*y[1]+y[0]*y[2]+y[1]*y[2])
    return z
degree={6:6.,12:7.2,18:4.}
# Array order: layer, x, y, z, optional channel. Accumulate equal/opposite
# endpoint flux once per undirected microscopic edge, independent of Fourier model.
def lap(x,st,letter,eps=0.):
    z=.5*(x-x[::-1])
    for d,w in offsets(st):
        inds=tuple(i+1 for i in np.flatnonzero(d))
        steps=tuple(d[d!=0])
        other=np.roll(x,steps,axis=inds)
        r=1 if letter=='A' else .5
        f=w*r*(x-other)
        z+=f-np.roll(f,tuple(-u for u in steps),axis=inds)
        if letter=='B':
            f=.5*w*(x-other[::-1])
            z+=f-np.roll(f[::-1],tuple(-u for u in steps),axis=inds)
    if eps:
        i=(slice(None),0,0,0);j=(slice(None),1,0,0)
        f=eps*np.array([1,-1])*(x[i]-x[j])
        z[i]+=f;z[j]-=f
    return z
def uv(x):return np.array([(x[0]+x[1])/2,(x[0]-x[1])/2])
def layers(u,v):return np.array([u+v,u-v])
def series(x,y,word,st=18,s=.5,eps=0):
    for c in word:
        y,x=x,2*x-y-s*s*lap(x,st,c,eps)
        yield x
def basics():
    rows=[]
    for N,s,m in [(48,.6,3),(48,.6,6),(32,.52,3)]:
        k=2*np.pi*m/N;lam=4*np.sin(k/2)**2+.8*np.sin(k)**2
        theta=np.arccos(1-.5*s*s*lam)
        shifts=[np.arange(N), (np.arange(N)+1)%N, (np.arange(N)+2)%N]
        L=np.zeros((N,N))
        for j,w in zip(shifts[1:],(1.,.2)):
            h=np.eye(N)-np.eye(N)[j]; L+=w*h.T@h
        y=np.cos(k*shifts[0]);x=y-.5*s*s*L@y;f=[1.]
        for t in range(500):
            f.append(x[0]);x,y=2*x-y-s*s*L@x,x
        test(f,np.cos(np.arange(501)*theta),1e-12)
        f=np.array(f);measured=np.arccos((f[:-2]+f[2:])@f[1:-1]/(2*(f[1:-1]@f[1:-1])))
        test(measured,theta,1e-12)
        rows.append(dict(N=N,s=s,m=m,lam=lam,phase=theta,measured=measured))
    ratio=rows[1]['measured']/(2*rows[0]['measured'])
    assert ratio<.99
    toy=[]
    for d in ([1,0,0],[1,1,1],[1,2,3]):
        n=np.array(d)/norm(d);s=.5;q=.05*n
        angle=lambda v:2*np.arcsin(.5*s*np.sqrt(symbol(v,6)))
        fd=(angle(q+1e-6*n)-angle(q-1e-6*n))/(2e-6*s)
        radial=s*np.dot(np.sin(q),n)/np.sin(angle(q))
        test(fd,radial,3e-9)
        quartic=sum(n**4)-s*s
        test(radial,1-.05**2*quartic/8,1e-6)
        k=200*np.pi/299792458.
        toy.append(dict(direction=d,radial=radial,fd=fd,illustrative_m=np.sqrt(24e-15/quartic)/k,illustrative_deficit=(1.616255e-35*k)**2*quartic/8))
    # Corner x=4 on an even 3D six-neighbor lattice, and above it on both axial grids
    edge=[]
    for st,s in [(6,1/np.sqrt(3)),(6,.6),(12,.6),(12,.52)]:
        mode=(-1.)**np.indices((8,)*3).sum(0)
        a=-2. if s==1/np.sqrt(3) else 2-12*s*s
        u=layers(mode,0*mode)
        vals=np.array([x[0,0,0,0] for x in series(u,0*u,'A'*18,st,s)])
        pred=np.array([np.linalg.matrix_power(T(a),j)[0,0] for j in range(1,19)])
        test((vals-pred)/np.maximum(1,abs(pred)))
        if abs(a+2)<1e-12:test(vals,(-1.)**np.arange(1,19)*np.arange(2,20))
        edge.append(dict(stencil=st,s=s,x=2-a,radius=trace_radius(a),last=vals[-1]))
    save('controls',dict(rings=rows,ratio=ratio,six=toy,corner=edge))
def crossed():
    N=9;shape=(N,)*3;s=.5
    e=np.zeros(shape);e[0,0,0]=1
    k=2*np.pi*np.indices(shape)/N
    rows=[];audit=[];reps={}
    for st in (6,12,18):
        lam=symbol(k,st)
        for letter in 'AB':
            # Full basis by translation symmetry. Independent inverse FFT for cell column.
            col=np.fft.ifftn(lam).real
            defect=max(test(lap(layers(e/2,sign*e/2),st,letter).mean(0),col/2) for sign in (-1,1))
            audit.append(dict(stencil=st,route=letter,max_matrix_defect=defect))
        prev=e;now=e
        mac=[]
        for t in range(12):
            prev,now=now,2*now-prev-s*s*np.fft.ifftn(lam*np.fft.fftn(now)).real
            mac.append(now)
        reps[st]=mac[-1]
        for word in ('AAAA','BBBB','ABAB','AABB'):
            for sign in (-1,1):
                x=layers(e,sign*e);y=layers(e,sign*np.roll(e,1,axis=1))
                old=x.copy()
                P=np.zeros(shape+(2,2));P[...,0,0]=P[...,1,1]=1
                init=np.stack([np.fft.fftn(uv(X)[1]) for X in (x,y)],axis=-1)
                for j,X in enumerate(series(x,y,word*3,st)):
                    u,v=uv(X)
                    alpha=2-s*s*((1+lam) if word[j%4]=='A' else (1+degree[st]))
                    P=np.stack([np.asarray(alpha)[...,None]*P[...,0,:]-P[...,1,:],P[...,0,:]],axis=-2)
                    V=np.fft.ifftn(np.sum(P[...,0,:]*init,axis=-1)).real
                    rows.append(dict(stencil=st,word=word,sign=sign,n=j+1,mean_error=test(u,mac[j]),hidden_error=test(v,V),u_norm=norm(u),v_norm=norm(v),full_two_history_norm=np.hypot(norm(X),norm(old)),u_origin=u[0,0,0],v_origin=v[0,0,0]))
                    old=X
    table('crossed',rows)
    save('defect',dict(matrix=audit,mean_errors=max(r['mean_error'] for r in rows),hidden_errors=max(r['hidden_error'] for r in rows),final_stencil_differences=[norm(reps[a]-reps[b]) for a,b in [(6,18),(6,12),(12,18)]]))
    # Replicate the exact three-channel seeded fixture, including its prior RNG draws.
    g=np.random.default_rng(26122026);g.normal(size=(4096,3));g.permutation(N**3);g.normal(size=(6,128))
    x,y=g.normal(size=(2,N,N,N,2,3)).transpose(0,4,1,2,3,5)
    for X in (x,y):X-=X.mean(axis=(0,1,2,3),keepdims=True)
    u,w=x.mean(0),y.mean(0);records=[]
    for j in range(240):
        z=lap(x,18,'AB'[j%2])
        L=np.fft.ifftn(lam[...,None]*np.fft.fftn(u,axes=(0,1,2)),axes=(0,1,2)).real
        op=test(z.mean(0),L,2e-11)
        x,y=2*x-y-.25*z,x;u,w=2*u-w-.25*L,u
        records.append(dict(n=j+1,operator_error=op,mean_error=test(x.mean(0),u,3e-12),u_rms=np.sqrt(np.mean(u**2)),v_rms=np.sqrt(np.mean(uv(x)[1]**2))))
    table('three_channel',records)
    with open('cache/evidence/model/results/paired_run.csv',encoding='utf8') as f:
        ref=list(csv.DictReader(f))
    test([[r['u_rms'],r['v_rms']] for r in records],np.array([[r['cell_rms'],r['hidden_rms']] for r in ref],float),3e-12)
    leak=[]
    for eps in [0,.05,-.05,.025,-.025]:
        x=layers(e,0*e)
        a,b=[np.array([uv(X) for X in series(x,x,z,eps=eps)]) for z in ('ABA','AAA')]
        D=e-np.roll(e,1,axis=0)
        test(a[0,1],-.25*eps*D)
        target=np.zeros_like(a[:,0]); target[2]=(2/3)*s**6*eps**2*D
        delta=a[:,0]-b[:,0]
        leak.append(dict(eps=eps,i=delta[2,0,0,0],j=delta[2,1,0,0],predicted=target[2,0,0,0],error=test(delta,target)))
    save('leak',leak)



def order():
    rows=[];pows=[]
    for N,m,w,s,reps in [(9,[1,0,0],'ABAB',.5,20),(9,[1,0,0],'AABB',.5,20),(33,[16,16,0],'AB',.5,80),(33,[16,16,0],'AB',.6,80)]:
        q=2*np.pi*np.array(m)/N
        l=symbol(q,18)
        a=2-s*s*(1+l);b=2-5*s*s
        assert min(a,b)>-2 and max(a,b)<2
        F=period(a,b,w)
        tr={'AB':a*b-2,'ABAB':(a*b-2)**2-2,'AABB':(a*b)**2-(a+b)**2+2}[w]
        test(F.trace(),tr);test(np.linalg.det(F),1)
        test(np.trace(T(a)@T(b)@np.linalg.inv(T(a))@np.linalg.inv(T(b))),2+(a-b)**2)
        rad=trace_radius(tr)
        assert (rad>1.1)==(w=='AABB' or s==.6)
        u=np.cos(np.einsum('i,ijkl->jkl',q,np.indices((N,)*3)))
        h=layers(0*u,u);x=h.copy();y=0*x
        # Compute the entire first period matrix from two independent microscopic histories.
        cols=[]
        for x0,xm in [(x,y),(y,x)]:
            last=list(series(x0,xm,w,s=s))
            cols.append([a0[0,0,0,0] for a0 in last[-1:-3:-1]])
        test(np.array(cols).T,F)
        peak=0.
        for j,X in enumerate(series(x,y,w*reps,s=s),1):
            if j%len(w)==0:
                pred=np.linalg.matrix_power(F,j//len(w))[:,0]
                amps=np.array([np.sum(Q*h)/np.sum(h*h) for Q in (X,x)])
                err=test(np.array([X,x])/norm(pred),pred[:,None,None,None,None]*h/norm(pred),2e-10)
                peak=max(peak,err)
                pows.append(dict(N=N,s=s,word=w,n=j,amp=amps[0],previous=amps[1],history_norm=norm(amps),analytic=norm(pred),scaled_error=err,mean_peak=np.max(abs(X.mean(0)))))
            x=X
        rows.append(dict(N=N,m=m,s=s,word=w,lambda_cell=l,a=a,b=b,period=F.tolist(),tr=tr,radius=rad,steps=j,final_norm=norm(amps),max_scaled_error=peak))
    save('period',rows);table('growth',pows)
    # Count all hidden harmonics, including the spatial constant.
    census=[]
    for N in [9,17,33]:
        for st in [6,12,18]:
            l=symbol(2*np.pi*np.indices((N,)*3)/N,st)
            a=2-.25*(1+l);b=2-.25*(1+degree[st])
            for w,t in [('A',a),('B',b+0*a),('AB',a*b-2),('AABB',(a*b)**2-(a+b)**2+2)]:
                census.append(dict(N=N,stencil=st,period=w,trace_min=t.min(),trace_max=t.max(),outside=int((abs(t)>2+1e-12).sum()),near_boundary=int((abs(abs(t)-2)<1e-12).sum()),max_radius=trace_radius(abs(t).max())))
    table('census',census)
    # Finitely search repeated blocks at lower nonzero speeds.
    examples=[]
    for s in (.5,.25,.125,.0625):
        a=2-s*s*(1+4*np.sin(np.pi/9)**2); b=2-5*s*s
        for k in range(1,128):
            P=period(a,b,'A'*k+'B'*k)
            if abs(P.trace())>2.01:break
        assert k<127
        examples.append(dict(s=s,block_size=k,trace=P.trace(),radius=trace_radius(P.trace())))
    save('small_speed',examples)

def moving():
    N=9;e=np.zeros((N,)*3);e[0,0,0]=1.
    lam=symbol(2*np.pi*np.indices(e.shape)/N,18)
    P=(lam>0)&(lam<2)
    delta=np.min(np.sqrt(.25*lam[P]*(1-lam[P]/16)))
    def filt(x,m):return np.fft.ifftn(np.fft.fftn(x)*m).real
    def size(x):return norm(filt(x,P))
    x=layers(e,e);y=layers(np.roll(e,1,1),-e)
    data=[y,x]+list(series(x,y,'AB'*12));rows=[]
    for drift in ('fixed','shift','gain'):
        def C(j,X):
            u=X.mean(axis=0)
            if drift=='shift':return np.roll(u,j//3,0)
            if drift=='gain':return u+.1*np.sin(.7*j)*uv(X)[1]
            return u
        for offset in (0,.1):
            u=[C(j,X) for j,X in enumerate(data)]
            v=[u[0]+offset*e,u[1]-offset*e];r=[]
            for j in range(1,len(data)-1):
                X,Y=data[j],data[j-1];Z=lap(X,18,'AB'[(j-1)%2])
                defect=C(j,Z)-filt(u[j],lam)
                if drift!='gain':test(defect)
                residual=2*(C(j+1,X)-u[j])+(u[j-1]-C(j+1,Y))-.25*(C(j+1,Z)-filt(u[j],lam))
                test(residual,u[j+1]-2*u[j]+u[j-1]+.25*filt(u[j],lam))
                r.append(size(residual))
                v.append(2*v[j]-v[j-1]-.25*filt(v[j],lam))
                m=j+1;bound=lambda k:min(k,1/delta)
                total=bound(m)*size(u[1]-v[1])+bound(m-1)*size(u[0]-v[0])+sum(bound(m-i)*z for i,z in enumerate(r,1))
                err=size(u[m]-v[m])
                assert err<=total+2e-12
                rows.append(dict(model=drift,offset=offset,m=m,delta=delta,instantaneous=norm(defect),projected_residual=r[-1],projected_error=err,bound=total))
            if drift=='shift':assert max(r)>.1
    table('moving',rows)
def work():
    # Direct forcing, changing stiffness and driven zero mode
    X=np.array([.3,.6,-.1]);Y=np.array([.2,.7,.4]);prev=None
    rows=[]
    for j in range(16):
        R=np.array([[1.,-1.,0.],[0.,1.,-1.]])
        A=.25*R.T@np.diag([1.+j%2,.5])@R
        J=np.array([.01,.02*(-1)**j,.03]);Z=2*X-Y-A@X+J
        test(np.sum(Z-2*X+Y),np.sum(J))
        energy=.5*((Z-X)@(Z-X)+X@A@Z)
        if prev is not None:
            source=.5*J@(Z-Y);edge=.5*Y@(A-old)@X
            rows.append(dict(n=j,change=energy-prev,source=source,edge=edge,error=test(energy-prev,source+edge)))
        X,Y,prev,old=Z,X,energy,A
    table('work',rows)



def shell():
    def path(n):
        B=np.diff(np.eye(n),axis=0)
        return .25*B.T@B
    def obs(A,node):
        n=len(A);I=np.eye(n)
        M=np.block([[2*I-A,-I],[I,I*0]])
        O=np.stack([(np.linalg.matrix_power(M,j))[node] for j in range(2*n)])
        x=np.arange(2*n)*.13-.29
        return dict(rank=np.linalg.matrix_rank(O,tol=1e-10),spectrum=np.linalg.svd(O,compute_uv=False).tolist(),
            reconstruction=norm(np.linalg.lstsq(O,O@x,rcond=1e-10)[0]-x))
    ob=[obs(path(3),i) for i in [0,1]]
    assert [a['rank'] for a in ob]==[6,4] and ob[0]['reconstruction']<1e-11 and ob[1]['reconstruction']>.1
    order=[0,6,1,2,3,4,5];A=path(7)[np.ix_(order,order)]
    first=np.array([.2,.5,-.3,.9,.2,-.6,.1])[order]
    second=first+np.array([0,.1,.02,-.06,.03,-.04,0])[order]
    hist=[]
    for variant in ['figure','both_drives','changing']:
        direct=[first,second]
        shell=[first[:2],second[:2]]
        forget=[first[:2],second[:2]]
        blocks=[];sources=[]
        I=np.eye(5)
        for n in range(1,41):
            Astep=A*(.8 if variant=='changing' and n%2 else 1)
            B=2*np.eye(7)-Astep
            J=np.zeros(7) if variant=='figure' else .02*np.sin(np.arange(7)+n)
            direct.append(B@direct[-1]-direct[-2]+J)
            # Propagate independently from the initial hidden pair and past inputs
            # via ordered products. No future port or full-state samples enter.
            H=np.eye(10);memory=np.zeros(10)
            for M,f in zip(blocks[::-1],sources[::-1]):
                memory+=H@f; H=H@M
            b=(H@np.r_[second[2:],first[2:]]+memory)[:5]
            sources.append(np.r_[B[2:,:2]@shell[-1]+J[2:],np.zeros(5)])
            blocks.append(np.block([[B[2:,2:],-I],[I,0*I]]))
            shell.append(B[:2,:2]@shell[-1]-shell[-2]+B[:2,2:]@b+J[:2])
            forget.append(B[:2,:2]@forget[-1]-forget[-2]+J[:2])
            hist.append(dict(case=variant,n=n,initial_term=norm((H@np.r_[second[2:],first[2:]])[:5]),memory=norm(memory[:5]),left=shell[-1][0],right=shell[-1][1],interior_error=test(b,direct[-2][2:]),shell_error=test(shell[-1],direct[-1][:2]),memoryless_error=norm(forget[-1]-direct[-1][:2])))
    table('shell',hist)
    h=A[2:,2:];f=A[:2,2:];g=np.linalg.eigvalsh(h).min()
    def schur(z):
        return A[:2,:2]-np.eye(2)*z-f@np.linalg.solve(h-z*np.eye(5),f.T)
    D=schur(0);test(D@np.ones(2));Ieff=np.eye(2)+f@np.linalg.matrix_power(h,-2)@f.T
    z=.25*g;S=schur(z);G=np.linalg.inv(S);whole=np.linalg.inv(A-z*np.eye(7))
    test(G,whole[:2,:2])
    J=np.arange(7)*.1-.12;rhs=J[:2]-f@np.linalg.solve(h-z*np.eye(5),J[2:])
    test(G@rhs,(whole@J)[:2])
    rem=norm(S-D+z*Ieff,2);bound=z*z*norm(f,2)**2/g**3/(1-z/g)
    assert rem<=bound
    chain=[]
    for ell in [1,.5,.25,.125]:
        p=1.2
        # Finite periodic difference solve at the origin approximates infinite chain
        n=256
        normal=(np.eye(n)-np.roll(np.eye(n),1,axis=0))/ell
        val=np.linalg.solve(normal.T@normal+p*p*np.eye(n),np.eye(n)[0]/ell)[0]
        exact=1/(p*np.sqrt(4+ell**2*p**2));test(val,exact)
        chain.append(dict(spacing=ell,scaled_origin=val,infinite=exact,relative=2*p*val-1))
    save('ports',dict(observation=ob,gap=g,z=z,S=S.tolist(),G=G.tolist(),static=D.tolist(),mass=Ieff.tolist(),residual=rem,bound=bound,normal_chain=chain))
def feedback():
    R=np.array([[.6,.12],[.04,.5]])
    m=np.array([.4,-.8])
    def solve(x):
        q=R@x
        for j in range(60):q=R@(x+.5*np.tanh(q))
        test(q,R@(x+.5*np.tanh(q)))
        return q
    q=solve(m)
    D=np.linalg.solve(np.eye(2)-.5*R@np.diag(1/np.cosh(q)**2),R)
    diff=np.stack([(solve(m+1e-5*v)-solve(m-1e-5*v))/2e-5 for v in np.eye(2)],axis=1)
    test(diff,D,2e-10);assert norm(diff-R)>.01
    save('feedback',dict(contraction=norm(R,2)/2,point=q.tolist(),D=D.tolist(),fd=diff.tolist(),omission=norm(diff-R)))
def attachment():
    I=np.eye(4);v=np.array([-1.,0,0,0,1])
    W=2*np.eye(5)+1;W2=W+.5*np.outer(v,v)
    X=lambda x:np.column_stack([I,x*I[0]])
    Y=lambda x,W:X(x)@W@X(x).T
    test(Y(1,W),Y(1,W2));assert W2.min()>.0
    basis=[(np.outer(e,f)+np.outer(f,e))/(1+int(i==j)) for i,e in enumerate(np.eye(5)) for j,f in enumerate(np.eye(5)) if i<=j]
    ranks=[]
    for pts in [(1,),(-1,1),(-1,0,1)]:
        design=np.stack([np.ravel([Y(x,B) for x in pts]) for B in basis])
        ranks.append(np.linalg.matrix_rank(design,tol=1e-11))
    assert ranks==[10,14,15]
    # Wref=I5, flat signature, zero other increments and small positive gain.
    eta=np.diag([-1.,1,1,1])
    d=lambda x:Y(x,W2-np.eye(5))
    minus,A,plus=map(d,[-1,0,1])
    b=(plus-minus)[:,0]/2;b[0]/=2
    c=(plus+minus-2*A)[0,0]/2
    Wdec=np.block([[A,b[:,None]],[b[None,:],np.array([[c]])]])+np.eye(5)
    test(Wdec,W2)
    for x in np.linspace(-1,1,17):
        assert (np.linalg.eigvalsh(eta+.01*d(x))<0).sum()==1
        test(Y(x,Wdec-np.eye(5)),d(x))
    cubic=lambda x:x*(x*x-1)*np.outer(I[2],I[2])
    for x in [-1,0,1]:test(cubic(x))
    assert norm(cubic(.5))>.1
    invalid=eta.copy();invalid[0,1]=invalid[1,0]=-.1
    assert (np.linalg.eigvalsh(invalid)<0).sum()==1 and (invalid-eta+I).min()<0
    endpoint=[]
    for t in [0,.1,.5,1.]:
        h=.45;E=np.diag([1.,2,2,2]);Xi=np.diag([1]+[np.sqrt(np.expm1(2*h*t))]*3)
        g=eta+Xi@(E-I)@Xi.T
        test(np.diag(g),[-1]+[np.exp(2*h*t)]*3)
        if t>0:test(np.linalg.inv(Xi)@(g-eta)@np.linalg.inv(Xi).T+I,E)
        endpoint.append(dict(t=t,rank=np.linalg.matrix_rank(Xi),metric=np.diag(g).tolist()))
    # Independent route witness, A vs B. Two other cells carry common e0 and e3.
    w=1/3; delta=np.zeros((8,8));delta[:2,2:4]=w*(np.eye(2)-.5);delta+=delta.T
    def read(t,x,y):
        Xi=np.stack([x*(1+t*t)*I[1],0*I[1],y*I[2],0*I[2],I[0],I[0],I[3],I[3]],axis=1)
        return .01*Xi@delta@Xi.T
    test(read(0,0,1));test(read(0,1,0))
    tide=-(read(1,1,1)+read(-1,1,1)-2*read(0,1,1))/2
    test(tide[1,2],-.01*w/2)
    save('metric',dict(min_W2=W2.min(),ranks=ranks,decoder=Wdec.tolist(),cubic_error=norm(cubic(.5)),negative_entry=(invalid-eta+I).min(),curved=endpoint,contrast_tide=tide.tolist()))

def bindings():
    def read(p):
        with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f))
    names=read('inputs/r19/active_names.csv')
    aliases=read('inputs/r19/alias_bindings.csv')
    assert len(names)==1660
    bound={r['name'] for r in names}|{r['alias'] for r in aliases}
    assert all(len(s)>1 for s in bound)
    rows=read('cache/prior/input/targets/passages.csv')
    edges=read('cache/prior/input/reference/edges.csv')
    refs='1.13 1.14 1.17 1.18 1.19 1.20 1.21 2.2 2.3 2.4 2.5 2.7 2.13 2.14 2.15 2.16 2.17 2.18 2.19 2.20 2.21 2.22 2.23 9.80 12.47 12.48 12.49 12.50 31.136 32.149 32.150 32.151 32.152 32.153 32.154 32.157 32.158 32.159 32.160 32.189 32.199 32.200 32.201 32.269 32.291 32.304 32.305 32.306 32.307 32.308 32.310 32.311'
    output=[]
    for ref in refs.split():
        matches=[r for r in rows if r['unit'].endswith('section-'+ref.replace('.','-'))]
        u=matches[0]['unit']
        output.append(dict(section=ref,first=matches[0]['id'],last=matches[-1]['id'],pages=' '.join(sorted({p for r in matches for p in r['r19_pages'].split()},key=int)),opening_source_sha256=matches[0]['source'],prerequisites='|'.join(sorted({e['prerequisite'] for e in edges if e['consumer']==u})),consumers='|'.join(sorted({e['consumer'] for e in edges if e['prerequisite']==u}))))
    table('locators',output)
    save('inputs',{p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in ['inputs/r19/active_names.csv','inputs/r19/alias_bindings.csv','cache/prior/input/targets/passages.csv','cache/prior/input/reference/edges.csv','cache/evidence/model/results/paired_run.csv']})
if __name__=='__main__':
    for f in [bindings,kernels,basics,crossed,order,moving,work,shell,feedback,attachment]:
        f();print(f.__name__,'OK',flush=True)

