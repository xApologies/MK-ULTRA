"""Conditional pair reevaluation, with unchanged affinities.
Independent, no assigned physical values. Variables p=kappa*a, q=kappa*b.
"""

from collections import defaultdict

def add(*sums):
    t=defaultdict(int)
    for s in sums:
        for k,v in s.items():t[k]+=v
    return {k:v for k,v in t.items() if v}

def neg(s):return {k:-v for k,v in s.items()}
def factor(s,f):
    return {tuple(sorted(k+(f,))):v for k,v in s.items()}

def exchange(S,i,j,symbol):
    X=list(S)
    current=factor(add(X[i],neg(X[j])),symbol)
    X[i]=add(X[i],neg(current))
    X[j]=add(X[j],current)
    return X,current

def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    state=[{(j,):1} for j in 'ABC']
    ab,x=exchange(state,0,1,'p')
    bc,y=exchange(state,1,2,'q')
    fwd,second=exchange(ab,1,2,'q')
    rev,last=exchange(bc,0,1,'p')
    qx=factor(x,'q')
    py=factor(y,'p')
    assert second==add(y,qx)
    assert last==add(x,py)
    assert [add(a,neg(b)) for a,b in zip(fwd,rev)]==[py,neg(add(py,qx)),qx]
    simultaneous=[ab[0],add(state[1],x,neg(y)),bc[2]]
    assert all(add(*s)==add(*state) for s in (ab,bc,fwd,rev,simultaneous))
    assert add(fwd[2],neg(simultaneous[2]))==qx
    assert rev[2]==simultaneous[2]
    print('PASS symbolic serial order difference (p*y,-p*y-q*x,q*x) and simultaneous comparison.')
    print('Scope: two admitted pair maps with unchanged affinities and recomputed local flux, not a selected schedule.')

if __name__=='__main__':verify()
