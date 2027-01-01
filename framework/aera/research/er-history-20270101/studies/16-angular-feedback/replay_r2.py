"""Optional numerical diagnostic. Run python3 -I -B replay_r2.py /path/to/MK-ULTRA with NumPy."""
import ast
import csv
import json
import sys
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from typing import Dict, List

import numpy as np

if not __debug__:
    raise RuntimeError("Enable Python assertions")
base = Path(sys.argv[1])
prefix = 'framework/gravity-and-er-foam/AERA_r19_ER33_20261227/sources/H2/'
collections = 'framework/astraeus-supporting-frameworks/collections/'
runner = prefix + 'RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt'
inp = collections + 'out-845f9bdfef8b5ea09720a1dbcec05a97__8720bb69cde0/MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/SOURCE_INPUTS/phase3_ready_pipeline.json'
log = prefix + 'LEDGER/R0_R7_three_cycle_metrics.csv'
extension = collections + 'out-1a0dc5060b215fc1bbe757942981d320__ebf64b1bb2ae/ASTRAEUS_DM_WIND_TUNNEL_E043_MULTI_HISTORY_HYDROGEN_Q_FIBER/RUN_T_WITH_INHERITED_ENV_EXTENSION.py'
signatures = {
    runner:'639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f',
    inp:'bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef',
    log:'89937445406eeec3a7988f2a2a93106d64a172c918ec78f46b64cfb9fefff8de',
    extension:'068bccb1ca076b1384896c538a521b28d440893b04b4a3da0ac1a2e110fb8250'
}
source = {p: (base/p).read_bytes() for p in signatures}
for path,digest in signatures.items():
    assert sha256(source[path]).hexdigest() == digest, path
pipeline = json.loads(source[inp])
q = Fraction(str(pipeline['regions']['T6']['environmental_effects']['coupling_interface_exposure']))
assert q == Fraction(3,25)
record = {(int(row['cycle']), row['metric']): Fraction(row['value'])
          for row in csv.DictReader(source[log].decode().splitlines())}
for n in (1,2,3):
    assert record[n,'gross_exchange_A_to_B_fraction'] == record[n,'gross_exchange_B_to_A_fraction'] == Fraction('0.03953317524712755')
    assert record[n,'net_inventory_change_A_fraction'] == record[n,'net_inventory_change_B_fraction'] == 0
    assert record[n,'stable_pair_edge'] == 1
print("PASS archived ledger has equal positive gross exchange, zero inventory offsets, and a surviving pair in each cycle")

# Parse the reviewed, pinned definitions. No top-level setup from either source runs.
fn = {node.name: node for path in [runner,extension] for node in ast.parse(source[path]).body if isinstance(node,ast.FunctionDef)}
cycle = next(n for n in fn['run_R'].body if isinstance(n,ast.For))
writes = sorted((n.lineno,ast.unparse(n)) for n in ast.walk(cycle) if isinstance(n,ast.Subscript)
                and isinstance(n.ctx,ast.Store) and getattr(n.value,'id',None) in ('A','B'))
assert writes == [(407,"A['C']"),(408,"B['C']")]
assert [ast.dump(n) for n in fn['run_T'].body[2:]] == [ast.dump(n) for n in fn['run_T_with_env'].body[2:]]
assert ast.dump(fn['run_T'].body[0]) == ast.dump(fn['run_T_with_env'].body[0])
print("PASS pinned sources. R2 only updates manifold stocks. E043 initializes fresh manifolds and accepts inherited environment")

shape = (4,1,1)
def field(*x):
    return np.array(x, dtype=np.float64).reshape(shape)
one = np.ones(shape)
mask = field(0,1,1,1)
ch = {k:one for k in ('environment_admissibility','redistribution_resistance','core_persistence_protium',
                    'open_shell_vacancy_1s1','chirality_abs_admissibility','pair_closure_topology_H2','occupancy_load_1e')}
ch.update(closure_topology=mask, shell_occupancy_1s=mask)
X,Y,Z = np.indices(shape)%2
ns = dict(np=np, List=List, Dict=Dict, CH=ch, CHI=one, P1=pipeline,
          PX=X, PY=Y, PZ=Z, CIDX=one.astype(np.int8), SHAPE=shape, ER=np.ones((7,2,2,2,2,2)))
names = 'normalize01 clip01 geomean_fields weighted_mean corr boundary_strength conservative_redistribute er_gain new_h new_env run_R run_T_with_env'.split()
exec(compile(ast.Module(body=[fn[n] for n in names],type_ignores=[]),'<verified helpers>','exec'),ns)

def trial(perturbation):
    twins = [dict(P=one, C=one+sign*perturbation, closure=mask, shell=mask, chi=one) for sign in (1,-1)]
    return ns['run_R'](twins,ns['new_env'](),3,True,True)

def reread(env):
    states,new_env,_,_ = ns['run_T_with_env'](initial_env=env)
    assert np.array_equal(states[0]['C'], states[1]['C'])
    returned,_,_,_,snap = ns['run_R'](states,new_env,3,True,True)
    return [s[k] for s in states+returned for k in ('C','P','shell','closure','chi')] + [snap['1']['surface']]

def maxgap(left,right):
    assert len(left) == len(right)
    return max(float(np.max(np.abs(a-b))) for a,b in zip(left,right))

# Tolerance for floating arithmetic only. Analytic results are checked independently.
tol = np.finfo(float).eps * len(mask)**2
zero = np.zeros_like(one)
ref,context,ledger,edge,snapshots = trial(zero)
assert edge
assert all(np.array_equal(s['surface'],mask) for s in snapshots.values())
assert all(e['value']==1 for e in ledger if e['metric']=='stable_pair_edge')
reference = reread(context)
probes = [field(0,1,-1,0),field(0,0,1,-1)]
columns = []
errors = []
for v in probes:
    states,env,logbook,ok,snap = trial(v)
    assert ok and all(np.array_equal(ss['surface'],mask) for ss in snap.values())
    assert [(e['cycle'],e['stage'],e['metric']) for e in ledger] == [(e['cycle'],e['stage'],e['metric']) for e in logbook]
    ledger_err = max(abs(a['value']-b['value']) for a,b in zip(ledger,logbook))
    env_err = maxgap(context.values(),env.values())
    snapshot_err = max(maxgap(snapshots[n].values(),snap[n].values()) for n in snapshots)
    raw = [(s['C']-r['C']) for s,r in zip(states,ref)]
    raw_err = maxgap(raw, [sign*float((1-2*q)**3)*v for sign in (1,-1)])
    next_err = maxgap(reference,reread(env))
    errors.append([ledger_err,env_err,snapshot_err,raw_err,next_err])
    columns.append(raw[0].ravel())
assert np.max(errors) < tol
assert np.linalg.matrix_rank(np.stack(columns,axis=1)) == 2
print("PASS four-cell probes. A surviving pair retains two independent raw stock columns with factor (19/25)^3")
print("Maximum absolute errors across both probes for ledger, environment, snapshots, raw factor, and fresh E043 intake plus R replay")
print(' '.join('%.5g'%v for v in np.max(errors,axis=0)))

# Positive control with the same total inventories and stock sum but a different exposure profile.
_,_,changed,_,_ = trial(field(-1,1,0,0))
def contrast(items):
    row = {e['metric']:e['value'] for e in items if e['cycle']==1}
    return row['gross_exchange_A_to_B_fraction'] - row['gross_exchange_B_to_A_fraction']
assert abs(contrast(changed)-float(q/2)) < tol and contrast(ledger) == 0
print("PASS changing stocks across unequal exposures makes the directed ledger respond by 3/50 in cycle 1")
