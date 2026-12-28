#!/usr/bin/env python3
"""aera ER68 | Exact containment and boundary tests. Requires Python 3.10+ only.

Run with no arguments for the constructed controls, --example NAME for a
JSON input, --case FILE to analyze, --orders for all ER67 layouts and
--slots M to test a stipulated address granularity. No network or file writes.

marked: Rows in before/after are portions in witnessed correspondence.
Columns count disjoint cells of each independently weighted class. Each
class has one positive weight across both states. To allow weight changes
use separate columns. Constraints times weights = totals. With constraints
provide a positive feasible probe. This is checked, not treated as data.
Only equality constraints plus strict positivity are supported. Supply
every needed comparison, admissibility and alignment externally.

chain: old_lengths and observed new_lengths on one ordered path. Tests
the reciprocal-weight, scalar, unloaded response with matched length
and containment. boundary_shift is right displacement minus left.
'new_lengths' can be omitted for prediction. No density input is used.
ER67 benchmark operations are separate and use its specified test profile.
"""
from fractions import Fraction as F
from itertools import combinations, product, accumulate
from collections import Counter
from argparse import ArgumentParser
from pathlib import Path
import json


def require(ok, why):
    if not ok:
        raise ValueError(why)


def q(value):
    require(type(value) in (int, str, F), 'Use integers or quoted fractions.')
    return F(value)


def vec(row):
    require(isinstance(row, (list, tuple)), 'Expected a vector.')
    return [q(i) for i in row]


def dot(x, y):
    require(len(x) == len(y), 'Inconsistent vector lengths.')
    return sum((i*j for i, j in zip(x, y)), F(0))


def diff(a, b):
    require(len(a) == len(b), 'Inconsistent vector lengths.')
    return [i-j for i, j in zip(a, b)]


def kernel(matrix, n):
    # Reduced row echelon form over rationals.
    a = [vec(r) for r in matrix]
    pivots = []
    for j in range(n):
        h = len(pivots)
        i = next((i for i in range(h, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[h], a[i] = a[i], a[h]
        a[h] = [v/a[h][j] for v in a[h]]
        for i, row in enumerate(a):
            if i != h and row[j]:
                a[i] = diff(row, [row[j]*v for v in a[h]])
        pivots.append(j)
    for j in range(n):
        if j in pivots:
            continue
        h = [F(0)]*n
        h[j] = F(1)
        for i, p in enumerate(pivots):
            h[p] = -a[i][j]
        yield h


def marked(d):
    require(set(d) <= {'type','before','after','constraints','totals','probe'}, 'Unknown field.')
    a, b = [[vec(r) for r in d[key]] for key in ('before', 'after')]
    require(a and a[0] and len(a)==len(b), 'Provide paired footprints.')
    n = len(a[0])
    require(all(len(r)==n and min(r)>=0 and sum(r)>0 and
                all(v.denominator==1 for v in r) for r in a+b),
            'Each footprint needs nonnegative integer counts and a surviving portion.')
    mat = [vec(r) for r in d.get('constraints', [])]
    totals = vec(d.get('totals', []))
    require(not mat or 'probe' in d, 'Provide an independent feasible probe for constraints.')
    w = vec(d.get('probe',[1]*n))
    require(len(w)==n and min(w)>0 and [dot(r,w) for r in mat]==totals,
            'Probe must be positive and satisfy every supplied equality.')
    basis = list(kernel(mat, n))

    def identify(old, new, ratio):
        def value(x):
            return dot(new,x)/dot(old,x) if ratio else dot(diff(new,old),x)
        v = value(w)
        z = diff(new, [v*e for e in old]) if ratio else diff(new,old)
        for h in basis:
            if not dot(h,z):
                continue
            step = min(t/abs(s) for t,s in zip(w,h) if s)/2
            pair = [[t+sign*step*s for t,s in zip(w,h)] for sign in [-1,1]]
            values = list(map(value,pair))
            require(all(min(x)>0 and [dot(r,x) for r in mat]==totals for x in pair)
                    and values[0]!=values[1], 'Invalid ambiguity certificate.')
            return dict(unique=False, possible_weights=pair, example_values=values)
        return dict(unique=True, value=v)
    return [dict(change=identify(i,j,False), ratio=identify(i,j,True)) for i,j in zip(a,b)]


def cuts(delta):
    return [F(0),*accumulate(delta)]


def chain(d):
    require(set(d) <= {'type','old_lengths','new_lengths','boundary_shift'}, 'Unknown field.')
    a, shift = vec(d['old_lengths']), q(d['boundary_shift'])
    require(a and min(a)>0 and sum(a)+shift>0, 'Degenerate or reversed path.')
    r = 1 + shift/sum(a)
    ans = dict(harmonic_ratio=r, predicted_lengths=[r*v for v in a])
    if 'new_lengths' not in d:
        return ans
    b = vec(d['new_lengths'])
    require(len(a)==len(b) and min(b)>0 and sum(b)-sum(a)==shift,
            'Endpoint change or length record is incompatible.')
    delta = diff(b,a)
    strain = [e/x for x,e in zip(a,delta)]
    jumps = diff(strain[:-1], strain[1:])
    ans.update(signed_cuts=cuts(delta), strain=strain, interior_residuals=jumps,
               interior_nonzero=sum(bool(t) for t in jumps),
               matches_harmonic=not any(jumps), response_form=dot(delta,strain))
    return ans


def analyze(d):
    require(isinstance(d, dict) and d.get('type') in ('marked','chain'), 'Use marked or chain.')
    return (chain if d['type']=='chain' else marked)(d)


def example(key):
    if key in ('swap','resolved'):
        d = dict(type='marked', before=[[1,1,0,0],[0,0,1,1]],
                 after=[[1,0,1,0],[0,1,0,1]], probe=[1]*4)
        d.update(constraints=d['before'].copy(), totals=[2,2])
        if key=='resolved':
            d['constraints'].append([0,-1,1,0])
            d['totals'].append('1/2')
            d['probe']=[1,1,'3/2','1/2']
        return d
    if key=='types':
        return dict(type='marked', before=[[1,2],[3,6]], after=[[2,4],[2,4]])
    if key=='path':
        return dict(type='chain',old_lengths=[1,2,3],boundary_shift=-1)
    if key=='blocks':
        return dict(type='chain',old_lengths=['3/4']*3+['9/8']*6,
                    new_lengths=[1]*9,boundary_shift=0)
    raise ValueError('Unknown example')


def orders():
    # E means expansion, C contraction. The ER67 demand is used only here and in slots.
    for pick in combinations(range(9),3):
        layout = ''.join('E' if i in pick else 'C' for i in range(9))
        row = chain(dict(old_lengths=[F(3,4) if i=='E' else F(9,8) for i in layout],
                         new_lengths=[1]*9,boundary_shift=0))
        yield dict(order=layout, peak=max(map(abs,row['signed_cuts'])), **row)


def slots(m):
    require(type(m)==int and m>0,'m must be a positive integer.')
    quota = [F(3*m,4)]*3+[F(9*m,8)]*6
    counts = [int(v) for v in quota]
    unplaced = 9*m-sum(counts)
    for i in sorted(range(9),key=lambda j:quota[j]-counts[j],reverse=True)[:unplaced]:
        counts[i] += 1
    cost = F(8,3*m)*sum(max(F(0),v-k) for v,k in zip(quota,counts))
    require(sum(counts)==9*m and min(counts)>=1, 'Invalid whole-cell allocation.')
    return dict(cells_per_destination=m, old_counts_one_optimum=counts,
                minimum_positive_residual=cost, matches_without_residual=cost==0)


def slot_dp(m):
    # Independent exact dynamic program. Cost in units of 1/(3m).
    best = {0:0}
    for i,amount in enumerate([2]*3+[3]*6):
        nxt = {}
        for used,score in best.items():
            for k in range(1,9*m-used-(8-i)+1):
                cost = score + max(0,3*m*amount-8*k)
                j=used+k
                if j not in nxt or cost<nxt[j]:
                    nxt[j]=cost
        best=nxt
    return F(best[9*m],3*m)


def controls():
    if not __debug__:
        raise RuntimeError('Run without -O so all assertions are enabled.')
    for name in ('swap','resolved','types','path','blocks'):
        t=analyze(example(name))
        if name=='types':
            assert all(not p['change']['unique'] for p in t)
            assert [p['ratio']['value'] for p in t]==[2,F(2,3)]
        elif name=='swap':
            assert all(not r['unique'] for p in t for r in p.values())
        elif name=='resolved':
            assert [p['change']['value'] for p in t]==[F(1,2),F(-1,2)]
            assert [p['ratio']['value'] for p in t]==[F(5,4),F(3,4)]
        elif name=='path':
            assert t['harmonic_ratio']==F(5,6)
        else:
            assert not t['matches_harmonic'] and t['interior_nonzero']==1
    print('Five marked or path examples passed.')
    # Compare with a two-weight determinant, then with known equal weights.
    rows=[list(r) for r in product(range(5),repeat=2) if sum(r)>0]
    for a,b in product(rows,repeat=2):
        x=dict(type='marked',before=[a],after=[b])
        test=marked(x)[0]
        assert test['ratio']['unique']==(a[0]*b[1]==a[1]*b[0])
        assert test['change']['unique']==(a==b)
        eq=marked(dict(**x,probe=[1,1],constraints=[[1,-1]],totals=[0]))[0]
        assert eq['ratio']['value']==F(sum(b),sum(a))
        assert eq['change']['unique']==(sum(a)==sum(b))
        fix=marked(dict(**x,probe=[1,1],constraints=[[1,-1],a],totals=[0,sum(a)]))[0]
        assert fix['change']['value']==sum(b)-sum(a)
    print(3*len(rows)**2,'footprint comparisons passed.')
    # Direct signed boundary accounting, including changed weights where retained.
    num=0
    for state in product(range(4),repeat=5):
        a={i for i,t in enumerate(state) if t&1}
        b={i for i,t in enumerate(state) if t&2}
        x=[F(1+i) for i in range(5)]
        y=[F(1+i,2) if i%2 else F(7-i) for i in range(5)]
        assert sum(y[i] for i in b)-sum(x[i] for i in a)==(
            sum(y[i] for i in b-a)-sum(x[i] for i in a-b)+sum(y[i]-x[i] for i in a&b))
        num+=1
    print(num,'boundary membership comparisons passed.')
    num=0
    for k in range(2,6):
        for a in product(range(1,4),repeat=k):
            for p in (-1,0,1):
                v=chain(dict(old_lengths=a,boundary_shift=p))
                u=cuts(diff(v['predicted_lengths'],a))
                assert u[-1]==p and min(v['predicted_lengths'])>0
                assert all((u[i]-u[i-1])/a[i-1]+(u[i]-u[i+1])/a[i]==0 for i in range(1,k))
                num+=1
    print(num,'anchored path predictions satisfy node equilibrium.')
    # Check the two orientations of a calibrated, positive definite pullback.
    num=0
    det=lambda m:m[0][0]*m[1][1]-m[0][1]*m[1][0]
    for a,b,c,d in product(range(-2,3),repeat=4):
        if a*d==b*c: continue
        # target Gram matrix diag(2,3), old diag(3,5)
        pull=[[2*a*a+3*c*c,2*a*b+3*c*d],[2*a*b+3*c*d,2*b*b+3*d*d]]
        assert det(pull)==6*(a*d-b*c)**2
        num+=1
    print(num,'nonsingular metric pullbacks passed the determinant identity.')
    layout=list(orders())
    hist=Counter()
    for r in layout:
        t=r['order']
        assert not r['matches_harmonic'] and r['response_form']==F(1,3)
        assert sum(t[i]!=t[i-1] for i in range(1,9))==r['interior_nonzero']
        assert all(abs(v) in (0,F(4,9)) for v in r['interior_residuals'])
        assert r['signed_cuts']==[F(3*t[:j].count('E')-j,8) for j in range(10)]
        hist[r['interior_nonzero']]+=1
    assert [hist[i] for i in range(1,7)]==[2,7,20,25,20,10]
    assert [min(t['peak'] for t in layout if t['interior_nonzero']==i) for i in range(1,7)]==[
        F(k,8) for k in (6,3,2,2,2,1)]
    assert [t['order'] for t in layout if t['peak']==F(1,8)]==['CEC'*3]
    print(len(layout),'ER67 path orders verified. No unloaded path match.')
    for m in range(1,33):
        r=slots(m)
        assert r['matches_without_residual']==(m%8==0)
        assert r['minimum_positive_residual']==slot_dp(m)
    print('32 slot sizes checked by independent integer minimization.')
    for bad in [dict(example('path'),final_density=5),
                dict(example('path'),boundary_shift=-6),
                dict(example('blocks'),boundary_shift=1),
                dict(example('types'),before=[[0,0],[2,1]]),
                dict(example('swap'),probe=[0,2,1,1]),
                dict(example('swap'),totals=[4,2]),
                dict(example('types'),before=[[1,'1/2'],[2,2]])]:
        try: analyze(bad)
        except ValueError: continue
        raise AssertionError('Input should have been rejected.')
    print('7 malformed or out-of-scope inputs rejected. All controls passed.')


if __name__=='__main__':
    p=ArgumentParser(description=__doc__, formatter_class=__import__('argparse').RawDescriptionHelpFormatter)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--example',choices=['swap','resolved','types','path','blocks'])
    g.add_argument('--case',type=Path)
    g.add_argument('--orders',action='store_true')
    g.add_argument('--slots',type=int)
    args=p.parse_args()
    try:
        if args.example: ans=example(args.example)
        elif args.case: ans=analyze(json.loads(args.case.read_text(encoding='utf-8-sig')))
        elif args.orders: ans=list(orders())
        elif args.slots is not None: ans=slots(args.slots)
        else:
            controls()
            raise SystemExit(0)
        print(json.dumps(ans,indent=2,default=str))
    except (ValueError,TypeError,KeyError,ZeroDivisionError,OSError) as err:
        p.error(str(err))
