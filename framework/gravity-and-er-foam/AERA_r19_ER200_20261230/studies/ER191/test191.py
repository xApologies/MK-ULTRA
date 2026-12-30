"""Reproduce the finite comparisons in ER191. No operative P1 mask is selected."""
import csv, hashlib, io, sys
from itertools import product, permutations
from collections import Counter, defaultdict
from pathlib import Path
if not __debug__:raise ValueError('Run with assertions enabled')
D=Path(__file__).resolve().parent
S,T,C,U=range(4) # U in this script is the fourth slot, b1. The primitive mark is separate.
E=((S,T),(T,C),(S,U),(U,C))
arcs=tuple(e for i,j in E for e in [(i,j),(j,i)])
pairslots=((S,T),(U,S),(C,T),(C,U))
def read(f,sha):
    b=(D/f).read_bytes()
    assert hashlib.sha256(b).hexdigest()==sha
    return list(csv.DictReader(io.StringIO(b.decode()),delimiter='\t'))
def emit(f,h,rows,write):
    t=io.StringIO();w=csv.writer(t,delimiter='\t',lineterminator='\n')
    w.writerow(h.split());w.writerows(rows)
    b=t.getvalue().encode()
    if write:(D/f).write_bytes(b)
    else:assert (D/f).read_bytes()==b
def parse(x):return tuple(map(int,x.split(',')))
def show(x):return ','.join(map(str,x))
def pairs(x):return tuple((x[i],x[j]) for i,j in pairslots)
def qs(x):return tuple((a+b)//2 for a,b in pairs(x))
def first_controls(write):
    rows=read('ER189_outcomes.tsv','2743b0d817be5afa650992aff31abe03512b9ac34c610d13f1713f8fc359c300')
    prev=read('ER190_grouped_histories.tsv','f682bbcc8aba86cbc872bcd78d40b1a15e49cc86165dbbafb86c59b668dae2d5')
    assert (len(rows),len(prev))==(190,520)
    comp={(parse(z['source_a_b_c_d']),parse(z['target_a_b_c_d'])) for z in rows if z['pattern']=='s+b0'}
    regen=set()
    for a,b,c,d in product(range(1,7),repeat=4):
        x=(a,b,c,d)
        if len(set(qs(x)[:3]))!=1:continue
        for r in {a%6+1,(a-2)%6+1}:
            if len(set(qs((r,b,c,d))[:3]))!=1:continue
            for v in {c%6+1,(c-2)%6+1}:
                y=(r,b,v,d)
                if len(set(qs(y)[:3]))==1:regen.add((x,y))
    assert regen==comp and len(comp)==60
    traces=defaultdict(set)
    for row in prev:
        k=(parse(row['source']),parse(row['target']))
        if k in comp:traces[k].add(row['word'])
    assert set(traces)==comp and all(v=={'S|C','C|S','SC'} for v in traces.values())
    exch=[]; audit=[];tests=0
    for x,y in sorted(comp):
        a,b,c,d=x; r,_,v,_=y
        assert b==d and abs(r-a)==1 and {a,r}=={c,v}
        first=(r,d,c,d); other=(a,d,v,d)
        states=(x,first,other,y)
        assert len(set(q for st in states for q in qs(st)))==1
        for j,(u,w) in enumerate(zip(pairs(x),pairs(y))):
            assert [pairs(z)[j] for z in states]==([u,w,u,w] if j<2 else [u,u,w,w])
        # Arbitrary static local membership functions for the two attained values per pair.
        for bits in product((0,1),repeat=8):
            f={i:{p:s for p,s in zip([pairs(x)[i],pairs(y)[i]],bits[2*i:2*i+2])} for i in range(4)}
            tab=[all(f[j][v] for j,v in enumerate(pairs(z))) for z in states]
            assert (not(tab[0] and tab[3])) or all(tab)
            assert (tab[0] and tab[3])==(tab[1] and tab[2])
            tests+=1
        assert sum(first)!=sum(x) and sum(other)!=sum(x)
        assert (sum(y)==sum(x))==(c==r)
        assert (x[S]==x[C] and y[S]==y[C])==(c==a)
        if sum(x)==sum(y):exch.append((x,y))
        assert not (min(a,c)<d<max(a,c))
        audit.append((show(x),show(first),show(other),show(y),qs(x)[0],int(sum(x)==sum(y)),int(c==a)))
    assert len(exch)==30 and tests==15360
    print('PASS 60 SC pairs. All three descriptions checked in ER190. All four corners agree on the four rounded reads.')
    print('PASS 15360 static pair predicate assignments, no independent row test retains only the two diagonal corners.')
    print('PASS Fixed-connector balance allows 30 exchanges. Exact endpoint pairing selects the disjoint other 30. No strict intermediate ordinal.')
    emit('corners.tsv','initial S_first C_first final common_floor balance_holds exact_pairing_holds',audit,write)
    return exch
def defect(x):return abs(x[S]-x[C])+abs(x[T]-x[U])
def send(x,e):
    i,j=e
    if not x[i] or x[j]==7:return
    y=list(x);y[i]-=1;y[j]+=1
    return tuple(y)
def relay(x,y,edges):
    for e in edges:
        z=send(x,e)
        if z is None:continue
        for f in edges:
            if send(z,f)==y:yield e,z,f
def cut_reachable(src,dst,edges):
    hit={src}
    while True:
        h=hit|{v for u,v in edges if u in hit}
        if h==hit:return dst in hit
        hit=h
def grids(exchanges,write):
    old=read('ER190_relay_paths.tsv','9672d5c077df0f86c80fa776be58e83a29eda342badfbc841bac0ddf3a047a52')
    named={(parse(t['source']),parse(t['intermediate']),parse(t['target'])) for t in old}
    assert len(named)==len(old)==100
    seen=set(); visits=set(); masks=[]; sums=Counter(); keys=Counter()
    for x,y in exchanges:
        donor,recipient=(S,C) if x[S]>y[S] else (C,S)
        assert y[donor]==x[donor]-1 and y[recipient]==x[recipient]+1
        assert all(send(x,e)!=y for e in arcs)
        candidates=list(relay(x,y,arcs))
        assert len(candidates)==4
        for e,z,f in candidates:
            assert defect(x)==defect(y)==defect(z)==1
            assert z[S]==z[C] and abs(z[T]-z[U])==1
            assert send(y,f[::-1])==z and send(z,e[::-1])==x
            visits.add((x,z,y))
            if min(z)>0 and max(z)<7:seen.add((x,z,y))
        for bits in product((0,1),repeat=8):
            edges={e for e,b in zip(arcs,bits) if b}
            paths=[m for m in (T,U) if (donor,m) in edges and (m,recipient) in edges]
            assert cut_reachable(donor,recipient,edges)==bool(paths)
            # Direct enumeration of two actual directed transfers for this static mask.
            seq=list(relay(x,y,edges))
            assert len(seq)==2*len(paths)
            orders=lambda seq:''.join(ch for ch,v in [('S',S),('C',C)] if any(x[v]!=z[v] for e,z,f in seq)) or '-'
            white=orders(seq)
            six=[p for p in seq if (x,p[1],y) in named]
            small=orders(six)
            assert white==('SC' if paths else '-') and (small!='-')==bool(paths)
            sums[len(paths),len(seq),len(six)]+=1
            keys[small]+=1
            masks.append([show(x),show(y),''.join(str(i) for i in bits),len(paths),len(seq),white,len(six),small])
    assert named==seen and len(visits)==120
    assert sums=={(0,0,0):4320,(1,2,2):1920,(1,2,1):960,(2,4,4):320,(2,4,2):160}
    assert keys=={'SC':2240,'S':560,'C':560,'-':4320}
    assert len(masks)==7680
    print('PASS R16 grid. 120 shortest relays with both orders, 100 through the six named anchors. Constant candidate defect at each discrete cut.')
    print('PASS 7680 exchange and mask cases. 4320 without a corridor, 3360 with a corridor. Zero flow-feasible cases with no serial relay at these bounds.')
    print('PASS Named-anchor order sets.',sorted(keys.items()))
    emit('directed_masks.tsv','initial final mask corridors grid_routes grid_first anchor_routes anchor_first',masks,write)
def gate(write):
    rows=[]
    for f,g,j in product(range(4),range(4),range(2)):
        # 0 no first class, 1 first class but first completion fails,
        # 2 first completion exists and no full serial word, 3 full serial word.
        # j=1 is an independently available AND completable joint option in this control.
        count=int(f>0)+int(g>0)+j
        both=f<3 and g<3
        unique=bool(j and count==1)
        rows.append([f,g,j,int(both),count,int(unique)])
    assert sum(j and both for f,g,j,both,_,_ in rows)==9
    assert [(f,g,j) for f,g,j,_,_,ok in rows if ok]==[(0,0,1)]
    print('PASS Abstract first-class test. Nine status combinations with J and no full serial word, one with J as sole initial class. No physical counts.')
    emit('gate_logic.tsv','S_branch C_branch J_available_and_closable neither_full_serial initial_classes unique_J',rows,write)
def check(write=False):
    exch=first_controls(write)
    grids(exch,write)
    gate(write)
    print('Scope. No claim of a measured coefficient, actual P1 permission, witness chain, or physical selection.')
if __name__=='__main__':check(sys.argv[1:]==['--write'])
