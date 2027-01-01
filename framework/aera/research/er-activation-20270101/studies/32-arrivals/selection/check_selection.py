"""Pre-departure identifiability in Study 31's finite route family. Python 3 stdlib."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import contextlib
import io
import runpy

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
base = Path(__file__).resolve().parent.parent
# Reuse Study 31's input, key graph, checks and projected interleavings.
with contextlib.redirect_stdout(io.StringIO()):
    d = runpy.run_path(str(base / 'language' / 'routes.py'))
keys, options, nextkey, state, g, rows = (d[x] for x in 'keys options nextkey state g R'.split())
routes = []
data = []
archived = []
for word in product(*options):
    f = dict(zip(keys, word))
    succ = {k: nextkey(k,a) for k,a in f.items()}
    inv = {n:k for k,n in succ.items()}
    if len(inv) != len(keys):
        continue
    # Each key occurs exactly twice in opposite copies at every layer.
    entries = dict(state)
    for _ in range(2):
        entries = {i: ((j+(f[inv[k]]=='M'))%6, inv[k]) for i,(j,k) in entries.items()}
    start = entries
    trace = []
    log = defaultdict(str)
    matches = True
    for t in range(18):
        trace.append(entries)
        assert Counter(k for j,k in entries.values()) == Counter({k:2 for k in keys})
        if t==2:
            assert entries == state
        for i,(j,k) in entries.items():
            a = f[k]
            r = rows[i,t]
            matches &= (j,a) == (int(r['j']),r['move_or_wait'])
            assert t>=2 or matches
            log[i] += a
        entries = {i: ((j-(f[k]=='M'))%6,succ[k]) for i,(j,k) in entries.items()}
    if entries != start or any(w.count('M') != 6 for w in log.values()):
        continue
    b = len(routes)+1
    routes.append((f,trace))
    if matches:
        archived.append(b)
    # Gather histories prospectively from the finite trace, with no wrap.
    # At the last layer every key is present, so we can check every depth <=17.
    by_key = {}
    for i,(j,k) in trace[17].items():
        past = log[i][:17][::-1]   # most recent letter first
        assert by_key.setdefault(k,past) == past
    for t,entries in enumerate(trace):
        for i,(j,k) in entries.items():
            assert by_key[k][:t] == log[i][:t][::-1]
            if t>=2:
                assert k[1] == log[i][t-2:t]
    data.extend((b,k,by_key[k],f[k]) for k in keys)
assert len(routes)==7 and archived==[5]
assert set(k for k in keys if k[1]=='MM') == {(2,'MM',2)}
assert {k for k in keys if k[0]==1 and k[1][-1]=='M'} == {(1,'WM',r) for r in range(3)}

# The alternatives for the two resident seats at each type of departure.
for s,rr in [(0,(0,1)), (1,(0,2))]:
    observed = set()
    common = (1,'WM',1) if s else (0,'WW',2)
    for f,trace in routes:
        active = {k for k in keys if k[0]==s and f[k]=='M'}
        assert common in active and len(active)==3
        rest = active-{common}
        assert {k[2] for k in rest} == set(rr) and all(k[1] in ('MW','WW') for k in rest)
        observed.add(tuple(sorted(rest)))
    assert len(observed)==4
example = {tuple(sorted(i for i,(j,k) in state.items() if j==3 and f[k]=='M')) for f,tr in routes}
assert example == {(3,7,35),(3,31,35),(7,21,35),(21,31,35)}
assert {i for i,(j,k) in state.items() if j==3 and k[1]=='WM'} == {15,25,35}
assert state[35][1] == (1,'WM',1)
print('PASS same t=2 state at site 3, incoming 15 25 35, candidate teams', sorted(example))

# Every actual positive mark in the conditional cyclic lift. Examine the
# receiver's next scheduled positive mark, even when it is not yet enabled.
counts = Counter()
for u,moves in g['T'].items():
    for j,(old,v) in moves.items():
        if not old:
            continue
        t = u[j]
        i = (j-1)%6
        assert u[i]==t
        s = (j-t)%3
        assert s in (0,1)
        delay = int(s==0)
        assert (i-t)%3 == (2 if delay else 0)
        n = (t+delay)%18
        counts[s] += 1
        for f,tr in routes:
            arrived = {x for x,(y,k) in tr[t].items() if y==j and f[k]=='M'}
            cohort = {x for x,(y,k) in tr[n].items() if y==i}
            team = {x for x in cohort if f[tr[n][x][1]]=='M'}
            assert len(team)==len(arrived)==3
            if delay:
                assert len(cohort)==8
                assert arrived == {x for x in cohort if tr[n][x][1][1]=='WM'}
                assert {tr[n][x][1][2] for x in arrived} == {0,1,2}
                assert arrived & team == {x for x in arrived if tr[t][x][1][2]==0}
                winner, = arrived & team
                assert tr[n][winner][1]==(1,'WM',1)
            else:
                assert len(cohort)==5 and not cohort & arrived
assert counts == {0:216,1:216}
print('PASS 432 paid marks in the cyclic lift across each of 7 rules, 216 each branch')

# Compare only histories available at the time of the decision. An observation
# determines the decision exactly if every one of its fibres is monochromatic.
incoming = [(b,k,h,a) for b,k,h,a in data if k[:2]==(1,'WM')]
def resolves(sample,lags,collective=False,count_only=False):
    obs = []
    groups = defaultdict(list)
    for b,k,h,a in sample:
        p = ''.join(h[i-1] for i in lags)
        if count_only:
            p = p.count('M')
        groups[b,k[0]].append(p)
        obs.append((b,k[0],p,a))
    answer = {}
    for b,s,p,a in obs:
        group = tuple(sorted(groups[b,s])) if collective else ()
        if answer.setdefault((s,group,p),a) != a:
            return False
    return True
def minimum(sample,collective):
    for size in range(13):
        ok = [lags for lags in combinations(range(1,13),size)
              if resolves(sample,lags,collective)]
        if ok:
            return ok
    raise AssertionError("No sufficient set")
assert minimum(incoming,False)==[(3,6,9,10,12)]
assert {''.join(h[j-1] for j in (3,6,9,10,12)) for b,k,h,a in incoming if a=='M'} == {
    'MWWWW','WMWWW','WWMMW','WMMMW','WWWWW'}
assert {(h[:9][::-1],a) for b,k,h,a in incoming if b==5 and k[2] in (1,2)} == {
    ('WWWMWWWWM','M'),('MWWMWWWWM','W')}
assert minimum(incoming,True)==[(9,11,12)]
assert not resolves(incoming,range(1,12),True)
assert resolves(data,range(1,13))
witness = {(h[:12][::-1],a) for b,k,h,a in incoming if b==7 and k[2] in (0,1)}
assert witness=={('MMWWMWWWMWWM','W'),('WMWWMWWWMWWM','M')}
print('PASS all seven, minimum incoming probes in last 12, individual 3 6 9 10 12, joint 9 11 12')
print('PASS all decisions use at most 12 prior letters and site phase in the eligible cohort')
for b,k,h,a in data:
    if b==5:
        assert (a=='M') == ((k[0]==0 and h[1]=='W') or
                            (k[0]==1 and h[6]==h[8]=='W'))
    assert (a=='M') == (h.count('M')==5)
assert not resolves([x for x in incoming if x[0]==5],range(1,9),True)
assert minimum([x for x in incoming if x[0]==5],False)==[(9,)]
assert not any(resolves(incoming,range(1,n+1),True,True) for n in range(1,17))
print('PASS archived incoming winner iff lag 9 is W. All 7 resolve by 17-step counts from winding.')
for b in range(1,8):
    pattern = sorted((''.join(h[j-1] for j in (9,11,12)),a)
                     for q,k,h,a in incoming if q==b)
    print('route',b, ' '.join(p+'='+a for p,a in pattern))

def readback(row,positions):
    return ''.join(row[2][k-1] for k in positions)
triplets=[]
for b in range(1,8):
    group=[z for z in incoming if z[0]==b]
    tri=lambda z:readback(z,[9,11,12])
    yes,=[tri(z) for z in group if z[3]=='M']
    triplets.append('| '+str(b)+' | '+', '.join(sorted(map(tri,group)))+' | '+yes+' |')
text=(base/'selection/selection.md').read_text(encoding='utf8')
assert all(row in text for row in triplets)
assert {readback(z,[3,6,9,10,12]) for z in incoming if z[3]=='M'}==set('MWWWW WMWWW WWMMW WMMMW WWWWW'.split())
assert {z[2][:9][::-1] for z in incoming if z[0]==5} >= {'WWWMWWWWM','MWWMWWWWM'}
print('PASS joint readout table and five-probe patterns independently recomputed.')
