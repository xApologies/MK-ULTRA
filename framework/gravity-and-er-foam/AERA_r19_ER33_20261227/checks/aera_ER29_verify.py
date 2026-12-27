"""aera • ER29. Private consistency checks, Python 3.9+.
With no arguments run exact algebra and the printed ledger check, no dependencies.
For the field replay supply the original MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01.zip
as the sole argument and install NumPy. No archived program is executed or extracted.

The configuration values of interface exposure and equilibrium stabilizer are
masked before reconstruction. Other source settings and numerical conventions
are retained. The recovered values are diagnostics of an existing computation,
never first-principles predictions. No regression, target matching or tuning.
"""
from fractions import Fraction as Q
from pathlib import Path
import csv, hashlib, io, json, re, sys, zipfile

def require(ok, problem):
    if not ok:
        raise ValueError(problem)

def close(a,b,name,tol=5e-13):
    require(abs(a-b) < tol, f"{name} differs: {a!r} vs {b!r}")

def memory_share(old,new,target):
    require(target != old,"No information in a fixed memory component.")
    return (new-old)/(target-old)

def exact():
    # Finite examples exercise identities, with no claim for a value of a physical parameter.
    f = Q
    ci0,cj0 = f(2,7), f(5,7)
    for g in (f(0), f(1,8), f(1,3), f(1,2), f(3,4), f(1)):
        ci,cj=ci0,cj0
        d0=cj-ci
        for n in range(1,8):
            fwd,bwd=g*ci,g*cj
            require(fwd+bwd==g*(ci0+cj0),"Gross sum")
            if g:
                require((bwd-fwd)/(bwd+fwd)==(cj-ci)/(ci+cj),"Net to gross")
            ci,cj=ci+bwd-fwd,cj+fwd-bwd
            require(ci+cj==ci0+cj0 and min(ci,cj)>=0,"Conservation/positivity")
            require(cj-ci==(1-2*g)**n*d0,"Contrast")
            require(ci-ci0==(1-(1-2*g)**n)*d0/2,"Cumulative transfer")
    try:
        memory_share(1,1,1)
    except ValueError:
        pass
    else:
        raise AssertionError("Fixed memory must be uninformative")
    # Three-node shape: two edges of weight 1. L eigenvalues 1 and 3.
    # Recover sin^2(phi/2) from one unforced wave step with equal starting states.
    for k,s2 in [(f(1,5),f(3,2)),(f(1,10),f(3))]:
        ys=[]
        for v in ((1,0,-1),(1,-2,1)):
            a,b,c=v
            L=(a-b,2*b-a-c,c-b)
            wave=tuple(u-s2*k*du for u,du in zip(v,L))
            twice_cos=(wave[0]+a)/a
            require(all(w+u==twice_cos*u for w,u in zip(wave,v)),"Mode match")
            ys.append((2-twice_cos)/4)
        require(ys[0]/ys[1]==f(1,3) and all(0<z<1 for z in ys),"Relative phases")
    # H2 ledger means and reconstructed target mean printed in the note.
    k=memory_share(*map(Q,("0.011195821077066005","0.025660882110300046","0.13173799635401634")))
    st=1-Q("0.0021859845650080093")/Q("0.003262663529862701")
    print("PASS  Exact pair, singular-memory and conditional phase checks.")
    print("Printed summaries only, exposure and stabilizer:",float(k),float(st))

def replay(path):
    import numpy as np
    root="MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/"
    with zipfile.ZipFile(path) as z:
        def read(name):
            return z.read(root+name)
        def source(name):
            return read("SOURCE_INPUTS/"+name)
        def array(name):
            return np.load(io.BytesIO(source(name+".npy")),allow_pickle=False).astype(float)
        def ledger(name):
            return list(csv.DictReader(io.StringIO(read("LEDGER/"+name+".csv").decode("utf-8-sig"))))
        def tdata(name):
            return {r['stage']:r for r in ledger(name)}
        def gm(*fields):
            return np.exp(sum(np.log(np.clip(x,1e-12,1)) for x in fields)/len(fields))
        def norm(x):
            lo=np.min(x)
            span=np.max(x)-lo
            return (x-lo)/span if span>=1e-12 else np.zeros_like(x)
        def edges():
            for a in range(3):
                i,j=[slice(None)]*3,[slice(None)]*3
                i[a],j[a]=slice(None,-1),slice(1,None)
                yield tuple(i),tuple(j)
        def bound(x):
            y=np.zeros_like(x)
            n=np.zeros_like(x)
            for i,j in edges():
                d=abs(x[i]-x[j])
                y[i]+=d
                y[j]+=d
                n[i]+=1
                n[j]+=1
            return y/np.maximum(n,1)
        def internal(x,strength,q):
            delta=np.zeros_like(x)
            for i,j in edges():
                f=strength/6*((q[i]+q[j])/2)*(x[j]-x[i])
                delta[i]+=f
                delta[j]-=f
            close((x+delta).sum(),x.sum(),"N6 conservation",1e-9)
            return x+delta
        # Hold back both entries. No code is loaded from the archive.
        raw=source("phase3_ready_pipeline.json")
        require(hashlib.sha256(raw).hexdigest()=="bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef","Expected original phase3_ready_pipeline.json")
        masked,n=re.subn(rb'("(?:coupling_interface_exposure|dynamic_equilibrium_stabilizer)"\s*:\s*)[-+.0-9eE]+',rb'\1null',raw)
        require(n==2,"Mask count")
        params=json.loads(masked)['regions']
        def par(n,key):
            v=params["T"+str(n)]["environmental_effects"][key]
            require(v is not None,"Attempt to read withheld input")
            return v
        channels=dict(zip(json.loads(source("hydrogen_v2_manifest.json"))["channel_order"],array("hydrogen_v2_source_projection_4d")))
        chi=array("hydrogen_v2_chirality_field")
        er=array("er_foam_chirality_tensor_7x2x2x2x2x2")
        xx,yy,zz=np.indices(chi.shape)%2
        def tile(op,p):
            return er[op,xx,yy,zz,(chi>=0).astype(int),p]
        env=channels["environment_admissibility"]
        resistance=channels["redistribution_resistance"]
        pbase=gm(channels["core_persistence_protium"],channels["closure_topology"],resistance,env)
        def target(p):
            e=tile(2,p)
            return np.clip(pbase*(e/e.mean()),0,1)
        single=tdata("ONE_H_T0_T7_control")
        field="environment_persistent_memory_mean"
        d=1-float(single['T6'][field])/float(single['T5'][field])
        pb=par(4,'persistence_bias_strength')
        kg=par(4,'knot_admissibility_gain')
        gain=par(5,'dynamic_equilibrium_gain')
        p4=((1-kg)*pb+kg)*target(0)
        p5=(1-gain)*p4+gain*target(1)
        p6=(1-d)*p5+d*target(1)
        print("T6 stabilizer inferred from the single-manifold persistent-memory control",d)
        def reconstruct(disabled):
            t=tdata("PAIR_CLOSURE_ABLATION_T0_T7" if disabled else "T0_T7_stage_metrics")
            pair=channels["pair_closure_topology_H2"]
            if disabled:
                pair=np.zeros_like(pair)
            for stage,ps in [('T4',p4),('T5',p5),('T6',p6)]:
                close(ps.mean(),float(t[stage]["persistence_mean"]),stage+" persistence")
            # With two identical manifolds these are the T6 environment inputs.
            target_coupling=norm(gm(pair,env,0.1+0.9*norm(2*bound(p6))))
            if disabled:
                # A zero factor is floored by the archive. Positive constant
                # rescaling then cancels on the active min-max branch.
                residual=norm((np.clip(env,1e-12,1)*(0.1+0.9*norm(2*bound(p6))))**(1/3))
                require(np.max(abs(target_coupling-residual))<1e-12, "Floor cancellation")
                require(target_coupling.mean()>0 and norm(pair).max()==0, "Control")
            key="environment_corridor_memory_mean"
            m5,m6=float(t['T5'][key]),float(t['T6'][key])
            k=memory_share(m5,m6,target_coupling.mean())
            require(0<=k<=1,"Invalid exposure")
            # Rebuild only those upstream quantities needed for R1 and R2.
            c=channels["occupancy_load_1e"].copy()
            inventory=c.sum()
            shell=channels["shell_occupancy_1s"].copy()
            adj=gm(channels["chirality_abs_admissibility"],env)
            a=par(1,'admissibility_amplification')
            adj=np.clip(adj+a*norm(abs(chi))*tile(0,0)*(1-adj),0,1)
            am=a*norm(abs(a*(2*chi*c)/(1+2*c)))
            def conduct():
                return np.clip(env*(1+0.10*am),0,1.1)
            u=par(2,'local_adjacency_weight')
            c=internal(c,u,conduct()*adj)
            grad=norm(bound(2*c))
            am=(1-u)*am+u*grad
            v=par(3,'propagation_reinforcement')
            c=internal(c,v,conduct()*adj)
            m=par(3,'corridor_memory')*norm(gm(pair,env,gm(shell,shell)))
            close(m.mean(),m5,'T5 corridor')
            am=(1-v)*am+v*norm(grad+m)
            am=(1-pb)*am+pb*norm(bound(2*p4))
            c=internal(c,par(5,'occupancy_drift_strength'),conduct()*resistance)
            shell=internal(shell,par(5,'shell_mobility_strength'),conduct()*env)
            cg=par(5,'continuity_gradient_strength')
            am=(1-cg)*am+cg*norm(m+norm(2*bound(p5)))
            c=internal(c,par(6,'continuity_current_strength'),conduct()*resistance)
            shell=internal(shell,par(6,'shell_circulation_strength'),conduct()*env)
            c*=inventory/c.sum()
            S=norm(gm(gm(shell,shell),env,0.05+0.95*norm(2*norm(bound(p6)))))
            frac=(k*S*c).sum()/inventory
            print("Pair source disabled:",disabled,"sites:",S.size)
            print("Mean target, inferred exposure, weighted surface, one-way fraction:",
                  target_coupling.mean(),k,(S*c).sum()/inventory,frac)
            return k,S.mean(),frac
        predictions=[reconstruct(False),reconstruct(True)]
        # No R-cycle numbers were supplied to the reconstruction.
        close(predictions[0][0],predictions[1][0],"Exposure across both branches")
        for (k,s,frac),name in zip(predictions,["R0_R7_three_cycle_metrics","PAIR_CLOSURE_ABLATION_R0_R7"]):
            rows=ledger(name)
            for n in range(1,4):
                r={x["metric"]:float(x["value"]) for x in rows if int(x["cycle"])==n}
                close(s,r["surface_map_mean"],"R1 mean")
                for a,b in (("A","B"),("B","A")):
                    close(frac,r[f"gross_exchange_{a}_to_{b}_fraction"],"Gross fraction")
                    close(0,r[f"net_inventory_change_{a}_fraction"],"Net change")
                if r["pair_corridor_survives"]:
                    d2=(1-r["damped_strain"]/r["elastic_strain_weighted"])/r["recoverability_weighted"]
                    close(d,d2,"R6 versus single-manifold stabilizer")
        print("PASS  Compared 12 one-way and 12 net records from 2 branches x 3 cycles.")
        # Unseal only for audit after all computations.
        control=json.loads(raw)["regions"]["T6"]["environmental_effects"]
        close(predictions[0][0],control["coupling_interface_exposure"],"Configuration exposure")
        close(d,control["dynamic_equilibrium_stabilizer"],"Configuration stabilizer")
        print("PASS  Recovered values match both withheld settings.")
        print("The T records encode the inputs. This is internal consistency only.")
if __name__=="__main__":
    exact()
    if len(sys.argv)==2:
        replay(Path(sys.argv[1]))
    elif len(sys.argv)>2:
        raise SystemExit("Supply just the original H2 ZIP, or no arguments.")
    else:
        print("No archive supplied. Full field reconstruction skipped.")
