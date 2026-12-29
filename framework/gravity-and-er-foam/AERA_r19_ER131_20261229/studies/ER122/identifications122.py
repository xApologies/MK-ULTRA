"""ER122. Counterfactual literal quotient of positions, not fiber transport."""
from pathlib import Path
from itertools import product
from collections import Counter
from contextlib import redirect_stdout
import io,json,runpy

def verify(r10=None):
    root=Path(__file__).resolve().parent
    if not __debug__:raise RuntimeError("Enable assertions.")
    if r10 is None:
        with redirect_stdout(io.StringIO()):
            r10=runpy.run_path(str(root/'R10_verifier.py.txt'))
    r=json.loads((root/'contact.json').read_text(encoding='utf-8'))
    names=dict(q11='A',q12='B',q22='C',q21='D')
    seeds={names[s.name]:r['input_'+dict(L='A',R='B')[s.chirality]]['matrix'] for s in r10['s2'].values()}
    V=set(product('ABCD',range(2),range(2),range(2)))
    F={(h,i,j,z) for h,i,j,z in V if (seeds[h][i][j]=='E')!=bool(z)}
    P={h:sorted(p for p in V-F if p[0]==h and p[-1]==0) for h in 'ABCD'}
    edges={k:(P[names[a]][i],P[names[b]][j]) for k,a,i,b,j in r10['ep']}
    assert len(edges)==4
    u,v=('A',0,1,1),('B',0,0,1)
    def classes(mode):
        cls={p:p for p in V}
        for a,b in edges.values():
            for p in sorted(V):
                if p[0]!=a[0]:continue
                selected=(p==a or mode=='all'
                    or (mode=='column' and a[:3]==p[:3])
                    or (mode=='star' and sum(i!=j for i,j in zip(a,p))==1))
                if not selected: continue
                q=(b[0],p[1],1-p[2],p[3])
                assert (p in F)==(q in F)
                if p==a:assert q==b
                c,d=cls[p],cls[q]
                cls={t:c if s==d else s for t,s in cls.items()}
        assert (cls[u]==cls[v])==(mode!='point')
        groups=[{t for t,s in cls.items() if s==c} for c in set(cls.values())]
        assert all(len({p[0] for p in B})==len(B) for B in groups)
        def multiplicities(points):
            return Counter(len(B) for B in groups if B<=points)
        return len(groups),multiplicities(F),multiplicities(V-F)
    assert classes('point')==(28,{1:16},{1:8,2:4})
    assert classes('column')==(24,{1:8,2:4},{1:8,2:4})
    assert classes('star')==(18,{4:2,2:4},{1:8,2:4})
    assert classes('all')==(8,{4:4},{4:4})
    print('PASS only as counterfactual position identifications. Point, column, neighbor-star and full-chart quotients have 28, 24, 18 and 8 classes. Only the point join keeps both partners distinct.')
if __name__=='__main__':verify()
