"""Offline Science01 gravity checks. From kit root: python -B -X utf8 run/gravity/check.py OUT"""
import csv, json, hashlib, sys, math, zipfile, re
from pathlib import Path
from itertools import combinations_with_replacement, product
import numpy as np
import sympy as sp

assert __debug__ and len(sys.argv)==2
out=Path(sys.argv[1])
out.mkdir(exist_ok=True,parents=True)
def load(f,sep=','):
    with open(f,encoding='utf-8-sig',newline='') as stream:
        return list(csv.DictReader(stream,delimiter=sep))
def tsv(name,rows):
    with (out/name).open('w',encoding='utf8',newline='') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
sha=lambda b:hashlib.sha256(b).hexdigest()
data={}
def save(name):
    (out/name).write_text(json.dumps(data,indent=2,sort_keys=True,allow_nan=False)+'\n',encoding='utf8',newline='\n')
    data.clear()
def check(*defects,tol=1e-10):
    err=max(float(np.max(np.abs(x))) for x in defects)
    assert err<tol,err
    return float('%.4g'%err)
def rounded(x):
    return float('%.12g'%x)

# Pin historical sources, map passages and both edge directions.
h=Path('inputs/history')
for r in load(h/'provenance.tsv','\t'):
    assert sha((h/r['file']).read_bytes())==r['sha256']
qm=(h/'GR_QMO_CURRENT_r04a.md').read_text(encoding='utf8').split('\n')
assert qm[25391:25391+168]==qm[25562:25562+168]
assert [i+1 for i,l in enumerate(qm) if re.search(r'\bL14\b',l)]==[25848,26070]
with zipfile.ZipFile(next(h.glob('MK43_Graviton*.zip'))) as z:
    for n in z.namelist():
        if n.endswith(('REPORT.md','CANONICAL.md')):data[n]=sha(z.read(n))
reg=load('inputs/r19/active_names.csv')
aliases=load('inputs/r19/alias_bindings.csv')
assert len(reg)==1660 and len(aliases)==4
local=set('A B C D E F G H I J K L M N O P Q R S T U V W X Y Z a b c d e f g h i j k l m n o p q r s t u v w x y z'.split())
assert not (local & ({r['name'] for r in reg}|{r['alias'] for r in aliases}))
data['registry_counts']=[len(reg),len(aliases)]
data['local_math_glyphs_screened']=sorted(local)
pp=load('cache/prior/input/targets/passages.csv')
edges=load('cache/prior/input/reference/edges.csv')
units={r['unit']:r for r in load('inputs/r19/units.csv')}
targets={r['unit'] for r in load('anchors.tsv','\t') if 'G' in r['tasks']}
extra='1.8 1.14 1.31 1.33 1.180 1.181 1.184 1.239 1.241 2.3 2.9 2.10 2.11 2.51 10.4 10.6 16.129 16.169 34.351'.split()
extra += ['1.'+str(i) for i in range(17,30)]+['34.'+str(i) for i in range(1824,1833)]
targets.update(u for u in units if u.startswith('Quantum/') or u.split('section-')[-1].replace('-','.') in extra)
assert sum(p['unit'].startswith('Quantum/') for p in pp)==1926
rows=[['unit','physical_pages','first','last','source_unit_sha256','prerequisites','consumers','heading']]
for u in sorted(targets):
    ps=[r for r in pp if r['unit']==u]
    if not ps: continue
    pages=sorted({int(i) for r in ps for i in r['r19_pages'].split()})
    related=[' '.join(sorted({r[b] for r in edges if r[a]==u})) for a,b in
             [('consumer','prerequisite'),('prerequisite','consumer')]]
    rows.append([u,' '.join(map(str,pages)),ps[0]['id'],ps[-1]['id'],units[u]['sha256'],*related,ps[0]['body'][:110]])
tsv('map.tsv',rows)
for path in ['cache/prior/input/targets/passages.csv','cache/prior/input/reference/edges.csv','cache/evidence/model/derivations.md','cache/prior/qg_mode.md','inputs/r19/active_names.csv','inputs/r19/alias_bindings.csv']:
    data[path]=sha(Path(path).read_bytes())
x=sp.Symbol('x',real=True)
data['field_derivatives']=[str(sp.diff(f,x)) for f in (x,x*x,sp.S(0))]
assert data['field_derivatives']==['1','2*x','0']
save('inputs.json')

# G1. Exact ranks using a connection contraction before any TT/gauge reduction.
I=sp.eye(4)
g=sp.diag(-1,1,1,1)
pairs=list(combinations_with_replacement(range(4),2))
basis=[I[:,i]*I[:,j].T + (I[:,j]*I[:,i].T if i!=j else sp.zeros(4)) for i,j in pairs]
flat=lambda H:sp.Matrix([H[i,j] for i,j in pairs])
cols=lambda seq:sp.Matrix.hstack(*seq)
def curvature(p,H):
    # factors i^2=-1 included
    def gamma(a,m,n):
        return g[a,a]*(p[m]*H[a,n]+p[n]*H[a,m]-p[a]*H[m,n])/2
    ric=sp.Matrix(4,4,lambda m,n:sum(-p[a]*gamma(a,m,n)+p[n]*gamma(a,m,a) for a in range(4)))
    return ric-g*(g*ric).trace()/2
def tidal(p,H):
    return sp.Matrix(3,3,lambda i,j:(p[0]**2*H[i+1,j+1]+p[i+1]*p[j+1]*H[0,0]
                        -p[0]*(p[i+1]*H[0,j+1]+p[j+1]*H[0,i+1]))/2)
pat=[]
for label,seq,want in [('generic',[-2,1,3,4],[6,3,4,4,0]),('null',[-5,3,0,4],[4,3,4,4,2]),
                        ('static',[0,1,2,3],[6,3,4,4,0]),('pure_time',[1,0,0,0],[6,0,4,4,0]),
                        ('zero',[0,0,0,0],[0,0,0,0,10])]:
    p=sp.Matrix(seq)
    E=cols([flat(curvature(p,H)) for H in basis])
    gauge=[p*I[:,j].T+I[:,j]*p.T for j in range(4)]
    D=cols([flat(H) for H in gauge])
    W=cols([H*g*p for H in basis])
    L=cols([(H-g*(g*H).trace()/2)*g*p for H in basis])
    assert E*D==sp.zeros(10,4) and W*E==sp.zeros(4,10)
    assert L*D==I*(p.dot(g*p))
    got=[E.rank(),E[:4,:].rank(),L.rank(),D.rank(),10-E.rank()-D.rank()]
    assert got==want,(label,got)
    data[label]=got
    if label=='generic':
        freq=sp.symbols('freq')
        time=cols([curvature(sp.Matrix([freq,0,0,3]),H)[:,0] for H in basis]).applyfunc(sp.expand)
        assert time.diff(freq,2)==sp.zeros(4,10)
        # Separate field and velocity data (i multiplying velocity does not change rank)
        data['initial_rank']=time.subs(freq,0).row_join(time.diff(freq)).rank()
        assert data['initial_rank']==4
    for H in gauge:
        v=H*g*p
        pat.append(cols([flat(A) for A in (p.dot(g*p)*H,p*v.T+v*p.T,
                           p*p.T*(g*H).trace()+g*p.dot(g*v),g*p.dot(g*p)*(g*H).trace())]))
        assert tidal(p,H)==sp.zeros(3)
    if label=='null':
        nullp=p
        # Completing physical representatives after rank count
        t=sp.Matrix([0,4,0,-3])/5
        b=I[:,2]
        plus=t*t.T-b*b.T
        cross=t*b.T+b*t.T
        trace=t*t.T+b*b.T
        assert E*cols([flat(plus),flat(cross)])==sp.zeros(10,2)
        assert D.row_join(cols([flat(plus),flat(cross)])).rank()==6
        assert curvature(p,trace)!=sp.zeros(4)
        data['trace_E00']=int(curvature(p,trace)[0,0])
        a=3*plus+2*cross
        assert tidal(p,a+gauge[2])==tidal(p,a)==25*a[1:,1:]/2
        data['tidal_before_after']=[[str(y) for y in row] for row in tidal(p,a).tolist()]
        t1=(3*t+4*b)/5
        b1=(-4*t+3*b)/5
        assert (t1.dot(a*t1)+sp.I*t1.dot(a*b1)).expand()==((3+2*sp.I)*(3-4*sp.I)**2/25).expand()
        mass=cols([flat(H-g*(g*H).trace()) for H in basis])
        data['FP_gauge_defect_rank']=(mass*D).rank()
        assert (mass*D).rank()==4
        # off-diagonal and longitudinal gauges force both local algebraic coefficients to vanish
        assert sp.Matrix.vstack(*[cols([flat(H),flat(g*(g*H).trace())]) for H in gauge]).rank()==2
assert sp.Matrix.vstack(*pat).nullspace()==[sp.Matrix([-1,1,-1,1])]
# Nonlocal gauge-preserving TT mass for the z-axis, p0=5, |p|=4
p=sp.Matrix([-5,0,0,4])
B=sp.diag(0,1,-1,0)
X=I[:,1]*I[:,2].T+I[:,2]*I[:,1].T
project=lambda H:sum((M*(H*M).trace()/2 for M in [B,X]),sp.zeros(4))
assert curvature(p,B)+sp.Rational(9,2)*project(B)==sp.zeros(4)
assert all(project(p*e.T+e*p.T)==sp.zeros(4) for e in I.columnspace())
data['nonlocal_mass_squared']=9
save('gauge.json')

# Two independent spatial histories of the trace reversal. Complete using divergence alone.
eta=np.diag([-1,1,1,1])
eye=np.eye(3)
dirs=[*eye]+[(eye[i]+k*eye[j])/np.sqrt(2) for i,j in [(0,1),(0,2),(1,2)] for k in [1,-1]]
A=np.array([[*(e**2),2*e[0]*e[1],2*e[0]*e[2],2*e[1]*e[2]] for e in dirs])
C=np.zeros((3,9))
for j,(m,n) in enumerate([(0,1),(0,2),(1,2)]):
    C[j,[m,n]]=-1
    C[j,3+2*j:5+2*j]=1
assert (np.linalg.matrix_rank(A),np.linalg.matrix_rank(C))==(6,3)
bad=C@np.eye(9)[3]
assert max(abs(bad))==1
data['bad_record']=bad.tolist()
data['orthogonal_record_error']=check(C@A)
def reverse(H):return H-.5*eta*np.trace(eta@H)
def encode(H):
    return np.r_[[e@H[1:,1:]@e for e in dirs],H[0]]
def decode(b):
    assert np.linalg.norm(C@b[:9])<1e-10
    H=np.zeros((4,4),dtype=complex)
    H[:,0]=H[0,:]=b[9:]
    np.fill_diagonal(H[1:,1:],b[:3])
    for i,(m,n) in enumerate([(1,2),(1,3),(2,3)]):
        H[m,n]=H[n,m]=(b[3+2*i]-b[4+2*i])/2
    return H
q=2*np.pi*np.array([1,2,-1])/9
s=.5
y=np.sin(q/2)**2
lam=4*sum(y)-8*sum(y[i]*y[j] for i,j in [(0,1),(0,2),(1,2)])/3
theta=2*np.arcsin(s*np.sqrt(lam)/2)
z=np.exp(-1j*theta)
w=np.sqrt(lam)
r=w*q/np.linalg.norm(q)
def split(a,b):return ((z.conjugate()*a-b)/(z.conjugate()-z),(b-z*a)/(z.conjugate()-z))
def complete(S,u):
    H=np.zeros((4,4),complex)
    H[1:,1:]=S
    H[0,1:]=H[1:,0]=-S@r/u
    H[0,0]=r@S@r/u**2
    return encode(reverse(H))
for i,(X0,X1) in enumerate([([[0,2,1],[2,3,1],[1,1,0]],[[1,2,3],[2,0,1],[3,1,4]]),
                           ([[2,0,1],[0,1,0],[1,0,3]],[[0,1,0],[1,1,2],[0,2,-1]])]):
    a,b=split(np.array(X0),np.array(X1))
    aa,bb=complete(a,w),complete(b,-w)
    f,l=aa+bb,z*aa+bb/z
    err=check(reverse(decode(f))[1:,1:]-X0,reverse(decode(l))[1:,1:]-X1)
    for step in range(65):
        for j,v in enumerate(split(f,l)):
            p=np.r_[(-1)**j*w,r]
            err=max(err,check(reverse(decode(v))@p,v-[aa*z**step,bb/z**step][j]))
        f,l=l,(2-s*s*lam)*l-f
    data[f'history_{i}_worst']=err
# Spatially consistent, arbitrary H00 fails divergence.
data['forbidden_temporal_divergence']=rounded(np.linalg.norm(reverse(np.diag([1,0,0,0]))@np.r_[w,r]))
assert data['forbidden_temporal_divergence']>0.1
# Biased vs isotropic TT power, a positive dyad.
A=np.diag([-1,-1,2])/3
power=lambda n:np.sum(A*A)-2*np.linalg.norm(A@n)**2+(n@A@n)**2/2
avg=sum(power(np.array([np.sqrt(1-u*u),0,u]))*v/2 for u,v in zip(*np.polynomial.legendre.leggauss(3)))
check(avg-2*np.sum(A*A)/5,power(eye[2]),power(eye[0])-.5)
data['TT_power_mean_and_biased']=[rounded(avg),.5,0]
save('records.json')

# G2. External scalar example exact in t.
t,beta=sp.symbols('t beta',positive=True)
k=sp.Matrix([1,0,0,1])
eps=sp.diag(0,1,-1,0)/sp.sqrt(2)
legs=[sp.Matrix([-5,j*3,0,0]) for j in (1,-1)]+[sp.Matrix([5-t/2,0,j*sp.sqrt(9-5*t),-t/2]) for j in (1,-1)]
assert sum(legs,t*k)==sp.zeros(4,1)
amp=0
for p in legs:
    P=p+t*k
    den=sp.expand(P.dot(g*P)+16)
    B=beta*(p*P.T+P*p.T-g*(p.dot(g*P)+16))
    assert sp.simplify(p.dot(g*p)+16)==0
    assert sp.simplify(t*B*g*k-beta*den*p)==sp.zeros(4,1)
    amp+=sp.trace(eps*B)/(2*beta*den)
amp=sp.simplify(amp)
assert sp.simplify(amp-(18/(5*t)-1)/sp.sqrt(2))==0
data['scalar_amplitude_per_kappa_hard']=str(amp)
data['scaled']= [[str(u),rounded(u*amp.subs(t,u))] for u in [sp.Rational(1,i) for i in (2,10,100,1000)]]
data['scaled_limit']=rounded(18/(5*np.sqrt(2)))
# conserved stress vs nonconserved, and nonzero boundary term on [0,1].
assert k.dot(g*I[:,1])==0 and k.dot(g*I[:,0])==-1
data['ward_divergence_norm']=[int((A*g*k).norm()) for A in (eps,I[:,0]*I[:,0].T)]
assert data['ward_divergence_norm']==[0,1]
flux=[]
for T,xi in [(sp.S(1),t),(2*t,t*(1-t))]:
    direct=-sp.integrate(T*sp.diff(xi,t),(t,0,1))
    bulk=sp.integrate(sp.diff(T,t)*xi,(t,0,1))
    boundary=(T*xi).subs(t,0)-(T*xi).subs(t,1)
    assert direct==bulk+boundary
    flux.append([str(i) for i in (direct,bulk,boundary)])
data['flux_unit_coupling']=flux
# shift test nonlinear edge potential vs block shift
u,v=sp.symbols('u v')
L=sp.hessian((u-v)**4+3*(u-v)**2,(u,v))
assert L*sp.ones(2,1)==sp.zeros(2,1)
data['mass_shift_eigenvalue'] = str(((L+sp.eye(2)/4)*sp.ones(2,1))[0])
save('coupling.json')

# G3. Operator identities on interior + intentional cutoff failure at top.
a=np.diag(np.sqrt(np.arange(1,11)),1)
N=a.T@a
J=np.eye(len(a))
comm=lambda A,B:A@B-B@A
check(comm(a,a.T)-J+11*np.diag(J[-1]))
data['top_commutator']=rounded(comm(a,a.T)[-1,-1])
phi=6*np.pi/32
ring=.52**2*(2*(1-np.cos(phi))+.4*(1-np.cos(2*phi)))
for d in [ring,.125,1,3.8]:
    ang=np.arccos(1-d/2)
    y=np.sin(ang)
    x=(a+a.T)/np.sqrt(2*y)
    p=1j*(a.T-a)*np.sqrt(y/2)
    U=np.diag(np.exp(-1j*ang*(np.diag(N)+.5)))
    X=U.conj().T@x@U
    P=U.conj().T@p@U
    E=(X-x)@(X-x)/2+d*(x@X+X@x)/4
    data[str(rounded(d))]=[rounded(ang),rounded(y),check(U.conj().T@U-J,X-(1-d/2)*x-p,
        P+y*y*x-(1-d/2)*p,U.conj().T@X@U-(2-d)*X+x,
        (comm(x,p)-1j*J)[:,:-1],(E-y*(N+.5*J))[:,:-1],comm(U,E))]
for d in [0,4,-1,5]:
    assert d*(1-d/4)<=0
    data['out_'+str(d)]=int(np.linalg.matrix_power(np.array([[2-d,-1],[1,0]],dtype=object),8)[0,0])
V=np.array([[1,1],[1,-1],[1j,1j],[1j,-1j]])/2
Q=V@V.conj().T
rho=np.array([[.8,.2j],[-.2j,.2]])
sigma=np.diag([.2,.8])
encode_state=lambda A:V@A@V.conj().T
eig=np.linalg.eigvalsh
data['isometry_error']=check(V.conj().T@V-np.eye(2),Q@Q-Q,Q-Q.conj().T,
    V.conj().T@encode_state(rho)@V-rho,eig(encode_state(rho))-np.r_[0,0,eig(rho)],
    sum(abs(eig(encode_state(rho-sigma))))-sum(abs(eig(rho-sigma))))
data['outside_squared_loss']=rounded(np.linalg.norm((np.eye(4)-Q)[:,0])**2)
assert data['outside_squared_loss']==.5
discard=lambda A:A.reshape(2,2,2,2).trace(axis1=1,axis2=3)
check(discard(np.kron(rho,np.diag([1,0])))-discard(np.kron(rho,np.diag([0,1]))))
save('oscillator.json')

# New reduced quantum interaction. Exact blocks from independent ladders.
def block(M,R,coupling,chi):
    d=min(M,R)+1
    states=[(R-j,M-j,j) for j in range(d)]
    A=np.diag(np.sqrt(np.arange(1,max(M,R)+1)),1)
    E=np.eye(len(A))
    kron=lambda X,Y,Z:np.kron(np.kron(X,Y),Z)
    a,b,c=kron(A,E,E),kron(E,A,E),kron(E,E,A)
    J=np.eye(len(a))
    V=J[:,[np.ravel_multi_index(t,(len(A),)*3) for t in states]]
    L=c.T@a@b
    Na,Nb,Nc=[x.T@x for x in (a,b,c)]
    H=Na+np.sqrt(2)*Nb+np.sqrt(3)*Nc+coupling*(L+L.T)+chi*coupling**2*Na@Nb
    B=V.T@H@V
    eig,W=np.linalg.eigh(B)
    U=(W*np.exp(-2j*eig))@W.T
    off=[coupling*np.sqrt((R-j)*(M-j)*(j+1)) for j in range(d-1)]
    prob=abs(U[1,0])**2
    err=check(H@V-V@B,np.diag(B,-1)-off,comm(H,Na+Nc),comm(H,Nb+Nc),
              U.conj().T@U-np.eye(d),U.conj().T@B@U-B)
    if d==2:
        omega=np.sqrt(coupling**2+((1+np.sqrt(2)-np.sqrt(3)+chi*coupling**2)/2)**2)
        err=max(err,check((coupling*np.sin(2*omega)/omega)**2-prob))
    return [M,R,coupling,chi,rounded(prob),err]
data['blocks']=[block(m,r,.2,h) for m,r in [(1,1),(2,3),(3,2)] for h in (0,2)]
assert abs(data['blocks'][0][4]-data['blocks'][1][4])>.001
save('interaction.json')
