"""Replay the pinned fixed-frame QMO for all two-chain interleavings. Requires the local MK-ULTRA checkout."""
import csv,io,sys,hashlib
from pathlib import Path
from fractions import Fraction as F
from dataclasses import replace
here=Path(__file__).resolve().parent
m=Path(sys.argv[1]).resolve()/'api/gr-qmo/mk43_integration'
digests={'configuration_lift':'c0e8d15a5d0743283df92da5d9673f7dc5ca0d16bdba25fed6d0f72efd513b84',
'corridor_geometry':'2e8339bd1eeb3097106b3471f5e3fb7ea6bfee28f6cf29844750ae3de47a3e72',
'native_configuration_correspondence':'60a7cdfee71b258b6de05107c450c275f38feeff13d7ff0c11c3f8c46e82ea95'}
if not __debug__:raise RuntimeError('Enable assertions')
for f,h in digests.items(): assert hashlib.sha256((m/(f+'.py')).read_bytes()).hexdigest()==h,f
sys.path.append(str(m))
import configuration_lift as L
import native_configuration_correspondence as N
import corridor_geometry as G
print('PASS pinned QMO implementation digests')
J=range(6)
R=tuple(tuple(F(2,3)-(i==(j+1)%3) for j in J[:3]) for i in J[:3])
powers=[N.I]
for k in J:powers.append(N.multiply(R,powers[-1]))
assert powers[6]==N.I
nodes=tuple(str(i) for i in J)
edges=tuple((str(i),str((i+d)%6)) for i in J for d in [-1,1])
names=tuple('R'+str(i) for i in J)
pairs=tuple((names[i],names[(i+1)%6]) for i in J)
# The unique row with sole successor R. A support hypothesis, never a measured native weight.
A={k:{v:F(1)} for k,v in pairs}
desc='Conditional single-successor test, no assertion of physical permission'
D=N.Sector(names,1,pairs,pairs,desc,'one forward phase advance')
geom=G.UnitStringGeometry(('closed great circle','(cos(2*pi*t),sin(2*pi*t),0,0)','j/6'),('round metric divided by squared circumference','1/(2*pi)^2'),nodes,edges,(),('periodic t in R/Z',),desc)
from itertools import permutations
from collections import Counter
def run(c,site):
    c=replace(c,marked=str(site))
    step=G.fixed_frame_row(c,S,A,D,geom,corridor='R2',retained_sector_declaration=desc)
    assert step['conditional_geometry_preserved'] and not step['native_instance_verified']
    assert not step['source_binding_verified']
    frame=step['accepted_frame_result']
    assert frame['row']['normalizer']==1 and not frame['physical_shape_changed']
    obj,=step['outputs'].values()
    new=obj['configuration']
    assert new.history[:-1]==c.history and new.history[-1].site==str(site)
    assert new.history[-1].frame_word==(R,) and c.connections!=new.connections
    assert new.path_source==c.path_source and new.metric_source==c.metric_source and new.valuation==c.valuation
    return new
def row(c,order):
    for site in order:c=run(c,site)
    return c
for sign in (-1,1):
    S={name:N.Primitive(name,sign,powers[i],0,True) for i,name in enumerate(names)}
    initial=tuple((v,names[(2*int(v))%6]) for v in nodes)
    connections=tuple((a,b,powers[2*(int(b)-int(a))%6]) for a,b in edges)
    c=N.Decorated('normalized circle control','normalized round control',F(1),initial,edges,connections,nodes[0])
    for n in J:
        chains=[tuple((n+k+offset)%6 for k in (1,0,-1)) for offset in (0,3)]
        orders=[o for o in permutations(J) if all(o.index(u)<o.index(v)<o.index(w) for u,v,w in chains)]
        assert len(orders)==20
        end=[row(c,o) for o in orders]
        assert len({N.endpoint_key(obj) for obj in end})==2
        assert len({N.endpoint_key(replace(obj,marked='0')) for obj in end})==1
        words=[tuple(int(mark.site) for mark in obj.history[-6:]) for obj in end]
        assert words==orders and len(set(words))==20
        assert all(obj.nodes==end[0].nodes and obj.connections==connections for obj in end)
        # Weak at next cut has tail a = n+2. Compare the order of antipodal outer sites.
        a=(n+2)%6
        contrast=lambda word,k: word.index((k-1)%6)<word.index((k+2)%6)
        assert all(contrast(o,a)!=contrast(o,a+3) for o in words)
        assert Counter(contrast(o,a) for o in words)=={True:10,False:10}
        print(sign,n,len(set(words)),2,1,10,10,len(end[0].history),sep=',')
        c=end[0] # common prefix for the next six-way test, without a probability claim
    assert c.nodes==initial
print('PASS 240 ordered continuations, 1440 marked updates. All keep the declared geometry. The native instance and source binding remain unverified.')
