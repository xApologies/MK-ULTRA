"""ER147 conditional continuity calculation. Requires SymPy and ER147/records/R10_verifier.py.txt.
No registration order is asserted to be a physical update order.
"""
import contextlib, io, itertools, runpy, sys
from pathlib import Path
from sympy import symbols, expand
path=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).parent/"records/R10_verifier.py.txt")
with contextlib.redirect_stdout(io.StringIO()):
    r=runpy.run_path(str(path))
hosts=['q11','q12','q22','q21'] # A B C D
assert [r['ch2'][u] for u in ((0,0),(0,1),(1,1),(1,0))]==list('LRLR')
E={n[1:]:(hosts.index(i), hosts.index(j)) for n,i,a,j,b in r['ep']}
assert E=={'1':(0,1),'2':(3,2),'3':(0,3),'4':(1,2)}
p,q,s,t,m,d,b,c,v=symbols('p q s t m d b c v',real=True)
# p,q,s,t here include kappa.
def step(X,active):
    Y=list(X)
    for seam,w in zip('1234',(p,q,s,t)):
        if seam in active:
            i,j=E[seam]
            J=w*(X[i]-X[j])
            Y[i]-=J
            Y[j]+=J
    assert expand(sum(X)-sum(Y))==0
    return Y
def check(x,y):
    assert expand(x-y)==0, expand(x-y)
X=[m+d/2,m-d/2,m+d/2,m-d/2]
A,B,C,D=step(X,'1234')
check(B-C,d*(p+q+2*t-1))
check(D-C,d*(2*q+s+t-1))
check(B-D,d*(p-q+t-s))
A,B,C,D=step([m-v+b,m-b,m+c,m+v-c],'1234')
check(m-B,(1-2*p)*b+p*v-t*(b+c))
check(C-m,(1-2*q)*c+q*v-t*(b+c))
check(2*m-A-B,(1-2*s)*v+(s-t)*(b+c))
print("PASS. Simultaneous gap and all-time first-use cone recurrence (t = 0) verified.")
groups={
    '1423 1432 1342':p-1,
    '3142':p*(1-s)-1,
    '1243 2143 1234 2134':p+q-1,
    '1324':p+q-1-q*s*(1-p),
    '2314':p+q-1-p*s*(1-q),
    '3124 3214':(p+q)*(1-s)-1,
}
expect={word:gap for words,gap in groups.items() for word in words.split()}
all_words=set()
for word in itertools.permutations("1234"):
    Y=X.copy()
    W=''.join(word)
    _,classes,_=r['quotient'](list(r['s2'].values()),r['ep'],[int(i)-1 for i in word])
    assert r['normalized'](classes)==r['normalized'](r['cp'])
    for i in word:
        if i=='4':
            if W.index('1')<W.index('4'):
                check(Y[1]-Y[2],d*expect[W])
                all_words.add(W)
            break
        Y=step(Y,i)
assert all_words==set(expect) and len(all_words)==12
print("PASS. 24 registration words share the quotient. Conditional one-use dynamics for P1 before P4 verifies 12/12 gaps.")
for words,gap in groups.items():
    print('%-20s %s'%(words,gap))
