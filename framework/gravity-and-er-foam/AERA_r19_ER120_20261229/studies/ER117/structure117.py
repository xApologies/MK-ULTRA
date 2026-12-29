"""ER117. Exact checks on the tagged R01/R10 model. No physical parameters."""
import csv
from collections import Counter,defaultdict
from itertools import combinations,product
from pathlib import Path

base=Path(__file__).resolve().parent
hosts='ABCD'
joins=('AB','DC','AD','BC')
# Two aligned chart addresses per host, indexed by its R10 ports.
ports={'A':('01','10'),'D':('00','11'),'B':('00','11'),'C':('01','10')}
sites=('00','01','10','11')
addresses=tuple((h,k) for h in hosts for k in sites)
alphabet=frozenset(range(4))
subsets=[frozenset(k) for r in range(5) for k in combinations(sorted(alphabet),r)]
def show(s):return ' '.join('P'+str(i+1) for i in sorted(s)) or '-'
def bits(S):return ''.join(str(int(i in S)) for i in range(4))
def touch(i):
    return tuple((h,ports[h][i//2]) for h in joins[i])
def degree(S):
    return tuple(sum(h in joins[i] for i in S) for h in hosts)
def reach(S):
    connected={(x,x) for x in hosts}
    for i in S:
        x,y=joins[i];connected.update({(x,y),(y,x)})
    for h in hosts:
        connected.update({(a,d) for a,b in connected for c,d in connected if b==h==c})
    return connected
def pairs(S):
    return {(x,x) for x in addresses}|{(a,b) for i in S for a,b in (touch(i),touch(i)[::-1])}
def sat(S,x):
    return {v for u,v in pairs(S) if u in x}
def rows():
    for S in subsets:
        m=degree(S)
        yield (show(S),bits(S),''.join(map(str,m)),str(8-len(S)),'8',
               str(2**m.count(0)),str(len(reach(S))),show(alphabet-S))

def verify(r):
    assert [s.name for s in r['s2'].values()]==['q11','q12','q21','q22']
    charts=dict(A='q11',B='q12',C='q22',D='q21')
    name={v:k for k,v in charts.items()}
    ep=r['ep']
    assert [touch(i) for i in range(4)]==[
        ((name[u],ports[name[u]][a]),(name[v],ports[name[v]][b])) for _,u,a,v,b in ep]
    # Incidence and binary checkerboard. A/B base entries are checked
    # against contact.json in verify.py. This encodes no substrate indices.
    diags=[(1,0,0,1),(0,1,1,0)]
    cube=lambda layer:layer+tuple(1-v for v in layer)
    for p in range(4):
        assert len({cube(x) for x in diags if x[p]==0})==1
        assert len({cube(x) for x in product((0,1),repeat=4) if x[p]==0 and sum(x)==2})==3
    inherited={h:diags[0 if h in 'AC' else 1] for h in hosts}
    occupied={(h,s) for h,s in addresses if inherited[h][sites.index(s)]}
    null=set(addresses)-occupied
    assert len(occupied)==len(null)==8
    required=set(t for i in range(4) for t in touch(i))
    assert required==null and touch(0)==(('A','01'),('B','00'))
    counts=defaultdict(list)
    allowed={}
    for S in subsets:
        needed={t for i in S for t in touch(i)}
        valid=[]
        for layers in product(diags, repeat=4):
            local=dict(zip(hosts,layers))
            if all(not local[h][sites.index(p)] for h,p in needed):valid.append(local)
        assert len(valid)==2**degree(S).count(0) and valid.count(inherited)==1
        allowed[S]=len(valid)
        counts[degree(S)].append(S)
        _,cc,label=r['quotient'](list(r['s2'].values()),ep,sorted(S))
        def tagged(v):
            host,k=name[v[0]],v[1]
            return (host,ports[host][k] if k<2 else sorted(set(sites)-set(ports[host]))[k-2])
        assert {tagged(v) for v in label if label[v]=='E'}==occupied
        assert {(tagged(u),tagged(v)) for cl in cc for u in cl for v in cl}==pairs(S)
        assert len(cc)==16-len(S)
        assert sat(S,occupied)==occupied and sat(S,null)==null
    assert len(counts)==15
    assert [v for v in counts.values() if len(v)>1]==[[frozenset((0,1)),frozenset((2,3))]]
    assert len({(degree(S),0 in S) for S in subsets})==16
    assert all((degree(S)==degree(T))==(S==T or (degree(S)==(1,1,1,1)==degree(T))) for S,T in product(subsets,repeat=2))
    print('PASS diagonal occupancy and 16 registers. 15 incidence-count profiles, one collision. One P1 membership bit separates all 16.')
    a,b=touch(0)
    pos={v:1<<i for i,v in enumerate(addresses)}
    def mask(vs):return sum(pos[v] for v in vs)
    def sat_table(S):
        singleton=[mask(sat(S,{v})) for v in addresses]
        t=[0]
        for x in range(1,1<<16):
            low=x&-x;t.append(t[x-low]|singleton[low.bit_length()-1])
        return t
    same=0;ratios=Counter();reachdata=[]
    for S in subsets:
        if 0 in S:continue
        T=S|{0}
        assert pairs(T)-pairs(S)=={(a,b),(b,a)}
        assert pairs(S)<=pairs(T)
        assert sat(S,{a,b})==sat(T,{a,b})=={a,b}
        before,after=sat_table(S),sat_table(T)
        changes=0
        for x,(u,v) in enumerate(zip(before,after)):
            assert before[u]==u and after[v]==v and u&x==x and v&x==x
            assert (u!=v)==(bool(x&pos[a])!=bool(x&pos[b]))
            assert v==(u|(pos[a]|pos[b]) if x&(pos[a]|pos[b]) else u)
            changes+=int(u!=v)
        assert changes==32768
        m0,m1=degree(S),degree(T)
        assert tuple(j-i for i,j in zip(m0,m1))==(1,1,0,0)
        ratios[allowed[S]//allowed[T]]+=1
        d=reach(T)-reach(S)
        if ('A','B') in reach(S):
            assert not d and S==frozenset((1,2,3));same+=1
        else:
            u,v=({x for x,y in reach(S) if y==host} for host in 'AB')
            assert d==set(product(u,v))|set(product(v,u)) and len(d)==2*len(u)*len(v)
        reachdata.append((show(S),len(d)))
    assert same==1 and ratios==Counter({1:2,2:4,4:2})
    print('PASS all 8 P1 additions, 65,536 tagged subsets each. Exactly 32,768 saturations change in every case.')
    print('PASS gains of ordered host reachability pairs, undirected joins:',reachdata)
    print('PASS optional counts without inherited hands. Old/new admissible raw pattern ratios:',sorted(ratios.items()))
    with (base/'registers117.tsv').open(encoding='utf-8') as f:
        assert list(rows())==[tuple(v) for v in list(csv.reader(f,delimiter='\t'))[1:]]
    print('PASS register table rebuilt.')

