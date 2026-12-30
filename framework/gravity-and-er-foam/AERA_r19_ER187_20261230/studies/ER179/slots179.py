"""ER179. Recovering order in ER178's conditional three-chart color test.

Cyclic neighbors and the R61 truncated ordinal mean are inherited diagnostic
conventions. State order is (s,t,b0,b1)=(a,b,c,d). Hold b,c fixed, allow
a and d to change, and require the common read at each completed comparison.
The two views record changes of a and d in order on their respective sides.
No timestamps, grouping or shared event identities are assumed in these views.
Each projection group below includes the initial four-label assignment.

This tests projected label comparisons only. In particular a permitted
intermediate color or contraction of a word does not supply an admitted
physical event, an X transport, a common ledger, or an identity witness.
"""
from collections import Counter
from itertools import product
from math import comb

C = range(1, 7)


def Q(a, b):
    return (a + b) // 2


def common(x):
    a,b,c,d = x
    return Q(a,b) == Q(a,d) == Q(c,b)


states = tuple(x for x in product(C, repeat=4) if common(x))


def changes(x, y):
    """Return the flags for changing s and b1."""
    return (x[0] != y[0], x[3] != y[3])


def adjacent(x, y):
    return (x[1:3] == y[1:3] and x != y and
            all((x[i] - y[i]) % 6 in (0,1,5) for i in (0,3)))


moves = {x: tuple(y for y in states if adjacent(x,y)) for x in states}


def geometry():
    assert len(states) == 121
    sizes = Counter()
    for b,c in product(C, repeat=2):
        k = Q(c,b)
        j = 2*k-b
        line = ((j,b,c,b+1),(j,b,c,b),(j+1,b,c,b),(j+1,b,c,b-1))
        line = [x for x in line if all(i in C for i in x)]
        assert set(line) == {x for x in states if x[1:3] == (b,c)}
        sizes[len(line)] += 1
        for i,x in enumerate(line):
            single = {y for y in moves[x] if sum(changes(x,y)) == 1}
            assert single == {y for h,y in enumerate(line) if abs(h-i)==1}
    assert sizes == {1:1,2:5,3:10,4:20}
    first = Counter()
    for x in states:
        a,b,c,d = x
        for y in moves[x]:
            if not all(changes(x,y)):
                continue
            r,_,_,e = y
            assert abs(r-a) == abs(e-d) == 1 and a+d == r+e
            via_s = (r,b,c,d)
            via_d = (a,b,c,e)
            assert common(via_s) != common(via_d)
            epsilon = a+d-2*Q(c,b)
            assert common(via_s) == (r-a == 1-2*epsilon)
            first['s' if common(via_s) else 'b1'] += 1
    assert first == {'s':50,'b1':50}
    print('PASS 121 states, 36 clipped lines. Sizes 1,2,3,4 occur 1,5,10,20 times.')
    print('PASS 100 two-role comparisons have one serial intermediate each. 50 s first and 50 b1 first.')


def slot_count(x, s_log, d_log):
    """Count serial interleavings, including zero for incompatible local logs.

    Each log lists the successive new values for that role only. For m>0,
    half excursions at the beginning and end are forced and are stripped.
    """
    a,b,c,d = x
    m = len(s_log)
    if not m:
        for e in d_log:
            if e not in C or abs(e-d)!=1 or not common((a,b,c,e)):
                return 0
            d = e
        return 1
    j = 2*Q(c,b)-b
    v = a
    for r in s_log:
        if r not in C or {v,r} != {j,j+1}:
            return 0
        v = r
    if d != b:
        if not d_log or d_log[0]!=b:
            return 0
        d_log = d_log[1:]
    if d_log and d_log[-1] != b:
        tail = d_log[-1]
        if tail not in C or abs(tail-b)!=1 or not common((v,b,c,tail)):
            return 0
        d_log = d_log[:-1]
    if len(d_log) % 2 or any(t!=b for t in d_log[1::2]):
        return 0
    ell = len(d_log)//2
    alpha = 0
    for e in d_log[::2]:
        if e not in C or abs(e-b)!=1:
            return 0
        needed = j if e>b else j+1
        parity = int(needed!=a)
        if alpha%2 != parity:
            alpha += 1
    return comb(ell+(m-alpha)//2,ell) if alpha<=m else 0


def serial(limit=10):
    """Check the closed form on all attained projections through limit."""
    rows = [[0,0,0,0] for _ in range(limit+1)]
    for start in states:
        paths = [(start,(),())]
        for n in range(limit+1):
            groups = Counter((s,d) for x,s,d in paths)
            for (s,d),count in groups.items():
                assert count == slot_count(start,s,d)
            row = rows[n]
            row[0] += len(paths)
            row[1] += len(groups)
            row[2] += sum(v>1 for v in groups.values())
            row[3] = max(row[3],max(groups.values(),default=0))
            if n<limit:
                paths = [(y,s+(y[0],) if dy_s else s,d+(y[3],) if dy_d else d)
                         for x,s,d in paths for y in moves[x]
                         for dy_s,dy_d in (changes(x,y),) if not (dy_s and dy_d)]
    return rows


def matching_polynomial(word):
    """Coefficient at z^j counts choices of j disjoint unlike adjacent pairs."""
    prev = cur = Counter({0:1})
    for u,v in zip(word,word[1:]):
        nxt = cur.copy()
        if u!=v:
            for j,w in prev.items():
                nxt[j+1] += w
        prev,cur = cur,nxt
    return cur


def joint(limit=9):
    """Direct enumeration versus matchings on serial words.

    n counts individual local changes. A projected joint comparison contributes
    two changes, yet is a single letter in the grouped parent word. This
    enumeration counts only endpoint groupings, not internal paths.
    """
    rows = [[0]*7 for _ in range(limit+1)]
    for start in states:
        stack = [(start,(),(),'',0)]
        actual,expected = Counter(),Counter()
        while stack:
            x,s,d,w,k = stack.pop()
            actual[s,d,k] += 1
            if k==0:
                for j,t in matching_polynomial(w).items():
                    expected[s,d,j] += t
            if len(s)+len(d) >= limit:
                continue
            for y in moves[x]:
                i,h = changes(x,y)
                if len(s)+len(d)+i+h <= limit:
                    letter = 'J' if i and h else ('s' if i else 'd')
                    stack.append((y,s+(y[0],) if i else s,d+(y[3],) if h else d,
                                  w+letter,k+int(i and h)))
        assert actual == expected
        loose = Counter()
        for (s,d,k),count in actual.items():
            row = rows[len(s)+len(d)]
            row[0] += count
            row[4] += 1
            row[5] += count>1
            row[6] = max(row[6],count)
            loose[s,d] += count
        for (s,d),count in loose.items():
            row = rows[len(s)+len(d)]
            row[1] += 1
            row[2] += count>1
            row[3] = max(row[3],count)
    return rows


def verify():
    if not __debug__:
        raise ValueError('Use assertions.')
    geometry()
    rows = serial()
    assert rows == [[121,121,0,1],[170,170,0,1],[270,270,0,1],[410,410,0,1],
                    [650,600,50,2],[1010,810,200,2],[1610,1130,380,3],
                    [2530,1490,600,3],[4050,2020,910,6],[6410,2650,1280,6],
                    [10290,3550,1800,10]]
    assert [sum(x[i] for x in rows) for i in range(3)] == [27521,13221,5220]
    assert slot_count((2,4,2,4),(3,2),(5,4)) == 2
    print('PASS Serial slot formula through 10 changes. 27521 walks, 13221 views, 5220 ambiguous.')
    print('Serial columns by length from 0: walks, views, ambiguous, max multiplicity.',rows)
    more = joint()
    assert more == [[121,121,0,1,121,0,1],[170,170,0,1,170,0,1],
                    [370,270,100,2,370,0,1],[690,410,240,3,650,40,2],
                    [1410,600,430,4,1130,280,2],[2770,810,640,6,1770,720,3],
                    [5690,1130,960,10,2790,1540,5],[11330,1490,1320,16,4130,2720,8],
                    [23330,2020,1850,28,6170,4580,12],[46970,2650,2480,44,8890,6960,18]]
    assert matching_polynomial('dsd') == {0:1,1:2}
    print('PASS Joint grouping by disjoint unlike neighbors through 9 local changes.')
    print('Joint columns by length from 0: words, views, ambiguous, max, then views, ambiguous, max with parent count known.',more)


if __name__=='__main__':
    verify()
