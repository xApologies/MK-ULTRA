"""Re-evaluate archived H+H T0 through T3. Uses the original archived constants
only in this historical regression. Fixed-grid strengths are not native ER weights.
Python 3.10+, NumPy. No external programs, downloads or object arrays.
"""
from pathlib import Path
from collections import Counter
import json, csv
import numpy as np
data=Path(__file__).resolve().parent/'archive'

def check(cond,title):
    if not cond: raise AssertionError(title)
    print("PASS",title)

def norm(x):
    width=x.max()-x.min()
    if width < 1e-12:return np.zeros_like(x)
    return (x-x.min())/width

def gm(*xs):
    return np.exp(sum(np.log(np.clip(x,1e-12,1.0)) for x in xs)/len(xs))

def step(C,c,g):
    """K is one coefficient per undirected edge, lower index first."""
    delta=np.zeros_like(C)
    row=np.zeros_like(C)
    boundary=np.zeros_like(C)
    degree=np.zeros_like(C)
    weights=[]
    for axis in range(3):
        lo,hi=[slice(None)]*3,[slice(None)]*3
        lo[axis]=slice(None,-1)
        hi[axis]=slice(1,None)
        a,b=tuple(lo),tuple(hi)
        K=(g/6)*(0.5*(c[a]+c[b]))
        diff=C[b]-C[a]
        delta[a]+=K*diff
        delta[b]-=K*diff
        row[a]+=K
        row[b]+=K
        weights.append(K)
    next_C=C+delta
    # Both input manifolds have equal C. Compute boundary on their total.
    total=next_C+next_C
    for axis in range(3):
        a,b=[slice(None)]*3,[slice(None)]*3
        a[axis]=slice(None,-1)
        b[axis]=slice(1,None)
        a,b=tuple(a),tuple(b)
        diff=abs(total[b]-total[a])
        boundary[a]+=diff
        boundary[b]+=diff
        degree[a]+=1
        degree[b]+=1
    return next_C,weights,1-row,norm(boundary/degree)

def replay():
    read=lambda name:json.loads((data/name).read_text(encoding="utf-8"))
    arr=lambda name:np.load(data/name,allow_pickle=False).astype(np.float64)
    source=arr("hydrogen_v2_source_projection_4d.npy")
    chi=arr("hydrogen_v2_chirality_field.npy")
    tensor=arr("er_foam_chirality_tensor_7x2x2x2x2x2.npy")
    ch=dict(zip(read("hydrogen_v2_manifest.json")["channel_order"],source))
    p=read("phase3_ready_pipeline.json")["regions"]
    s,t,r=(p["T"+str(i)]["environmental_effects"] for i in (1,2,3))
    g1,g2,g3=s["admissibility_amplification"],t["local_adjacency_weight"],r["propagation_reinforcement"]
    check(source.shape==(13,32,32,32) and chi.shape==(32,32,32) and tensor.shape==(7,2,2,2,2,2),"archived shapes match the field domains")
    check(all(np.isfinite(a).all() for a in (source,chi,tensor)),"all original fields are finite")
    X=ch["occupancy_load_1e"]
    e=ch["environment_admissibility"]
    shell=ch["shell_occupancy_1s"]
    gain=tensor[(0,)+tuple(np.indices(chi.shape)%2)+((chi>=0).astype(int),0)]
    check(np.array_equal(gain,tensor[0,0,0,0,(chi>=0).astype(int),0]),"inherited gain varies only through the sign selector on this slice")
    with (data/"T0_T7_stage_metrics.csv").open(encoding="utf8",newline="") as f:ledger=list(csv.DictReader(f))
    env=np.zeros_like(X)
    memory=env.copy()
    corridor=env.copy()
    src=lambda C: (2*(chi*C))/(1+2*C)
    def record(i,C):
        shared=(env+2*(chi*C))/(1+2*C)
        vals=[0,C.sum(),0,0,shell.mean(),abs(env).mean(),abs(env).max(),abs(shared).mean(),memory.mean(),corridor.mean(),0,0,0]
        expected=[float(v) for v in list(ledger[i].values())[2:]]
        check(ledger[i]['stage']=='T'+str(i) and len(expected)==len(vals)==13 and np.allclose(vals,expected,rtol=2e-14,atol=2e-15),
              'T%d matches all 13 numeric ledger entries'%i)
        print('T%d max absolute ledger difference %.6g'%(i,np.max(np.abs(np.array(vals)-expected))))
    record(0,X)
    a=gm(ch["chirality_abs_admissibility"],e)
    env=g1*src(X)
    a=np.clip(a+g1*norm(abs(chi))*gain*(1-a),0,1)
    memory=g1*norm(abs(env))
    record(1,X)
    cond=lambda m: np.clip(e*(1+0.10*m),0,1.1)*a
    c2=cond(memory)
    Y,w2,h2,grad=step(X,c2,g2)
    env=(1-g2)*env+g2*src(Y)
    memory=(1-g2)*memory+g2*grad
    record(2,Y)
    c3=cond(memory)
    Z,w3,h3,_=step(Y,c3,g3)
    env=(1-g3)*env+g3*src(Z)
    proto=norm(gm(ch['pair_closure_topology_H2'],e,gm(shell,shell)))
    corridor=r['corridor_memory']*proto
    memory=(1-g3)*memory+g3*norm(grad+corridor)
    record(3,Z)
    check((a>0).all() and (e>=0).all() and (e==0).sum()==1,"one zero environmental entry and strictly positive local admissibilities")
    for stage,c,w,h in [(2,c2,w2,h2),(3,c3,w3,h3)]:
        check((c>=0).all() and np.array_equal(c==0,e==0),f"T{stage} has exactly one zero site conductivity")
        check(sum(x.size for x in w)==95232 and all((x>0).all() for x in w),f"T{stage} has all 95232 undirected positive coefficients")
        check((h>0).all() and (h<=1).all(),f"T{stage} preserves a positive self coefficient at each site")
        print('T%d K [%.12g, %.12g] min diagonal %.12g'%(stage,min(q.min() for q in w),max(q.max() for q in w),h.min()))
    check(not np.array_equal(c2,c3),"T3 uses a changed conductivity field")
    return X,Y,Z,w2,w3,c2,c3

def routes(X,Y,w2,w3,aligned=True):
    # Endpoints change x and z by one unit each, starting at 000 parity.
    shape=X.shape
    s=np.indices(shape).reshape(3,-1).T
    s=s[(s%2==0).all(axis=1)]
    shifts=(1,) if aligned else (-1,1)
    rows=[]
    for dx in shifts:
        for dz in shifts:
            t=s+np.array([dx,0,dz])
            ok=((t>=0)&(t<shape)).all(axis=1)
            u,v=s[ok],t[ok]
            b=u+[dx,0,0]
            c=u+[0,0,dz]
            def coeff(w,j,k):
                d=np.abs(k[0]-j[0])
                return w[int(d.argmax())][tuple(np.minimum(j,k).T)]
            def read(F,j):return F[tuple(j.T)]
            block=[]
            for mid in (b,c):
                w=coeff(w2,u,mid)
                wnext=coeff(w3,mid,v)
                gap1=read(X,u)-read(X,mid)
                gap2=read(Y,mid)-read(Y,v)
                block.extend([w*wnext,w*gap1,wnext*gap2,gap1,gap2])
            rows.append(np.column_stack([u,v]+block))
    return np.vstack(rows)

def summarize(table,aligned=True):
    s,t=table[:,:3],table[:,3:6]
    check(len(table)==(4096 if aligned else 15376) and len(np.unique(table[:,:6],axis=0))==len(table),'distinct endpoint count, '+('aligned tiles' if aligned else 'all eligible orientations'))
    check(((s%2)==0).all() and ((t%2)==[1,0,1]).all() and (abs(s-t)==[1,0,1]).all(),'endpoints have parity 000 to 101 and exactly two shortest orders')
    pb,jb,kb,gb,hb,pc,jc,kc,gc,hc=table[:,6:].T
    check((pb>0).all() and (pc>0).all(),"both ordered coefficient products are positive for every endpoint")
    print("Products via 100 / 001",*(format(x,'.10g') for x in (pb.min(),pb.max(),pc.min(),pc.max())))
    labels=np.array(['neither','100','001','both'])
    flags=((jb>0)&(kb>0)).astype(int)+2*((jc>0)&(kc>0)).astype(int)
    raw=(gb>0).astype(int)*(hb>0)+2*(gc>0).astype(int)*(hc>0)
    check(np.array_equal(flags,raw),'forward net flux verdict agrees with successive field drops')
    print("Two forward net drops",dict(zip(labels.tolist(),np.bincount(flags,minlength=4).tolist())))
    for name,g in zip(['T2 s-b','T3 b-t','T2 s-c','T3 c-t'],[gb,hb,gc,hc]):
        print(name,'negative,zero,positive',*(int(np.sum(t)) for t in (g<0,g==0,g>0)),'min nonzero absolute %.10g'%np.min(abs(g[g!=0])))
    for i in range(4):
        if (flags==i).any():
            k=np.where(flags==i)[0]
            j=k[np.abs(table[k][:,[9,10,14,15]]).min(axis=1).argmax()]
            print(labels[i], 'start',s[j].astype(int).tolist(),'end',t[j].astype(int).tolist(),'drops',*(format(f[j],'.10g') for f in (gb,hb,gc,hc)))
    return tuple(np.bincount(flags,minlength=4).tolist())



def history(table,full,X,Y,w2,w3):
    # Pairwise gross and net-only bookkeeping both reproduce the field update.
    # Their inferred provenance need not agree. Test the bounds simultaneously.
    gap=table[:,[9,10,14,15]]
    check((abs(gap)>0).all(),'no ties on any aligned net-current test')
    signs=Counter(''.join('+' if v>0 else '-' for v in row) for row in gap)
    check(signs==dict.fromkeys(['----','-++-','+--+','++++'],1014)|dict.fromkeys(['---+','+++-','-+++','+---'],10),'aligned drop signs agree with independent scalar replay')
    d=table[:,6]-table[:,11]
    check(((d>0).sum(),(d<0).sum())==(2055,2041),'relative sizes of the two frozen products change between tiles')
    print('Aligned minimum absolute field drops',*(float(abs(g).min()) for g in gap.T))
    options={}
    for row in full:
        key=tuple(row[:3].astype(int))
        flag=int(min(row[7:9])>0)+2*int(min(row[12:14])>0)
        options.setdefault(key,set()).add(flag)
    split=[s for s,flags in options.items() if 1 in flags and 2 in flags and 3 not in flags]
    check(len(split)==10 and (12,12,12) in split,'ten starts lose a joint endpoint test when only parity survives')
    print('Distinct endpoints at (12,12,12), signs in order s-b,b-t,s-c,c-t')
    maps={}
    for row in full[(full[:,:3]==12).all(axis=1)]:
        target=tuple(row[3:6].astype(int).tolist())
        word=''.join('+' if v>0 else '-' if v<0 else '0' for v in row[[9,10,14,15]])
        maps[target]=word
        print(target,word)
    check(maps=={(11,12,11):'-+++',(11,12,13):'----',(13,12,11):'+++-',(13,12,13):'+--+'},'explicit fixed-start counterexample')
    s=table[:,:3].astype(int)
    t=table[:,3:6].astype(int)
    selected=[]
    for k,(dx,dz,offset) in enumerate([(0,2,6),(2,0,11)]):
        m=s+np.eye(3,dtype=int)[dx]
        a,b=table[:,offset+1],table[:,offset+2]
        M=Y[tuple(m.T)]
        good=(a>0)&(b>0)
        selected.extend(map(tuple,m[good]))
        check(good.sum()==1024 and (M[good]>a[good]+b[good]).all(),f'middle {k+1}, net ledger, 1024 positive intervals start at zero')
        print('Net minimum M-a-b',float((M-a-b)[good].min()))
        gross1=X[tuple(s.T)]*w2[dx][tuple(s.T)]
        gross2=M*w3[dz][tuple(m.T)]
        check((gross1>0).all() and (gross2>0).all() and (M>gross1+gross2).all(),f'middle {k+1}, gross ledger, zero same-share lower bound in all tiles')
        check(np.allclose(gross1*gross2/M,X[tuple(s.T)]*table[:,offset],rtol=1e-14,atol=0),
              f'middle {k+1}, proportional attribution reproduces the frozen coefficient product times source')
    check(len(set(selected))==len(selected)==2048,'all 2048 net-forward aligned middle occurrences are distinct')
    for net in (True,False):
        A=np.zeros_like(X)
        B=np.zeros_like(X)
        for i in range(3):
            a,b=[slice(None)]*3,[slice(None)]*3
            a[i]=slice(None,-1)
            b[i]=slice(1,None)
            for j,k in ((tuple(a),tuple(b)),(tuple(b),tuple(a))):
                A[j]+=w2[i]*np.maximum(X[k]-(X[j] if net else 0),0)
                B[j]+=w3[i]*np.maximum(Y[j]-(Y[k] if net else 0),0)
        x,y,z=np.indices(X.shape)%2
        mask=(y==0)&(x!=z)
        check(mask.sum()==8192 and (Y[mask]>A[mask]+B[mask]).all(),'all arrivals can stay at the 8192 middle occurrences under '+('net' if net else 'gross')+' margins')
        print('All-neighbor margin slack',float((Y-A-B)[mask].min()),'maximum share',float(((A+B)/Y)[mask].max()))

def fold(X,Y,Z,w2,w3):
    xyz=np.indices(X.shape)%2
    index=4*xyz[0]+2*xyz[1]+xyz[2]
    check(np.array_equal(np.bincount(index.ravel()),np.full(8,4096)),'eight equally sized parity classes')
    def apply(w,F):
        out=F.copy()
        for k,K in enumerate(w):
            a,b=[slice(None)]*3,[slice(None)]*3
            a[k]=slice(None,-1)
            b[k]=slice(1,None)
            a,b=tuple(a),tuple(b)
            val=K*(F[b]-F[a])
            out[a]+=val
            out[b]-=val
        return out
    def mean(F):
        return np.array([F[index==j].mean() for j in range(8)])
    for stage,w,src,dest in [(2,w2,X,Y),(3,w3,Y,Z)]:
        check(np.allclose(apply(w,src),dest,rtol=2e-15,atol=1e-18),f'T{stage} measured step agrees with frozen symmetric action on its actual input')
        for k,K in enumerate(w):
            # Exact sums of the represented binary64 entries, no tolerance.
            dyad=[float(t).as_integer_ratio() for t in K.ravel()]
            denom=max(q for p,q in dyad)
            scaled=np.array([p*(denom//q) for p,q in dyad],dtype=object).reshape(K.shape)
            tot=np.insert(scaled,0,0,axis=k)+np.insert(scaled,scaled.shape[k],0,axis=k)
            z=sorted(tot.flat)
            gaps=[b-a for a,b in zip(z,z[1:])]
            check(min(gaps)>0,f'T{stage} axis {k} has 32768 distinct exact directional totals for represented weights')
            print('directional total minimum gap',min(gaps)/denom)
    A=apply(w2,(index==0).astype(float))
    B=apply(w3,(index==5).astype(float))
    m=mean(A)
    actual=mean(apply(w3,A))[5]
    reduced=mean(apply(w3,m[index]))[5]
    cov=mean(A*B)-m*mean(B)
    check(np.allclose(cov[[0,2,3,5,6,7]],0,atol=0) and min(cov[1],cov[4])>0,'only classes 100 and 001 contribute to the endpoint discrepancy')
    check(np.isclose(actual-reduced,cov.sum(),atol=0,rtol=1e-13) and actual>reduced>0,'two-step coefficient loss equals both within-class covariances')
    print('Transport then average, average between steps, difference',actual,reduced,actual-reduced)
    print('Contributions via 100 and 001',cov[4],cov[1])
    check(np.isclose(actual,4.217158780835264e-5,rtol=1e-13,atol=0) and np.isclose(reduced,6.572777185069947e-6,rtol=1e-13,atol=0),'direct action matches independent two-step endpoint computation')

def main():
    X,Y,Z,w2,w3,_,_=replay()
    aligned=routes(X,Y,w2,w3)
    full=routes(X,Y,w2,w3,False)
    check(summarize(aligned)==(3062,10,10,1014),'aligned net direction counts')
    check(summarize(full,False)==(11496,155,153,3572),'net directions with cross-tile candidates')
    history(aligned,full,X,Y,w2,w3)
    fold(X,Y,Z,w2,w3)

if __name__=='__main__':main()
