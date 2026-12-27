#!/usr/bin/env python3
"""ER44 | Signed contact circulation and independent area-response tests.

Run with Python 3.10+ using only the standard library.
  python aera_ER44_verify.py
  python aera_ER44_verify.py --areas six_values.json
  python aera_ER44_verify.py --records loops.json

Areas file: JSON list [R1,R2,R3,R12,R13,R23] of squared internal responses
to three cyclic return planes and their three pairwise sums. If independently
obtained, R0 may follow as a seventh value. Omitted R0 is predicted only.
Records file: JSON list of rows [weight,n0,n1,n2,n3], a common signed
convention, sum of n's zero. Supply integers or rational strings e.g. "1/7".
Only exact comparisons are made. Floating point is for display angles alone.
External input provenance, transport, linearity, admissibility, common scale,
compatibility and representation are outside the numerical test.

Archived topology: xApologies/MK-ULTRA at
6acaca5811352b8b0cde277e6c9e309421794ed2, under
framework/gravity-and-er-foam/AERA_r19_ER33_20261227/checks/figure_6_8.json.
Use two copies with the same extra four diagnostic unit contacts as ER42-43.
No drawing coordinates, spatial metric, angular target or speed in the census.
The denominators and comparison matrix from ER43 are used after the census.
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import acos, degrees, sqrt
import json

pairs = list(combinations(range(4), 2))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def topology():
    base = [(i, (i+1) % 9) for i in range(9)]
    base += [(0, 9), (2, 10), (4, 11), (9, 10), (10, 11), (11, 9)]
    ports = list(zip((12, 14, 16, 15), (0, 2, 4, 1)))  # B to A
    return base + [(i+12, j+12) for i, j in base] + ports, ports


def simple_cycles(adj):
    # Minimum vertex first. Retain one of the two orientations.
    def walk(path, seen):
        for v in sorted(adj[path[-1]]):
            if v == path[0] and len(path) >= 3 and path[1] < path[-1]:
                yield path
            elif v > path[0] and v not in seen:
                yield from walk(path + [v], seen | {v})
    for v in range(len(adj)):
        yield from walk([v], {v})


def det_grounded(L, removed):
    # Bareiss elimination on a positive definite integral principal minor.
    indices = [i for i in range(len(L)) if i not in removed]
    A = [[L[i][j] for j in indices] for i in indices]
    if not A:
        return 1
    prev = 1
    for k in range(len(A)-1):
        pivot = A[k][k]
        require(pivot > 0, 'nonpositive pivot')
        for i in range(k+1, len(A)):
            for j in range(k+1, len(A)):
                y = A[i][j]*pivot - A[i][k]*A[k][j]
                A[i][j], rem = divmod(y, prev)
                require(rem == 0, 'integer determinant failed')
        prev = pivot
    return A[-1][-1]


def census():
    edges, ports = topology()
    adj = [set() for _ in range(24)]
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    require(sum(map(len,adj)) == 68, 'edge inventory')
    L = [[len(adj[i]) if i == j else -int(j in adj[i])
          for j in range(24)] for i in range(24)]
    trees = det_grounded(L, {0})
    count, weighted = Counter(), Counter()
    for loop in simple_cycles(adj):
        path = set(zip(loop, loop[1:]+loop[:1]))
        n = tuple(int((i,j) in path)-int((j,i) in path) for i,j in ports)
        require(sum(n)==0, 'loop violates cut conservation')
        if next((x for x in n if x), 0) < 0:
            n = tuple(-x for x in n)
        count[n] += 1
        weighted[n] += det_grounded(L, set(loop))
    return trees, count, weighted


def gram(counts):
    return [[sum(w*n[i]*n[j] for n,w in counts.items())
             for j in range(4)] for i in range(4)]


def from_area(R):
    require(len(R) in (6,7), 'need six areas, with optional seventh R0')
    require(all(x>=0 for x in R), 'squared response cannot be negative')
    M = [[F(0)]*4 for i in range(4)]
    for i in (1,2,3):
        M[i][i] = R[i-1]
    for t,(i,j) in zip(R[3:6],combinations((1,2,3),2)):
        M[i][j] = M[j][i] = F(t-M[i][i]-M[j][j])/2
    for i in range(1,4):
        M[i][0] = M[0][i] = -sum(M[i])
    M[0][0] = -sum(M[0])
    if len(R)==7:
        require(R[6] == M[0][0], 'independent R0 violates the predicted closure')
    return M


def probes(M):
    return ([M[i][i] for i in (1,2,3)] +
            [M[i][i]+M[j][j]+2*M[i][j] for i,j in combinations((1,2,3),2)]
            + [M[0][0]])


def full_rank(M):
    # Positive definite 1,2,3 block and exactly one null direction.
    if any(sum(row) for row in M) or any(M[i][j]!=M[j][i] for i,j in pairs):
        return False
    a,b,c = M[1][1:]
    _,d,e = M[2][1:]
    f = M[3][3]
    return a>0 and a*d>b*b and a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b>0


def same_shape(A,B):
    # For balanced rank-three data, equality of all six cosines is
    # equivalent to positive proportionality. No approximate fit here.
    return (full_rank(A) and full_rank(B) and
            all(x*B[0][0]==y*A[0][0] for r,s in zip(A,B) for x,y in zip(r,s)))


def angle(M,i,j):
    square = F(M[i][j])**2 / (M[i][i]*M[j][j])
    cosine = (-1 if M[i][j]<0 else 1)*sqrt(float(square))
    return degrees(acos(max(-1.0,min(1.0,cosine))))


def number(v):
    require(type(v) in (int,str), 'use integers or rational strings')
    return F(v)


def load(source, mode):
    with open(source, encoding='utf-8') as stream:
        data = json.load(stream)
    require(isinstance(data,list) and len(data)>0, 'expected a nonempty JSON array')
    if mode == 'areas':
        return from_area(list(map(number,data)))
    terms = Counter()
    for row in data:
        require(isinstance(row,list) and len(row)==5, 'record length must be five')
        w,*x = map(number,row)
        require(w>=0 and sum(x)==0, 'require nonnegative weights and balanced records')
        terms[tuple(x)] += w
    return gram(terms)


def checks():
    trees, raw, weights = census()
    M = gram(weights)
    plain = gram(raw)
    two = gram({n:w for n,w in weights.items() if n.count(0)==2})
    for key in sorted(raw):
        print(''.join({0:'.',1:'+',-1:'-'}[e] for e in key), raw[key], weights[key])
    print('Spanning trees:',trees,'  Simple cycles:',sum(raw.values()),
          '  Spanning unicycles:',sum(weights.values()))
    print('Signed circulation Gram:', M)
    require(full_rank(M) and full_rank(plain) and full_rank(two), 'return rank')
    print('Pair  completions  once per cycle  two contacts only (degrees)')
    for i,j in pairs:
        print(f'{i}{j}    '+ '  '.join(f'{angle(H,i,j):12.6f}' for H in (M,plain,two)))
    # Only here access the answer to be tested.
    reference = [[35775,-13140,-10590,-12045],[-13140,43143,-13140,-16863],
                 [-10590,-13140,35775,-12045],[-12045,-16863,-12045,40953]]
    require(trees==4923120 and sum(raw.values())==471 and sum(weights.values())==8777700,
            'inventory mismatch')
    require(all(102565*M[i][j] == trees*reference[i][j]
                for i in range(4) for j in range(4)), 'graph identity')
    require(not same_shape(plain,M) and not same_shape(two,M), 'weight sensitivity')
    require(gram({tuple(-t for t in n):w for n,w in weights.items()})==M,
            'whole reversal')
    # A response derived from the target is a round trip, never evidence.
    target=probes(reference)
    print('Predicted R1 R2 R3 R12 R13 R23 R0 ratios:',*target)
    require(from_area(target)==reference, 'polarization')
    # Algebra controls built separately, on the four oriented sign triples.
    for d in ((1,1,1),(1,2,3)):
        rays=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
        S=[[sum(a*b*w for a,b,w in zip(x,y,d)) for y in rays] for x in rays]
        require(full_rank(S) and from_area(probes(S))==S, 'control')
        if d[0]==d[1]:
            regular=S
        else:
            require(not same_shape(S,regular) and
                    all(S[i][i]==2*regular[i][i] for i in range(4)),
                    'common-length ambiguity')
    require(not full_rank(from_area([1,1,1,4,4,4])), 'scalar rank')
    require(not full_rank(from_area([0]*6)), 'flat sector')
    require(not full_rank(from_area([1,1,1,9,1,1])), 'inconsistent pairing')
    print('PASS. Exact graph identity and control cases. No native directions assumed.')
    return M


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    group=p.add_mutually_exclusive_group()
    group.add_argument('--areas',metavar='FILE')
    group.add_argument('--records',metavar='FILE')
    opt=p.parse_args()
    target=checks()
    if opt.areas or opt.records:
        try:
            sample=load(opt.areas or opt.records,'areas' if opt.areas else 'records')
            require(full_rank(sample),'input does not define a positive rank-three shape')
            print('Input Gram:',sample)
            for i,j in pairs:
                print(f'{i}{j}  {angle(sample,i,j):.6f} degrees')
            match=same_shape(sample,target)
            print('Exact positive proportionality:',match)
            print('Input origin and physical interpretation remain separate checks.')
            if not match:
                raise SystemExit(1)
        except (OSError,ValueError,TypeError,ZeroDivisionError) as e:
            p.error(str(e))
