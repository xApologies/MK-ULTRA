"""ER99. Exact directed-walk witnesses and coordinate clock test.

Independent inputs are durations on all directed site/slot transitions of the
chosen comparison. No actual physical clock is provided. Python 3.10+.
"""
from collections import defaultdict, deque
from fractions import Fraction as Q
from itertools import pairwise
import sys

RING = [(i, (i+1) % 9) for i in range(9)] + [(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
CONTACTS = [(12,0),(14,2),(16,4),(15,1),(13,1)]
O = RING + [(i+12,j+12) for i,j in RING] + CONTACTS[:3]
SUPPORT = {'O': O, 'X': O+CONTACTS[3:4], 'Y': O+CONTACTS[4:]}
ROOT = (0,12)
RANK = {'OOOO': 2, 'XOXO': 3, 'XOYO': 4}

def check(ok, msg):
    if not ok:
        raise AssertionError(msg)
    print('PASS',msg)

def dot(x,y):
    return sum(i*j for i,j in zip(x,y,strict=True))

def increment(i,j):
    return tuple(int(c==(i,j))-int(c==(j,i)) for c in CONTACTS[1:])

def arcs(word, merge=False):
    r = RANK[word]
    if merge and word!='XOYO':
        raise ValueError('Merging applies only to XOYO')
    z = {}
    for t,letter in enumerate(word):
        for u,v in SUPPORT[letter]:
            for i,j in [(u,v),(v,u)]:
                x = increment(i,j)
                z[t,i,j] = (x[0],x[1],x[2]+x[3]) if merge else x[:r]
    return z

def neighbors(z):
    g = defaultdict(list)
    for t,i,j in z:
        g[t,i].append(((t+1)%4,j))
    return g

def reachable(g):
    q = deque([ROOT])
    seen = {ROOT}
    while q:
        x = q.popleft()
        for y in g[x]:
            if y not in seen:
                seen.add(y)
                q.append(y)
    return seen

def unit(r,i,k=1):
    return tuple(k*int(i==j) for j in range(r))

def paths(z):
    """All signed unit returns and zero, with exactly twelve moves."""
    g = neighbors(z)
    r = len(next(iter(z.values())))
    frontier = {(12,(0,)*r):(12,)}
    for n in range(12):
        t = n%4
        new = {}
        for (i,x),path in frontier.items():
            for _,j in g[t,i]:
                y = tuple(u+v for u,v in zip(x,z[t,i,j]))
                new.setdefault((j,y),path+(j,))
        frontier = new
    return {x:p for (i,x),p in frontier.items() if i==12 and sum(map(abs,x))<=1}

def steps(path):
    return [(n%4,i,j) for n,(i,j) in enumerate(pairwise(path))]

def test_clock(word, durations, merge=False):
    """Exact compatibility of supplied positive durations. No optimization.
    Inputs keyed by (slot,tail,head), in the keys of arcs(word,merge).
    Return the forced decomposition or the first conflicting directed arc.
    """
    z = arcs(word,merge)
    if set(durations)!=set(z):
        raise ValueError('Expected exactly the directed arcs in arcs(word,merge)')
    if any(type(x) not in (int,str,Q) for x in durations.values()):
        raise ValueError('Use integers or exact rational strings')
    d = {e:Q(x) for e,x in durations.items()}
    if min(d.values())<=0:
        raise ValueError('Durations must be positive')
    ps = paths(z)
    r = len(next(iter(z.values())))
    cost = {x:sum(d[e] for e in steps(p)) for x,p in ps.items()}
    base = cost[(0,)*r]
    tau = base/12
    a = tuple(cost[unit(r,i)]-base for i in range(r))
    b = {ROOT:Q(0)}
    g = neighbors(z)
    q = deque([ROOT])
    while q:
        t,i = q.popleft()
        for v in g[t,i]:
            e = (t,i,v[1])
            val = b[t,i] + d[e] - tau - dot(a,z[e])
            if v not in b:
                b[v] = val
                q.append(v)
            elif b[v]!=val:
                return dict(consistent=False, arc=e, discrepancy=val-b[v])
    if len(b)!=96:
        raise ValueError('Unreachable states')
    return dict(consistent=True, tau=tau, a=a, b=b)

def run():
    listing = ['word\tlabels\tcounts\tstart and successive sites']
    for word,merge in [('OOOO',False),('XOXO',False),('XOYO',False),('XOYO',True)]:
        label = word+(' merged' if merge else ' distinct')
        z = arcs(word,merge)
        g = neighbors(z)
        rev = defaultdict(list)
        for i,x in g.items():
            for j in x:
                rev[j].append(i)
        check(len(reachable(g))==len(reachable(rev))==96,label+' strong connectivity in site and slot')
        ps = paths(z)
        r = RANK[word]-int(merge)
        check(set(ps)=={(0,)*r}|{unit(r,i,k) for i in range(r) for k in [-1,1]},label+' zero and both signs at equal step count')
        valid = True
        for x,path in sorted(ps.items()):
            # Independent traversal accounting in all five physical contact names.
            t = [list(pairwise(path)).count(c)-list(pairwise(path)).count(c[::-1]) for c in CONTACTS]
            ref = (t[1],t[2],t[3]+t[4]) if merge else tuple(t[1:1+r])
            valid &= len(path)==13 and path[0]==path[-1]==12 and sum(t)==0 and ref==x
            valid &= all((i,j) in SUPPORT[word[n]] or (j,i) in SUPPORT[word[n]] for n,i,j in steps(path))
            listing.append(word+'\t'+('merged' if merge else 'distinct')+'\t'+','.join(map(str,x))+'\t'+' '.join(map(str,path)))
        check(valid,label+' every transition and projected count checked independently')
        # Generate positive arithmetic controls. The unit here
        # is only a test of the implementation. No physical duration is inferred.
        constant = {e:1 for e in z}
        ok = test_clock(word,constant,merge)['tau']==1
        for i in range(r):
            ds = {e:2+x[i] for e,x in z.items()}
            result = test_clock(word,ds,merge)
            ok &= result['consistent'] and result['tau']==2 and result['a']==unit(r,i)
        # Potential perturbations span the coboundaries; test one nonconstant
        # rational potential on all vertices, including changes within a slot.
        b = {(t,i):Q(24*t+i,96) for t,i in g}
        ds = {(t,i,j):1+b[(t+1)%4,j]-b[t,i] for t,i,j in z}
        out = test_clock(word,ds,merge)
        ok &= out['consistent'] and all(out['b'][v]==b[v]-b[ROOT] for v in b)
        check(ok,label+' recovers independently constructed exact clock controls')
        bad = constant.copy()
        bad[0,0,1] += 1
        check(not test_clock(word,bad,merge)['consistent'],label+' rejects duration with inconsistent cycle')
    # Check that one cannot discard a count actually used by the clock.
    ds = {e:2+x[2]-x[3] for e,x in arcs('XOYO').items()}
    check(test_clock('XOYO',ds)['consistent'] and not test_clock('XOYO',ds,True)['consistent'],
          'a clock that distinguishes partner counts need not pass to their sum')
    return '\n'.join(listing)+'\n'

if __name__=='__main__':
    table=run()
    if '--show' in sys.argv:
        print(table,end='')

