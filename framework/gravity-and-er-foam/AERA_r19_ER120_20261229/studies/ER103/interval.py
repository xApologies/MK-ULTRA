"""Purely mathematical exact enclosure of the H2 reconstruction T2 conductivities.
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
    for axis in range(3):
        totals=[]
        for p in sites:
            l,r=ranges[p]
            low=high=0
            for j in (p[axis]-1,p[axis]+1):
                if 0<=j<32:
                    a,b=ranges[p[:axis]+(j,)+p[axis+1:]]
                    low+=l+a
                    high+=r+b
            totals.append((low,high))
        totals.sort()
        gap=min(a-b for (_,b),(a,_) in zip(totals,totals[1:]))
        assert gap>0
        print('PASS disjoint exact enclosures',axis,len(totals),'minimum gap =',gap,'/ 2^',bits)


    # All loads are dyadics. Represent them exactly on one common grid.
    # At scale T^2, enclose both the new load and gross non-self arrivals.
    assert all(0<=x<=1 for x in load.flat)
    initial={p:int(T*rational(load[p])) for p in sites}
    assert all(F(initial[p],T)==rational(load[p]) for p in sites)
    new={}
    g3=settings['T3']['environmental_effects']['propagation_reinforcement']
    assert 0<h<=1 and 0<g3<=1 and max(h,g3)*F('1.1')<1
    # The clipped nonnegative environmental factor and fixed local
    # admissibility give a row sum <= 1.1*g3 for outgoing T3 strengths.
    stay=1-F('1.1')*g3
    slack=[]
    for p in sites:
        lo=hi=T*initial[p]
        gross=0
        for axis in range(3):
            for t in (p[axis]+1,p[axis]-1):
                if not 0<=t<32: continue
                j=p[:axis]+(t,)+p[axis+1:]
                x,y=(a+b for a,b in zip(ranges[p],ranges[j]))
                assert x>0
                gap=initial[j]-initial[p]
                gross+=y*initial[j]
                lo+=min(x*gap,y*gap)
                hi+=max(x*gap,y*gap)
        new[p]=lo,hi
        assert lo>=0
        if p[1]%2==0 and p[0]%2!=p[2]%2:
            slack.append(stay*lo-gross)
    assert len(slack)==8192 and min(slack)>0
    print('PASS outward-rounded gross arrivals fit with all T3 departures at every queried middle')
    print('Certified lower bound using 1.1 g3 for departures',float(min(slack)/T**2))
    # M3 is positive on all N6 pairs by (unchanged) zero set of
    # conductivity. Only the T2 field differences decide its net direction.
    def compare(v,w):
        if new[v][0]>new[w][1]:return 1
        if new[v][1]<new[w][0]:return -1
        raise ArithmeticError('T3 field ordering unresolved')
    starts=[p for p in sites if not any(j%2 for j in p)]
    for shifts,expected in [([1],[3062,10,10,1014]),([-1,1],[11496,155,153,3572])]:
        counts=[0]*4
        no_joint=0
        for x,y,z in starts:
            s=(x,y,z)
            choices=set()
            for dx,dz in product(shifts,repeat=2):
                t=(x+dx,y,z+dz)
                if t not in initial:continue
                b,c=(x+dx,y,z),(x,y,z+dz)
                signs=[compare(m,t) for m in (b,c)]
                flag=sum(1<<i for i,m in enumerate((b,c)) if initial[s]>initial[m] and signs[i]>0)
                counts[flag]+=1
                choices.add(flag)
            no_joint+=int(1 in choices and 2 in choices and 3 not in choices)
        assert counts==expected and no_joint==(0 if len(shifts)==1 else 10)
        print('PASS certified directional counts',counts,'separate-only starts',no_joint)

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run without -O")
    S=Path(__file__).resolve().parent/'archive'
    enclosed(S/'hydrogen_v2_source_projection_4d.npy',S/'hydrogen_v2_chirality_field.npy',
             S/'er_foam_chirality_tensor_7x2x2x2x2x2.npy',S/'hydrogen_v2_manifest.json',S/'phase3_ready_pipeline.json')
