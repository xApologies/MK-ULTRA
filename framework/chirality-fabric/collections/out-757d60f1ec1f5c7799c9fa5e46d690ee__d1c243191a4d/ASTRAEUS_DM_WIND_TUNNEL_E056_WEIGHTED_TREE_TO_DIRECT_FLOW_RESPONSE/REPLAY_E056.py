#!/usr/bin/env python3
"""E056 portable replay of the documented reconstructed sandbox.
The tested finite geometry is not a physical detection. See REPORT.md.
Preserves the historical experiment. Requires Python 3.11+ and NumPy.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from typing import Dict, List, Tuple
import numpy as np

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[4]
SRC = ROOT / "SOURCE"


def checked(path, sha):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != sha:
            raise ValueError(f"Historical input mismatch in {path.name}")
    return path


def build_probe():
    # H2 helper prefix and E043 extension with an isolated lexical namespace.
    H_DIR = P1_DIR = P2_DIR = ER_DIR = ENV_DIR = ROOT / "SOURCE"
    P1 = json.loads((P1_DIR / 'phase3_ready_pipeline.json').read_text(encoding="utf-8"))
    P2 = json.loads((P2_DIR / 'pipeline2_v0_3_phase3_completion_REFERENCE.json').read_text(encoding="utf-8"))
    H_MANIFEST = json.loads((H_DIR / 'hydrogen_v2_manifest.json').read_text(encoding="utf-8"))

    SRC = np.load(H_DIR / 'hydrogen_v2_source_projection_4d.npy').astype(np.float64)
    CHI = np.load(H_DIR / 'hydrogen_v2_chirality_field.npy').astype(np.float64)
    ER = np.load(ER_DIR / 'er_foam_chirality_tensor_7x2x2x2x2x2.npy').astype(np.float64)
    CH = {name: SRC[i] for i, name in enumerate(H_MANIFEST['channel_order'])}
    SHAPE = CHI.shape

    # ---------------------------------------------------------------------------
    # Discrete geometry utilities
    # ---------------------------------------------------------------------------

    def normalize01(a: np.ndarray, eps: float = 1e-12) -> np.ndarray:
        a = np.asarray(a, dtype=np.float64)
        lo = float(np.min(a)); hi = float(np.max(a))
        if hi - lo < eps:
            return np.zeros_like(a)
        return (a - lo) / (hi - lo)


    def clip01(a: np.ndarray) -> np.ndarray:
        return np.clip(a, 0.0, 1.0)


    def geomean_fields(*arrs: np.ndarray, eps: float = 1e-12) -> np.ndarray:
        logs = np.zeros_like(np.asarray(arrs[0], dtype=np.float64))
        for a in arrs:
            logs += np.log(np.clip(np.asarray(a, dtype=np.float64), eps, 1.0))
        return np.exp(logs / len(arrs))


    def weighted_mean(a: np.ndarray, w: np.ndarray, eps: float = 1e-15) -> float:
        den = float(np.sum(w))
        if den <= eps:
            return 0.0
        return float(np.sum(a * w) / den)


    def corr(a: np.ndarray, b: np.ndarray) -> float:
        x = np.ravel(a).astype(np.float64)
        y = np.ravel(b).astype(np.float64)
        if np.std(x) == 0 or np.std(y) == 0:
            return float('nan')
        return float(np.corrcoef(x, y)[0, 1])


    def conservative_redistribute(a: np.ndarray, strength: float, conductivity: np.ndarray) -> np.ndarray:
        """6-neighbor, zero-flux-boundary conservative redistribution.

        For every undirected edge (i,j), the same flux is added to one endpoint
        and subtracted from the other. Therefore sum(a) is preserved to floating
        precision. strength/6 keeps the update bounded for strength in [0,1].
        """
        a = np.asarray(a, dtype=np.float64)
        c = np.asarray(conductivity, dtype=np.float64)
        delta = np.zeros_like(a)
        for axis in range(3):
            s0 = [slice(None)] * 3
            s1 = [slice(None)] * 3
            s0[axis] = slice(0, -1)
            s1[axis] = slice(1, None)
            s0 = tuple(s0); s1 = tuple(s1)
            edge_c = 0.5 * (c[s0] + c[s1])
            flux = (float(strength) / 6.0) * edge_c * (a[s1] - a[s0])
            delta[s0] += flux
            delta[s1] -= flux
        return a + delta


    def boundary_strength(a: np.ndarray) -> np.ndarray:
        """Threshold-free N6 interface strength: mean |a_i-a_j| over neighbors."""
        a = np.asarray(a, dtype=np.float64)
        out = np.zeros_like(a)
        deg = np.zeros_like(a)
        for axis in range(3):
            s0 = [slice(None)] * 3
            s1 = [slice(None)] * 3
            s0[axis] = slice(0, -1)
            s1[axis] = slice(1, None)
            s0 = tuple(s0); s1 = tuple(s1)
            d = np.abs(a[s1] - a[s0])
            out[s0] += d; out[s1] += d
            deg[s0] += 1; deg[s1] += 1
        return out / np.maximum(deg, 1)


    def binary_boundary(mask: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Source-style N6 occupied-side and complement-side interface."""
        mask = np.asarray(mask, dtype=bool)
        has_other = np.zeros_like(mask)
        for axis in range(3):
            s0 = [slice(None)] * 3
            s1 = [slice(None)] * 3
            s0[axis] = slice(0, -1)
            s1[axis] = slice(1, None)
            s0 = tuple(s0); s1 = tuple(s1)
            d = mask[s0] != mask[s1]
            has_other[s0] |= d; has_other[s1] |= d
        return mask & has_other, (~mask) & has_other

    # Expand the supplied 2x2x2 ER tile by parity, exactly as an inherited tile.
    coords = np.indices(SHAPE)
    PX, PY, PZ = coords[0] % 2, coords[1] % 2, coords[2] % 2
    CIDX = (CHI >= 0).astype(np.int8)

    def er_gain(op_idx: int, persistence_index: int) -> np.ndarray:
        return ER[int(op_idx), PX, PY, PZ, CIDX, int(persistence_index)]

    # ---------------------------------------------------------------------------
    # Immutable manifold source and mutable realized state
    # ---------------------------------------------------------------------------

    def new_h(label: str) -> Dict[str, object]:
        return {
            'label': label,
            'C': CH['occupancy_load_1e'].copy(),
            'shell': CH['shell_occupancy_1s'].copy(),
            'P': np.zeros(SHAPE, dtype=np.float64),
            'closure': np.zeros(SHAPE, dtype=np.float64),
            'adj': geomean_fields(CH['chirality_abs_admissibility'], CH['environment_admissibility']),
            'chi': CHI.copy(),   # source chirality is never rewritten by R0-R7
        }


    def new_env() -> Dict[str, np.ndarray]:
        return {
            'chi': np.zeros(SHAPE, dtype=np.float64),
            'adj_memory': np.zeros(SHAPE, dtype=np.float64),
            'corridor_memory': np.zeros(SHAPE, dtype=np.float64),
            'persistent_memory': np.zeros(SHAPE, dtype=np.float64),
        }

    # ---------------------------------------------------------------------------
    # T0 -> T7 concurrent traversal
    # ---------------------------------------------------------------------------

    def run_T_with_env(n_manifolds: int = 2, pair_enabled: bool = True, snapshots: bool = True, initial_env=None):
        states = [new_h(f'H_{chr(65+i)}') for i in range(n_manifolds)]
        env = new_env() if initial_env is None else {k: v.copy() for k,v in initial_env.items()}
        ledger: List[Dict[str, object]] = []
        snap: Dict[str, Dict[str, np.ndarray]] = {}
        pair_src = CH['pair_closure_topology_H2'] if pair_enabled else np.zeros(SHAPE)
        pbase = geomean_fields(
            CH['core_persistence_protium'], CH['closure_topology'],
            CH['redistribution_resistance'], CH['environment_admissibility'])
        chi_norm = normalize01(np.abs(CHI))

        def env_source() -> np.ndarray:
            occ = sum(s['C'] for s in states)
            num = sum(s['chi'] * s['C'] for s in states)
            # The environment has its own baseline degree (=1), so manifold input
            # perturbs the environmental chirality field instead of replacing it.
            return num / (1.0 + occ)

        def shared_chi() -> np.ndarray:
            occ = sum(s['C'] for s in states)
            num = env['chi'] + sum(s['chi'] * s['C'] for s in states)
            return num / (1.0 + occ)

        def conductivity() -> np.ndarray:
            # Environment-admissibility gates local continuity movement; inherited
            # adjacency memory thickens conductivity by at most 10%.
            return np.clip(CH['environment_admissibility'] * (1.0 + 0.10 * env['adj_memory']), 0.0, 1.1)

        def record(stage: str, temporal_category: str, er_p: int):
            s = states[0]
            b = boundary_strength(s['P'])
            ledger.append({
                'stage': stage,
                'temporal_category': temporal_category,
                'er_p_index': int(er_p),
                'continuity_inventory_each': float(np.sum(s['C'])),
                'persistence_mean': float(np.mean(s['P'])),
                'closure_mean': float(np.mean(s['closure'])),
                'shell_mean': float(np.mean(s['shell'])),
                'environment_chirality_abs_mean': float(np.mean(np.abs(env['chi']))),
                'environment_chirality_max_abs': float(np.max(np.abs(env['chi']))),
                'shared_chirality_abs_mean': float(np.mean(np.abs(shared_chi()))),
                'environment_adjacency_memory_mean': float(np.mean(env['adj_memory'])),
                'environment_corridor_memory_mean': float(np.mean(env['corridor_memory'])),
                'environment_persistent_memory_mean': float(np.mean(env['persistent_memory'])),
                'timeshell_interface_strength_mean': float(np.mean(b)),
                'timeshell_interface_strength_max': float(np.max(b)),
            })
            if snapshots:
                snap[stage] = {
                    'P': s['P'].copy(), 'C': s['C'].copy(), 'shell': s['shell'].copy(),
                    'env_chi': env['chi'].copy(), 'env_adj_memory': env['adj_memory'].copy(),
                    'env_corridor_memory': env['corridor_memory'].copy(),
                    'env_persistent_memory': env['persistent_memory'].copy(),
                    'timeshell_interface_strength': b.copy(), 'shared_chi': shared_chi().copy(),
                }

        # T0 — unresolved, time-independent chirality substrate.
        record('T0', 'time-independent', 0)

        # T1 — chirality admissibility amplification.
        g = P1['regions']['T1']['environmental_effects']['admissibility_amplification']
        env['chi'] = (1-g) * env['chi'] + g * env_source()
        for s in states:
            s['adj'] = clip01(s['adj'] + g * chi_norm * er_gain(0, 0) * (1-s['adj']))
        env['adj_memory'] = (1-g) * env['adj_memory'] + g * normalize01(np.abs(env['chi']))
        record('T1', 'time-independent', 0)

        # T2 — local adjacency routing by conservative N6 redistribution.
        g = P1['regions']['T2']['environmental_effects']['local_adjacency_weight']
        for s in states:
            s['C'] = conservative_redistribute(s['C'], g, conductivity() * s['adj'])
        env['chi'] = (1-g) * env['chi'] + g * env_source()
        grad = normalize01(boundary_strength(sum(s['C'] for s in states)))
        env['adj_memory'] = (1-g) * env['adj_memory'] + g * grad
        record('T2', 'time-independent', 0)

        # T3 — propagation reinforcement and pre-persistence corridor memory.
        g = P1['regions']['T3']['environmental_effects']['propagation_reinforcement']
        for s in states:
            s['C'] = conservative_redistribute(s['C'], g, conductivity() * s['adj'])
        env['chi'] = (1-g) * env['chi'] + g * env_source()
        if n_manifolds >= 2:
            proto = normalize01(geomean_fields(
                pair_src, CH['environment_admissibility'],
                geomean_fields(states[0]['shell'], states[1]['shell'])))
        else:
            proto = np.zeros(SHAPE)
        m = P1['regions']['T3']['environmental_effects']['corridor_memory']
        env['corridor_memory'] = (1-m) * env['corridor_memory'] + m * proto
        env['adj_memory'] = (1-g) * env['adj_memory'] + g * normalize01(grad + env['corridor_memory'])
        record('T3', 'time-independent', 0)

        # T4 — exact source dot signature: inherit -> stabilize -> close.
        pb = P1['regions']['T4']['environmental_effects']['persistence_bias_strength']
        kg = P1['regions']['T4']['environmental_effects']['knot_admissibility_gain']
        ca = P1['regions']['T4']['environmental_effects']['closure_asymmetry_strength']
        ptarget0 = clip01(pbase * (er_gain(2, 0) / np.mean(er_gain(2, 0))))
        for s in states:
            s['P'] = (1-pb) * s['P'] + pb * ptarget0
            s['P'] = (1-kg) * s['P'] + kg * ptarget0
            s['closure'] = (1-ca) * s['closure'] + ca * CH['closure_topology']
        e = P1['regions']['T4']['environmental_effects']['chirality_gradient_strength']
        env['chi'] = (1-e) * env['chi'] + e * env_source()
        env['adj_memory'] = (1-pb) * env['adj_memory'] + pb * normalize01(boundary_strength(sum(s['P'] for s in states)))
        record('T4', 'time-independent', 0)

        # T5 — NOT(time-independent): persistence closes enough for Time-Shell
        # boundary negotiation; use ER persistence/inheritance branch p=1.
        ptarget1 = clip01(pbase * (er_gain(2, 1) / np.mean(er_gain(2, 1))))
        for s in states:
            s['C'] = conservative_redistribute(
                s['C'], P1['regions']['T5']['environmental_effects']['occupancy_drift_strength'],
                conductivity() * CH['redistribution_resistance'])
            s['shell'] = conservative_redistribute(
                s['shell'], P1['regions']['T5']['environmental_effects']['shell_mobility_strength'],
                conductivity() * CH['environment_admissibility'])
            eq = P1['regions']['T5']['environmental_effects']['dynamic_equilibrium_gain']
            s['P'] = (1-eq) * s['P'] + eq * ptarget1
            s['closure'] = (1-eq) * s['closure'] + eq * CH['closure_topology']
        cg = P1['regions']['T5']['environmental_effects']['continuity_gradient_strength']
        env['chi'] = (1-cg) * env['chi'] + cg * env_source()
        bsum = normalize01(sum(boundary_strength(s['P']) for s in states))
        eq = P1['regions']['T5']['environmental_effects']['dynamic_equilibrium_gain']
        env['persistent_memory'] = (1-eq) * env['persistent_memory'] + eq * bsum * normalize01(np.abs(env['chi']))
        env['adj_memory'] = (1-cg) * env['adj_memory'] + cg * normalize01(env['corridor_memory'] + bsum)
        record('T5', 'NOT(time-independent); persistence/Time-Shell admissible', 1)

        # T6 — dynamic persistent interaction / coupling-preparation.
        for s in states:
            s['C'] = conservative_redistribute(
                s['C'], P1['regions']['T6']['environmental_effects']['continuity_current_strength'],
                conductivity() * CH['redistribution_resistance'])
            s['shell'] = conservative_redistribute(
                s['shell'], P1['regions']['T6']['environmental_effects']['shell_circulation_strength'],
                conductivity() * CH['environment_admissibility'])
            st = P1['regions']['T6']['environmental_effects']['dynamic_equilibrium_stabilizer']
            cf = P1['regions']['T6']['environmental_effects']['closure_feedback_strength']
            s['P'] = (1-st) * s['P'] + st * ptarget1
            s['closure'] = (1-cf) * s['closure'] + cf * CH['closure_topology']
        tg = P1['regions']['T6']['environmental_effects']['chirality_tension_strength']
        env['chi'] = (1-tg) * env['chi'] + tg * env_source()
        bsum = normalize01(sum(boundary_strength(s['P']) for s in states))
        if n_manifolds >= 2:
            coupling = normalize01(geomean_fields(pair_src, CH['environment_admissibility'], 0.1 + 0.9*bsum))
        else:
            coupling = np.zeros(SHAPE)
        ce = P1['regions']['T6']['environmental_effects']['coupling_interface_exposure']
        st = P1['regions']['T6']['environmental_effects']['dynamic_equilibrium_stabilizer']
        env['corridor_memory'] = (1-ce) * env['corridor_memory'] + ce * coupling
        env['persistent_memory'] = (1-st) * env['persistent_memory'] + st * coupling * normalize01(np.abs(env['chi']))
        env['adj_memory'] = (1-st) * env['adj_memory'] + st * normalize01(env['corridor_memory'] + bsum)
        record('T6', 'temporally meaningful interaction regime', 1)

        # T7 — closure equilibrium/writeout; environment begins relaxing.
        target_sum = float(np.sum(CH['occupancy_load_1e']))
        for s in states:
            cr = P1['regions']['T7']['environmental_effects']['closure_recompression']
            s['closure'] = (1-cr) * s['closure'] + cr * CH['closure_topology']
            s['C'] *= target_sum / max(float(np.sum(s['C'])), 1e-15)
        # Interpret dynamic_history_retention=0.10 as a 10% relaxation step,
        # consistent with the supplied runtime report's slow environmental decay.
        for k in ('chi', 'adj_memory', 'corridor_memory', 'persistent_memory'):
            env[k] *= 0.90
        record('T7', 'stable recursive identity / temporal history readable', 1)
        return states, env, ledger, snap

    return run_T_with_env


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="Fresh directory outside the checkout")
    OUT = parser.parse_args().out.resolve()
    if OUT.is_relative_to(REPO):
        parser.error("Choose a destination outside the repository")
    refs = json.loads((ROOT / "REPLAY_BINDINGS.json").read_bytes())
    for name, digest in refs["source"].items():
        checked(SRC / name, digest)
    arrays = REPO / "framework/aera/sources/numerical/objects"
    z43, z48 = [
        np.load(checked(arrays / (digest + ".npz"), digest), allow_pickle=False)
        for digest in (refs["numerical"][name] for name in (
            "SOURCE_E043_MULTI_HISTORY_RESPONSE_STATES.npz",
            "SOURCE_E048_DRIVEN_FIXED_ENVIRONMENT_ESTAR.npz",
        ))
    ]
    run_T_with_env = build_probe()
    OUT.mkdir(parents=True, exist_ok=False)

    # Reproduce the E056 analysis from the original environmental field list.
    ENV_FIELDS = ["chi", "adj_memory", "corridor_memory", "persistent_memory"]

    def env43(k: int):
        return {f: z43[f"E{k:02d}_{f}"].astype(np.float64) for f in ENV_FIELDS}

    fresh_states, _, _, _ = run_T_with_env(1, False, False, initial_env=env43(0))
    C_fresh = fresh_states[0]["C"]

    R = []
    archive_recompute = []
    for k in range(1, 17):
        states, _, _, _ = run_T_with_env(1, False, False, initial_env=env43(k))
        rk = (states[0]["C"] - C_fresh).reshape(-1)
        R.append(rk)
        stored = z43[f"H{k:02d}_DeltaC_from_fresh"].reshape(-1).astype(np.float64)
        archive_recompute.append(float(np.linalg.norm(rk - stored)))
    R = np.stack(R)

    env_star = {f: z48[f].astype(np.float64) for f in ENV_FIELDS}
    star_states, _, _, _ = run_T_with_env(1, False, False, initial_env=env_star)
    r_star = (star_states[0]["C"] - C_fresh).reshape(-1)
    Y = R - r_star[None, :]

    # ---------------------------------------------------------------------------
    # E054/E055 common labeled weighted-tree state.
    # ---------------------------------------------------------------------------
    def read_csv(path):
        with path.open(newline="") as f:
            return list(csv.DictReader(f))

    peak_rows = read_csv(SRC / "SOURCE_E054_MERGE_TREE_PEAK_HEIGHTS.csv")
    merge_rows = read_csv(SRC / "SOURCE_E054_SUPERLEVEL_MERGE_TREE_EVENTS.csv")
    q_rows = read_csv(SRC / "SOURCE_E055_SHARED_WEIGHTED_TREE_COORDINATE.csv")
    PEAKS = ["R", "B1", "B2", "B3", "B4", "B5", "B6", "B7"]

    def w_for(history):
        p = {r["peak_label"]: float(r["normalized_peak_height"]) for r in peak_rows if r["history"] == history}
        m = sorted((r for r in merge_rows if r["history"] == history), key=lambda r: int(r["event_order_high_to_low"]))
        return np.array([p[x] for x in PEAKS] + [float(r["merge_level"]) for r in m], dtype=np.float64)

    W = np.stack([w_for(f"E{k}") for k in range(1, 17)])
    w_star = w_for("E*")
    X = W - w_star[None, :]
    q = np.array([float(r["shared_tree_coordinate_q"]) for r in q_rows], dtype=np.float64)

    # ---------------------------------------------------------------------------
    # Geometry first: fixed-origin distances, SVDs, ordering and incidence.
    # ---------------------------------------------------------------------------
    d_tree = np.linalg.norm(X, axis=1)
    d_resp = np.linalg.norm(Y, axis=1)
    U_t, s_t, Vt_t = np.linalg.svd(X, full_matrices=False)
    U_r, s_r, Vt_r = np.linalg.svd(Y, full_matrices=False)

    tree_pc1_energy = float(s_t[0] ** 2 / np.dot(s_t, s_t))
    response_pc1_energy = float(s_r[0] ** 2 / np.dot(s_r, s_r))
    tree_score1 = U_t[:, 0] * s_t[0]
    resp_score1 = U_r[:, 0] * s_r[0]
    if np.dot(tree_score1, resp_score1) < 0:
        resp_score1 = -resp_score1
    pc1_cos = float(np.dot(tree_score1, resp_score1) / (np.linalg.norm(tree_score1) * np.linalg.norm(resp_score1)))
    pc1_angle_deg = float(np.degrees(np.arccos(np.clip(pc1_cos, -1.0, 1.0))))

    # Strict response-distance ordering toward E*.
    response_order_inversions = []
    for i in range(16):
        for j in range(i + 1, 16):
            if d_resp[i] < d_resp[j]:
                response_order_inversions.append([i + 1, j + 1])

    # ---------------------------------------------------------------------------
    # Minimal finite maps: fixed-origin linear map from tree coordinates to response.
    # Nested tree principal coordinates quantify how much transverse information matters.
    # ---------------------------------------------------------------------------
    def fit_map(A, train=None):
        if train is None:
            train = np.arange(A.shape[0])
        B = np.linalg.lstsq(A[train], Y[train], rcond=None)[0]
        return A @ B, B

    def model_metrics(pred):
        res = Y - pred
        per = np.linalg.norm(res, axis=1)
        return {
            "global_relative_residual": float(np.linalg.norm(res) / np.linalg.norm(Y)),
            "max_absolute_residual": float(np.max(per)),
            "max_residual_over_E1_to_Estar": float(np.max(per) / d_resp[0]),
            "per_history_absolute_residual": per.tolist(),
        }

    model_rows = []
    model_json = {}
    for m in range(1, 13):
        A = U_t[:, :m] * s_t[:m]
        pred, _ = fit_map(A)
        met = model_metrics(pred)
        captured = 1.0 - met["global_relative_residual"] ** 2
        model_json[f"tree_pc_{m}"] = met
        model_rows.append({
            "model": f"tree_pc_{m}",
            "input_dimension": m,
            "response_energy_captured": captured,
            "global_relative_residual": met["global_relative_residual"],
            "max_absolute_residual": met["max_absolute_residual"],
            "max_residual_over_E1_to_Estar": met["max_residual_over_E1_to_Estar"],
        })

    pred_full, B_full = fit_map(X)
    model_json["full_tree_linear"] = model_metrics(pred_full)
    model_rows.append({
        "model": "full_tree_linear",
        "input_dimension": 14,
        "response_energy_captured": 1.0 - model_json["full_tree_linear"]["global_relative_residual"] ** 2,
        "global_relative_residual": model_json["full_tree_linear"]["global_relative_residual"],
        "max_absolute_residual": model_json["full_tree_linear"]["max_absolute_residual"],
        "max_residual_over_E1_to_Estar": model_json["full_tree_linear"]["max_residual_over_E1_to_Estar"],
    })

    for deg in (1, 2, 3):
        A = np.stack([q ** j for j in range(1, deg + 1)], axis=1)
        pred, _ = fit_map(A)
        met = model_metrics(pred)
        model_json[f"q_polynomial_degree_{deg}"] = met
        model_rows.append({
            "model": f"q_polynomial_degree_{deg}",
            "input_dimension": deg,
            "response_energy_captured": 1.0 - met["global_relative_residual"] ** 2,
            "global_relative_residual": met["global_relative_residual"],
            "max_absolute_residual": met["max_absolute_residual"],
            "max_residual_over_E1_to_Estar": met["max_residual_over_E1_to_Estar"],
        })

    # LOO audit for full tree and q-only linear model. This is diagnostic; E1 is endpoint extrapolation.
    def loo(A):
        out = []
        for i in range(16):
            train = np.array([j for j in range(16) if j != i])
            B = np.linalg.lstsq(A[train], Y[train], rcond=None)[0]
            pred = A[i] @ B
            out.append(float(np.linalg.norm(Y[i] - pred)))
        return np.array(out)

    loo_full = loo(X)
    loo_q = loo(q[:, None])

    # ---------------------------------------------------------------------------
    # Resolution firewall: E043 stored response arrays were float32. The actual source
    # runner replay discrepancy provides an intrinsic archive reconstruction floor.
    # ---------------------------------------------------------------------------
    archive_floor = float(max(archive_recompute))
    late_collision_rows = []
    for i in range(12, 16):
        late_collision_rows.append({
            "history": f"E{i+1}",
            "tree_distance_to_Estar": float(d_tree[i]),
            "recomputed_response_distance_to_Estar": float(d_resp[i]),
            "response_distance_over_E1_to_Estar": float(d_resp[i] / d_resp[0]),
            "below_E043_archive_recompute_floor": bool(d_resp[i] <= archive_floor),
        })

    first_pc_count_below_archive_floor = None
    for row in model_rows:
        if row["model"].startswith("tree_pc_") and row["max_absolute_residual"] <= archive_floor:
            first_pc_count_below_archive_floor = row["input_dimension"]
            break
    if model_json["full_tree_linear"]["max_absolute_residual"] <= archive_floor:
        full_tree_below_floor = True
    else:
        full_tree_below_floor = False

    # The tiny E055 transverse tree-energy fraction carries a much larger fraction of
    # response-orbit energy under a rank-1 tree map.
    tree_transverse_energy_fraction = 1.0 - tree_pc1_energy
    response_energy_missed_by_tree_pc1 = 1.0 - (1.0 - model_json["tree_pc_1"]["global_relative_residual"] ** 2)
    transverse_response_leverage = float(response_energy_missed_by_tree_pc1 / tree_transverse_energy_fraction)

    # ---------------------------------------------------------------------------
    # Outputs.
    # ---------------------------------------------------------------------------
    def write_rows(path, rows):
        if not rows:
            return
        with path.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader(); w.writerows(rows)

    orbit_rows = []
    for i in range(16):
        orbit_rows.append({
            "history": f"E{i+1}",
            "history_depth": i + 1,
            "tree_distance_to_Estar": float(d_tree[i]),
            "response_distance_to_Estar_recomputed": float(d_resp[i]),
            "response_distance_over_E1_to_Estar": float(d_resp[i] / d_resp[0]),
            "q": float(q[i]),
            "E043_stored_vs_recomputed_response_L2": archive_recompute[i],
            "loo_full_tree_residual_over_E1_to_Estar": float(loo_full[i] / d_resp[0]),
            "loo_q_linear_residual_over_E1_to_Estar": float(loo_q[i] / d_resp[0]),
        })
    write_rows(OUT / "ORBIT_GEOMETRY.csv", orbit_rows)
    write_rows(OUT / "MODEL_METRICS.csv", model_rows)
    write_rows(OUT / "LATE_INCIDENCE_AUDIT.csv", late_collision_rows)
    write_rows(OUT / "LOO_AUDIT.csv", [
        {"history": f"E{i+1}", "full_tree_LOO_residual_over_E1": float(loo_full[i]/d_resp[0]), "q_linear_LOO_residual_over_E1": float(loo_q[i]/d_resp[0])}
        for i in range(16)
    ])

    np.savez_compressed(
        OUT / "RECOMPUTED_DIRECT_FLOW_RESPONSE_ORBIT.npz",
        **{f"E{k:02d}_DeltaC_from_fresh_recomputed": R[k-1].reshape(32,32,32) for k in range(1,17)},
        Estar_DeltaC_from_fresh_recomputed=r_star.reshape(32,32,32),
    )
    np.savez_compressed(OUT / "FULL_TREE_LINEAR_MAP.npz", B_tree_to_response=B_full, w_star=w_star)

    summary = {
        "experiment": "E056",
        "status": "CLOSED_MODERATE",
        "parent_promotions": 0,
        "physical_dark_matter_witness": False,
        "source_native_typing": "r_k in im(D_C) ~= Flow/ker(D_C)",
        "E043_archive_recompute_L2_min": float(min(archive_recompute)),
        "E043_archive_recompute_L2_max": archive_floor,
        "response_E1_to_Estar_L2": float(d_resp[0]),
        "response_distance_order_inversions": response_order_inversions,
        "tree_pc1_tree_energy_fraction": tree_pc1_energy,
        "response_pc1_response_energy_fraction": response_pc1_energy,
        "tree_response_leading_history_cosine": pc1_cos,
        "tree_response_leading_history_angle_deg": pc1_angle_deg,
        "tree_machine_rank": int(np.linalg.matrix_rank(X)),
        "response_machine_rank": int(np.linalg.matrix_rank(Y)),
        "models": model_json,
        "full_tree_linear_below_E043_archive_recompute_floor": full_tree_below_floor,
        "first_tree_pc_count_with_max_residual_below_archive_floor": first_pc_count_below_archive_floor,
        "tree_transverse_energy_fraction": tree_transverse_energy_fraction,
        "response_energy_missed_by_tree_pc1": response_energy_missed_by_tree_pc1,
        "transverse_response_leverage_ratio": transverse_response_leverage,
        "loo_full_tree_E2_E12_max_residual_over_E1": float(np.max(loo_full[1:12]) / d_resp[0]),
        "loo_full_tree_E1_endpoint_extrapolation_residual_over_E1": float(loo_full[0] / d_resp[0]),
        "late_incidence": late_collision_rows,
        "interpretation": {
            "q": "excellent monotone orbit-order coordinate, not a sufficient linear response coordinate",
            "full_weighted_tree": "predicts the tested direct-flow response to below the E043 archival reconstruction floor under the fixed-origin linear map",
            "transverse_information": "small in tree-weight energy but response-bearing; do not discard E055 transverse corrections",
            "success_class": "MODERATE: full weighted tree succeeds; dominant q alone does not",
        },
        "next_handle": "TEST_CROSS_PROBE_STABILITY_OF_THE_WEIGHTED_TREE_TO_RESPONSE_MAP_WITH_THE_EXISTING_SOURCE_NEUTRAL_OXYGEN_READOUTS",
    }
    (OUT / "SUMMARY.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))

    z43.close()
    z48.close()


if __name__ == "__main__":
    main()
