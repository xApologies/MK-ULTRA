"""Sensitivity of the archived H2 R loop to two inventory permutations.

The inputs are diagnostics on the executable equations, with no claim that
the permuted T7 records are realizable or that array indices are Genesis sites.
Use the original source and inputs under qmo, records and inputs.
"""
from __future__ import annotations
from pathlib import Path
import sys, json
import numpy as np


def source(root):
    arrays = root / 'inputs'
    def read(name):
        return json.loads((root / 'records' / name).read_text(encoding='utf8'))
    filename = root / 'qmo' / 'MK43U_H2_concurrent_traversal_reconstructed.py.txt'
    text = filename.read_text(encoding='utf8').splitlines(keepends=True)
    ns = dict(np=np, H_DIR=arrays, ER_DIR=arrays,
              P1=read('phase3_ready_pipeline.json'), H_MANIFEST=read('hydrogen_v2_manifest.json'))
    # Keep functions and source arrays. Omit the archive writer and original file paths.
    part = '\n'*64 + ''.join(text[64:533])
    exec(compile(part, 'archived_H2.py', 'exec'), ns)
    return ns


def changed(x, y):
    return set(np.flatnonzero(x != y))


def audit(root):
    if not __debug__:
        raise RuntimeError('Assertions required')
    ns = source(root)
    kx = ns['P1']['regions']['T6']['environmental_effects']['coupling_interface_exposure']
    for enabled in (True, False):
        hosts, env, _, _ = ns['run_T'](2, enabled, enabled)
        def run(h, n):
            return ns['run_R'](h, env, n, enabled, True)
        reference = [run(hosts,n) for n in (1,2,3)]
        surf = reference[0][4]['1']['surface']
        c, d = [s['C'] for s in hosts]
        assert c.shape == d.shape == surf.shape == (32,32,32)
        assert np.array_equal(c, d)
        flux = kx * surf * c
        f = np.argsort(flux,axis=None)
        j = f[0]
        assert surf.flat[j] == 0 and flux.flat[j] == 0
        for rank in (1,2):
            i = f[-rank]
            assert all(np.count_nonzero(flux == flux.flat[p]) == 1 for p in [i,j])
            trial_c = c.copy()
            trial_c.flat[[i,j]] = c.flat[[j,i]]
            trial = [dict(hosts[0], C=trial_c), hosts[1]]
            before = 2*flux
            after = kx*surf*trial_c + flux
            assert changed(before, after) == {i}
            assert before.min() == after.min() == 0
            if rank == 1:
                assert after.max() < before.max()
            else:
                assert after.max() == before.max()
            normalized = ns['normalize01']
            outside = changed(normalized(before), normalized(after)) - {i,j}
            assert len(outside) == (c.size-2 if rank == 1 else 0)
            for n,(ref, _, _, edge, snap) in enumerate(reference, 1):
                out, _, _, new_edge, new_snap = run(trial,n)
                assert edge == new_edge == enabled
                for a in (snap,new_snap):
                    assert np.array_equal(surf, a[str(n)]['surface'])
                support = [changed(a['C'], b['C']) for a,b in zip(ref,out)]
                assert support == [{i,j},{i}]
                old, new = [a[str(n)]['candidate'] for a in [snap,new_snap]]
                effect = changed(old,new)
                nonlocal_effect = effect - {i,j}
                if enabled:
                    assert i in effect and j not in effect
                    assert len(nonlocal_effect) == (32763 if rank == 1 else 0)
                    assert np.count_nonzero(new > old) == len(nonlocal_effect)
                else:
                    assert not effect
            print('PASS', 'primary' if enabled else 'pair ablation',
                  'rank', rank, 'swap flat indices', i, j,
                  'in each of three R prefixes: changed C(A), C(B)', *(len(x) for x in support),
                  'changed R4 total, outside swap', len(effect), len(nonlocal_effect),
                  'unchanged pair decision', edge)


if __name__=='__main__':
    audit(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent)
