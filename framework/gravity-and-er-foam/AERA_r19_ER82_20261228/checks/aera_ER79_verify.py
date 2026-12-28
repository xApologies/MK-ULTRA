"""ER79 | Exact tests for the ER78 contrasts. Python 3.10+, standard library.
No arguments runs all finite controls. --example {quadratic,dipole,mixed}
emits input for --case FILE. Give integers or strings such as "-1/3".
For the conditional round radial source test supply "point_gram" (7 by 7),
in order pole,12,0,14,2,16,4, and "degrees" (nonzero kernel support).
Optional "complete":true declares this is the entire harmonic support.
These are normalized S3 ambient inner products. Rank 3 for a subset suffices.
For the intrinsic TT conclusion the radial background needs second derivative
in the height coordinate nonzero on a dense set. The checker cannot certify
that premise or the physical identification from an endpoint table.
--projector FILE takes {"projector":G,"weights":w} where G is a 24 by 24
orthogonal scalar projector and w is a nonnegative 34-vector in ER45 order.
--records FILE takes {"rows":[...]} with 3 columns of signed real response
coefficients in a common orthonormal record, one column per bridge. Include
all normalization factors. Full Gram 2I indicates an isometry on those inputs,
not native membership unless the independent representation contract applies.
"""
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement,product
from pathlib import Path
from collections import Counter
import json,argparse

def need(ok,why):
    if not ok:raise ValueError(why)
def number(x):
    need(type(x) in (str,int,F),'expected integer or rational string')
    return F(x)
def vec(x,n):
    need(type(x)==list and len(x)==n,'row shape')
    return [number(i) for i in x]
def matrix(x,m,n):
    need(type(x)==list and len(x)==m and m,'matrix shape')
    return [vec(row,n) for row in x]
def tab(m,n,fn):
    return [[fn(i,j) for j in range(n)] for i in range(m)]
def eye(n):return tab(n,n,lambda i,j:F(i==j))
def tr(a):return [list(r) for r in zip(*a,strict=True)]
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def mul(a,b):
    bt=tr(b)
    return [[dot(x,y) for y in bt]for x in a]
def scale(a,s):return [[v*s for v in row]for row in a]
def sub(a,b):
    return [[x-y for x,y in zip(r,s,strict=True)]for r,s in zip(a,b,strict=True)]
def row_sub(x,y):return [a-b for a,b in zip(x,y,strict=True)]
def outer(x,y):return [[u*v for v in y]for u in x]
def rank(a):
    basis={}
    for r in a:
        x=list(r)
        for j in range(len(r)):
            f=x[j]
            if f:
                if j in basis:x=row_sub(x,[t*f for t in basis[j]])
                else:
                    basis[j]=[F(v,f) for v in x]
                    break
    return len(basis)
def psd(a):
    need(a==tr(a),'nonsymmetric Gram')
    b=a
    while b:
        v=b[0][0]
        if v<0 or (v==0 and any(b[0])):return False
        rem=[r[1:] for r in b[1:]]
        b=sub(rem,scale(outer(b[0][1:],b[0][1:]),F(1,v))) if v else rem
    return True

edges1=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
contacts=[(12,0),(14,2),(16,4),(15,1)]
edges=edges1+[(i+12,j+12) for i,j in edges1]+contacts
I=eye(24)
C=[row_sub(I[i],I[j]) for i,j in contacts[:3]]
def active(mask):
    return edges[:30]+[e for k,e in enumerate(contacts) if (mask>>k)&1]
def sparse_witnesses(edge_list):
    nbr=[set() for i in I]
    for a,b in edge_list:nbr[a].add(b);nbr[b].add(a)
    cert=[]
    for i,j in edge_list:
        w=[(u,k,v) for u,k in [(i,j),(j,i)] for v in sorted(nbr[k])
           if v!=u and v not in nbr[u] and nbr[u]&nbr[v]=={k}]
        need(w,'edge without a unique two-step witness')
        cert.append(w[0])
    return nbr,cert
def refine(nbr,parts):
    colors=[i+1 if i in parts else 0 for i in range(24)]
    sizes=[len(set(colors))]
    while True:
        labels=[(colors[i],tuple(sorted({colors[j] for j in nbr[i]}-{colors[i]}))) for i in range(24)]
        keys=sorted(set(labels))
        if len(keys)==sizes[-1]:return sizes
        sizes.append(len(keys));colors=[keys.index(l) for l in labels]
def graph_checks():
    count=0;all3={};singles={}
    for mask in range(16):
        nbr,cert=sparse_witnesses(active(mask))
        count+=len(cert)
        sizes=refine(nbr,set(sum(contacts[:3],())))
        need(sizes[-1]==24,'three-profile refinement')
        all3[mask]=sizes
        for j in (0,2):
            sizes=refine(nbr,set(contacts[j]))
            need(sizes[-1]==24,'outer profile refinement')
            singles[mask,j]=sizes
    need(all3[15]==[7,17,24] and count==512,'support tests')
    return count,all3[15],singles[15,0]
def summarize(H):
    return dict(gram=H,visible=[H[i][i]>0 for i in range(3)],rank=rank(H),
        preserves_unnormalized_gram=H==scale(eye(3),2))
def records(data):
    r=data['rows'];need(type(r)==list and r,'three signed response columns needed')
    a=matrix(r,len(r),3)
    return summarize(mul(tr(a),a))
def graph(data):
    G=matrix(data['projector'],24,24);w=vec(data['weights'],34)
    need(tr(G)==G and mul(G,G)==G,'not an orthogonal projector')
    need(min(w)>=0,'negative link')
    A=scale(I,0)
    for (a,b),v in zip(edges,w):
        A[a][a]+=v;A[b][b]+=v;A[a][b]-=v;A[b][a]-=v
    P=mul(C,G)
    H=mul(P,tr(P))
    need(H==mul(P,tr(C)),'projection')
    nearby=all(i==j or A[i][j] or not G[i][j] for i,j in product(range(24),repeat=2))
    comm=mul(A,G)==mul(G,A)
    out=summarize(H)
    out.update(residual_squared=[2-H[i][i] for i in range(3)],projector_rank=rank(G),
        commutes=comm,neighbor_support=nearby,positive_internal=min(w[:30])>0)
    out['ER78_sufficient_sector_test']=comm and out['positive_internal'] and out['preserves_unnormalized_gram']
    if comm and nearby and min(w[:30])>0:
        for i,j in edges[:30]+[e for k,e in enumerate(contacts) if w[30+k]]:
            need(G[i][i]==G[j][j] and G[i][j]==0,'support rigidity')
        if any(w[30:]):need(G==I or G==scale(I,0),'connected projector rigidity')
    return out

def zonal(n,t):
    # Normalized degree-n S3 zonal harmonic and derivative in its dot product.
    if n==0:return F(1),F(0)
    a,b,ap,bp=F(1),2*t,F(0),F(2)
    for _ in range(2,n+1):
        a,b,ap,bp=b,2*t*b-a,bp,2*b+2*t*bp-ap
    return F(b,n+1),F(bp,n+1)
def angular(H,n):
    if n==0:return scale(eye(6),0)
    z=[zonal(n,s) for s in H[0][1:]]
    c=F(n*(n+2),3)
    def entry(i,j):
        r=H[i+1][j+1]
        return (zonal(n,r)[0]-z[i][0]*z[j][0]
                -z[i][1]*z[j][1]*(r-H[0][i+1]*H[0][j+1])/c)
    P=tab(6,6,entry)
    need(psd(P),'projected Gram positivity')
    return P
B=[row_sub(eye(6)[i],eye(6)[i+1]) for i in (0,2,4)]
def harmonic_case(data):
    H=matrix(data['point_gram'],7,7)
    need(all(H[i][i]==1 for i in range(7)) and psd(H) and rank(H)<=4,'invalid S3 points')
    ns=data['degrees']
    need(type(ns)==list and ns and all(type(n)==int and n>=0 for n in ns) and len(ns)==len(set(ns)),'distinct nonnegative degrees')
    complete=data.get('complete',False)
    need(type(complete)==bool,'complete must be Boolean')
    total=scale(eye(3),0);rs={}
    for n in ns:
        R=mul(mul(B,angular(H,n)),tr(B))
        rs[n]=rank(R)
        total=sub(total,scale(R,-1))
    r=rank(total)
    return dict(intrinsic_rank_or_lower_bound=r,exact_on_stated_branch=complete or r==3,
                ranks_by_degree=rs,unweighted_gram_for_kernel_only=total,
                individual_witnesses=[v[i]>0 for i,v in enumerate(total)],
                scope='Round radial branch under common signed source rule. Assumes dense nonzero background second derivative except that zero on the complete spectrum implies zero for any smooth radial background. No physical mapping inferred.')
def fixture(name):
    # Inner products for three orthogonal coordinate-plane pairs on the equator.
    rows=[[1,1,0],[1,-1,0],[0,1,1],[0,1,-1],[1,0,1],[-1,0,1]]
    if name=='mixed':rows[4:]=[[1,0,1],[-1,0,-1]]
    H=tab(7,7,lambda i,j:int(i==j) if min(i,j)==0 else F(dot(rows[i-1],rows[j-1]),2))
    return dict(point_gram=H,degrees=[0,1] if name=='dipole' else [0,2],complete=True)

def stf(m):
    return sub(m,scale(eye(3),F(sum(m[i][i] for i in range(3)),3)))
def dual(w,c):
    a,b,d=w
    return [[c,-d,b],[d,c,-a],[-b,a,c]]
def resp(w):
    return stf(outer(w,w))
def components(t):
    return (F(t[0][0]-t[1][1],2),t[0][1])
def local_checks():
    C3=eye(3)
    for w in product(range(-2,3),repeat=3):
        for c in range(-2,3):
            B=dual(w,c)
            H=mul(B,tr(B))
            need(H==sub(scale(C3,c*c+dot(w,w)),outer(w,w)),'round Gram')
            need(scale(stf(H),-1)==resp(w),'moment sign')
        for v in product(range(-1,2),repeat=3):
            D=scale(sub(resp([a+b for a,b in zip(w,v)]),resp(row_sub(w,v))),F(1,2))
            p,q=components(D)
            need((p,q)==(w[0]*v[0]-w[1]*v[1],w[0]*v[1]+w[1]*v[0]),'TT sign')
            need(p*p+q*q==dot(w[:2],w[:2])*dot(v[:2],v[:2]),'TT magnitude')
    print('625 round Gram identities and 3,375 local signed TT checks passed.')
def fourth_check():
    # Normalized sphere average on the unit S3. Test background s^2 against
    # all ten quadratic monomials in all six symmetric frame components.
    def avg(i,j,k,l):
        return F((i==j and k==l)+(i==k and j==l)+(i==l and j==k),24)
    def oriented(k,a,i):
        if k==0:return int(a==i)
        if i==0:return -int(a==k)
        return int((k,a,i) in [(1,2,3),(2,3,1),(3,1,2)])-int((k,a,i) in [(1,3,2),(3,2,1),(2,1,3)])
    def prod(a,b,i,j):
        return -2*sum(oriented(k,b,i)*avg(0,a,k,j)+oriented(k,b,j)*avg(0,a,k,i) for k in range(4))
    for i,j in combinations_with_replacement(range(4),2):
        for a,b in combinations_with_replacement(range(1,4),2):
            actual=(prod(a,b,i,j)+prod(b,a,i,j))/2
            expected=(int(a==b and i==j==0)-F((a==i and b==j)+(a==j and b==i),2))/6
            need(actual==expected,'unit sphere fourth moments')
    print('All 60 quadratic frame contractions matched.')
def angular_checks():
    for n in range(13):
        need(zonal(n,F(1))==(1,F(n*(n+2),3)),'normalization')
    for name,r in [('dipole',0),('mixed',2),('quadratic',3)]:
        data=fixture(name)
        ans=harmonic_case(data)
        need(ans['intrinsic_rank_or_lower_bound']==r,'finite rank')
        if r==3:need(ans['unweighted_gram_for_kernel_only']==scale(eye(3),F(8,3)),'degree two')
    # Six rational unit points from stereographic coordinates, distinct and off the pole.
    pole=[1,0,0,0]
    pts=[pole]
    for i in range(6):
        v=(1,1+i,2-i)
        d=dot(v,v)
        pts.append([F(1-d,1+d)]+[F(2*x,1+d) for x in v])
    h=mul(pts,tr(pts))
    Z=angular(h,2)
    for i,j in product(range(6),repeat=2):
        u,v=pts[i+1][1:],pts[j+1][1:]
        need(Z[i][j]==F(4,3)*(dot(u,v)**2-F(dot(u,u)*dot(v,v),3)),'degree two dyads')
    for n in (3,4,7,12,23,40):
        A=angular(h,n)
        need(rank(A)==(5 if n==3 else 6),'six endpoints')
        need(rank(mul(mul(B,A),tr(B)))==3,'three independent differences')
    print('Zonal tests passed. Finite controls have intrinsic ranks 0, 2, 3.')
def run():
    print('Support witness count, full and single refinements:',graph_checks())
    w=[1]*34
    S=[16,15,14,13,12,20,19,18,17,23,22,21]
    S+= [S.index(i) for i in range(12,24)]
    for sign,r,s in [(1,1,[True,False,True]),(-1,2,[True,True,True])]:
        g=tab(24,24,lambda i,j:F(I[i][j]+sign*I[S[i]][j],2))
        a=graph(dict(projector=g,weights=w))
        need(a['commutes'] and a['rank']==r and a['visible']==s,'exchange')
        need(not a['preserves_unnormalized_gram'],'Gram loss')
    need(graph(dict(projector=I,weights=w))['ER78_sufficient_sector_test'],'identity')
    need(not graph(dict(projector=scale(I,0),weights=w))['ER78_sufficient_sector_test'],'zero')
    need(records(dict(rows=[[1,0,1],[0,1,0]]))['rank']==2,'record rank')
    print('Exchange, projector and signed channel tests passed.')
    local_checks();fourth_check();angular_checks()
    print('PASS. Conditional graph and tensor results only. No native source or TT identification supplied.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    opt=parser.add_mutually_exclusive_group()
    for key in ('projector','records','case'):opt.add_argument('--'+key,type=Path)
    opt.add_argument('--example',choices=['quadratic','dipole','mixed'])
    q=parser.parse_args()
    if q.example:res=fixture(q.example)
    elif q.case:res=harmonic_case(json.loads(q.case.read_bytes()))
    elif q.projector:res=graph(json.loads(q.projector.read_bytes()))
    elif q.records:res=records(json.loads(q.records.read_bytes()))
    else:run();res=None
    if res is not None:print(json.dumps(res,indent=2,default=str))
