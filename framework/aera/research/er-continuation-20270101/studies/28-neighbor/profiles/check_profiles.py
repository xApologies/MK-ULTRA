"""Order, local reconstruction, and a test of a sign change due to the opposite memory."""
from pathlib import Path
from contextlib import redirect_stdout
from fractions import Fraction as F
import csv,runpy,io,sys
root=Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    h=runpy.run_path(str(root/'h2'/'check_h2.py'))
D=h['D'];rows=h['rows']
def adjacent(c):return tuple(c[i]+c[(i+1)%6] for i in range(6))
def sample(c):
    r=adjacent(c);return tuple(F(a,max(r)) for a in r)
def trace(l):
    q='012012';out=[];paid=[]
    for j in l:
        i=int(j);r=rows[q,j]
        c=list(map(int,r['stocks_before'].split()))
        d=int(r['debit']);c[i]-=d;c[i-1]+=d
        if d:paid.append((j,tuple(c)))
        out.append(tuple(c))
        q=q[:i]+str((int(q[i])-1)%3)+q[i+1:]
    assert int(rows[q,'0']['debit'])==3
    return out,paid,q
# Identity across every current stock profile.
for q in {q for q,j in rows}:
    c=next(list(map(int,v['stocks_before'].split())) for (z,j),v in rows.items() if z==q)
    assert sorted(c)==[5]*4+[8]*2
    r=adjacent(c);u=sample(c)
    for t in range(6):
        i,j,k=(t+1)%6,(t+3)%6,(t+5)%6
        assert r[i]+r[j]+r[k]==36
        M=16 if any(u[a] in (F(5,8),F(13,16)) for a in (i,k)) else 13
        assert M==max(r) and u[j]==F(36,M)-u[i]-u[k]
for i in [0,2,4]:
    assert [w for w,v in D[1].items() if v[2][i]==D[1]['210543'][2][i]]==['210543']
print('PASS all 63 profiles and six addresses. Neighbor gross readings determine opposite exposure. Each neighbor alone flags A at sample 3 in this synchronized phase.')
# Older swap, same current round, same direct contact samples at four slots.
P,Q='410352','410532';suffix='254103'
s,t=trace(P+suffix),trace(Q+suffix)
assert s[1:]==t[1:] and s[2]=='120120'
assert [i+1 for i,(c,d) in enumerate(zip(s[0],t[0])) if c!=d]==[4]
for i,(c,d) in enumerate(zip(s[0],t[0]),1):
    assert [j for j,(u,v) in enumerate(zip(adjacent(c),adjacent(d))) if u!=v]==([1,3] if i==4 else [])
    assert [j for j,(u,v) in enumerate(zip(sample(c),sample(d))) if u!=v]==([1,3] if i==4 else [])
a,b=[list(h['exact']([w,suffix])) for w in (P,Q)]
leader=h['leaders'];gt=h['above']
assert [leader(d) for d in a[-4:]]==[1,2,2,2]==[leader(d) for d in b[-4:]]
assert gt(a[8],b[8],0,1) and gt(b[8],a[8],2,5)
for x,y in zip(a[9:],b[9:]):
    assert gt(y,x,0,2) and gt(y,x,0,5)
    assert gt(x,y,2,5) and gt(y,x,4,5)
    # larger K5 despite the smaller Z5, via the smaller denominator.
    assert x[0][5]*y[0][2]>y[1][5]*x[1][2]
lo=a[-1][2][5]-b[-1][3][5]
hi=a[-1][3][5]-b[-1][2][5]
assert F(5,10**7)<lo<=hi<F(6,10**7)
print('PASS older silent swap. Raw and normalized inputs agree at 0,2,4,5 throughout. Only 1,3 differ at mark 4.')
print('PASS slots 1,2,2,2 maximize at samples 9 to 12. The opposite memory reverses the returning candidate ranking. Its difference is between 5/10^7 and 6/10^7. Returned corridor rank is opposite.')
# Alternative X/Y. Replacing the final denominator in Y by the other-slot maximum
# would set K5 to one and reverse the final corridor-memory ranking.
x,y=[list(h['exact'](['431025',w]))[-1] for w in ('521043','521403')]
assert gt(x,y,4,5) and y[4][5]+h['b']*(1-y[3][5])>x[5][5]
print('PASS X/Y. Contact 2 is decisive for the ordering of the returned corridor memories in the final formula.')
if len(sys.argv)>1:
    with redirect_stdout(io.StringIO()):
        g=runpy.run_path(str(root/'selection'/'check_selection.py'))
    U,V=[g['control'](g['passage'](p+suffix)) for p in (P,Q)]
    for u,v in zip(U,V):
        for j in (0,2,4,5):assert u['adj_memory'][j]==v['adj_memory'][j]
    for p,m in ((U,a),(V,b)):
        for a1,a2 in zip(p,m):
            for field,i in (('candidate',2),('corridor_memory',4)):
                assert all(abs(a1[field][j]-float(a2[i][j]))<128*sys.float_info.epsilon for j in range(6))
    assert U[-1]['candidate'][5]>V[-1]['candidate'][5]
    assert U[-1]['corridor_memory'][5]<V[-1]['corridor_memory'][5]
    assert U[-1]['persistent_memory'][5]<V[-1]['persistent_memory'][5]
    assert all((u['ledger']==v['ledger']).all() for u,v in zip(*[g['control']([z for z in g['passage'](w+suffix) if z[1]]) for w in (P,Q)]))
    print('PASS H2 replay agrees. Persistent and corridor memory differ in the same direction. Payment-only replay gives equal ledgers.')
