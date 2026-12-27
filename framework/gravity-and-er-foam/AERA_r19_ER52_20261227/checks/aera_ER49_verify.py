#!/usr/bin/env python3
"""aera | ER49 | exact recovery controls, standard Python 3.10+
With no flags, run the included mathematical checks.
    python aera_ER49_verify.py --ordered ordered.json
    python aera_ER49_verify.py --pairing pairing.json

--ordered example
{"contacts":[1,1,2,3,0],"balances":[0,null,3,1,4,0]}
One possible contact per interval. Balances are the total on A corrected
for other exchange, including the initial and final values. Use null for a
missing interior balance. The test allows each missing balance to vary
independently over the rationals. A positive change means B to A.

--pairing example
{"changes":[3,1,-2,-2],"slots":[1,0,1,0],"allowed":[[0,1],[0,1],[2],[3]]}
Each row of allowed contains the zero-based occurrence indices that could
correspond to that change. Each slot must be used exactly once. Repeated
contact labels are allowed. Specify all and only the feasible pairings by
this rule. If other joint constraints apply, a displayed ambiguity needs
rechecking against them. Slot identity may be finer than contact identity.
All samples use 0,1,2,3 as contact labels. Use integers or rational strings
for amounts. Status 0 means all four totals uniquely determined, 1 means
ambiguous totals, 2 means invalid data or no feasible pairing. The event
and occurrence verdicts are separate fields. No integer quantization,
kinetic model, or claim of physical realizability is implied.
Sources: frozen r19 and Figure 6.8 at xApologies/MK-ULTRA commit
6acaca5811352b8b0cde277e6c9e309421794ed2. The four cross-links are the
ER43–46 comparison, not asserted to follow from the single-bead source.
"""
from fractions import Fraction as F
from itertools import permutations, product
from collections import deque
import argparse
import json

def require(value, msg):
    if not value:
        raise ValueError(msg)

def amount(x):
    require(type(x) in (str, int), 'amounts must be integers or rational strings')
    return F(x)

def labels(x):
    require(type(x) is list and all(type(i) is int and 0 <= i < 4 for i in x),
            'expected a list of contact labels 0 through 3')
    return x

def total(ids, changes):
    require(len(ids)==len(changes), 'length mismatch')
    t=[F(0)]*4
    for r,q in zip(ids,changes):
        t[r]+=q
    return tuple(t)

def strings(t):
    return [str(x) for x in t]

def ordered(obj):
    r=labels(obj['contacts'])
    v=obj['balances']
    require(type(v) is list and len(v)==len(r)+1, 'need one more balance than contacts')
    b=[None if x is None else amount(x) for x in v]
    require(b[0] is not None and b[-1] is not None, 'both endpoint balances required')
    switches=[j for j in range(1,len(r)) if r[j]!=r[j-1]]
    missing=[j for j in switches if b[j] is None]
    t=[F(0)]*4
    if r:
        t[r[-1]]+=b[-1]
        t[r[0]]-=b[0]
        for j in switches:
            if b[j] is not None:
                t[r[j-1]]+=b[j]
                t[r[j]]-=b[j]
    fixed=[True]*4
    groups=[{j} for j in range(4)]
    for j in missing:
        u,w=r[j-1],r[j]
        fixed[u]=fixed[w]=False
        hit=[g for g in groups if u in g or w in g]
        groups=[g for g in groups if g not in hit]+[set.union(*hit)]
    return dict(switch_boundaries=switches,missing_switches=missing,
                net_gain=str(b[-1]-b[0]),totals_unique=not missing,
                free_dimensions=4-len(groups),
                totals=[str(t[j]) if fixed[j] else None for j in range(4)],
                group_totals=[dict(contacts=sorted(g),amount=str(sum(t[i] for i in g)))
                              for g in sorted(groups,key=min)],
                interval_changes=[str(w-u) if u is not None and w is not None else None
                                  for u,w in zip(b,b[1:])])

def match(rows):
    # Augment an initially empty matching by a shortest alternating path.
    n=len(rows)
    slot=[None]*n
    owner=[None]*n
    for root in range(n):
        seen={}
        todo=deque([root])
        found=None
        while todo and found is None:
            i=todo.popleft()
            for j in rows[i]:
                if j in seen:
                    continue
                seen[j]=i
                if owner[j] is None:
                    found=j
                    break
                todo.append(owner[j])
        require(found is not None, 'no feasible matching')
        j=found
        while j is not None:
            i=seen[j]
            old=slot[i]
            slot[i]=j
            owner[j]=i
            j=old
    return slot, owner

def paths(g, root):
    # A rooted tree of shortest directed paths
    prev={root:None}
    todo=deque([root])
    while todo:
        i=todo.popleft()
        for j in g[i]:
            if j not in prev:
                prev[j]=i
                todo.append(j)
    return prev

def back(prev,i):
    seq=[]
    while i is not None:
        seq.append(i)
        i=prev[i]
    return seq

def cycles(walk):
    # Split a closed directed walk into simple cycles.
    stack=[]
    pos={}
    for x in walk:
        if x in pos:
            j=pos[x]
            yield stack[j:]+[x]
            while len(stack)>j+1:
                del pos[stack.pop()]
        else:
            pos[x]=len(stack)
            stack.append(x)
    require(len(stack)==1,'nonclosed cycle search')

def pairing(obj):
    s=labels(obj['slots'])
    n=len(s)
    rows=obj['allowed']
    require(type(rows) is list and len(rows)==n and type(obj['changes']) is list
            and len(obj['changes'])==n, 'one slot and one row per change')
    for row in rows:
        require(type(row) is list and all(type(j) is int and 0<=j<n for j in row)
                and len(row)==len(set(row)), 'invalid or repeated slot index')
    q=list(map(amount,obj['changes']))
    base,owner=match(rows)
    tag=[s[j] for j in base]
    ref=total(tag,q)
    g=[[owner[j] for j in row] for row in rows]
    rev=[[] for _ in rows]
    for i,row in enumerate(g):
        for j in row:
            rev[j].append(i)
    def add(u,i,j):
        v=list(u)
        v[tag[i]]-=q[i]
        v[tag[j]]+=q[i]
        return tuple(v)
    def witness(cyc):
        alt=base[:]
        for i,j in zip(cyc,cyc[1:]):
            alt[i]=base[j]
        require(sorted(alt)==list(range(n)) and all(j in rows[i] for i,j in enumerate(alt)),
                'failed matching replay')
        return alt
    fixed=[None]*n
    possible=[None]*n
    done=set()
    different=None
    diff_label=None
    for root in range(n):
        if root in done:
            continue
        f=paths(g,root)
        r=paths(rev,root)
        live=set(f)&set(r)
        done.update(live)
        potential={root:(F(0),)*4}
        for v,p in f.items():
            if v in live and v!=root:
                potential[v]=add(potential[p],p,v)
        for i in sorted(live):
            local=[j for j in g[i] if j in live]
            possible[i]=sorted(base[j] for j in local)
            lab={tag[j] for j in local}
            if len(lab)==1:
                fixed[i]=tag[i]
            elif diff_label is None:
                j=next(j for j in local if tag[i]!=tag[j])
                diff_label=witness([i]+back(paths(g,j),i)[::-1])
            if different is not None:
                continue
            for j in local:
                if add(potential[i],i,j)==potential[j]:
                    continue
                # The two walks have the same suffix and different cost,
                # so one contains a simple cycle with nonzero cost.
                for pre in (back(f,i)[::-1]+[j],back(f,j)[::-1]):
                    walk=pre+back(r,j)[1:]
                    for cyc in cycles(walk):
                        trial=witness(cyc)
                        if total([s[k] for k in trial],q)!=ref:
                            different=trial
                            break
                    if different is not None:
                        break
                require(different is not None,'missing nonzero cycle')
                break
    def describe(m):
        labs=[s[j] for j in m]
        return dict(slots=m,contacts=labs,totals=strings(total(labs,q)))
    out=dict(totals_unique=different is None,contact_sequence_unique=diff_label is None,
             occurrence_assignment_unique=all(len(x)==1 for x in possible),
             possible_slots=possible,fixed_contacts=fixed,
             totals=strings(ref) if different is None else None,
             net_gain=str(sum(q)))
    alt=different if different is not None else diff_label
    if alt is not None:
        out['witnesses']=[describe(base),describe(alt)]
    return out

def bead_checks():
    # The internal core is the unique triangle. Every shell symmetry
    # of the 9-cycle is dihedral, with a forced lift to the triangle.
    shell=range(9)
    anchors={0,2,4}
    internal={tuple(sorted((i,(i+1)%9))) for i in shell}
    internal.update([(0,9),(2,10),(4,11),(9,10),(10,11),(9,11)])
    from itertools import combinations
    triangles=[p for p in combinations(range(12),3)
               if all(uv in internal for uv in combinations(p,2))]
    require(triangles==[(9,10,11)],'core')
    sym=[]
    for k,d in product(shell,(-1,1)):
        p=[(k+d*i)%9 for i in shell]
        if {p[i] for i in anchors}!=anchors:
            continue
        p.extend(9+p[i]//2 for i in (0,2,4))
        require({tuple(sorted((p[i],p[j]))) for i,j in internal}==internal,'lift')
        sym.append(p)
    require(len(sym)==2,'bead group size')
    # Ordered (A site, B site) pairs
    links=((0,0),(2,2),(4,4),(1,3))
    def maps(kept,swap=False):
        group=[]
        for a,b in product(sym,repeat=2):
            image=[(b[j],a[i]) if swap else (a[i],b[j]) for i,j in kept]
            if set(image)==set(kept):
                group.append([kept.index(e) for e in image])
        return sorted(group)
    require(maps(links)==[[0,1,2,3]],'fixed bead roles')
    require(maps(links[:3])==[[0,1,2],[2,1,0]],'reflection without fourth contact')
    require(maps(links,True)==[[2,1,0,3]],'unanchored bead exchange')
    print('Bead symmetry checks passed. Full pattern rigid with fixed bead roles.')

def tests():
    bead_checks()
    import math
    dets=[]
    for order in permutations(range(4)):
        mat=[[int(order[j]==r)-int(order[j+1]==r) for j in range(3)] for r in (1,2,3)]
        det=sum((-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))*
                math.prod(mat[i][p[i]] for i in range(3)) for p in permutations(range(3)))
        dets.append(det)
    require(set(dets)=={-1,1},'switch determinant')
    print('All 24 four-contact orders have determinant +1 or -1.')
    count=0
    for n in range(1,6):
        for word in product(range(4),repeat=n):
            # Verify coefficient by coefficient, including both boundaries.
            for k in range(n+1):
                b=[int(i==k) for i in range(n+1)]
                direct=total(word,[y-x for x,y in zip(b,b[1:])])
                ans=ordered(dict(contacts=list(word),balances=b))
                require(ans['totals']==strings(direct),'summation by parts')
                if 0<k<n:
                    b[k]=None
                    partial=ordered(dict(contacts=list(word),balances=b))
                    require(partial['totals_unique']==(not any(direct)),'missing sample')
            count+=1
    print(count,'contact words, lengths 1 through 5. All balance coefficients and single omissions passed.')
    obj=dict(changes=[3,1,-2,-2],slots=[1,0,1,0],allowed=[[0,1],[0,1],[2],[3]])
    a=pairing(obj)
    require({p['totals'][1] for p in a['witnesses']}=={'1','-1'},'lost pairing')
    print('Same ordered changes, opposite contact totals:',a['witnesses'])
    require(pairing(dict(obj,changes=[2,2,-2,-2]))['totals_unique'],'equal exchange')
    cases=0
    broken=0
    n=3
    # Cross-check general cycle method by independent permutation enumeration.
    for mask in range(1<<(n*n)):
        rows=[[j for j in range(n) if mask>>(n*i+j)&1] for i in range(n)]
        ok=[p for p in permutations(range(n)) if all(x in rows[i] for i,x in enumerate(p))]
        if not ok:
            try:
                pairing(dict(allowed=rows,slots=[0,1,2],changes=[1,1,-2]))
            except ValueError as e:
                require(str(e)=='no feasible matching','unexpected error')
            else:
                raise ValueError('infeasible model accepted')
            broken+=1
            continue
        for slots in ([0,1,2],[0,1,0],[0,0,0]):
            words={tuple(slots[j] for j in p) for p in ok}
            for q in ((1,-1,0),(1,1,-2),(1,1,1),(0,0,0),(3,-1,-2)):
                got=pairing(dict(allowed=rows,slots=slots,changes=list(q)))
                sums={total(w,q) for w in words}
                require(got['occurrence_assignment_unique']==(len(ok)==1),'matching uniqueness')
                require(got['possible_slots']==[sorted({p[i] for p in ok}) for i in range(n)],'slot sets')
                require(got['contact_sequence_unique']==(len(words)==1),'word uniqueness')
                require(got['totals_unique']==(len(sums)==1),'amount uniqueness')
                if len(sums)>1:
                    first,second=got['witnesses']
                    require(first['totals']!=second['totals'],'total witness')
                cases+=1
    print('All 512 three-by-three compatibility patterns checked.',broken,'infeasible,',
          cases,'feasible labeled cases tested against enumeration.')
    print('PASS. These are mathematical controls. No physical inheritance law was assumed.')

def main():
    p=argparse.ArgumentParser(description='ER49 recovery checks. See file header for input conventions.')
    g=p.add_mutually_exclusive_group()
    g.add_argument('--ordered',metavar='FILE')
    g.add_argument('--pairing',metavar='FILE')
    args=p.parse_args()
    if args.ordered is None and args.pairing is None:
        tests()
        return
    try:
        with open(args.ordered or args.pairing,encoding='utf-8') as f:
            obj=json.load(f)
        res=(ordered if args.ordered is not None else pairing)(obj)
    except (KeyError,ValueError,TypeError,ZeroDivisionError,OSError) as exc:
        p.error(str(exc))
    print(json.dumps(res,indent=2))
    if not res['totals_unique']:
        raise SystemExit(1)

if __name__=='__main__':
    main()
