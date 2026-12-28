#!/usr/bin/env python3
"""aera ER95 | Exact tests and conditional predictions, Python 3.10+.
No third-party modules. Only O and the first opening X (15 to 1) are built.
Run without arguments for the checks. All numeric inputs are rational, e.g. 7/11.
Use --help for input order. Negative fractions may need quotation with a leading
space, e.g. ' -5/3', for argparse. A is the closed ER contribution on Z,
after independent subtraction, not the total squared interval. q is the full
site mean on Z=2X1+X2 in ER94 site units. A signed pair of channel readings
from the same mark is acceptable instead. Time readings are squared rates.
The return directions, fixed non-ER background, common site readout, effective
gain and comparison of states are hypotheses. These algebraic checks cannot
establish that any physical channel realizes them. No metric gain is fitted.
"""
import argparse
import json
from fractions import Fraction as F
from itertools import product

def require(flag, message):
    if not flag:
        raise ValueError(message)

def tr(A):
    return [list(row) for row in zip(*A, strict=True)]

def dot(x,y):
    return sum((a*b for a,b in zip(x,y,strict=True)), F(0))

def mm(A,B):
    cols=tr(B)
    return [[dot(x,y) for y in cols] for x in A]

def add(A,B,k=1):
    return [[a+k*b for a,b in zip(x,y,strict=True)] for x,y in zip(A,B,strict=True)]

def scale(k,A):
    return [[k*a for a in row] for row in A]

def pair(A,U):
    return mm(tr(U),mm(A,U))

def quad(A,v):
    return dot(v,[dot(x,v) for x in A])

def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]

def zeros(n,k):
    return [[F(0)]*k for _ in range(n)]

def solve(A,B):
    n=len(A)
    rows=[list(map(F,x+y)) for x,y in zip(A,B,strict=True)]
    for j in range(n):
        p=next((i for i in range(j,n) if rows[i][j]),None)
        require(p is not None,'singular system')
        rows[p],rows[j]=rows[j],rows[p]
        f=rows[j][j]
        rows[j]=[x/f for x in rows[j]]
        for i in range(n):
            if i==j or not rows[i][j]:
                continue
            f=rows[i][j]
            rows[i]=[x-f*y for x,y in zip(rows[i],rows[j])]
    return [x[n:] for x in rows]

def adjacency(n,edges):
    W=zeros(n,n)
    for i,j in edges:
        W[i][j]+=1
        W[j][i]+=1
    return W

def lap(W):
    L=scale(-1,W)
    for i,row in enumerate(W):
        L[i][i]+=sum(row)
    return L

def plus(x,y,k=1):
    return [i+k*j for i,j in zip(x,y,strict=True)]

def times(k,v):
    return [k*x for x in v]

def sub(A,rows,cols):
    return [[A[i][j] for j in cols] for i in rows]

def total(A):
    return list(map(sum,tr(A)))

def centered(U):
    q=times(F(-1,len(U)),total(U))
    return add(U,[q]*len(U))

ring=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
internal=ring+[(u+12,v+12) for u,v in ring]
contacts=[(12,0),(14,2),(16,4),(15,1)]
ports=[0,2,4,12,14,16,1,15]
sites=list(range(24))
def graph(opened):
    active=contacts[:3+int(opened)]
    W=adjacency(24,internal+active)
    # The nonreference contacts carry extra drives. Their oriented incidence
    # has +1 at the tail and -1 at the head. The drive on contact 0 is zero.
    J=[[F(int(i==tail)-int(i==head)) for tail,head in active[1:]] for i in sites]
    imposed=eye(2)+zeros(int(opened),2)
    return W,lap(W),J,imposed

def full(opened):
    W,L,J,T=graph(opened)
    # Solve all site values and contact drives together. Initially ground
    # one site, then impose the mean on the complete connected graph.
    A=[r[1:]+j for r,j in zip(L[1:],J[1:])]
    A+=[j[1:]+e for j,e in zip(tr(J),eye(len(T)))]
    sol=solve(A,zeros(23,2)+T)
    V=centered(zeros(1,2)+sol[:23])
    P=sol[23:]
    require(add(mm(L,V),mm(J,P))==zeros(24,2),'full balance')
    require(add(mm(tr(J),V),P)==T,'contact transfer')
    require(plus(V[12],V[0],-1)==[-1,-1],'reference contact')
    return V,P


r=[2,1]
A0=F(1129483,2178)
v1=F(183,66)
v15=-F(263,66)

def on_mark(U):
    return [dot(row,r) for row in U]

def er93(CO,CX):
    # The pre-existing identity from ER93, using only the two reference blocks.
    M=add(CX,CO,-F(34,33))
    return F(60893,71511)*quad(M,[2,-1])-M[0][1]

def from_pair(x0,x12):
    require(x0!=x12,'zero reference difference cannot normalize this mark')
    return F(3,2)*(x0+x12)/(x0-x12)

def closed(A,q):
    gain=A/(A0+66*q*q)
    return gain,2*gain*(v1+q)*(v15+q),F(10,33)*gain*(v1+q)

def opening(L,q):
    require(L==0 or (q!=-v1 and q!=-v15),'zero endpoint requires L=0')
    require(q!=-v15,'site 15 is zero, supply the closed ER pairing')
    return 10*L/(66*q-263)

def interval(e,x,y,z):
    require(e!=0 and min(x,y,z)>0,'need three timelike rates and nonzero step')
    out=-(z-2*y+x)/(2*e*e)
    require(out>0,'Z must be spacelike for this control')
    return out

def extension(L,S):
    I=[i for i in sites if i not in S]
    T=solve(sub(L,I,I),scale(-1,sub(L,I,S)))
    E=zeros(24,len(S))
    for i,row in zip(S+I,eye(len(S))+T,strict=True):
        E[i]=row
    return E

def schur(L,S,z):
    I=[i for i in sites if i not in S]
    B=add(L,eye(24),-z)
    return add(sub(B,S,S),mm(sub(B,S,I),solve(sub(B,I,I),sub(B,I,S))),-1)

def static_checks():
    WO,LO,JO,TO=graph(False)
    WX,LX,JX,TX=graph(True)
    V,PO=full(False)
    VX,PX=full(True)
    require(VX==V and PX[:2]==PO and scale(33,PX)==[[130,73],[73,146],[75,73]],'O/X solutions')
    require(V[:12]==scale(-1,V[12:]),'odd reference on O')
    v=on_mark(V)
    require([v[i] for i in (0,12,1,15)]==[F(3,2),-F(3,2),v1,v15],'signed sites')
    require(quad(WO,v)==A0 and sum(map(sum,WO))==66,'closed coefficient')
    so,sx=ports[:6],ports
    EO,EX=extension(LO,so),extension(LX,sx)
    P=[EO[i] for i in sx]
    expected=eye(6)+scale(F(1,2),[[1,1,0,0,0,0],[0,0,0,0,1,1]])
    require(P==expected and mm(EX,P)==EO,'shell transport')
    MO,MX=pair(eye(24),EO),pair(eye(24),EX)
    require(pair(MX,P)==MO and all(sum(x)==1 for x in P),'inertia isometry')
    require(times(2,total(MO))==[9,6,9,9,6,9],'O weights')
    require(times(2,total(MX))==[8,5,9,9,5,8,2,2],'X weights')
    require(mm([total(MX)],P)==[total(MO)],'weighted sum')
    require(add(pair(pair(WX,EX),P),pair(WO,EO),-1)==pair(add(WX,WO,-1),EO),'adjacency update')
    for L,E,S in [(LO,EO,so),(LX,EX,sx)]:
        require(mm(E,[V[i] for i in S])==V,'extension of profiles')
        I=[i for i in sites if i not in S]
        D=sub(L,I,I)
        A=solve(D,sub(L,I,S))
        M=add(eye(len(S)),mm(sub(L,S,I),solve(D,A)))
        require(M==pair(eye(24),E),'effective inertia derivative')
    K=add(LO,mm(JO,tr(JO)),-1)
    B=mm(JO,TO)
    require(K==add(LX,mm(JX,tr(JX)),-1) and B==mm(JX,TX),'controlled graph')
    require(K==lap(adjacency(24,internal+[contacts[0]])),'connectivity')
    require(mm(K,V)==scale(-1,B),'balanced static limit')
    # Check continuity at zero without deleting an arbitrary row.
    Q=scale(F(1,24),[[1]*24 for _ in sites])
    require(solve(add(K,Q),scale(-1,B))==V,'constant projector')
    for z in [F(-1),F(-1,3),F(-1,10),F(1,101),F(1,997)]:
        require(add(schur(LX,sx,z),schur(LO,sx,z),-1)==sub(add(LX,LO,-1),sx,sx),'fixed shell')
        H=add(K,eye(24),-z)
        U=solve(H,scale(-1,B))
        require(total(U)==[0,0],'spectral centering')
        for offset in [[-1,2],[F(10,33),F(20,33)]]:
            shifted=solve(H,add(scale(-1,B),[offset]*24,-z))
            require(shifted==add(U,[offset]*24),'first-order input')
            for L,J,T in [(LO,JO,TO),(LX,JX,TX)]:
                P0=add(T,mm(tr(J),U),-1)
                require(P0==add(T,mm(tr(J),shifted),-1),'contact blindness')
                require(add(mm(add(L,eye(24),-z),U),mm(J,P0))==zeros(24,2),'spectral replay')
    return V,WO,WX

def mark_checks(V,WO,WX):
    offsets=[(F(i,7),F(j,5)) for i,j in product(range(-3,4),repeat=2)]
    offsets.extend([(0,-v1),(0,-v15),(F(10,33),F(20,33))])
    count=0
    for off,gain in product(offsets,[F(1),F(-2,5),F(0),F(11,3)]):
        q=dot(off,r)
        U=add(V,[list(off)]*24)
        d=on_mark(U)
        for c in [F(-7,3),F(1),F(3,2)]:
            require(from_pair(c*d[0],c*d[12])==q,'signed pair')
        CO=scale(gain,pair(WO,U))
        CX=scale(gain,pair(WX,U))
        A=quad(CO,r)
        L=quad(add(CX,CO,-1),r)
        h=er93(CO,CX)
        require(closed(A,q)==(gain,L,h),'closed-only recovery')
        if q!=-v15:
            require(opening(L,q)==h,'opening-only recovery')
        if not q:
            require((L,h)==(F(-48129,1129483)*A,F(1830,1129483)*A),'centered ratios')
        # Non-ER metric held fixed. Distinct clock directions and nonzero cross terms.
        S=[add(scale(1000,eye(2)),C) for C in [CO,CX]]
        G=[]
        for i,e in enumerate([F(1,100),F(1,95)]):
            t=10+i
            mix=1-3*i
            a=quad(S[i],r)
            rates=[t-2*mix*k*e-a*(k*e)**2 for k in range(3)]
            G.append(interval(e,*rates))
            require(G[-1]==a,'local squared rate')
            # Unknown readings on T cancel in first differences.
            channel=[[7-j+e*k*d[j] for k in range(3)] for j in (0,12)]
            require(from_pair(*(row[1]-row[0] for row in channel))==q,'channel slopes')
        require(G[1]-G[0]==L,'local interval change')
        count+=1
    return count

H=lap(adjacency(12,ring))
coeff=[(9,-6),(F(-13,2),9),(1,-4),(0,F(1,2))]
a0=plus(eye(12)[0],eye(12)[4])
b0=eye(12)[2]
def folded(x):
    return plus(x[:12],x[12:])

def matvec(A,x):
    return [dot(row,x) for row in A]

def decode(samples,gamma,forces=None):
    """Seven absolute six-site samples, in order 0,2,4,12,14,16.
    Optionally supply seven 24-site drives. The first and last go unused.
    gamma=GraphSpeed squared. Return the full-site mean at the middle time.
    """
    require(gamma>0 and len(samples)==7 and all(len(x)==6 for x in samples),'window')
    if forces is None:
        forces=zeros(7,24)
    require(len(forces)==7 and all(len(x)==24 for x in forces),'forcing')
    A=[x[0]+x[2]+x[3]+x[5] for x in samples]
    B=[x[1]+x[4] for x in samples]
    a,b=a0,b0
    result=F(0)
    for j,(ca,cb) in enumerate(coeff):
        result+=ca*A[3-j]+cb*B[3-j]
        if j==3:
            break
        def advance(values,row):
            return [(dot(row,folded(forces[k+j]))-values[k-1]+2*values[k]-values[k+1])/gamma
                    for k in range(1,len(values)-1)]
        A,B=advance(A,a),advance(B,b)
        a,b=mm([a,b],H)
    return result/24

def dyn_checks():
    a,b=a0,b0
    one=[F(0)]*12
    for u,v in coeff:
        one=plus(plus(one,a,u),b,v)
        require(a[1]==a[3] and b[1]==b[3],'even masks')
        a,b=mm([a,b],H)
    require(one==[1]*12,'polynomial row identity')
    laps=[graph(op)[1] for op in (False,True)]
    def step(prev,x,gamma,op,f):
        return plus(plus(plus(times(2,x),prev,-1),matvec(laps[op],x),-gamma),f)
    def sample(xs):
        return [[x[j] for j in ports[:6]] for x in xs]
    count=0
    for gamma in [F(1,3),F(1,4),F(1,7)]:
        for schedule in product((0,1), repeat=6):
            for driven in [False,True]:
                xx=[[F(((7*i+11*k+i*i)%31)-12,1+k) for i in sites] for k in (0,1)]
                fs=[[F((13*i+7*k+i*k)%17-8,13) if driven else F(0) for i in sites] for k in range(8)]
                for k,op in enumerate(schedule,1):
                    xx.append(step(xx[-2],xx[-1],gamma,op,fs[k]))
                ss=sample(xx)
                c0=decode(ss[:7],gamma,fs[:7])
                c1=decode(ss[1:],gamma,fs[1:])
                require((c0,c1)==(sum(xx[3])/24,sum(xx[4])/24),'middle means')
                for k in range(4,7):
                    c0,c1=c1,2*c1-c0+sum(fs[k])/24
                require(c1==sum(xx[7])/24,'latest mean')
                count+=1
        w=[0,-1,0,-1,0,0,-2,-2,0,1,2,1]*2
        # Identical even profiles make the first-open edge invisible throughout.
        for drift in [False,True]:
            xs={0:times(F(0 if drift else 1),w),1:times(F(1),w)}
            for k in range(1,5):
                xs[k+1]=step(xs[k-1],xs[k],gamma,k%2,[0]*24)
            for k in range(0,-4,-1):
                xs[k-1]=step(xs[k+1],xs[k],gamma,k%2,[0]*24)
            rng=range(-3 if drift else -2,4)
            require(sample([xs[i] for i in rng])==zeros(len(rng),6),'indistinguishable observations')
            require(sum(xs[3])/24==(-F(1,2) if drift else -F(1,6)),'missing mean')
            require(decode(sample([xs[i] for i in range(-3,4)]),gamma)==sum(xs[0])/24,'witness center')
    return count

def tests():
    V,WO,WX=static_checks()
    print('PASS | two full solves, shell transport, effective inertia and resolvent')
    print('PASS |',mark_checks(V,WO,WX),'closed predictions, signed pairs and interval comparisons')
    print('PASS |',dyn_checks(),'eight-sample histories, exact middle and latest means')
    print('PASS | six- and seven-sample ambiguity witnesses')
    bad=[(from_pair,(1,1)),(opening,(1,-v1)),(opening,(0,-v15)),
         (interval,(0,1,1,1)),(interval,(1,1,2,0)),(interval,(1,1,1,1))]
    for fun,args in bad:
        try:
            fun(*map(F,args))
        except ValueError:
            continue
        raise AssertionError('bad data accepted')
    print('PASS |',len(bad),'invalid or insufficient inputs rejected')
    print('Conditional mathematics only. No switched state is used.')

def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawTextHelpFormatter)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--closed',nargs=2,metavar=('A','q'),help='closed ER pairing and signed mean on Z')
    g.add_argument('--contact',nargs=3,metavar=('A','U0','U12'),help='closed ER pairing and signed contact-0 endpoints on Z')
    g.add_argument('--opening',nargs=2,metavar=('L','q'),help='opening squared-length change and signed mean')
    g.add_argument('--rates',nargs=9,metavar=('q','eO','O0','O1','O2','eX','X0','X1','X2'),
                   help='mean and two sets of step plus three squared timelike rates')
    args=p.parse_args()
    try:
        if args.closed or args.contact:
            A,*values=map(F,args.closed or args.contact)
            q=values[0] if args.closed else from_pair(*values)
            gain,L,h=closed(A,q)
            out={'q':q,'gain':gain,'L':L,'h':h}
        elif args.opening or args.rates:
            if args.rates:
                q,*x=map(F,args.rates)
                L=interval(*x[4:])-interval(*x[:4])
            else:
                L,q=map(F,args.opening)
            out={'q':q,'L':L,'h':opening(L,q)}
        else:
            tests()
            return
        print(json.dumps({'scope':'conditional ER95 site model',**{k:str(v) for k,v in out.items()}},indent=2))
    except (ValueError,ZeroDivisionError) as err:
        p.error(str(err))
if __name__=='__main__':
    main()
