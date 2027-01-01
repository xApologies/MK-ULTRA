"""Two functorial observations, joint receipts and a finite cone test. Diagnostic only."""
from pathlib import Path
from itertools import product
import sys
from paired_probe import START, P as left, Q as right, moves, trace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'01_New_results/A_Winding'))
from winding import s, B, edges
if not __debug__:raise RuntimeError('Enable assertions')
Z=START
a,b=left,right
# Rooted at the given h. Each edge names its receiving state here, and the
# full tuple records the branch. This suffices only for this simple graph.
assert {y for edge,y in moves(Z,0,7) if edge=='B'}>={a,b}
def words(h):
    yield h
    if len(h)<2:
        for edge,y in moves(h[-1] if h else Z,0,7):
            if h or y in (a,b):
                yield from words(h+(y,))
def read(h,rich):return tuple(y if rich else y[:2] for y in h)
tree=set(words(()))
for h in tree:
    for j in range(len(h)+1):
        assert h[:j] in tree
        for rich in (False,True):
            assert read(h[:j],rich)==read(h,rich)[:j]
for y in (a,b):
    assert trace('identity',y)['prefix_test']=='preserved'
    assert trace('missing_map',y)['prefix_test']=='unknown'
assert read((a,),False)==read((b,),False) and read((a,),True)!=read((b,),True)
def row(y):return {h[1][:2] for h in tree if len(h)==2 and h[0]==y}
assert row(a)-row(b)=={(5,1)} and row(b)-row(a)=={(1,5)}
print('Two-step parent tree objects',len(tree),'immediate row sizes',len(row(a)),len(row(b)))
# Trial map. Store the two literal white coordinates at two cell sites,
# others at the unit baseline. Use the same placement for each comparison.
d=s.eye(33)[:,[31,32,0]]
cut=B[1:,:]
def cone(y,i,j):
    p=[s.S.One]*24
    p[i],p[j]=s.Rational(y[2],7),s.Rational(y[3],7)
    K=s.diag(*[(p[l]+p[r])/2 for l,r in edges])
    R=d-cut.T*(cut*K*cut.T).inv()*cut*K*d
    assert cut*K*R==s.zeros(23,3)
    C=R.T*K*R
    assert C.is_positive_definite
    return C
for i,j in ((0,1),(5,6)):
    U,V=cone(a,i,j),cone(b,i,j)
    ratio=U[0,0]*V[1,1]-V[0,0]*U[1,1]
    assert (U==V)==(i==5)
    assert (ratio==0)==(i==5)
    print('site pair',i,j,'equal cones',U==V,'cross product',ratio)
print('PASS. Common diagnostic read and receipts. No physical placement asserted.')
