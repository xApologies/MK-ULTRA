"""Exact coefficient comparison in the N.7b simultaneous four-host specialization.
Letters are indeterminates, never parameters selected for a physical state.
"""
from itertools import product
from collections import Counter
def clean(D):return Counter({k:v for k,v in D.items() if v})
def lit(s):return Counter({s:1})
def add(*terms):
    h=Counter()
    for t in terms:h.update(t)
    return clean(h)
def neg(u):return Counter({a:-c for a,c in u.items()})
def sub(a,b):return add(a,neg(b))
def mul(*terms):
    h=lit('')
    for t in terms:
        g=Counter()
        for a,c in h.items():
            for b,d in t.items():g[''.join(sorted(a+b))]+=c*d
        h=clean(g)
    return h
def linear(data,pattern):
    return add(*(x if b=='+' else neg(x) for x,b in zip(data,pattern)))
def update(C,weights):
    out=list(C)
    for (i,j),a in zip(links,weights):
        step=mul(k,a,sub(C[j],C[i]))
        out[i]=add(out[i],step)
        out[j]=sub(out[j],step)
    return out
def powers(C,weights):
    # Squaring removes the absolute value in each edge contribution.
    return [mul(a,a,sub(C[i],C[j]),sub(C[i],C[j])) for (i,j),a in zip(links,weights)]
def parity(f):return tuple(f[i]^f[j] for i,j in links)
links=((0,1),(3,2),(0,3),(1,2))
C=tuple(map(lit,'ABCD'))
alpha,beta,gamma,k=map(lit,'abgk')
signs=('+-+-','++--','+--+')
U,R,T=(linear(C,x) for x in signs)
def factor(w):
    t=mul(k,w)
    return sub(sub(lit(''),t),t)
def verify():
    w=(alpha,beta,gamma,gamma)
    d1,d2,d3,d4=powers(C,w)
    assert sub(d3,d4)==mul(gamma,gamma,U,R)
    changed=update(C,w)
    assert linear(changed,signs[1])==mul(R,factor(gamma))
    assert add(*changed)==add(*C)
    print('Independent P1 and P2 affinities. Matched P3/P4. Stress difference of squares, pair contrast and total verified.')
    w=(alpha,alpha,gamma,gamma)
    d1,d2,d3,d4=powers(C,w)
    assert sub(d1,d2)==mul(alpha,alpha,U,T)
    changed=update(C,w)
    for pattern,var,weight in zip(signs,(U,R,T),(add(alpha,gamma),gamma,alpha)):
        assert linear(changed,pattern)==mul(var,factor(weight))
    print('Both opposite pairs matched. All three signed mode updates and both stress factorizations verified.')
    for f in product([False,True],repeat=4):
        A,B,Cc,D=f
        p1,p2,p3,p4=parity(f)
        if (A==B and Cc==D) or (A==D and B==Cc):
            assert p1==p2 and p3==p4 and not (p1 and p4)
    # Ordinal sign checks of the two incoming differences for positive affinity pairs.
    # The sign of a difference of nonnegative quantities agrees with that of the squared difference.
    for u,r,t in product((-1,0,1),repeat=3):
        high=u*t>0 and u*r<0
        low=u*t<0 and u*r>0
        assert (high or low)==(u!=0 and r*t<0)
    print('All indicator patterns and abstract sign triples checked. The threshold is undetermined.')
if __name__=='__main__':verify()
