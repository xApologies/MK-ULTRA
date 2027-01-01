"""Original H2 control, source verification and exact fraction comparison.
Usage from root: python -I -B exposure/replay_all.py /path/to/pinned/repository
"""
from pathlib import Path
import sys,runpy,itertools
import numpy as np
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
# Run the two-prefix check first. This verifies source bytes and constructs the reviewed isolated control.
H=runpy.run_path(str(here.parent/'history'/'replay_h2.py'))
C=runpy.run_path(str(here/'check_exposure.py'))
ns,one,mask,off,col,close=(H[k] for k in ['ns','one','mask','off','col','close'])
words=C['words']
def view(c,env):
    # Fixed groups by conserved chain. Opposite slot is reversed vs history/replay_h2.py.
    x,y=col(c[1],c[5],c[0]),col(c[2],c[4],c[3])
    assert x.sum()==y.sum()==18
    states=[dict(P=off,C=z,shell=mask,closure=mask,chi=one,label=label) for z,label in [(x,'A'),(y,'B')]]
    _,ret,log,surv,snap=ns['run_R'](states,env,cycles=1)
    assert surv and np.array_equal(snap['1']['surface'],mask)
    l={r['metric']:r['value'] for r in log}
    return ret,snap['1']['candidate'],l['corridor_candidate_weighted_strength']
cases=steps=0
modes=[c+(6,) for n in range(6) for c in itertools.combinations(range(1,6),n)]+['debits']
for mode in modes:
    for word,series in words.items():
        rows=C['selected'](series,mode)
        env=ns['new_env']()
        for i,(loads,_,pair) in enumerate(rows):
            env,K,value=view(loads,env)
            d,(p,q),z=C['evolve'](rows[:i+1])
            close(env['adj_memory'].item(0)-env['adj_memory'].item(1),float(d))
            close(K,col(p,q,0))
            close(value,float(z))
            steps+=1
        cases+=1
        _,K,value=view(rows[-1][0],ns['new_env']())
        close(K,mask)
        close(value,1)
print('PASS',cases,'order and sampling combinations,',steps,'single-cycle calls plus',cases,'resets')
print('PASS all stored adjacency differences, candidate maps and pooled strengths agree with exact projection')
print('Ledger prefixes supplied to each call. Only the environmental record is returned to the next call.')

