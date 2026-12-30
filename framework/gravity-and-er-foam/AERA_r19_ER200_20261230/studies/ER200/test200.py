"""ER200. Exact comparisons, independent of any P1 choice. All grid inputs use numerators."""
from itertools import combinations, permutations, product
from collections import Counter,defaultdict
from functools import lru_cache
from test199 import moves,states,view,table,fmt,N,P
import json

@lru_cache(None)
def outcomes(z):
    return frozenset(u[:2] for _,_,u in moves(z))
def mixed(A,O):
    s,t=A
    return frozenset([('X',s-a) for a,b in O if t==b and s!=a]+
                     [('Y',t-b) for a,b in O if s==a and t!=b])
@lru_cache(None)
def labels(s,t,h,j):
    z=s,t,h-j,j
    a=mixed((s,t),outcomes(z))
    assert a=={(e,q) for e,q,y in moves(z) if e in 'XY'}
    return a
def pool(write):
    counts=Counter()
    def clip(v):return max(lo,min(hi,v))
    for z in states:
        s,t,b,c=z
        H=b+c
        targets=[y for e,q,y in moves(z) if e=='B']
        assert {v[3] for v in targets}==set(J(H))-{c}
        for n in range(2,len(targets)+1):
            for T in combinations(targets,n):
                O=frozenset.union(*(outcomes(v) for v in T))
                js={v[3] for v in T}
                lo,hi=min(js),max(js)
                xs=[a-s for a,b in O if b==t]+[0]
                ys=[d-t for a,d in O if a==s]+[0]
                jx=s+max(xs)+min(xs)
                jy=H-(t+max(ys)+min(ys))
                assert jx==clip(N-s) and jy==clip(H-N+t)
                counts[n,'sets']+=1
                if jx==jy:
                    assert outcomes((s,t,H-jx,jx))==O
                    counts[n,'agree']+=1
                    if jx not in js:
                        assert s+t+H==2*N
                        counts[n,'absent']+=1
                        if jx==c:counts[n,'idle']+=1
    for c in (2,4):
        z=5,5,4-c,c
        T={y for e,q,y in moves(z) if e=='B' and y[-1] in (1,3)}
        assert len(T)==2 and frozenset.union(*(outcomes(y) for y in T))==outcomes((5,5,2,2))
    rows=[(i,*(counts[i,k] for k in ('sets','agree','absent','idle'))) for i in range(2,8)]
    totals=tuple(map(sum,zip(*(r[1:] for r in rows))))
    assert totals==(141952,38086,4088,1128) and rows[0][1:]==(37632,14700,924,196)
    table('pooling.tsv','B_subset_size groups consistent absent_from_subset false_idle',rows+[('all',*totals)],write)
    print('PASS Source-indexed B pools, consistent, absent, false zero',totals)

def J(h):return range(max(0,h-N),min(N,h)+1)
def sep(s,t,h,k):
    return {('X',-k if k<=N-s else N+1-k),('Y',N-h+k if N-h+k<=t else -(h-k+1))}
def score(a):
    return sum(1 if (e=='X' and q<0) or (e=='Y' and q>0) else -1 for e,q in a)
def rank(write):
    stats=Counter()
    ex=[]
    for s,t,h in product(range(8),range(8),range(15)):
        js=list(J(h))
        rows=[labels(s,t,h,j) for j in js]
        cuts=[a^b for a,b in zip(rows,rows[1:])]
        assert cuts==[sep(s,t,h,k) for k in js[1:]]
        assert len(set().union(*cuts))==2*len(cuts)
        assert all(score(y)-score(x)==2 for x,y in zip(rows,rows[1:]))
        for j,r in zip(js,rows):
            assert score(r)==2*j-h-s+t
        stats[h,'charts']+=1
        stats[h,'states']+=len(js)
        stats[h,'moves']+=len(js)*(len(js)-1)
        stats[h,'cuts']+=len(cuts)
        for bits in product((0,1),repeat=len(cuts)):
            # One representative per pattern of visible vs invisible cuts.
            # Each cut has disjoint X and Y labels. Keeping either or both makes it visible.
            mask=set().union(*(c for c,b in zip(cuts,bits) if b))
            mask={u for u in mask if u[0]=='X'}
            kept=[r&mask for r in rows]
            seq=list(map(score,kept))
            assert [b-a for a,b in zip(seq,seq[1:])]==list(bits)
            stats[h,'patterns']+=1
            for i,j in combinations(range(len(rows)),2):
                assert (kept[i]==kept[j])==(not any(bits[i:j]))==(seq[i]==seq[j])
            if all(bits):
                assert all(sum(x<y for x in seq)==i for i,y in enumerate(seq))
            else:assert len(set(seq))<len(js)
        if (s,t,h)==(6,2,4):
            assert cuts[1]=={('X',6),('Y',-3)}
            for k,c in zip(js[1:],cuts):ex.append((k-1,k,*[str(q) for e,q in sorted(c)]))
    rows=[(h,*(stats[h,k] for k in ('charts','states','moves','cuts','patterns'))) for h in range(15)]
    totals=tuple(map(sum,zip(*(r[1:] for r in rows))))
    assert totals==(960,4096,17920,3136,24448)
    table('cuts.tsv','H charts sources B_candidates adjacent_cuts binary_patterns',rows+[('all',*totals)],write)
    table('cut_example.tsv','lower_j upper_j signed_X signed_Y',ex,write)
    print('PASS Chart, source, B candidate, adjacent cut and visible-pattern counts',totals)

def matching(write):
    # O uses signed donor amounts, equivalently observed coordinate changes with sign reversed.
    r=('X',-1);a=('Y',-1);f=('X',5);y=('Y',-3)
    O=[{r,a},{y,f},{r,y},{r,f},{r}]
    cases=[];table_rows=[]
    for kind,obs,complete in [('covered',O,True),('one_loss',O[:3]+[{r},{r}],True),('incomplete',O,False)]:
        sols=[]
        for h in range(15):
            candidates=J(h)
            if (complete and len(candidates)!=len(obs)) or len(candidates)<len(obs):continue
            D=[{j for j in candidates if v<=labels(6,2,h,j)} for v in obs]
            for x in D:assert not x or set(range(min(x),max(x)+1))==x
            found=[p for p in permutations(candidates,len(obs)) if all(j in row for j,row in zip(p,D))]
            sols+=found
            cases.append((kind,h,*[fmt(sorted(v)) or '-' for v in D],len(found)))
            for p in found:table_rows.append((kind,h,fmt(p),fmt([p[0]-j for j in p[1:]])))
        if kind=='covered':assert sols==[(3,0,1,2,4)]
        if kind=='one_loss':assert len(sols)==4 and sum(p[0]==3 for p in sols)==2
        if kind=='incomplete':assert len(sols)==257
    table('matching.tsv','case H source alpha beta gamma delta assignments',cases,write)
    table('assignments.tsv','case H j_in_row_order W_numerators',table_rows,write)
    print('PASS Conditional B assignments. Full 1, one observation lost 4, coverage relaxed 257.')
    # All interval families containing a distinguished perfect matching. Compare swaps to directed cycles.
    audit=[]
    for n in range(1,7):
        anyswap=0;total=0
        choices=[[sum(1<<i for i in range(l,r+1)) for l in range(j+1) for r in range(j,n)] for j in range(n)]
        pairs=list(combinations(range(n),2))
        for M in product(*choices):
            swap=any((M[i]>>j)&(M[j]>>i)&1 for i,j in pairs)
            reach=[row^(1<<i) for i,row in enumerate(M)]
            for j in range(n):
                for i in range(n):
                    if (reach[i]>>j)&1:reach[i]|=reach[j]
            cyclic=any(row&(1<<i) for i,row in enumerate(reach))
            assert swap==cyclic
            total+=1;anyswap+=swap
        audit.append((n,total,anyswap,total-anyswap))
    assert sum(r[1] for r in audit)==533417
    table('interval_swaps.tsv','rows systems alternative unique',audit,write)
    print('PASS Interval swap criterion vs directed cycles on 533417 marked systems.')

def midpoint(write):
    def idx(d):
        ids={}
        return {z:ids.setdefault(k,len(ids)) for z,k in d.items()}
    def tau(z):return (z[1],z[0],z[3],z[2])
    for z in states:assert sorted(tau(y) for e,n,y in moves(z))==sorted(y for e,n,y in moves(tau(z)))
    p=idx({z:sum(z[:2]) for z in states})
    rows=[]
    for it in range(4):
        v=defaultdict(set);amb=defaultdict(set)
        for z in states:
            assert p[z]==p[tau(z)]
            for e,n,y in moves(z):
                v[z,y[:2],p[y]].add(n)
                amb[z,e,n>0,y[:2],p[y]].add(n)
        def info(d):return len(d),sum(len(x)>1 for x in d.values()),sum(len(x) for x in d.values() if len(x)>1)
        rows.append([it,len(set(p.values())),*info(v),*info(amb)])
        nxt=idx({z:(p[z],tuple(sorted(set(p[y] for e,n,y in moves(z))))) for z in states})
        if p==nxt:break
        p=nxt
    assert it==2 and len(set(p.values()))==2024 and rows[-1][3:5]==[800,1600] and rows[-1][-2:]==[352,704]
    for (z,_,_),ex in v.items():
        if len(ex)>1:
            assert len(ex)==2 and z[0]==z[1]
            n,m=ex
            assert n+m==z[3]-z[2]
            T=[y for e,q,y in moves(z) if e=='B' and q in ex]
            assert len(T)==2 and tau(T[0])==T[1]
            assert any(e=='X' for e,q in labels(*z[:2],sum(z[2:]),T[0][-1])^labels(*z[:2],sum(z[2:]),T[1][-1]))
    table('midpoint.tsv','depth state_classes groups ambiguous affected with_sign_groups with_sign_ambiguous with_sign_affected',rows,write)
    print('PASS Unlabelled midpoint branching stabilizes. 800 ambiguous pairs, 352 even with edge and sign.')

def witness(write):
    c=json.loads((P/'records/contact.json').read_text())
    assert c['input_B']['matrix']==[['N','E'],['E','N']]
    assert c['interface']['map_B']=='j -> r_11' and c['interface']['label_compatible']
    assert 'l_12' in c['construction']['shared_class'] and 'r_11' in c['construction']['shared_class']
    assert c['construction']['quotient_vertex_count']==7
    # Independent projection of each occupant can obscure the absence of a common execution.
    rows=[]
    for m in range(4):
        for n in range(4):
            for k in range(4):
                any_support=bool(m) and bool(n) and bool(k)
                joint=bool(m&n&k)
                via_path=any((m>>i)&(n>>i)&(k>>i)&1 for i in range(2))
                assert joint==via_path
                rows.append((m,n,k,int(any_support),int(joint)))
    assert sum(v-w for *r,v,w in rows)==12
    table('joint.tsv','B0_realizations B1_realizations next_A_realizations all_separate common_realization',rows,write)
    print('PASS R01 source references and 64 abstract two-realization tests. 12 false positives under separate checks.')

def check(write=False):
    for f in (pool,rank,matching,midpoint,witness):f(write)
if __name__=='__main__':check()
