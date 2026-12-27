"""Verify aera ER22 with Python 3.10+, NumPy and SciPy.

    python aera_ER22_verify.py MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01.zip

Replays T0 to T4 using symmetry of H_A and H_B. Validates the stage summaries,
a joint-state inverse and frozen-coefficient continuity contributions. Computes
one conditional ambiguity under net transfers with no extra routing rule.
Reads only digest-checked inputs. Never executes archived code or writes files.
"""
from pathlib import Path
import argparse
import hashlib
import io
import json
import zipfile
from scipy import sparse
import numpy as np

BASE = "MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/"
SHA = {
    "SOURCE_INPUTS/hydrogen_v2_chirality_field.npy": "e0166dff4da52ea9b839692068b84ecd10017dde2a298d716c8201c3b783e4f4",
    "SOURCE_INPUTS/hydrogen_v2_source_projection_4d.npy": "4275f398bdbc662a5c949afae47945135b8bf9d1c9bad4b4d057fb735c27354f",
    "SOURCE_INPUTS/hydrogen_v2_manifest.json": "7b9c71a77cb135d836d020a5142c624f79a5cd4817c3dfbb2d8e2e5f9ee91da0",
    "SOURCE_INPUTS/er_foam_chirality_tensor_7x2x2x2x2x2.npy": "a2154a2b8ddfdba394e554b6182c681947b961a457f4afe904b73f6e8c2f111a",
    "SOURCE_INPUTS/phase3_ready_pipeline.json": "bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef",
    "LEDGER/T0_T7_stage_metrics.json": "6e67a473bd5fb0eb24a58fca42c31f3c942abcba6ba929d42ae457adf77cb5a2",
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
    raw = occ.copy()
    cond2 = cond()*a
    weight2 = g
    occ = move(occ,g,cond2)
    at2 = occ.copy()
    env = (1-g)*env+g*source()
    grad = norm(boundary(2*occ))
    memory = (1-g)*memory+g*grad
    g = gain(3,'propagation_reinforcement')
    cond3 = cond()*a
    weight3 = g
    occ = move(occ,g,cond3)
    env = (1-g)*env+g*source()
    corridor = gain(3,'corridor_memory')*norm(geometric(
        fields['pair_closure_topology_H2'],adm,geometric(shell,shell)))
    memory = (1-g)*memory+g*norm(grad+corridor)
    # Compare all real-valued statistics published for each stage.
    summaries = json.loads(data['T0_T7_stage_metrics.json'])
    def verify_stage(stage, per, closure):
        entry = next(r for r in summaries if r['stage']==stage)
        b = boundary(per)
        values = {
            'continuity_inventory_each': occ.sum(),
            'persistence_mean': per.mean(), 'closure_mean': closure.mean(),
            'shell_mean': shell.mean(),
            'environment_chirality_abs_mean': abs(env).mean(),
            'environment_chirality_max_abs': abs(env).max(),
            'shared_chirality_abs_mean': abs((env+2*(chi*occ))/(1+2*occ)).mean(),
            'environment_adjacency_memory_mean': memory.mean(),
            'environment_corridor_memory_mean': corridor.mean(),
            'environment_persistent_memory_mean': 0.,
            'timeshell_interface_strength_mean': b.mean(),
            'timeshell_interface_strength_max': b.max()
        }
        check(set(values)==set(entry)-{'stage','temporal_category','er_p_index'},'Metric list')
        error = max(abs(entry[k]-v) for k,v in values.items())
        print(stage,len(values),'metrics, maximum absolute difference',error)
        check(error<1e-10,'Stage replay')
    p3, z3 = np.zeros_like(occ), np.zeros_like(occ)
    verify_stage('T3',p3,z3)
    e3, a3 = env.copy(), memory.copy()
    pb = gain(4,'persistence_bias_strength')
    kg = gain(4,'knot_admissibility_gain')
    e = gain(4,'chirality_gradient_strength')
    ca = gain(4,'closure_asymmetry_strength')
    check((pb,kg,e,ca)==(.14,.16,.10,.12),'T4 gains')
    core, topo = target(0), fields['closure_topology']
    p4 = (1-kg)*((1-pb)*p3+pb*core)+kg*core
    z4 = (1-ca)*z3+ca*topo
    env = (1-e)*env+e*source()
    memory = (1-pb)*memory+pb*norm(boundary(2*p4))
    verify_stage('T4',p4,z4)
    inverse = [(p4-.2776*core)/.7224, (z4-.12*topo)/.88,
               (env-.10*source())/.90,(memory-.14*norm(boundary(2*p4)))/.86]
    err = [abs(x-y).max() for x,y in zip(inverse,(p3,z3,e3,a3))]
    print('Maximum T3 reconstruction errors P, closure, environment, adjacency',*err)
    check(max(err)<1e-14,'T4 inverse')
    # Actual T2 and T3 edge weights, held fixed for the attribution.
    first, second = kernel(cond2,weight2), kernel(cond3,weight3)
    mat = (second @ first @ sparse.diags(raw.ravel())).tocsr()
    mat.eliminate_zeros()
    counts = np.diff(mat.indptr)
    print('Grid cells, positive source cells, nonzero contributions, min, max per destination',
          occ.size,np.count_nonzero(raw),mat.nnz,counts.min(),counts.max())
    rowerr = abs(np.asarray(mat.sum(axis=1)).ravel()-occ.ravel()).max()
    colerr = abs(np.asarray(mat.sum(axis=0)).ravel()-raw.ravel()).max()
    print('Source-matrix maximum errors for rows and columns',rowerr,colerr)
    check(mat.data.min()>0 and rowerr<1e-13 and colerr<1e-13,'Frozen weights')
    print('One copy, archived continuity total',occ.sum())
    net_test(raw,at2,occ,first,second)

def kernel(cond,strength):
    # Off-diagonal entries are edge weights. Symmetry also ensures column sums 1.
    cells = np.arange(cond.size).reshape(cond.shape)
    ii, jj, ww = [], [], []
    for i,j in edges():
        ii.append(cells[i].ravel())
        jj.append(cells[j].ravel())
        ww.append((strength/6.*(.5*(cond[i]+cond[j]))).ravel())
    u = sparse.csr_matrix((np.concatenate(ww),(np.concatenate(ii),np.concatenate(jj))),
                          shape=(cond.size,cond.size))
    adj = u+u.T
    diag = 1-np.asarray(adj.sum(axis=1)).ravel()
    check(diag.min()>=1-strength*1.1-1e-14,'Invalid retention bound')
    return adj+sparse.diags(diag)

def routed(x,w):
    # Optional accounting convention. No simultaneous counterflow, each
    # nonzero flux is sent from the larger cell to the smaller one.
    i,j,weight = sparse.find(w)
    v = x.ravel()
    a = sparse.csr_matrix((weight*np.maximum(v[j]-v[i],0),(i,j)),shape=w.shape)
    a.eliminate_zeros()
    kept = v-np.asarray(a.sum(axis=0)).ravel()
    check(kept.min()>=0,'Overdraw')
    return (a+sparse.diags(kept)).tocsr()

def net_test(raw,at2,at3,first,second):
    # A row of the first table records input amounts available at an
    # intermediate site. A column of the second records its destinations.
    incoming = routed(raw,first)
    outgoing = routed(at2,second).tocsc()
    for m,v in [(incoming,at2),(outgoing,at3)]:
        check(abs(np.asarray(m.sum(axis=1)).ravel()-v.ravel()).max()<1e-13,'Transfer totals')
    def coords(i):
        return tuple(map(int,np.unravel_index(i,raw.shape)))
    # Select a full outgoing transfer that can be supplied by the local
    # source or the largest incoming source at the same site.
    best = None
    candidates = 0
    for i in range(at2.size):
        a,b = incoming.indptr[i:i+2]
        u,v = outgoing.indptr[i:i+2]
        if b-a < 2 or v-u < 2:
            continue
        own = incoming[i,i]
        kept = outgoing[i,i]
        if min(own,kept)<=0:
            continue
        other,origin = max(((x,int(j)) for x,j in zip(incoming.data[a:b],incoming.indices[a:b]) if j!=i),default=(0,-1))
        flux,dest = max(((x,int(j)) for x,j in zip(outgoing.data[u:v],outgoing.indices[u:v]) if j!=i),default=(0,-1))
        # Can allocate the whole outward transfer to either origin, with
        # the other origin retained in that amount. All remaining row and
        # column sums are nonnegative and have equal totals in exact arithmetic.
        if min(own,other,kept) < flux or flux<=0:
            continue
        candidates+=1
        item = (flux,i,origin,dest,own,other,kept)
        if best is None or item>best:
            best=item
    check(best is not None,'No exchange example')
    flux,i,origin,dest,own,other,kept=best
    print('Sites meeting the sufficient swap test',candidates)
    print('Other origin, intermediate cell, destination (zero based)',coords(origin),coords(i),coords(dest))
    print('Own amount, other amount, retained, outgoing edge flux',own,other,kept,flux)
    # Explicit completion of the two allocations with the same residual
    # nonnegative outer product, using original order within the sparse arrays.
    a,b = incoming.indptr[i:i+2]
    u,v = outgoing.indptr[i:i+2]
    src, dst = incoming.indices[a:b],outgoing.indices[u:v]
    shares, needs = incoming.data[a:b],outgoing.data[u:v]
    idx = lambda arr, val: int(np.flatnonzero(arr==val)[0])
    r0, r1 = idx(src,i),idx(src,origin)
    c0, c1 = idx(dst,i),idx(dst,dest)
    rows, cols = shares.copy(),needs.copy()
    rows[[r0,r1]]-=flux
    cols[[c0,c1]]-=flux
    check(min(rows.min(),cols.min())>=0 and rows.sum()>0,'Residuals')
    common=np.outer(rows,cols)/rows.sum()
    left, right = common.copy(),common.copy()
    left[r0,c1]+=flux
    left[r1,c0]+=flux
    right[r1,c1]+=flux
    right[r0,c0]+=flux
    for table in (left,right):
        check(np.min(table)>=0,'Negativity')
        check(abs(table.sum(axis=1)-shares).max()<1e-14,'Source mismatch')
        check(abs(table.sum(axis=0)-needs).max()<1e-14,'Destination mismatch')
    check(left[r0,c1]==flux and right[r0,c1]==0,'Origins should differ')
    print('Two feasible allocations of the same reconstructed net flux verified.')
    print('No conclusion about actual front labels or physical trajectories follows.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('archive',type=Path)
    replay(read_source(parser.parse_args().archive))
