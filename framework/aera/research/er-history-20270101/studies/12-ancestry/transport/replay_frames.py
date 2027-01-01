"""A direct R1/R2 comparison on the same supplied prefix. No automatic trigger or material law assumed."""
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
R=tuple(tuple(F(2,3)-(i==(j+1)%3) for j in range(3)) for i in range(3))
rot=[N.I]
for k in J:rot.append(N.multiply(R,rot[-1]))
assert rot[6]==N.I
nodes=tuple(str(i) for i in J)
edges=tuple((str(i),str((i+d)%6)) for i in J for d in [-1,1])
desc='Diagnostic single forward phase step, supplied support only'
geom=G.UnitStringGeometry(('closed great circle','(cos(2*pi*t),sin(2*pi*t),0,0)','j/6'),('round metric divided by squared circumference','1/(2*pi)^2'),nodes,edges,(),('periodic t in R/Z',),desc)
tab=((8,5,5),(5,8,8),(5,2,8))
def key(s,i):return ('p' if s==1 else 'm')+str(i%6)
S={key(s,i):N.Primitive(key(s,i),s,rot[i],0,True) for s in (-1,1) for i in J}
K={key(s,i):{key(s,i+1):F(1)} for s in (-1,1) for i in J}
def sector(s):
    block=tuple(key(s,i) for i in J)
    pairs=tuple((key(s,i),key(s,i+1)) for i in J)
    return N.Sector(block,1,pairs,pairs,desc,'one forward phase advance')
def stock(c):
    z=[-int(s[1:])%3 for v,s in c.nodes]
    return [tab[x][y] for x,y in zip(z,z[1:]+z[:1])]
import runpy
from collections import Counter
from functools import lru_cache
offline=runpy.run_path(str(here/'check_memory.py'))
data,X,E,D=offline['derive']()
def trace(x):return sum(x[i][i] for i in range(3))
def tag(t):return trace(N.multiply(N.multiply(t,t),t))
assert [tag(r) for r in rot[:6]]==[3,-1,3,-1,3,-1]
@lru_cache(None)
def read(history):
    t=[N.I]*6
    for h in history:
        k=int(h.site)
        assert h.protocol_id=='one forward phase advance' and h.frame_word==(R,)
        for g in h.frame_word:t[k]=N.multiply(g,t[k])
    values=[tag(t[j]) for j in J]
    return tuple(values[i]==values[i-1] for i in J)
for parity in (1,-1):
    sign=[parity**j for j in J]
    init=N.Decorated('normalized circle','normalized round metric',F(1),
        tuple((str(j),key(sign[j],2*j)) for j in J),edges,
        tuple((a,b,rot[2*(int(b)-int(a))%6]) for a,b in edges),nodes[0])
    @lru_cache(None)
    def row(c,j,role):
        a=replace(c,marked=str(j))
        info=G.fixed_frame_row(a,S,K,sector(sign[j]),geom,corridor=role,retained_sector_declaration=desc)
        assert info['conditional_geometry_preserved'] and info['corridor']==role
        assert not info['native_instance_verified'] and not info['source_binding_verified'] and not info['history_erased']
        item,=info['outputs'].values()
        v=item['configuration']
        assert v.history[:-1]==a.history and v.history[-1].site==str(j)
        return info
    def result(info):return next(iter(info['outputs'].values()))['configuration']
    @lru_cache(None)
    def replay(word):
        return init if not word else result(row(replay(word[:-1]),word[-1],'R2'))
    totals=Counter()
    for z,(x,h,M) in data.items():
        c=replay(h)
        e=read(c.history)
        assert e==E[z] and tuple(stock(c))==x
        # A loop of pure-gauge edges and the comparison after parallel transport are both trivial.
        assert N.transport(c,nodes+nodes[:1])==N.I
        for j in J:
            u,v=str(j),str((j-1)%6)
            rho={p:S[k].rho for p,k in c.nodes}
            assert N.multiply(N.transport(c,(u,v)),rho[u])==rho[v]
            p=row(c,j,'R1');q=row(c,j,'R2')
            assert dict(p,corridor='R2')==q
            d=offline['decide'](x,e)[j]
            totals[d]+=1
            if d<0:continue
            y=result(q);t=offline['successor'](z,j)
            assert tuple(stock(y))==X[t] and read(y.history)==E[t]
            assert stock(c)[j]-stock(y)[j]==d
    assert totals=={-1:270,0:36,3:72}
    print('PASS sign product',parity,'R1 and R2 identical after removing corridor label on all 378 proposals. Both accept 72 + 36 + 270. Geometry only.')
    print('PASS flat loops and zero transported mismatch. Local History cube traces predict all 378 decisions externally, including all 108 projected outputs.')
    # Two prefixes sharing all stocks and immediate actions. Each is kept intact.
    wave=(1,4,0,3,2,5,2,5,1,4,3,0)
    for h,d in [((1,4),0),(wave,3)]:
        c=replay(h)
        assert stock(c)==[8,5,5,8,5,5]
        assert offline['decide'](stock(c),read(c.history))==(3,-1,-1,3,-1,-1)
        a=replay(h+(3,))
        assert stock(a)==[8,5,8,5,5,5] and c.history==a.history[:-1]
        assert dict(c.nodes)['1']==dict(a.nodes)['1'] and dict(c.nodes)['2']==dict(a.nodes)['2']
        assert N.transport(c,('2','1'))==N.transport(a,('2','1'))
        assert read(c.history)[2]==read(a.history)[2]==(d>0)
        y=replay(h+(3,2))
        assert stock(a)[2]-stock(y)[2]==d
    print('PASS unchanged 2-to-1 primitive pair across receipt from 3. Earlier and synchronized examples predict 0 and 3 after identical gross receipt.')
