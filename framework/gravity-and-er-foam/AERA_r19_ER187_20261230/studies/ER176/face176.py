"""Check existing transfers before T7 on the archived H2 grid.

The sampled T5 and T6 conductivities are held fixed for the two-matrix
calculation. No Genesis positions or native closure actions are inferred.
"""
from pathlib import Path
from itertools import combinations
import sys
import numpy as np
from surface176 import source


def recorded_calls(ns, enabled):
    """Capture only the T5 and T6 inventory calls, including both hosts."""
    redistribute = ns['conservative_redistribute']
    entry = ns['run_T']
    calls = {5:[], 6:[]}
    def observe(frame, event, arg):
        if event == 'call' and frame.f_code is redistribute.__code__:
            assert frame.f_back.f_code is entry.__code__
            stage = {310:5, 329:6}.get(frame.f_back.f_lineno)
            if stage is not None:
                vals = frame.f_locals
                calls[stage].append((vals['a'].copy(),vals['strength'],vals['conductivity'].copy()))
        return None
    old = sys.gettrace()
    try:
        sys.settrace(observe)
        _,_,_,snap = entry(2,enabled,True)
    finally:
        sys.settrace(old)
    edge = {}
    for j in (5,6):
        assert len(calls[j]) == 2
        before,g,c = calls[j][0]
        assert all(np.array_equal(a,b) for a,b in zip(*calls[j]))
        assert np.array_equal(before, snap[f'T{j-1}']['C'])
        assert np.array_equal(redistribute(before,g,c),snap[f'T{j}']['C'])
        assert c.shape == (32,32,32) and np.min(c)>=0 and g>0
        faces = []
        for axis in range(3):
            prev = c.take(range(c.shape[axis]-1),axis=axis)
            after = c.take(range(1,c.shape[axis]),axis=axis)
            sides = (g/6)*(0.5*(prev+after))
            assert np.all(sides>0)
            faces.append(sides)
        assert sum(x.size for x in faces)==95232
        edge[j] = faces
    return edge


def audit(root):
    if not __debug__:
        raise RuntimeError('Assertions required')
    ns = source(root)
    for enabled in (True,False):
        edge = recorded_calls(ns,enabled)
        count = 0
        for a,b in combinations(range(3),2):
            for p,q in ((0,0),(0,1),(1,0),(1,1)):
                # Start at corner (p,q). The other axes are fixed.
                def side(j,axis,other,offset):
                    return edge[j][axis].take(range(offset,offset+31),axis=other)
                ab = side(5,a,b,q) * side(6,b,a,1-p)
                ba = side(5,b,a,p) * side(6,a,b,1-q)
                assert np.all(ab>0) and np.all(ba>0)
                count += ab.size
        assert count==369024
        print('PASS', 'primary' if enabled else 'pair ablation',
              'T5, T6 both replay exactly. 95,232 positive sides per stage.',
              f'{count:,} directed face diagonals have both two-side contributions positive.')


if __name__=='__main__':
    audit(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent)
