"""Projected marked, payment-only and occurrence-decorated continuation tests."""
from collections import Counter, defaultdict, deque
from csv import DictReader
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
here = Path(__file__).resolve().parent
source = here.parent / 'input' / 'all_steps.csv'

def read(path, digest):
    assert sha256(path.read_bytes()).hexdigest() == digest
    with path.open(encoding="utf8", newline="") as f:
        return list(DictReader(f))

rows = read(source, '1bc9a9cec729fc13fe6a64afe4e5f784ab18146d0d8427f869e0221156782cbd')
sites = range(6)
initial = '012012'
edges, stock, pending = defaultdict(dict), {}, {}
for r in rows:
    q, j, d = r['phase_before'], int(r['mark']), int(r['debit'])
    assert stock.setdefault(q, tuple(map(int,r['stocks_before'].split()))) == tuple(map(int,r['stocks_before'].split()))
    assert pending.setdefault(q, r['pending_before']) == r['pending_before']
    z = q[:j] + str((int(q[j])-1)%3) + q[j+1:]
    assert j not in edges[q]
    edges[q][j] = d, z
assert len(edges) == 63 and len(rows) == 108 and len(set(stock.values())) == 15
for r in rows:
    q, j = r['phase_before'], int(r['mark'])
    d, z = edges[q][j]
    a = list(stock[q])
    a[j] -= d
    a[j-1] += d
    assert tuple(a) == stock[z] and pending[z] == r['pending_after']
    here_q = initial
    for k in map(int, r['input_word'].split()):
        here_q = edges[here_q][k][1]
    assert here_q == q

# Every stock move lifts from every representative, with at most one silent mark.
# Conversely every visible transition projects to a stock move.
lifts = Counter()
for q, moves in edges.items():
    h = stock[q]
    assert Counter(h) == {5:4, 8:2}
    allowed = {j for j in sites if h[j] > h[j-1]}
    assert all((j in allowed and d == 3) or d == 0 for j,(d,_) in moves.items())
    for j in allowed:
        d, z = moves[j]
        if not d:
            assert edges[z][j][0] == 3
        lifts[int(d == 0)] += 1
assert lifts == {0:72, 1:30}
print('PASS 15 stock states. Every payment lifts immediately in 72 cases or after one silent mark in 30.')

# Keeping the mark and the debit yields a deterministic labelled transition system.
one = {q:frozenset((j,d) for j,(d,_) in e.items()) for q,e in edges.items()}
two = {q:frozenset((j,d,one[z]) for j,(d,z) in e.items()) for q,e in edges.items()}
pairs = [(q,r) for q,r in combinations(edges,2) if stock[q] == stock[r]]
assert len(pairs) == 102 and sum(one[q]!=one[r] for q,r in pairs) == 87
assert len(set(one.values())) == 48 and len(set(two.values())) == 63
print('PASS 102 equal-stock pairs. Timed languages separate 87 in one mark and 15 in two.')

def hits(q, seen=frozenset()):
    assert q not in seen
    for j,(d,z) in edges[q].items():
        if j == 0 and d:
            assert d == 3
            yield 1
        else:
            for t in hits(z, seen | {q}):
                yield t+1

for q, counts in [('120220',[1,1,1,1,1]),('220120',[0,1,2,3,3]),('120120',[1,1,1,1])]:
    a = Counter(hits(q))
    assert a == Counter(dict(enumerate(counts,1)))
    print('PASS first positive mark 0 from',q,'prefix counts by length starting at 1',counts)

# The two factors in the synchronized comparison. The H2 register uses only
# archived fractions on the unit-support, surviving, zero-initialized branch.
def paths(q, w=''):
    if len(w) == 12:
        yield w
        return
    for j,(_,z) in edges[q].items():
        if str(j) not in w[6*(len(w)//6):]:
            yield from paths(z, w+str(j))

def trace(w):
    states, stocks, paid, q = [], [], '', initial
    for j in map(int,w):
        d,q = edges[q][j]
        if d:
            paid += str(j)
        states.append(q)
        stocks.append(stock[q])
    return states, stocks, paid

def corridor(stocks):
    J = H = [F(0)]*6
    for c in stocks:
        G = [c[i]+c[(i+1)%6] for i in sites]
        J = [(81*j+10*F(g,max(G)))/100 for j,g in zip(J,G)]
        V = [(11+89*h)/100 for h in H]
        Z = [j+v for j,v in zip(J,V)]
        M = max(Z)
        H = [(603*v+297*(1+z/M)/2)/1000 for v,z in zip(V,Z)]
    return H[5]

W = {w: trace(w) for w in paths(initial)}
assert len(W) == 400 and len({p for _,_,p in W.values()}) == 36
swaps = [x for x in W if x.endswith('03') and x[:-2]+'30' in W]
assert len(swaps) == 120 and len({W[x][2] for x in swaps}) == 36
for x in swaps:
    y = x[:-2]+'30'
    assert W[x][1:] == W[y][1:]
    assert W[x][0][-2:] == ['120220','120120']
    assert W[y][0][-2:] == ['220120','120120']
    assert W[x][0][:-2] == W[y][0][:-2]
middles = [x[2:-2] for x in swaps if x.startswith('14') and '41'+x[2:] in swaps]
assert len(middles)==36 and '03252541' in middles
for s in middles:
    x,y = '14'+s+'03', '41'+s+'03'
    assert W[x][0][1:] == W[y][0][1:] and W[x][1][1:] == W[y][1][1:]
    assert corridor(W[x][1][:11]) > corridor(W[y][1][:11])
print('PASS 120 silent swaps across 36 paid orders. 36 disjoint quartets separate H5 and timed permission.')

# Each site's kth mark takes the archived mover set on layer k, if supplied.
# Paths need not synchronize. No rule choosing a mover is inferred.
data = read(here.parent/'input'/'strand_history.csv','8ab00acb4840cfe1aa6749eabb357e0e69f05e901abe99662042b191b558de04')
labels = range(36)
ref = {(int(r['label']),int(r['n'])):r for r in data}
assert len(ref)==len(data)==648
teams = defaultdict(set)
for tag,n in product(labels,range(18)):
    r = ref[tag,n]
    j = int(r['j'])
    if n:
        assert int(ref[tag,n-1]['arrival_j']) == j
    assert int(r['arrival_j']) == (j-(r['move_or_wait']=='M'))%6
    if r['move_or_wait']=='M':
        teams[j,n].add(tag)

start, last = (0,)*6, (18,)*6
pos = {start:tuple(int(ref[tag,0]['j']) for tag in labels)}
queue = deque([start])
ways = Counter({start:1})
arcs = {}
while queue:
    u = queue.popleft()
    a = pos[u]
    q = ''.join(str((i-v)%3) for i,v in enumerate(u))
    assert tuple(a.count(i) for i in sites)==stock[q]
    arcs[u] = []
    for j,(d,z) in edges[q].items():
        if u[j] == 18:
            continue
        team = frozenset(teams[j,u[j]])
        assert len(team)==d and all(a[t]==j for t in team)
        v = tuple(c+(i==j) for i,c in enumerate(u))
        b = tuple((k-(t in team))%6 for t,k in enumerate(a))
        if v not in pos:
            queue.append(v)
        assert pos.setdefault(v,b)==b
        ways[v] += ways[u]
        arcs[u].append((j,team,v))
    assert arcs[u] or u==last
assert len(arcs)==373 and sum(map(len,arcs.values()))==636
assert ways[last]==31381008427244795342798979072
assert pos[last]==tuple(int(ref[t,17]['arrival_j']) for t in labels)
print('PASS supplied occurrence sets, 373 count states, 636 advances, no missing movers. Complete words',ways[last])

def languages(tagged):
    # Acyclic backwards pass. A visible letter has a unique residual language,
    # including when different silent paths lead to its possible first occurrence.
    ids, nexts, palette = {}, {}, {}
    for u in sorted(arcs,key=sum,reverse=True):
        out = {}
        for j,team,v in arcs[u]:
            first = {(j,team) if tagged else j:ids[v]} if team else nexts[v]
            for letter,t in first.items():
                assert out.setdefault(letter,t)==t
        ids[u] = palette.setdefault(frozenset(out.items()),len(palette))
        nexts[u] = out
    return ids, nexts

pays = {u:tuple(sum(bool(teams[i,k]) for k in range(u[i])) for i in sites) for u in arcs}
tagged, first = languages(True)
plain, _ = languages(False)
assert len(set(pays.values()))==len(set(plain.values()))==len(set(tagged.values()))==179
assert len({(pays[u],plain[u],tagged[u]) for u in arcs})==179
U = [(2,2,2,1,2,2), (1,2,2,2,2,2), (2,)*6]
assert len({tagged[u] for u in U})==len({pos[u] for u in U})==1
assert set(first[U[0]]) == {(0,frozenset((2,6,34))), (3,frozenset((3,7,35)))}
print('PASS 179 classes by payment counts, identical for donor and decorated suffix languages on the 18-layer record.')
