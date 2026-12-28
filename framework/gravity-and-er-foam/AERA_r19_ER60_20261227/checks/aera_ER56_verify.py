#!/usr/bin/env python3
"""aera | ER56. Python 3.10+, standard library only. No network or writes.

Run without options to check the printed comparison and derived examples.
Use --step FILE (or --step - for stdin) to check two independently specified
readings against the closed simultaneous historical rule (N.7b).
Use integers or strings for exact rational values. Sites are numbered from 0.
Supply one entry [i,j,PastAffinity] per undirected pair. Example input
{"before":[1,1,0,0],"after":["9/20","9/20","11/20","11/20"],
 "edges":[[0,1,"1/2"],[1,2,1],[2,3,"1/2"],[3,0,1]]}

The example is a diagnostic, not a source assignment of SiteCont.
The program checks an entire vector equality, never a least-squares fit.
It reports the algebraic sign and the convex-averaging bound separately.
It does not infer the admissible carrier, projection, weights or reading.
It does not assert any historical profile is a physical law.

Frozen source at https://github.com/xApologies/MK-ULTRA/tree/
06d9e3d28fb5f0caba91710197cc192fdbf2b19f/framework/aera/r19/edition/chapters
0007-Chirality.md lines 283-294 and 315-319, N-Nature.md lines 265-290,
0010-Transduction.md lines 4186-4192, 0016-C01.md lines 2009-2020.
"""
from argparse import ArgumentParser
from fractions import Fraction as Q
import json
import sys


def exact(value):
    if isinstance(value, bool) or not isinstance(value, (int, str, Q)):
        raise ValueError("Expected integer or rational string")
    return Q(value)


def require(condition, label):
    if not condition:
        raise ValueError(label)


def check(before, after, edges):
    """Exact identification, signed currents into the first endpoint."""
    require(isinstance(before, (list, tuple)) and isinstance(after, (list, tuple))
            and len(before) == len(after) > 0, "Mismatched or empty states")
    require(isinstance(edges, (list, tuple)), "Expected an edge list")
    c = tuple(map(exact, before))
    delta = [exact(y)-x for x, y in zip(c, after)]
    n = len(c)
    degree, drive = [Q(0)]*n, [Q(0)]*n
    stress = [Q(0)]*n
    seen, base = set(), []
    for edge in edges:
        require(isinstance(edge, (list, tuple)) and len(edge) == 3,
                "Expected edge [i,j,affinity]")
        i, j, val = edge
        require(type(i) is type(j) is int and 0 <= i < n and 0 <= j < n
                and i != j, "Invalid endpoint")
        key = tuple(sorted((i,j)))
        require(key not in seen, "Give each undirected pair once")
        seen.add(key)
        h = exact(val)
        require(0 <= h <= 1, "Historical affinity outside [0,1]")
        diff = h*(c[j]-c[i])
        base.append((i,j,diff))
        degree[i] += h
        degree[j] += h
        drive[i] += diff
        drive[j] -= diff
        stress[i] += abs(diff)
        stress[j] += abs(diff)
    energy = -sum(x*y for x,y in zip(c,drive))
    require(energy == sum((c[j]-c[i])*v for i,j,v in base), "Energy check")
    result = dict(delta=delta, drive=drive, stress=stress,
                  total_change=sum(delta), dirichlet=energy, FluxPair=None)
    if not energy:
        require(not any(drive), "Zero energy with nonzero drive")
        result["status"] = "inconsistent" if any(delta) else "unidentified"
        return result
    candidate = -sum(x*y for x,y in zip(c,delta))/energy
    residual = [z-candidate*g for z,g in zip(delta,drive)]
    if any(residual):
        result.update(status="inconsistent", residual=residual)
        return result
    currents = [(i,j,candidate*v) for i,j,v in base]
    result.update(status="unique algebraic value", FluxPair=candidate,
                  nonnegative=candidate >= 0,
                  convex=0 <= candidate*max(degree) <= 1,
                  currents_into_first=currents)
    return result


def ring(rows):
    """Four sites in Figure 7.10, evaluated simultaneously, not in place."""
    require(len(rows) == 4 and all(len(x) == 2 for x in rows), "Four rows of two")
    return tuple(tuple(max(Q(0), Q(2,5)*(rows[i-1][k]+rows[(i+1)%4][k])
                           - Q(1,10)*rows[i][k]) for k in range(2))
                 for i in range(4))


def totals(rows):
    return tuple(map(sum,zip(*rows)))


def sums(rows):
    return tuple(map(sum,rows))


def norm(rows):
    t = sum(sums(rows))
    require(t > 0, "Normalization has no value at zero")
    return tuple(Q(z,t) for z in sums(rows))


def pair(x, y):
    return ((x,y),(x,y),(y,x),(y,x))


def read(rows, power):
    return tuple((Q(1)+(x-y)**power)/2 for x,y in rows)


def run():
    a, b, zero = (1,0), (0,1), (0,0)
    # Exact recomputation from the figure caption, including unrounded digits.
    x0 = (a,b,(Q(7,10),Q(1,5)),(Q(1,10),Q(4,5)))
    x1 = ring(x0)
    x2 = ring(x1)
    x3 = ring(x2)
    require(x1 == ((0,Q(72,100)),(Q(68,100),0),
                   (0,Q(70,100)),(Q(67,100),0)), "Step 1")
    require(x2 == ((Q(54,100),0),(0,Q(568,1000)))*2, "Step 2")
    require(x3 == ((0,Q(4544,10000)),(Q(432,1000),0))*2, "Step 3")
    series = (x0,x1,x2,x3)
    for n,rows in enumerate(series):
        print("Figure 7.10, step",n, "channels",*[str(v) for v in totals(rows)],
              "sum",sum(sums(rows)))
    diff = [tuple(y-x for x,y in zip(totals(i),totals(j)))
            for i,j in zip(series,series[1:])]
    determinant = diff[0][0]*diff[1][1]-diff[0][1]*diff[1][0]
    require(determinant == Q(-18,625), "Signed affine determinant")
    require(sum(sums(x0))-sum(sums(x1)) == Q(103,100), "Conservation loss")
    # A symmetric ring with arbitrary affinities has no flow across this cut.
    c,cp = norm(x0),norm(x1)
    require(c[0] == c[1] and c[2] == c[3], "Flat cut")
    require(cp[0]+cp[3]-c[0]-c[3] == Q(1,554), "Normalized cut discrepancy")
    print("Affine determinant", determinant, "| normalized cut discrepancy 1/554")
    unit_edges = [(i,(i+1)%4,1) for i in range(4)]
    for r in (sums,norm):
        require(check(r(x0),r(x1),unit_edges)["status"]=="inconsistent","Raw or norm")
    # Effective subtraction in each channel, then matched normalized controls.
    def removed(rows):
        return tuple(sum(min(Q(1,10)*rows[i][k],
                             Q(2,5)*(rows[i-1][k]+rows[(i+1)%4][k]))
                         for k in range(2)) for i in range(4))
    require(removed(x0) == tuple(Q(t,100) for t in (4,8,6,9)), "Effective losses")
    one = tuple((t,0) for t in sums(x0))
    alt = tuple((0,t) if i%2 else (t,0) for i,t in enumerate(sums(x0)))
    require(norm(one) == norm(alt) == c, "Same scalar start")
    require(norm(ring(one)) == tuple(Q(t,266) for t in (66,66,67,67)), "One channel")
    require(norm(ring(alt)) == (Q(1,4),)*4, "Alternating control")
    for rows,rate in [(one,Q(4,7)),(alt,Q(1,2)),(x1,Q(1,2)),(x2,Q(1,2))]:
        res = check(norm(rows),norm(ring(rows)),unit_edges)
        require(res["FluxPair"] == rate, "Normalized comparison product")
        require(res["convex"] == (rate == Q(1,2)), "Averaging bound check")
    require(norm(x2) == tuple(Q(t,554) for t in (135,142,135,142)), "Second pattern")
    require(norm(x3) == norm(x2)[::-1], "Reversal on checkerboard")
    print("Uniform-affinity products on controls 4/7 and 1/2. Printed late steps 1/2.")
    test = (b,a,a,a)
    require(norm(test) == norm((a,)*4) == norm(ring((a,)*4)), "Flat controls")
    require(norm(ring(test)) == tuple(Q(x,29) for x in (8,7,7,7)), "Flat output")
    require(check(norm(test),norm(ring(test)),unit_edges)["status"]=="inconsistent",
            "Flat obstruction")
    # Representative finite comparisons only. The general identities and
    # additivity proof for arbitrary real rows are in the accompanying note.
    x,y = x0[2:]
    w = tuple(i+j for i,j in zip(x,y))
    require(ring((x,zero,y,zero)) == ring((w,zero,zero,zero)), "Common successor")
    require(1-Q(4,5)**2 == Q(9,25), "Obstruction factor")
    # Same input field, signs and mismatches. Rotations 0,pi/2,pi/2,0.
    h = [(0,1,Q(1,2)),(1,2,1),(2,3,Q(1,2)),(3,0,1)]
    for power,rate in [(1,Q(11,20)),(3,Q(1001,2000))]:
        rows = pair(Q(1),Q(0))
        require(read(rows,power) == (1,1,0,0), "Initial state")
        for step in range(6):
            nxt = ring(rows)
            u,v = rows[0]
            require(nxt == pair((3*u+4*v)/10,(4*u+3*v)/10),"Invariant family")
            curr = read(rows,power)
            succ = read(nxt,power)
            res = check(curr,succ,h)
            require(res["FluxPair"] == rate and res["convex"], "Exact recurrence")
            require(len(set(res["stress"]))==1, "Common stress")
            if step == 0:
                print("Diagnostic power",power,"first site after",succ[0],
                      "unique rate for this reading",rate)
            rows = nxt
    # Independent neighbor-averaging branch. This is not the figure.
    levels = [0,2,3,1]
    avg = [Q(levels[i-1]+levels[(i+1)%4],2) for i in range(4)]
    require(check(levels,avg,unit_edges)["FluxPair"] == Q(1,2), "Averaging branch")
    require(check([1,1],[1,1],[(0,1,1)])["status"]=="unidentified", "Equilibrium")
    require(check([1,0],[1,0],[(0,1,1)])["FluxPair"]==0, "Zero transfer multiplier")
    require(check([1,0],[2,-1],[(0,1,1)])["nonnegative"] is False,"Negative sign")
    require(check([1,0,2],[0,1,2],[(0,1,1),(1,2,1)])["status"]=="inconsistent",
            "Total conservation alone")
    require(check([1,0,2,0],[0,1,1,1],[(0,1,1),(2,3,1)])["status"]=="inconsistent",
            "No common rate across components")
    print("Exact checks passed. No physical coupling was selected.")


if __name__ == "__main__":
    parser = ArgumentParser(description="ER56 exact closed-step checks")
    parser.add_argument("--step", help="JSON file, or - for standard input")
    args = parser.parse_args()
    try:
        if args.step is None:
            run()
        else:
            if args.step == "-":
                data = json.load(sys.stdin)
            else:
                with open(args.step, encoding="utf-8") as f:
                    data = json.load(f)
            require(isinstance(data,dict) and set(data)=={"before","after","edges"},
                    "Expected only before, after, edges")
            print(json.dumps(check(**data), default=str, indent=2))
    except (ValueError, OSError, ZeroDivisionError, TypeError) as err:
        parser.error(str(err))
