"""aera ER33 finite tests, Python 3.10+. No external packages or fitted values.
Optional JSON input (see ER33.md). Local calculation, no file writes.
Enumerates subsets exactly. Intended for small finite tables only.
Data must already be typed, compatible, registered, authorized observations.
No claim of a native decoder is made by an observed separation of rows.
"""
from itertools import combinations, product
from fractions import Fraction
import argparse
import json
from pathlib import Path


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def subsets(items):
    return (s for k in range(len(items)+1) for s in combinations(items, k))


def analyze(x):
    rows, sites = x["rows"], x["sites"]
    require(rows and isinstance(rows, list), "a nonempty set of alternatives is required")
    require(isinstance(sites, list) and all(isinstance(s,str) and s for s in sites)
            and len(sites)==len(set(sites)), "use distinct named sites")
    n = len(sites)
    require(all(isinstance(r,list) and len(r)==n+1 and all(isinstance(t,str) for t in r)
                for r in rows), "rows need a string target followed by one string per registered site")
    universe = tuple(range(n))
    pairs = [(a,b) for a,b in combinations(rows,2) if a[0] != b[0]]
    constraints = {frozenset(k for k in universe if a[k+1] != b[k+1]) for a,b in pairs}
    best = None
    witness = None
    independent = ()
    for s in subsets(universe):
        if best is None and all(not d.isdisjoint(s) for d in constraints):
            best=len(s)
            witness=[sites[i] for i in s]
        # Each reading must still vary for at least one pair agreeing on all others.
        if len(s)>len(independent) and all(
            any(a[k+1]!=b[k+1] and all(a[j+1]==b[j+1] for j in s if j!=k)
                for a,b in combinations(rows,2)) for k in s):
            independent=s
    out = dict(NeedSites=best, example=witness, IndSites=len(independent),
               independent_example=[sites[k] for k in independent],
               status="indistinguishable" if best is None else
               "already_known" if best==0 else "separable_on_table")
    if "distances" in x:
        require(len(x["distances"])==n, "distance per site")
        costs = [Fraction(str(t)) for t in x["distances"]]
        require(all(v >=0 for v in costs), "nonnegative distances")
        radius = None if best is None else max(
            (min(costs[i] for i in d) for d in constraints), default=Fraction(0))
        out["ReadRad"]=None if radius is None else str(radius)
    return out


def cover_test():
    # Each intersection-closed family containing the universe defines one closure.
    atoms=frozenset(range(3))
    options=[frozenset(v) for v in subsets(tuple(atoms)) if len(v)<3]
    families=covers=0
    for partial in subsets(options):
        closed=set(partial)|{atoms}
        if any(a & b not in closed for a,b in combinations(closed,2)):
            continue
        families+=1
        for a in closed:
            for b in closed:
                if not a<b:
                    continue
                cover=not any(a<c<b for c in closed)
                generated=[frozenset.intersection(*(c for c in closed if a|{x}<=c)) for x in b-a]
                require(cover==all(c==b for c in generated),'cover characterization')
                covers+=int(cover)
    require(families==61,'three-record closure family census')
    print('ER33 cover test. Closure families and covers:',families,covers)


def self_test():
    cover_test()
    R,L = '01101001','10010110'
    require(R.count("1")==L.count("1")==4 and all(a!=b for a,b in zip(R,L)), "r19 pair")
    x = dict(sites=list('abcdefgh'), rows=[['R',*R],['L',*L]])
    require(analyze(x)['NeedSites']==analyze(x)['IndSites']==1,"registered pair")
    require(analyze(dict(sites=['total'],rows=[['R','4'],['L','4']]))['NeedSites'] is None,
            "unregistered total")
    for patterns,k in [(('000','011','101','110'),2),(('000','100','010','001'),3)]:
        y = dict(sites=['s0','s1','s2'], rows=[[str(j),*p] for j,p in enumerate(patterns)],
                 distances=['1','2','3'])
        a=analyze(y)
        require(a['NeedSites']==a['IndSites']==k and a['ReadRad']==str(k), "same geometry")
        require(all(p[1:]+p[0] in patterns for p in patterns),"cyclic action")
    require(analyze(dict(sites=[],rows=[['known']]))['NeedSites']==0,"background only")
    # Site visibility under OR with two sites in one class
    q = lambda s: {i//2 for i in s}
    require(not (q({0})-q({1})) and q({0}-{1})=={0}, "overlap under coarse view")
    # Independent direct enumeration, with multiple histories per target allowed.
    words=list(product('01',repeat=3))
    order=(0,1,2)
    counts={}
    for target in product('01',repeat=len(words)):
        fixture=dict(rows=[[t,*w] for t,w in zip(target,words)],sites=list('abc'),distances=['3','2','1'])
        actual=analyze(fixture)
        costs=[]
        for s in subsets(order):
            groups={}
            for t,w in zip(target,words):
                groups.setdefault(tuple(w[i] for i in s),set()).add(t)
            if all(len(g)==1 for g in groups.values()):
                costs.append((len(s), max((3-i for i in s),default=0)))
        require(actual['NeedSites']==min(t[0] for t in costs),"minimum cardinality")
        require(actual['ReadRad']==str(min(t[1] for t in costs)),"minimum radius")
        require(actual['IndSites']==3,"full binary table")
        k=actual['NeedSites']
        counts[k]=counts.get(k,0)+1
    require(counts=={0:2,1:6,2:30,3:218},"count distribution")
    print("ER33 PASS. Registered complementary pair, OR quotient, two triangle models, all 256 three-site binary targets.", counts)
    print("Conditional readout tests only. No physical site count or universal decoder asserted.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('table',nargs='?',type=Path)
    arg = parser.parse_args()
    if arg.table:
        print(json.dumps(analyze(json.loads(arg.table.read_text(encoding='utf-8-sig'))), indent=2))
    else:
        self_test()
