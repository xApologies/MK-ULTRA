"""aera ER27. Exact recovery of undirected weights from signed site responses.

Run python aera_ER27_verify.py for the proofs' arithmetic checks.
Or run python aera_ER27_verify.py data.json with an object such as
{
    "edges": [[1,2],[2,3],[3,4],[4,1]],
    "records": [
       {"values":[0,1,0,1],"response":[3,-3,3,-3]},
       {"values":[1,0,-1,0],"response":[-3,-1,3,1]}
    ]
}

Use one-based sites, listing each unordered pair once. Give exact integers
or decimal/fraction strings. The sign convention is delta C = -L values.
Use a fixed graph. Account for any other contributions before calling.
A rank-deficient consistent linear system needs a separate feasibility
check. No physical admissibility or native excitation is assumed.
Python 3.10+, no dependencies.
"""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path


def need(condition, detail):
    if not condition:
        raise ValueError(detail)


def q(x):
    need(type(x) in (int, str, Q), "Use exact numbers")
    return Q(x)


def recover(data):
    """Rational elimination of the joint site-response system."""
    edges = data["edges"]
    records = data["records"]
    need(edges and records, "Need edges and records")
    n, m = len(records[0]["values"]), len(edges)
    seen = set()
    for a, b in edges:
        need(type(a) is type(b) is int and 1 <= a <= n and 1 <= b <= n and a != b,
             "Invalid edge")
        key = tuple(sorted((a, b)))
        need(key not in seen, "Duplicate edge")
        seen.add(key)
    rows = []
    for rec in records:
        x = tuple(map(q, rec["values"]))
        y = tuple(map(q, rec["response"]))
        need(len(x) == len(y) == n, "Site counts differ")
        block = [[Q(0)]*m + [d] for d in y]
        for h, (a, b) in enumerate(edges):
            i, j = a-1, b-1
            block[i][h] = x[j]-x[i]
            block[j][h] = x[i]-x[j]
        rows.extend(block)
    pivots = []
    for col in range(m):
        r = len(pivots)
        pick = next((i for i in range(r, len(rows)) if rows[i][col]), None)
        if pick is None:
            continue
        rows[r], rows[pick] = rows[pick], rows[r]
        fact = rows[r][col]
        rows[r] = [v/fact for v in rows[r]]
        for i, row in enumerate(rows):
            if i != r and row[col]:
                rows[i] = [a-row[col]*b for a,b in zip(row, rows[r])]
        pivots.append(col)
    rank = len(pivots)
    result = dict(edges=edges, rank=rank, nullity=m-rank)
    if any(not any(row[:-1]) and row[-1] for row in rows):
        return dict(result, status="inconsistent")
    if rank == m:
        weights = [row[-1] for row in rows[:rank]]
        status = "unique_positive" if min(weights)>0 else "fails_strictly_positive_support"
        return dict(result, status=status, weights=list(map(str, weights)))
    basis = []
    for free in range(m):
        if free in pivots:
            continue
        v = [Q(0)]*m
        v[free] = Q(1)
        for p, row in zip(pivots, rows):
            v[p] = -row[free]
        basis.append(list(map(str, v)))
    return dict(result, status="linear_ambiguity_check_feasibility", null_basis=basis)


def response(edges, weights, x):
    out = [Q(0)] * len(x)
    for (i,j), w in zip(edges, weights, strict=True):
        flow = q(w)*(x[j-1]-x[i-1])
        out[i-1] += flow
        out[j-1] -= flow
    return out


def run_tests():
    # Recovery of the middle link in r19 Fig. 4.3. Site labels shifted by 1.
    path = [[1,2],[2,3],[3,4]]
    x = [1,Q(7,13),Q(3,13),0]
    y = [Q(-12,13),0,0,Q(12,13)]
    need(response(path,[2,3,4],x) == y, "Fig. 4.3 response")
    need(sum(y[:2])/(x[2]-x[1]) == 3, "Unique crossing")
    answer = recover(dict(edges=path, records=[dict(values=x,response=y)]))
    need(answer["weights"] == ["2","3","4"], "Tree recovery")
    print("Fig. 4.3: crossing weight 3. Recovered all tree weights 2, 3, 4.")
    loop = [[1,2],[2,3],[3,4],[4,1]]
    uniform = dict(values=[0,1,0,1], response=[3,-3,3,-3])
    local = dict(values=[1,0,-1,0], response=[-3,-1,3,1])
    def solve(*records):
        return recover(dict(edges=loop, records=records))
    need(solve(uniform)["nullity"] == 1, "One free split")
    need(solve(local)["nullity"] == 1, "Only one local record")
    need(solve(uniform, local)["weights"] == ["1","2","1","2"], "Joint recovery")
    need(solve(dict(values=[1]*4, response=[0]*4))["rank"] == 0, "Flat input")
    need(solve(dict(values=[1]*4, response=[-1,1,0,0]))["status"] == "inconsistent",
         "Contradiction at equilibrium")
    for t in [Q(1),Q(3,2),Q(2)]:
        w = [t,3-t,t,3-t]
        need(response(loop,w,uniform["values"]) == uniform["response"], "Cross totals")
        u = local["values"]
        r = response(loop,w,u)
        need(r == [-3,2*t-3,3,3-2*t], "Local response")
        need(-sum(a*b for a,b in zip(u,r)) == 6, "Fig. 4.31 scalar")
        need((r[1]+3)/2 == t, "Split recovery")
        # All four basis vectors certify the two average-response rows by linearity.
        for j in range(4):
            v = [int(k==j) for k in range(4)]
            a,b,c,d = response(loop,w,v)
            need(a+c == 3*(v[1]+v[3]-v[0]-v[2]) and b+d == -(a+c), "Mean action")
    print("Four-cycle: 1 unresolved direction from uniform data, 0 after the local response.")
    print("Fig. 4.31: energy 6, site 2 response -1 for the original graph. Mean action verified.")
    print("Zero contrast gives rank 0. Contradictory inputs rejected.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Exact ER adjacency inverse")
    parser.add_argument("file", type=Path, nargs="?")
    args = parser.parse_args()
    if args.file is None:
        run_tests()
    else:
        print(json.dumps(recover(json.loads(args.file.read_text(encoding="utf-8"),
                                            parse_float=str)),indent=2))
