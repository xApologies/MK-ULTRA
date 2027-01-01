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

# Same retained-sector test as study 20, now with both successive rounds.
# Submitting each next marker is an external schedule. No marker is selected here.
import itertools,collections
with (here.parent/'input/all_steps.csv').open(encoding='utf8',newline='') as f:
    moves={(q['phase_before'],q['mark']):q for q in csv.DictReader(f)}
def layer(q,word=''):
    if len(word)==6:
        yield word
        return
    for z,mk in moves:
        if q!=z or mk in word:continue
        i=int(mk)
        yield from layer(q[:i]+str((int(q[i])-1)%3)+q[i+1:],word+mk)
words=[a+b for a,b in itertools.product(layer('012012'),layer('201201'))]
assert len(words)==400
def pay(w):
    q='012012';out=''
    for mk in w:
        if int(moves[q,mk]['debit']):out+=mk
        i=int(mk);q=q[:i]+str((int(q[i])-1)%3)+q[i+1:]
    return out
for sign in (-1,1):
    S={name:N.Primitive(name,sign,powers[i],0,True) for i,name in enumerate(names)}
    initial=tuple((v,names[(2*int(v))%6]) for v in nodes)
    connections=tuple((a,b,powers[2*(int(b)-int(a))%6]) for a,b in edges)
    c=N.Decorated('normalized circle control','normalized round control',F(1),initial,edges,connections,nodes[0])
    cache={'':c}
    for word in words:
        for k in range(1,13):
            sub=word[:k]
            if sub not in cache:
                state=run(cache[sub[:-1]],int(sub[-1]))
                assert ''.join(t.site for t in state.history)==sub
                cache[sub]=state
    print('PASS sign',sign,'primitive calls across the prefix tree',len(cache)-1,flush=True)
    for k in (6,11,12):
        keys=collections.defaultdict(set); signatures=collections.defaultdict(set)
        for word in words:
            w=word[:k]
            state=cache[w]
            if k in (6,12): assert state.connections==connections
            # Keep a common query marker to compare endpoint marginals, not a new update.
            key=N.endpoint_key(replace(state,marked='0'))
            keys[key].add(pay(w))
            signatures[key].add(w[0])
        count={6:1,11:2,12:1}[k]
        assert len(keys)==count
        assert all(len(z)==(6 if k==6 else 36) for z in keys.values())
        assert all(z=={'1','4'} for z in signatures.values())
        print('PASS after',k,'marks, aligned endpoint keys',len(keys),'both first donors per key, paid histories per key',len(next(iter(keys.values()))))
    assert len({cache[word].history for word in words})==400
print('PASS fixed geometry. The source records the supplied order but never certifies a native instance in this test.')

