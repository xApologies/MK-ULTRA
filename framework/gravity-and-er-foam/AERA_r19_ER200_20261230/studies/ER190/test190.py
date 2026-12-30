"""ER190 finite information tests. No selection, generator, weight or physical clock.
Use verify.py for read-only replay. This file also regenerates the TSVs with --write.
"""
import csv, io, sys, hashlib
from pathlib import Path
from itertools import permutations, product, combinations
from collections import Counter, defaultdict
from functools import lru_cache
from math import factorial
root=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Enable assertions.')
S,T,C,D=range(4)
labels='STCD'
E={'A':(S,T),'X':(D,S),'Y':(C,T),'B':(C,D)}
def flat(x):return ','.join(map(str,x))
def digits(x):return tuple(map(int,x.split(',')))
def table(path,header,rows,write):
    f=io.StringIO()
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow(header.split())
    writer.writerows(rows)
    p=root/path
    data=f.getvalue().encode()
    if write:p.write_bytes(data)
    else:assert p.read_bytes()==data, path
def pair(x,e):return tuple(x[i] for i in E[e])
def ok(x,edges='AXY'):return len({sum(pair(x,e))//2 for e in edges})==1
def steps(x):return sorted({x,(x%6)+1,(x-2)%6+1})
def source():
    p=root/'ER189_outcomes.tsv'
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='2743b0d817be5afa650992aff31abe03512b9ac34c610d13f1713f8fc359c300'
    rows=list(csv.DictReader(io.StringIO(p.read_text()),delimiter='\t'))
    inputs={(digits(r['source_a_b_c_d']),digits(r['target_a_b_c_d'])):r for r in rows}
    eligible=set()
    result=set()
    good=[x for x in product(range(1,7),repeat=4) if ok(x)]
    for x in good:
        a,b,c,d=x
        for r in steps(a):
            if a==r or not ok((r,b,c,d)):continue
            eligible.add(x)
            assert b==d and c in (a,r) and r-a==(-1)**(a+d)
            for v,w in product(steps(b),steps(c)):
                y=(r,v,w,d)
                if ok(y):result.add((x,y))
    assert len(good)==121 and len(eligible)==60 and len(result)==len(rows)==190 and set(inputs)==result
    print('PASS ER189. Rebuilt 121 assignments, 60 sources, 190 start and target pairs.')
    return inputs
def generate(x,y):
    changes=[i for i in range(4) if x[i]!=y[i]]
    for n in range(1,len(changes)+1):
        for word in product(range(1,n+1),repeat=len(changes)):
            if len(set(word))!=n:continue
            p=[0]*4
            for v,j in zip(changes,word):p[v]=j
            cuts=[tuple(y[i] if p[i] and p[i]<=j else x[i] for i in range(4)) for j in range(n+1)]
            # Independently derived precedence implications in the five families.
            simple=(not p[T] or p[S]<=p[T]) and (not p[T] or not p[C] or
                       (p[C]<=p[T] if x[C]==x[S] else p[T]<=p[C]))
            assert simple==all(map(ok,cuts))
            if simple:yield tuple(p),cuts
def cmp(a,b):return '.' if not a or not b else '<' if a<b else '>' if a>b else '='
def trace(cuts,e):
    r=[pair(x,e) for x in cuts]
    return tuple((i,v) for i,v in enumerate(r[1:],1) if v!=r[i-1])
def slot(trace_e,x,e,v):
    j=E[e].index(v)
    vals=[(0,pair(x,e))]+list(trace_e)
    hits=[i for (_,a),(i,b) in zip(vals,vals[1:]) if a[j]!=b[j]]
    assert len(hits)<=1
    return hits[0] if hits else 0
def join(traces,rows):
    # Recover roles changing in each nonempty parent block, from a cover only.
    m=defaultdict(set)
    for e in rows:
        last=traces[e][0][1]
        for i,v in traces[e][1:]:
            for a,b,role in zip(last,v,E[e]):
                if a!=b:m[i].add(role)
            last=v
    return '|'.join(''.join(labels[i] for i in sorted(m[j])) for j in sorted(m))
def check_order(inputs,write):
    counters=defaultdict(Counter)
    output=[];family=Counter(); refins=Counter(); latest=Counter()
    for (x,y),r in sorted(inputs.items()):
        active=tuple(i for i in range(4) if x[i]!=y[i])
        cases=list(generate(x,y))
        serial={tuple(sorted(active,key=p.__getitem__)) for p,cuts in cases if len(cuts)-1==len(active)}
        prev={' '.join(('s','t','b0','b1')[i] for i in order) for order in serial}
        assert prev==set(r['serial_label_orders'].split(' / '))
        for p,cuts in cases:
            n=len(cuts)-1
            w='|'.join(''.join(labels[i] for i in active if p[i]==j) for j in range(1,n+1))
            family[r['pattern']+(r['start_c_equals_a'] if len(active)==3 else ''),w]+=1
            refinements=sorted(''.join(labels[i] for i in seq) for seq in serial if
                                [p[i] for i in seq]==sorted(p[i] for i in seq))
            assert refinements
            refins[len(refinements)]+=1
            z={e:trace(cuts,e) for e in E}
            for e in E:
                for role in E[e]:assert slot(z[e],x,e,role)==p[role]
            trace_0={e:((0,pair(x,e)),)+z[e] for e in E}
            for cover in ['AY','XY','AB']:assert join(trace_0,cover)==w
            last={e:z[e][-1][0] if z[e] else 0 for e in E}
            origin=cmp(slot(z['A'],x,'A',S),slot(z['Y'],x,'Y',C))
            assert origin==cmp(slot(z['X'],x,'X',S),slot(z['B'],x,'B',C))==cmp(p[S],p[C])
            # Separated local views hold actual pair changes but omit absolute ordinals.
            view=tuple(tuple(v for i,v in z[e]) for e in E)
            last_t=cmp(last['A'],last['Y']) if p[C] else '.'
            last_d=cmp(last['X'],last['B']) if p[C] else '.'
            assert last_d==origin
            latest[origin,last_t]+=1
            for key,v in [('lists',None),('count',n),('equal',origin=='='),('last_t',last_t),
                          ('last_b1',last_d),('matched',origin)]:
                counters[key][x,y,view,v]+=1
            output.append([flat(x),flat(y),w,n,*(p[:3]),origin,last_t,last_d,
                           *(' '.join(flat(v) for _,v in z[e]) or '-' for e in E),','.join(refinements)])
    expect={'s':(60,['S']),'s+b0':(60,['SC','S|C','C|S']),'s+t':(25,['ST','S|T']),
            's+t+b01':(25,['STC','SC|T','S|TC','C|ST','S|C|T','C|S|T']),
            's+t+b00':(20,['STC','ST|C','S|TC','S|T|C'])}
    assert family=={(k,w):n for k,(n,words) in expect.items() for w in words}
    assert sum(n for (k,w),n in family.items() if all(len(v)==1 for v in w.split('|')))==275
    assert len(output)==520 and refins=={1:410,2:110}
    print('PASS 520 grouped descriptions including 275 serial. One serial refinement for 410 and two for 110.')
    target={'lists':{1:265,3:85},'equal':{1:350,2:85},'count':{1:350,2:85},
            'last_t':{1:445,3:25},'last_b1':{1:520},'matched':{1:520}}
    for k,d in counters.items():
        assert Counter(d.values())==target[k];print('PASS',k,len(d),'views. Multiplicity counts',sorted(target[k].items()))
    assert latest=={('.','.'):110,('=','='):130,('<','<'):100,('>','>'):60,('<','='):70,('>','='):50}
    print('PASS 410 descriptions move S and C. Latest A,Y positions match in 250, including 120 with distinct S,C positions.')
    print('PASS Parent-aligned AY, XY and AB each recover all blocks by changed slots.')
    table('grouped_histories.tsv','source target word blocks jS jT jC matched_SC latest_AY latest_XB A X Y B serial_refinements',output,write)
def move(x):
    # Independent comparison, R16 transfers on the conditional square. Exact units of 1/7.
    for v,w in E.values():
        for u,z in [(v,w),(w,v)]:
            for m in range(1,min(x[u]-1,6-x[z])+1):
                a=list(x);a[u]-=m;a[z]+=m
                yield tuple(a)
def white(inputs,write):
    total=Counter(); paths=Counter(); short=[]; coord=[]
    for (x,y),r in sorted(inputs.items()):
        pattern=r['pattern']
        total[pattern,sum(x)==sum(y)]+=1
        if sum(x)!=sum(y):continue
        if pattern=='s+t':
            assert y in set(move(x));continue
        assert pattern=='s+b0' and x[C]==y[S] and y[C]==x[S] and y not in set(move(x))
        a,b,c,d=x;delta=c-a
        expected=set()
        for v,first in product([T,D],[S,C]):
            j=list(x);j[first]=y[first];j[v]+=x[first]-y[first]
            if 1<=j[v]<=6:expected.add(tuple(j))
        through=set(move(x))&set(move(y))
        assert through==expected
        for z in sorted(through):
            assert all(ok(v,'AXYB') for v in (x,z,y))
            assert sum(x)==sum(z)==sum(y)
            mid='t' if z[T]!=x[T] else 'b1'
            first='S' if z[S]!=x[S] else 'C'
            assert (z[T]==x[T])!=(z[D]==x[D])
            short.append([flat(x),flat(z),flat(y),mid,first])
        paths[len(through)]+=1
    assert total=={('s',False):60,('s+t',True):25,('s+b0',True):30,('s+b0',False):30,('s+t+b0',False):45}
    assert paths=={4:20,2:10} and len(short)==100
    assert Counter(r[3] for r in short)=={'t':50,'b1':50}
    # Recompute the exact diagonal endpoint restriction over all grid points.
    grid=[(x,z,x,z) for x,z in product(range(8),repeat=2) if x!=z]
    pairs=[(x,y) for x,y in product(grid,repeat=2) if x[T]==y[T] and x[D]==y[D] and sum(x)==sum(y)]
    assert len(grid)==56 and pairs==[(x,x) for x in grid]
    print('PASS Independent R16 anchor comparison. 55 sum-preserving pairs, 25 direct ST and 30 SC with 100 shortest routes.')
    print('PASS 56 nonneutral R17 diagonal seeds. Fixed connector coordinates and sum leave only identical diagonal targets.')
    table('relay_paths.tsv','source intermediate target temporary_connector first_changed_side',short,write)
def merges():
    @lru_cache(None)
    def count(p,q):
        if not p or not q:return 1
        return count(p-1,q)+count(p,q-1)+count(p-1,q-1)
    for p,q in product(range(10),repeat=2):
        assert count(p,q)==sum(factorial(p+q-j)//(factorial(p-j)*factorial(q-j)*factorial(j)) for j in range(min(p,q)+1))
    assert count(1,1)==3 and count(2,2)==13
    print('PASS Unconstrained two-list merge formula for lengths zero through nine.')
def check(write=False):
    inputs=source()
    check_order(inputs,write)
    white(inputs,write)
    merges()
    print('Scope. Label and record tests only. No P1 selection, physical path, or preservation certificate inferred.')
if __name__=='__main__':check(sys.argv[1:]==['--write'])
