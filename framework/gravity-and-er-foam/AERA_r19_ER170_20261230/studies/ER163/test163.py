"""ER163 proof controls. Does not assign physical directions, lifts or dynamics to P1."""
from itertools import product,permutations,combinations
from fractions import Fraction as F
from pathlib import Path
from collections import Counter,defaultdict
from functools import lru_cache
import json,sys
base=Path(__file__).resolve().parent
sys.dont_write_bytecode=True

def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))
def dist(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))
def cube(a):
    return {plus(a,v) for v in product((0,1),repeat=3)}
def edges(c):
    return {frozenset((i,j)) for i,j in combinations(c,2) if dist(i,j)==1}
def counts(c):
    return (len(set.union(*c)),sum(sum(i)%2 for i in set.union(*c)),len(set.union(*map(edges,c))))
def half(x):
    return -x[0],-x[1],x[2]
def flip(c):
    return {half(i) for i in c}
q=(0,0,0)
s=(0,-1,0)
t=(1,0,0)
b0=(0,1,0)
b1=(-1,0,0)
u=(0,0,1)
v=(0,0,-1)
A,B,X,Y,Z,D=map(cube,[s,(-1,0,-1),(-1,-1,0),q,b1,(0,-1,-1)])
patch=[A,B,X,Y]
E=[(b1,s),(s,t),(b1,b0),(b0,t)]

def geometry():
    r=json.loads((base/'records/contact.json').read_text('utf8'))
    assert r['input_A']['matrix']==[['E','N'],['N','E']]
    assert r['input_B']['matrix']==[['N','E'],['E','N']]
    # Rebuild the two chart embeddings from their binary labels.
    for i,j,k in product(range(2),repeat=3):
        a=(i,j-1,k)
        b=(-i,j,-k)
        assert a in A and b in B
        assert (r['input_A']['matrix'][i][j]=='E')^bool(k)==bool(sum(a)%2)
        assert (r['input_B']['matrix'][i][j]=='E')^bool(k)==bool(sum(b)%2)
        assert tuple(-h for h in a)==(-i,1-j,-k) # R07 A(i,j,k) -> B(i,1-j,k)
        if k==0:assert b==plus(b1,(1-i,j,0)) and b in Z
    assert A&B=={q} and X&Y=={q,u}
    assert counts([A,B])==(15,8,24)
    assert counts(patch)==(21,10,38)
    assert counts(patch+[Z])==(22,11,41)
    old=edges(A)|edges(B)
    def ns(w):
        return {j for e in old if w in e for j in e if j!=w}
    assert [len(ns(i)&ns(j)) for i,j in E]==[1,2,2,1]
    assert ns(s)&ns(b1)==ns(t)&ns(b0)=={q}
    assert ns(s)&ns(b0)=={q}
    assert len(ns(b0))==len(ns(s))==3
    # The same test independently on a four-host R10 cycle. Ports of
    # A and B meet at their registered P1. All other corners stay distinct.
    for swapC,swapD in product((0,1),repeat=2):
        ports={'A':[(0,1,0),(1,0,0)],'B':[(0,0,0),(1,1,0)],
               'C':[(0,1,0),(1,0,0)][::1-2*swapC],'D':[(0,0,0),(1,1,0)][::1-2*swapD]}
        ids={('A',0):1,('B',0):1,('B',1):2,('C',0):2,('C',1):3,('D',0):3,('D',1):4,('A',1):4}
        def address(h,x):
            return ids[h,ports[h].index(x)] if x in ports[h] else (h,x)
        net=defaultdict(set)
        for h in 'ABCD':
            for edge in edges(cube(q)):
                i,j=(address(h,z) for z in edge)
                net[i].add(j)
                net[j].add(i)
        assert len(net)==28
        legs=[('A',(0,0,0)),('A',(1,1,0)),('B',(0,1,0)),('B',(1,0,0))]
        assert net[legs[0]]&net[legs[3]]==net[legs[1]]&net[legs[2]]=={1}
    print('PASS R01, R07 and the two-host product. Mixed pairs have one common null each, including four R10 port controls.')
    oldsites=set.union(*patch)
    sides=set.union(*map(edges,patch))
    far=plus(plus(b1,b0),u)
    assert Z-oldsites=={far} and len(Z&oldsites)==7
    more=edges(Z)-sides
    assert len(more)==3 and all(far in e for e in more)
    assert {next(iter(e-{far})) for e in more}=={plus(b1,b0),plus(b1,u),plus(b0,u)}
    assert dist(far,q)==3 and dist(far,u)==2
    assert flip(A)==Z and flip(B)==D and flip(X)==Y and half(u)==u
    assert all(flip(c) in patch+[Z,D] for c in patch+[Z,D])
    assert flip(A)!=B and half(b0)==s
    # A point fixed at u has no domain-independent power to direct motion.
    # B meets X and Y in one occupied occurrence each.
    filled=lambda domain:{i for i in domain if sum(i)%2}
    assert filled(B&X)=={b1} and filled(B&Y)=={b0}
    assert filled(A&X&Y)=={u}
    assert filled(X&Y&Z)=={u} and filled(B&X&Z)=={b1} and filled(B&Y&Z)=={b0}
    for shift in product((1,2),repeat=3):
        allcharts=[cube(tuple(i-j for i,j in zip(d,shift))) for d in product(range(3),repeat=3)]
        cap=[W for W in allcharts if W not in patch and filled(W&B&X) and filled(W&B&Y)]
        assert cap==[Z] and all(c in allcharts for c in patch+[Z,D])
        assert not any({s,b0}<=w for w in allcharts)
        assert not any({b1,t}<=w for w in allcharts)
    print('PASS Eight interior placements, 27 charts each. Z is the unique single added chart filling the occupied overlap cycle. One fill, three sides. Half-turn images checked.')
    # Deliberately generous model: every two distinct filled positions in
    # one supplied chart may be compared. This is not a rule of admission.
    for family in (patch,patch+[Z],patch+[Z,D]):
        nbr=defaultdict(set)
        for c in family:
            for i,j in permutations(filled(c),2):nbr[i].add(j)
        assert s not in nbr[b0] and t not in nbr[b1]
        assert u in nbr[s] and u in nbr[b0]
        if family==patch or family==patch+[Z]:
            assert nbr[b0]&nbr[s]=={u,b1,t}
            # After excluding the two external endpoints, u separates.
            reached={b0}
            while True:
                new=reached|(set.union(*(nbr[i] for i in reached))-{b1,t,u})
                if new==reached:break
                reached=new
            assert s not in reached
        else:assert nbr[b0]&nbr[s]=={u,v,b1,t}
    print('PASS In the four-chart comparison graph, and with Z, u is the only two-step middle avoiding a repeated outer endpoint. Adding the lower A footprint admits v as well.')
def serial():
    # Exact chronological words with unique occurrence IDs. Vary all inside
    # endpoints and both cut positions, with nonempty segments on each route.
    kinds=Counter()
    for n in range(2,8):
        for inner in product((b1,b0,s,t,u),repeat=n-1):
            vertices=(b1,)+inner+(t,)
            w=tuple((i,vertices[i],vertices[i+1]) for i in range(n))
            for m in [j for j in range(1,n) if vertices[j]==s]:
                for k in [j for j in range(1,n) if vertices[j]==b0]:
                    x,a,b,y=w[:m],w[m:],w[:k],w[k:]
                    assert x+a==b+y and k!=m
                    hosts=set(vertices[:k+1])<=B and set(vertices[m:])<=A
                    mixed=set(vertices[:m+1])<=X and set(vertices[k:])<=Y
                    assert not (hosts and mixed)
                    if k<m:
                        c=w[k:m]
                        assert c and x==b+c and y==c+a and c[0][1]==b0 and c[-1][2]==s
                        kinds['forward']+=1
                    else:
                        d=w[m:k]
                        assert d and b==x+d and a==d+y and d[0][1]==s and d[-1][2]==b0
                        assert not hosts
                        kinds['back']+=1
                    kinds['hosts']+=int(hosts)
    assert kinds['forward']==kinds['back'] and kinds['hosts']>0
    print('PASS Equal-word cuts up to seven events on five test addresses.',kinds['forward'],'in each order and',kinds['hosts'],'host-local cases. None local on all four charts.')
    paths=[p for p in permutations('XABY') if p.index('X')<p.index('A') and p.index('B')<p.index('Y')]
    arrows=dict(zip('XABY',E))
    assert len(paths)==6
    assert not any(all(arrows[i][1]==arrows[j][0] for i,j in zip(p,p[1:])) for p in paths)
    print('PASS Six formal interleavings, zero serial single-carrier paths using just the four forward tokens once.')


# Proper signed permutation group. A signed coordinate number names an axis.
I=(1,2,3)
@lru_cache(None)
def act(a,j):
    return a[j-1] if j>0 else -a[-j-1]
@lru_cache(None)
def mul(a,b):
    return tuple(act(a,i) for i in b)
def rotations():
    for p in permutations(I):
        h=(-1)**sum(a>b for a,b in combinations(p,2))
        for signs in product((-1,1),repeat=3):
            if h*signs[0]*signs[1]*signs[2]==1:yield tuple(x*y for x,y in zip(p,signs))
G=tuple(rotations())
inv={a:next(b for b in G if mul(a,b)==I) for a in G}
@lru_cache(None)
def vec(j):return tuple(int(i==j)-int(i==-j) for i in I)
def mat(a):return tuple(zip(*(vec(k) for k in a)))
def control():
    # Invoke only the original QMO configuration validator and replay, with
    # a synthetic square and test primitives. These are not sector certificates.
    sys.path.insert(0,str(base/'qmo'))
    import native_configuration_correspondence as r
    assert Path(r.__file__).resolve().parent==base/'qmo'
    states={str(i):r.Primitive('test',1,mat(g),0,True) for i,g in enumerate(G)}
    ids=('b1','s','b0','t','u')
    links=(('b1','s'),('s','t'),('b1','b0'),('b0','t'),('b0','u'),('u','s'))
    config_cases=0
    for j in range(len(G)):
        n={key:str((j+k)%len(G)) for k,key in enumerate(ids)}
        co=tuple((a,b,r.multiply(states[n[b]].rho,r.transpose(states[n[a]].rho))) for a,b in links)
        z=r.Decorated('synthetic','synthetic',F(1),tuple(n.items()),links,co,'u')
        assert r.validate_configuration(z,states)==n
        before=r.transport(z,['b1','s','t'])
        assert before==r.transport(z,['b1','b0','t'])==r.transport(z,['b1','b0','u','s','t'])
        z1=r.assemble(z,states,(n['u'],str((j+5)%len(G))),'ER163-test-only')
        assert z1.marked=='u' and len(z1.history)==1
        assert r.transport(z1,['b1','b0','u','s','t'])==r.transport(z1,['b1','s','t'])==r.transport(z1,['b1','b0','t'])==before
        changed=co[:-1]+(('u','s',r.multiply(mat(G[0]),co[-1][-1])),)
        assert G[0]!=I
        try:r.validate_configuration(r.replace(z,connections=changed),states)
        except ValueError as exc:assert 'synchronized' in str(exc)
        else:raise AssertionError('unsynchronized link accepted')
        config_cases+=1
    print('PASS Original GR QMO validator, path transport and marked frame assembly. Synthetic graphs:',config_cases,'and rejected altered links:',config_cases)
    # All proper signed permutation charts on four vertices, with synchronized links.
    assert len(G)==24
    count=0
    for r1,rs,r0,rt in product(G,repeat=4):
        x,a,b,y=mul(rs,inv[r1]),mul(rt,inv[rs]),mul(r0,inv[r1]),mul(rt,inv[r0])
        assert mul(a,x)==mul(y,b)==mul(rt,inv[r1])
        assert mul(x,inv[b])==mul(inv[a],y)==mul(rs,inv[r0])
        count+=1
    print('PASS',count,'synchronized frame assignments give equal route maps and the same algebraic middle comparison.')
    # R42 D6 relation. No branch is selected for Genesis.
    good=[]
    for a,b in product(range(6),repeat=2):
        ag=[(-i+a)%6==(-(i+b))%6 for i in range(6)]
        assert all(ag)==((a+b)%6==0)
        if all(ag):good.append((a,b))
    assert len(good)==6
    print('PASS R42 dihedral action control. Six matching exponent pairs among 36 if both mixed maps are the same reflection.')
def spoke():
    # Every choice of four transported vectors is attainable with proper
    # isometries at a fixed test vector. B and Y are then freely varied.
    axes=(-3,-2,-1,1,2,3)
    def d2(i,j):return 0 if i==j else 4 if i==-j else 2
    n=ok=0
    for p1,ps,p0,pt in product(axes,repeat=4):
        x=next(g for g in G if act(g,p1)==ps)
        a=next(g for g in G if act(g,ps)==pt)
        for y in (g for g in G if act(g,p0)==pt):
            for b in G:
                l=act(a,act(x,p1))
                r=act(y,act(b,p1))
                assert d2(l,r)==d2(act(b,p1),p0)
                n+=1
                ok+=int(l==r)
    assert ok*6==n
    print('PASS',n,'spoke controls under the three direction matches. B agrees in',ok,'cases. All residuals match exactly.')
    # Common central vector for b0 -> u -> s with both actions selected.
    for i,j,k in product(axes,repeat=3):
        incoming=[g for g in G if act(g,i)==j]
        outgoing=[g for g in G if act(g,j)==k]
        for h,l in product(incoming,outgoing):assert act(mul(l,h),i)==k
    # Check the imperfect-spoke bound on a fully enumerated family of
    # collinear signed vectors. All ± signs below are test inputs only.
    for a,b,x,y,p1,ps,pt,p0 in product((-1,1),repeat=8):
        gap=abs(a*x*p1-y*b*p1)
        assert abs(gap-abs(p0-b*p1))<=abs(x*p1-ps)+abs(a*ps-pt)+abs(y*p0-pt)
    print('PASS 256 collinear imperfect-spoke bounds.')
    # Coarse output after Y can conceal unequal inputs.
    assert (lambda i:abs(i))(1)==(lambda i:abs(i))(-1)
def closures():
    # Left and right refer to the same serial record if all primitive cuts
    # are enforced. Here we deliberately move the closure to test failure.
    domain=tuple(range(3))
    maps=tuple(product(domain,repeat=3))
    def op(a,b):return tuple(a[x] for x in b)
    tested=good=bad=0
    for k in maps:
        if op(k,k)!=k:continue
        for a,c in product(maps,repeat=2):
            ka=op(k,a)
            kc=op(k,c)
            left=op(ka,kc)
            right=op(ka,op(c,k))
            tested+=1
            if left!=right:bad+=1
            if op(ka,k)==ka and op(kc,k)==kc:
                assert left==right==op(ka,c)
                good+=1
    assert bad and good
    # The sufficient equations apply for all B since their output is immaterial.
    k=(0,0,2)
    c=(0,2,2)
    a=domain
    z_after_B=1
    assert k[a[k[c[z_after_B]]]]==2 and k[a[c[k[z_after_B]]]]==0
    print('PASS',tested,'three-state closure controls,',bad,'schedule disagreements,',good,'passing the sufficient identities with no disagreements.')
if __name__=='__main__':
    geometry()
    serial()
    control()
    spoke()
    closures()

