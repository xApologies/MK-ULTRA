#!/usr/bin/env python3
"""aera ER73. Exact finite controls and readable-sector test. Python 3.10+.

Run without arguments for proof controls. --example unchanged or changed
emits JSON. --case PATH tests an already identified finite sector. No masses,
areas, rates, random samples or physical coupling constants are inputs.

Each row index is a configuration. 'descriptor' gives a nonempty string for
its full declared HelDesc equivalence class. 'half_turn' gives the actual
Helicon re-embedding as an involution permutation. 'both' gives the endpoint
of the proposed simultaneous reversal. It must be total on this table but
need not be an involution for the static equality test. 'modes', if supplied,
maps names to amplitude lists, as integers or exact rational strings.
Modes must be descriptor-constant and half-turn even. Equality is literal
in a common frame. No claim about physical realizability follows from a pass.
"""
from itertools import permutations, product
from fractions import Fraction
from pathlib import Path
import argparse
import json


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def compose(g, h):
    return tuple(g[x] for x in h)


def pull(g, f):
    return tuple(f[i] for i in g)


def inv(g):
    return tuple(g.index(i) for i in range(len(g)))


def components(labels, *maps):
    # Connected components of equality links and supplied move edges.
    parent = list(range(len(labels)))
    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    def join(i, j):
        i, j = root(i), root(j)
        parent[max(i, j)] = min(i, j)
    first = {}
    for i, label in enumerate(labels):
        join(i, first.setdefault(label, i))
        for g in maps:
            join(i, g[i])
    return tuple(root(i) for i in range(len(labels)))


def respects(g, labels):
    witness = {}
    return all(witness.setdefault(x, labels[g[i]]) == labels[g[i]]
               for i, x in enumerate(labels))


def analyze(case):
    need(type(case) is dict and {'descriptor', 'half_turn', 'both'} <= set(case)
         <= {'descriptor', 'half_turn', 'both', 'modes'}, 'invalid case fields')
    cl, turn, both = (case[k] for k in ('descriptor', 'half_turn', 'both'))
    need(type(cl) is list and cl and all(type(x) is str and x.strip() for x in cl),
         'require a nonempty list of descriptor class names')
    n = len(cl)
    for g in (turn, both):
        need(type(g) is list and len(g) == n and
             all(type(i) is int and 0 <= i < n for i in g), 'bad configuration map')
    ident = tuple(range(n))
    need(compose(turn, turn) == ident, 'actual half-turn must square to identity')
    pre = components(cl, turn)
    post = components(cl, turn, both)
    k, m = len(set(pre)), len(set(post))
    changes = [i for i in ident if pre[i] != pre[both[i]]]
    out = dict(configurations=n, half_turn_descends=respects(turn, cl),
               both_squared_is_identity=compose(both, both) == ident,
               both_preserves_sector=respects(both, pre),
               dimension=k, fixed_dimension=m, difference_rank=k-m,
               forced_invisible_on_entire_sector=not changes,
               distinguishable_start_indices=changes)
    if changes:
        i = changes[0]
        out['separating_amplitude'] = [int(c == pre[i]) for c in pre]
    modes = case.get('modes', {})
    need(type(modes) is dict, 'modes must be an object')
    for name, row in modes.items():
        need(type(name) is str and name.strip() and type(row) is list and len(row) == n
             and all(type(x) in (int, str) for x in row), 'bad mode')
        v = tuple(Fraction(x) for x in row)
        need(all(v[i] == v[pre[i]] for i in ident), 'mode outside readable even sector')
        out.setdefault('supplied_modes', {})[name] = {
            'changed_indices': [i for i in ident if v[i] != v[both[i]]]}
    return out


# q = 2a+b. Cyclic order 0,1,3,2. A tag is a test label, not a new address.
def diag(q):
    return (q >> 1) ^ (q & 1)


def tag_flip(t):
    return (1, 0, 2)[t]


def example(changed):
    sites = list(product(range(4), range(3)))
    def mapping(mask, switch=False):
        return [3*(q ^ mask) + (tag_flip(t) if switch else t) for q, t in sites]
    case = dict(descriptor=[str(diag(q))+'-'+str(t) for q, t in sites],
                half_turn=mapping(3), both=mapping(3, changed),
                modes={'contrast': [(1, 0, -1)[t] for q, t in sites]})
    return case, mapping(2), mapping(1, changed)


def audit_cradle():
    ids = tuple(range(4))
    perm = list(permutations(ids))
    adj = lambda q, r: (q ^ r) in (1, 2)
    square = [p for p in perm if all(adj(q, r) == adj(p[q], p[r])
                                     for q, r in product(ids, repeat=2))]
    b = tuple(q ^ 3 for q in ids)
    need(len(square) == 8, 'automorphism count')
    opp = []
    for p in square:
        need(compose(p, b) == compose(b, p), 'opposite must be central')
        if all(p[q] != q and diag(p[q]) == diag(q) for q in ids):
            opp.append(p)
        for q in ids:
            need(diag(p[q]) == diag(p[b[q]]), 'class image')
    need(opp == [b], 'unique opposite')
    for q, r in product(ids, repeat=2):
        count = sum(adj(q, t) and adj(t, r) for t in ids)
        need(count == 2*((q == r)+(b[q] == r)), 'square walk count')
    # All deterministic opposing-target rows, vertices of the row simplices.
    rows = list(product(*[[q ^ 1, q ^ 2] for q in ids]))
    for p in rows:
        for i in ids:
            need(diag(p[i]) != diag(i) and diag(p[p[i]]) == diag(i), 'row test')
    print('8 square symmetries, unique double reversal, 16 walk entries, 16 row choices passed.')


def partitions(prefix=(0,)):
    if len(prefix) == 4:
        yield prefix
    else:
        for nxt in range(max(prefix)+2):
            yield from partitions(prefix + (nxt,))


def rank(rows):
    # Independent rational row reduction.
    basis = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i in range(len(v)):
            x = v[i]
            if not x:
                continue
            if i not in basis:
                basis[i] = [a/x for a in v]
                break
            v = [a-x*b for a, b in zip(v, basis[i])]
    return len(basis)


def audit_sectors():
    ids = tuple(range(4))
    perm = list(permutations(ids))
    turns = [g for g in perm if compose(g, g) == ids]
    delta = lambda i, j: tuple(int(a == i)-int(a == j) for a in ids)
    n = 0
    for cl in partitions():
        for turn in turns:
            eq = [delta(i, cl.index(cl[i])) for i in ids] + [delta(i, turn[i]) for i in ids]
            k = 4-rank(eq)
            for both in perm:
                m = 4-rank(eq+[delta(i, both[i]) for i in ids])
                out = analyze(dict(descriptor=list(map(str, cl)),
                                   half_turn=list(turn), both=list(both)))
                need((k, m, k-m) == (out['dimension'], out['fixed_dimension'],
                                      out['difference_rank']), 'dimension mismatch')
                if m != k:
                    v = out['separating_amplitude']
                    need(all(v[i] == v[cl.index(cl[i])] == v[turn[i]] for i in ids)
                         and pull(both, v) != tuple(v), 'invalid witness')
                if out['half_turn_descends']:
                    need([i for i in ids if cl[both[i]] not in (cl[i], cl[turn[i]])]
                         == out['distinguishable_start_indices'], 'orbit rule')
                n += 1
    need(n == 3600, 'incomplete four-point sweep')
    print('3,600 cases passed exact rank and witness checks (15 partitions x 10 turns x 24 maps).')


def audit_lifts():
    ids = tuple(range(12))
    z = tuple((-1)**diag(i//3) for i in ids)
    def act(s, v):
        return tuple(s*x*y for x, y in zip(z, v))
    def neighbor_sum(f):
        return tuple(sum(f[j] for j in ids if z[i] != z[j]) for i in ids)
    basis = [tuple(int(i == j) for j in ids) for i in ids]
    local = spectral = 0
    for changed in (False, True):
        case, outer, inner = example(changed)
        b = tuple(case['both'])
        need(compose(outer, inner) == compose(inner, outer) == b, 'lift product')
        result = analyze(case)
        need((result['dimension'], result['fixed_dimension']) == (6, 4 if changed else 6),
             'control rank')
        for g, sign in ((ids, 1), (outer, -1), (inner, -1), (b, 1)):
            need(compose(g, g) == ids and pull(g, z) == tuple(sign*x for x in z),
                 'orientation')
            need(compose(g, case['half_turn']) == compose(case['half_turn'], g),
                 'half-turn commutation')
            for v in basis:
                need(neighbor_sum(pull(g, v)) == pull(g, neighbor_sum(v)), 'spectrum')
                spectral += 1
                for s in (-1, 1):
                    need(pull(g, act(s, v)) == act(s*sign, pull(g, v)), 'intertwining')
                    local += 1
        f = tuple(case['modes']['contrast'])
        need(neighbor_sum(f) == (0,)*12 and pull(case['half_turn'], f) == f, 'mode')
        moved = pull(b, f)
        need((f != moved) == changed, 'wrong observation')
        if changed:
            need(any(f[i]*moved[j] != f[j]*moved[i] for i, j in product(ids, repeat=2)),
                 'scalar ambiguity')
    print(f'Two compatible controls passed {local} action and {spectral} spectral basis checks.')


def audit_routes():
    p = list(permutations(range(3)))
    count = 0
    for a, b, c, d in product(p, repeat=4):
        x = compose(b, a)
        u = compose(d, c)
        y = inv(u)
        full = compose(u, x)
        need(compose(inv(y), x) == full, 'wrong loop order')
        for i in range(3):
            need((x[i] == y[i]) == (full[i] == i), 'route agreement')
            count += 1
    print(f'1,296 ordered edge assignments passed {count:,} marked-input comparisons.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument('--example', choices=['unchanged', 'changed'])
    choice.add_argument('--case', type=Path)
    args = parser.parse_args()
    if args.example:
        print(json.dumps(example(args.example == 'changed')[0], indent=2))
    elif args.case:
        try:
            print(json.dumps(analyze(json.loads(args.case.read_text(encoding='utf-8-sig'))), indent=2))
        except (ValueError, ZeroDivisionError, OSError) as exc:
            parser.error(str(exc))
    else:
        audit_cradle()
        audit_sectors()
        audit_lifts()
        audit_routes()
        print('PASS. Finite interface checks only. No physical identification is assumed.')


if __name__ == '__main__':
    main()
