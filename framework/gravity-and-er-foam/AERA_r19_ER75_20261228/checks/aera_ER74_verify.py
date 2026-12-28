#!/usr/bin/env python3
"""aera ER74 | exact finite tests, Python 3.10+ standard library.

Run with no args for proof controls. --basis FILE additionally verifies the
34 directed edge entries of the ER45 --basis export. --example prints an
illustrative two-bead JSON file. --case FILE reads a two-bead square case.

Each entry A or B is ONE independent oriented, unrooted four-edge ring (index
order LL,LR,RR,RL). The tested move is the pure two-position rotation, carrying
the edge records with it. We compare the result at the original indices.
Support is the whole directed ring. W is signed graph winding of one lap.
'edges' gives four permutations on the same set of labelled comparison marks
as lists of zero-based images in one common frame. 'orientation' is 'class'
(conjugacy under the full permutation group) or a supplied comparison
permutation K, including identity for fixed-frame equality. 'flow' is four
[forward,reverse] amounts, integers or rational strings, keyed by ring edge.
'circulation' explicitly selects 'period', 'net' or 'directed'. No extra
bead contacts are supplied or inferred in --case. It tests a conditional
descriptor model. It cannot certify admission, material registration,
a common physical gauge, or a native Helicon carrier. Unknown data must
never be encoded as zero.

Source pin d6d60fbdef8ff8096808f76525ab6847cf4b0a54 xApologies/MK-ULTRA
framework/gravity-and-er-foam/AERA_r19_ER52_20261227/checks/aera_ER45_verify.py
framework/aera/r19/edition/chapters/0032-C17.md (32.193, 32.380, 32.408-414)
"""
from collections import Counter
from fractions import Fraction
from itertools import product, permutations
from pathlib import Path
import argparse
import json


def need(cond, why):
    if not cond:
        raise ValueError(why)


def mul(a, b):
    return tuple(a[i] for i in b)


def inv(a):
    out = [0]*len(a)
    for i, image in enumerate(a):
        out[image] = i
    return tuple(out)


def perm(row, n):
    need(type(row) is list and len(row) == n and n >= 1 and
         all(type(i) is int for i in row) and sorted(row) == list(range(n)),
         'expected a permutation with zero-based indices')
    return tuple(row)


def amount(x):
    need(type(x) in (int, str), 'use integers or rational strings')
    y = Fraction(x)
    need(y >= 0, 'negative directed amount')
    return y


def shift(j):
    return j[2:]+j[:2]


def balance(j):
    return tuple(j[i-1]-j[i] for i in range(4))


def ring(case):
    need(type(case) is dict and set(case) == {'edges','orientation','flow','circulation'},
         'supply edges, orientation, flow, circulation')
    raw = case['edges']
    need(type(raw) is list and len(raw) == 4 and type(raw[0]) is list, 'four edge maps required')
    n = len(raw[0])
    g = tuple(perm(r, n) for r in raw)
    x, y = mul(g[1], g[0]), mul(g[3], g[2])
    before, after = mul(y, x), mul(x, y)
    # A pure change of origin supplies X as a conjugator.
    k = x if case['orientation'] == 'class' else perm(case['orientation'], n)
    orientation = mul(after, k) == mul(k, before)
    flows = case['flow']
    need(type(flows) is list and len(flows)==4 and
         all(type(r) is list and len(r)==2 for r in flows), 'four directed pairs required')
    f = tuple(tuple(amount(v) for v in r) for r in flows)
    j = tuple(a-b for a,b in f)
    b = balance(j)
    flags = dict(period=sum(j)==sum(shift(j)), net=shift(j)==j, directed=shift(f)==f)
    which = case['circulation']
    need(type(which) is str and which in flags, 'choose period, net, or directed')
    fixed = dict(support=True, LoopOrient=orientation, circulation=flags[which], winding=True)
    return dict(component_preservation=fixed, all_four=all(fixed.values()),
                loop_before=before, loop_after=after, comparison=k,
                net=list(map(str, j)), corrected_balance=list(map(str, b)),
                alternatives=flags)


def case_result(data):
    need(type(data) is dict and set(data)=={'A','B'}, 'require an A and a B record')
    return {'scope':'two independent rings only; no joint contact equivalence tested',
            'rings':{s:ring(data[s]) for s in ('A','B')}}


def example():
    # Same closed nonzero net in each ring. B retains directed traffic.
    g = [[1,0,2],[0,1,2],[0,2,1],[0,1,2]]
    f = [[3,2],[2,1],[2,1],[2,1]]
    return {s:dict(edges=g, flow=f, orientation='class', circulation=t)
            for s,t in [('A','net'),('B','directed')]}


def audit_orientation():
    ident = (0,1,2)
    group = list(permutations(ident))
    counts = Counter()
    fixed = disagreement = 0
    for g in product(group, repeat=4):
        x, y = mul(g[1],g[0]), mul(g[3],g[2])
        h, moved = mul(y,x), mul(x,y)
        need(mul(moved, x)==mul(x,h), 'conjugacy')
        fixed += h == moved
        roots = {s for s in group if mul(s,s) == h}
        proposed = set()
        for s in roots:
            k = mul(x,inv(s))
            h1 = mul(g[2],mul(k,inv(g[0])))
            proposed.add((k,h1,inv(k),inv(h1)))
        direct = set()
        for a,b in product(group, repeat=2):
            w = (a,b,inv(a),inv(b))
            if all(mul(w[(i+1)%4],g[i]) == mul(g[(i+2)%4],w[i]) for i in range(4)):
                direct.add(w)
        need(direct==proposed and len(direct)==len(roots), 'lift bijection')
        counts[len(direct)] += 1
        disagreement += bool(direct) != (h == moved)
    need(counts == {0:648, 1:432, 4:216} and fixed==648 and disagreement==432,
         'orientation totals')
    h, x = (1,2,0),(1,0,2)
    moved = mul(x,mul(h,inv(x)))
    need(moved == inv(h) and moved != h, 'two-frame control')
    need(not any(mul(k,h)==mul(moved,k) and mul(k,h)==mul(h,k) for k in group),
         'joint conjugation')
    print('Orientation: 1,296 edge assignments, 46,656 lift trials. Lift counts',dict(counts))
    print('Equal in the fixed frame:',fixed,'| equality and lift tests disagree:',disagreement)


def audit_winding():
    count = 0
    for n in range(1,13):
        for steps in product((-1,1),repeat=n):
            if sum(steps)%4:
                continue
            for start in range(4):
                walk = [start]
                for t in steps:
                    walk.append((walk[-1]+t)%4)
                image = [(i+2)%4 for i in walk]
                signed = lambda p: tuple(1 if (v-u)%4==1 else -1 for u,v in zip(p,p[1:]))
                need(walk[-1] == walk[0] and signed(image) == steps, 'winding')
                count+=1
    print(f'Winding: {count:,} based closed walks of lengths 1-12.')


def audit_flow():
    checked = 0
    for j in product(range(-2,3),repeat=4):
        b = balance(j)
        need(all(j[i]-j[(i+2)%4] == b[(i+1)%4]+b[(i+2)%4] for i in range(4)),
             'opposite net reconstruction')
        need((b == shift(b)) == (j == shift(j)), 'opposite gain test')
        need(sum(shift(j))==sum(j), 'period')
        checked+=1
    gross = 0
    for amounts in product(range(3), repeat=8):
        row = tuple(zip(amounts[::2],amounts[1::2]))
        j = tuple(a-b for a,b in row)
        t = tuple(a+b for a,b in row)
        need((shift(row)==row) == (shift(j)==j and shift(t)==t), 'traffic test')
        gross += 1
    ex = case_result(example())['rings']
    need(ex['A']['all_four'] and not ex['B']['all_four'], 'paired examples')
    print(f'Flow: {checked} signed rings, {gross:,} directed ledgers.')


def topology():
    bead = [(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
    return bead+[(a+12,b+12) for a,b in bead]+[(12,0),(14,2),(16,4),(15,1)]


def neighbors(edges):
    adj = {v:set() for e in edges for v in e}
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def cycles(adj):
    # Smallest first and smaller of its two neighbors second.
    def visit(path):
        for q in sorted(adj[path[-1]]):
            if q==path[0] and len(path)>2 and path[1]<path[-1]:
                yield path
            elif q>path[0] and q not in path:
                yield from visit(path+(q,))
    return [p for i in sorted(adj) for p in visit((i,))]


def automorphisms(adj):
    def search(m):
        if len(m)==len(adj):
            yield m
            return
        x = max((i for i in adj if i not in m),
                key=lambda i:(len(adj[i].intersection(m)),len(adj[i]),-i))
        for y in adj:
            if y in m.values() or len(adj[x])!=len(adj[y]):
                continue
            if all((u in adj[x])==(v in adj[y]) for u,v in m.items()):
                yield from search({**m, x:y})
    return list(search({}))


def canon(p):
    return min(s[i:]+s[:i] for s in (p,p[::-1]) for i in range(len(p)))


def opposite(p):
    return {x:p[(i+2)%4] for i,x in enumerate(p)}


def audit_graph(basis=None):
    edges = topology()
    if basis is not None:
        need(basis['edges']==[list(e) for e in edges], 'ER45 edge disagreement')
        print('Matched all 34 directed reference edges from ER45.')
    adj = neighbors(edges)
    all_cycles = cycles(adj)
    squares = [p for p in all_cycles if len(p)==4]
    need(len(all_cycles)==471 and squares==[(1,2,14,15)], 'joint cycles')
    sym = automorphisms(adj)
    need(len(sym)==2 and sum(m[0]<12 for m in sym)==1, 'joint symmetries')
    need(not any(all(m[i]==j for i,j in opposite(squares[0]).items()) for m in sym),
         'shared-square antipode is not an ambient symmetry')
    results = []
    for i in range(2):
        local = neighbors(edges[i*15:i*15+15])
        ports = {pair[1-i]:j for j,pair in enumerate(edges[30:],31)}
        sym = automorphisms(local)
        need(len(sym)==2 and sum({m[x] for x in ports}==set(ports) for m in sym)==1,
             'marked symmetries')
        local_cycles = cycles(local)
        need(len(local_cycles)==14 and all(len(p)!=4 for p in local_cycles), 'local cycles')
        orders = [canon(tuple(ports[x] for x in p if x in ports))
                  for p in local_cycles if set(ports)<=set(p)]
        need(len(orders)==5 and len(set(orders))==1, 'contact order')
        results.append([opposite(o) for o in orders])
        print('AB'[i], '14 internal cycles, 5 through all ports. Opposites:',results[-1][0])
    need(all(a[i]!=b[i] for a,b in product(*results) for i in a), 'matching obstruction')
    a,b = (r[0] for r in results)
    need(tuple(b[a[j]] for j in range(31,35))==(33,34,31,32), 'pairing')
    for row in product(range(-2,3), repeat=4):
        at = tuple(row[a[k]-31] for k in range(31,35))
        bt = tuple(row[b[k]-31] for k in range(31,35))
        need((at==bt)==(row[:2]==row[2:]), 'joint contact consistency')
        need((at==bt==row)==(len(set(row))==1), 'joint contact invariance')
        if at==bt and sum(row)==0:
            need(at==tuple(-x for x in row), 'closed signed contact contrast')
    print('471 joint cycles, one shared square. All 25 opposite-contact comparisons fail.')
    print('625 contact vectors checked. The contact interpretation is conditional.')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    group = ap.add_mutually_exclusive_group()
    group.add_argument('--example',action='store_true')
    group.add_argument('--case',type=Path)
    group.add_argument('--basis',type=Path)
    args = ap.parse_args()
    try:
        if args.example:
            print(json.dumps(example(),indent=2))
        elif args.case:
            print(json.dumps(case_result(json.loads(args.case.read_text(encoding='utf-8-sig'))),
                             indent=2))
        else:
            audit_graph(json.loads(args.basis.read_text(encoding='utf-8-sig')) if args.basis else None)
            audit_winding()
            audit_flow()
            audit_orientation()
            print('PASS. Conditional finite checks only. No inferred physical data.')
    except (KeyError, TypeError, ValueError, OSError, ZeroDivisionError) as e:
        ap.error(str(e))


if __name__=='__main__':
    main()
