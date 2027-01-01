"""Exact tests of sparse order recovery. No archived mixing fraction enters this file."""
import csv,itertools
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F
import sympy as s
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
with (here.parent/'inputs/all_steps.csv').open() as f:
    jump={(d['phase_before'],int(d['mark'])):(tuple(map(int,d['stocks_before'].split())),int(d['debit'])) for d in csv.DictReader(f)}
assert len(jump)==108
def snapshots(w):
    state='012012'
    stock=(5,8,5,5,8,5)
    for j in w:
        if (state,j) not in jump:return
        c,d=jump[state,j];assert stock==c
        c=list(c)
        c[j]-=d;c[j-1]+=d
        stock=tuple(c)
        assert sum(c[k] for k in [1,5,0])==sum(c[k] for k in [2,4,3])==18
        x,y=c[1]+c[2],c[5]+c[4]
        yield stock,(F(x,max(x,y)),F(y,max(x,y)))
        state=state[:j]+str((int(state[j])-1)%3)+state[j+1:]
def words():
    for w in itertools.permutations(range(6)):
        rows=list(snapshots(w))
        if len(rows)==6:yield ''.join(map(str,w)),rows
def digits(rows):
    return tuple(104*(x-y) for _,(x,y) in rows)
D=defaultdict(list)
for w,rows in words():D[digits(rows)].append(w)
def exact_predict(M3,M5,M6):
    """Take three pairs of exact rationals. Zero initial contact memories.
    Returns the implied carry and write factors and all compatible input words
    on the contrast channel. Full paired consistency is checked for a zero start.
    """
    L,T,U=[tuple(map(F,row)) for row in (M3,M5,M6)]
    diff=lambda m:m[0]-m[1]
    if not diff(T):raise ValueError('Zero fifth contrast, outside this test')
    p=diff(U)/diff(T);q=U[0]-p*T[0]
    if not (0<p and 0<q and p+q<1):raise ValueError('Outside the strict blend family')
    def ok(d):
        m=(0,0)
        for n,x in enumerate(d,1):
            e=(1+F(min(0,x),104),1-F(max(0,x),104))
            m=tuple(p*h+q*r for h,r in zip(m,e))
            if n in (3,5,6) and m!={3:L,5:T,6:U}[n]:return False
        return True
    return p,q,[w for d in D if ok(d) for w in D[d]]
if __name__=='__main__':
    p,q=s.symbols('p q',positive=True)
    def contrast(d,n):return s.expand(sum(s.Integer(t)*p**(n-i-1) for i,t in enumerate(d[:n])))
    assert len(D)==14 and sum(map(len,D.values()))==20
    assert sorted(map(len,D.values()))==[1]*8+[2]*6
    values=[24*(1-p**2),24*(1+p**2),24*(1+p**2)+39*p,39+39*p+24*p**2]
    assert [s.expand(y-x) for x,y in zip(values,values[1:])]==[48*p*p,39*p,s.Integer(15)]
    polynomials={s.expand(sign*v):sign for sign in (1,-1) for v in values}
    assert set(polynomials)=={contrast(d,3) for d in D}
    assert len({(contrast(d,3),d[3]) for d in D})==14
    for d,w in D.items():
        assert all(v>=-39 and v<=39 for v in d) and d[4:]==(0,0)
        assert d[3] in (0,24*polynomials[contrast(d,3)])
        assert s.expand(contrast(d,5)-p**2*contrast(d,3)-p*d[3])==0
        assert s.cancel(contrast(d,6)/contrast(d,5))==p
        if len(w)>1:assert w[0][:4]==w[1][:4] and set(w[0][4:])=={'2','5'}
    print('PASS 20 orders, 14 gross exposure streams. Strictly ordered third-contrast magnitudes for 0<p<1.')
    print('PASS every stream has nonzero fifth contrast, p equals the sixth to fifth ratio, fourth input recovered without a chosen fraction.')
    pairs=defaultdict(list)
    for d,t in itertools.combinations(D,2):
        factors=s.factor_list(contrast(d,6)-contrast(t,6))[1]
        for g,m in factors:
            if g.subs(p,0)*g.subs(p,1)!=0 and s.Poly(g,p).count_roots(0,1):
                pairs[g].append((d,t))
    assert set(pairs)=={13*p**2-8,16*p**3+13*p**2-8,2*p**3-1}
    assert all(len(v)==2 for v in pairs.values())
    print('PASS final contrast alone has three exceptional carry values. These are collisions, not calibrated parameters.')
    for n,d in enumerate(D):
        # Exact arithmetic stress tests, not physical settings.
        a=F(n+1,len(D)+1); b=F(len(D)-n,len(D)+1)
        carry=(1-a)*b;write=a*b
        mem=(0,0);sample=[]
        for i,x in enumerate(d,1):
            E=(1+F(min(0,x),104),1-F(max(0,x),104))
            mem=tuple(carry*m+write*e for m,e in zip(mem,E))
            if i in (3,5,6):sample.append(mem)
        assert exact_predict(*sample)==(carry,write,D[d])
    print('PASS exact inverse on all classes with distinct rational test inputs, independent of the runner example.')

