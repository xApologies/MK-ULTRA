"""Finite logical checks only. Symbols are test fixtures, not fitted physical inputs."""
from itertools import product, permutations
from fractions import Fraction as F
import json, runpy, contextlib, io
from pathlib import Path
root=Path(__file__).resolve().parent
assert __debug__

def contact():
    d=json.loads((root/'records/contact.json').read_text())
    assert d['input_A']['interface_locus']=='l_12' and d['input_B']['interface_locus']=='r_11'
    assert d['construction']['identifications']==['l_12 ~ r_11']
    def image(x):
        return 'q' if x in [('A',0,1,0),('B',0,0,0)] else x
    def label(x):
        k,i,j,e=x
        return bool(d['input_'+k]['matrix'][i][j]=='E') ^ bool(e)
    for layers in (range(1),range(2)):
        X=list(product('AB',range(2),range(2),layers))
        A,B=({image(x) for x in X if x[0]==h} for h in 'AB')
        result={}
        for x in X:assert result.setdefault(image(x),label(x))==label(x)
        assert not result['q'] and len(result)==len(X)-1 and A&B=={'q'}
        assert {x for x in B if x!='q' and x[-1]==0 and result[x]}=={('B',0,1,0),('B',1,0,0)}
        if len(layers)==2:
            b,u=('B',0,1,0),('A',0,1,1)
            E=set(product(A,A))|set(product(B,B))
            assert (b,u) not in E and (u,b) not in E
            assert result[u] and {i for i in result if (b,i) in E and (i,u) in E}=={'q'}
    print('PASS R01 labels, 7 lower and 15 byte classes under the one seam. Even complete internal relations omit b0-u.')

def receiver():
    classes=list(product((0,1),repeat=2))
    tests=0
    for a,t,r in product(classes,repeat=3):
        agree=all(a[i]==t[i]==r[i] for i in range(2))
        assert agree==(a==t==r)
        if a==t and a!=r:assert not agree
        tests+=1
    assert any(a!=r and a[0]==r[0] for a,r in product(classes,repeat=2))
    # Equal invariant class does not imply identical occurrence key.
    assert ('m',classes[0])!=('n',classes[0])
    print('PASS',tests,'class triples. Independent receiver separates mismatches. A coarse comparison can alias two classes.')

def pivot():
    nodes='10u'
    pairs=set(product(nodes,repeat=2))
    for e in pairs:
        reachable={e}
        while True:
            more=reachable|{(i,k) for i,j in reachable for k in nodes}
            if more==reachable:break
            reachable=more
        assert reachable=={(e[0],k) for k in nodes}
        if e==('1','0'):assert ('0','u') not in reachable
        if e==('0','1'):assert ('0','u') in reachable
    maps=[dict(zip(nodes,z)) for z in product(nodes,repeat=3)]
    assert all((f['1'],f['0'])!=('0','u') for f in maps if f['0']=='0')
    print('PASS Pure pivot transitive closure on 9 ordered pairs including loops. All 9 maps fixing b0 fail the proposed edge image.')

def activation():
    grid=[F(i,2) for i in range(-2,5)]
    clip=lambda z:min(1,max(0,z))
    tests=0
    for theta,a,b,z,w in product(grid,[0,F(1,2),1],[0,F(1,2),1],grid,grid):
        actual=a>=theta>b and clip(z)<theta<=clip(w)
        rule=0<theta<=1 and a>=theta>b and z<theta<=w
        assert rule==actual
        tests+=1
    for i,j,k,l in product(range(-2,3),repeat=4):
        first=(-i,i-j,j)
        last=tuple(x+y for x,y in zip(first,(-k,k-l,l)))
        assert sum(first)==sum(last)==0
        assert (last[1]==0)==(i+k==j+l)
        assert (first[1]==last[1]==0)==(i==j and k==l)
        assert (first[:2]==last[:2]==(0,0))==(i==j==k==l==0)
    receipt,forward=(1,0),(0,1)
    net=lambda ab:ab[0]-ab[1]
    assert net(receipt)!=0 and net(receipt)+net(forward)==0
    print('PASS',tests,'clipping and threshold cases, 625 two-step continuity balances. Endpoint balance need not hold at prefixes.')

def frames():
    S=list(permutations(range(3)))
    one=S[0]
    def mul(*args):
        g=one
        for h in args:g=tuple(g[h[i]] for i in range(3))
        return g
    def inv(g):return tuple(g.index(i) for i in range(3))
    assert any(mul(g,h)!=mul(h,g) for g,h in product(S,repeat=2))
    count=0
    for r1,ru,A,B,g in product(S,repeat=5):
        left=mul(inv(ru),B,A,r1)
        right=mul(inv(mul(g,ru)),mul(g,B),A,r1)
        assert left==right
        count+=1
    for a,b,c,A,B in product(S,repeat=5):
        assert mul(c,B,inv(b),b,A,inv(a))==mul(c,B,A,inv(a))
    print('PASS',count,'nonabelian S3 marked-frame tests and',count,'two-edge covariance tests. No incidence generated.')

def history():
    with contextlib.redirect_stdout(io.StringIO()):
        d=runpy.run_path(str(root/'qmo/R09_ROUTE_HOLONOMY_VERIFIER.py.txt'))
    x=d['Augmented'](d['F_AB'],('initial',))
    act=d['transport_prov']
    ef=act(act(x,('e',)),('f',))
    assert ef==act(x,('e','f'))
    for w in [('f','e'),('e','e','f'),('J',),('f',)]:
        y=act(x,w)
        assert d['read_R3'](y)==d['read_R3'](ef)
        assert d['read_RH'](y)!=d['read_RH'](ef)
    print('PASS Original R09 verifier plus reversal, double append, single joint token and omission controls.')

def views():
    # Guards below model conditional retrieval, not a P1 generator.
    slots=(('m','b1','W1'),('n','b0','W0'))
    fixed=(slots,('chi','u','q','N','A-tag','B-tag','residue'))
    def project(x):return x[0]
    def ext(x,r,e=None):return (x[0],r,x[2]+(() if e is None else (e,)))
    state=(fixed,(),('initial',))
    rows=[]
    for e in 'ab':
        x=ext(state,(('B',e),),e)
        for step in ('reread','close'):
            x=ext(x,x[1]+((step,e),))
            assert project(x)==fixed
        # Sequential receipt uses a retained input reference.
        ref=x[1][0][1]
        y=ext(x,x[1]+(('u',ref),),'f')
        assert y[2]==('initial',e,'f') and project(y)==fixed and y[1][-1][1]==e
        # One joint token with internal records.
        j=ext(state,(('B',e),('u',e)),('J',e))
        assert len(j[2])==2 and project(j)==fixed and j[1][0][1]==j[1][1][1]
        rows.append((e,y))
    swapped=(("n","b1","W0"),("m","b0","W1"))
    assert {a for a,b,w in swapped}=={a for a,b,w in slots} and project(((swapped,fixed[1]),(),()))!=fixed
    for k in range(len(fixed[1])):
        z=list(fixed[1]);z[k]='changed'
        assert project(((slots,tuple(z)),(),()))!=fixed
    def decodes(view):
        return all(view(x)!=view(y) or i==j for (i,x),(j,y) in product(rows,repeat=2))
    assert not decodes(lambda y:y[0])
    assert not decodes(lambda y:y[2][-1])
    assert decodes(lambda y:y[1][-1][1])
    # All 16 Boolean deterministic local gates on state and authorized input.
    failures=0
    for gate,h,k in product(product(range(2),repeat=4),repeat=3):
        def run(inputs):
            path=[0]
            for bit in inputs:path.append(gate[2*path[-1]+bit])
            return tuple(path)
        if h==k:assert run(h)==run(k)
        if run(h)!=run(k):
            t=next(i for i,(a,b) in enumerate(zip(run(h),run(k))) if a!=b)
            assert h[t-1]!=k[t-1]
        elif h!=k:failures+=1
    assert failures>0
    print('PASS Conditional slots, protected labels, sequential and joint witnesses. 4096 gate/transcript pairs check the first differing input condition.')
if __name__=='__main__':
    contact();receiver();pivot();activation();frames();history();views()
