"""Exact search on potentials constant on each connected uncut component."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'01_New_results/A_Winding'))
from winding import B,P,T,r,dyad,flat,edges,s
from reach import push,integral
if not __debug__:raise RuntimeError('Enable assertions')
R=r.row_join(P[:,0])
A=(T*dyad(R)).T
G=A*B*B.T
C=flat(R.T*R)
c=integral(C)
den=s.ilcm(*(a.q for a in G))
terms=[tuple(int(a*den) for a in G[:,i]) for i in range(24)]
assert G*s.ones(24,1)==s.zeros(6,1)
from functools import lru_cache
@lru_cache(maxsize=60000)
def column(mask):
    return tuple(sum(t) for t in zip(*(terms[i]for i in range(24) if mask>>i&1)))
def test(k):
    visited=static=full=0
    def visit(blocks, forbidden, cut, pos):
        nonlocal visited,static,full
        if cut>k:return
        if pos==len(edges):
            if cut!=k:return
            group=sorted(set(blocks))
            visited+=1
            base=[]
            for v in group[:-1]:
                base=push(base,column(v))
            if len(push(base,c))==len(base):
                static+=1
                if static==1:
                    Z=s.Matrix(24,len(group)-1,lambda i,j:int(group[j]==blocks[i]))
                    H=G*Z
                    V,params=H.gauss_jordan_solve(C)
                    V=V.subs(dict.fromkeys(params,0))
                    x=Z*V
                    assert G*x==C and sum(bool(q)for q in B.T*x)==k
                    print('static witness',k,[(i,str(v)) for i,v in enumerate(x) if v],flush=True)
                if len(base)==6:
                    full+=1
                    if full==1:
                        Z=s.Matrix(24,len(group)-1,lambda i,j:int(group[j]==blocks[i]))
                        assert (G*Z).rank()==6
                        print('full basis',k,[[i for i,a in enumerate(blocks) if a==g] for g in group[:-1]],flush=True)
            return
        i,j=edges[pos]
        u,v=blocks[i],blocks[j]
        if u==v:
            visit(blocks,forbidden,cut,pos+1)
            return
        if cut<k:visit(blocks,forbidden+[(i,j)],cut+1,pos+1)
        merged=u|v
        if all(not ((merged>>a)&(merged>>b)&1) for a,b in forbidden):
            visit([merged if a==u or a==v else a for a in blocks], forbidden, cut,pos+1)
    visit([1<<i for i in range(24)],[],0,0)
    print('cut size, partitions, static, full',k,visited,static,full,flush=True)
    assert (visited,static,full)=={6:(2808,0,0),7:(12320,0,0),8:(45657,0,0),9:(170508,0,0),10:(595140,81,81)}[k]
    return static,full

if __name__=='__main__':
    for k in range(6,12):
        if test(k)[1]:break
