"""Compare deposited hydrogen controls. No runner execution or application to Genesis."""
from pathlib import Path
from fractions import Fraction as Q
import csv,json
def verify():
    if not __debug__: raise RuntimeError('Enable assertions.')
    d=Path(__file__).parent/'records'
    def read(name):
        with (d/name).open(newline='',encoding='utf-8') as f:
            rows=list(csv.DictReader(f))
        assert [r['stage'] for r in rows]==['T'+str(i) for i in range(8)]
        return rows
    one,pair,without=[read(n) for n in ['ONE_H_T0_T7_control.csv','T0_T7_stage_metrics.csv','PAIR_CLOSURE_ABLATION_T0_T7.csv']]
    keys=('persistence_mean','closure_mean','shell_mean','timeshell_interface_strength_mean','timeshell_interface_strength_max')
    for j,(a,b,c) in enumerate(zip(one,pair,without)):
        for k in keys:assert a[k]==b[k]==c[k]
        m='environment_corridor_memory_mean'
        if j>=3: assert Q(a[m])==0<Q(b[m]) and Q(c[m])>0
    print('PASS 3 hydrogen ledgers, 8 stages, 5 matched per-copy summaries. Corridor memory separates one and two H copies at T3 through T7.')
    reg=json.loads((d/'phase3_ready_pipeline.json').read_text(),parse_float=Q)['regions']['T4']['environmental_effects']
    code=next(d.glob('*_reconstructed.py.txt')).read_text(encoding='utf-8')
    for piece in ('run_T(2, True, True)','run_T(1, False, False)','run_T(2, False, False)',"s['P'] = (1-pb) * s['P'] + pb * ptarget0","s['P'] = (1-kg) * s['P'] + kg * ptarget0","s['closure'] = (1-ca) * s['closure'] + ca * CH['closure_topology']"):
        assert piece in code
    # For each affine update with fixed target, a second application would
    # change its mean by r times the first increment, in real arithmetic.
    # Only the sign is tested, using the supplied first-pass ledgers.
    p_remaining=(1-reg['persistence_bias_strength'])*(1-reg['knot_admissibility_gain'])
    c_remaining=1-reg['closure_asymmetry_strength']
    for k,r in [('persistence_mean',p_remaining),('closure_mean',c_remaining)]:
        assert 0<r<1
        for rows in (one,pair,without):
            assert Q(rows[3][k])==0<Q(rows[4][k])
            assert r*(Q(rows[4][k])-Q(rows[3][k]))>0
    print('PASS stored T4 gains and positive first increments preclude literal idempotence of the two fixed-target field steps.')
if __name__=='__main__':verify()
