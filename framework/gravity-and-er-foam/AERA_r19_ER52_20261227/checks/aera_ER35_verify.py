"""ER35. Exact finite tests of address recovery. Python 3.10 or newer.

Run with no arguments for the mathematical checks (standard library).
Pass --archive PATH to check the frozen ER33 input, aggregate fields and
structural shell support using NumPy. Point PATH to
framework/gravity-and-er-foam/AERA_r19_ER33_20261227 in xApologies/MK-ULTRA
at 6acaca5811352b8b0cde277e6c9e309421794ed2. Uses no network and writes nothing.

The inverse problem assumes a REGISTERED NONNEGATIVE ADDITIVE TAG, one
frozen update, positive self and nearest-neighbor weights only, and exact
support. The native theory does not provide that identification for g.
The ring is a separate example. It is not the hydrogen array.
"""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
from itertools import product
import json
from pathlib import Path

BASE = 'sources/H2/'
FILES = {
    'checks/figure_6_8.json':'057e7762f9e7da3b11922ca0d3950a7c873f3d1b63593e6b32dc4bf5a78fcb04',
    'checks/grid/h4.npy':'4275f398bdbc662a5c949afae47945135b8bf9d1c9bad4b4d057fb735c27354f',
    BASE+'SOURCE_INPUTS/hydrogen_v2_manifest.json':'7b9c71a77cb135d836d020a5142c624f79a5cd4817c3dfbb2d8e2e5f9ee91da0',
    BASE+'SOURCE_INPUTS/phase3_ready_pipeline.json':'bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef',
    BASE+'LEDGER/T0_T7_stage_metrics.json':'6e67a473bd5fb0eb24a58fca42c31f3c942abcba6ba929d42ae457adf77cb5a2',
    BASE+'RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt':'639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f',
    BASE+'OUTPUT/T5_TIMESHELL_AND_SHARED_CHIRALITY.npz':'45387a3919ac2443b5ca426e6297a732bb50f190e209a008caaee45fa7732dce'
}


def check(ok, name):
    if not ok:
        raise ValueError(name)


def subsets(items):
    seq = tuple(items)
    for mask in range(1 << len(seq)):
        yield frozenset(x for i,x in enumerate(seq) if mask & (1 << i))


def ring():
    # All automorphisms of a cycle preserve or reverse cyclic order.
    pins = {0,2,4}
    maps = [tuple((a*k+b)%9 for k in range(9))
            for a in [-1,1] for b in range(9)
            if {(a*k+b)%9 for k in pins} == pins]
    r = tuple((4-k)%9 for k in range(9))
    check(set(maps) == {tuple(range(9)), r}, 'spoke-preserving maps')
    check([x for x,y in enumerate(r) if x==y] == [2], 'fixed site')
    # 0 is empty, 1 and 2 are the two mirror labels.
    swap = (0,2,1)
    def mirror(u):
        return tuple(swap[u[r[k]]] for k in range(9))
    invariant = []
    for u in product(range(3), repeat=9):
        v = mirror(u)
        check(mirror(v)==u, 'mirror involution')
        if v == u:
            invariant.append(u)
            check(u[2]==0 and sum(z!=0 for z in u)%2==0, 'fixed labeled pattern')
    check(len(invariant)==81, 'empty or oriented patterns')
    # Reverse direction is conditional on the specified mirror action.
    full = list(product((1,2),repeat=9))
    matches = 0
    for u in full:
        v = mirror(u)
        for w in full:
            same = u==w
            flipped = v==w
            check(not (same and flipped), 'ambiguous alignment')
            if same or flipped:
                check(same==(u[2]==w[2]), 'orientation cue')
                matches+=1
    check(matches==1024, 'registered full patterns')
    print('Ring: 2 maps, s2 fixed. Nonempty mirror-fixed decorated patterns:',len(invariant)-1)
    print('Full binary fields, ordered pairs, exact matches:',len(full),len(full)**2,matches)
    return r


def projection(r):
    # A site projection FOR THIS EXAMPLE ONLY. An empty support is allowed.
    sets = list(subsets(range(9)))
    images = {s:frozenset(min(x,r[x]) for x in s) for s in sets}
    strict = 0
    for a,b in product(sets,repeat=2):
        lower = images[a & b]
        upper = images[a] & images[b]
        check(lower <= upper, 'project after intersection')
        strict += lower != upper
    a,b=frozenset({0}),frozenset({4})
    check(not (a & b) and images[a]==images[b]=={0}, 'projected certainty')
    print('Two-history support pairs, strict projection inclusions:',len(sets)**2,strict)


def grid(n, dim):
    out = {}
    for x in product(range(n),repeat=dim):
        near = {x}
        for k in range(dim):
            for d in (-1,1):
                y = x[:k]+(x[k]+d,)+x[k+1:]
                if 0 <= y[k] < n:
                    near.add(y)
        out[x] = frozenset(near)
    return out


def forward(closed, sources):
    return frozenset().union(*(closed[x] for x in sources))


def inverse(closed, eligible, result):
    """Exact support-only inverse with no other restrictions.

    None means no feasible source set. Otherwise return (forced,possible).
    The empty set is a valid source of an empty result. No missing readings.
    """
    possible = {x for x in eligible if closed[x] <= result}
    covered = Counter(y for x in possible for y in closed[x])
    if set(covered) != set(result):
        return None
    forced = {x for x in possible if any(covered[y]==1 for y in closed[x])}
    return forced,possible


def exhaustive_small():
    closed = grid(3,2)
    masks = list(subsets(closed))
    count = 0
    feasible = 0
    for eligible in masks:
        alternatives = defaultdict(list)
        for s in subsets(eligible):
            alternatives[forward(closed,s)].append(s)
        for d in masks:
            ans = inverse(closed,eligible,d)
            hits = alternatives[d]
            expected = (frozenset.intersection(*hits),frozenset.union(*hits)) if hits else None
            check(ans==expected,'direct enumeration disagreement')
            count+=1
            feasible+=bool(hits)
    print('3 x 3 support queries, feasible:',count,feasible)


def check_cube():
    closed = grid(32,3)
    sizes = Counter()
    for x,d in closed.items():
        # Self weight is positive, so any possible origin must belong to d.
        check(inverse(closed,d,d)==({x},{x}), 'isolated signature')
        sizes[len(d)] += 1
    check(sizes=={4:8,5:360,6:5400,7:27000}, 'cube multiplicities')
    print('Abstract 32-cube. Response size -> number of origins:',dict(sorted(sizes.items())))
    return closed


def archive(root, closed, reflection):
    import numpy as np
    data = {}
    for filename,expected in FILES.items():
        blob = (root/filename).read_bytes()
        check(sha256(blob).hexdigest()==expected, 'wrong archive file '+filename)
        data[filename.split('/')[-1]] = blob
    g = json.loads(data['figure_6_8.json'])
    check({tuple(int(m['s'+str(i)][1:]) for i in range(9)) for m in g['sym']}
          == {tuple(range(9)),reflection}, 'stored ring alignments')
    check(set(map(tuple,g['joins']))=={('c0','s0'),('c2','s2'),('c4','s4')},'joins')
    names = json.loads(data['hydrogen_v2_manifest.json'])['channel_order']
    channels = np.load(BytesIO(data['h4.npy']),allow_pickle=False)
    shell = channels[names.index('shell_occupancy_1s')]
    adm = channels[names.index('environment_admissibility')]
    check(shell.shape==adm.shape==(32,)*3,'domain')
    check(np.all((adm>=0)&(adm<=1)) and np.all(shell>=0),'channel ranges')
    # In the pinned runner, lines 222–225, conductivity is positive where
    # admission is positive for nonnegative adjacency memory, and at most 1.1.
    # The shell multiplier is the same admission field in [0,1].
    # Positive edge averages and positive self weight suffice in exact arithmetic.
    pipeline = json.loads(data['phase3_ready_pipeline.json'])['regions']
    d = pipeline['T5']['environmental_effects']['shell_mobility_strength']
    # The runner initializes memory at zero. Its first four stages form
    # convex combinations of nonnegative normalized fields.
    for stage,key in [('T1','admissibility_amplification'),('T2','local_adjacency_weight'),
                      ('T3','propagation_reinforcement'),('T4','persistence_bias_strength')]:
        check(0 <= pipeline[stage]['environmental_effects'][key] <= 1, 'memory gain')
    stages = json.loads(data['T0_T7_stage_metrics.json'])
    for row in stages[:6]:
        check(row['shell_mean']==shell.astype(float).mean(), 'archived shell mean')
    check(0<d and 1.1*d<1,'self coefficient')
    check(all(adm[x]>0 or adm[y]>0 for x in closed for y in closed[x] if y!=x),
          'edge positivity')
    active = {x for x in closed if shell[x]>0}
    corners = set(product((0,31),repeat=3))
    check(closed.keys()-active == corners,'initial active shell')
    after = forward(closed,active)
    check(after==closed.keys(), 'full aggregate support after T5')
    check(inverse(closed,active,after)==(set(),active),'untagged footprint ambiguity')
    print('ER33 verified. Positive shell input and implied T5 positions:',len(active),len(after))
    print('Archive singleton contributions by footprint size:',
          dict(sorted(Counter(len(closed[x]) for x in active).items())))
    with np.load(BytesIO(data['T5_TIMESHELL_AND_SHARED_CHIRALITY.npz']),allow_pickle=False) as z:
        peaks = {'persistence':(14,16,15), 'timeshell_interface_strength':(17,14,15),
                 'shared_chirality':(14,23,15),'environment_chirality':(14,23,15),
                 'environment_persistent_memory':(17,14,14)}
        check(set(z.files)==peaks.keys(), 'snapshot keys')
        for name,site in peaks.items():
            a = z[name]
            check(a.shape==(32,)*3 and np.isfinite(a).all(),name)
            check(np.argwhere(a==a.max()).tolist()==[list(site)],'peak '+name)
            if name in ('persistence','timeshell_interface_strength'):
                check(np.all(a>0),'positive profile '+name)
            print('Unique array maximum',name,site)
    print('These aggregate arrays contain no individual generator trajectory.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--archive',type=Path)
    options=p.parse_args()
    mirror=ring()
    projection(mirror)
    exhaustive_small()
    cube=check_cube()
    if options.archive is not None:
        archive(options.archive,cube,mirror)
    print('PASS. Conditional mathematics only. No g-to-grid rule or physical rate inferred.')
