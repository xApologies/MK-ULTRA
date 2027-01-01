"""Replay the two readings on all 20 supplied schedules from a matched incoming QMO History."""
from pathlib import Path
from dataclasses import replace
from fractions import Fraction as F
from hashlib import sha256
from collections import Counter
import sys,runpy
if not __debug__:raise RuntimeError('Enable assertions')
g=runpy.run_path(str(Path(__file__).resolve().parents[1]/'marks'/'check_clock.py'))
D={'configuration_lift':'c0e8d15a5d0743283df92da5d9673f7dc5ca0d16bdba25fed6d0f72efd513b84',
   'corridor_geometry':'2e8339bd1eeb3097106b3471f5e3fb7ea6bfee28f6cf29844750ae3de47a3e72',
   'native_configuration_correspondence':'60a7cdfee71b258b6de05107c450c275f38feeff13d7ff0c11c3f8c46e82ea95'}
if len(sys.argv)!=2:raise ValueError('Supply the pinned MK-ULTRA root only')
repo=Path(sys.argv[1]).resolve()
module=repo/'api/gr-qmo/mk43_integration'
for name,digest in D.items():
    assert sha256((module/(name+'.py')).read_bytes()).hexdigest()==digest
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
def step(obj,j):
    old=replace(obj,marked=str(j))
    out=G.fixed_frame_row(old,states,kernel,sect,geom,corridor='R2',retained_sector_declaration=desc)
    assert out['conditional_geometry_preserved'] and not out['source_binding_verified'] and not out['native_instance_verified']
    row=out['accepted_frame_result']
    result,=row['outputs'].values()
    assert result.history[:-1]==old.history and result.history[-1].site==str(j)
    dec=dict(result.nodes)
    for a,b,c in result.connections:
        assert N.multiply(N.transpose(states[dec[b]].rho),N.multiply(c,states[dec[a]].rho))==N.I
    return result, (N.endpoint_key(old),row['events'],row['row'],row['endpoint_marginal'])
def read(obj,j):
    # Negative phase convention R^(-Q). Infer a zero debit via the checked projection only.
    h=[(int(rec.site),(-names.index(rec.primitive_path[0]))%3==2)
       for rec in obj.history if int(rec.site) in (j,(j-1)%6)]
    return next(i for i,b in h[::-1] if b),h[-1][0]
root=base
for i in g['init']:root,_=step(root,i)
q=g['replay'](g['base'],g['init'])[0][-1]
branches={}
for word in g['layers'](q):
    obj=root
    for i in word:obj,_=step(obj,i)
    assert obj.history[:6]==root.history
    branches[word]=obj
assert len({s.history for s in branches.values()})==20
assert len({N.endpoint_key(replace(s,marked='0')) for s in branches.values()})==1
assert len({s.marked for s in branches.values()})==2
A,B=[branches[g[l]] for l in ('A','B')]
assert A.marked==B.marked=='3' and N.endpoint_key(A)==N.endpoint_key(B)
assert read(A,0)==(0,5) and read(B,0)==(0,0)
print('PASS identical 6-mark parent, 20 distinct equal-length QMO histories at 12. A and B already agree on the previous marked site. Most recent silence is 0, last endpoint 5 or 0.')
for j in (0,3):
    c=Counter(read(obj,j) for obj in branches.values())
    assert c=={(j,j):19,(j,(j-1)%6):1}
    packets=[]
    for obj in branches.values():
        nxt,info=step(obj,j)
        assert read(obj,j)[0]==j and nxt.history[:12]==obj.history
        packets.append(info)
    assert all(x==packets[0] for x in packets)
    print('PASS next donor',j,'all 20 input displays after marking, primitive events, weights and displayed output laws agree. Latest endpoint splits 19 to 1.')
for j in (0,5,4,3,2,1):
    A,ra=step(A,j);B,rb=step(B,j)
    assert ra==rb and N.endpoint_key(A)==N.endpoint_key(B)
    assert A.history!=B.history and A.history[12:]==B.history[12:]
print('PASS full 6-mark continuation. All edge residuals are identity. The order stays recoverable in the inherited prefixes.')
