"""Exact finite checks for ER169. Conditional comparisons are not native events."""
from collections import Counter, deque
from itertools import product, permutations
from math import factorial
from pathlib import Path
import json
base=Path(__file__).resolve().parent

def registration():
    c=json.loads((base/'records/contact.json').read_text(encoding='utf8'))
    A=c['input_A']['matrix']
    B=c['input_B']['matrix']
    assert B==[['N','E'],['E','N']] and A==[['E','N'],['N','E']]
    assert c['input_A']['interface_locus']=='l_12' and c['input_B']['interface_locus']=='r_11'
    assert c['construction']['identifications']==['l_12 ~ r_11']
    tags={(t,i,j):matrix[i][j] for t,matrix in [('A',A),('B',B)] for i,j in product(range(2),repeat=2)}
    seam={('A',0,1),('B',0,0)}
    def embed(k):return 'q' if k in seam else k
    Q={}
    for k,v in tags.items():
        z=embed(k)
        assert Q.setdefault(z,v)==v
    a,b=({embed(k) for k in tags if k[0]==name} for name in 'AB')
    assert len(Q)==7 and Q['q']=='N' and len(a)==len(b)==4 and a&b=={'q'}
    assert all(Q[embed(k)]==v for k,v in tags.items())
    assert {i for i in b if Q[i]=='E'}=={('B',0,1),('B',1,0)}
    print('PASS R01 and R02. Seven classes. Both four-address inputs recover on their images, with only q shared.')
    return B

def incidence():
    # Every subset of the two ordered records, and a duplicated-order case.
    for tokens in [(),('10',),('01',),('10','01'),('10','01','10')]:
        E=[]
        for i,edge in enumerate(tokens):
            rel=('r',i)
            E.append((rel,('statement',i)))
            for pos,obj in enumerate(edge):
                role=('role',i,pos)
                E.extend([(obj,role),(role,rel)])
        for graph in (E,[(v,u) for u,v in E]):
            for start in '01':
                seen={start}
                while True:
                    new=seen|{v for u,v in graph if u in seen}
                    if new==seen:break
                    seen=new
                assert seen & {'0','1'}=={start}
        for i,pair in enumerate(tokens):
            recovered=''.join(next(u for u,v in E if v==('role',i,k)) for k in (0,1))
            assert recovered==pair
    print('PASS Formal T3 directed incidence and its opposite. Neither makes a path between the two argument objects.')

def restrictions():
    # A keyed record model. Labels and event names are test data.
    # Each incident relation is a row with two ordered endpoint keys.
    def parent(a,b,h):
        return {'0':b, '1':a, '10':(a,b,h), '01':(b,a,h)}
    def sub(x,K):return {k:v for k,v in x.items() if k in K}
    def agree(x,y):return all(x[k]==y[k] for k in x.keys() & y.keys())
    profiles=list(product('ROYGBV',repeat=2))
    assert len(profiles)==36
    assert sum(a==b for a,b in profiles)==6
    count=0
    for a,b in profiles:
        x=parent(a,b,('j','k'))
        y=parent(a,b,('k','j'))
        # Pure singleton restrictions omit every relation.
        assert x!=y and all(sub(x,{i})==sub(y,{i}) for i in '01')
        # Cover via opposite ordered rows and their endpoints.
        left,right={'0','1','10'},{'0','1','01'}
        u,v=sub(x,left),sub(x,right)
        assert agree(u,v) and (u|v)==x
        assert not agree(u,{**v,'1':'mismatch'})
        assert not agree(u,{**v,'10':y['10']})
        # All nested restrictions on this keyed table, keys not necessarily subgraphs.
        for status in product(range(3),repeat=len(x)):
            L={k for k,i in zip(x,status) if i>0}
            S={k for k,i in zip(x,status) if i==2}
            assert sub(sub(x,L),S)==sub(x,S)
            count+=1
    assert count==2916
    # r19 §16.276 finite control. Overlap supplies only one value.
    pairs=Counter(w[:2] for w in ('000','001','100','110'))
    assert pairs=={'00':2,'10':1,'11':1} and pairs['01']==0
    print('PASS 36 ordered basin pairs, 2,916 nested restrictions, compatible and conflicting joins, and the r19 two-site extension example.')

def decodable(rows,view,answer):
    lookup={}
    for z in rows:
        if lookup.setdefault(view(z),answer(z))!=answer(z):return False
    return True

def assignments():
    # The order is b1, b0. Test all nonempty subsets of six unequal pairs.
    inputs=list(permutations('mnk',2))
    counts=Counter()
    for mask in range(1,1<<len(inputs)):
        rows=[z for i,z in enumerate(inputs) if mask>>i&1]
        local=decodable(rows,lambda z:z[1],lambda z:z[0])
        assert local==all(len({a for a,b in rows if b==n})<=1 for n in 'mnk')
        assert decodable(rows,lambda z:z,lambda z:z[0])
        counts[local]+=1
    assert counts=={True:26,False:37}
    assert decodable([('m','n'),('n','m')],lambda z:z[1],lambda z:z[0])
    assert not decodable([('m','n'),('k','n')],lambda z:z[1],lambda z:z[0])
    assert ('m','m').count('n')==0
    for m,n in inputs:
        for new in product('mnk',repeat=2):
            if new[1]==m:assert (n in new)==(new[0]==n)
    print('PASS Local reading of an exchange on 63 nonempty domains. 26 permit recovery from the incumbent alone, 37 do not. Two-site survival criterion checked.')
    # d conserved distinct names, slot index 0=b0 and 1=b1, remaining upper slots follow.
    for d in range(2,8):
        cases=[p for p in permutations(range(d)) if p[1]==0]
        assert len(cases)==factorial(d-1)
        assert Counter(p[0] for p in cases)=={j:factorial(d-2) for j in range(1,d)}
        if d==4:
            layers=[p for p in cases if all((p[i]<2)==(i<2) for i in range(d))]
            assert len(layers)==2 and all(p[0]==1 for p in layers)
    print('PASS Conserved assignment counts for 2–7 slots. Lower pair 1, byte 6 with 2 per incumbent destination, byte with preserved layers 2.')


def cube(B):
    points=list(product(range(2),repeat=3))
    q=(0,0,0);b0=(0,1,0);b1=(1,0,0);v=(0,0,1);w=(1,1,1)
    full={(r,c,h) for r,c,h in points if (B[r][c]=='E')^bool(h)}
    def adj(a,b):return sum(i!=j for i,j in zip(a,b))==1
    assert full=={b0,b1,v,w} and not any(adj(a,b) for a,b in product(full,repeat=2))
    sides=[(a,b) for a,b in product(points,repeat=2) if a<b and adj(a,b)]
    assert len(sides)==12
    # Exhaust all 7! vertex permutations fixing q, without presuming rigidity.
    autos=[]
    for t in permutations(points[1:]):
        f=dict(zip(points,(q,)+t))
        if all(adj(f[a],f[b]) for a,b in sides):
            assert {f[z] for z in full}==full and f[w]==w
            autos.append(f)
    assert len(autos)==6
    branches=[]
    for f in autos:
        if f[b1]!=b0:continue
        e=(b1,b0,v)
        p=tuple(e.index(f[z]) for z in e)
        proper=sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2==0
        face=all(z[2]==f[z][2] for z in points)
        assert face==(f[v]==v)==(f[1,1,0]==(1,1,0))
        branches.append((f[b0],proper,face))
    assert len(branches)==2 and set(branches)=={(b1,False,True),(v,True,False)}
    print('PASS 5,040 q-fixed permutations. Six cube automorphisms, two carrying b1 to b0. No proper one among these two keeps the lower face.')

def phases():
    # R37 uses six cyclic labels in each of two ordered factors.
    text=(base/'qmo/R37_T2_LOCAL_CONTINUITY.md').read_text(encoding='utf8')
    states=list(product(range(6),repeat=2))
    def nbr(z):
        return {tuple((a+(h if i==j else 0))%6 for i,a in enumerate(z))
                for j in range(2) for h in (-1,1)}
    assert sum(len(nbr(z)) for z in states)==144
    totals=Counter();reverse=Counter()
    for start in states:
        pending=deque([start]);D={start:0}
        while pending:
            z=pending.popleft()
            for y in nbr(z):
                if y not in D:
                    D[y]=D[z]+1;pending.append(y)
        assert len(D)==36
        totals.update(D.values())
        a,b=start
        k=D[b,a]; reverse[k]+=1
        assert k==2*min((a-b)%6,(b-a)%6)
    assert dict(totals)=={0:36,1:144,2:288,3:360,4:288,5:144,6:36}
    assert str(dict(sorted(totals.items()))) in text
    assert reverse=={0:6,2:12,4:12,6:6}
    print('PASS R37 distances for 1,296 ordered pairs of configurations. Reversals require 0, 2, 4 or 6 crossings on 6, 12, 12 or 6 inputs respectively.')

if __name__=='__main__':
    B=registration()
    incidence()
    restrictions()
    assignments()
    cube(B)
    phases()
