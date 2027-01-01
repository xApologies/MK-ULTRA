"""Replay the 3-site Science 01 work fixture with exact rational arithmetic.
Optional argument is an unmodified copy of results/work.tsv from the pinned commit.
No archived code is executed. With --write the derived table is written only if absent.
"""
from fractions import Fraction as Q
from pathlib import Path
import csv,io,hashlib,sys
def series():
    # All inputs below are the decimal values from the pre-existing work() diagnostic.
    x=[Q(3,10),Q(6,10),Q(-1,10)]
    y=[Q(2,10),Q(7,10),Q(4,10)]
    old=None
    for n in range(16):
        g=[Q(1+n%2,4),Q(1,8)]
        drive=[Q(1,100),Q((-1)**n,50),Q(3,100)]
        z=[2*x[i]-y[i]+drive[i] for i in range(3)]
        for i,w in enumerate(g):
            force=w*(x[i]-x[i+1])
            z[i]-=force
            z[i+1]+=force
        v=[(p-q)/2 for p,q in zip(z,y)]
        d=[p-q for p,q in zip(z,x)]
        E=[p*p/2 for p in d]
        B=[]
        J=[]
        for i,w in enumerate(g):
            p=w*(x[i]-x[i+1])*(z[i]-z[i+1])/4
            E[i]+=p
            E[i+1]+=p
            B.append(w*(d[i+1]**2-d[i]**2)/8)
            J.append(w*(x[i]-x[i+1])*(v[i]+v[i+1])/2)
        def div(L):return [L[0],L[1]-L[0],-L[1]]
        P=[h+b for h,b in zip(E,div(B))]
        assert min(P)>0
        if old is not None:
            eo,po,bo,go=old
            corrected=[f-b+c for f,b,c in zip(J,B,bo)]
            work=[Q(0)]*3
            source=[a*b for a,b in zip(drive,v)]
            for i,w in enumerate(g):
                f=(w-go[i])*(y[i]-y[i+1])*(x[i]-x[i+1])/4
                work[i]+=f
                work[i+1]+=f
            for incoming,outgoing,flux in [(eo,E,J),(po,P,corrected)]:
                for i,out in enumerate(div(flux)):
                    assert outgoing[i]-incoming[i]+out==source[i]+work[i]
            yield n,po,corrected,eo,J,(sum(E)-sum(eo),sum(source),sum(work))
        old=E,P,B,g
        y,x=x,z

def run():
    f=io.StringIO()
    output=csv.writer(f,lineterminator='\n')
    output.writerow(['update','edge','positive_E_in_left','positive_E_in_right','signed_current','test','symmetric_E_in_left','symmetric_E_in_right','symmetric_current','global_change','probe_work','graph_work'])
    totals=[]
    counts=[]
    stable=[]
    for n,P,J,E,I,glob in series():
        totals.append(glob)
        for i in range(2):
            v=(P[i]-P[i+1])*J[i]
            flag='uphill' if v<0 else ('downhill' if v>0 else 'tie')
            counts.append(flag)
            if v<0 and J[i]*I[i]>0 and (P[i]-P[i+1])*(E[i]-E[i+1])>0:
                stable.append((n,i))
            output.writerow([n,f'{i}-{i+1}',P[i],P[i+1],J[i],flag,E[i],E[i+1],I[i],*glob])
    print('Positive incoming storage test', {s:counts.count(s) for s in ('uphill','downhill','tie')})
    assert len(counts)==30 and counts.count('uphill')==10
    assert len(stable)==9
    print('Opposed for both definitions with the same signs',stable)
    print('Global sums (change, probe, graph)',[float(sum(t)) for t in zip(*totals)])
    p=Path(__file__).with_name('local_path.csv')
    if '--write' in sys.argv:
        with p.open('xb') as stream:stream.write(f.getvalue().encode())
    else:assert p.read_text()==f.getvalue()
    args=[a for a in sys.argv[1:] if a!='--write']
    if args:
        data=Path(args[0]).read_bytes()
        assert hashlib.sha256(data).hexdigest()=='4ae0ef9f239b3815f3b3c335a04818f6c8f065df604b9e98fe23b93345979f29'
        rows=list(csv.DictReader(io.StringIO(data.decode()),delimiter='\t'))
        assert len(rows)==len(totals)==15
        for i,row in enumerate(rows):assert int(row['n'])==i+1
        errs=[abs(Q(row[key])-q) for row,vals in zip(rows,totals) for key,q in zip(('change','source','edge'),vals)]
        print('Largest deviation from archived rounded table in 45 entries',float(max(errs)))
        assert max(errs)<Q(1,10**14)
    print('Verified 45 local balances in each allocation and all 30 edge records.')
if __name__=='__main__':run()
