"""ER108 optional audit. Run python -B check_h2.py with NumPy.
This independently reconstructs the T1 and T2 steps of the archived H2
numerical example. It does not declare a Genesis embedding or a legal word.
"""
from pathlib import Path
import csv
import hashlib
from itertools import combinations, product
import json
import math
from collections import Counter
import numpy as np

if not __debug__:
    raise RuntimeError("Please enable Python assertions.")

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"


def load_inputs():
    with (BASE / "H2_sources.tsv").open(encoding="utf8", newline="") as f:
        receipts = list(csv.DictReader(f, delimiter="\t"))
    sources = [r for r in receipts if r["local"] != "-"]
    assert len(sources) == 6
    for row in sources:
        data = (BASE / row["local"]).read_bytes()
        assert len(data) == int(row["size"])
        assert hashlib.sha256(data).hexdigest() == row["sha256"]
    manifest = json.loads((DATA / "hydrogen_v2_manifest.json").read_text(encoding="utf8"))
    regions = json.loads((DATA / "phase3_ready_pipeline.json").read_text(encoding="utf8"))["regions"]

    def array(name):
        a = np.load(DATA / name, allow_pickle=False).astype(np.float64)
        assert np.isfinite(a).all()
        return a

    src = array("hydrogen_v2_source_projection_4d.npy")
    chi = array("hydrogen_v2_chirality_field.npy")
    er = array("er_foam_chirality_tensor_7x2x2x2x2x2.npy")
    assert src.shape == tuple(manifest["dimensions"]["source_projection_4d_shape"])
    assert chi.shape == src.shape[1:] == (32, 32, 32)
    assert er.shape == (7, 2, 2, 2, 2, 2)
    with (DATA / "T0_T7_stage_metrics.csv").open(encoding="utf8", newline="") as f:
        ledger = {r["stage"]: r for r in csv.DictReader(f)}
    print("PASS all six input hashes and declared dimensions.")
    return dict(zip(manifest["channel_order"], src)), chi, er, regions, ledger


def scale(z):
    # The floating point floor belongs to the archived reconstruction, lines 75-91.
    width = np.ptp(z)
    return np.zeros_like(z) if width < 1e-12 else (z - z.min()) / width


def audit_ledger(stage, C, chi, field, memory, ledger):
    # The primary experiment has two identical input manifolds (runner line 538).
    shared = (field + 2 * chi * C) / (1 + 2 * C)
    row = {
        "continuity_inventory_each": C.sum(),
        "environment_chirality_abs_mean": abs(field).mean(),
        "environment_chirality_max_abs": abs(field).max(),
        "shared_chirality_abs_mean": abs(shared).mean(),
        "environment_adjacency_memory_mean": memory.mean(),
    }
    for key, observed in row.items():
        expected = float(ledger[stage][key])
        # Floating comparison only, with no physical threshold.
        assert math.isclose(observed, expected, rel_tol=1e-12, abs_tol=1e-15), (stage, key)
    print("PASS", stage, "five recorded observables reproduced.")


def edge_pairs():
    # Each internal edge once. No wrapping, outside neighbors or degree adjustment.
    for axis in range(3):
        lo, hi = [slice(None)] * 3, [slice(None)] * 3
        lo[axis], hi[axis] = slice(None, -1), slice(1, None)
        yield tuple(lo), tuple(hi)


def reconstruct():
    ch, chi, er, regions, ledger = load_inputs()
    C = ch["occupancy_load_1e"]
    gate = ch["environment_admissibility"]
    beta = regions["T1"]["environmental_effects"]["admissibility_amplification"]
    g = regions["T2"]["environmental_effects"]["local_adjacency_weight"]
    assert 0 < beta <= 1 and 0 < g <= 1
    assert np.all((gate >= 0) & (gate <= 1))
    # T1 uses tensor operator 0, persistence 0. For fixed chirality sign
    # the gain is identical on all eight spatial parity addresses.
    gain = er[0, :, :, :, :, 0].reshape(8, 2)
    assert np.all(gain > 0) and np.all(gain == gain[0])
    tensor = gain[0, (chi >= 0).astype(int)]
    initial = np.sqrt(np.clip(ch["chirality_abs_admissibility"], 1e-12, 1) *
                      np.clip(gate, 1e-12, 1))
    adjacency = np.clip(initial + beta * scale(abs(chi)) * tensor * (1 - initial), 0, 1)
    env = beta * (2 * chi * C) / (1 + 2 * C)
    memory = beta * scale(abs(env))
    c = adjacency * np.clip(gate * (1 + 0.10 * memory), 0, 1.1)
    assert np.all(adjacency > 0)
    assert np.array_equal(c > 0, gate > 0)
    assert np.argwhere(gate == 0).tolist() == [[31, 31, 31]]
    print("PASS spatially constant T1 gain at fixed sign. One zero node gate at (31,31,31).")
    audit_ledger("T1", C, chi, env, memory, ledger)
    # One simultaneous T2 redistribution. The denominator 12 is from the
    # archived average of two endpoint conductivities and division by six.
    delta = np.zeros_like(C)
    diag = np.ones_like(C)
    degree = np.zeros(C.shape, dtype=int)
    edges = 0
    for x, y in edge_pairs():
        kernel = (g / 12) * (c[x] + c[y])
        assert np.all(kernel > 0)
        current = kernel * (C[y] - C[x])
        delta[x] += current
        delta[y] -= current
        for v in (x, y):
            diag[v] -= kernel
            degree[v] += 1
        edges += current.size
    assert edges == 3 * 31 * 32**2 == 95232
    assert np.all(diag > 0)
    assert Counter(degree.flat) == {3: 8, 4: 360, 5: 5400, 6: 27000}
    print("PASS 95232 of 95232 undirected edges have positive support, including boundaries.")
    updated = C + delta
    env2 = (1 - g) * env + g * (2 * chi * updated) / (1 + 2 * updated)
    gradients = np.zeros_like(updated)
    for x, y in edge_pairs():
        jump = abs(2 * updated[x] - 2 * updated[y])
        gradients[x] += jump
        gradients[y] += jump
    memory2 = (1 - g) * memory + g * scale(gradients / degree)
    audit_ledger("T2", updated, chi, env2, memory2, ledger)
    return c


def support_tests(c):
    # Exact support criterion, enumerated without numerical material parameters.
    counts = Counter()
    for a, u, v, b in product((0, 1), repeat=4):
        pu, pv = (a + u) * (u + b), (a + v) * (v + b)
        assert pu - pv == (u - v) * (a + b + u + v)
        assert (pu > 0) == bool(u or (a and b))
        assert (pv > 0) == bool(v or (a and b))
        counts[pu > 0, pv > 0] += 1
    assert counts == {(False, False): 3, (True, False): 3, (False, True): 3, (True, True): 7}
    print("PASS 16 zero patterns. Neither 3, first only 3, second only 3, both 7.")
    # Conditional comparison if two edge actions are composed at fixed c.
    # The runner itself takes only one T2 step and then changes the memory.
    squares = 0
    for i, j in combinations(range(3), 2):
        a, u, v, b = (np.moveaxis(c, (i, j), (0, 1))[x, y]
                      for x, y in ((slice(-1), slice(-1)), (slice(1, None), slice(-1)),
                                   (slice(-1), slice(1, None)), (slice(1, None), slice(1, None))))
        for p, r, m in ((a, b, u), (a, b, v), (u, v, a), (u, v, b)):
            assert np.all((p + m) * (m + r) > 0)
        squares += a.size
    assert squares == 3 * 31**2 * 32 == 92256
    print("PASS 92256 elementary squares. Both intermediate sites supported for either diagonal.")
    print("Scope restricted to archival numerical support. No B address or History word is assumed.")


if __name__ == "__main__":
    support_tests(reconstruct())
