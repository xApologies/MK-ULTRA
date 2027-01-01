"""Replay the pinned fixed-frame implementation with both compatible chirality patterns."""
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
o=io.StringIO(newline='')
w=csv.writer(o,lineterminator='\n')
w.writerow('seed parity n rank mark old new donor_before receiver_before debit history_size geometry_preserved native_verified'.split())
for seed in [-1,1]:
 for parity in [-1,1]:
    sign=[seed*parity**j for j in J]
    start=tuple((str(j),key(sign[j],2*j)) for j in J)
    con=tuple((a,b,rot[2*(int(b)-int(a))%6]) for a,b in edges)
    c=N.Decorated('normalized circle','normalized round metric',F(1),start,edges,con,nodes[0])
    for n in range(18):
        order=sorted(J,key=lambda j:(1,0,2)[(j-n)%3])
        for r,j in enumerate(order):
            c=replace(c,marked=str(j))
            info=G.fixed_frame_row(c,S,K,sector(sign[j]),geom,corridor='R2',retained_sector_declaration=desc)
            assert info['conditional_geometry_preserved'] and not info['native_instance_verified']
            assert not info['source_binding_verified'] and not info['history_erased']
            dst,=info['outputs'].values()
            new=dst['configuration']
            assert c.history==new.history[:-1]
            e=new.history[-1]
            assert e.site==str(j) and e.frame_word==(R,)
            a,b=e.primitive_path
            assert a==dict(c.nodes)[str(j)] and b==dict(new.nodes)[str(j)]
            assert S[a].chirality==S[b].chirality==sign[j]
            pre,post=stock(c),stock(new)
            debit=pre[j]-post[j]
            assert pre[j-1]+debit==post[j-1] and sum(pre)==sum(post)==36
            w.writerow([seed,parity,n,r,j,a,b,pre[j],pre[j-1],debit,len(new.history),info['conditional_geometry_preserved'],info['native_instance_verified']])
            c=new
    assert c.nodes==start and c.connections==con and len(c.history)==108
    print('PASS',seed,parity,'108 supplied phase steps preserved the sign pattern and fixed geometry. Native verification false.')
dest=here/'trace.csv'
if sys.argv[2:]==['--write']:dest.write_bytes(o.getvalue().encode())
else:assert o.getvalue().encode()==dest.read_bytes()
print('PASS 432 rows. No transfer amount, label itinerary or ER activation supplied to the frame routine.')
