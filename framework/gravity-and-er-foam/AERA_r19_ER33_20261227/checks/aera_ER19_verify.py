"""Static check for aera ER19. Python 3.10+ and NumPy only.

Usage with either the original archive or a local MK-ULTRA repository
    python aera_ER19_verify.py MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01.zip
    python aera_ER19_verify.py /path/to/MK-ULTRA

A SOURCE_INPUTS directory or the parent collection is also accepted.
The verifier reads four digest-checked inputs. It never runs archived code.
It proves bounds for the mathematical update with the listed decimal gains
and exact stored array values. It does not execute a time evolution, infer
surface parents, or verify a physical model. The script writes no files.
"""
from __future__ import annotations
from pathlib import Path
import argparse
import hashlib
import io
import itertools
import json
import zipfile
import numpy as np

PIN = "d2f69832aaedb3de1d3698ae38165db8dc19af83"
COLLECTION = "MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01"
FOLDER = Path("framework/astraeus-supporting-frameworks/collections/") / (
    "out-845f9bdfef8b5ea09720a1dbcec05a97__8720bb69cde0") / COLLECTION
HASHES = {
    "hydrogen_v2_source_projection_4d.npy": "4275f398bdbc662a5c949afae47945135b8bf9d1c9bad4b4d057fb735c27354f",
    "phase3_ready_pipeline.json": "bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef",
    "hydrogen_v2_manifest.json": "7b9c71a77cb135d836d020a5142c624f79a5cd4817c3dfbb2d8e2e5f9ee91da0",
    "er_foam_chirality_tensor_7x2x2x2x2x2.npy": "a2154a2b8ddfdba394e554b6182c681947b961a457f4afe904b73f6e8c2f111a",
}
RUNNER = "MK43U_H2_concurrent_traversal_reconstructed.py"
RUNNER_SHA = "639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inputs(path):
    if path.is_file():
        with zipfile.ZipFile(path) as z:
            def read(name):
                item = z.getinfo(COLLECTION + "/" + name)
                require(item.file_size <= 4_000_000, "Unexpected input size")
                return z.read(item)
            data = {f: read("SOURCE_INPUTS/" + f) for f in HASHES}
            runner = read("RUNNER/" + RUNNER)
    else:
        folder = next((p for p in (path, path/"SOURCE_INPUTS", path/COLLECTION/"SOURCE_INPUTS",
                                   path/FOLDER/"SOURCE_INPUTS") if (p/"hydrogen_v2_manifest.json").is_file()), None)
        require(folder is not None, "Provide the archive, collection, SOURCE_INPUTS, or repository root")
        data = {f: (folder/f).read_bytes() for f in HASHES}
        runner_path = folder.parent/"RUNNER"/RUNNER
        runner = runner_path.read_bytes() if runner_path.is_file() else None
    for name, digest in HASHES.items():
        require(hashlib.sha256(data[name]).hexdigest() == digest, "Input mismatch " + name)
    if runner is not None:
        require(hashlib.sha256(runner).hexdigest() == RUNNER_SHA, "Runner mismatch")
        print("Verified original runner digest.")
    else:
        print("Original runner absent. Using the transcribed formula in the note.")
    return data


def neighbor_sum(a):
    """Sum over face neighbors. No edge crosses the outer boundary."""
    out = np.zeros_like(a)
    for k in range(3):
        src, dst = np.moveaxis(a, k, 0), np.moveaxis(out, k, 0)
        dst[1:] += src[:-1]
        dst[:-1] += src[1:]
    return out


def is_connected(mask):
    """Flood from one positive cell on the fixed six-neighbor grid."""
    seen = np.zeros_like(mask)
    seen.flat[mask.argmax()] = True
    while True:
        expanded = mask & (seen | (neighbor_sum(seen.astype(int)) > 0))
        if np.array_equal(seen, expanded):
            return bool(mask.any() and np.array_equal(seen, mask))
        seen = expanded


def exact(x):
    """Common power-of-two denominator and arbitrary-precision integer array."""
    den = max(float(v).as_integer_ratio()[1] for v in x.flat)
    def scale(value):
        n, d = float(value).as_integer_ratio()
        return n * (den // d)
    return np.fromiter((scale(v) for v in x.flat), dtype=object, count=x.size).reshape(x.shape), den


def upper_growth(h, upper):
    # Sum (h_i+h_j) max(upper_j-upper_i,0) over neighbors.
    out = np.zeros_like(upper)
    for k in range(3):
        x, u, v = (np.moveaxis(a, k, 0) for a in (h, upper, out))
        s = x[1:] + x[:-1]
        v[1:] += s * np.maximum(u[:-1] - u[1:], 0)
        v[:-1] += s * np.maximum(u[1:] - u[:-1], 0)
    return out


def certify(field, steps):
    """Track bounds only. All comparisons use integers with shared denominators."""
    active = field > 0
    low, _ = exact(field)
    high = low.copy()
    degree = neighbor_sum(np.ones_like(low))
    for name, gain100, h, hden, share10000 in steps:
        # Neighbor weight <= g/12 * 1.1 * (h_i+h_j)/hden, g=gain100/100.
        scale = 12000 * hden
        factor = 11 * gain100
        remain = scale - factor * (degree*h + neighbor_sum(h))
        require(np.all(remain > 0), "Lost positive diagonal")
        prior = low
        low = prior * remain
        # Bound the no-move share by taking every incident weight at its upper limit.
        denom = high*remain + factor*(h*neighbor_sum(high) + neighbor_sum(h*high))
        lhs = 10000*low[active]
        rhs = share10000*denom[active]
        require(np.all(lhs > rhs), name + " failed the reported strict share bound")
        print(f"{name}  {active.sum():,} original positive cells  certified own share > {share10000/100:.2f}%")
        high = scale*high + factor*upper_growth(h, high)


def check(data):
    params = json.loads(data["phase3_ready_pipeline.json"])["regions"]
    for stage, key, value in [("T1","admissibility_amplification",0.06),
                               ("T2","local_adjacency_weight",0.10), ("T3","propagation_reinforcement",0.14),
                               ("T3","corridor_memory",0.11), ("T5","occupancy_drift_strength",0.26),
                               ("T5","shell_mobility_strength",0.30)]:
        require(params[stage]["environmental_effects"][key] == value, key)
    src = np.load(io.BytesIO(data["hydrogen_v2_source_projection_4d.npy"]), allow_pickle=False)
    er = np.load(io.BytesIO(data["er_foam_chirality_tensor_7x2x2x2x2x2.npy"]), allow_pickle=False)
    require(src.shape == (13,32,32,32) and np.min(src)>=0 and np.max(src)<=1, "Invalid channels")
    require(np.isfinite(er).all() and np.min(er)>=0, "ER gain")
    ch = dict(zip(json.loads(data["hydrogen_v2_manifest.json"])["channel_order"],src))
    env = ch["environment_admissibility"]
    occ, shell = ch["occupancy_load_1e"], ch["shell_occupancy_1s"]
    for name, a, n in [("C",occ,32764), ("shell",shell,32760)]:
        positive = a > 0
        require(int(positive.sum())==n and is_connected(positive), name + " initial support")
        # Only corners are unoccupied. Each meets three occupied neighbors
        # with positive effective conductivity at its first redistribution.
        require(np.all(np.isin(np.argwhere(~positive), [0,31])), name + " corner locations")
        valid = positive & (env > 0)
        require(np.all(neighbor_sum(valid.astype(int))[~positive]==3), name + " corner fill")
        print(f"{name}  one initial component, {n:,} cells. First redistribution fills all {a.size-n} corners.")
    e, ed = exact(env)
    r, rd = exact(ch["redistribution_resistance"])
    certify(occ, [("T2 C",10,e,ed,8900), ("T3 C",14,e,ed,7500), ("T5 C",26,e*r,ed*rd,5600)])
    certify(shell, [("T5 shell",30,e*e,ed*ed,6748)])
    # The following example is conditional and independent of the archived grid.
    def dist(i,j):
        return min(abs(i-j), 9-abs(i-j))
    seeds = (0,2,4)
    options = []
    for i in range(9):
        m = min(dist(i,k) for k in seeds)
        options.append([k for k in seeds if dist(i,k)==m])
    maps = list(itertools.product(*options))
    require(len(maps)==4 and all(sum(x!=y for x,y in zip(m,m[1:]+m[:1]))==3 for m in maps),
            "Conditional ring calculation")
    print("Unit ring under nearest-anchor assignment only. Four maps, all with three changes.")
    print("Checks passed. No bead surface ancestry map was inferred.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source",type=Path)
    check(inputs(parser.parse_args().source))
