"""Exact finite descent, monotone collapse, and a pre-firing order witness."""
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
import csv,io,runpy,contextlib,sys
if not __debug__:raise SystemExit('Assertions required')
root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path(str(root/'clock/check_clock.py'))
W=g['all_words']
zero=(F(0),)*6
@cache
def observer(series):
    if not series:return zero,zero
    J,H=observer(series[:-1])
    J=tuple((81*j+10*y)/100 for j,y in zip(J,series[-1]))
    V=[(11+89*h)/100 for h in H]
    Z=[j+v for j,v in zip(J,V)]
    K=[(1+z/max(Z))/2 for z in Z]
    H=tuple((603*v+297*k)/1000 for v,k in zip(V,K))
    return J,H

def record(word):
    q='012012'; values=[];paid='';silent=[];phases=[]
    for y in word:
        r=g['rows'][q,y]
        i=int(y);q=g['advance'](q,i);phases.append(q)
        c=list(map(int,r['stocks_before'].split()));t=int(r['debit'])
        c[i]-=t;c[i-1]+=t
        gross=[c[k]+c[(k+1)%6] for k in range(6)]
        values.append(tuple(F(x,max(gross)) for x in gross))
        if t:paid+=y
        else:silent.append(len(values)-1)
    return paid,silent,values,phases

def common(A):
    # Connect two paid traces iff they share an identical H value. Take the closure.
    fibers=defaultdict(set)
    for k,vs in A.items():
        for val in vs:fibers[val].add(k)
    groups={p:{p} for p in A}
    for payset in fibers.values():
        full=set.union(*(groups[k] for k in payset))
        for k in full:groups[k]=full
    # A monotone read must also identify intersecting intervals.
    blocks=[]
    for lo,hi,k in sorted((min(v),max(v),k) for k,v in A.items()):
        if not blocks or lo>blocks[-1][1]:blocks.append([lo,hi,[k]])
        else:
            blocks[-1][1]=max(blocks[-1][1],hi)
            blocks[-1][2].append(k)
    return (len(fibers),{p:tuple(sorted(gp)) for p,gp in groups.items()},
            {p:j for j,(_,_,ks) in enumerate(blocks,1) for p in ks})

def isotone(A,sign):
    # For an output constant per paid word, u -> v forces f(u) <= f(v).
    ranks={x:i for i,x in enumerate(sorted({v for pts in A.values() for xy in pts for v in xy}))}
    values={k:[(ranks[a],sign*ranks[b]) for a,b in pts] for k,pts in A.items()}
    reach={k:{m for m,ys in values.items() if any(a<=c and b<=d for a,b in xs for c,d in ys)}
           for k,xs in values.items()}
    for k in A:
        for m in A:
            if k in reach[m]:reach[m].update(reach[k])
    blocks={tuple(sorted(m for m in A if m in reach[k] and k in reach[m])) for k in A}
    return sorted(map(len,blocks)),any(len({m[0] for m in block})>1 for block in blocks)
    
def sets(cut):
    allm,full,paid,K=(defaultdict(set) for _ in range(4))
    reversal=set()
    slots=[(j,) for j in range(6)]+[(5,0),(5,4),(0,4),(2,5)]
    bins={(indices,mode):defaultdict(set) for indices in slots for mode in ('all','optional')}
    for w,data in W.items():
        trace,sil,X,phases=record(w[:cut])
        assert len(trace)==(4 if cut==6 else 8)
        K[trace].add(data[cut-1][1][5])
        sign=1 if w[0]=='1' else -1
        assert w[0] in '14' and sign==1-2*int(w.index('4')<w.index('1'))
        assert sign*(X[0][5]-X[0][2])>0
        assert all(sign*(e[5]-e[2])>=0 for e in X[:6])
        assert sign*(data[5][2][5]-data[5][2][2])>0
        for mask in product((0,1),repeat=len(sil)):
            active=[True]*cut
            for pos,bit in zip(sil,mask):active[pos]=bit
            H=observer(tuple(t for t,k in zip(X,active) if k))[1]
            allm[trace].add(H[5])
            for j in slots:
                item=tuple(H[i] for i in j)
                bins[j,'optional'][trace].add(item)
                if all(mask):bins[j,'all'][trace].add(item)
            if all(mask):
                assert H==tuple(data[cut-1][2])
                full[trace].add(H[5])
            if not any(mask):paid[trace].add(H[5])
            if cut==6:assert sign*(H[5]-H[2])>0
            if sign*(H[5]-H[2])<0:reversal.add(w)
    assert all(len(v)==1 for v in paid.values())
    if cut>6:assert reversal
    for (j,mode),A in bins.items():
        v,c,b=common(A)
        nc=len(set(c.values()))
        results.append([str(cut),''.join(map(str,j)),mode,str(v),str(nc),str(len(set(b.values()))) if len(j)==1 else ''])
        if j in ((5,0),(5,4)):
            assert nc==len(A)
            # An exact decoder on the attained pairs. Repeated outputs must carry one paid trace.
            index={}
            for k,vs in A.items():
                for point in vs:
                    assert index.setdefault(point,k)==k
            for sign in (1,-1):
                sizes,mixed=isotone(A,sign)
                if cut>=11 and mode=='optional':assert sizes==[36] and mixed
                print('monotone blocks',cut,j,mode,sign,sizes,'different first donors forced equal',mixed)
        if j==(0,) and mode=='all' and cut==11:assert nc==36
        if len(j)==1 and mode=='optional' and cut==11:assert nc<36
    return full,paid,allm,K

def decode(table,observed):
    # Exact on the attained values, no interpolation or nearest-neighbor rule.
    labels={s[0] for s,xs in table.items() if observed in xs}
    if len(labels)!=1:raise ValueError('Reading missing or first donor ambiguous')
    return next(iter(labels))

def test_decoding(A,cut):
    byval=sorted({(v,p[0]) for p,vals in A.items() for v in vals})
    gap=min(v2-v1 for (v1,k1),(v2,k2) in zip(byval,byval[1:]) if k1!=k2)
    lo,hi={6:(688,689),11:(155,156),12:(86,87)}[cut]
    scale=10**6 if cut==6 else 10**9
    assert F(lo,scale)<gap<F(hi,scale)
    for key,val in byval:assert decode(A,key)==val
    print('PASS exact separation of first donors at',cut,'gap strictly between',lo,'and',hi,'over',scale)

targets={6:[(6,4,3),(10,4,1),(16,4,1),(6,4,3)],
         11:[(116,32,3),(150,32,1),(448,30,1),(86,19,1)],
         12:[(120,32,3),(154,32,1),(747,30,1),(89,19,1)]}
grid=[['cut','reading','paid_word','attained_values','equal_label_members','ordered_block']]
results=[['cut','slots','sampling','distinct_readings','common_paid_classes','monotone_scalar_classes']]
memo={}
for n in (6,11,12):
    original,paid,optional,K=sets(n)
    test_decoding(optional,n)
    both={k:original[k]|paid[k] for k in paid}
    for label,A,expected in zip(['all_marks_H','all_or_paid_H','optional_silent_H','all_marks_K'],
                               [original,both,optional,K],targets[n]):
        val,groups,blocks=common(A)
        counts=(val,len(set(groups.values())),len(set(blocks.values())))
        assert counts==expected,(n,label,counts)
        if label!='all_marks_K':
            assert all(len({s[0] for s in g})==1 for g in groups.values())
        elif n!=6:
            assert any(len({s[0] for s in g})==2 for g in groups.values())
        if n==11 and label=='all_marks_H':assert sorted(Counter(blocks.values()).values())==[2,4,30]
        if n==11 and label=='all_marks_H':
            assert {c for c in groups.values() if len(c)>1}=={
            (a+'03'+b,a+'30'+b) for a in ('14','41') for b in ('2154','5421')}
        print('PASS cut',n,label,'distinct values, exact common classes, monotone classes',counts)
        for k in sorted(A):
            grid.append([str(n),label,k,str(len(A[k])),' '.join(groups[k]),str(blocks[k])])
    memo[n]=optional
assert all(memo[11][key]<=memo[12][key] for key in memo[11])
x,y='140325254103','410325254103'
assert record(x)[3][1:]==record(y)[3][1:]
assert record(x)[2][1:]==record(y)[2][1:]
for n in [6,11,12]:
    assert W[x][n-1][2][5]>W[y][n-1][2][5]
    assert W[x][n-1][2][5]>W[x][n-1][2][2] and W[y][n-1][2][5]<W[y][n-1][2][2]
assert W['104325210543'][10][1][5]==W['410325210543'][10][1][5]==1
for n in (6,11,12):
    # Independent-chain permutations connect every synchronized word when ignored.
    assert len({record(w[:n])[0] for w in W})==(6 if n==6 else 36)
# Verify the field inverse simultaneously at the two opposite strong contacts.
with (root/'input/joint_history.csv').open() as f:
    X={(int(r['n']),int(r['j'])):int(r['H_over_h']) for r in csv.DictReader(f)}
for j in (2,5):
    i=(j+1)%6
    for n in (2,8,14):
        assert X[n,j]-X[n,i]==3 and X[n,i]==X[n,(i+1)%6]
        assert X[n-1,i]+X[n+1,i]-2*X[n,i]==1
print('PASS equal normalized D2 reference outputs on opposite contacts at cuts 2, 8, 14.')
path=Path(__file__).with_name('classes.csv')
if __name__=='__main__' and sys.argv[1:]==['--export'] and not path.exists():
    with path.open('x',newline='',encoding='utf8') as f:csv.writer(f).writerows(grid)
with path.open(encoding='utf8',newline='') as f:assert list(csv.reader(f))==grid
print('PASS',len(grid)-1,'class records. Scope is the saved projection.')


detail=path.with_name('support.csv')
if __name__=='__main__' and sys.argv[1:]==['--export'] and not detail.exists():
    with detail.open('x',newline='',encoding='utf8') as f:csv.writer(f).writerows(results)
with detail.open(encoding='utf8',newline='') as f:assert list(csv.reader(f))==results
print('PASS all 60 support rows and exact neighboring pair decoders.')
