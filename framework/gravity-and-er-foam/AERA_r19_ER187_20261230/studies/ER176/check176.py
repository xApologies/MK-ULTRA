"""ER176 • archived H₂ corridor under updated environmental memory.

Run  python -I -B check176.py [root]    (Python >=3.10, NumPy).
root defaults to this script's directory. Supply the extracted ER176
directory or its qmo/, inputs/ and records/ files listed below.

Scope. The positive result concerns the reconstructed H₂ pair with
fixed T7 host fields, static channels and normalized updated memory.
It is a bound for the real R4–R6 formulas on the binary64 inputs and
computed R1 surface and recoverability array. Separately check the three
floating point cycles. No cell is identified with a Genesis address.
No tuning or new physical coefficient is used.

All line numbers refer to MK43U_H2_concurrent_traversal_reconstructed.py.txt.
65–98 arrays, normalization and averages. 353–364 T7. 373 pair channel.
387–396 R1, 402–425 R2–R3. 429–457 R4. 460–505 R5–R6. 507–533 R7.
"""
from __future__ import annotations
import csv
from decimal import Decimal, localcontext, ROUND_FLOOR
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
import numpy as np

RUNNER = 'qmo/MK43U_H2_concurrent_traversal_reconstructed.py.txt'
LEDGER = 'records/R0_R7_three_cycle_metrics.csv'
DIGESTS = {
    RUNNER: '639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f',
    LEDGER: '89937445406eeec3a7988f2a2a93106d64a172c918ec78f46b64cfb9fefff8de',
    'records/phase3_ready_pipeline.json': 'bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef',
    'records/hydrogen_v2_manifest.json': '7b9c71a77cb135d836d020a5142c624f79a5cd4817c3dfbb2d8e2e5f9ee91da0',
    'inputs/er_foam_chirality_tensor_7x2x2x2x2x2.npy': 'a2154a2b8ddfdba394e554b6182c681947b961a457f4afe904b73f6e8c2f111a',
    'inputs/hydrogen_v2_chirality_field.npy': 'e0166dff4da52ea9b839692068b84ecd10017dde2a298d716c8201c3b783e4f4',
    'inputs/hydrogen_v2_source_projection_4d.npy': '4275f398bdbc662a5c949afae47945135b8bf9d1c9bad4b4d057fb735c27354f',
}


def read_runner(root):
    for path, digest in DIGESTS.items():
        assert hashlib.sha256((root/path).read_bytes()).hexdigest() == digest, path
    def record(path):
        return json.loads((root/'records'/path).read_text(encoding='utf8'))
    ns = dict(np=np, H_DIR=root/'inputs', ER_DIR=root/'inputs',
              P1=record('phase3_ready_pipeline.json'), H_MANIFEST=record('hydrogen_v2_manifest.json'))
    # Load just the verified data and runner routines, omitting export code.
    lines = (root/RUNNER).read_text(encoding='utf8').splitlines(keepends=True)
    exec(compile('\n'*64 + ''.join(lines[64:533]), RUNNER, 'exec'), ns)
    return ns


def floor_text(q):
    # Decimal truncation is only for display. All inequalities use integers.
    with localcontext() as ctx:
        ctx.prec, ctx.rounding = 16, ROUND_FLOOR
        return str(Decimal(q.numerator)/Decimal(q.denominator))


def certify(P, S, a, d, v, r):
    """Each post-memory z_i lies in [0,1], even after the constant-map rule.
    w_i=P_i S_i (a_i+z_i)/2. Independent z_i enlarge the achievable set.
    f(x)=x [r−(1−d)x−(x−v)_+] is concave for x>=0 and d<=1.
    Therefore f(w_i) >= min(f(L_i),f(U_i)) at the two interval endpoints.
    Denominators are exact common powers of two for all binary64 arrays.
    """
    fields = (P, S, a, d, v, r)
    assert all(x.shape == S.shape and np.all((x>=0) & (x<=1)) for x in fields)
    rows = [tuple(float(x).as_integer_ratio() for x in t)
            for t in zip(*(x.flat for x in fields), strict=True)]
    B = max(den for row in rows for _, den in row)
    T = 2*B**3  # common denominator of w
    lower = upper = worst = active = always_over = maybe_over = 0
    deficit = []
    for i, row in enumerate(rows):
        p, s, a0, d0, v0, r0 = (num*(B//den) for num, den in row)
        L = p*s*a0
        U = p*s*(a0+B)
        V = v0*(T//B)
        # g(x/T) scaled by B*T, where g(x)=r−(1−d)x−(x−v)_+.
        def g(x):
            return r0*T - (B-d0)*x - B*max(x-V, 0)
        assert 0 <= L <= U and (L>0) == (U>0)
        lower += L
        upper += U
        active += L>0
        always_over += L>V
        maybe_over += U>V
        worst += min(L*g(L), U*g(U))  # common scale B*T^2
        if L>0 and g(L)<0:
            deficit.append(tuple(map(int, np.unravel_index(i, S.shape))))
        else:
            assert U==0 or g(U)>0
    assert Fraction(lower,T)>Fraction(1e-15) and worst>0
    assert (S.size, active, always_over, maybe_over)==(32768,32764,57,1984)
    assert deficit==[(15,15,31)]
    bound = Fraction(worst, B*T*upper)
    print('Continuous context box on fixed arrays, exact dyadic arithmetic.')
    print('Positive support', active, 'of', S.size, '| local overload count between', always_over, 'and', maybe_over)
    print('Negative margin contribution throughout at zero-based index', deficit[0])
    for name, q in [('sum L', Fraction(lower,T)), ('sum U',Fraction(upper,T)),
                    ('sum of endpoint minima',Fraction(worst,B*T*T)), ('R5 margin lower bound',bound)]:
        print(name, '(rounded down)', floor_text(q))
    return bound


def audit(root):
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    ns = read_runner(root)
    H, E, _, _ = ns['run_T'](2, True, True)
    A, B = H
    assert A['label'] != B['label']
    for k in ('P','shell','chi','C'):
        assert np.array_equal(A[k], B[k])
    out, _, ledger, edge, snap = ns['run_R'](H, E, 3, True, True)
    for h, h2 in zip(H, out, strict=True):
        for k in ('P', 'shell', 'chi'):
            assert np.array_equal(h[k], h2[k])
    assert edge
    with (root/LEDGER).open(encoding='utf-8-sig',newline='') as f:
        archive = list(csv.DictReader(f))
    assert len(archive) == len(ledger) == 108
    for row, ref in zip(ledger, archive, strict=True):
        assert row == dict(stage=ref['stage'],cycle=int(ref['cycle']),
                           metric=ref['metric'],value=float(ref['value']))
    C = ns['CH']
    P, S = C['pair_closure_topology_H2'], snap['1']['surface']
    a, d, v = (C[k] for k in ('environment_admissibility','redistribution_resistance','open_shell_vacancy_1s1'))
    r = ns['geomean_fields'](C['closure_topology'],d,a)
    # Fixed host chi makes the overconstraint zero. R6 ancestry is True in
    # the runner. Nonnegative burdens and positive margin imply all three
    # individual capacity comparisons. Damping cannot increase strain.
    assert 0<=ns['P1']['regions']['T6']['environmental_effects']['dynamic_equilibrium_stabilizer']<=1
    # Lines 404–408 use the coupling supplied at phase3_ready_pipeline.json:158.
    # In the exact real model with that decimal k the sum mode has eigenvalue
    # one and the difference mode 1−2kS is bounded away from zero.
    settings = json.loads((root/'records/phase3_ready_pipeline.json').read_text(encoding='utf8'),
                          parse_float=Fraction)
    k = settings['regions']['T6']['environmental_effects']['coupling_interface_exposure']
    assert k>=0 and 1-2*k>0 and np.all((0<=S) & (S<=1))
    print('R2 real difference-mode factor at least', 1-2*k, '| equal inputs fixed algebraically')
    assert np.array_equal(out[0]['C'],out[1]['C'])
    diff = np.abs(out[0]['C'] - A['C'])
    print('Final binary64 host inventories equal | per host, changed entries vs T7',
          np.count_nonzero(diff), '| max difference', float(diff.max()))
    bound = certify(P,S,a,d,v,r)
    print('Archived binary64 replay, 108 ledger rows matched.')
    for cycle, count in enumerate((121,113,108),1):
        s = snap[str(cycle)]
        w = s['candidate']
        assert np.array_equal(s['surface'],S)
        assert np.all((P*S*(a/2)<=w) & (w<=P*S*((a+1)/2)))
        assert np.count_nonzero(w>v)==count
        m = {x['metric']:x['value'] for x in ledger if x['cycle']==cycle}
        assert m['chirality_overconstraint_weighted']==0
        assert m['recoverability_margin']>=bound
        assert m['stable_pair_edge']==1 and m['gate_bandwidth_capacity']==1
        print('Cycle', cycle, '| local overloads', count, '| R5 margin', m['recoverability_margin'], '| R6–R7 pass')
    # Hold the original T7 output and R2 computation fixed. Toggle only
    # run_R's existing pair channel. This isolates the preloaded pair input.
    _, _, alt, edge0, snap0 = ns['run_R'](H, E, 3, False, True)
    assert not edge0 and not any(np.any(x['candidate']) for x in snap0.values())
    assert all(x['value']==0 for x in alt if x['metric']=='stable_pair_edge')
    assert [x for x in ledger if x['stage']=='R2']==[x for x in alt if x['stage']=='R2']
    print('Same T7, all R2 rows unchanged, disabled pair channel. No candidate or stable pair in any cycle.')


if __name__=='__main__':
    audit(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent)
