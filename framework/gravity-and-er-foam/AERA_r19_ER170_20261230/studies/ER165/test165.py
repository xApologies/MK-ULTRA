"""ER165. Exact finite checks of conditional statements only. No physical P1 instance."""
from collections import Counter, defaultdict
from itertools import product,combinations,permutations
from math import comb,prod
from pathlib import Path
import json

def geometry():
    def add(a,b): return tuple(x+y for x,y in zip(a,b))
    def dist(a,b): return sum(abs(x-y) for x,y in zip(a,b))
    def cube(low): return {add(low,r) for r in product(range(2),repeat=3)}
    q=(0,0,0)
    s,t,u=(0,-1,0),(1,0,0),(0,0,1)
    b,b1,v=(0,1,0),(-1,0,0),(0,0,-1)
    A,B=cube(s),cube(add(b1,v))
    Y,Z=cube(q),cube(b1)
    assert A&B=={q}
    c=json.loads((Path(__file__).parent/'records'/'contact.json').read_text())
    # A has minimum s, B is based at q with axes -x,+y,-z.
    for role in 'AB':
        for i,j,k in product(range(2),repeat=3):
            p=(i,j-1,k) if role=='A' else (-i,j,-k)
            assert p in (A if role=='A' else B)
            assert (sum(p)%2)==((c['input_'+role]['matrix'][i][j]=='E') ^ k)
    def N(x):
        return {z for V in (A,B) if x in V for z in V if dist(x,z)==1}
    assert N(b)&N(u)=={q} and add(b,u) not in A|B
    assert Y&Z=={q,b,u,add(b,u)}
    assert (b,u) not in {e for V in (A,B) for e in product(V,repeat=2)}
    occ={p for p in A if sum(p)%2}
    w=add(add(s,t),u)
    assert occ=={s,t,u,w}
    faces=[{p for p in A if p[i]==z} for i in range(3) for z in {p[i] for p in A}]
    for a,d in combinations(occ,2):
        assert dist(a,d)==2 and sum(a in f and d in f for f in faces)==1
    for a,d in combinations([s,t,u],2):
        assert N(a)&N(d)=={q,add(a,d)}
        assert w in occ-{a,d}
    # All permutations of the 3 incident arms extend uniquely to Q3 fixing q.
    perms=[dict(zip((s,t,u),p)) for p in permutations((s,t,u))]
    fixed=[p for p in perms if p[u]==u]
    assert len(fixed)==2 and all({p[s],p[t]}=={s,t} for p in fixed)
    assert all({p[s],p[t]}!={u,s} and {p[s],p[t]}!={u,t} for p in fixed)
    print('PASS Product geometry. Contact, 6 A diagonals, 3 at q, 1 missing mixed corner, 2 mark-fixing arm permutations.')

def ordered(d,c,a,b):
    return ((d,c),(c,a),(c,b),(a,b))
def three(c,a,b):
    return ((c,a),(c,b),(a,b))
def multiset(ij):
    return tuple(sorted(ij))
def decode(reads):
    x,y,z=(Counter(e) for e in reads)
    result=[]
    for i,j,k in ((x,y,z),(x,z,y),(y,z,x)):
        v=i.copy()
        v.update(j)
        v.subtract(k)
        nz=[(key,count) for key,count in v.items() if count]
        if len(nz)!=1 or nz[0][1]!=2:return None
        result.append(nz[0][0])
    return tuple(result)
C=range(1,7)
def color():
    coherent={ordered(*p) for p in product(C,repeat=4)}
    assert len(coherent)==1296
    pairs=list(product(C,repeat=2))
    valid=0
    for k,x,y,z in product(pairs,repeat=4):
        if k[1]==x[0]==y[0] and x[1]==z[0] and y[1]==z[1]:
            assert (k,x,y,z) in coherent
            valid+=1
    assert valid==1296
    # Test the literal common profile at the fourth fill, allowing either order.
    common=[]
    for c,a,b in product(C,repeat=3):
        roles=[{(i,j),(j,i)} for i,j in three(c,a,b)]
        if set.intersection(*roles): common.append((c,a,b))
    assert common==[(x,x,x) for x in C]
    unordered=sorted({multiset(p) for p in pairs})
    n=0
    for r in product(unordered,repeat=3):
        t=decode(r)
        if t is not None:
            assert tuple(map(multiset,three(*t)))==r
            n+=1
    assert n==216
    for p in product(C,repeat=3):
        assert decode(tuple(map(multiset,three(*p))))==p
    print('PASS Ordered profiles.',valid,'coherent tuples of',len(pairs)**4,'and',len(common),'common-profile triples of 216.')
    print('PASS Unordered endpoints.',n,'coherent tuples of',len(unordered)**3,'with exact symbolic inverse.')
    # Refresh a lone u change and check all old/new mixtures on the 3 arms.
    for d,c,a,b,j in product(C,repeat=5):
        before,after=ordered(d,c,a,b),ordered(d,j,a,b)
        for flags in product(range(2),repeat=3):
            mix=tuple((before,after)[l][i] for i,l in enumerate(flags))+(before[3],)
            assert (mix in coherent)==(c==j or len(set(flags))==1)
    print('PASS Stale reads. A changed u label excludes every mixed old/new u tuple. An unchanged label can conceal a stale version.')


# Support bits u=1,s=2,t=4. Nonzero, possibly joint, supports.
def logs(events):
    events=tuple(events)
    return tuple(tuple(i for i,m in events if m&r) for r in (3,5,6))
def merge(traces):
    # Event IDs shared by reference. Payload agreement assumed externally.
    V=set().union(*[set(w) for w in traces])
    assert all(len(w)==len(set(w)) for w in traces)
    precedes=set(t for w in traces for t in combinations(w,2))
    answer=[]
    while V:
        minimal=[v for v in V if not any((r,v) in precedes for r in V)]
        if not minimal:return 'conflict'
        if len(minimal)>1:return 'multiple or conflict'
        v=minimal[0];answer.append(v);V.remove(v)
    return tuple(answer)
def shuffles(X,Y):
    joint=set(X)&set(Y)
    assert [e for e in X if e in joint]==[e for e in Y if e in joint]
    def gaps(w):
        z=[0]
        for event in w:
            if event in joint:z.append(0)
            else:z[-1]+=1
        return z
    return prod(comb(a+b,a) for a,b in zip(gaps(X),gaps(Y)))
def history():
    n=0
    for length in range(6):
        for supports in product(range(1,8),repeat=length):
            T=logs(enumerate(supports))
            assert merge(T)==tuple(range(length))
            n+=1
    assert merge([('u','s'),('t','u'),('s','t')])=='conflict'
    assert logs([('s',2),('t',4)])[:2]==logs([('t',4),('s',2)])[:2]
    # All 4 labeled occurrences and all 7 nonempty A supports, including joint events.
    total=0;two=0
    for supports in product(range(1,8),repeat=4):
        counts=Counter(logs(events)[:2] for events in permutations(tuple(enumerate(supports))))
        total+=sum(counts.values());two+=len(counts)
        assert all(shuffles(*k)==v for k,v in counts.items())
    # Both-endpoint pair transfers on the four proposed links touch us and ut.
    for k in [1,3,5,6]:
        assert logs([('one',k)])[:2]==(('one',),('one',))
    print('PASS Three local logs.',n,'support words of lengths 0 to 5. Cyclic input rejected.')
    print('PASS Two local logs.',total,'orders over four events with variable supports,',two,'projected cases. Every multiplicity agrees with the shuffle count.')

def toy(p):
    return tuple((i+j)//2 for i,j in three(*p))
def inv(p):
    a,b,c=p
    return (a+b-c,a+c-b,b+c-a)
def truncation():
    fibers=defaultdict(set)
    for p in product(C,repeat=3):
        fibers[toy(p)].add(p)
    for r,T in fibers.items():
        j=inv(r)
        options={tuple(a+(i==k) for i,a in enumerate(j)) for k in range(-1,3)}
        assert T=={v for v in options if all(i in C for i in v)}
    hist=Counter(map(len,fibers.values()))
    assert hist=={1:28,2:6,3:12,4:35}
    fixed=sum(len({v[0] for v in ts})==1 for ts in fibers.values())
    assert fixed==36
    print('PASS R61.',len(fibers),'outputs, fiber sizes 1 to 4:',[hist[k] for k in range(1,5)],'and',fixed,'outputs fix u.')
    odd=0;even=0
    for c,a,b,j in product(C,repeat=4):
        D=j-c
        if not D:continue
        r=toy((c,a,b));v=toy((j,a,b))
        if D%2:
            P,Q=[v[k]-r[k]-D//2 for k in (0,1)]
            assert P==(c+a)%2 and Q==(c+b)%2
            assert inv(tuple(2*m+t for m,t in zip(r,(P,Q,P^Q))))==(2*c,2*a,2*b)
            odd+=1
        else:
            assert tuple(y-x for x,y in zip(r,v))==(D//2,D//2,0)
            even+=1
        if D==1:assert (r==v)==(c%2==a%2==b%2)
    print('PASS R61 two-cut diagnostic.',odd,'odd changes recovered and',even,'even changes checked, both signs.')

def exact():
    # Integer numerator units. A value of 1 means 1/7. Record twice the midpoint.
    def view(d,c,a,b):return (d+c,c+a,c+b,a+b)
    n=0;arr=0;dep=0
    for d,c,a,b in product(range(8),repeat=4):
        w,x,y,z=view(d,c,a,b)
        n+=1
        assert inv((x,y,z))==(2*c,2*a,2*b) and 2*w-x-y+z==2*d
        assert y-z+min(x,14-x)==2*min(c,7-a)
        for l in range(1,min(d,7-c)+1):
            assert view(d-l,c+l,a,b)==(w,x+l,y+l,z)
            arr+=1
        for e in range(1,min(c,7-a)+1):
            assert view(d,c-e,a+e,b)==(w-e,x,y-e,z+e)
            dep+=1
    print('PASS R16 exact inversion on',n,'grid assignments,',arr,'arrival and',dep,'departure signatures. Capacity checked.')

def signs():
    # Bits 0,1 = first-slot +/- ; bits 2,3 = second-slot +/-.
    counts=Counter()
    for I,X,Y in product(range(1,16),repeat=3):
        both=(I>>2)&(X&3)&(Y&3)
        direct=[sign for sign in (0,1) if (I&(1<<(sign+2))) and (X&(1<<sign)) and (Y&(1<<sign))]
        assert both.bit_count()==len(direct)
        counts[len(direct)]+=1
    assert counts=={0:2415,1:896,2:64}
    print('PASS R37 restricted sign comparison. 2415, 896 and 64 mask triples allow 0, 1 and 2 common signs.')

def permission():
    # Finite set identities. Every bit is one comparable candidate token.
    changed=0
    for C0,L,L2 in product(range(8),repeat=3):
        assert ((C0&L)!=(C0&L2))==bool(C0&(L^L2))
        changed+=bool(C0&(L^L2))
    print('PASS Permission difference.',changed,'of 512 abstract cases change, with no physical interpretation.')
    for a,b,c in product(range(8),repeat=3):
        assert ((a|b|c)==(a&b&c))==(a==b==c)
    # Positive target permission can coexist with no common operation ID.
    A={('s','p')};B={('s','q')}
    assert {x[0] for x in A}=={x[0] for x in B} and not A&B
    # A non-injective observation can be lifted by retaining the exact source.
    X=[((1,1,1),'alpha'),((2,1,1),'beta')]
    assert toy(X[0][0])==toy(X[1][0])
    J=lambda r:(*r,toy(r[0]))
    assert all(J(r)[:2]==r for r in X)
    print('PASS Full retention and coarse alias. Common target does not fix token identity.')

if __name__=='__main__':
    geometry();color();history();exact();truncation();signs();permission()
