"""Pinned QMO diagnostic, reading only marked sites from replay History to predict a stock change."""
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
from functools import lru_cache
from collections import Counter
import dataclasses
obs=runpy.run_path(str(here/'observer.py'))
decision,record=obs['classify'],obs['record']
start=obs['initial']((5,8,5,5,8,5))
assert [f.name for f in dataclasses.fields(N.ReplayRecord)]==['site','primitive_path','frame_word','protocol_id']
def pending(c):
    # Read only the ordered signed-advance marks with this fixed protocol. No projected stock trace is read.
    s=start[1]
    for e in c.history:
        assert e.protocol_id=='one forward phase advance' and e.frame_word==(R,)
        j=int(e.site)
        if j in s:s=record(s,j)
    return s
rows=list(csv.DictReader((here/'all_steps.csv').open()))
assert len(rows)==108
for parity in (1,-1):
    sign=[parity**j for j in J]
    source=N.Decorated('normalized circle','normalized round metric',F(1),
        tuple((str(j),key(sign[j],2*j)) for j in J),edges,
        tuple((a,b,rot[2*(int(b)-int(a))%6]) for a,b in edges),nodes[0])
    @lru_cache(None)
    def replay(word):
        if not word:return source
        j=word[-1]
        c=replace(replay(word[:-1]),marked=str(j))
        # These are external calculations. The only original module arguments are supplied frame data.
        pre=stock(c)
        pred=decision((tuple(pre),pending(c)),j)
        assert pred is not None
        info=G.fixed_frame_row(c,S,K,sector(sign[j]),geom,corridor='R2',retained_sector_declaration=desc)
        assert info['conditional_geometry_preserved'] and not info['native_instance_verified']
        assert not info['history_erased'] and not info['source_binding_verified']
        item,=info['outputs'].values()
        new=item['configuration']
        assert new.history[:-1]==c.history and int(new.history[-1].site)==j
        post=stock(new)
        assert pred==pre[j]-post[j]==post[j-1]-pre[j-1]
        assert (tuple(post),pending(new))==obs['advance']((tuple(pre),pending(c)),j)
        return new
    for row in rows:
        w=tuple(map(int,row['input_word'].split()))
        j=int(row['mark'])
        c=replay(w)
        assert stock(c)==list(map(int,row['stocks_before'].split()))
        assert pending(c)==tuple(map(int,row['pending_before'].split()))
        y=replay(w+(j,))
        assert stock(c)[j]-stock(y)[j]==int(row['debit'])
    print('PASS sign product',parity,'all 108 projected transitions from 63 representative Histories. Supplied marked steps only.')
    # Countercheck the other marks with the same sector. These calls are never promoted into the observer history.
    extra=Counter()
    profiles={tuple(map(int,row['input_word'].split())) for row in rows}
    assert len(profiles)==63
    for w in sorted(profiles):
        c=replay(w)
        for j in J:
            if decision((tuple(stock(c)),pending(c)),j) is not None:continue
            probe=G.fixed_frame_row(replace(c,marked=str(j)),S,K,sector(sign[j]),geom,corridor='R2',retained_sector_declaration=desc)
            assert probe['conditional_geometry_preserved'] and not probe['native_instance_verified']
            item,=probe['outputs'].values()
            extra[tuple((stock(c)[j],stock(c)[j-1]))]+=1
    assert sum(extra.values())==270
    print('PASS same declared frame sector also accepted all 270 marks excluded by the continuing comparison. No native selection inferred.')
    A=(1,4,0,3,2);B=(1,4,0,3,5)
    a,b=replay(A),replay(B)
    assert stock(a)==stock(b)==[5,5,8,5,5,8]
    assert [decision((tuple(stock(c)),pending(c)),2) for c in (a,b)]==[3,0]
    u,v=replay(A+(2,5)),replay(B+(2,2))
    assert u.nodes==v.nodes and u.connections==v.connections and u.history!=v.history
    print('PASS silence at 2 versus 5 leaves identical holdings but a different next debit at 2. Full QMO logs remain distinct.')
    # Reach synchronized n=2 using the already checked comparison, with no reset or new phase input.
    common=(1,4,0,3,2,5,2,5,1,4,3,0)
    c=replay(common)
    assert pending(c)==(1,4) and stock(c)==[8,5,5,8,5,5]
    probe=G.fixed_frame_row(replace(c,marked='2'),S,K,sector(sign[2]),geom,corridor='R2',retained_sector_declaration=desc)
    item,=probe['outputs'].values()
    assert stock(c)[1:3]==[5,5] and stock(item['configuration'])[1:3]==[8,2]
    assert decision((tuple(stock(c)),pending(c)),2) is None
    print('PASS premature site 2 advance at update 2. The frame sector accepts it even though the incoming pair gradient is zero.')
    pref=[]
    def seek(w):
        assert len(w)<6
        c=replay(common+w)
        x=tuple(stock(c))
        for j in J:
            value=decision((x,pending(c)),j)
            if value is None:continue
            y=replay(common+w+(j,))
            if j==2:
                assert 3 in w and value==3 and x[1:3]==(5,8) and stock(y)[1:3]==[8,5]
                pref.append(w+(j,))
            else:seek(w+(j,))
    seek(())
    assert Counter(map(len,pref))=={2:1,3:2,4:3,5:4,6:4}
    print('PASS 14 projected first-hit prefixes after recorded preparation. Each predicts 3/36. QMO native verification false.')
