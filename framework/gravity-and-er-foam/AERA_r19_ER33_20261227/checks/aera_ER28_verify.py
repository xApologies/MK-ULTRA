"""Private aera ER28 checks, Python 3.9+ standard library, no network or external packages.
Run with python aera_ER28_verify.py. Optionally provide the two original H2 CSVs
in the order baseline and pair disabled. Without files, check the selected archival
values embedded below. Rational examples check algebra only. No fitted physics.

Repository xApologies/MK-ULTRA, revision d2f69832aaedb3de1d3698ae38165db8dc19af83
MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/LEDGER/R0_R7_three_cycle_metrics.csv
MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/LEDGER/PAIR_CLOSURE_ABLATION_R0_R7.csv
E050 RUN_R_WITH_LOCAL_CORRIDOR_STRESS.py lines 18-85, without imposed mask.
"""
from fractions import Fraction as Q
from pathlib import Path
import csv
import sys

def require(test, reason):
    if not test:
        raise ValueError(reason)

def infer_kappa(slope, admission):
    """Conditional on alias-free, independently supplied local gain and admission."""
    require(admission > 0, "An independent positive admission is required.")
    return Q(slope) / admission

def recover_surface(strain, pair, context, resistance):
    """For enabled, unmasked, unclipped candidate with a local field."""
    denom = pair * context * (1 - resistance)
    require(denom > 0, "R4 inversion loses the surface on this branch.")
    return Q(strain) / denom

def recover_gains(surfaces, inventories, gross):
    """Q is a total in inventory units. Include every contributing site exactly once."""
    require(len(surfaces) == len(inventories), "Unmatched site lists.")
    require(all(s >= 0 for s in surfaces) and all(m >= 0 for m in inventories)
            and gross >= 0, "Nonnegative inputs required.")
    norm = sum(s*m for s, m in zip(surfaces, inventories))
    require(norm > 0, "No exposure with positive inventory.")
    return [Q(gross)*s/norm for s in surfaces]

def test_elastic():
    # Equations 3 and 4. No phase or long-range terms. Fixed lift wells.
    li, lj, kb, gamma, eta = map(Q, (2, 3, 5, 1, 2))
    ui, uj = Q(1,7), Q(1,9)
    pair_k = kb - gamma**2 * (1/li + 1/lj)
    require(pair_k > 0, "Unstable example.")
    minima = []
    for offset in (Q(-1,4), Q(0), Q(1,4)):
        mi, mj = 1+offset, 1-offset
        drive = gamma*(ui+uj) + eta*(mi+mj)
        b = max(Q(0), drive/pair_k)
        hi, hj = ui + gamma*b/li, uj + gamma*b/lj
        require(b > 0 and kb*b == gamma*(hi+hj) + eta*(mi+mj), "Stationarity")
        energy = (li*(hi-ui)**2 + lj*(hj-uj)**2 + kb*b*b)/2 - b*(gamma*(hi+hj)+eta*(mi+mj))
        require(energy == pair_k*b*b/2-drive*b, "Energy after relaxation")
        minima.append((b, energy))
    require(len(set(minima)) == 1, "Density sum invariance")
    print("PASS  Relaxed energy and amplitude at fixed density sum")

def test_exchange():
    # Positive fields at two sites. Exact pedagogical inputs only.
    k = Q(3,25)
    fields = [(Q(2,3), Q(1,2), Q(1,3), Q(1,5)),
              (Q(1,4), Q(2,3), Q(3,4), Q(2,5))]
    inventories = [(Q(2), Q(2)), (Q(1), Q(4))]
    surfaces, masses, gains = [], [], []
    total = Q(0)
    for (s,p,d,r),(ci,cj) in zip(fields, inventories):
        g = k*s
        eps = p*s*d*(1-r)
        recovered = recover_surface(eps,p,d,r)
        require(recovered == s,"Surface")
        surfaces.append(recovered)
        masses.append(ci+cj)
        gains.append(g)
        ij, ji = g*ci, g*cj
        total += ij+ji
        require((ji-ij) == g*(cj-ci) and (ji+ij)/(ci+cj) == g, "Signed and gross")
        if ci == cj:
            require(ji-ij == 0 and ij+ji > 0, "Bidirectional balance")
    require(gains[0]/gains[1] == surfaces[0]/surfaces[1], "Relative response")
    require(recover_gains(surfaces, masses, total) == gains, "Scale from gross sum")
    for f, args in [(recover_surface, (0,0,1,0)),(recover_surface,(0,1,1,1)),
                    (recover_gains, ([0],[1],0)), (infer_kappa,(0,0))]:
        try:
            f(*args)
        except ValueError:
            continue
        raise AssertionError("A singular inverse was accepted.")
    require(infer_kappa(gains[0],Q(2,3)) == k, "Only if admission matches surface")
    print("PASS  Strain factors, gross exchange, relative scale and singular cases")

def test_modes():
    for g, target in ((Q(1,8), Q(9,16)), (Q(1,4), Q(1,4))):
        ci,cj = Q(1),Q(3)
        F = g*(cj-ci)
        ip,jp = ci+F,cj-F
        r = (jp-ip)/(cj-ci)
        require(ip+jp == ci+cj and r == 1-2*g and r*r == target, "Relaxation")
    # Nonconstant modes of the 3-site path with both edge weights 1/5.
    # For GravMode[0] = GravMode[1] = v, the next value is (I-s^2 L)v.
    # Recover sin^2(phi/2) from cos(phi) via the recurrence, without trig rounding.
    s2 = Q(9,4)
    def L(v):
        a,b,c = v
        return [(a-b)*Q(1,5),(2*b-a-c)*Q(1,5),(c-b)*Q(1,5)]
    samples = []
    for v in [[1,0,-1],[1,-2,1]]:
        lv=L(v)
        cont=[x-y for x,y in zip(v,lv)]
        wave=[x-s2*y for x,y in zip(v,lv)]
        r = cont[0] / v[0]
        twice_cos = (wave[0]+v[0])/v[0]
        require(all(u==r*x and w+x == twice_cos*x for u,w,x in zip(cont,wave,v)), "Mode alignment")
        sin2 = (2-twice_cos)/4
        require(0 < sin2 < 1 and 4*sin2 == s2*(1-r), "Phase identity")
        samples.append((sin2,r))
    (a,r1),(b,r2) = samples
    require(a/b == (1-r1)/(1-r2), "Relative phase test")
    require(a/b != (1-r1)/(1-r2+Q(1,10)), "Mismatched second mode should fail")
    print("PASS  Nonuniqueness, two common modes and one deliberate mismatch")

def check_archive(files):
    # Each row stores both equal one-way fractions once, the weighted strain,
    # and the R7 stable pair indicator. Net fraction is zero on both sides.
    target = [
        [('0.03953317524712755', s, 1) for s in (
            '0.05508333443678765','0.052199898638965396','0.05096118737986194')],
        [('0.03953314569023724','0.0',0)]]
    if files:
        require(len(files) == 2, "Supply both CSV files or omit both.")
        for path, rows in zip(files,target):
            with Path(path).open(encoding="utf-8-sig", newline="") as f:
                actual = {(int(r["cycle"]),r["metric"]):Q(r["value"]) for r in csv.DictReader(f)}
            for i,(gross,strain,stable) in enumerate(rows,1):
                for a,b in [('A','B'),('B','A')]:
                    require(actual[i,f'gross_exchange_{a}_to_{b}_fraction']==Q(gross), "Gross field")
                    require(actual[i,f'net_inventory_change_{a}_fraction']==0, "Net field")
                require(actual[i,"elastic_strain_weighted"]==Q(strain), "Weighted strain")
                require(actual[i,"stable_pair_edge"]==stable, "Stable edge")
        print("PASS  Compared the selected fields to both supplied CSVs")
    base,disabled=target
    require(len({Q(r[0]) for r in base})==1 and len({Q(r[1]) for r in base})==3,
            "Recorded gross and strain evolution")
    require(all(Q(r[0])>0 for r in base+disabled) and base[0][2]!=disabled[0][2], "Survival difference")
    print("PASS  Arithmetic on selected archived values")
if __name__ == "__main__":
    test_elastic()
    test_exchange()
    test_modes()
    check_archive(sys.argv[1:])
    print("Conditional algebra only. No physical coupling or quantum-gravity result is assumed verified.")
