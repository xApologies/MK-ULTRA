"""Replay the pinned fixed-frame QMO on the controlled continuations. Requires the local MK-ULTRA checkout."""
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


# Study 20 supplied single-successor sector. Compare an operator query at the
# same site, without supplying a new per-site selection law.
def key(c):return N.endpoint_key(replace(c,marked='0'))
def menu(c):
    return tuple(N.enumerate_events(replace(c,marked=j),S,A,D) for j in nodes)
for sign in (-1,1):
    S={name:N.Primitive(name,sign,powers[i],0,True) for i,name in enumerate(names)}
    initial=tuple((v,names[(2*int(v))%6]) for v in nodes)
    connections=tuple((a,b,powers[2*(int(b)-int(a))%6]) for a,b in edges)
    base=N.Decorated('normalized circle control','normalized round control',F(1),initial,edges,connections,nodes[0])
    U=['1403252541','4103252541']
    roots=[row(base,w) for w in U]
    first=[run(c,i) for c in roots for i in (0,3)]
    last=[run(c,i) for c,i in zip(first,(3,0,3,0))]
    for states,number in ((roots,1),(first,2),(last,1)):
        assert len(set(map(key,states)))==len(set(map(menu,states)))==number
        assert len(set(c.history for c in states))==len(states)
        for c in states:
            for j,paths in enumerate(menu(c)):
                assert len(paths)==1
                d=run(c,j)
                assert d.history[-1].primitive_path==paths[0]
                assert d.history[-1].frame_word==(R,)
    # All operators at rejoin have the same output marginals for the same queried site.
    for j in nodes:
        assert len({key(run(c,j)) for c in last})==1
    # One uninterrupted projected walk. Verify the corresponding frames,
    # including the signed mismatch before each of its four payments.
    c=base
    for t,j in enumerate('14055322104305'):
        if t in (2,4,12,13):
            B=N.connection_map(c)[(j,str((int(j)-1)%6))]
            cos=(sum(B[k][k] for k in range(3))-1)/2
            assert cos==F(-1,2)
            assert G.historical_affinity(sign,sign,cos)==F(1,4)
        c=run(c,j)
    assert ''.join(x.site for x in c.history)=='14055322104305'
    print('PASS QMO sign',sign,'all six sites accept the same relative step separately. The marked endpoint states split then rejoin. Four raw rotation cosines equal -1/2.')
