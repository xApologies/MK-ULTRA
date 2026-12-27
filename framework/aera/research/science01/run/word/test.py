"""New, exact-rational checks. No scientific inputs or third-party imports."""
from fractions import Fraction as Q
from pathlib import Path
import itertools, json, sys
if len(sys.argv)!=2 or not __debug__: raise SystemExit('python -B run/word/test.py NEW_DIRECTORY')
out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True)
def tr(m): return sum(row[i] for i,row in enumerate(m))
def mm(x,y): return [[sum(a*b for a,b in zip(row,col)) for col in zip(*y)] for row in x]
def eye(n): return [[int(i==j) for i in range(n)] for j in range(n)]
def lift(x,d): # d^2 times the symmetric-square action of T(x/d)
    return [[x*x,-2*x*d,d*d],[x*d,-d*d,0],[d*d,0,0]]
def witness(den,lam):
    d=den*den
    a,b=2*d-(1+lam),2*d-5
    assert abs(a)<2*d and abs(b)<2*d and a!=b
    L=[lift(x,d) for x in (a,b)]
    K=[[i+j for i,j in zip(r,s)] for r,s in zip(*L)]
    scale=2*d*d
    powers=[eye(3)]
    for n in range(1,2001):
        powers.append(mm(K,powers[-1]))
        if n%2==0 and tr(powers[-1])>3*scale**n:break
    else: raise ArithmeticError('finite search limit')
    P=eye(3);F=eye(2);w=''
    for j in range(n):
        choices=[mm(M,P) for M in L]
        scores=[tr(mm(powers[n-j-1],p)) for p in choices]
        assert sum(scores)==tr(mm(powers[n-j],P))
        i=int(scores[1]>scores[0])
        P=choices[i];w+='AB'[i]
        F=mm([[(a,b)[i],-d],[d,0]],F)
    D=d**n
    assert tr(P)==tr(F)**2-D**2
    assert F[0][0]*F[1][1]-F[0][1]*F[1][0]==D**2
    assert abs(tr(F))>2*D
    return dict(s='1/'+str(den),lambda_cell=lam,steps=n,word=w,
                lifted_average_trace=str(Q(tr(powers[-1]),scale**n)),
                period_trace=str(Q(tr(F),D)))
def test_forms():
    # Check alternating quadratic forms on a rational mesh, both phases
    for j in range(257):
        a=Q(5,12)+Q(4,3)*Q(j,256);b=Q(3,4)
        H=lambda a,b:[[a,-a*b/2],[-a*b/2,b]]
        for x,y in [(a,b),(b,a)]:
            M=[[x,-1],[1,0]]
            assert mm(mm(list(zip(*M)),H(y,x)),M)==H(x,y)
        assert (a+b)**2<=Q(6400,903)*a*b*(1-a*b/4)
    # Triple-angle roots at q=2*pi/9
    poly=lambda z:z**3-3*z+1
    assert poly(Q(153,100))<0<poly(Q(154,100))
    b=Q(3,4); low=2-(1+Q(47,100))/4;high=2-(1+Q(46,100))/4
    assert 0<low*b<=high*b<4 and high*b<2
    assert (high*b)**2-(low+b)**2+2<-2
    y=1-Q(4,66)**2
    assert 8*y-8*y*y/3>Q(41,9)
    # Genuine scalar versus defective cases at trace -2
    for b in [0,Q(3,4)]:
        F=mm([[b,-1],[1,0]],[[0,-1],[1,0]])
        assert tr(F)==-2
        assert (F==[[-1,0],[0,-1]])==(b==0)
    # Independent brute-force minimal word at spatially constant hidden mode
    for n in range(1,12):
        for word in itertools.product('AB',repeat=n):
            t=eye(2)
            for c in word:t=mm([[7 if c=='A' else 3,-4],[4,0]],t)
            if abs(tr(t))>2*4**n:
                return dict(s='1/2',lambda_cell=0,shortest=''.join(word),trace=str(Q(tr(t),4**n)))
    raise AssertionError('no short word')
data=dict(brute_force=test_forms(),certificates=[witness(d,l) for l,d in [(0,2),(0,4),(0,8),(0,16),(3,2),(3,4)]])
with (out/'exact.json').open('x',encoding='utf8',newline='\n') as f:
    json.dump(data,f,indent=2)
    f.write('\n')
print('6 exact certificates and interval checks passed')
