"""Independent offline checks. Standard library only. No runner is imported.

Discrete rotations and Boolean relations exercise algebraic claims, never infer
P1 physical directions, gates, coefficients or a choice of lift.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations, permutations, product
from functools import lru_cache
from math import comb
from decimal import Decimal
import csv,json

base=Path(__file__).resolve().parent
q=base/'qmo'
def records(f):
    with f.open(encoding='utf8',newline='') as stream:
        return list(csv.DictReader(stream))

def lineage():
    d=base/'lineage'
    r=json.loads((d/'receipt.json').read_text('utf8'))
    assert len(r['files'])==3
    for name,h in r['files'].items():
        assert sha256((d/Path(name).name).read_bytes()).hexdigest()==h
    matrix=records(d/'SOURCE_REGISTER_ROLE_MATRIX.csv')
    roles={r['domain']:r['adj_memory_role'] for r in matrix}
    assert {k for k,v in roles.items() if v=='DIRECT_WRITE'}=={'R2',*(f'T{i}' for i in range(1,7))}
    assert {k for k,v in roles.items() if v=='DECAY_WRITE'}=={'T7','R7'}
    assert roles['R4']=='READ_ONLY_CONTEXT' and all(roles[k]=='NO_DIRECT_WRITE' for k in ['R3','R5','R6'])
    src=records(d/'LATE_STAGE_REGISTER_LINEAGE.csv')
    assert len(src)==96
    found={}
    for r in src:
        k=(r['write'],r['stage'])
        assert k not in found
        v=tuple(Decimal(r[c+'_delta_from_prior_L2']) for c in ('adj','corridor','persistent'))
        assert all(w.is_finite() and w>=0 for w in v)
        found[k]=''.join(str(int(w>0)) for w in v)
    cells=['000','000','100','010','000','000','011','111']
    for h in range(13,16):
        key=f'E{h}->E{h+1}'
        assert all((key,f'T{i}') in found for i in range(8))
        for c in (1,2,3):
            assert [found[key,f'R{i}_c{c}'] for i in range(8)]==cells
    print('PASS E059. Three source members, 96 rows, 9 ecology cycles with the same register change pattern.')
    e43=(q/'RUN_T_WITH_INHERITED_ENV_EXTENSION.py').read_text('utf8')
    e50=(q/'RUN_R_WITH_LOCAL_CORRIDOR_STRESS.py').read_text('utf8')
    assert "env = new_env() if initial_env is None else" in e43
    assert "np.clip(CH['environment_admissibility'] * (1.0 + 0.10 * env['adj_memory']), 0.0, 1.1)" in e43
    assert e43.count("conductivity() * s['adj']")>=2
    for frag in ("candidate = pair_src * surface * env_context","normalize01(env['adj_memory']+env['corridor_memory'])","margin = recover - burden","'ancestry': True","F_AB = kx * surface * A['C']","F_BA = kx * surface * B['C']"):
        assert frag in e50
    assert 'nonzero pairwise' in (q/'MULTI_HISTORY_Q_FIBER_THEOREM.md').read_text('utf8')
    wl=json.loads(next(q.glob('*WL-001*.json')).read_text('utf8'))
    assert 'E_static' in wl['operative_edge_set'] and 'NOT_PARENT_PROMOTED' in wl['status']
    samples=[F(0),F(1,2),F(1)]
    for e,d,mem in product(samples,repeat=3):
        # The two numerical constants here transcribe the archived code exactly.
        val=d*min(F('1.1'),max(0,e*(1+F('0.10')*mem)))
        assert (val>0)==(d>0 and e>0)
    for a,b,k,s in product(samples,repeat=4):
        fa,fb=k*s*a,k*s*b
        assert (a-fa+fb)+(b-fb+fa)==a+b
        assert -fa+fb==k*s*(b-a)
        if a==b:assert fa==fb
    print('PASS E043 and E050 source checks, conductivity support and symmetric exchange controls. No field simulation rerun.')

def subsets(s):
    return [frozenset(x) for i in range(len(s)+1) for x in combinations(sorted(s),i)]
def support():
    audit=records(q/'TARGET_SUPPORT_AND_OPERATIVE_DIRECTION_AUDIT.csv')
    assert len(audit)==8
    gate='controlled_support_gate_operational'
    channels=('chi_history','adjacency_memory','corridor_memory','persistent_memory')
    m={(r['environment'],r['contextual_direction']):r for r in audit}
    assert all(r['gate_status']=='WORK_LAYER_DIAGNOSTIC_NOT_SOURCE_LAW' and int(r['patch_sites'])==8 for r in audit)
    sizes=[]
    for phase,counts in zip(('fresh','conditioned'),((32768,32768,0,32763),(32768,32768,32767,32764))):
        rows=[m[phase,k] for k in channels]
        assert tuple(int(r['global_nonzero_sites']) for r in rows)==counts
        lower=[max(0,8-(32**3-n)) for n in counts]
        for n,b,r in zip(counts,lower,rows):
            assert b<=int(r['patch_nonzero_sites'])<=min(n,8)
            assert (b>0)==(n>0)==(r[gate]=='True')
        sizes.append(tuple(int(b>0) for b in lower))
    assert sizes==[(1,1,0,1),(1,1,1,1)]
    assert '31^3 = 29,791' in (q/'FULL_ER_CONNECTION_SCAN_DERIVATION.md').read_text('utf8')
    # Enumerate patch geometry only. The support conclusion follows for every
    # eight-site set without recovering or assigning any missing site.
    count=0
    for i,j,k in product(range(31),repeat=3):
        patch={((i+a)*32+j+b)*32+k+c for a,b,c in product(range(2),repeat=3)}
        assert len(patch)==8 and min(patch)>=0 and max(patch)<32**3
        count+=1
    assert count==29791
    print('PASS E033 counts imply E035 binary signatures on all',count,'translated patches. Patch geometry checked separately.')
    c=channels[2]
    full=frozenset(channels)
    fresh=full-{c}
    for b,expected in ((fresh,(3,6)),(full,(6,24))):
        n=len(b)
        faces={(s,pair) for s in subsets(b) for pair in combinations(sorted(b-s),2)}
        assert (comb(n,2),len(faces))==expected
        assert len(faces)==comb(n,2)*2**(n-2)
    for D in subsets(full|{'unavailable'}):
        assert (not D<=fresh and D<=full)==(c in D and D-{c}<=fresh)
    n=0
    for s in subsets(fresh):
        old=fresh-s
        assert old<=full-s
        for a in old:
            new=full-(s|{a})
            assert new==(old-{a})|{c}
            change=len(old)==len(new)==1 and old!=new
            assert change==(len(s)==2)
            n+=int(change)
    assert n==3
    # All subsets of the four outcome types. Projection is not a joint path.
    same=[r for r in subsets(list(product((0,1),repeat=2))) if all({p[i] for p in r}=={0,1} for i in range(2))]
    assert len(same)==7 and any((1,1) in r for r in same) and any((1,1) not in r for r in same)
    print('PASS Access cubes 3/6 pair types, 6/24 faces, 32 prerequisite sets, 3 singleton turnovers and 7 full-projection relations.')


# Rotation code. An integer ±k denotes the signed unit coordinate vector.
# A rotation is the tuple of the three images of the positive basis vectors.
@lru_cache(None)
def rot(g,x):
    return g[x-1] if x>0 else -g[-x-1]
@lru_cache(None)
def mul(g,h):
    return tuple(rot(g,x) for x in h)
@lru_cache(None)
def dot(x,y):
    return int(x==y)-int(x==-y)
axes=(-3,-2,-1,1,2,3)
I=(1,2,3)
def proper():
    for p in permutations(I):
        parity=(-1)**sum(a>b for a,b in combinations(p,2))
        for s in product((-1,1),repeat=3):
            if parity*s[0]*s[1]*s[2]==1:yield tuple(a*b for a,b in zip(p,s))
R=tuple(proper())
inv={g:next(h for h in R if mul(g,h)==I) for g in R}
def relative(a,b,g):
    return mul(inv[b],mul(g,a))
def frames():
    assert len(set(R))==24 and all(mul(a,b) in R for a,b in product(R,repeat=2))
    # For each fixed M there are |R|² pairs of frames. Check the unique
    # reconstruction and re-expression from canonical to every such pair.
    cases=0
    for a,b,g in product(R,repeat=3):
        m=relative(a,b,g)
        assert mul(b,mul(m,inv[a]))==g
        assert len([z for z in R if relative(a,b,z)==m])==1
        cases+=1
    for g,h1,h2 in product(R,repeat=3):
        gp=mul(h2,mul(g,inv[h1]))
        for x,y in product(axes,repeat=2):
            assert dot(rot(gp,rot(h1,x)),rot(h2,y))==dot(rot(g,x),y)
    print('PASS',cases,'frame/link triples and',len(R)**3*36,'passive comparisons in the proper signed permutation group.')
    moved_hidden=moved_seen=0
    for k,d in product(R,axes):
        moved=rot(k,d)
        a4=2+2*dot(-moved,d)
        assert a4==2-2*dot(moved,d) and (a4>0)==(moved!=d)
        if k!=I:
            moved_hidden+=int(moved==d)
            moved_seen+=int(moved!=d)
    assert (moved_hidden,moved_seen)==(18,120)
    # Detailed decomposition in a single comparison frame, also for moving sites.
    examples=0
    for g,f,x,y,v,w in product(R,R,axes,axes,axes,axes):
        new=dot(rot(f,v),w)
        old=dot(rot(g,x),y)
        link=new-dot(rot(g,v),w)
        first=dot(rot(g,v),w)-dot(rot(g,x),w)
        second=dot(rot(g,x),w)-old
        assert new-old==link+first+second
        examples+=1
    print('PASS',examples,'projection differences. Of 138 nonidentity action/direction pairs, 18 fix the tested direction and 120 move it.')

def square():
    # Cases use x=e1 at b1 and y=e2 at s. No such axes are chosen at P1.
    x,y=1,2
    n=agree=one=both=neither=0
    for A,B,X,Y in product(R,repeat=4):
        ax,by=rot(A,rot(X,x)),rot(Y,rot(B,x))
        # a4,b4 are four times the affinities, d2 is the squared route gap.
        a4=2+2*dot(rot(X,x),y)
        b4=2+2*dot(by,rot(A,y))
        d2=2-2*dot(ax,by)
        lhs=a4+b4-d2
        assert lhs<=0 or lhs*lhs<=4*a4*b4   # exact radical comparison
        if d2==0:
            assert a4==b4
            agree+=1
        if a4==0 or b4==0:
            assert d2==a4+b4
        if a4>d2:assert b4>0
        if (a4==0)!=(b4==0):one+=1
        elif a4:both+=1
        else:neither+=1
        n+=1
    assert n==24**4 and agree==n//6 and min(one,both,neither)>0
    print('PASS',n,'ordered transport squares,',agree,'with agreement on x. Both positive / exactly one / neither:',both,one,neither)

def host_errors():
    # Compare sums of radicals with radicands 0,2,4 exactly as a+b*sqrt(2).
    def nonneg(plus,minus):
        a=2*(plus.count(4)-minus.count(4))
        b=plus.count(2)-minus.count(2)
        if a>=0:return b>=0 or a*a>=2*b*b
        return b>0 and 2*b*b>=a*a
    def distance2(i,j):return 2-2*dot(i,j)
    total=0
    # Express AXx, YBx, Yx', Ay, y' in the final comparison fiber.
    for u,v,w,p,t in product(axes,repeat=5):
        errors=[distance2(v,u),distance2(w,v),distance2(t,p)]
        x=distance2(u,-p)
        y=distance2(w,-t)
        assert nonneg(errors+[x],[y]) and nonneg(errors+[y],[x])
        total+=1
    print('PASS',total,'direction comparisons with host alignment errors, checked in the final fiber.')

def late_mark():
    # The later exchanged mark in r19 §31.125 is deliberately a negative control.
    # Two new features added in reverse orders traverse the same square.
    flip=(frozenset({1,2}),3)
    failures=[]
    full=frozenset(range(1,5))
    for ctx in subsets(full):
        for i,j in combinations(sorted(full-ctx),2):
            def walk(a,b):
                return ((ctx,a)==flip)^((ctx|{a},b)==flip)
            if walk(i,j)!=walk(j,i):failures.append((ctx,i,j))
    assert failures and all(ctx for ctx,i,j in failures)
    print('PASS Six empty-context squares agree on the mark while',len(failures),'later squares fail in the §31.125 control.')

def bridge():
    n=0
    for m,v,c,U in product(axes,axes,axes,R):
        if rot(U,c)!=c:continue
        t=rot(U,m)
        r0,r1=(F(1+dot(p,v),2) for p in (m,t))
        assert r1-r0==F(dot(t,v)-dot(m,v),2)
        assert F(1+dot(-t,v),2)==1-r1
        # Squared perpendicular Cauchy bound, using an exactly fixed axis.
        z=dot(t,v)-dot(m,c)*dot(v,c)
        assert z*z<=(1-dot(m,c)**2)*(1-dot(v,c)**2)
        n+=1
    count=0
    for l,r,r0,r1 in product(range(1,5),range(1,5),[F(i,4) for i in range(5)],[F(i,4) for i in range(5)]):
        D=l+r
        p=D+r0*max(l,r)
        q0=D+r1*min(l,r)
        for T in {p,q0,(p+q0)/2,D,D+min(l,r)}:
            tau=(T-D)/min(l,r)
            first=all(s<=T for s in (D+r0*l,D+r0*r,0,r0*D))
            second=r1*D<=T and 0<=T and min(D+r1*l,D+r1*r)>T
            assert (first and second)==(p<=T<q0)==(p<=T and r1>tau)
            if first and second:assert tau<1 and r1>r0 and tau>=r0
            count+=1
    print('PASS',n,'axis bounds and',count,'rational ER161 threshold cases, including endpoint equalities.')
if __name__=='__main__':
    lineage()
    support()
    frames()
    square()
    host_errors()
    late_mark()
    bridge()

