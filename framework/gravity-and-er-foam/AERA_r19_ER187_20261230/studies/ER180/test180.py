"""ER180. Exact symbolic and finite tests of information sufficiency.

No step below supplies an operational P1 path. S and D denote a single
role. J is a two-role parent block, E is an X-only block. Nonfactorization
of a path is a separate obligation, never decided by these letters.
"""
from collections import defaultdict, Counter
from itertools import product
from math import comb, prod
from fractions import Fraction as F
from pathlib import Path
import json
import endpoint_checks

base=Path(__file__).resolve().parent
def geometry():
    data=json.loads((base/'records/contact.json').read_text(encoding='utf8'))
    assert data['construction']['fusion_relation_nonempty'] is True
    assert data['construction']['empty_set_mutated'] is False
    assert data['input_A']['matrix']==[['E','N'],['N','E']]
    assert data['input_B']['matrix']==[['N','E'],['E','N']]
    q,s,t,u,b0,b1=(0,0,0),(0,-1,0),(1,0,0),(0,0,1),(0,1,0),(-1,0,0)
    def cube(c):return {tuple(x+y for x,y in zip(c,v)) for v in product((0,1),repeat=3)}
    def filled(S):return {x for x in S if sum(x)%2}
    A,B,X=map(cube,(s,(-1,0,-1),(-1,-1,0)))
    assert {s,t,u}<=filled(A) and {b0,b1}<=filled(B)
    assert A&B=={q} and filled(A&X)=={s,u} and filled(B&X)=={b1}
    assert not any({b1,y}<=Z for Z in (A,B) for y in (s,u))
    print('PASS Registered tags, mirror matrices and conditional ER178 incidence.')

def words(alphabet, limit):
    for length in range(limit+1):
        for row in product(alphabet, repeat=length):
            yield ''.join(row)

def observe(w):
    # Cuts are at the beginning of blocks, counted from zero.
    k=tuple(i for i,a in enumerate(w) if a in 'SJ')
    ds=[int(a in 'DJ') for a in w]
    return len(w),sum(ds),k,tuple(sum(ds[:i]) for i in k)

def solve(view,extra):
    K,n,k,r=view
    m=len(k)
    if m!=len(r) or sorted(set(k))!=list(k) or any(i<0 or i>=K for i in k):
        return 0,()
    k=k+(K,)
    r=r+(n,)
    if not 0<=r[0]<=k[0] or (not extra and r[0]!=k[0]):
        return 0,()
    ways=comb(k[0],r[0])
    bits=[]
    for i in range(m):
        gap=k[i+1]-k[i]-1
        rise=r[i+1]-r[i]
        if not 0<=rise<=gap+1:
            return 0,()
        if extra:
            bits.append(frozenset(b for b in (0,1) if 0<=rise-b<=gap))
            ways*=comb(gap+1,rise)
        else:
            bit=rise-gap
            if bit not in (0,1):
                return 0,()
            bits.append(frozenset([bit]))
    return ways,tuple(bits)

def reconstruct(view):
    K,n,k,r=view
    ways,bits=solve(view,False)
    assert ways==1
    answer=list('D'*K)
    for i,b in zip(k,bits):answer[i]='J' if b=={1} else 'S'
    return ''.join(answer)

def grouped(extra,limit):
    groups=defaultdict(list)
    blind=Counter()
    for w in words("SDJE" if extra else "SDJ",limit):
        view=observe(w)
        groups[view].append(w)
        if not extra:
            assert reconstruct(view)==w
            blind[view[:-1]]+=1
    namb=fullamb=both=0
    for view,ww in groups.items():
        count,bits=solve(view,extra)
        assert count==len(ww)
        fullamb+=int(count>1)
        K,n,k,r=view
        m=len(k)
        flags=tuple(frozenset(int(w[pos]=='J') for w in ww) for pos in k)
        assert flags==bits
        namb+=int(any(len(x)>1 for x in flags))
        both+=int(any(len(flags[i])>1 and len({w[:pos] for w in ww})>1
                      for i,pos in enumerate(k)))
        if extra:
            k1,r1=k+(K,),r+(n,)
            for i,pos in enumerate(k):
                ways=comb(k1[0],r1[0])*prod(comb(k1[a+1]-k1[a],r1[a+1]-r1[a]) for a in range(i))
                pairs={(w[:pos],w[pos]=='J') for w in ww}
                assert len(pairs)==ways*len(flags[i])
                assert len({u for u,j in pairs})==ways
            assert all((len(flags[i])==1)==
                       ((r+(n,))[i+1]-r[i] in (0,(k+(K,))[i+1]-k[i]))
                       for i in range(m))
            assert (len(ww)==1)==(all(len(f)==1 for f in flags)
                                   and (r+(n,))[0] in (0,(k+(K,))[0]))
    for (K,n,k),count in blind.items():
        assert count==comb(len(k),len(k)+n-K)
    print('PASS', 'S D J E' if extra else 'S D J', 'through',limit,'blocks.',
          sum(map(len,groups.values())),'words,',len(groups),'rank views,',
          fullamb,'views with multiple words,',namb,'views ambiguous for participation,',
          both,'views ambiguous for prior word and participation at a common s slot.')
    if blind:
        print('PASS',len(blind),'views without b1 ranks,',
              sum(x>1 for x in blind.values()),'ambiguous. Binomial counts verified.')
    return groups

def rank_checks():
    grouped(False,8)
    extra=grouped(True,8)
    assert observe('SD')==observe('JE')
    assert observe('SJ')[:-1]==observe('JS')[:-1] and observe('SJ')!=observe('JS')
    assert observe('SDJE')==observe('JESD')
    assert observe('DS')!=observe('SD')
    for example in ('SD','SDJE','DS','ES','DES','DE'):
        z=observe(example)
        print('Example',example,'view',z,'preimages',sorted(extra[z]))
    # Impossible views are rejected, including a nonzero count in the empty word.
    for v in ((0,1,(),()),(2,2,(1,1),(0,1)),(1,1,(0,),(1,)),(2,0,(0,1),(0,1))):
        assert all(solve(v,e)[0]==0 for e in (True,False))
    assert solve((3,0,(0,),(0,)),False)[0]==0
    # Test unattained and attained, monotone and inconsistent, through length four.
    for extra in (False,True):
        control=Counter(observe(w) for w in words('SDJE' if extra else 'SDJ',4))
        for K in range(5):
            for mask in product((0,1),repeat=K):
                k=tuple(i for i,b in enumerate(mask) if b)
                for vals in product(range(K+1),repeat=len(k)+1):
                    v=K,vals[-1],k,vals[:-1]
                    assert solve(v,extra)[0]==control[v]
    print('PASS Complete candidate rank tuples through K=4, including infeasible tuples.')

def walk(word):
    a,d=3,4
    yield a,d
    for letter in word:
        a += {'s':-1,'S':1}.get(letter,0)
        d += {'d':-1,'D':1}.get(letter,0)
        assert 1<=a<=6 and 1<=d<=6 and (a+4)//2==(a+d)//2==(2+4)//2
        yield a,d

A,B='sS','dD'
def parses(flat):
    if not flat:
        yield ()
    for initial in (A,A+B,B+A):
        if flat.startswith(initial):
            for tail in parses(flat[len(initial):]):
                yield (initial,)+tail

def cut_view(blocks):
    way=tuple(walk(''.join(blocks)))
    ends=[sum(map(len,blocks[:k])) for k in range(len(blocks)+1)]
    return (way,tuple(way[i] for i in ends),
            tuple(tuple(t for b in blocks if (t:=''.join(z for z in b if z.lower()==role)))
                  for role in 'sd'),
            sum('d' in b for b in blocks))

def cut_query(blocks):
    return tuple((''.join(blocks[:i]),'d' in b) for i,b in enumerate(blocks))

def cuts():
    a,b=(A,B+A),(A+B,A)
    assert cut_view(a)==cut_view(b)
    assert cut_query(a)[1]==(A,True) and cut_query(b)[1]==(A+B,False)
    for n in range(1,15):
        tests=list(parses((A+B)*(n-1)+A))
        assert len(tests)==n
        assert len({cut_view(t) for t in tests})==1
        assert len({cut_query(t) for t in tests})==n
        assert {t.index(A) for t in tests}==set(range(n))
    print('PASS Unmarked block boundaries. Exactly n parses for each n from 1 through 14.')

def readable(rows,view,query):
    result={}
    for r in rows:
        key=view(r)
        if key in result and result[key]!=query(r):
            return False
        result[key]=query(r)
    return True

def selector():
    # These are two diagnostic completions, not native dynamics.
    prior=['SJ','JS']
    assert readable(prior,lambda h:len(h),lambda h:'s')
    assert not readable(prior,lambda h:len(h),lambda h:h.endswith('J'))
    assert not readable(prior,lambda h:len(h),lambda h:h+'S')
    assert readable(prior,lambda h:(h,len(h)),lambda h:h+'S')
    assert not readable(('direct','forward'),lambda role:('SJ','s','SJS'),lambda role:role)
    print('PASS Independent selection, History-sensitive permission, opaque append and premise-use tests.')

def readout():
    # Formal coefficient vectors, not sampled physical values.
    from operator import add,sub
    def vec(a,op,b):return tuple(op(x,y) for x,y in zip(a,b))
    def mid(a,b):return tuple(F(v,2) for v in vec(a,add,b))
    s,d,delta=tuple(tuple(int(i==j) for i in range(3)) for j in range(3))
    assert mid(vec(s,add,delta),vec(d,sub,delta))==mid(s,d)
    assert vec(mid(vec(s,sub,delta),d),sub,mid(s,d))==tuple(-F(v,2) for v in delta)
    print('PASS R16 midpoint identities by exact linear forms.')

def within_sector():
    # Symbolic points. An arc stays inside a single sector by hypothesis.
    records=[((0,0),(1,0),(2,1)), ((0,0),(1,1),(2,1))]
    def streams(path):
        return tuple(tuple((a[i],b[i]) for a,b in zip(path,path[1:]) if a[i]!=b[i])
                     for i in (0,1))
    assert streams(records[0])==streams(records[1])
    weak=lambda h:(h[0],h[-1],tuple(('s label','d label') for _ in h),streams(h))
    answer=lambda h:(h[-2][::-1],h[-1][1]!=h[-2][1])
    assert not readable(records,weak,answer)
    assert readable(records,lambda h:(weak(h),h[-2]),answer)
    print('PASS Constant label streams can merge histories with different exact prior pairs and b1 participation.')

if __name__=='__main__':
    geometry()
    selector()
    rank_checks()
    cuts()
    within_sector()
    endpoint_checks.verify()
    readout()
    print('PASS Conditional information results only. No P1 realization inferred.')

