"""ER175. T7 to R2 source positions and the two-host permutation test.

Run in an ER175 bundle with qmo, inputs and records or pass the path to
the extracted ER174 bundle. Requires NumPy. Reversal reindexes a returned
list as a code diagnostic. It does not instantiate another admitted
Genesis transport, promote a host name to an append ID or fit a parameter.
"""
from __future__ import annotations
import ast
import csv
import json
import sys
from pathlib import Path
import numpy as np


def source(root):
    archive = root / 'records'
    arrays = root / 'inputs'
    text = (root / 'qmo' / 'MK43U_H2_concurrent_traversal_reconstructed.py.txt').read_text(encoding='utf8')
    def read(name):
        return json.loads((archive / name).read_text(encoding='utf8'))
    ns = dict(np=np, H_DIR=arrays, ER_DIR=arrays,
              P1=read('phase3_ready_pipeline.json'), H_MANIFEST=read('hydrogen_v2_manifest.json'))
    # The inherited annotation handling leaves no dependency on output code.
    # Preserve the original line numbers and omit the archive generator.
    part = '\n'*64 + ''.join(text.splitlines(keepends=True)[64:533])
    tree = ast.parse(part)
    nt = {n.name:n for n in tree.body if isinstance(n,ast.FunctionDef)}
    for k in ('run_T', 'run_R'):
        assert not any(isinstance(n, ast.Subscript) and ast.unparse(n.slice)=="'label'" for n in ast.walk(nt[k]))
    exec(compile(part, 'archived_H2.py', 'exec'), ns)
    return ns


def observe(ns, hosts, env, enabled):
    run = ns['run_R']
    taken = {}
    def watch(frame,event,arg):
        if frame.f_code is not run.__code__:
            return None
        # Observe both flux arrays before either inventory is reassigned.
        if event=='line' and frame.f_lineno==407:
            z = frame.f_locals
            c = z['cycle']
            assert c not in taken
            a,b = z['A'],z['B']
            assert a is z['states'][0] and b is z['states'][1]
            for field,target in [('F_AB',a),('F_BA',b)]:
                assert np.array_equal(z[field],z['kx']*z['surface']*target['C'])
                assert np.any(z[field]>0)
            assert np.array_equal(z['F_AB'],z['F_BA'])
            taken[c] = ((a['label'],b['label']), z['F_AB'].copy(), z['F_BA'].copy())
        return watch
    previous=sys.gettrace()
    sys.settrace(watch)
    try:
        result = run(hosts,env,3,enabled,True)
    finally:
        sys.settrace(previous)
    assert list(taken)==[1,2,3]
    return result,taken


def compare(left,right):
    assert left.keys()==right.keys()
    for k in left:
        assert np.array_equal(left[k],right[k]), k


def audit(root):
    if not __debug__:
        raise RuntimeError('Assertions required')
    ns = source(root)
    for enabled, filename in ((True,'R0_R7_three_cycle_metrics.csv'),(False,'PAIR_CLOSURE_ABLATION_R0_R7.csv')):
        hosts,env,_,_=ns['run_T'](2,enabled,enabled)
        labels = ('H_A','H_B')
        assert tuple(s['label'] for s in hosts)==labels
        fields = {'C','shell','P','closure','adj','chi'}
        for host in hosts:
            assert set(host)==fields|{'label'}
        assert all(np.array_equal(hosts[0][k],hosts[1][k]) for k in fields)
        (out,state,ledger,edge,snap),orig = observe(ns,hosts,env,enabled)
        (rev,state2,ledger2,edge2,snap2),perm = observe(ns,hosts[::-1],env,enabled)
        with (root/'records'/filename).open(encoding='utf-8-sig',newline='') as f:
            recorded = list(csv.DictReader(f))
        assert len(ledger)==len(recorded)==108 and ledger==ledger2
        for row,ref in zip(ledger,recorded,strict=True):
            assert row==dict(stage=ref['stage'],cycle=int(ref['cycle']),metric=ref['metric'],value=float(ref['value']))
        for x,y in zip(out,rev[::-1],strict=True):
            compare(x,y)
        compare(state,state2)
        assert edge==edge2==enabled
        for c in range(1,4):
            assert orig[c][0]==labels and perm[c][0]==labels[::-1]
            assert all(np.array_equal(orig[c][j],perm[c][j]) for j in (1,2))
            compare(snap[str(c)],snap2[str(c)])
            assert np.any(snap[str(c)]['candidate'])==enabled
            assert next(r['value'] for r in ledger if r['cycle']==c and r['metric']=='stable_pair_edge')==float(enabled)
        print('PASS',filename,'six equal T7 arrays per host. In all three passes reindexing exchanges source names at R2, preserves both flux arrays, five snapshot fields, 108 ledger rows and final environment. Output host records follow the permutation.')
    # Only the unordered pair is invariant under this representation change.
    assert frozenset(labels)==frozenset(labels[::-1]) and labels!=labels[::-1]
    print('PASS The unordered host pair is invariant. A specific slot-to-label assignment is not.')


if __name__=='__main__':
    audit(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent)
