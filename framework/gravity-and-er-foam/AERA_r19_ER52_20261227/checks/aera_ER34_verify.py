"""ER34 companion. Python 3.10+, standard library. No internet or file writes.

Run without arguments for exact finite checks. Optional arguments
  --graph FILE     check the original ER33 checks/figure_6_8.json by SHA-256
  --histories FILE compute recovery properties for an already validated JSON
                   list of triples [source reading, receiver reading, required
                   identity class]. Every item is a nonempty string. Each row
                   is a complete alternative. Include all admissible alternatives
                   in one fixed comparison context. Use opaque labels for the
                   observations visible on each side. Keep hidden identifiers
                   out of the readings. Equal labels mean equivalent data.

This is a finite logical check. Completeness, provenance, actual generator
localization, identity evidence and authorization of decoders are inputs.
It supplies no new r19 assignment, fitted rate, bridge selection or gravity law.

Reference snapshot xApologies/MK-ULTRA @ 6acaca5811352b8b0cde277e6c9e309421794ed2
  framework/aera/r19/edition/chapters/0032-C17.md (32.87), (32.93), (32.116)
  framework/aera/r19/edition/chapters/0010-Transduction.md (10.18)
  framework/aera/r19/edition/chapters/0006-Mass.md Fig. 6.8
  framework/gravity-and-er-foam/AERA_r19_ER33_20261227/checks/figure_6_8.json
"""
import argparse
from collections import defaultdict
from hashlib import sha256
from itertools import permutations, product
import json
from pathlib import Path

GRAPH_SHA = "057e7762f9e7da3b11922ca0d3950a7c873f3d1b63593e6b32dc4bf5a78fcb04"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def observed(rows):
    """Bipartite graph on whole readings. Preserve parallel edges and both tags."""
    require(len(rows) > 0, "No admissible history supplied. No recovery conclusion.")
    adj, by_label = defaultdict(set), defaultdict(set)
    sides = [defaultdict(set) for k in (0, 1)]
    for i,j,g in rows:
        u,v = (0,i),(1,j)
        adj[u].add(v)
        adj[v].add(u)
        by_label[i,j].add(g)
        sides[0][i].add(g)
        sides[1][j].add(g)
    seen = set()
    groups = []
    for root in adj:
        if root in seen:
            continue
        part = {root}
        todo = [root]
        while todo:
            for q in adj[todo.pop()]:
                if q not in part:
                    todo.append(q)
                    part.add(q)
        seen.update(part)
        labels = set().union(*(sides[k][v] for k,v in part))
        groups.append(dict(sender=sorted(x for k,x in part if k==0),
                           receiver=sorted(x for k,x in part if k==1),
                           targets=sorted(labels)))
    left,right = [all(len(s)==1 for s in t.values()) for t in sides]
    pair = all(len(s)==1 for s in by_label.values())
    common = all(len(c['targets'])==1 for c in groups)
    require(common==(left and right), "component criterion failed")
    return dict(sender_alone=left, receiver_alone=right, joint=pair,
                both_independently=common, common_classes=groups)


def push(field, destinations, maps):
    """Exact equality in a common target. Do not assign unattained values."""
    require(len(field)==len(destinations)==len(maps), "mismatched field domain")
    out = {}
    for x,y in enumerate(destinations):
        z = maps[x][field[x]]
        if y in out and out[y]!=z:
            return None
        out[y]=z
    return out


def check_fields():
    words = list(product(range(2),repeat=3))
    maps = list(product(range(2),repeat=2))
    total=valid=tests=0
    for route in product(range(2),repeat=3):
        for tr in product(maps,repeat=3):
            accepted=[]
            for w in words:
                total+=1
                y=push(w,route,tr)
                # Independent existence and uniqueness check on reached labels.
                pts=sorted(set(route))
                solutions=[]
                for u in product(range(2),repeat=len(pts)):
                    d=dict(zip(pts,u))
                    if all(d[route[k]]==tr[k][w[k]] for k in range(3)):
                        solutions.append(d)
                require(solutions==([] if y is None else [y]),"field descent")
                if y is not None:
                    valid+=1
                    accepted.append((w,y))
            for (v,a),(w,b) in product(accepted,repeat=2):
                tests+=1
                ds={k for k in range(3) if v[k]!=w[k]}
                dt={j for j in a if a[j]!=b[j]}
                visible={route[k] for k in ds if tr[k][v[k]]!=tr[k][w[k]]}
                require(dt==visible and dt<={route[k] for k in ds},"distinction support")
                if all(len(set(m))==2 for m in tr):
                    require(dt=={route[k] for k in ds},"lossless transfer")
    print("Field trials, compatible fields, ordered compatible comparisons:",total,valid,tests)


def graph_check(path):
    anchors={0,2,4}
    # The dihedral group exhausts the isometries of the labeled incidence
    # cycle when freedoms are relabelings preserving the role of each edge.
    perms=[tuple((d*x+b)%9 for x in range(9)) for d in (1,-1) for b in range(9)]
    perms=[p for p in perms if {p[k] for k in anchors}==anchors]
    ident=tuple(range(9))
    flip=tuple((4-k)%9 for k in range(9))
    require(set(perms)=={ident,flip},"shell matches")
    if path:
        raw=path.read_bytes()
        require(sha256(raw).hexdigest()==GRAPH_SHA,"Unexpected ER33 graph checksum")
        g=json.loads(raw.decode("utf-8"))
        expected=set()
        for k in range(9):
            expected.add((frozenset(("s"+str(k),"s"+str((k+1)%9))),"shell"))
        for k in anchors:
            expected.add((frozenset(("s"+str(k),"c"+str(k))),"attach"))
        for a,b in ((0,2),(2,4),(0,4)):
            expected.add((frozenset(("c"+str(a),"c"+str(b))),"core"))
        require(len(g['edges'])==15 and
                {(frozenset((u,v)),c) for u,v,c in g['edges']}==expected,"graph incidence")
        require({tuple(int(s['s'+str(k)][1:]) for k in range(9)) for s in g['sym']}==set(perms),
                "stored matchings")
        print("Original ER33 graph identity, edges and symmetries passed.")
    def move(mask,p):
        return sum(1<<p[k] for k in range(9) if mask&(1<<k))
    def connected(mask):
        vertices={k for k in range(9) if mask&(1<<k)}
        reached={min(vertices)}
        while True:
            new=reached|{(k+i)%9 for k in reached for i in (-1,1) if (k+i)%9 in vertices}
            if new==reached:
                return new==vertices
            reached=new
    fixed=[]
    for s in range(1,512):
        if move(s,flip)==s:
            fixed.append(s)
            require((s.bit_count()%2)==((s>>2)&1),"fixed support parity")
    require(len(fixed)==31,"fixed supports")
    arcs=[m for m in fixed if connected(m)]
    require(sorted(m.bit_count() for m in arcs)==list(range(1,10)),"connected fixed supports")
    require([m for m in fixed if m.bit_count()==1]==[1<<2],"fixed singleton")
    # The target of this auxiliary test is the original mask, not a generator's
    # identity. Only the mask is observable. Both registrations are eligible.
    rows=[(s,move(s,p),s) for s in range(1,512) for p in perms]
    rec=observed(rows)
    require(len(rec['common_classes'])==271 and not rec['receiver_alone'],"mask ambiguity")
    require(all(set(c['sender'])==set(c['receiver'])=={c['sender'][0],move(c['sender'][0],flip)}
                for c in rec['common_classes']),"orbit agreement")
    print("Shell maps 2. Nonempty masks 511. Fixed 31. Ambiguous 480. Orbits 271.")
    print("Connected fixed masks:",{m.bit_count():[k for k in range(9) if m&(1<<k)] for m in arcs})


def check_identity():
    # The same observation pair may occur with different identity witnesses.
    triples=list(product((0,1),repeat=3))
    count=0
    for mask in range(1,1<<len(triples)):
        rows=[x for k,x in enumerate(triples) if (mask>>k)&1]
        a=observed(rows)
        for cols,out in [((0,),"sender_alone"),((1,),"receiver_alone"),((0,1),"joint")]:
            # Direct enumeration of binary decoders on all possible inputs.
            ok=any(all(dec[tuple(r[i] for i in cols)]==r[2] for r in rows)
                 for dec in (dict(zip(product((0,1),repeat=len(cols)),values))
                    for values in product((0,1),repeat=2**len(cols))))
            require(a[out]==ok,"decoder discrepancy")
        count+=1
    p=observed([(x,y,int(x!=y)) for x,y in product(range(2),repeat=2)])
    require(p['joint'] and not (p['sender_alone'] or p['receiver_alone']),"joint example")
    print("Nonempty binary history relations compared with direct decoding:",count)


def check_routes():
    paths=list(permutations(range(3)))
    count=0
    for p,q in product(paths,repeat=2):
        for seed in range(3):
            require((p[seed]==q[seed])==(q.index(p[seed])==seed),"relative action")
            count+=1
    print("Reversible path comparisons on three labels:",count)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--graph',type=Path)
    ap.add_argument('--histories',type=Path)
    args=ap.parse_args()
    if args.histories:
        rows=json.loads(args.histories.read_text(encoding="utf-8-sig"))
        require(isinstance(rows,list) and all(isinstance(r,list) and len(r)==3 and
                all(isinstance(v,str) and v for v in r) for r in rows),"Need triples of strings")
        print(json.dumps(observed(rows),indent=2))
    else:
        check_fields()
        check_identity()
        check_routes()
        graph_check(args.graph)
        print("PASS. Conditional finite deductions only. No physical footprint or rate assigned.")
