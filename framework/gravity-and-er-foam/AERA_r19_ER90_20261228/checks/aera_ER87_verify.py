#!/usr/bin/env python3
"""aera ER87. Python 3.10+, standard library. Optional --waves needs NumPy.
--example switch|repeat|tie prints a demonstration for --case FILE.
Cases specify records for a finite model only. They make no admission claim.
Each key in states is a state id, each value specifies class, read and next.
class is X, OX, Y, OY or another class. read is a record label. next is a
dictionary of ALL admitted successors with supplied transition masses, including
any admissible zero-mass alternatives. Use integers or rational strings.
The rows must be normalized on a successor-closed finite domain. Scores are
optional. If included, scores[OX or OY] is a list of [id,endpoint,score,passes]
for ALL candidates already eligible in the finite (12.92b) rule. The final
boolean tests a subsequent intersection. Do not omit other endpoints or ties.
"""
from fractions import Fraction as F
from collections import defaultdict
from math import factorial
from pathlib import Path
import json, argparse

def check(x,msg):
    if not x: raise ValueError(msg)
def rat(x):
    check(type(x) in (int,str,F),"integers and quoted rational numbers only")
    return F(x)

ring=[(i,(i+1)%9)for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
edges=ring+[(i+12,j+12)for i,j in ring]+[(12,0),(14,2),(16,4)]
N=24
def walks(E,v,k):
    a=[int(i==v)for i in range(N)]
    for _ in range(k):
        b=[0]*N
        for i,j in E:b[i]+=a[j];b[j]+=a[i]
        a=b
    return a
def reflect(v):
    j=v%12
    return v-j+((4-j)%9 if j<9 else 20-j)
def graphs():
    check({tuple(sorted((reflect(i),reflect(j))))for i,j in edges}==
          {tuple(sorted(p))for p in edges},'reflection')
    check((reflect(15),reflect(1))==(13,3),'marks')
    A=walks(edges,1,3)
    check((A[15],A[13])==(1,2),'marked walks')
    for j,s,r in [(15,1,19),(0,0,10),(13,2,21)]:
        E=edges+([(j,1)] if j else [])
        adj=[set()for _ in range(N)]
        for a,b in E:adj[a].add(b);adj[b].add(a)
        squares=sum((m:=len(adj[a]&adj[b]))*(m-1)//2
                    for a in range(N)for b in range(a))//2
        check((squares,walks(E,1,4)[1])==(s,r),'squares/returns')
    print("Closure path counts 1,2. Squares X,O,Y = 1,0,2. Rooted returns = 19,10,21.")
def solve(A,v):
    M=[list(map(F,r))+[F(b)]for r,b in zip(A,v,strict=True)]
    for i in range(N):
        j=next(j for j in range(i,N)if M[j][i])
        M[i],M[j]=M[j],M[i]
        p=M[i][i];M[i]=[x/p for x in M[i]]
        for j,row in enumerate(M):
            if j!=i and row[i]:
                q=row[i];M[j]=[a-q*b for a,b in zip(row,M[i])]
    return [row[-1]for row in M]
def series(a,b,c,K):
    # r=i epsilon. Columns e14-exp(a*r)e2 and e16-exp(b*r)e4.
    L=[[F(1,N)]*N for i in range(N)]  # add constant projector
    for i,j in edges:
        L[i][i]+=1;L[j][j]+=1;L[i][j]-=1;L[j][i]-=1
    w=[[F(1)]*N];lam=[F(0)];drops=[]
    for k in range(1,K+1):
        y=[F(0)]*N
        for j in range(1,k+1):
            for i,h,p in [(14,2,a),(16,4,b)]:
                y[i]+=F((-p)**j,factorial(j))*w[k-j][h]
                y[h]+=F(p**j,factorial(j))*w[k-j][i]
            if j<k:y=[u+lam[j]*v for u,v in zip(y,w[k-j])]
        lam.append(-sum(y)/N)
        w.append(solve(L,[z+lam[k] for z in y]))
        check(sum(w[k])==0,'mean')
        origin=sum(F((-c)**j,factorial(j))*w[k-j][1] for j in range(k+1))
        drops.append(tuple(w[k][h]-origin for h in (15,13)))
    return drops,lam,w
def static():
    rows=[series(*p,1)[0][0]for p in [(1,0,0),(0,1,0),(0,0,1)]]
    check(rows==[(-F(7,17),)*2,(-F(5,17),-F(195,1241)),(1,1)],'linear')
    check(rows[1][0]-rows[1][1]==-F(10,73),'transverse derivative')
    d,l,w=series(17,0,7,3)
    check(d==[(0,0),(0,0),(-F(337,4),)*2],'cubic')
    check(l==[0,0,-F(17,4),0],'eigenvalue')
    check([v[1]for v in w]==[1,F(7,2),F(221,24),F(961,16)],'root')
    check(all(v[13]==v[15]==(-1)**k*v[1]for k,v in enumerate(w)),'tips')
    print("Closed low eigenvector. Exact linear drops and cubic coefficient -337/4 verified.")
phase={'X':(1,0),'OX':(0,1),'Y':(-1,0),'OY':(0,-1)}
target={'X':'OX','OX':'Y','Y':'OY','OY':'X'}
def example(which):
    states={}
    for h in phase:
        same=h[-1]
        nex={target[h]:1}
        if h.startswith('O'):
            if which=='tie':nex={'X':'1/2','Y':'1/2'}
            if which=='repeat':nex={same:1}
        states[h]={'class':h,'read':h,'next':nex}
    scores={h:[[k,k,int(which!='tie' and (k==h[-1])==(which=='switch')),True]
               for k in ('X','Y')]for h in ('OX','OY')}
    return {'states':states,'scores':scores}
def minimum(candidates):
    check(len({i for i,e,x,p in candidates})==len(candidates),'duplicate candidate')
    check(all(type(p)==bool and type(e)==str for i,e,x,p in candidates),'endpoint/pass')
    if not candidates:return {'minima':[],'surviving_endpoints':[]}
    score=min(rat(x) for i,e,x,p in candidates)
    best=[(i,e,p)for i,e,x,p in candidates if rat(x)==score]
    return {'minima':[i for i,e,p in best],
            'surviving_endpoints':sorted({e for i,e,p in best if p})}
def screen(data):
    S=data['states'];C={k:v['class']for k,v in S.items()}
    check(set(phase)<=set(C.values()),'missing ER85 class')
    full=set(C.values())==set(phase)
    observations=defaultdict(set);rows=defaultdict(list);err={}
    support={h:set()for h in phase};allowed={h:set()for h in phase}
    for k,v in S.items():
        h=C[k];r={l:rat(x)for l,x in v['next'].items()}
        check(set(r)<=set(S) and sum(r.values())==1 and min(r.values())>=0,'row invalid')
        agg=defaultdict(F)
        for l,x in r.items():
            if h in phase:allowed[h].add(C[l])
            if x:
                agg[C[l]]+=x
                if h in phase:support[h].add(C[l])
        rows[v['read']].append(dict(agg))
        if h in ('OX','OY'):observations[v['read']].add(h)
        if full:
            a,b=phase[h];xi=-b;yi=a
            fx=sum(x*phase[C[l]][0]for l,x in r.items())
            fy=sum(x*phase[C[l]][1]for l,x in r.items())
            defect=sum(x*((phase[C[l]][0]-xi)**2+(phase[C[l]][1]-yi)**2)
                       for l,x in r.items())
            check(defect==2-2*(xi*fx+yi*fy),'phase identity')
            err[k]=str(defect)
    out={'closed_history_decodable':all(len(r)==1 for r in observations.values()),
         'same_read_same_next_class_masses':all(all(x==v[0]for x in v)for v in rows.values()),
         'forced_on_admitted_arrows':all(allowed[h]=={target[h]}for h in phase),
         'forced_on_positive_arrows':all(support[h]=={target[h]}for h in phase),
         'admitted':{h:sorted(s)for h,s in allowed.items()},
         'phase_defects':err if full else 'outside four-class domain'}
    if full:check(all(x=='0'for x in err.values())==out['forced_on_positive_arrows'],'phase result')
    if 'scores'in data:
        out['separate_score_test']={h:minimum(data['scores'][h])for h in ('OX','OY')}
    return out
def controls():
    for w in ('switch','repeat','tie'):
        d=example(w);r=screen(d)
        check(r['forced_on_admitted_arrows']==(w=='switch'),'examples')
        for h in ('OX','OY'):
            check(r['separate_score_test'][h]['surviving_endpoints']==r['admitted'][h],'example scores')
            d['states'][h]['read']='O'
        r=screen(d)
        check(not r['closed_history_decodable'] and r['same_read_same_next_class_masses']==(w=='tie'),'merge')
    d=example('switch');d['states']['OX']['next']['X']=0
    r=screen(d);check(r['forced_on_positive_arrows']and not r['forced_on_admitted_arrows'],'zero alternative')
    d['states']['Z']={'class':'other','read':'Z','next':{'Z':1}}
    d['states']['OX']['next']={'Y':'1/2','Z':'1/2'}
    check(not screen(d)['forced_on_positive_arrows'],'escape')
    check(not minimum([['a','X',0,False],['b','Y',1,True]])['surviving_endpoints'],'fallback')
    check(minimum([['a','Y',1,True],['b','Y',1,True]])['surviving_endpoints']==['Y'],'single endpoint')
    for u in (F(0),F(1,3),F(1)):
        for v in (F(0),F(2,3),F(1)):
            check((1-u)*(1-v)-v*u==1-u-v,'contrast')
    print('Selection, record merging, phase defects, escape, zero support and score controls passed.')
def gate_controls():
    # All weak orderings of the four scores occur on {0,1,2,3}.
    from itertools import product
    for xx,xy,yx,yy in product(range(4),repeat=4):
        if xx<=yx and yy<=xy:
            check(xy-xx>=yy-yx,'own score reinforcement')
        # capacity at 15 after X, at 13 after X, at 15 after Y, at 13 after Y
        for m in range(4):
            gate=(xx<m<=yx and yy<m<=xy)
            check(gate==(max(xx,yy)<m<=min(yx,xy)),'capacity interval')
    # Illustrate the order proof for both slopes and clipping.
    vals=[F(i,4)for i in range(5)]
    for a,g,h,r in product(vals,vals,vals,vals+[-v for v in vals[1:]]):
        def f(x):return max(0,min(1,x+g*(1-x)-h*x+r))
        c=f(f(a));e=f(f(c))
        if a>c:check(e<=c,'fixed scalar update')
    # Replay three slices on all site basis inputs, X and Y. No physical scale.
    for j in (15,13):
        for k in range(N):
            x=[F(i==k)for i in range(N)]
            xminus=list(reversed(x));t=F(1,16)
            def lap(E):
                z=[F(0)]*N
                for a,b in E:
                    z[a]+=x[a]-x[b];z[b]+=x[b]-x[a]
                return z
            L=lap(edges);openL=lap(edges+[(j,1)])
            for i in range(N):
                xp=2*x[i]-xminus[i]-t*openL[i]
                residual=2*x[i]-t*L[i]-xminus[i]-xp
                check(residual==t*((i==j)-(i==1))*(x[j]-x[1]),'slice residual')
                if i not in (1,13,15) and L[i]:
                    check((2*x[i]-xminus[i]-xp)/L[i]==t,'scale')
    print("Score and capacity orderings, clipped scalar samples and three-slice identities passed.")

def waves():
    import numpy as np
    I=np.eye(N);t=1/16 # replay fixture only
    def run(q,blind=False):
        a,b,c=q
        def col(i,j,r=0):return I[:,i]-np.exp(1j*r)*I[:,j]
        def outer(x):return np.outer(x,x.conj())
        L=sum(outer(col(i,j,k))for (i,j),k in zip(edges,[0]*31+[a,b],strict=True))
        if blind:
            _,U=np.linalg.eigh(L);w=U[:,0]/U[:,0].mean()
            c=2*np.angle(w[1])
            check(max(abs(np.vdot(col(i,1,c),w)) for i in (13,15))<1e-10,'blind curve')
        M=2*I-t*L
        sequence=[M-t*outer(col(15,1,c)),M,M-t*outer(col(13,1,c)),M]
        prod=np.eye(48);steps=[]
        for A in sequence:
            prod=np.block([[A,-I],[I,0*I]])@prod
            steps.append(prod)
        z,V=np.linalg.eig(prod);th=np.angle(z)/4
        roots=np.argsort(abs(th))[:2];j=roots[np.argmax(th[roots])]
        theta=th[j];y=V[:,j]
        check(theta>0 and abs(abs(z[j])-1)<1e-8,'root')
        Z=np.array([y[:N]]+[(steps[i]@y)[:N]*np.exp(-1j*(i+1)*theta) for i in range(3)])
        Z/=Z.mean()
        check(np.linalg.norm(M@(Z[1]-Z[3])-2j*np.sin(theta)*(Z[2]-Z[0]))<1e-9,'closed relation')
        Z/=Z.mean(axis=1)[:,None]
        return np.linalg.norm(Z[1]-Z[3]),c
    print("q = epsilon p, normalized closed difference divided by epsilon^order")
    for p,power in [((1,0,0),2),((0,1,0),2),((1,0,7/17),4)]:
        rr=[run([e*x for x in p])[0]/e**power for e in (.2,.1,.05)]
        print(p,power,*['%.8g'%x for x in rr])
        check(rr[2]>0 and abs(rr[2]/rr[1]-1)<.025,'scaled profile')
    for e in (.2,.1,.05):
        diff,c=run((e,0,0),True)
        print('blind q1',e,'q3',c,'closed difference',diff)
        check(diff<1e-9,'blind shape')
def unique(pairs):
    check(len(dict(pairs))==len(pairs),'duplicate JSON key')
    return dict(pairs)
def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--example',choices=['switch','repeat','tie'])
    g.add_argument('--case',type=Path)
    g.add_argument('--waves',action='store_true')
    a=p.parse_args()
    if a.example:print(json.dumps(example(a.example),indent=2));return
    if a.case:
        print(json.dumps(screen(json.loads(a.case.read_text(encoding='utf-8-sig'),object_pairs_hook=unique)),indent=2));return
    graphs();static();controls();gate_controls()
    if a.waves:waves()
    print('ER87 controls passed. No physical kernel, admission or quantum-gravity claim is inferred.')
if __name__=='__main__':main()
