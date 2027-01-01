"""Exact finite enumeration for the frozen three-mark cone. Python 3.10+, SymPy."""
import sys, json
from pathlib import Path
from math import gcd, comb
from collections import Counter
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'01_New_results/A_Winding'))
from winding import B, P, T, r, flat, dyad, to_sym, edges, s
if not __debug__: raise RuntimeError('Run with assertions enabled')

def integral(v):
    n=s.ilcm(*(a.q for a in v))
    z=[int(a*n) for a in v]
    return [x//gcd(*z) for x in z] if any(z) else z

def push(basis,v):
    # Echelon pivoting in insertion order. Rows have zeros at all earlier pivots.
    v=list(v)
    for pivot,row in basis:
        if v[pivot]:
            v=[a*row[pivot]-b*v[pivot] for a,b in zip(v,row)]
            if not any(v): return basis
            g=gcd(*v)
            v=[a//g for a in v]
    for i,x in enumerate(v):
        if x: return basis+[(i,v)]
    return basis

def connected():
    neighbors=[{j for j,k in edges if k==i}|{k for j,k in edges if i==j} for i in range(24)]
    assert all(len(neighbors[i]&neighbors[j])<2 for i,j in combinations(range(24),2))
    levels={1:{frozenset([i]) for i in range(24)}}
    for size in range(2,8):
        levels[size]={u|{j} for u in levels[size-1] for i in u for j in neighbors[i]-u}
    assert [len(z) for z in levels.values()]==[24,33,62,141,330,781,1808]
    return {k:sorted(tuple(sorted(g)) for g in v) for k,v in levels.items()}

def inspect(d,levels):
    H=r.row_join(P[:,d])
    K=H.T*H
    assert K.det()>0
    A=(T*dyad(H)).T
    assert A*s.ones(24,1)==flat(K)
    C=integral(flat(K))
    diff=[[integral(A[:,j]-A[:,i]) for j in range(24)] for i in range(24)]
    def span(sub):
        M=[]
        for j in sub[1:]: M=push(M,diff[sub[0]][j])
        return M
    def static(sub):
        M=span(sub)
        return len(push(M,C))==len(M)
    def columns(sub):
        return s.Matrix.hstack(*(A[:,j]-A[:,sub[0]] for j in sub[1:]))
    def tf(w):
        X=to_sym(w)
        return X-s.trace(K.inv()*X)*K/3
    quartets=[sub for sub in combinations(range(24),4) if static(sub)]
    assert len(quartets)==(8 if d in (10,25) else 0)
    for g in quartets:
        W=columns(g)
        assert W.rank()==W.row_join(flat(K)).rank()==3
        assert s.Matrix.vstack(*(tf(v) for v in W.columnspace())).rank()==3
    counts={}
    for k,groups in levels.items():
        hits=[sub for sub in groups if static(sub)]
        counts[k]=[len(hits),sum(len(span(g))==6 for g in hits)]
    assert counts[7][1]>0
    result=dict(edge=edges[d],four_static=quartets,four_static_and_TT=0,
                connected_static_and_full_rank_counts=counts)
    if d!=0:return result
    assert all(counts[k]==[0,0] for k in range(1,7))
    assert counts[7]==[822,822]
    # Independent exact solution on one common connected set of seven sites.
    g=(0,1,2,4,5,10,11)
    assert g in levels[7]
    W=columns(g)
    assert W.rank()==6 and W*W.inv()==s.eye(6)
    result['seven_site_example']=g
    assert all(static(v)==(columns(v).rank()==columns(v).row_join(flat(K)).rank())
               for v in levels[4])
    # Unrestricted five-site supports with static in span.
    fives=[v for v in combinations(range(24),5) if static(v)]
    assert set(fives)=={(2,i,14,j,22)for i in range(5,9) for j in range(17,21)}
    assert all(columns(f)==columns(fives[0]) for f in fives)
    W=columns(fives[0])
    assert W.rank()==W.row_join(flat(K)).rank()==4
    M=[tf(w) for w in W.columnspace()]
    assert s.Matrix.hstack(*(flat(w) for w in M)).rank()==3
    x,y,z=s.symbols('x y z')
    R=s.Matrix.hstack(*(w*s.Matrix([x,y,z]) for w in M))
    minors=[s.expand(R.extract(i,j).det()) for i in combinations(range(3),2)
            for j in combinations(range(R.cols),2)]
    basis=[x*x,x*y,x*z,y*y,y*z,z*z]
    Q=s.Matrix([[m.coeff(b) for b in basis] for m in minors])
    assert Q*s.Matrix(basis)==s.Matrix(minors)
    assert Q.rank()==5 and Q[:,0].is_zero_matrix
    assert R.subs({x:1,y:0,z:0}).rank()==1
    result['five_site_static_count']=len(fives)
    result['five_site_only_TT_axis_in_return_coordinates']=[1,0,0]
    result['five_site_minor_coefficient_rank']=Q.rank()
    # Single-bond changes with opposite memory increments at the endpoints.
    cnt=Counter()
    for i,j in edges:
        v=A[:,i]-A[:,j]
        S=to_sym(v)
        cnt[(int(S.rank()),int(tf(v).rank()),bool(s.trace(K.inv()*S)==0))]+=1
        if S.rank()==2 and s.trace(K.inv()*S)==0:
            assert (i,j)==(23,21) and S*s.Matrix([16,10,33])==s.zeros(3,1)
    assert sum(n for (_,t,_),n in cnt.items() if not t)==6
    result['single_bond_full_rank_shape_rank_trace_zero']={str(k):v for k,v in sorted(cnt.items())}
    return result

def main():
    levels=connected()
    out=[inspect(d,levels) for d in range(30)]
    assert sum(len(v['four_static']) for v in out)==16
    print(json.dumps(dict(total_four_site_tests=30*comb(24,4),
          connected_sets_by_size={k:len(v) for k,v in levels.items()},
          per_internal_mark=out),indent=2,sort_keys=True))
if __name__=='__main__':main()
