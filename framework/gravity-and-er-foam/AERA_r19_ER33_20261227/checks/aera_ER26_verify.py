"""ER26. Exact checks of conditional ER successor and propagation results.

Python 3.10+ with the standard library. Run python aera_ER26_verify.py.
Use --csv FILE to export all 51 comparison records, with one-based sites.

These are graph comparisons from r19 Fig. 2.2, not source-certified native
events. No primitive weights, clocks or site projection are inferred.
The importable functions lift() and compare() accept supplied finite data.
No random draws, floating point arithmetic or external dependencies.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict, deque
import csv
from fractions import Fraction as Q
from pathlib import Path


def require(ok, why):
    if not ok:
        raise ValueError(why)


def number(x):
    require(type(x) in (int, str, Q), "Use an integer or exact rational string")
    return Q(x)


def lift(row):
    """Each entry = (unique event ID, primitive mass, admitted bool, target).
    The input is a full primitive probability row. The target should retain
    any necessary history. Use a separate projection for a coarser output.
    """
    total = Q(0)
    seen, groups = set(), defaultdict(Q)
    for event, mass, admitted, target in row:
        require(event not in seen, "Double-counted event ID")
        seen.add(event)
        w = number(mass)
        require(w >= 0 and type(admitted) is bool, "Invalid mass or admission")
        total += w
        if admitted and w > 0:
            groups[target] += w
    require(total == 1, "Unnormalized primitive row")
    z = sum(groups.values(), Q(0))
    require(z > 0, "Zero admitted mass, no defined conditional row")
    return {d: w/z for d, w in groups.items()}


def edge(i, j):
    return tuple(sorted((i, j)))


def step(n, edges, speed):
    """Return the matrix 2I - speed^2 ERLap. Use unordered, zero-based
    site pairs once each, with symmetric nonnegative effective weight.
    """
    c = number(speed)
    require(n > 0 and c > 0, "Positive site count and speed required")
    b = [[Q(2*(i == j)) for j in range(n)] for i in range(n)]
    for (i, j), w in edges.items():
        v = c*c*number(w)
        require(0 <= i <= j < n and v >= 0, "Invalid edge or weight")
        if i == j:
            continue
        b[i][j] += v
        b[j][i] += v
        b[i][i] -= v
        b[j][j] -= v
    return tuple(map(tuple, b))


def mv(rows, v):
    return tuple(sum(a*b for a, b in zip(row, v, strict=True)) for row in rows)


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y, strict=True))


def advance(b, z):
    n = len(b)
    return sub(mv(b, z[:n]), z[n:]) + z[:n]


def insert(pivots, vec):
    """Exact incremental row reduction. Keep pivots normalized."""
    v = vec
    for j, x in enumerate(v):
        if not v[j]:
            continue
        if j not in pivots:
            pivots[j] = tuple(y/v[j] for y in v)
            return True
        v = sub(v, tuple(v[j]*y for y in pivots[j]))
    return False


def compare(moves, start, observation, initials=None):
    """Compare all equal-length paths of a finite zero-drive linear model.

    moves[state] lists (label, next_state, B) with B from step(). The
    finite state must determine all future legal transitions, independently
    of the wave. The observation rows act on the current wave. The initial
    list contains (current, previous) pairs spanning the desired tests.
    Omit to test the full site space, provide one pair to test one input.

    Returns either a pair of witness paths or agreement at all finite
    times. Dead ends are rejected rather than interpreted as self-loops.
    """
    obs = tuple(tuple(map(number, r)) for r in observation)
    require(obs and obs[0] and start in moves, "Missing observation or start")
    n = len(obs[0])
    require(all(len(r) == n for r in obs), "Observation dimension")
    trans = {}
    for u, actions in moves.items():
        trans[u] = []
        labels = set()
        for name, v, b in actions:
            require(v in moves and name not in labels, "Bad target or duplicate label")
            labels.add(name)
            b = tuple(tuple(map(number, row)) for row in b)
            require(len(b) == n and all(len(r) == n for r in b), "Wave dimension")
            trans[u].append((name, v, b))
        require(trans[u], "Empty list of successors")
    if initials is None:
        vectors = [tuple(Q(i == j) for j in range(2*n)) for i in range(2*n)]
    else:
        vectors = [tuple(map(number, x))+tuple(map(number, y)) for x, y in initials
                   if len(x) == len(y) == n]
        require(vectors and len(vectors) == len(initials), "Invalid initial pairs")
    todo = deque((start, start, z, z, idx, (), ()) for idx, z in enumerate(vectors))
    basis = defaultdict(dict)
    while todo:
        u, v, x, y, idx, p, r = todo.popleft()
        if not insert(basis[u, v], x+y):
            continue
        diff = mv(obs, sub(x[:n], y[:n]))
        if any(diff):
            return dict(equal=False, input_index=idx, updates=len(p),
                        first=p, second=r, difference=diff)
        for a, f, b in trans[u]:
            for c, g, d in trans[v]:
                todo.append((f, g, advance(b, x), advance(d, y),
                             idx, p+(a,), r+(c,)))
    return dict(equal=True, basis_vectors=sum(map(len, basis.values())))


# r19 Fig. 2.2, path in displayed order. Code uses site indices 0 through 6.
previous = tuple(Q(x, 100) for x in (20, 50, -30, 90, 20, -60, 10))
increment = tuple(Q(x, 100) for x in (0, 10, 2, -6, 3, -4, 0))
current = tuple(x+t for x, t in zip(previous, increment))
path = {(i, i+1): 1 for i in range(6)}
baseline = step(7, path, '1/2')
ends = tuple(tuple(int(i == j) for j in range(7)) for i in (0, 6))


def connected(edges):
    reached = {0}
    for _ in range(6):
        for i, j in edges:
            if i in reached or j in reached:
                reached.update((i, j))
    return len(reached) == 7


def trace(b, return_after_one=False):
    z = current + previous
    out = []
    for t in range(3):
        z = advance(baseline if t and return_after_one else b, z)
        out.append((z[0], z[6]))
    return tuple(out)


def comparison():
    original = trace(baseline)
    yield 'unchanged', True, original, 'none', baseline
    for i in range(7):
        for j in range(7):
            if abs(j-i) != 1:
                continue
            for k in range(7):
                if abs(i-k) <= 1:
                    continue
                edges = path.copy()
                edges[edge(i, k)] = edges.pop(edge(i, j))
                b = step(7, edges, '1/2')
                label = f'R({i+1},{j+1},{k+1})'
                direct = [Q(0)]*7
                direct[i] = (current[k]-current[j])/4
                direct[j] = (current[j]-current[i])/4
                direct[k] = (current[i]-current[k])/4
                require(sub(mv(b, current), mv(baseline, current)) == tuple(direct),
                        "First affected update")
                require(sum(direct) == 0 and sum(map(bool, direct)) == 3, "Support")
                expected = min(min(h, 6-h) for h in (i, j, k))+1
                out = trace(b)
                for trial in (out, trace(b, True)):
                    t = next((t for t in range(3) if trial[t] != original[t]), None)
                    require(t is not None and t+1 == expected, "Arrival time")
                yield label, connected(edges), out, expected, b


def run(destination):
    check = lift([('one','1/8',True,'x'), ('two','1/4',True,'y'),
                  ('three','5/8',False,'z')])
    require(check == {'x': Q(1,3), 'y': Q(2,3)}, "Conditioned weights")
    try:
        lift([('blocked',1,False,'none')])
    except ValueError as err:
        require('Zero admitted' in str(err), "Unexpected failure")
    else:
        raise ArithmeticError("Zero mass should be undefined")
    print("Conditional lift and zero-mass guard verified on illustrative rows.")
    rows = list(comparison())
    require(len(rows) == 51 and len(set(current)) == 7, "Fig. 2.2 family")
    for label, subset, counts in [
        ('all', rows, (32, 16, 2)), ('connected', [r for r in rows if r[1]], (18, 10, 2))
    ]:
        first = Counter(r[3] for r in subset[1:])
        classes = [len({r[2][:t] for r in subset}) for t in (1, 2, 3)]
        require(tuple(first[i] for i in (1, 2, 3)) == counts, "First differences")
        require(classes[-1] == len(subset), "Final separation")
        print(label, "first differences", counts, "distinct traces incl. baseline", classes)
        if label == 'all':
            require(classes == [22,45,51], "Prefix counts")
    example = next(r for r in rows if r[0] == 'R(3,4,5)')
    exact = sub(example[2][2], rows[0][2][2])
    require(exact == (Q(-61,6400),Q(-51,6400)), "Endpoint differences")
    print("R(3,4,5) minus baseline, third update:", *exact)
    # Every graph is held fixed after the initial choice.
    family = {'start': [(r[0], r[0], r[4]) for r in (rows[0], example)]}
    for label, _, _, _, b in (rows[0], example):
        family[label] = [('hold', label, b)]
    mismatch = compare(family, 'start', ends, [(current,previous)])
    require(not mismatch['equal'] and mismatch['updates']==3, "Delayed disagreement")
    # Arbitrary switching between both graphs. Only the total amplitude is read.
    options = {'S': [(name,'S',b) for name, _, _, _, b in (rows[0],example)]}
    require(compare(options,'S',[[1]*7])['equal'], "Unchanged total for all schedules")
    require(compare(options,'S',ends,[([1]*7,[0]*7)])['equal'], "Constant input")
    require(not compare(options,'S',ends)['equal'], "Changing endpoint outputs")
    print("All-time tests passed for the supplied finite comparison rules.")
    if destination:
        with destination.open('x', newline='', encoding='utf-8') as f:
            out = csv.writer(f)
            out.writerow(['graph','connected','first_difference']+
                         [f'update{t}_site{i}' for t in (1,2,3) for i in (1,7)])
            for name, conn, readings, first, _ in rows:
                out.writerow([name,conn,first]+[str(x) for pair in readings for x in pair])


if __name__ == '__main__':
    parser = ArgumentParser(description='Exact ER26 conditional analysis')
    parser.add_argument('--csv', type=Path, metavar='NEW_FILE')
    run(parser.parse_args().csv)
