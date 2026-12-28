#!/usr/bin/env python3
"""aera ER66. Small exact controls for conditional T5 accounting.
Python 3.10+ standard library. Run without flags to check the paper's examples.
--example {two,rectangle,forced,three} prints a synthetic record. --case FILE
checks one such record. --bound A 6 or --bound B 6 returns the least exterior
spread compatible with 6 units of core contribution in the special ER64 model.

A record has model "amounts" or "passive", states (two or four entries) and
an allowed list for each step. Every state has amount (nonnegative values
per site). For passive it also has volume (strictly positive). An allowed list
has [old index,new index] pairs (zero-based). Include retained portions,
exterior inputs and departures explicitly throughout a closed inventory.
Optional mask per state (all or none) gives 0/1 membership in one region.
Optional tagged_source is a 0/1 mask on the initial state, for passive only.
It requests the final tagged total in the last mask under the ADDITIONAL
assumption of identical linear transport on each tagged subdensity and
independent stage choices. Do not use if correlations restrict these choices.
For old-cut amounts and changes of membership use separately matched sites.

Use integers or strings such as "4/3". Output amounts are exact strings.
Enumerates bases, so intended for small finite controls only. Each step
represents one aggregate assignment of portions. No inference of hidden
crossings within a step, preferred physical history, quantum gravity law,
calibration, or Genesis origin. Research alongside frozen r19.
Base 8826b077f0eed91e2238322916ed31e74cc9416b.
"""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import argparse
import json


def need(ok, why):
    if not ok:
        raise ValueError(why)


def qty(x):
    need(type(x) in (int, str, F), "expected integer or exact rational string")
    x = F(x)
    need(x >= 0, "negative amount")
    return x


def vec(xs):
    need(isinstance(xs, (list, tuple)) and xs, "empty input")
    return tuple(map(qty, xs))


def mask(xs, n):
    need(isinstance(xs, (list, tuple)) and len(xs) == n and
         all(type(x) is int and x in (0, 1) for x in xs), "expected binary mask")
    return tuple(xs)


def unique_keys(items):
    need(len(items) == len(dict(items)), "duplicate JSON key")
    return dict(items)


def dot(x, y):
    need(len(x) == len(y), "length mismatch")
    return sum((a*b for a, b in zip(x, y)), F(0))


def ratio(m, v):
    need(len(v) == len(m) and min(v) > 0, "positive volumes required")
    return tuple(F(x)/F(y) for x, y in zip(m, v))


def moving(m, n, a, b):
    """Two exact endpoint conventions. Matching of sites is a premise."""
    need(len(a) == len(b) == len(m) == len(n), "use a common site frame")
    total = dot(n, b)-dot(m, a)
    old = dot(n, a)-dot(m, a)
    new = dot(n, b)-dot(m, b)
    return dict(change=total, old_cut=old, membership_at_end=total-old,
                new_cut=new, membership_at_start=total-new, order_gap=new-old)


def reduce_rows(rows, width):
    """Exact elimination on the augmented system. None means inconsistent."""
    a = [list(map(F, r)) for r in rows]
    rank = 0
    for j in range(width):
        i = next((i for i in range(rank, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[rank], a[i] = a[i], a[rank]
        p = a[rank][j]
        a[rank] = [x/p for x in a[rank]]
        for r in range(len(a)):
            if r != rank and a[r][j]:
                t = a[r][j]
                a[r] = [x-t*y for x, y in zip(a[r], a[rank])]
        rank += 1
    return None if any(r[-1] for r in a[rank:]) else a[:rank]


def corners(rows, n):
    """Every vertex has independent positive columns extendible to a basis."""
    a = reduce_rows(rows, n)
    if a is None:
        return []
    k = len(a)
    out = set()
    for cols in combinations(range(n), k):
        red = reduce_rows([[r[j] for j in cols]+[r[-1]] for r in a], k)
        if red is None or len(red) != k or any(r[-1] < 0 for r in red):
            continue
        x = [F(0)]*n
        for j, r in zip(cols, red):
            x[j] = r[-1]
        out.add(tuple(x))
    return sorted(out)


def plans(left, right, edges, volume=None):
    """Project all basic solutions to endpoint amount assignments."""
    n = len(edges)
    if volume:
        v, w = volume
        d = ratio(left, v)
        ratio(right, w)
    else:
        v, w = left, right
        d = (F(1),)*len(left)
    rows = [[int(i == a) for i, j in edges]+[val] for a, val in enumerate(v)]
    rows.extend([int(j == b) for i, j in edges]+[val] for b, val in enumerate(w))
    if volume:
        rows.extend([d[i]*int(j == b) for i, j in edges]+[val]
                    for b, val in enumerate(right))
    Q = corners(rows, n)
    flows = [tuple(z*d[i] for z, (i, j) in zip(q, edges)) for q in Q]
    if volume:
        e = ratio(right, w)
        loss = dot(d, left)-dot(e, right)
        for q in Q:
            need(loss == sum(z*(d[i]-e[j])**2 for z, (i, j) in zip(q, edges))
                 and loss >= 0, "density identity failure")
    return Q, flows


def rng(xs):
    xs = tuple(xs)
    return {"min": min(xs), "max": max(xs)}


def analyze(rec):
    keys = {"model", "states", "allowed"}
    need(isinstance(rec, dict) and keys <= set(rec) <= keys | {"tagged_source"}, "case keys")
    states, route = rec['states'], rec['allowed']
    need(isinstance(states, list) and len(states) in (2, 4) and
         isinstance(route, list) and len(route) == len(states)-1, "one or three stages")
    need(rec['model'] in ("amounts", "passive"), "model")
    passive = rec['model'] == "passive"
    usemask = any("mask" in r for r in states)
    names = {"amount"} | ({"mask"} if usemask else set()) | ({"volume"} if passive else set())
    need(all(isinstance(r, dict) and set(r) == names for r in states), "inconsistent fields")
    m = [vec(r['amount']) for r in states]
    v = [vec(r['volume']) for r in states] if passive else []
    b = [mask(r['mask'], len(x)) for r, x in zip(states, m)] if usemask else []
    if passive:
        for t, vol in zip(m, v):
            ratio(t,vol)
    report = dict(model=rec['model'], feasible=True, steps=[])
    if "tagged_source" in rec:
        need(usemask and passive, "tag propagation requires passive model and mask")
        start = mask(rec['tagged_source'], len(m[0]))
        tags = {tuple(x*y for x, y in zip(m[0], start))}
    for k, pairs in enumerate(route):
        a, z = m[k:k+2]
        need(isinstance(pairs, list) and all(isinstance(e, (tuple, list)) and len(e) == 2 and
             all(type(i) is int and 0 <= i < N for i, N in zip(e, (len(a), len(z))))
             for e in pairs), "invalid edge")
        edges = [tuple(e) for e in pairs]
        need(len(set(edges)) == len(edges), "duplicate edge")
    labels = ["Propagate5", "Redistribute5", "Close5"] if len(states) == 4 else ["step"]
    for k, pairs in enumerate(route):
        a, z = m[k:k+2]
        edges = [tuple(e) for e in pairs]
        q, f = plans(a, z, edges, v[k:k+2] if passive else None)
        step = dict(stage=labels[k], feasible=bool(q), vertices=len(q))
        report['steps'].append(step)
        if not q:
            report.update(feasible=False, failure="incompatible observations or allowed routes")
            return report
        step["amount_ranges"] = [dict(edge=e, **rng(row[t] for row in f))
                                 for t, e in enumerate(edges)]
        step["amount_plan_unique"] = len(set(f)) == 1
        if usemask:
            step["region_change"] = dot(z, b[k+1])-dot(a, b[k])
            step["old_exterior_to_new_region"] = rng(
                sum((row[t] for t, (i, j) in enumerate(edges) if not b[k][i] and b[k+1][j]), F(0))
                for row in f)
        if passive:
            step["spread_loss"] = dot(a, ratio(a, v[k]))-dot(z, ratio(z, v[k+1]))
            if 'tagged_source' in rec:
                nxt = set()
                for tagged, row in product(tags, q):
                    d = ratio(tagged, v[k])
                    out = [F(0)]*len(z)
                    for (i, j), weight in zip(edges, row):
                        out[j] += d[i]*weight
                    need(sum(out) == sum(tagged) and all(x <= y for x, y in zip(out, z)),
                         "tag conservation failure")
                    nxt.add(tuple(out))
                tags = nxt
    if 'tagged_source' in rec:
        report["tagged_amount_in_final_region"] = rng(dot(t, b[-1]) for t in tags)
    return report


def least_spread(bead, x):
    """ER64 synthetic control. x is retained core-origin content in shell."""
    x = qty(x)
    need(bead in ("A", "B") and x <= 12, "bead A or B, amount in [0,12]")
    if bead == "B":
        return 2 + 6*x/(24-x)
    if x <= 2:
        return F(2)
    if x <= 6:
        return 2 + 6*(x-2)/(26-x)
    c = (x-6)/6
    return 2 + (6+50*c)/(5-c)


def witness(bead, x):
    """One explicit minimum-spread plan with divisible exterior support."""
    x = qty(x)
    L = least_spread(bead, x)
    if bead == "A":
        a, b, c = min(F(1), x/2), min(F(1), max(F(0), (x-2)/4)), max(F(0), (x-6)/6)
        core = {2:F(1), 4:F(1), 6:F(1)}
    else:
        a, b, c = F(0), x/4, F(0)
        core = {4:F(3)}
    sent = {2:a, 4:b, 6:c}
    # Each row: origin, density, assigned volume, destination, destination density.
    rows = []
    for d, vol in core.items():
        rows.extend([('core',d,vol-sent[d],'embedded',d),
                     ('exterior',d,sent[d],'embedded',d),
                     ('core',d,sent[d],'shell',min(3,d))])
    rows.append(('exterior',2,3-a,'shell',2))
    r = (18-4*b-6*c)/(6-b-c)
    rows.append(('exterior',r,6-b-c,'shell',3))
    rows = [item for item in rows if item[2]]
    need(all(vol > 0 and d >= 0 for _, d, vol, _, _ in rows), "witness positivity")
    outside = [(v,d) for u,d,v,p,y in rows if u == 'exterior']
    need(sum(v for v,d in outside) == 9 and sum(v*d for v,d in outside) == 24,
         "exterior balance")
    need(sum(v*(d-F(8,3))**2 for v,d in outside) == L, "minimum not attained")
    need(sum(v*d for u,d,v,p,y in rows if u=='core' and p=='shell') == x, "source total")
    for p, d, target in [('shell', 2, 3), ('shell', 3, 6)]+[
            ('embedded', d, vol) for d,vol in core.items()]:
        group = [(v,h) for _,h,v,dest,y in rows if dest==p and y==d]
        need(sum(v for v,h in group) == target and sum(v*h for v,h in group) == target*d,
             "receiver check")
    return dict(bead=bead, shell_from_core=x, minimum_exterior_spread=L, rows=rows)


def example(which):
    pair = [[0,0],[0,1],[1,0],[1,1]]
    def s(m, v=None, b=(0,1)):
        return dict(amount=m, mask=b, **(dict(volume=v) if v else {}))
    direct = [[0,0],[1,1]]
    if which == 'rectangle':
        return dict(model="amounts", states=[s([4,4]),s([4,4])], allowed=[pair])
    if which == 'forced':
        return dict(model="amounts", states=[s([4,4]),s([3,5])], allowed=[pair[:2]+[[1,1]]])
    if which == 'two':
        return dict(model="passive", states=[s([8,2],[2,2]),s([4,6],[1,3])],
                    allowed=[pair], tagged_source=[1,0])
    if which == 'three':
        return dict(model="passive", states=[s([8,2],[2,2]),s([8,2],[2,2]),
                    s([4,6],[1,3]),s([4,6],[1,3])],
                    allowed=[direct,pair,direct], tagged_source=[1,0])
    raise ValueError("unknown example")


def controls():
    need(__debug__, "enable assertions to run controls")
    # Compare the two endpoint accounting conventions independently.
    cases = 0
    for data in product(range(3), repeat=4):
        u, v, w, z = data
        before, after = (u+v, w+z), (u+w, v+z)
        for marks in product((0,1), repeat=4):
            a, b = marks[:2], marks[2:]
            r = moving(before, after, a, b)
            assert r['old_cut'] == (v-w)*(a[1]-a[0])
            assert r['new_cut'] == (v-w)*(b[1]-b[0])
            assert r['change'] == r['old_cut']+r['membership_at_end']
            assert r['change'] == r['new_cut']+r['membership_at_start']
            assert r['order_gap'] == sum((j-i)*(n-m) for i,j,m,n in zip(a,b,before,after))
            cases += 1
    print(cases,"moving-boundary identities passed.")
    # Every binary 2 x 2 admissibility pattern, inventories in [0,3].
    # Independent comparison enumerates integer plans by the upper-left entry.
    tested = unique = many = bad = 0
    edges = list(product(range(2),repeat=2))
    for a,b,c,d in product(range(4), repeat=4):
        if a+b != c+d:
            continue
        for gate in product((0,1), repeat=4):
            kept = [e for e,g in zip(edges,gate) if g]
            actual = set()
            for z in range(min(a,c)+1):
                plan = (z,a-z,c-z,b-c+z)
                if min(plan) >= 0 and all(yes or t == 0 for t,yes in zip(plan,gate)):
                    actual.add(tuple(t for t,yes in zip(plan,gate) if yes))
            _, f = plans((a,b),(c,d),kept)
            assert set(f) == ({min(actual),max(actual)} if actual else set())
            tested += 1
            if not f: bad += 1
            elif len(f)==1: unique += 1
            else: many += 1
    print(tested,"route tests:",unique,"unique,",many,"ambiguous,",bad,"infeasible.")
    # Two distinct densities. Compare closed form to independently solved data.
    n = 0
    for p,r in product(range(1,5),repeat=2):
        if p==r: continue
        for a,b,c,d in product(range(3), repeat=4):
            if not min(a+b,c+d,a+c,b+d): continue
            V, W = (F(a+b),F(c+d)), (F(a+c),F(b+d))
            m, z = (p*V[0],r*V[1]), (F(p*a+r*c),F(p*b+r*d))
            Q, f = plans(m,z,edges,[V,W])
            assert Q==[(a,b,c,d)] and f==[(p*a,p*b,r*c,r*d)]
            assert tuple((x-r*w)/(p-r) for x,w in zip(z,W))==(a,b)
            n += 1
    print(n,"distinct-density reconstructions passed.")
    # All three maps conserve the same measure on this constructed example.
    for ex in ['two','three']:
        obj=analyze(example(ex))
        assert obj['tagged_amount_in_final_region']=={'min':4,'max':4}
        assert sum(s['spread_loss'] for s in obj['steps'])==6
    e=example('two')
    e['states'][0]['amount']=[4,4]
    e['states'][1]['amount']=[2,6]
    assert analyze(e)['tagged_amount_in_final_region']==dict(min=2,max=4)
    e['states'][1]['amount']=[3,5]
    assert not analyze(e)['feasible']
    assert not analyze(example('rectangle'))['steps'][0]['amount_plan_unique']
    assert analyze(example('forced'))['steps'][0]['amount_plan_unique']
    # ER64 control: outside mean and dispersion and the exact witnesses.
    mean=F(8,3)
    assert sum((d-mean)**2 for d in [2]*3+[3]*6)==2
    assert least_spread('A',2)==least_spread('B',0)==2
    assert least_spread('A',6)==least_spread('B',4)==F(16,5)
    assert least_spread('A',12)==16 and least_spread('B',12)==8
    for bead in 'AB':
        for i in range(145):
            x=F(i,12)
            witness(bead,x)
    print("290 exact spread witnesses passed.")
    # Independent finite search over allocations to the shell of the three
    # core cells. Exterior portions within a receiver group can be identical,
    # which minimizes the loss in that group for the specified core transfers.
    counter=0
    choices=[(F(i,4),F(j,4)) for i in range(5) for j in range(5-i)]
    for bead, donors in [('A',(2,4,6)),('B',(4,4,4))]:
        best={}
        for alloc in product(choices,repeat=3):
            loss=F(0)
            feasible=True
            for j,(target,size) in enumerate(((2,3),(3,6))):
                y=tuple(s[j] for s in alloc)
                rem=size-sum(y)
                bal=target*size-dot(y,donors)
                if bal<0 or (not rem and bal):
                    feasible=False
                    break
                loss+=sum(h*(d-target)**2 for h,d in zip(y,donors))
                if rem: loss+=(bal-rem*target)**2/rem
            if not feasible: continue
            x=sum((u+v)*d for (u,v),d in zip(alloc,donors))
            assert loss+2>=least_spread(bead,x)
            best[x]=min(best.get(x,loss+2),loss+2)
            counter+=1
        for x in ([0,2,6,12] if bead=='A' else [0,4,8,12]):
            assert best[x]==least_spread(bead,x)
    print(counter,"feasible quarter-cell allocations respect the bounds.")
    # Neither row sums alone nor a uniform exterior is sufficient.
    P=((1,0),(1,0))
    v=(1,1)
    old=(3,1)
    updated=tuple(dot(row,old) for row in P)
    assert all(dot(row,v)==1 for row in P)
    assert tuple(dot(col,v) for col in zip(*P))==(2,0)
    assert updated==(3,3) and dot(v,updated)!=dot(v,old)
    assert plans(old,updated,edges,[v,v])[0]==[]
    assert sum(v*(d-mean)**2 for v,d in [(9,mean)]) < 2
    for field,val in [('amount',[0.5,1]),('volume',[0,2]),('mask',[1,2])]:
        e=example('two')
        e['states'][0][field]=val
        try: analyze(e)
        except ValueError: continue
        raise AssertionError('invalid input accepted')
    print("PASS. ER66 conditional inventory, routing and density checks.")


def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    opts=p.add_mutually_exclusive_group()
    opts.add_argument('--case',type=Path)
    opts.add_argument('--example',choices=['two','three','rectangle','forced'])
    opts.add_argument('--bound',nargs=2,metavar=('BEAD','X'))
    args=p.parse_args()
    try:
        if args.case:
            result=analyze(json.loads(args.case.read_text(encoding="utf-8"),object_pairs_hook=unique_keys))
        elif args.bound:
            result=witness(*args.bound)
        elif args.example:
            result=example(args.example)
        else:
            return controls()
        print(json.dumps(result,default=str,indent=2))
    except (TypeError,ValueError,ZeroDivisionError,OSError) as exc:
        p.error(str(exc))


if __name__ == '__main__':
    main()
