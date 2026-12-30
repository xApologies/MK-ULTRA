"""ER174. Replay the archived H2 model, then audit the memory at entry.

Requires NumPy. Run verify.py first to authenticate the bundled sources.
Only the archived definitions and their source arrays are used. Neither the
original runner's file writes nor its CLI/output section are executed.
A formal binary word tests the recorded memory formulas under branch labels.
It does not assert that each word is dynamically realizable at P1 or in H2.
"""
import ast
import csv
import json
from itertools import product
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np

ROOT = Path(__file__).resolve().parent
REC = ROOT / 'records'
ARRAY = ROOT / 'inputs'
RUNNER = ROOT / 'qmo' / 'MK43U_H2_concurrent_traversal_reconstructed.py.txt'


def read_json(name):
    p = REC / name
    if not p.exists():
        p = ARRAY / name
    return json.loads(p.read_text(encoding='utf-8'))


def table(name):
    with (REC / name).open('r', encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def definitions():
    src = RUNNER.read_text(encoding='utf-8')
    lines = src.splitlines(keepends=True)
    # The original array reads and both functions are retained without edits.
    # The namespace replaces hardcoded paths and supplies already-loaded metadata.
    env = dict(np=np, Dict=Dict, Tuple=Tuple, List=List, H_DIR=ARRAY, ER_DIR=ARRAY,
               P1=read_json('phase3_ready_pipeline.json'),
               H_MANIFEST=read_json('hydrogen_v2_manifest.json'))
    code = ''.join(lines[64:533])
    exec(compile(code, str(RUNNER), 'exec'), env)
    # Extract the model's own factors, without assigning new strengths.
    assignments = {n.lineno:n for n in ast.walk(ast.parse(src))
                   if isinstance(n, (ast.Assign, ast.AugAssign))}
    survival = ast.literal_eval(assignments[509].value.left.left)
    failure = ast.literal_eval(assignments[512].value)
    relaxation = ast.literal_eval(assignments[517].value)
    m = env['P1']['regions']['T3']['environmental_effects']['corridor_memory']
    assert 0 < m < 1 and 0 < survival < failure == relaxation < 1
    return env, m, survival, failure, relaxation


def run_observed(model,states,env,pair):
    # Retain raw inputs on entry and after R2 without changing the formulas.
    import sys
    src = RUNNER.read_text(encoding='utf-8').splitlines()
    first = next(i for i,line in enumerate(src,1) if line.startswith("def run_R("))
    func = model["run_R"]
    offset = first-func.__code__.co_firstlineno
    watch = {}
    def observe(frame, event, arg):
        if frame.f_code is not func.__code__:
            return None
        line = frame.f_lineno+offset
        if event=='line' and line in (383,424):
            scope = frame.f_locals
            i = scope['cycle']
            if (i,line) in watch:
                return observe
            if line==383:
                data = {key+'.'+k:v.copy() for key in ('A','B','env')
                        for k,v in scope[key].items() if isinstance(v,np.ndarray)}
            else:
                data = {k:scope[k].copy() for k in ('surface','F_AB','F_BA','exchange_map')}
                data.update({k+'.after':scope[k]['C'].copy() for k in ('A','B')})
            watch[i,line] = data
        return observe
    prev = sys.gettrace()
    sys.settrace(observe)
    try:
        result=func(states,env,3,pair,True)
    finally:
        sys.settrace(prev)
    assert len(watch)==6
    for line in (383,424):
        for key in watch[1,line]:
            first, second, third = [watch[i,line][key] for i in (1,2,3)]
            if key.startswith('env.'):
                assert len({w.tobytes() for w in (first,second,third)})==3
            else:
                assert np.array_equal(second,third),key
    for i in (1,2,3):
        row=watch[i,424]
        assert np.array_equal(row['F_AB'],row['F_BA'])
        prior = env['corridor_memory'] if i==1 else result[-1][str(i-1)]['env_corridor']
        assert np.array_equal(watch[i,383]['env.corridor_memory'],prior)
    print('PASS Within this run, passes 2 and 3 agree on both incoming hosts, surface, both exchange arrays, exchange map and both updated inventories. Each of four incoming environment arrays distinguishes all passes.')
    return result



def replay():
    if not __debug__:
        raise SystemExit('Run without -O. Assertions are part of the replay.')
    model, m, a, b, d = definitions()
    all_entries, comparisons, word_checks = [], 0, 0
    for pair in (True, False):
        label = 'primary' if pair else 'pair disabled'
        t_csv = 'T0_T7_stage_metrics.csv' if pair else 'PAIR_CLOSURE_ABLATION_T0_T7.csv'
        r_csv = 'R0_R7_three_cycle_metrics.csv' if pair else 'PAIR_CLOSURE_ABLATION_R0_R7.csv'
        states, env, _, _ = model['run_T'](2, pair, pair)
        # Enable observation of the disabled control's intermediate arrays too.
        # Confirm every returned ledger value against the original archive.
        _, _, history, _, snap = run_observed(model, states, env, pair)
        archived = table(r_csv)
        assert len(archived) == len(history) == 108
        for x, y in zip(history, archived, strict=True):
            assert (x['cycle'], x['stage'], x['metric']) == (
                int(y['cycle']), y['stage'], y['metric'])
            assert float(x['value']) == float(y['value']), (label, x, y)
        rows = {(int(r['cycle']), r['stage'], r['metric']):float(r['value'])
                for r in archived}
        assert len(rows) == len(archived)
        prior, = [r for r in table(t_csv) if r['stage']=='T7']
        memory = [env['corridor_memory']] + [snap[str(i)]['env_corridor'] for i in range(1,4)]
        means = [float(np.mean(v)) for v in memory]
        assert means[0] == float(prior['environment_corridor_memory_mean'])
        assert means[1:] == [rows[i,'R7','environment_corridor_memory_mean'] for i in range(1,4)]
        # Pass 1 starts from T7. Passes 2 and 3 start from R7 of passes 1 and 2.
        # The final R7 is terminal. It is not counted as a fourth entry.
        all_entries.extend(means[:3])
        surface = snap['1']['surface']
        assert all(np.array_equal(surface, r['surface']) for r in snap.values())
        # Use the *supplied* pair channel for this mask in both runs.
        # The disabled runner separately zeros its effective candidate input.
        raw_pair = model['CH']['pair_closure_topology_H2']
        mask = (raw_pair == 0) & (surface > 0)
        cells = [tuple(map(int, xyz)) for xyz in np.argwhere(mask)]
        assert cells == [(0,31,0), (0,31,31), (31,31,0)]
        assert len(cells) == 3 and surface.size == 32768
        S = surface[mask]
        start = memory[0][mask]
        observed = []
        for i in range(1,4):
            current = memory[i]
            candidate = snap[str(i)]['candidate']
            assert np.all(candidate[mask] == 0)
            assert np.all(model['normalize01'](candidate)[mask] == 0)
            M = (1-m)*memory[i-1] + m*surface
            assert float(np.mean(M)) == rows[i,'R3','persistent_coupling_memory_mean']
            assert np.all(M[mask] > 0)
            survived = rows[i,'R7','stable_pair_edge']
            assert survived == int(pair) == rows[i,'R6','pair_corridor_survives']
            observed.append(bool(survived))
            pred_s, pred_f = d*(a*M[mask]), d*(b*M[mask])
            assert np.all(pred_s < pred_f)
            assert np.array_equal(current[mask], pred_s if survived else pred_f)
            assert np.all(current[mask] != (pred_f if survived else pred_s))
            comparisons += len(cells)
            assert int(np.count_nonzero(current != d*(b*M))) == (32767 if pair else 0)
            # Test all scalar words at this depth, using only the inherited
            # T7 memory and the fixed surface as reference. Keep the source
            # multiplication order. No tolerance or classifier is fitted.
            outputs = {}
            for word in product((False, True), repeat=i):
                v = start.copy()
                for gate in word:
                    v = d*((a if gate else b)*((1-m)*v + m*S))
                outputs[word] = v
            for j in range(len(cells)):
                values = [v[j] for v in outputs.values()]
                assert len(set(values)) == 2**i
                matches = [word for word,v in outputs.items() if v[j]==current[mask][j]]
                assert matches == [tuple(observed)]
                assert current[mask][j] == (min(values) if survived else max(values))
                word_checks += 1
        print('PASS', label, '108 matched rows. Entry means', *means[:3])
    assert len(set(all_entries)) == 6
    assert comparisons == word_checks == 18
    print('PASS 216 exact float ledger comparisons. Six distinct incoming means.')
    print('PASS 18 scalar branch comparisons at all three zero-pair positive-surface cells.')
    print('PASS 2, 4, 8 distinct scalar outcomes at depths 1, 2, 3 in both fixtures.')
    print('PASS All-survive and all-fail prefixes uniquely match at each cell and depth.')


if __name__ == '__main__':
    replay()
