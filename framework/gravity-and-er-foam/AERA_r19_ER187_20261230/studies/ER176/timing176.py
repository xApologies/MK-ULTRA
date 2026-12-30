"""Compare the same two inventory positions at T4 exit and T7 exit.

This diagnostic changes only two array positions in one host. It does
not assert realizability of the trial input or identify Genesis sites.
"""
from pathlib import Path
import sys
import numpy as np
from surface176 import source


def audit(root):
    if not __debug__:
        raise RuntimeError('Assertions required')
    ns = source(root)
    entry = ns['run_T']
    kx = ns['P1']['regions']['T6']['environmental_effects']['coupling_interface_exposure']
    for enabled in (True,False):
        hosts, env, _, snap = entry(2,enabled,True)
        def run(h,e):
            return ns['run_R'](h,e,3,enabled,True)
        out,_,_,_,r = run(hosts,env)
        surface = r['1']['surface']
        flux = kx*surface*hosts[0]['C']
        i,j = flux.argmax(),flux.argmin()
        p,q = (np.array(np.unravel_index(k,flux.shape)) for k in (i,j))
        assert np.abs(p-q).sum() > 4
        sites = np.moveaxis(np.indices(flux.shape),0,-1)
        distances = np.minimum(np.abs(sites-p).sum(axis=-1),np.abs(sites-q).sum(axis=-1))
        face = (np.abs(sites-p).sum(axis=-1)==2)&(np.abs(sites-p).max(axis=-1)==1)
        assert np.count_nonzero(face)==12
        visited = []
        def intervene(frame,event,arg):
            if frame.f_code is not entry.__code__:
                return None
            if event=='line' and frame.f_lineno==308:
                c = frame.f_locals['states'][0]['C']
                assert np.array_equal(c,snap['T4']['C'])
                c.flat[[i,j]] = c.flat[[j,i]]
                visited.append(True)
            return intervene
        old = sys.gettrace()
        try:
            sys.settrace(intervene)
            trial, env2, _, snap2 = entry(2,enabled,True)
        finally:
            sys.settrace(old)
        assert visited == [True]
        for stage,steps in (('T5',1),('T6',2),('T7',2)):
            diff = snap2[stage]['C']-snap[stage]['C']
            assert np.array_equal(diff!=0,distances<=steps)
            assert np.count_nonzero(diff)==(11 if steps==1 else 35)
            assert np.count_nonzero(diff[face]<0)==(0 if steps==1 else 12)
            assert np.array_equal(snap2[stage]['env_adj_memory'],snap[stage]['env_adj_memory'])
        early = run(trial,env2)[0]
        after = hosts[0]['C'].copy()
        after.flat[[i,j]]=after.flat[[j,i]]
        late = run([dict(hosts[0],C=after),hosts[1]],env)[0]
        assert np.all(early[0]['C'][face] < out[0]['C'][face])
        assert np.array_equal(late[0]['C'][face],out[0]['C'][face])
        print('PASS', 'primary' if enabled else 'pair ablation',
              'earlier swap at T4 exit changes 11, 35, 35 host A values at T5, T6, T7.',
              'Of 12 face diagonals, 0, 12, 12 change.',
              'After R pass 3: 12 changed for T4 swap, 0 for T7 swap.')


if __name__=='__main__':
    audit(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent)
