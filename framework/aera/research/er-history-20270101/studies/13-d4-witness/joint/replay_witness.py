"""Replay the original QMO routines on a supplied support. Witness strings are diagnostic inputs only."""
import sys,hashlib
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
from itertools import permutations
assert set(vars(N.ReplayRecord("2",(),(),"a")))=={"site","primitive_path","frame_word","protocol_id"}
word=(1,4,0,3,2,5,2,5,1,4,3,0,3)
import csv
with (here.parent/"source"/"all_steps.csv").open(newline="") as data:
    ledger={(r['phase_before'],int(r['mark'])):(list(map(int,r['stocks_before'].split())),int(r['debit'])) for r in csv.DictReader(data)}
assert len(ledger)==108
def address(w):return ''.join(str((i-w.count(i))%3) for i in J)
for t,j in enumerate(word+(2,)):
    x,debit=ledger[address(word[:t]),j]
    if t==len(word):assert (x[2],x[1],debit)==(8,5,3)
origins=(12,22,32)
for parity in (1,-1):
    sign=[parity**j for j in J]
    init=N.Decorated('normalized circle','normalized round metric',F(1),
        tuple((str(j),key(sign[j],2*j)) for j in J),edges,
        tuple((a,b,rot[2*(int(b)-int(a))%6]) for a,b in edges),nodes[0])
    def row(c,j,certificate):
        a=replace(c,marked=str(j))
        sec=replace(sector(sign[j]),source_certificate=certificate)
        info=G.fixed_frame_row(a,S,K,sec,geom,corridor='R2',retained_sector_declaration=desc)
        assert info['conditional_geometry_preserved'] and not info['history_erased']
        assert not info['native_instance_verified'] and not info['source_binding_verified']
        item,=info['outputs'].values()
        v=item['configuration']
        assert v.history[:-1]==a.history and v.history[-1].site==str(j)
        return v,info['accepted_frame_result']
    c=init
    for t,j in enumerate(word):
        x,debit=ledger[address(word[:t]),j]
        assert stock(c)==x
        c,_=row(c,j,desc)
        y=x[:];y[j]-=debit;y[j-1]+=debit
        assert stock(c)==y
    assert (stock(c)[2],stock(c)[1])==(8,5)
    seen=[]
    for p in [*permutations(origins),(12,12,12)]:
        cert=desc+' | diagnostic proposed ordered origins '+repr(p)
        v,u=row(c,2,cert)
        assert (stock(v)[2],stock(v)[1])==(5,8)
        rr=u['row']
        e,=rr['event_receipts']
        assert e['source_witness']==rr['realization_source']==cert and e['accepted']
        seen.append((v,v.history,u['events'],u['endpoint_fibers'],u['endpoint_marginal'],
                     rr['kernel_row'],rr['raw_masses'],rr['normalizer']))
    assert all(v==seen[0] for v in seen)
    print('PASS product',parity,'six permutations plus one non-bijection repeated as input text. Same frame, replay History, paths, endpoint fibers, marginals and masses. Binding explicitly unverified.')
    path,=u['events']
    guards={g:True for g in L.GUARDS}
    def event(w):return L.Event(path,'target',e['generator'],w,guards)
    configs={z:L.Configuration(z,True,F(1)) for z in ('source','target')}
    def checked(events):
        return L.configuration_row(K,'source',configs,{path[0]:F(1)},events,realization_source=desc)
    assert checked([event('all three')])['kernel_row']=={'target':F(1)}
    def reject(data,err,msg):
        try:checked(data)
        except err as exc:assert msg in str(exc),exc
        else:raise AssertionError('missed rejection')
    reject([event(str(i)) for i in origins],ValueError,'Duplicate or overlapping primitive cylinder')
    reject([replace(event('all three'),guards={**guards,'persistence':False})],L.UndefinedLift,'No positive admitted')
    reject([event('')],ValueError,'Missing typed realization witness')
    print('PASS one supplied event accepted. Duplicating a path, a false persistence guard, and an empty witness each fail separately.')
