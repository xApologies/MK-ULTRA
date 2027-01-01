"""Verify block laws, their fixed points and the additional memory of online prediction."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from functools import lru_cache
from collections import defaultdict,Counter
import sympy as S

# Three relative sites. s=(j-n) mod 3, where n is update depth.
# The two antipodal lifts have identical dynamics.
def advance(s,action):
    if action=="M":
        assert s<2
        return s+1
    assert action=="W"
    return (s-1)%3

def walk(s,word):
    a=0
    for event in word:
        a+=s==0 and event=='M'
        s=advance(s,event)
    return s,a

def runs(s,word):
    """First-return decomposition at residue 1."""
    assert s==1
    out=[]
    buffer=''
    for event in word:
        buffer+=event
        s=advance(s,event)
        if s==1:
            out.append({'WM':'A','MW':'B','WWW':'C'}[buffer])
            buffer=''
    assert buffer==''
    return ''.join(out)

# A new recursion for exact continuation-count weights.
# head is the initial run of waits and tail the final run so far.
@lru_cache(None)
def N(s,d,m,head,tail,simple):
    if m<0 or m>d or (simple and tail>=6):return 0
    if not d:return int(m==0 and (not simple or tail+head<6))
    return sum(N(*after(s,d,m,head,tail,simple,u)) for u in ('M','W') if u=='W' or s<2)

def after(s,d,m,head,tail,simple,u):
    if u=='M':return advance(s,u),d-1,m-1,head,0,simple
    return advance(s,u),d-1,m,head+(m==6),tail+1,simple

def key(start,prefix,simple):
    k=(start,18,6,0,0,simple)
    for u in prefix:k=after(*k,u)
    return k

def next_m(start,prefix,simple):
    k=key(start,prefix,simple)
    d=N(*k)
    if not d:raise ValueError("No admitted continuation")
    return Q(N(*after(*k,"M")) if k[0]!=2 else 0,d)

for simple in (False,True):
    total=0
    n=Counter()
    first_moves=Counter()
    prefixes=defaultdict(Counter)
    memory=defaultdict(set)
    fixed=defaultdict(set)
    for start in (0,1,2):
        for mi in combinations(range(18),6):
            w=''.join('M' if i in mi else 'W' for i in range(18))
            try:s,a=walk(start,w)
            except AssertionError:continue
            assert s==start
            simple_word=('WWWWWW' not in w+w)
            if start==1:
                u=runs(start,w)
                assert (len(u),u.count('A'),u.count('B'),u.count('C'))==(8,a,6-a,2)
                assert ('CC' not in u+u)==simple_word
            if simple and not simple_word:continue
            total+=1
            n[start,a]+=1
            first_moves[start,a]+=int(w[0]=='M')
            for i,j in enumerate(w):
                prefixes[start,w[:i]][j]+=1
                m=6-w[:i].count('M')
                memory[(i,(start+m-i)%3)].add(m)
                fixed[(i,(start+m)%6,start)].add(m)
    assert max(map(len,memory.values()))==5
    if not simple:assert memory[12,0]==set(range(5))
    assert max(map(len,fixed.values()))==1
    assert total==(2880 if simple else 4032)
    for a in range(7):
        H=(20 if simple else 28)*comb(6,a)
        for s,visits,moves in zip(range(3),(a+2,8,8-a),(a,6-a,0)):
            assert 8*n[s,a]==H*visits
            assert 8*first_moves[s,a]==H*moves
    for (s,prefix),cnt in prefixes.items():
        assert N(*key(s,prefix,simple))==sum(cnt.values())
        assert next_m(s,prefix,simple)==Q(cnt['M'],sum(cnt.values()))
    assert [next_m(i,'',simple) for i in range(3)]==[Q(3,5),Q(3,8),0]
    print('PASS', 'simple' if simple else 'all', 2*total,'rooted words,',len(prefixes),
          'reduced prefixes, visit and move polynomials, memory test')
assert next_m(1,'MW',False)==Q(5,14) and next_m(1,'WWW',False)==Q(3,7)
assert next_m(0,'M',False)==Q(5,14) and next_m(2,'W',False)==Q(27,70)
assert next_m(0,'MWWW',True)==Q(1,2) and next_m(0,'WWMW',True)==Q(2,5)
assert next_m(0,'MWWW',False)==next_m(0,'WWMW',False)
assert next_m(0,'MWMWMWMWMWWWW',True)==1 and next_m(0,'WWMWMWMWMWMWW',True)==0
assert Q(3,8)*Q(5,14)+Q(5,8)*Q(27,70)==Q(3,8)
for j in range(6):
    for n in range(6):
        def H(i,m):return (-1)**(m%2)*(2,-1,-1)[(i-m)%3]
        def weak(i,m):return (i-m)%3==1
        assert H(-1-j,-1-n)==-H(j,n) and weak(-2-j,-1-n)==weak(j,n)
print('PASS distinguishing conditional predictions and reflected wave symmetry')
# Inherited path weights. Test identities over the full positive parameter domain.
t,z0,z1,z2,alpha,beta=S.symbols('t z0 z1 z2 alpha beta',positive=True)
r=3*t/(3*t+1)
p=3*(1-t)/4
def zero(y):
    if isinstance(y,S.MatrixBase):
        for u in y:zero(u)
    else:assert S.cancel(y)==0,y
for s,prob in enumerate((r,p,0)):
    move=visit=0
    for a in range(7):
        w=comb(6,a)*alpha**a*beta**(6-a)
        move+=w*(a,6-a,0)[s]
        visit+=w*(a+2,8,8-a)[s]
    zero((move/visit).subs({alpha:t,beta:1-t})-prob)
zero(z0*z1*r*(1-p)*(1-t)-z1*z2*p*t-3*t*(1-t)*z1*(z0-z2)/4)
zero(r*(1-p)-3*t/4)
zero((1-r)*(1-p)-S.Rational(1,4))
pi=S.Matrix([6*t+2,8,8-6*t]).T/18
T=S.Matrix([[0,r,1-r],[1-p,0,p],[0,1,0]])
zero(pi*T-pi)
zero(pi[0]*r+pi[1]*p-S.Rational(1,3))
zero(pi[0]-pi[2]-(2*t-1)/3)
for s in range(3):
    zero(pi[s].subs(t,S.Rational(1,2))/2-S.Rational((5,8,5)[s],36))
zero((pi[0]*r/2).subs(t,S.Rational(1,2))-S.Rational(1,12))
zero((pi[1]*p/2).subs(t,S.Rational(1,2))-S.Rational(1,12))
print('PASS exact block fixed points, survival constraint, covariance, invariant stock and transfers')
