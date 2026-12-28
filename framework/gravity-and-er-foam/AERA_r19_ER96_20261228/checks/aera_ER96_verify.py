#!/usr/bin/env python3
"""aera ER96. Exact audit on O, the closed graph. Python 3.10+, standard library.

No opening, later graph, waveform, or empirical calibration is used. With no
arguments this checks the algebra, not any physical fit. Examples from the
control graphs use dimensionless or synthetic units only. Values are integers
or fractions. For a negative fraction use a quoted leading space, e.g. ' -3/2'.

--block C11 C12 C22   project a separately recorded ER block, not a total metric
--bridges E0 E1 E2    use actual ER contributions on 0-12,2-14,4-16 along Z
--ring F01 F12        optional check with 0-1 and 1-2, also usable alone
--channels FILE       JSON with both arrays below in common, known site units:
    {"X1":[...24 numbers...], "X2":[...24 numbers...]}
Use integer or quoted rational entries, site order 0 to 23. A match checks only
these two marks, not a universal native law. All five edge terms must include
both orderings, the gain and weight. Do not pass bare currents or raw drops.
The forecast h additionally assumes ER93's future edge rule and the fixed
channel profiles, marks, units, gain and non-ER context across that comparison.
"""
import argparse
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

def check(ok,why):
    if not ok:
        raise ValueError(why)

def rational(x):
    check(type(x) in (str,int,F),'expected an integer or quoted fraction')
    return F(x)

def dot(x,y):
    return sum((a*b for a,b in zip(x,y,strict=True)),F(0))

def solve(M,b):
    rows=[list(map(F,row+[value])) for row,value in zip(M,b,strict=True)]
    for i in range(len(rows)):
        k=next((j for j in range(i,len(rows)) if rows[j][i]),None)
        check(k is not None,'singular linear system')
        rows[i],rows[k]=rows[k],rows[i]
        rows[i]=[x/rows[i][i] for x in rows[i]]
        for j in range(len(rows)):
            if j!=i and rows[j][i]:
                rows[j]=[x-rows[j][i]*y for x,y in zip(rows[j],rows[i])]
    return [row[-1] for row in rows]

bead=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
ports=[0,2,4]
bridges=[(i,i+12) for i in ports]
edges=bead+[(i+12,j+12) for i,j in bead]+bridges
def laplacian(n,ee):
    L=[[0]*n for _ in range(n)]
    for i,j in ee:
        L[i][i]+=1
        L[j][j]+=1
        L[i][j]-=1
        L[j][i]-=1
    return L

def response(x1,x2):
    # Only potential differences inside bead A. A zero at local 0 sets
    # the origin of this difference table, not a physical drive.
    f=[0]*12
    f[0],f[2],f[4]=-x1-x2,x1,x2
    L=laplacian(12,bead)
    y=[F(0)]+solve([row[1:] for row in L[1:]],f[1:])
    check([dot(row,y) for row in L]==f,'bead balance')
    return y

def direct24(currents,passive):
    # Independent solve. Prescribe the current of each bridge except one.
    # The remaining bridge is passive (zero drive). Connectivity fixes
    # its current by balance. Remove the common site constant by centering.
    L=laplacian(24,edges)
    driven=[k for k in range(3) if k!=passive]
    columns=[]
    for k in driven:
        a,b=bridges[k]
        columns.append([int(i==b)-int(i==a) for i in range(24)])
    A=[row+[col[i] for col in columns] for i,row in enumerate(L)]
    A[0]=[1]*24+[0,0]
    A.extend(col+[int(i==j) for j in range(2)] for i,col in enumerate(columns))
    sol=solve(A,[0]*24+[currents[i] for i in driven])
    u=sol[:24]
    p=[F(0)]*3
    for j,k in enumerate(driven):
        p[k]=sol[24+j]
    check(sum(u)==0,'centering')
    check([u[b]-u[a]+p[k] for k,(a,b) in enumerate(bridges)]==list(currents),'currents')
    check(all(dot(row,u)+sum(p[k]*columns[j][i] for j,k in enumerate(driven))==0
              for i,row in enumerate(L)),'site residual')
    return u,p

v1,v2=response(1,0),response(0,1)
b1,b2=v1[3]-v1[1],v2[3]-v2[1]
check(b1!=0 and b2/b1==2,'marked direction ratio')
r=(b2/b1,F(1))
y=response(*r)
d=[y[i] for i in ports]
def profile(t,q,base=y):
    return [q+t+x for x in base]+[q-t-x for x in base]

def bilinear(u,v):
    return sum((u[i]*v[j]+u[j]*v[i] for i,j in edges),F(0))

v=profile(F(0),F(0))
odd=[1]*12+[-1]*12
one=[1]*24
K,J,D,N=bilinear(v,v),bilinear(v,odd),bilinear(odd,odd),bilinear(one,one)

def terms(t,q,gain):
    u=profile(t,q)
    return {(i,j):2*gain*u[i]*u[j] for i,j in edges}

def project(c11,c12,c22):
    return r[0]**2*c11+2*r[0]*r[1]*c12+r[1]**2*c22

def pair_forecast(f01,f12):
    return b1*(f12-f01)/(2*(d[1]-d[0]))

def recover(E,ring=None):
    e0,e1,e2=E
    s1=(e1-e0)/d[1]
    s2=(e2-e0)/d[2]
    gain=(s2-s1)/(2*(d[1]-d[2]))
    if gain==0:
        check(not any(E) and (ring is None or not any(ring)),'zero curvature with nonzero terms')
        return dict(gain=F(0),A=F(0),h=F(0),t=None,q=None,q_squared=None)
    t=-s1/(4*gain)-d[1]/2
    q2=t*t+e0/(2*gain)
    check(q2>=0,'negative squared mean')
    check(list(E)==[2*gain*(q2-(t+i)**2) for i in d],'bridge mismatch')
    A=gain*(K+2*J*t+D*t*t+N*q2)
    ans=dict(gain=gain,t=t,p0=2*t-3,q_squared=q2,A=A)
    if ring is not None:
        h=pair_forecast(*ring)
        q=h/(b1*gain)-y[1]-t
        check(q*q==q2,'ring and bridge means disagree')
        replay=terms(t,q,gain)
        check([replay[0,1],replay[1,2]]==list(ring),'ring readings inconsistent')
        check(sum(replay.values())==A,'full sum')
        ans.update(h=h,q=q)
    elif q2==0:
        ans.update(q=F(0),h=gain*b1*(y[1]+t))
    else:
        ans.update(h_midpoint=gain*b1*(y[1]+t),h_half_width_squared=(gain*b1)**2*q2)
    return ans

def channels(data):
    check(type(data) is dict and set(data)=={'X1','X2'},'expected X1 and X2')
    out={}
    for name,base in [('X1',v1),('X2',v2)]:
        check(type(data[name]) is list and len(data[name])==24,'need 24 entries per mark')
        u=list(map(rational,data[name]))
        q=(u[0]+u[12])/2
        t=(u[0]-u[12])/2
        check(profile(t,q,base)==u,'within-bead response fails on '+name)
        out[name]=dict(mean=q,t=t,p0=2*t-1,centered_passive=(q==0 and t==F(1,2)))
    return out

def tests():
    check(len(edges)==len(set(edges))==33,'closed topology')
    check((b1,b2)==(F(10,33),F(20,33)),'mark')
    check([33*v1[i] for i in ports]==[0,32,20] and
          [33*v2[i] for i in ports]==[0,20,40],'port calculation')
    check([33*z for z in y]==[0,42,84,82,80,64,48,32,16,41,62,61],'full profile')
    check((K,J,D,N)==(F(157604,1089),F(2776,33),54,66),'adjacency coefficients')
    check(bilinear(odd,one)==bilinear(v,one)==0,'exchange symmetry')
    check(b1/(2*d[1])==F(5,84),'ring coefficient')
    print('PASS | O only, 24 sites and 33 edges. Exact bead reduction and adjacency coefficients.')
    table=[]
    for j in range(3):
        U1,_=direct24([-1,1,0],j)
        U2,_=direct24([-1,0,1],j)
        u,p=direct24([-3,2,1],j)
        check([2*x+y2 for x,y2 in zip(U1,U2)]==u,'superposition')
        check(p[j]==0 and p[1]-p[0]==F(111,11) and p[2]-p[0]==F(292,33),'drive differences')
        check(dot([-3,2,1],p)==F(958,33),'work')
        check(u==profile(u[0],F(0)),'offset profile')
        A=bilinear(u,u)
        check(A==project(bilinear(U1,U1),bilinear(U1,U2),bilinear(U2,U2)),'tensor pairing')
        # ER93 mixed forecast uses the closed partner contrast on each mark.
        h=U1[1]*(U2[3]-U2[1])+U2[1]*(U1[3]-U1[1])
        check(h==pair_forecast(2*u[0]*u[1],2*u[1]*u[2]),'mixed forecast')
        if j==0:
            # Audit earlier numerical prefactors from O and the declared ER93
            # design, without forming any other adjacency or importing outputs.
            def aux(x,z):
                return -2*x[1]*z[1]-bilinear(x,z)/len(edges)
            m=[2*x-z for x,z in zip(U1,U2)]
            check(aux(U1,U2)/aux(m,m)==F(60893,71511),'ER93 elimination factor')
            check(b1/(2*u[15])==-F(10,263),'ER94 proportionality')
            check(2*u[1]*u[15]/A==-F(48129,1129483),'ER95 interval ratio')
            check(2*u[1]*u[15]*(-F(10,263))==h,'ER95 mixed forecast')
        table.append((u[0],A,h,h/A))
        check(all(t['centered_passive']==(j==0) for t in channels({'X1':U1,'X2':U2}).values()),'channel check')
        print('  passive',j,' | t, A/gain, h/gain, h/A =',*table[-1])
    check([a[1] for a in table]==[F(1129483,2178),F(247226,1089),F(249395,2178)],'audit')
    check([a[-1] for a in table]==[F(1830,1129483),-F(375,123613),-F(218,49879)],'forecast ratios')
    # Independent closed controls. The test grid includes zeros of individual terms.
    shifts=sorted(set([-z for z in y]+[z[0] for z in table]))
    offsets=[F(0),y[1],-y[1],y[2],-y[2]]
    gains=[F(-1),F(0),F(1),F(7,11)]
    count=0
    for t,q,gain in product(shifts,offsets,gains):
        log=terms(t,q,gain)
        E=[log[e] for e in bridges]
        ring=[log[0,1],log[1,2]]
        ans=recover(E,ring)
        approx=recover(E)
        check(ans['gain']==gain and ans['A']==approx['A']==sum(log.values()),'recovered A')
        check(ans['h']==gain*b1*(y[1]+t+q),'recovered h')
        if gain:
            check((ans['t'],ans['q'])==(t,q),'mean sign')
        if 'h_midpoint' in approx:
            check((ans['h']-approx['h_midpoint'])**2==approx['h_half_width_squared'],'ambiguity')
        else:
            check(ans['h']==approx['h'],'unique h')
        count+=1
    print('PASS |',count,'synthetic checks of three- and five-term recovery')
    # Unit-law and unequal susceptibility counterexamples, generated directly
    # from profile values. The background coefficients below are tests only.
    for i in range(24):
        w=one[:]
        w[i]+=1
        u=profile(F(3,2),0)
        q=-dot(w,u)/sum(w)
        z=profile(F(3,2),q)
        check(q!=0 and dot(w,z)==0 and sum(z)==24*q,'conserved content vs potential')
    print('PASS | 24 unequal susceptibility examples')
    e=terms(F(3,2),0,F(1))
    br=[e[b] for b in bridges]
    bad=[lambda:recover([F(1)]*3),
         lambda:recover([2*(-1-x*x) for x in d]),
         lambda:recover([F(0)]*3,[F(1),F(0)]),
         lambda:recover(br,[e[0,1]+1,e[1,2]]),
         lambda:recover(br,[e[0,1]+1,e[1,2]+1]),
         lambda:channels({'X1':[0]*24,'X2':[0]*24})]
    for fn in bad:
        try:
            fn()
        except ValueError:
            continue
        raise AssertionError('invalid record accepted')
    print('PASS |',len(bad),'invalid records rejected. No native input or measured result assumed.')

def display(x):
    if isinstance(x,dict):
        return {k:display(v) for k,v in x.items()}
    return str(x) if isinstance(x,F) else x

def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawTextHelpFormatter)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--block',nargs=3,metavar=('C11','C12','C22'))
    g.add_argument('--bridges',nargs=3,metavar=('E0','E1','E2'))
    g.add_argument('--channels',type=Path)
    p.add_argument('--ring',nargs=2,metavar=('F01','F12'))
    opts=p.parse_args()
    if opts.ring and (opts.block or opts.channels):
        p.error('--ring can accompany --bridges or run alone')
    try:
        pair=list(map(F,opts.ring)) if opts.ring else None
        if opts.block:
            result=dict(A=project(*map(F,opts.block)))
        elif opts.channels:
            result=channels(json.loads(opts.channels.read_text(encoding='utf-8')))
        elif opts.bridges:
            result=recover(list(map(F,opts.bridges)),pair)
        elif pair:
            f01,f12=pair
            # On the specified unit profile the sum and difference vanish together.
            check(bool(f12+f01)==bool(f12-f01),'ring pair violates the midpoint identity')
            result=dict(h=pair_forecast(*pair),warning='pair only. Full model and physical origin remain unverified')
        else:
            tests()
            return
        print(json.dumps({'scope':'conditional, closed inputs only',**display(result)},indent=2))
    except (OSError,ValueError,ZeroDivisionError) as err:
        p.error(str(err))

if __name__=='__main__':
    main()
