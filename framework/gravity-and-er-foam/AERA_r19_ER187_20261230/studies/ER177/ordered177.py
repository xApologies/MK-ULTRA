"""ER177. Conditional R61 label records, at completed comparisons only.

These calculations choose no sector widths, rate, physical trajectory or
preference between the two orientations. They test possible consecutive
comparisons using the six-color cyclic adjacency and truncated toy readout.
One step per changed coordinate is the comparison convention. A two-role
comparison requires an independently admitted joint update. The four
lower positions in order are s,t,b0,b1. A,X,Y are read in the upper
argument order of ER153. Z is a separate, optional upper use at u.
"""
from collections import Counter, defaultdict
from itertools import product

C=range(1,7)  # R,O,Y,G,B,V. R61 sections 3,4,5
def toy(a,b):
    return (a+b)//2

def profiles(x):
    a,b,c,d=x
    return ((a,b),(a,d),(c,b))

def read(x):
    return tuple(toy(*p) for p in profiles(x))

def adjacent(a,b):
    return (a-b)%6 in (1,5)

def changes(x,y):
    return {i for i,(v,w) in enumerate(zip(x,y)) if v!=w}

def main():
    if not __debug__:
        raise RuntimeError('Use Python without -O.')
    allcuts=list(product(C,repeat=4))
    allrows={profiles(x) for x in allcuts}
    assert len(allcuts)==len(allrows)==1296
    assert all(A[0]==X[0] and A[1]==Y[1] for A,X,Y in allrows)
    assert all((A[0],A[1],Y[0],X[1])==x for x in allcuts for A,X,Y in [profiles(x)])
    one_step=[(x,(z,*x[1:])) for x in allcuts for z in C if adjacent(x[0],z)]
    assert len(one_step)==2592
    for x,y in one_step:
        A,X,Y=profiles(x)
        Ap,Xp,Yp=profiles(y)
        assert Yp==Y and Xp!=X and Ap!=A
        assert (A,Xp,Y) not in allrows and (Ap,X,Y) not in allrows
    print('PASS Distinct records. All 1,296 lower assignments recoverable. 2,592 candidate oriented s steps. Updating one copy of the changed role alone fails.')
    strict={x for x in allcuts if len(set(profiles(x)))==1}
    assert len(strict)==36
    assert all(y not in strict for x,y in one_step if x in strict)
    diag={(x,y) for x,y in product(strict,repeat=2) if x[1]==y[1] and adjacent(x[0],y[0])}
    assert len(diag)==72 and all(changes(x,y)=={0,2} for x,y in diag)
    print('PASS Single exact pair. 36 starts, zero changes of s with B fixed, 72 paired s,b0 cyclic comparisons with fixed t,b1.')
    coarse={x:read(x)[0] for x in allcuts if len(set(read(x)))==1}
    levels=Counter(coarse.values())
    assert [levels[y] for y in C]==[8,24,40,32,16,1] and len(coarse)==121
    for b,c,d in product(C,repeat=3):
        y=toy(c,b)
        allowed={a for a in C if (a,b,c,d) in coarse}
        assert allowed==set(C)&{2*y-b,2*y+1-b}&{2*y-d,2*y+1-d}
    hidden=[(x,y) for x,y in one_step if x in coarse and y in coarse]
    assert len(hidden)==60
    assert all(coarse[x]==coarse[y] and x[1]==x[3] and abs(x[0]-y[0])==1 for x,y in hidden)
    print('PASS Common toy read. 121 starts with multiplicities', [levels[y] for y in C], 'and 60 s-only changes invisible at u.')
    visible=Counter()
    bfixed=set()
    for x,y in product(coarse,repeat=2):
        if coarse[x]==coarse[y]: continue
        support=changes(x,y)
        assert all(support & e for e in ({0,1},{0,3},{2,1}))
        if len(support)!=2 or not all(adjacent(x[k],y[k]) for k in support): continue
        visible[tuple(sorted(support))]+=1
        if x[2:]==y[2:]:
            assert support=={0,1} and abs(coarse[x]-coarse[y])==1
            assert y[0]-x[0]==y[1]-x[1]==coarse[y]-coarse[x]
            for z in ((x[0],y[1],*x[2:]),(y[0],x[1],*x[2:])):
                assert z not in coarse
            bfixed.add((x,y))
    assert visible=={(0,1):50,(0,2):42,(1,3):42}
    predicted=set()
    parity=Counter()
    for c,d in product(C,repeat=2):
        h=1 if (c+d)%2 else -1
        if c+h in C and d+h in C:
            x=(c,d,c,d)
            y=(c+h,d+h,c,d)
            predicted.update([(x,y),(y,x)])
            parity[h]+=1
    assert bfixed==predicted and parity=={-1:13,1:12}
    both={(x,y) for x,y in bfixed if toy(*x[2:])==coarse[x] and toy(*y[2:])==coarse[y]}
    assert not both
    print('PASS Differently colored comparisons with each changed role cyclically adjacent and two roles moving. Counts for s,t | s,b0 | t,b1',visible[(0,1)],visible[(0,2)],visible[(1,3)])
    print('PASS Both B labels fixed. The 13 even and 12 odd pairs give 50 directed joint comparisons. No single-role resolved intermediate. No visible change if Z must also agree.')
    x=(2,4,2,4)
    assert (x,(3,4,2,4)) in hidden
    assert (x,(1,3,2,4)) in bfixed
    print('PASS Examples: O,G,O,G to Y,G,O,G retains Yellow. O,G,O,G to R,Y,O,G changes Yellow to Orange.')
if __name__=='__main__':
    main()
