"""ER189. Exhaustive finite and logical checks. No P1 generator or selection rule."""
import csv, io, json
from collections import Counter,defaultdict
from itertools import product,permutations,combinations
from pathlib import Path
from hashlib import sha256
BASE=Path(__file__).resolve().parent
C=range(1,7)
roles=('s','t','b0','b1')
edges=((0,1),(3,0),(2,1),(2,3)) # A, X, Y, B with their archived/conditional role orders
def sums(x):return tuple(x[i]+x[j] for i,j in edges)
def coarse(x):return tuple(n//2 for n in sums(x))
def flags(x):return tuple(n%2 for n in sums(x))
def compatible(x):
    a,z,y,b=coarse(x)
    return a==z==y
def ok(j):return j in C
def near(x,y):return all((i-j)%6 in (0,1,5) for i,j in zip(x,y))
def diff(x,y):return tuple(i for i in range(4) if x[i]!=y[i])
def sign(a,d):return 1 if (a+d)%2==0 else -1
def key(x):return ','.join(map(str,x))
def tab(name,data,write):
    stream=io.StringIO()
    csv.writer(stream,delimiter='\t',lineterminator='\n').writerows(data)
    payload=stream.getvalue().encode('utf8')
    path=BASE/name
    if write:path.write_bytes(payload)
    assert path.read_bytes()==payload,name
def source_states():
    with (BASE/'ER188_labels.tsv').open(encoding='utf8') as f:
        old={tuple(int(r[j]) for j in ['a_s','b_t','c_b0','d_b1']):r for r in csv.DictReader(f,delimiter='\t')}
    states={x for x in product(C,repeat=4) if compatible(x)}
    assert len(states)==121 and states==set(old)
    enabled={}
    for x in sorted(states):
        a,b,c,d=x
        z=[y for y in states if diff(x,y)==(0,) and near(x,y)]
        assert int(old[x]['k'])==coarse(x)[0]
        assert bool(z)==(old[x]['s_only_target_ab']!='-')
        if z:
            y,=z
            assert old[x]['s_only_target_ab']==key(y[:2]) and b==d
            assert y[0]==a+sign(a,d) and c in (a,y[0])
            enabled[x]=y
    assert len(enabled)==60
    print('PASS Reconstructed the ER188 label branch from all 1296 starts. All 121 records match and 60 permit an isolated s label change.')
    return states,enabled

def readtest(S,E,write):
    rows=[['a_s','b_t','c_b0','d_b1','k','B_floor','pA','pX','pY','pB','c_equals_a','s_eligible','earlier_t_distance_fixed_B']]
    known=defaultdict(set)
    domain=defaultdict(set)
    earlier=Counter()
    code=Counter()
    outputs=set()
    coarsened=Counter()
    for x in sorted(S):
        a,b,c,d=x
        k,_,_,kb=coarse(x)
        A,X,Y,B=flags(x)
        assert A^X^Y^B==0
        assert c-a==Y-A and b-d==A-X
        assert (c==a)==(X==B)==(Y==A)
        assert (kb!=k)==(c!=a and b!=d)
        f,g=int(b!=d),int(c!=a)
        code[f,g]+=1
        assert b==d+sign(a,d)*f and c==a+(-1)**f*sign(a,d)*g
        At=X^Y^B
        bt=2*k+At-a
        ct=2*k+Y-bt
        assert (bt,ct)==(b,c)
        outputs.add((d,a,Y,B))
        assert sum(x)//4==k and (coarse(x)[1]+coarse(x)[2])//2==k
        coarsened[(k+kb)//2-k]+=1
        if b!=d:
            assert c==k+kb+(1-b-d)//2
        domain[d,a].add(x)
        dist='-'
        if x in E:
            assert k==kb and b==d and B==Y
            known[(d,a,k,kb)].add(c==a)
            r=E[x][0]
            # All accessible prior labels at fixed c,d,k under single-role steps.
            explored={x}
            layer={x}
            dist=0
            while layer and not any(y[1]!=d for y in layer):
                layer={z for y in layer for z in S-explored if z[2:]==x[2:] and near(y,z) and len(diff(y,z))==1}
                explored|=layer
                dist+=1
            if not layer:dist='none'
            sig=sign(c,d)
            want=(1 if c==a else 2) if d+sig in C else 'none'
            assert dist==want,(x,dist,want)
            earlier[dist]+=1
            if dist!='none':
                p=(c,d+sig,c,d)
                assert p in layer
                assert (2*coarse(p)[2]+2*k+1-p[1]-b)==2*c
            # Pure observation check. The earlier partner need not occur dynamically.
            for m in C:
                K=(c+m)//2
                candidates={v for v in C if (v+m)//2==K and (v+d)//2==k}
                assert candidates==({c} if (m+d)%2 else {a,r})
                if (m+d)%2:assert c==K+k+(1-m-d)//2
        rows.append([*x,k,kb,A,X,Y,B,int(c==a),int(x in E),dist])
    assert len(known)==30 and all(v=={True,False} for v in known.values())
    assert Counter(map(len,domain.values()))=={4:20,3:10,2:5,1:1}
    assert len(outputs)==121 and code=={(0,0):36,(0,1):30,(1,0):30,(1,1):25}
    assert coarsened=={0:109,-1:12}
    assert earlier=={1:25,2:25,'none':10}
    tab('readout_cases.tsv',rows,write)
    print('PASS All 121 states recovered from ordered X and two mean parities. All 30 paired starts remain ambiguous under the two floor readings.')
    print('PASS Known-partner comparison, all 360 tests. With B labels fixed, 25+25 eligible starts have a contrasting t within one or two steps, 10 have none.')
    print('PASS Optional four-role average equals k in 121 cases. Recursion through A,B gives k in 109 cases, k minus one in 12.')

def validorders(x,y,S):
    good=[]
    for w in permutations(diff(x,y)):
        v=list(x)
        for j in w:
            v[j]=y[j]
            if tuple(v) not in S:break
        else:
            assert tuple(v)==y
            good.append(w)
    return set(good)
def localwords(x,y,w):
    # Project only incident label changes, with no inherited time or grouping tag.
    v=list(x)
    rec=[[] for _ in edges]
    for i in w:
        v[i]=y[i]
        for j,(r,t) in enumerate(edges):
            if i in (r,t):rec[j].append((v[r],v[t]))
    return tuple(tuple(w) for w in rec)
def connected(M,ed=edges):
    if not M:return False
    visited={min(M)}
    for _ in M:
        for i,j in ed:
            if {i,j}<=set(M) and visited&{i,j}:visited.update((i,j))
    return set(M)==visited
def outcomes(S,E,write):
    report=[['source_a_b_c_d','target_a_b_c_d','pattern','start_c_equals_a','Y_flip','B_flip','B_floor_still_k','at_most_one_slot_per_row','connected_changed_set','valid_corners','serial_label_orders']]
    count=Counter()
    variants=Counter()
    local=Counter()
    cases=Counter()
    masks=Counter()
    orders=0
    included=0
    allwords=set()
    keepY=keepB=0
    for x,solo in E.items():
        a,b,c,d=x
        k=coarse(x)[0]
        delta=sign(a,d)
        r=solo[0]
        candidates={y for y in S if y[0]==r and y[3]==d and near(x,y)}
        formula={(r,d,a,d),(r,d,r,d)}
        if d-delta in C:
            formula.add((r,d-delta,r,d))
            if c==r and r+delta in C:formula.add((r,d-delta,r+delta,d))
        assert candidates==formula and all(coarse(y)[0]==k for y in candidates)
        assert (a,b,a+r-c,d) in S # b0 alone
        assert (a,b,a+r-c,d)!=x
        assert all((s,d,z,d) in S for s,z in product((a,r),repeat=2))
        seen=set()
        for y in sorted(candidates):
            changed=diff(x,y)
            label='+'.join(roles[j] for j in changed)
            count[label]+=1
            keepY+=x[1:3]==y[1:3]
            keepB+=x[2:]==y[2:]
            assert (x[1:3]==y[1:3])==(y==solo)
            T,D=int(b!=y[1]),int(c!=y[2])
            dy,db=[m^n for m,n in zip(flags(x)[2:],flags(y)[2:])]
            assert (T,D)==(dy^db,db) and (dy,db) not in seen
            seen.add((dy,db))
            corners=sum(z in S for z in product(*(sorted({p,q}) for p,q in zip(x,y))))
            legal=validorders(x,y,S)
            if label=='s':
                assert corners==2 and legal=={(0,)}
            elif label=='s+b0':
                assert corners==4 and legal=={(0,2),(2,0)}
            elif label=='s+t':
                assert corners==3 and legal=={(0,1)} and c==r
            elif c==a:
                assert corners==5 and legal=={(0,2,1),(2,0,1)}
            else:
                assert corners==4 and legal=={(0,1,2)}
            assert len({localwords(x,y,w) for w in legal})==1
            variants[label,c==a]+=1
            orders+=len(legal)
            local[len(legal)]+=1
            assert any(w[0]==0 for w in legal)
            for w in legal:
                assert (x,w,y) not in allwords
                allwords.add((x,w,y))
            slot=all(len(set(changed)&set(e))<=1 for e in edges)
            conn=connected(changed)
            masks[slot,conn]+=1
            assert slot==(T==0) and conn==(label!='s+b0')
            assert (slot and conn)==(label=='s')
            extra=int(coarse(y)[3]==k)
            assert extra==int(not(T and D and c==r))
            included+=extra
            report.append([key(x),key(y),label,int(c==a),dy,db,extra,int(slot),int(conn),corners,
                           ' / '.join(' '.join(roles[i] for i in w) for w in sorted(legal))])
        cases[len(candidates)]+=1
    assert count=={'s':60,'s+b0':60,'s+t':25,'s+t+b0':45}
    assert variants['s+t+b0',True]==25 and variants['s+t+b0',False]==20
    assert cases=={2:10,3:30,4:20}
    assert keepY==60 and keepB==85
    assert included==170 and len(report)==191
    assert orders==275 and local=={1:105,2:85}
    assert masks=={(True,True):60,(False,True):70,(True,False):60}
    assert sum(w[0]==2 for _,w,_ in allwords)==85
    assert (1,3,2,3) in E
    assert {y for x,w,y in allwords if x==(1,3,2,3)}=={(2,3,2,3),(2,2,2,3),(2,3,1,3),(2,2,3,3)}
    tab('same_X_outcomes.tsv',report,write)
    print('PASS 190 same-X start/target pairs. s 60, s+b0 60, s+t 25, s+t+b0 45. Twenty starts permit all four. Requiring the optional B floor leaves 170.')
    print('PASS Exact unchanged Y label pair leaves 60. Exact unchanged B labels leave 85. There are 60 single-role b0 alternatives outside the same-X target family.')
    print('PASS 275 serial orders with one step per changed role. 85 pairs have two orders with identical local label lists. All 190 permit s first at label level.')
    print('PASS One slot per row leaves 120. Connectivity on changed roles leaves 130. Together they leave 60 s-only pairs, conditional on those extra assumptions.')


def verify_support():
    # Minimal connected carriers for the opposite roles s and b0. 4 denotes u.
    def minimal(ed):
        family={frozenset({0,2,*v}) for n in range(4) for v in combinations((1,3,4),n) if connected({0,2,*v},ed)}
        return {c-{0,2} for c in family if not any(a<c for a in family)}
    assert minimal(edges[:3])=={frozenset({1})}
    assert minimal(edges)=={frozenset({1}),frozenset({3})}
    assert minimal(edges+((0,4),(2,4)))=={frozenset({1}),frozenset({3}),frozenset({4})}
    # All nonempty changed sets and all lower graphs. Connected independent sets are singletons.
    total=0
    potential=list(combinations(range(4),2))
    for mask in product((0,1),repeat=6):
        ed=tuple(e for e,t in zip(potential,mask) if t)
        for n in range(1,5):
            for w in combinations(range(4),n):
                independent=all(not set(e)<=set(w) for e in ed)
                assert (independent and connected(w,ed))==(n==1)
                total+=1
    assert total==960
    # At a fixed fully matched separator, joint feasibility is Cartesian
    # exactly if independent choices can be recombined in both directions.
    for mask in product((False,True),repeat=4):
        allowed={p for p,m in zip(product((0,1),repeat=2),mask) if m}
        left={x for x,y in allowed}
        right={y for x,y in allowed}
        assert (allowed==set(product(left,right)))==all((x,v) in allowed for x,y in allowed for u,v in allowed)
    print('PASS Minimal connector cases. Checked 960 graph and changing-set pairs and all 16 binary compatibility relations for recombination.')
    u=(1,3,2,3)
    v=(1,3,1,3)
    w=(2,3,2,3)
    assert all(compatible(t) and coarse(t)==(2,2,2,2) for t in [u,v,w])
    assert diff(u,v)==(2,) and diff(u,w)==(0,)
    assert (u,v,u,w)[-1]==(u,w)[-1] and (u,v,u,w)!=(u,w)
    print('PASS Returning b0 excursion can have the same final labels as a direct s change.')

def check(write=False):
    packet=json.loads((BASE/'records/contact.json').read_text(encoding='utf8'))
    assert packet['input_B']['matrix']==[['N','E'],['E','N']]
    r8=json.loads((BASE/'records/R08_READOUT_CONTRACT.json').read_text(encoding='utf8'))
    assert set(r8['maps']['R3_full']['retains'])=={'ordered_source_images','chirality_profile','seam','witness','provenance'}
    assert sha256((BASE/'ER188_labels.tsv').read_bytes()).hexdigest()=='2bc9961a153ac9a9b97843db41701bbf03900f0bb7727bf1d2fa7fc1abb30026'
    S,E=source_states()
    readtest(S,E,write)
    outcomes(S,E,write)
    verify_support()
if __name__=='__main__':
    check()

