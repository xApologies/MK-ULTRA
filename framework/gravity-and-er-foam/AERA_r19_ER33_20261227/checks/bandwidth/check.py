"""aera • ER footprint comparisons. Python 3.9+ standard library.
Run python check.py to check the published CSVs without modifying them.
Run python check.py --write NEW_DIR to make independent tables in an empty directory.
"""
import csv
import io
import math
import sys
from fractions import Fraction as F
from pathlib import Path

BASE = Path(__file__).resolve().parent
def require(ok, label):
    if not ok:
        raise ValueError(label)

def share(x):
    return f"{float(x):.10f}"

def table(rows):
    out=io.StringIO(newline="")
    csv.writer(out,lineterminator="\n").writerows(rows)
    return out.getvalue()

def disk(f):
    # x = squared relative radius. Normalized radial weights 2x and 3(1-x)^2.
    slope=f*f
    restoring=1-(1-f)**3
    return f, slope, restoring, (slope+restoring)/2, (3*slope+2*restoring)/5

def disk_numeric(f):
    # Integrate using radius rather than area coordinate. Unit radius and peak,
    # tension=1. Factor 2*r accounts for area. Five-point Gauss-Legendre.
    a=math.sqrt(5-2*math.sqrt(10/7))/3
    b=math.sqrt(5+2*math.sqrt(10/7))/3
    W=(322+13*math.sqrt(70))/900
    w=(322-13*math.sqrt(70))/900
    def integrate(end):
        s=[0.0]*5
        for node,wt in [(0,128/225),(-a,W),(a,W),(-b,w),(b,w)]:
            r=(1+node)*end/2
            h=1-r*r
            dh=-2*r
            e=dh*dh/2
            g=3*h*h
            for j,val in enumerate((1,e,g,e+g,e+2*h*h)):
                s[j]+=wt*end*r*val
        return s
    return [u/v for u,v in zip(integrate(math.sqrt(float(f))),integrate(1))]

def sphere(f,axis):
    # Exact cap integrals of the two printed examples, plus an axial control
    # for the local limiting case of the round connection with k=0, dk!=0.
    term=f*(1-f)*(1-2*f)
    return (f, f+F(11,25)*term*((axis==0)-(axis==1)),
            f+term*(F(1,2) if axis==0 else -F(1,4)))

def sphere_numeric(f,axis):
    # Direct quadrature using the actual vector components after rotation.
    # z is the cosine relative to the cap center. For f of the sphere,
    # z ranges from 1-2f to 1. Eight azimuths and two Gauss latitudes
    # integrate these quadratics exactly up to floating point roundoff.
    f=float(f)
    s=[0.0]*3
    for node in [-1/math.sqrt(3),1/math.sqrt(3)]:
        z=1-f+node*f
        r=math.sqrt(max(0,1-z*z))
        for j in range(8):
            phi=2*math.pi*(j+0.35)/8
            v=[0.0]*3
            v[axis]=z
            v[(axis+1)%3]=r*math.cos(phi)
            v[(axis+2)%3]=r*math.sin(phi)
            x,y,t=v
            # Hodge dual with a pure skew part along axis 1 has rows
            # (0,0,0),(0,0,-1),(0,1,0). Sum squared cross-product norms.
            axial=(x*x+y*y)+(x*x+t*t)
            vals=[1,1+.44*(x*x-y*y),.75*axial]
            for k,val in enumerate(vals):
                s[k]+=val*f/16
    return s

def run():
    rows=[["area_fraction","peak_over_cut","uniform","rim","restoring_only","equal_elastic_terms","matched_at_half"]]
    caps=[["cap_fraction","axis","uniform","r19_fig_32_159","round_pure_gradient"]]
    err=0.0
    last={}
    for j in range(101):
        f=F(j,100)
        fields=disk(f)
        ratio=share(1/(1-f)) if f<1 else "limit"
        rows.append([share(f),ratio]+list(map(share,fields)))
        tests=[("disk",fields,disk_numeric(f))]
        for axis in range(3):
            xs=sphere(f,axis)
            caps.append([share(f),axis+1]+list(map(share,xs)))
            tests.append((str(axis),xs,sphere_numeric(f,axis)))
            require(all(x+y==1 for x,y in zip(xs,sphere(1-f,axis))),"cap complement")
        for key,exact,quad in tests:
            require(all(0<=u<=1 for u in exact),"bounds")
            require(all(v<=u for v,u in zip(last.get(key,[0]*len(exact)),exact)),"nested monotonicity")
            last[key]=exact
            err=max(err,*[abs(float(u)-v) for u,v in zip(exact,quad)])
    require(err<1e-12,"quadrature")
    require(disk(F(1,2))==(F(1,2),F(1,4),F(7,8),F(9,16),F(1,2)),"half disk")
    require(disk(F(1,4))[-1]==F(43,160),"matched control at quarter")
    require(disk(F(3,4))[-1]==F(117,160),"matched control at three quarters")
    # Exact figure 32.159 percentages and independent angular check
    require([sphere(F(1,4),a)[1] for a in range(3)]==[F(233,800),F(167,800),F(1,4)],"quarter cap")
    require([sphere(F(1,4),a)[2] for a in range(3)]==[F(19,64),F(29,128),F(29,128)],"axial check")
    require(all(x==F(1,2) for a in range(3) for x in sphere(F(1,2),a)),"half cap")
    # Independent channel check for the additive V17 candidate and the
    # historical N.7b affinity. Each check uses explicitly stipulated inputs.
    channels=[["first","second","aggregate_density","first_share_if_exclusive"]]
    for x,y in [(1,3),(2,2),(3,1)]:
        density=x+y
        require(density==4,"fixed aggregate")
        channels.append([x,y,density,share(F(x,x+y))])
    affinities=[(1+sign*F(1,2))/2 for sign in [1,-1]]
    require(affinities==[F(3,4),F(1,4)],"historical affinity")
    # Largest local deviation of the printed directional weight is 0.44.
    # Check that the proposed nonnegative sum of squared components agrees.
    for i in range(41):
        for j in range(41-i):
            a,b=F(i,40),F(j,40)
            c=1-a-b
            require(F(6,100)*(1-a)+F(94,100)*(1-b)+F(1,2)*(1-c)==1+F(11,25)*(a-b),"component identity")
    print("PASS   101 disk fractions and 303 direction caps")
    print("Largest absolute difference from independent quadrature",format(err,'.3g'))
    print("PASS   Bounds, nested shares, cap complements, control values and channel checks")
    return {"disk.csv":table(rows),"directions.csv":table(caps),"channels.csv":table(channels)}

if __name__=="__main__":
    tables=run()
    if len(sys.argv)==3 and sys.argv[1]=="--write":
        target=Path(sys.argv[2])
        target.mkdir(parents=True,exist_ok=True)
        require(not any(target.iterdir()),"output must be empty")
        for key,data in tables.items():
            (target/key).write_bytes(data.encode())
        print("New tables written to",target)
    elif len(sys.argv)==1:
        for key,data in tables.items():
            require((BASE/key).read_text(encoding='utf-8')==data,key+" mismatch")
        print("PASS   All recorded tables match")
    else:
        raise SystemExit(__doc__)
