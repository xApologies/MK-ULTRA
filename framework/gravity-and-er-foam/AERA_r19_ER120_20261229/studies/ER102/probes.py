"""ER102. Four profiles on the same closed symmetric nonnegative graph.
The supplied data may be symbolic exact real expressions. Diagnostics do
not prove that the profiles are admitted, that vertices are physical, or
that a response is a History event. No fitted coefficient.
"""
from itertools import combinations,product
import sympy as s

V=tuple(range(8))
pairs=list(combinations(V,2))
edges=[(i,j) for i,j in pairs if (i^j).bit_count()==1]
bits=(4,2,1)
profiles=[s.Matrix([int(bool(i&b)) for i in V]) for b in bits]
profiles.append(s.Matrix([int(i.bit_count()%2==0) for i in V]))
def zero(a):return all(s.expand(x)==0 for x in a)
def check(test,label):
    if not test:raise AssertionError(label)
    print('PASS',label)
def lap(A):return s.diag(*list(A*s.ones(8,1)))-A
def probe(f,Y):
    """Input f is binary. Y is L f or GraphSpeed squared times L f."""
    return s.Matrix([(2*f[i]-1)*Y[i] for i in V])
def audit(responses):
    """Return row excesses and one-bit edge candidates from x,y,z,n outputs.
    First verify the declared operator family and the assumptions of pp.12-13.
    Check that excesses vanish exactly, edge candidates agree across endpoints
    and are nonnegative. This function exposes the checks, without deciding
    signs of arbitrary symbols or rounding inexact input.
    """
    if len(responses)!=4 or not all(len(r)==8 for r in responses):
        raise ValueError('Need four eight-entry output arrays ordered x,y,z,n')
    x,y,z,n=(probe(f,r) for f,r in zip(profiles,responses))
    out={(i,i^b):r[i] for b,r in zip(bits,(x,y,z)) for i in V}
    return (x+y+z-n).applyfunc(s.expand),out

if __name__=='__main__':
    W=s.zeros(8)
    for i,j in pairs:W[i,j]=W[j,i]=s.Symbol('k%d%d'%(i,j),nonnegative=True)
    L=lap(W)
    vals=[L*f for f in profiles]
    delta,_=audit(vals)
    bad=s.Matrix([sum(W[i,j] for j in V if (i^j).bit_count()>1) for i in V])
    check(zero(delta-2*bad),'all 28 symbolic pairs give twice the forbidden weight in each row')
    energy=sum((f.T*L*f)[0] for f in profiles[:3])-(profiles[3].T*L*profiles[3])[0]
    check(s.expand(energy-sum(bad))==0,'the scalar energy difference counts each forbidden weight twice')
    check(all((i^j).bit_count()-int(profiles[3][i]!=profiles[3][j])==2*int((i,j) not in edges)
              for i,j in pairs),'the test separates the 12 single-bit from the 16 other pairs')
    A=W.subs({W[i,j]:0 for i,j in pairs if (i,j) not in edges})
    G=lap(A)
    out=[G*f for f in profiles]
    err,row=audit(out)
    check(zero(err) and all(row[i,j]==A[i,j]==row[j,i] for i,j in row),
          'every symbolic link is recovered in both directions on one-bit support')
    check(all(s.expand(probe(profiles[3],out[3])[i]-row[i,i^4]-row[i,i^1]-row[i,i^2])==0 for i in V),
          'given the support restriction, y can be recovered by subtraction')
    def rank(fs):
        return s.Matrix.vstack(*(G*f for f in fs)).jacobian([W[i,j] for i,j in edges]).rank()
    check(rank([profiles[3],profiles[2]])==10 and rank([profiles[3],profiles[2],profiles[0]])==12,
          'occupancy and layer give rank ten, adding x gives rank twelve on the cube')
    P=row[0,4]*row[5,4]
    Q=row[0,1]*row[5,1]
    check(s.expand(((2*s.eye(8)-G)**2-s.eye(8))[5,0]-P-Q)==0,
          'the two endpoint products reproduce the two-step fixed-graph wave response')
    # No direct edge from start to target. Two operators require two records.
    B=G.subs({A[i,j]:s.Symbol('q%d%d'%(i,j),nonnegative=True) for i,j in edges})
    _,nextrow=audit([B*f for f in profiles])
    check(s.expand(((2*s.eye(8)-B)*(2*s.eye(8)-G)-s.eye(8))[5,0]
                   -sum(row[0,u]*nextrow[5,u] for u in (4,1)))==0,
          'ordered wave products use slot zero at the start and slot one at the target')
    counts=[0,0,0]
    for mask in product(range(2),repeat=12):
        S={e for e,m in zip(edges,mask) if m}
        def r(i,b):return sum(1 for e in S if i in e and (e[0]^e[1])==b)
        paths=[i for i in V if (0,i) in S and tuple(sorted((5,i))) in S]
        via=[b for b,l in ((4,1),(1,4)) if r(0,b)*r(5,l)]
        if set(paths)!=set(via):raise AssertionError(S)
        counts[len(paths)]+=1
    check(counts==[2304,1536,256],'endpoint tests agree with the path list on all 4096 supports')
    # Equal signed increments on diagonals versus sides of one square can
    # agree on x,y,z when n is not tested. The arbitrary positive factor
    # is common. Use these only as local contributions to a graph.
    c=s.Symbol('c',positive=True)
    def local(es):
        H=s.zeros(8)
        for i,j in es:H[i,j]=H[j,i]=c
        return lap(H)
    diff=local([(0,2),(0,4),(2,6),(4,6)])-local([(0,6),(2,4)])
    check(all(zero(diff*f) for f in profiles[:3]) and not zero(diff*profiles[3]),
          'the three coordinate profiles alone can confuse a square with its two diagonals')

