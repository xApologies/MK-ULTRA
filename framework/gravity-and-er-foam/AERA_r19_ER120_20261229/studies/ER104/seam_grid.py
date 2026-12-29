"""ER104. Exact H2 seam controls with the ER103 interval.py enclosure.
The original ER103 function prints checks without returning its intervals.
The first block here reuses that calculation to expose the per-site bounds.
T1 source arrays are treated as exact dyadic inputs. Decimal constants in the
source program are taken as exact decimals. The geometric mean is evaluated
as a square root. This check is separate from any binary64 execution.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from math import isqrt
from itertools import product

def enclosed(src,chi,er,manifest,config,bits=128):
    X=np.load(src,allow_pickle=False)
    signs=np.load(chi,allow_pickle=False)
    ER=np.load(er,allow_pickle=False)
    C=json.loads(Path(manifest).read_text())
    settings=json.loads(Path(config).read_text(),parse_float=F)['regions']
    g=settings['T1']['environmental_effects']['admissibility_amplification']
    h=settings['T2']['environmental_effects']['local_adjacency_weight']
    get=lambda n:X[C['channel_order'].index(n)]
    E=get('environment_admissibility')
    W=get('chirality_abs_admissibility')
    load=get('occupancy_load_1e')
    assert signs.shape==(32,32,32) and ER.shape==(7,2,2,2,2,2)
    sites=list(product(range(32),repeat=3))
    rational=lambda x:F(float(x))
    eps=F('1e-12')
    T=1<<bits
    mag=[abs(rational(signs[p])) for p in sites]
    env=[g*2*t*rational(load[p])/(1+2*rational(load[p])) for p,t in zip(sites,mag)]
    def norm(x):
        a,b=min(x),max(x)
        assert b-a>=eps
        return [(val-a)/(b-a) for val in x]
    M=norm(env)
    B=norm(mag)
    ranges={}
    for p,m,b in zip(sites,M,B):
        e,w=rational(E[p]),rational(W[p])
        assert 0<=e<=1 and 0<=w<=1
        q=max(eps,e)*max(eps,w)
        u=isqrt((T*T*q.numerator)//q.denominator)
        gain=rational(ER[(0,*(r%2 for r in p),int(signs[p]>=0),0)])
        d=g*b*gain
        assert 0<=d<=1
        # Include the factor h/12 on each endpoint of a link.
        a=h/12*e*(1+F('0.10')*g*m)
        assert 0<=a<=h/12*F('1.1')
        # T*a*[d+(1-d)*root(q)] enclosed by directed rounding.
        lo=a*(T*d+(1-d)*u)
        hi=lo+a*(1-d)
        ranges[p]=lo.numerator//lo.denominator,-(-hi.numerator//hi.denominator)
    assert sum(l==0 for l,r in ranges.values())==1
    assert all((l>0 or r==0) for l,r in ranges.values())
    print('PASS enclosed site strengths are positive apart from a single zero')
    # T2 initial loads are exact binary fractions. Y intervals below have
    # denominator T*T. Every N6 link has at least one positive endpoint.
    initial={p:int(T*rational(load[p])) for p in sites}
    assert all(F(initial[p],T)==rational(load[p]) and initial[p]>=0 for p in sites)
    def neighbors(p):
        for d in range(3):
            for t in (p[d]-1,p[d]+1):
                if 0<=t<32: yield p[:d]+(t,)+p[d+1:]
    Y={}
    arrivals={}
    for p in sites:
        lo=hi=T*initial[p]
        arrivals[p]={}
        for q in neighbors(p):
            a,b=(x+y for x,y in zip(ranges[p],ranges[q]))
            assert a>0
            gap=initial[q]-initial[p]
            lo+=min(a*gap,b*gap)
            hi+=max(a*gap,b*gap)
            arrivals[p][q]=(a*initial[q],b*initial[q])
        Y[p]=lo,hi
        assert lo>0

    def drop(p,q):
        if Y[p][0]>Y[q][1]:return True
        if Y[q][0]>Y[p][1]:return False
        raise ArithmeticError('unresolved ordering')

    # The T3 conductivity is nonnegative, with the same single zero,
    # so it suffices to determine the signs of Y differences.
    g3=settings['T3']['environmental_effects']['propagation_reinforcement']
    assert 0<g3*F('1.1')<1 and 0<h*F('1.1')<1
    # Local coefficient totals bounded above by 1.1 times the gain.
    empty={p for p in sites if initial[p]==0}
    assert empty==set(product([0,31],[31],[0,31]))
    # At every nonempty site, all T3 gross departures can use local stock
    # carried over from T2. Net-only departures are smaller and T2 net
    # retained stock is larger, so the construction works for either.
    slack=min((1-h*F('1.1'))*T*initial[p]-g3*F('1.1')*Y[p][1]
              for p in sites if p not in empty)
    assert slack>0
    print('PASS simultaneous stay of all incoming amounts at the 32764 initially positive sites')
    print('Certified margin lower bound',float(slack/T**2))
    for p in sorted(empty):
        assert all(drop(q,p) for q in neighbors(p))
        # Gross departures are positive, all from the preceding arrivals.
        # Each one of the three sources alone can fund all departures.
        assert len(arrivals[p])==3
        assert min(x[0] for x in arrivals[p].values())>g3*F('1.1')*Y[p][1]
    print('PASS four empty corners have no T3 net outflow, with no mandatory named gross donor')
    # At each empty corner the y neighbor can supply all departures. This
    # leaves every x,z arrival in place, so no x,z diagonal query needs a
    # positive common share. No claim that the physical ledger is chosen.
    assert all(any(p[1]!=q[1] for q in arrivals[p]) for p in empty)
    print('PASS gross departures at empty corners can all come from the y neighbor')
    print('PASS one unrestricted pairing permits zero immediate transit globally on the net ledger')

    # Lower and upper seam designations follow the local ER103 chart.
    for name,labels,expected in [('upper',(4,1,0,5),(3062,10,10,1014)),
                                  ('lower',(2,7,6,3),(3063,9,9,1015))]:
        flags=[[0]*4,[0]*4]
        dx=[];dy=[];proportional=[0,0]
        for base in product(range(0,32,2),repeat=3):
            s,t,m,n=[tuple(a+((label>>d)&1) for d,a in zip((2,1,0),base))
                     for label in labels]
            assert t not in set(neighbors(s))
            assert set(neighbors(s)) & set(neighbors(t))=={m,n}
            assert initial[s]!=initial[t] and (initial[s]>initial[t])==drop(s,t)
            dx.append(abs(initial[s]-initial[t]))
            dy.append(max(Y[s][0]-Y[t][1],Y[t][0]-Y[s][1]))
            for i,(p,q) in enumerate(((s,t),(t,s))):
                # With proportional mixing and nonzero middle stock, the
                # contribution is X_p times the sum of the two products of
                # positive archived strengths. This is positive iff X_p>0.
                proportional[i]+=int(initial[p]>0)
                f=sum(1<<j for j,r in enumerate((m,n))
                      if initial[p]>initial[r] and drop(r,q))
                # On this archive, every forward case starts with greater load.
                if f:assert initial[p]>initial[q]
                flags[i][f]+=1
        assert all(tuple(v)==expected for v in flags)
        assert min(dx)*10**9>380*T and min(dy)*10**9>380*T*T
        assert proportional==([4096]*2 if name=='upper' else [4095]*2)
        print('PASS',name,'strictly positive proportional gross contributions',proportional)
        print('PASS',name,'distinct N6 nonneighbors and unequal load in all 4096 aligned pairs')
        print('Certified initial and T2 absolute gap bounds',float(min(dx)/T),float(min(dy)/T**2))
        print('PASS',name,'disjoint forward and reverse rows [neither, first, second, both]',flags)

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run without -O")
    S=Path(__file__).resolve().parent/'archive'
    enclosed(S/'hydrogen_v2_source_projection_4d.npy',S/'hydrogen_v2_chirality_field.npy',
             S/'er_foam_chirality_tensor_7x2x2x2x2x2.npy',S/'hydrogen_v2_manifest.json',S/'phase3_ready_pipeline.json')
