"""Reconstruct the class plane from crossing membership and test stock capacity."""
import csv
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import sympy as S
if not __debug__: raise RuntimeError('Enable assertions')
root=Path(__file__).resolve().parents[1]/'input'
def read(name):
    with (root/(name+'.csv')).open(newline='') as stream:
        return list(csv.DictReader(stream))
J={(int(a['j']),int(a['n'])):a for a in read('joint_history')}
L={(int(a['label']),int(a['n'])):a for a in read('strand_history')}
rules=read('decisions')
for route in range(1,8):
    rule={(int(a['s']),a['past'],int(a['r'])):(a['next'],int(a['new_s']),a['new_past'],int(a['new_r']))
          for a in rules if int(a['row'])==route}
    assert len(rule)==18
    occ=defaultdict(Counter);sent=defaultdict(Counter);received=defaultdict(Counter)
    crossed=defaultdict(list)
    B=S.zeros(108,36)
    for i in range(36):
        j0=j=int(L[i,0]['j']);h=''
        for n in range(18):
            p=(j-n)%3;r=(i//2+n)%3
            if n<2:act=L[i,n]['move_or_wait']
            else:act,pnew,hnew,rnew=rule[p,h,r]
            m=int(act=='M');k=(j-m)%6;h=(h+act)[-2:];rr=(r+1)%3
            if n>=2:assert (pnew,hnew,rnew)==((k-n-1)%3,h,rr)
            if route==5:assert (j,act,k)==(int(L[i,n]['j']),L[i,n]['move_or_wait'],int(L[i,n]['arrival_j']))
            occ[j,n][r]+=1
            B[6*n+j,i]=1
            if m:
                sent[j,n][r]+=1;received[k,n][rr]+=1
                crossed[j,n].append((i,r,rr))
            j=k
        assert j==j0
    assert len(crossed)==72
    if route==5:assert crossed[2,2]==[(12,2,0),(22,1,2),(32,0,1)]
    F=S.Matrix([[int(i in [c[0] for c in crossed[j,n]]) for i in range(36)] for n in range(18) for j in range(6) if (j,n) in crossed])
    C=S.Matrix(36,2,lambda i,j:int((i//2)%3==j)-int((i//2)%3==2))
    assert F*C==S.zeros(72,2)
    W=S.Matrix.hstack(*F.nullspace())
    expected=2 if route!=7 else 4
    assert W.shape==(36,expected)
    P=W*(W.T*W).inv()*W.T
    assert P==P.T and P*P==P
    # Projector rows cluster the occurrences without the inherited class codes.
    groups=Counter(tuple(P[k,:]) for k in range(36))
    assert set(groups.values())=={24//expected} and len(groups)==3*expected//2
    if route<7:
        assert P==S.Matrix(36,36,lambda i,k:S.Rational(3*int(i//2%3==k//2%3)-1,36))
        assert B*C==S.Matrix(108,2,lambda i,k:-int((2-i)%3==k)+int((2-i)%3==2))
    else:
        for i in range(36):
            assert Counter(P[i,:])=={0:18,S.Rational(-1,18):12,S.Rational(1,9):6}
            assert all(P[i,k]==0 or (P[i,k]>0)==(i//2%3==k//2%3) for k in range(36))
        E=S.Matrix(18,36,lambda i,k:int(k//2==i))
        assert (E*W).rank()==2
    # Site totals are constant in time on the kernel. One absolute cut resolves it.
    assert (B[6:,:]-B[:-6,:])*W==S.zeros(102,expected)
    assert (B[:6,:]*W).rank()==expected
    assert ((B[1:6,:]-B[:5,:])*W).rank()==expected
    length=[9,9,11,9,9,9,13][route-1]
    for n in range(18):
        rotated=F[4*n:,:].col_join(F[:4*n,:])
        piv=rotated.T.rref()[1]
        assert len(piv)==36-expected and max(piv)//4+1==length
    # At every crossing the normalized projected rows form an equilateral triple.
    for (j,n),members in crossed.items():
        idx=[i for i,_,_ in members]
        assert P.extract(idx,idx)==(3*S.eye(3)-S.ones(3))*S.Rational(expected,72)
    # Test modal per-class holding stock versus the number of waiters.
    failures=[]
    for j,n in product(range(6),range(18)):
        p=(j-n)%3
        for r in range(3):
            incoming=S.Rational(5,3)+int(p==1)
            held=incoming-sent[j,n][r]
            assert held>0
            if occ[j,n][r]==sent[j,n][r]:
                assert (p,r,held)==(0,2,S.Rational(2,3))
                failures.append((j,n,(r-n)%3))
    assert len(failures)==36 and Counter(t for j,n,t in failures)=={0:12,1:12,2:12}
    print('PASS route',route,'rank',36-expected,'window',length,'projector classes',len(groups),'empty waiting slots',len(failures))
