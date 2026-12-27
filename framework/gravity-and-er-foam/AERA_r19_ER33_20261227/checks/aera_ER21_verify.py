"""Reproduce the ER21 T5 evidence check with Python 3.10+ and NumPy.

    python aera_ER21_verify.py MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01.zip

Reads only the named archive inputs. Does not execute archived code or write
files. The replay uses symmetry of the two initialized copies through T5.
The separate nine-site calculation is conditional and uses no numerical grid.
"""
from pathlib import Path
import argparse
import hashlib
import io
import json
import zipfile
from fractions import Fraction
import numpy as np

BASE = "MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/"
SHA = {
    "SOURCE_INPUTS/hydrogen_v2_chirality_field.npy": "e0166dff4da52ea9b839692068b84ecd10017dde2a298d716c8201c3b783e4f4",
    "SOURCE_INPUTS/hydrogen_v2_source_projection_4d.npy": "4275f398bdbc662a5c949afae47945135b8bf9d1c9bad4b4d057fb735c27354f",
    "SOURCE_INPUTS/hydrogen_v2_manifest.json": "7b9c71a77cb135d836d020a5142c624f79a5cd4817c3dfbb2d8e2e5f9ee91da0",
    "SOURCE_INPUTS/er_foam_chirality_tensor_7x2x2x2x2x2.npy": "a2154a2b8ddfdba394e554b6182c681947b961a457f4afe904b73f6e8c2f111a",
    "SOURCE_INPUTS/phase3_ready_pipeline.json": "bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef",
    "LEDGER/T0_T7_stage_metrics.json": "6e67a473bd5fb0eb24a58fca42c31f3c942abcba6ba929d42ae457adf77cb5a2",
    "OUTPUT/T5_TIMESHELL_AND_SHARED_CHIRALITY.npz": "45387a3919ac2443b5ca426e6297a732bb50f190e209a008caaee45fa7732dce",
    "RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py":"639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f",
}

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def read_source(path):
    data = {}
    with zipfile.ZipFile(path) as z:
        for member, expected in SHA.items():
            entry = z.getinfo(BASE + member)
            check(entry.file_size <= 4_000_000, member)
            raw = z.read(entry)
            check(hashlib.sha256(raw).hexdigest() == expected, "File mismatch " + member)
            data[Path(member).name] = raw
    return data

def norm(x):
    lo, hi = x.min(), x.max()
    return (x-lo)/(hi-lo) if hi-lo >= 1e-12 else np.zeros_like(x)

def geometric(*xs):
    return np.exp(sum(np.log(np.clip(v, 1e-12, 1.)) for v in xs) / len(xs))

def edges():
    for k in range(3):
        prefix = (slice(None),)*k
        yield prefix + (slice(None, -1),), prefix + (slice(1, None),)

def boundary(x):
    total, degree = np.zeros_like(x), np.zeros_like(x)
    for i, j in edges():
        gap = abs(x[i]-x[j])
        for end in (i, j):
            total[end] += gap
            degree[end] += 1
    return total/degree

def move(x, strength, cond):
    changes = np.zeros_like(x)
    for i, j in edges():
        flux = (strength/6.)*(.5*(cond[i]+cond[j]))*(x[j]-x[i])
        changes[i] += flux
        changes[j] -= flux
    return x+changes

def replay(data):
    def arr(name):
        return np.load(io.BytesIO(data[name+'.npy']), allow_pickle=False).astype(float)
    def gain(stage, name):
        return params['T'+str(stage)]['environmental_effects'][name]
    params = json.loads(data['phase3_ready_pipeline.json'])['regions']
    names = json.loads(data['hydrogen_v2_manifest.json'])['channel_order']
    fields = dict(zip(names, arr('hydrogen_v2_source_projection_4d')))
    chi = arr('hydrogen_v2_chirality_field')
    tile = arr('er_foam_chirality_tensor_7x2x2x2x2x2')
    coords = tuple(np.indices(chi.shape) % 2)
    def factor(op, branch):
        return tile[(op, *coords, (chi >= 0).astype(int), branch)]
    adm = fields['environment_admissibility']
    resist = fields['redistribution_resistance']
    occ = fields['occupancy_load_1e']
    shell = fields['shell_occupancy_1s']
    base = geometric(fields['core_persistence_protium'],fields['closure_topology'],resist,adm)
    def target(branch):
        f = factor(2,branch)
        return np.clip(base*(f/f.mean()),0,1)
    # Each copy has the same inputs and update. Work with one, doubling only
    # where both enter the same environment.
    def source():
        return (2*(chi*occ))/(1+2*occ)
    def cond():
        return np.clip(adm*(1+.1*memory),0,1.1)
    g = gain(1,'admissibility_amplification')
    env = g*source()
    a = geometric(fields['chirality_abs_admissibility'],adm)
    a = np.clip(a+g*norm(abs(chi))*factor(0,0)*(1-a),0,1)
    memory = g*norm(abs(env))
    g = gain(2,'local_adjacency_weight')
    occ = move(occ,g,cond()*a)
    env = (1-g)*env+g*source()
    grad = norm(boundary(2*occ))
    memory = (1-g)*memory+g*grad
    g = gain(3,'propagation_reinforcement')
    occ = move(occ,g,cond()*a)
    env = (1-g)*env+g*source()
    corridor = gain(3,'corridor_memory')*norm(geometric(
        fields['pair_closure_topology_H2'],adm,geometric(shell,shell)))
    memory = (1-g)*memory+g*norm(grad+corridor)
    pb = gain(4,'persistence_bias_strength')
    kg = gain(4,'knot_admissibility_gain')
    e = gain(4,'chirality_gradient_strength')
    persist = (1-kg)*(pb*target(0))+kg*target(0)
    env = (1-e)*env+e*source()
    memory = (1-pb)*memory+pb*norm(boundary(2*persist))
    occ = move(occ,gain(5,'occupancy_drift_strength'),cond()*resist)
    new_shell = move(shell,gain(5,'shell_mobility_strength'),cond()*adm)
    check(np.any(new_shell!=shell), "Shell unchanged")
    eq = gain(5,'dynamic_equilibrium_gain')
    check(eq==.18, "Unexpected equilibrium gain")
    persist = (1-eq)*persist + eq*target(1)
    g = gain(5,'continuity_gradient_strength')
    env = (1-g)*env+g*source()
    b = boundary(persist)
    fields5 = dict(persistence=persist, timeshell_interface_strength=b,
                   environment_chirality=env, shared_chirality=(env+2*(chi*occ))/(1+2*occ),
                   environment_persistent_memory=eq*norm(2*b)*norm(abs(env)))
    with np.load(io.BytesIO(data['T5_TIMESHELL_AND_SHARED_CHIRALITY.npz']),allow_pickle=False) as d:
        check(set(fields5)==set(d.files), "Field list")
        for name, value in fields5.items():
            err = np.max(abs(d[name]-value))
            print("Maximum absolute replay error",name,err)
            check(err < 1e-12, "Replay mismatch " + name)
        E,S = d['environment_chirality'], d['shared_chirality']
        rebuilt = eq*norm(2*d['timeshell_interface_strength'])*norm(abs(E))
        delta = abs(rebuilt - d['environment_persistent_memory'])
        print("Memory from two saved fields only",np.count_nonzero(delta==0),"of",delta.size,"exact")
        check(delta.max() < 1e-14,"Memory mismatch")
        check(np.all(S!=chi),"Singular continuity recovery")
        recovered = (E-S)/(2*(S-chi))
        err = np.max(abs(recovered-occ))
        print("Minimum |S-chi|", np.min(abs(S-chi)))
        print("Max per-copy continuity error under symmetry", err)
        ledger = json.loads(data['T0_T7_stage_metrics.json'])
        total = next(row['continuity_inventory_each'] for row in ledger if row['stage']=='T5')
        check(err<1e-12 and abs(recovered.sum()-total)<1e-9,"Continuity inversion")
        print("Continuity per copy",recovered.sum())

def rank(rows):
    table = [list(map(Fraction,row)) for row in rows]
    piv = 0
    for j in range(len(table[0])):
        src = next((k for k in range(piv,len(rows)) if table[k][j]),None)
        if src is None:
            continue
        table[piv], table[src] = table[src], table[piv]
        for k in range(piv+1,len(rows)):
            ratio = table[k][j]/table[piv][j]
            table[k] = [x-ratio*y for x,y in zip(table[k],table[piv])]
        piv += 1
    return piv

def ring():
    # Conditional ER20 nearest-anchor support. Independent nonnegative
    # amounts on allowed incidences. Rank checks for linear measurements.
    front = (0,2,4)
    def dist(i,k):
        return min(abs(i-k),9-abs(i-k))
    edges = [(k,i) for i in range(9) for k in front if dist(i,k)==min(dist(i,j) for j in front)]
    cells = [[int(s==i) for _,s in edges] for i in range(9)]
    totals = [[int(c==k) for c,_ in edges] for k in front]
    results = [rank(cells),rank(cells+totals[:1]),rank(cells+[totals[0],totals[2]]),rank(cells+totals)]
    check(len(edges)==11 and results==[9,10,11,11],"Ring ranks")
    print("Conditional one-bead ranks. Site sums + 0, 1, 2, 3 source totals",results)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("archive",type=Path)
    replay(read_source(parser.parse_args().archive))
    ring()
