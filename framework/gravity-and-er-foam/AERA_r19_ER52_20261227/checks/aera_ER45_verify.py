#!/usr/bin/env python3
"""ER45. Run with Python 3.10+ (standard library only).

python aera_ER45_verify.py
python aera_ER45_verify.py --basis
python aera_ER45_verify.py --responses file.json
python aera_ER45_verify.py --lift file.json

--basis emits the 34 ordered edges and 11 oriented basis cycles. Edge numbers
are one based. A negative index means reverse traversal. Vertex numbers start
at zero. Use the 'pair_order' array to order the 55 rows of --responses.
--responses expects a JSON array of 55 coefficient vectors for the specified
alternating law, in one common coefficient frame with nonzero dimension.
--lift expects {"edge_marks":[34 rows of 3 coordinates],
"curvature":[3 coefficient vectors for (23,31,12)]}. This assumes additive
first-order marks and one common tangent frame. Inputs are integers or
rational strings, e.g. "3/7". No tolerances, implicit inner product or fit.
Optional input exit status 0 = raw route-independent rank three, 1 = other
valid algebraic result, 2 = malformed input. No physical data are bundled.

Topology: xApologies/MK-ULTRA at 6acaca5811352b8b0cde277e6c9e309421794ed2,
framework/gravity-and-er-foam/AERA_r19_ER33_20261227/checks/figure_6_8.json.
Use two copies plus the four diagnostic ER42-44 contacts. The tests use
unit traversal records on a freely traversable control graph. They make no
claims of native reachability, physical connection or actual amplitudes.
"""
import argparse
import json
from collections import deque
from fractions import Fraction as F
from itertools import combinations


def check(ok, why):
    if not ok:
        raise ValueError(why)


def topology():
    base = [(i, (i+1) % 9) for i in range(9)]
    base += [(0, 9), (2, 10), (4, 11), (9, 10), (10, 11), (11, 9)]
    ports = list(zip((12, 14, 16, 15), (0, 2, 4, 1)))  # B to A
    return base + [(i+12, j+12) for i, j in base] + ports


E = topology()
root = 12
names = ['A1','A2','A3','A4','B1','B2','B3','B4','r1','r2','r3']
pairs = list(combinations(range(11),2))
Z = (0,0,0)  # local zero tuple
unit = [(1,0,0),(0,1,0),(0,0,1)]
adj = [set() for _ in range(24)]
label = {}
for j,(a,b) in enumerate(E,1):
    adj[a].add(b)
    adj[b].add(a)
    label[a,b], label[b,a] = j, -j


def neg(row):
    return tuple(-x for x in row)


def diff(a,b):
    return tuple(x-y for x,y in zip(a,b))


def wedge(a,b):
    x,y,z = a
    u,v,w = b
    return (y*w-z*v, z*u-x*w, x*v-y*u)


def rank(rows):
    A = [list(map(F,row)) for row in rows]
    if not A:
        return 0
    k = 0
    for j in range(len(A[0])):
        piv = next((i for i in range(k,len(A)) if A[i][j]),None)
        if piv is None:
            continue
        A[k],A[piv] = A[piv],A[k]
        for i in range(k+1,len(A)):
            if A[i][j]:
                q = A[i][j]/A[k][j]
                A[i] = [u-q*v for u,v in zip(A[i],A[k])]
        k += 1
    return k


def reverse(path):
    return [-e for e in reversed(path)]


def tree_basis():
    # In each bead take eight outer path edges plus the three radial edges.
    tree = {s+k for s in (0,15) for k in (1,2,3,4,5,6,7,8,10,11,12)}
    tree.add(31)
    paths = {root:[]}
    todo = deque([root])
    while todo:
        v = todo.popleft()
        for u in sorted(adj[v]):
            e = label[v,u]
            if abs(e) in tree and u not in paths:
                paths[u] = paths[v]+[e]
                todo.append(u)
    check(len(paths)==24 and len(tree)==23, "tree")
    cycles = [paths[i]+[j]+reverse(paths[k])
              for j,(i,k) in enumerate(E,1) if j not in tree]
    return paths,cycles


paths,basis = tree_basis()


def simple_cycles():
    def grow(seq,seen):
        for v in sorted(adj[seq[-1]]):
            if v==seq[0] and len(seq)>2 and seq[1]<seq[-1]:
                yield seq
            elif v>seq[0] and v not in seen:
                yield from grow(seq+[v],seen|{v})
    for v in range(24):
        for seq in grow([v],{v}):
            loop = [label[u,k] for u,k in zip(seq,seq[1:]+[v])]
            yield paths[v]+loop+reverse(paths[v])


def contact_events(word):
    v = root
    record = []
    counts = [0]*4
    for e in word:
        i,j=E[abs(e)-1]
        if e<0:
            i,j=j,i
        check(i==v, 'disconnected walk')
        v=j
        if abs(e)>=31:
            r=abs(e)-31
            counts[r]+=1 if e>0 else -1
            # Ignore contact 0 only after explicitly checking four-port balance.
            if r:
                record.append(unit[r-1] if e>0 else neg(unit[r-1]))
    check(v==root and sum(counts)==0, 'open walk')
    return tuple(record)


def total(seq):
    return tuple(sum(v[i] for v in seq) for i in range(3))


def twice_area(seq):
    # Running sum of a_i wedge a_j for i<j.
    x=y=z=p=q=r=0
    for a,b,c in seq:
        p+=y*c-z*b
        q+=z*a-x*c
        r+=x*b-y*a
        x+=a
        y+=b
        z+=c
    return (p,q,r)


def compare(seq,t):
    return diff(twice_area(seq+t),twice_area(t+seq))


def validate_matrix(obj,rows,width=None):
    check(isinstance(obj,list) and len(obj)==rows, 'wrong row count')
    ans=[]
    for r in obj:
        check(isinstance(r,list) and r, 'expected nonempty rows')
        if width is None:
            width=len(r)
        check(len(r)==width, 'wrong row dimension')
        check(all(type(x) in (int,str) for x in r), 'use integers or rational strings')
        ans.append(tuple(F(x) for x in r))
    return ans


def analyze(rows,show=False):
    mixed = [v for v,(i,j) in zip(rows,pairs) if i<8]
    planes = [rows[-1],neg(rows[-2]),rows[-3]]  # (23,31,12)
    n=rank(mixed)
    dim=rank(rows)-n
    if show:
        failed = [names[i]+' / '+names[j] for (i,j),v in zip(pairs,rows)
                  if i<8 and any(v)]
        print('Nonzero internal pairs:',len(failed),failed)
        print('Internal image rank:',n,'  Rank after quotient:',dim)
        print('Raw response independent of internal choices:',n==0)
        if n==0:
            print('Cyclic plane responses:',[[str(x) for x in row] for row in planes])
        print('Raw route-independent three-plane test:', 'PASS' if n==0 and dim==3 else 'FAIL')
    return n,dim


def apply_curvature(v,C):
    return tuple(sum(a*b for a,b in zip(v,col)) for col in zip(*C))


def lift_test(marks,C,show=False):
    def period(route):
        return total([marks[abs(i)-1] if i>0 else neg(marks[-i-1]) for i in route])
    periods=[period(route) for route in basis]
    rows=[apply_curvature(wedge(periods[i],periods[j]),C) for i,j in pairs]
    result=analyze(rows,show)
    internal=sum(bool(any(v)) for v in periods[:8])
    t_rank=rank(periods[8:])
    c_rank=rank(C)
    check((result==(0,3))==(internal==0 and t_rank==c_rank==3),'lift theorem')
    if show:
        print('Nonzero internal periods:',internal,' Return rank:',t_rank,' Curvature rank:',c_rank)
    return result


def controls():
    # Recompute the 471 simple cycles. Common rooting is only a graph device.
    seqs=[contact_events(c) for c in simple_cycles()]
    check(len(seqs)==471,'cycle count')
    totals=[total(s) for s in seqs]
    nonzero=0
    for s,x in zip(seqs,totals):
        for t,y in zip(seqs,totals):
            h = wedge(x,y)
            check(compare(s,t)==tuple(2*a for a in h),'swap identity')
            nonzero += int(any(h))
    print('Simple cycles:',len(seqs),' Ordered pairs:',len(seqs)**2,' Nonzero formal planes:',nonzero)
    check(rank([[c.count(i)-c.count(-i) for i in range(1,35)] for c in basis])==11,'basis')
    B=[total(contact_events(c)) for c in basis]
    check(B==[Z]*8+unit, 'transfer basis')
    rows=[wedge(B[i],B[j]) for i,j in pairs]
    check(len(rows)==55 and analyze(rows)==(0,3),'formal construction')
    check([rows[-1],neg(rows[-2]),rows[-3]]==unit,'cyclic orientation')
    print('Formal alternating record: 52 zero pairs and 3 independent planes.')
    # All 52 omitted-pair traps are distinguishable from full descent.
    for i in range(52):
        leak=rows[:]
        leak[i]=unit[0]
        check(analyze(leak)==(1,2),'single internal leak')
    larger=[v+(int(i==0),) for i,v in enumerate(rows)]
    check(analyze(larger)==(1,3),'separate nuisance component')
    check(analyze([v[:1] for v in rows])==(0,1),'single scalar')
    # A zero-total application after one order can erase the comparison.
    a,b=unit[:2]
    extra=(a,b,neg(a),neg(b))
    check(total(extra)==Z and compare((a,),(b,))==(0,0,2),'order')
    check(twice_area((a,b))==twice_area((b,a)+extra),'context sensitivity')
    # Signed fractions in the same event units.
    u=((F(1,3),0,0),)
    v=((0,F(-2,5),0),)
    check(compare(u,v)==(0,0,F(-4,15)),'fractional transfer')
    # Basis assignments are mathematical controls, never source outputs.
    marks=[Z]*31+unit
    check(lift_test(marks,unit)==(0,3),'full rank')
    check(lift_test([Z]*34,unit)==(0,0),'fixed base')
    check(lift_test(marks,[unit[0],unit[1],Z])==(0,2),'deficient curvature')
    for k in (9,13,14,15,24,28,29,30):
        changed=marks[:]
        changed[k-1]=unit[0]
        check(lift_test(changed,unit)==(2,1),'internal motion')
    # Exact endpoint marks telescope in every closed route.
    pot=[(i,i*i,1-i) for i in range(24)]
    shifted=[tuple(x+y-z for x,y,z in zip(m,pot[b],pot[a])) for m,(a,b) in zip(marks,E)]
    check(lift_test(shifted,unit)==(0,3),'endpoint differences')
    print('PASS. All 52 single-leak controls, 8 internal period controls, rank and order tests.')
    print('Formal and synthetic controls only. No physical Helicon response supplied.')


def main():
    p=argparse.ArgumentParser(description='ER45 signed-return checks. Input format in file header.')
    modes=p.add_mutually_exclusive_group()
    modes.add_argument('--basis',action='store_true')
    modes.add_argument('--responses',metavar='JSON')
    modes.add_argument('--lift',metavar='JSON')
    a=p.parse_args()
    if a.basis:
        print(json.dumps(dict(edges=E,root=root,cycles=dict(zip(names,basis)),
                              pair_order=[(names[i],names[j]) for i,j in pairs]),indent=2))
        return
    controls()
    if a.responses or a.lift:
        try:
            with open(a.responses or a.lift,encoding='utf-8') as stream:
                data=json.load(stream)
            if a.responses:
                result=analyze(validate_matrix(data,55),True)
            else:
                check(isinstance(data,dict),'need edge_marks and curvature')
                result=lift_test(validate_matrix(data['edge_marks'],34,3),
                                 validate_matrix(data['curvature'],3),True)
            print('Input tests assume common frames, valid transport and the stated linear laws.')
            if result!=(0,3):
                raise SystemExit(1)
        except (ValueError,OSError,ZeroDivisionError,KeyError,TypeError) as exc:
            p.error(str(exc))


if __name__=='__main__':
    main()
