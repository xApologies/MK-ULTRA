"""Exact orientation identities. Optionally replay the pinned QMO source."""
from pathlib import Path
from dataclasses import replace
from fractions import Fraction as F
from hashlib import sha256
import ast
import sys
import sympy as s

if not __debug__: raise RuntimeError('Enable assertions')

q,d,g,h,j,a,t,x,y,z=s.symbols('q d g h j a t x y z',real=True)
phi,w=s.symbols('phi w',real=True)
def zero(v):
    assert s.trigsimp(s.expand_trig(v).expand(),method="fu")==0,v

# Cross-product coframe and load.
Z=s.Matrix([x,y,z])
C=s.Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
I=s.eye(3)
B=a*I+t*C
zero(B.det()-a*(a*a+t*t*Z.dot(Z)))
assert (B.T*B-((a*a+t*t*Z.dot(Z))*I-t*t*Z*Z.T)).applyfunc(s.expand)==s.zeros(3)
def v(p):return s.Matrix([d*s.cos(p),d*s.sin(p),q])
H=s.Matrix([[s.cos(w),-s.sin(w),0],[s.sin(w),s.cos(w),0],[0,0,1]])
b=I[:,2]
A=s.Matrix([g,h,j])
assert (H*v(phi)-v(phi+w)).applyfunc(s.trigsimp)==s.zeros(3,1)
assert H*b==b and b.dot(v(phi))==q
zero(v(phi).dot(v(phi))-d*d-q*q)
load=lambda u: s.trace(B.T*B)-u.dot(B.T*B*u)
old=lambda p:A.dot(v(p))
zero(load(v(phi))-(2*a*a+t*t*(Z.dot(Z)+Z.dot(v(phi))**2))
     -(a*a+t*t*Z.dot(Z))*(1-d*d-q*q))
zero(old(phi+2*w)-j*q-2*s.cos(w)*(old(phi+w)-j*q)+old(phi)-j*q)
zero(Z.dot(v(phi)).subs({y:0,z:0})-x*old(phi).subs({g:1,h:0,j:0}))
print('PASS screened curvature rank, fixed firing dot product, earlier projection recurrence and load')
# One changing earlier projection can be inverted from two successive directions in a fixed plane.
u,k,p,l=s.symbols('u k p l',real=True)
J=s.Matrix([[g,h],[g*s.cos(w)+h*s.sin(w),h*s.cos(w)-g*s.sin(w)]])
zero(J.det()+(g*g+h*h)*s.sin(w))
zero(s.Matrix([[1,0,0],[p,l,0]]).rank()-2)
for sign in (-1,1):
    K=(1+sign*q)/2
    zero(sign*(2*K-1)-q)
assert (H.T*H-I).applyfunc(s.trigsimp)==s.zeros(3)
print('PASS two-read azimuth rank, independent comparator rank and binary sign inversion')

D={'configuration_lift':'c0e8d15a5d0743283df92da5d9673f7dc5ca0d16bdba25fed6d0f72efd513b84',
   'corridor_geometry':'2e8339bd1eeb3097106b3471f5e3fb7ea6bfee28f6cf29844750ae3de47a3e72',
   'native_configuration_correspondence':'60a7cdfee71b258b6de05107c450c275f38feeff13d7ff0c11c3f8c46e82ea95'}
receipt=Path(__file__).with_name('source_run.txt')
expect='''PASS six-site frame example. 14 conditional QMO steps, seven stage labels in each of two schedules.
Raw relative rotation cosines after the first mark: 1/2 and -1. At the common endpoint: -1/2.
PASS equal transported residuals, seven ordered records each, equal displayed endpoints, distinct histories.
PASS replay recovers intermediate frames from primitive paths. H2 source audit finds no orientation angle input.
PASS 77 additional conditional QMO marks in a single extending History, fixed R2 label.
The last edge endpoint was 5 then 0. Earlier raw cosines -1 and 1/2 recover from the final record.
Equal retargeted inputs apart from History. Both next displayed outputs and kernel rows agree. Residuals remain identity.
PASS 72 synchronized marks in a second uninterrupted fixed-frame control. Equal rows at reads 12 and 48.
Recovered different cosines at marks 9 and 45. Retained last endpoint 5 then 0. Transport residuals all identity.
'''
if len(sys.argv)==1:
    assert receipt.read_text()==expect
    print('PASS saved QMO replay receipt. Supply a checkout as an argument to execute the source.')
    sys.exit()
if len(sys.argv)!=2:raise ValueError('Supply the pinned MK-ULTRA root only')
repo=Path(sys.argv[1]).resolve()
module=repo/'api/gr-qmo/mk43_integration'
for name,digest in D.items():
    assert sha256((module/(name+'.py')).read_bytes()).hexdigest()==digest
runner=repo/'framework/gravity-and-er-foam/AERA_r19_ER33_20261227/sources/H2/RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt'
assert sha256(runner.read_bytes()).hexdigest()=='639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f'
src=ast.parse(runner.read_text(encoding='utf-8-sig'))
run,=[f for f in src.body if isinstance(f,ast.FunctionDef) and f.name=='run_R']
assert [i.arg for i in run.args.args]==['states','env','cycles','pair_enabled','snapshots']
keys={n.value for n in ast.walk(run) if isinstance(n,ast.Constant) and isinstance(n.value,str)}
assert 'chi' in keys and not {'orientation','angle','theta','rho','HelMode','SiteOrient','PairOrient'}.intersection(keys)
sys.path.append(str(module))
import configuration_lift
import native_configuration_correspondence as N
import corridor_geometry as G
for mod in [configuration_lift,N,G]:
    assert Path(mod.__file__).resolve()==(module/(mod.__name__+'.py')).resolve()
# Same six-site rational frame control as the activation study, with deterministic support.
J=range(6)
R=tuple(tuple(F(2,3)-(i==(j+1)%3) for j in range(3)) for i in range(3))
Z=[N.I]
for _ in J:Z.append(N.multiply(R,Z[-1]))
assert Z[6]==N.I
nodes=tuple(str(i) for i in J)
edges=tuple((str(i),str((i+d)%6)) for i in J for d in [-1,1])
names=tuple('R'+str(i) for i in J)
pairs=tuple((names[i],names[(i+1)%6]) for i in J)
kernel={a:{b:F(1)} for a,b in pairs}
desc='Conditional retained frame replay under supplied support'
sect=N.Sector(names,1,pairs,pairs,desc,'one phase mark')
geom=G.UnitStringGeometry(('closed circle','(cos(2*pi*t),sin(2*pi*t),0,0)','j/6'),
    ('normalized round metric','1/(2*pi)^2'),nodes,edges,(),('periodic t in R/Z',),desc)
states={name:N.Primitive(name,1,Z[i],0,True) for i,name in enumerate(names)}
initial=tuple((v,names[(2*int(v))%6]) for v in nodes)
connections=tuple((a,b,Z[2*(int(b)-int(a))%6]) for a,b in edges)
base=N.Decorated('normalized circle control','normalized round control',F(1),initial,edges,connections,nodes[0])
def raw(pair):
    U,V=(states[pair[str(i)]].rho for i in (0,1))
    D=N.multiply(V,N.transpose(U))
    return (sum(D[j][j] for j in range(3))-1)/2
def test(word):
    obj=base;angles=[]
    for k,site in enumerate(word,1):
        obj=replace(obj,marked=str(site))
        out=G.fixed_frame_row(obj,states,kernel,sect,geom,corridor='R'+str(k),retained_sector_declaration=desc)
        assert out['conditional_geometry_preserved'] and not out['native_instance_verified'] and not out['source_binding_verified']
        assert out['accepted_frame_result']['row']['normalizer']==1
        row,=out['outputs'].values()
        old=obj
        obj=row['configuration']
        assert obj.history[:-1]==old.history and obj.history[-1].site==str(site)
        assert obj.history[-1].frame_word==(R,)
        m=dict(obj.nodes)
        angles.append(raw(m))
        for u,v,g in obj.connections:
            assert N.multiply(N.transpose(states[m[v]].rho),N.multiply(g,states[m[u]].rho))==N.I
    rev=dict(obj.nodes)
    reconstructed=[]
    for event in reversed(obj.history):
        reconstructed.append(raw(rev))
        assert event.primitive_path[-1]==rev[event.site]
        rev[event.site]=event.primitive_path[0]
    assert rev==dict(initial) and reconstructed[::-1]==angles and len(obj.history)==7
    return obj,angles
f,fp=test((0,1,2,3,4,5,2));s0,sp=test((1,0,2,3,4,5,2))
assert (fp[0],sp[0])==(F(1,2),F(-1))
assert fp[1:]==sp[1:]==[F(-1,2)]*6
assert N.endpoint_key(f)==N.endpoint_key(s0) and f.history!=s0.history
# Bind the phase-path witness to this conditional row, in coordinates rho_j=R^(-Q_j).
# R2 is a fixed-corridor declaration. The schedule and support are given to this test.
import runpy,contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    walk=runpy.run_path(str(Path(__file__).resolve().parents[1]/'marks'/'check_marks.py'))
prefix,loop=walk['start'],walk['cycle']
assert len(prefix)==5 and len(loop)==72
seq,_=walk['replay'](walk['base'],prefix+loop)
obj=base
inputs=[];nextvals=[];records=[]
def cosine50(nodes):
    a,b=(states[dict(nodes)[i]].rho for i in ('5','0'))
    p=N.multiply(a,N.transpose(b))
    return (sum(p[i][i] for i in range(3))-1)/2
for k,site in enumerate(prefix+loop):
    obj=replace(obj,marked=str(site))
    assert tuple((-names.index(v))%6 for _,v in obj.nodes)==seq[k]
    if k in (10,46):
        assert site==0 and seq[k]==walk['e']
        inputs.append(obj)
        records.append(next(e.site for e in reversed(obj.history) if e.site in ('0','5')))
    out=G.fixed_frame_row(obj,states,kernel,sect,geom,corridor='R2',retained_sector_declaration=desc)
    assert out['conditional_geometry_preserved'] and not out['source_binding_verified'] and not out['native_instance_verified']
    row,=out['outputs'].values()
    obj=row['configuration']
    assert obj.history[-1].site==str(site) and len(obj.history)==k+1
    if k in (10,46):
        nextvals.append((N.endpoint_key(obj),out['accepted_frame_result']['row']['kernel_row']))
    m=dict(obj.nodes)
    for u,v,g in obj.connections:
        assert N.multiply(N.transpose(states[m[v]].rho),N.multiply(g,states[m[u]].rho))==N.I
assert tuple((-names.index(v))%6 for _,v in obj.nodes)==seq[-1]
assert N.endpoint_key(inputs[0])==N.endpoint_key(inputs[1]) and inputs[0].history==inputs[1].history[:10]
assert nextvals[0]==nextvals[1] and records==['5','0']
# Reconstruct raw relative angles from the final retained History alone plus current nodes.
rev=dict(obj.nodes);angles={}
for k,e in reversed(tuple(enumerate(obj.history,1))):
    angles[k]=cosine50(rev)
    assert rev[e.site]==e.primitive_path[-1]
    rev[e.site]=e.primitive_path[0]
assert rev==dict(initial)
assert (angles[9],angles[45])==(-1,F(1,2)) and angles[10]==angles[46]==F(-1,2)

prefix,loop=(),walk['sync']
assert len(prefix)==0 and len(loop)==72
seq,_=walk['replay'](walk['base'],prefix+loop)
obj=base
inputs=[];nextvals=[];records=[]
def cosine50(nodes):
    a,b=(states[dict(nodes)[i]].rho for i in ('5','0'))
    p=N.multiply(a,N.transpose(b))
    return (sum(p[i][i] for i in range(3))-1)/2
for k,site in enumerate(prefix+loop):
    obj=replace(obj,marked=str(site))
    assert tuple((-names.index(v))%6 for _,v in obj.nodes)==seq[k]
    if k in (12,48):
        assert site==0 and seq[k]==walk['loaded'][12]
        inputs.append(obj)
        records.append(next(e.site for e in reversed(obj.history) if e.site in ('0','5')))
    out=G.fixed_frame_row(obj,states,kernel,sect,geom,corridor='R2',retained_sector_declaration=desc)
    assert out['conditional_geometry_preserved'] and not out['source_binding_verified'] and not out['native_instance_verified']
    row,=out['outputs'].values()
    obj=row['configuration']
    assert obj.history[-1].site==str(site) and len(obj.history)==k+1
    if k in (12,48):
        nextvals.append((N.endpoint_key(obj),out['accepted_frame_result']['row']['kernel_row']))
    m=dict(obj.nodes)
    for u,v,g in obj.connections:
        assert N.multiply(N.transpose(states[m[v]].rho),N.multiply(g,states[m[u]].rho))==N.I
assert tuple((-names.index(v))%6 for _,v in obj.nodes)==seq[-1]
assert N.endpoint_key(inputs[0])==N.endpoint_key(inputs[1]) and inputs[0].history==inputs[1].history[:12]
assert nextvals[0]==nextvals[1] and records==['5','0']
# Reconstruct raw relative angles from the final retained History alone plus current nodes.
rev=dict(obj.nodes);angles={}
for k,e in reversed(tuple(enumerate(obj.history,1))):
    angles[k]=cosine50(rev)
    assert rev[e.site]==e.primitive_path[-1]
    rev[e.site]=e.primitive_path[0]
assert rev==dict(initial)
assert (angles[9],angles[45])==(-1,F(1,2)) and angles[12]==angles[48]==F(-1,2)

log=f'''PASS six-site frame example. {len(f.history)+len(s0.history)} conditional QMO steps, seven stage labels in each of two schedules.
Raw relative rotation cosines after the first mark: {fp[0]} and {sp[0]}. At the common endpoint: {fp[-1]}.
PASS equal transported residuals, seven ordered records each, equal displayed endpoints, distinct histories.
PASS replay recovers intermediate frames from primitive paths. H2 source audit finds no orientation angle input.
PASS 77 additional conditional QMO marks in a single extending History, fixed R2 label.
The last edge endpoint was 5 then 0. Earlier raw cosines -1 and 1/2 recover from the final record.
Equal retargeted inputs apart from History. Both next displayed outputs and kernel rows agree. Residuals remain identity.
PASS 72 synchronized marks in a second uninterrupted fixed-frame control. Equal rows at reads 12 and 48.
Recovered different cosines at marks 9 and 45. Retained last endpoint 5 then 0. Transport residuals all identity.
'''
assert log==expect
print(log,end='')
