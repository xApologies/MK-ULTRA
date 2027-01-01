"""Run the unchanged pinned QMO on two explicit conditional replays. Requires the local MK-ULTRA checkout."""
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
record={(int(r['n']),int(r['j'])):r for r in csv.DictReader((here.parent/'source/joint_history.csv').open())}
tab=((8,5,5),(5,8,8),(5,2,8))
def observe(c):
    z=[(-names.index(s))%3 for k,s in c.nodes]
    return [tab[a][b] for a,b in zip(z,z[1:]+z[:1])]
out=io.StringIO(newline='')
w=csv.writer(out,lineterminator='\n')
w.writerow('order sign update rank site from_state to_state pre_sender post_sender pre_target post_target transfer_units36 history_length preserved native_instance_verified'.split())
def replay(sign,kind):
    # Layer zero is the relative index of the comparison. Both uniform protected signs are checked.
    S={name:N.Primitive(name,sign,powers[i],0,True) for i,name in enumerate(names)}
    start=tuple((v,names[(2*int(v))%6]) for v in nodes)
    connections=tuple((a,b,powers[2*(int(b)-int(a))%6]) for a,b in edges)
    c=N.Decorated('normalized circle control','normalized round control',F(1),start,edges,connections,nodes[0])
    for n in range(18):
        assert observe(c)==[int(record[n,j]['C_in_units36']) for j in J]
        # Two explicit drawings of one schedule. IDs break display ties only.
        order=sorted(J,key=lambda j:((0,1,2) if kind=='outgoing-first' else (1,0,2))[(j-n)%3])
        for rank,j in enumerate(order):
            c=replace(c,marked=str(j))
            pre=observe(c)
            src=dict(c.nodes)[str(j)]
            result=G.fixed_frame_row(c,S,A,D,geom,corridor='R2',retained_sector_declaration=desc)
            assert result['conditional_geometry_preserved'] and not result['native_instance_verified']
            assert not result['intrinsic_normalization_independently_verified'] and not result['source_binding_verified']
            assert result['accepted_frame_result']['row']['normalizer']==1
            dst,=result['outputs'].values()
            nxt=dst['configuration']
            assert nxt.history[:-1]==c.history and nxt.history[-1].frame_word==(R,)
            assert nxt.history[-1].site==str(j)
            assert nxt.connections!=c.connections and nxt.valuation==1
            assert all(dict(nxt.nodes)[v]==s for v,s in c.nodes if v!=str(j))
            post=observe(nxt)
            debit=pre[j]-post[j]
            assert debit==int(record[n,j]['sent_to_jminus1_units36'])
            assert post[j-1]==pre[j-1]+debit
            assert min(post)>0 and sum(post)==36
            w.writerow([kind,sign,n,rank,j,src,dict(nxt.nodes)[str(j)],pre[j],post[j],pre[j-1],post[j-1],debit,len(nxt.history),result['conditional_geometry_preserved'],result['native_instance_verified']])
            c=nxt
        assert observe(c)==[int(record[n,j]['C_out_units36']) for j in J]
    assert c.nodes==start and c.connections==connections and len(c.history)==108
    print('PASS',kind,'protected sign',sign,'108 frame advances, 72 positive external debits, 36 zero, authenticated by QMO = False')
for sign in [-1,1]:
    for kind in ['outgoing-first','incoming-first']:replay(sign,kind)
logfile=here/'frame_trace.csv'
if sys.argv[2:]==['--write']: logfile.write_bytes(out.getvalue().encode())
else: assert logfile.read_bytes()==out.getvalue().encode()
# Explicit check of supplied gate semantics on the unique tested phase edge at n=2, j=2.
cfg={a:L.Configuration(a,True,F(1)) for a in ['in','out']}
for gate in sorted(L.GUARDS):
    e=L.Event(pairs[0],'out',D.bandwidth_protocol,desc,{k:k!=gate for k in L.GUARDS})
    try: L.configuration_row(A,'in',cfg,{names[0]:F(1)},[e],realization_source=desc)
    except L.UndefinedLift: pass
    else: raise AssertionError(gate)
print('PASS',len(L.GUARDS),'separate rejected single-event rows when one supplied guard is false')
