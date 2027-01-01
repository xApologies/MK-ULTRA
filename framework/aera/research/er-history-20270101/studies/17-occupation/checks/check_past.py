"""Information in the last moves. Sharp local observation bounds for the seven finite routes."""
from collections import defaultdict,Counter
from itertools import product
from pathlib import Path
import csv,sympy as S
if not __debug__: raise RuntimeError("Enable assertions")
base=Path(__file__).resolve().parents[1]/'input'
T={(int(a['n']),int(a['label'])):a for a in csv.DictReader(open(base/'strand_history.csv'))}
rules=list(csv.DictReader(open(base/'decisions.csv')))
for rt in range(1,8):
  rule={(int(a['s']),a['past'],int(a['r'])):int(a['next']=='M') for a in rules if int(a['row'])==rt}
  trac={}
  for i in range(36):
    j=int(T[0,i]['j']); past=''
    for n in range(18):
        m=int(T[n,i]['move_or_wait']=='M') if n<2 else rule[(j-n)%3,past[-2:],(i//2+n)%3]
        trac[n,i]=(j,m)
        past+='M' if m else 'W'
        j=(j-m)%6
  def obs(i,n,d):return tuple(trac[u%18,i][1] for u in range(n-d,n))
  # Every cut has the same p and live class signatures, up to a permutation.
  # Validate this fact using complete words, which also determines all suffix data.
  records=[]
  for n in range(18):
    for j in range(6):
      sig=sorted(((i//2+n)%3,obs(i,n,13),trac[n,i][1]) for i in range(36) if trac[n,i][0]==j)
      if n==0 and j<3: records.append(sig)
      assert records[(j-n)%3]==sig
  n=17
  out=[]
  for d in range(14):
    vals=[];mov=[];both=[];allpairs=[]
    for j in range(6):
      group=[i for i in range(36) if trac[n,i][0]==j]
      mc=[i for i in group if trac[n,i][1]]
      bins=sorted(set(obs(i,n,d) for i in group))
      count=S.Matrix(3,len(bins),lambda t,k:sum(obs(i,n,d)==bins[k] and (i//2)%3==t for i in group))
      N=S.diag(*list(count*S.ones(len(bins),1)))
      vals.append(count.rank()==3)
      pairset={(obs(i,n,d),i//2%3) for i in group}
      allpairs.append(len(pairset)==len(bins))
      if mc:
        moves=S.Matrix(3,len(bins),lambda t,k:sum(obs(i,n,d)==bins[k] and (i//2)%3==t for i in mc))
        mov.append(moves.rank()==3)
        Q=count.col_join(moves)
        both.append(Q.rank()==Q.row_join(N.col_join(S.eye(3))).rank())
    out.append([all(k) for k in (vals,mov,both,allpairs)])
  thresholds=[z.index(True) for z in list(zip(*out))]
  assert thresholds==[[4,6,9,9],[3,3,5,5],[3,3,4,4],[4,7,7,8],[5,8,8,9],[3,4,6,8],[4,11,11,12]][rt-1]
  print("PASS anchored past for route",rt,thresholds)
  for j,n in product(range(6),range(18)):
    # Unnormalized path difference minus fixed-site difference is in the
    # span of arrival indicators, even after division by a local signed difference.
    who=[i for i in range(36) if trac[n,i][0]==j]
    got=[i for i in who if trac[(n-1)%18,i][1]]
    assert len(got) in (0,3)
    if got: assert sorted(i//2%3 for i in got)==[0,1,2]
    if (j-n)%3==0:
        assert sorted(Counter(i//2%3 for i in who).values())==[1,2,2]
        assert not got
    def q(k,n):return (-1)**(n%2)*(2 if (k-n)%3==0 else -1)
    delta=q(j,n)-q(j,n-1)
    assert delta
    for i in who:
        a=trac[(n-1)%18,i][0]
        assert (q(j,n)-q(a,n-1))==delta+int(i in got)*(q(j,n-1)-q(j+1,n-1))
print('PASS all 756 site cuts. A one-step arrival contrast contributes zero in the crossing projection')

