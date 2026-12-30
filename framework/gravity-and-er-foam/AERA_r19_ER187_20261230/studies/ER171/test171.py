"""ER171 controls. These are finite logic checks and exact source-algebra tests.
No choice of a physical coefficient, transaction or state is made here."""
import ast
import contextlib
import io
import json
import runpy
from collections import Counter
from itertools import product, permutations
from pathlib import Path

root=Path(__file__).resolve().parent
q=root/'qmo'
rec=root/'records'
def read(f):return f.read_text(encoding='utf-8')
def load(f):return json.loads(read(f))

def seam():
    d=load(rec/'contact.json')
    assert d['construction']['identifications']==['l_12 ~ r_11']
    assert d['input_A']['matrix']==[['E','N'],['N','E']]
    assert d['input_B']['matrix']==[['N','E'],['E','N']]
    X={}
    for h,i,j,z in product('AB',range(2),range(2),range(2)):
        x=(h,i,j,z)
        uid='q' if x in (('A',0,1,0),('B',0,0,0)) else x
        value=(d['input_'+h]['matrix'][i][j]=='E')^bool(z)
        assert X.setdefault(uid,value)==value
    b0,b1,u=('B',0,1,0),('B',1,0,0),('A',0,1,1)
    assert len(X)==15 and not X['q'] and all(X[v] for v in (b0,b1,u))
    A,B=({k for k in X if k=='q' or k[0]==h} for h in 'AB')
    E=set(product(A,A))|set(product(B,B))
    assert len(E)==127 and (b0,u) not in E and (b1,u) not in E
    assert {v for v in X if (b0,v) in E and (v,u) in E}=={'q'}
    # The image is the same host pair with either arm.
    assert (b0[0],u[0])==(b1[0],u[0])
    # Removal-only filters preserve absence, even for complete internal relations.
    print('PASS 15 joined byte addresses. Neither mixed edge is in the maximal internal image. The host-pair projection merges both arms.')

def contracts():
    u=read(q/'UCM_RECOVERY_CANON_20260818.md')
    assert 'H = ancestry history' in ' '.join(u.split())
    assert 'PossibilitySet=R4(M,ER,Chi,A,W,H)' in ''.join(u.split())
    assert 'candidate coupling paths' in u
    d=load(q/'pipeline2_v0_4_phase4_completion.json')
    by={x['region']:x for x in d['pipeline_regions']}
    assert list(by)==['R'+str(i) for i in range(8)]
    assert 'pre_r4_ecology_state' in by['R3']['outputs']
    assert len(by['R4']['domain_inputs'])==5
    assert 'corridor candidate map' in read(q/'R4_DOMAIN_SPEC.md')
    assert 'corridor candidate map' not in by['R4']['domain_inputs']
    assert 'ancestry register' in by['R4']['domain_inputs']
    assert len(by['R4']['domain_outputs'])==6
    assert {'ancestry_map','corridor_candidates'}<=set(by['R4']['domain_outputs'])
    assert 'ordered_transformation_trace' in by['R5']['domain_outputs']
    assert 'chirality_write' in by['R4']['phase4_forbidden_operations']
    assert d['r4_r5_r6_operator_contract']['forward_sequence']==['R3','R4','R5','R6','R7']
    tree=ast.parse(read(q/'r4_r5_r6_reference_pseudocode.py.txt'))
    assert all(getattr(n,'name',None)!='build_corridor_candidates' for n in ast.walk(tree))
    call,=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func)=='build_corridor_candidates']
    assert [ast.unparse(a) for a in call.args]==['state.manifolds','chi','adjacency','strain','state.ancestry']
    print('PASS UCM ancestry H, five Phase 4 inputs, six R4 outputs, the domain-sheet candidate map and the unimplemented builder call.')

def archives():
    stages=['T'+str(i) for i in range(8)]
    inventory=None
    for tag in ['T7']+['R'+str(i) for i in range(8)]:
        if tag!='T7':stages.append(tag)
        d=load(rec/(tag+'_history_manifold.json'))
        e=d['environment_manifold']
        assert tag==d['stage']==e['occupied_domain']
        assert e['history_layers']==e['er_foam_record']==d['ancestry_topology']['lineage_layers']==stages
        assert e['environmental_memory_density']==len(stages)
        current=d['manifold_ecology']['inventory']
        if inventory is None:inventory=current
        assert current==inventory and sum(current.values())==113
        assert d['retention_topology']['inventory_retention']=='113/113'
    print('PASS 9 archived T7 to R7 states, 27 stage lists, 8 to 16 layers. The separate 113-item example retains the same inventory.')

class Poly:
    """Sparse integral polynomials with sorted monomials, for exact formula comparison."""
    def __init__(self,v):
        self.terms={(v,):1} if isinstance(v,str) else {k:a for k,a in v.items() if a}
    def __add__(self,b):
        d=Counter(self.terms)
        d.update(b.terms)
        return Poly(d)
    def __sub__(self,b):return self+Poly({k:-a for k,a in b.terms.items()})
    def __mul__(self,b):
        d=Counter()
        for i,a in self.terms.items():
            for j,c in b.terms.items():d[tuple(sorted(i+j))]+=a*c
        return Poly(d)
    def __eq__(self,b):return self.terms==b.terms

def source_algebra():
    # Interpret only the exact +,-,* AST of the four source assignments.
    tree=ast.parse(read(q/'RUN_R_WITH_LOCAL_CORRIDOR_STRESS.py.txt'))
    byline={s.lineno:s for s in ast.walk(tree) if isinstance(s,ast.Assign)}
    assert [ast.unparse(byline[i].targets[0]) for i in range(36,40)]==['F_AB','F_BA',"A['C']","B['C']"]
    for i,exp in [(50,'normalize01(F_AB + F_BA)'),(64,'pair_src * surface * env_context')]:
        assert ast.dump(byline[i].value)==ast.dump(ast.parse(exp,mode='eval').body)
    assert 'exchange_map' in ast.unparse(byline[52].value)
    assert 'surface' in ast.unparse(byline[56].value)
    assert all(k in ast.unparse(byline[62].value) for k in ('adj_memory','corridor_memory'))
    def evaluate(node,env):
        if isinstance(node,ast.BinOp):
            a,b=evaluate(node.left,env),evaluate(node.right,env)
            return {ast.Mult:Poly.__mul__,ast.Add:Poly.__add__,ast.Sub:Poly.__sub__}[type(node.op)](a,b)
        return env[ast.unparse(node)]
    c,d,delta,k,S=map(Poly,('c','d','delta','k','S'))
    def step(c,d):
        env={"A['C']":c,"B['C']":d,'kx':k,'surface':S}
        for i in range(36,40):
            s=byline[i]
            env[ast.unparse(s.targets[0])]=evaluate(s.value,env)
        return tuple(env[key] for key in ("A['C']","B['C']","F_AB","F_BA"))
    a,b=c+delta,d-delta
    for i in range(5):
        k,S=Poly('k'+str(i)),Poly('S'+str(i))
        shift=a-c
        assert shift==d-b and shift.terms
        x,y,f,g=step(c,d)
        u,v,r,s=step(a,b)
        assert x+y==c+d==a+b==u+v
        assert f+g==r+s==k*S*(c+d)
        assert r-f==g-s==k*S*shift and (r-f).terms
        assert (r-s)-(f-g)==(r-f)+(r-f)
        c,d,a,b=x,y,u,v
    print('PASS Exact E050 source expressions. Five symbolic iterations preserve the continuity sum and gross exchange map while signed exchanges can differ.')

def positions():
    with contextlib.redirect_stdout(io.StringIO()):
        d=runpy.run_path(str(q/'R09_ROUTE_HOLONOMY_VERIFIER.py.txt'))
    act=d['transport_prov']
    z=d['Augmented'](d['F_AB'],('initial',))
    assert d['read_R3'](act(z,('p','r')))==d['read_R3'](act(z,('r','p')))
    assert d['read_RH'](act(z,('p','r')))!=d['read_RH'](act(z,('r','p')))
    count=0
    for n in range(1,6):
        for w in product(('p','q','o','s'),repeat=n):
            # p,q within orbit, o orbit move, s orbit move plus stratum crossing.
            lists=[[],[],[]]
            for j,event in enumerate(w):
                lists[0 if event in 'pq' else 1].append((j,event))
                if event=='s':lists[2].append((j,event))
            restored={}
            for layer in lists:
                for j,event in layer:assert restored.setdefault(j,event)==event
            assert tuple(restored[j] for j in range(n))==w
            assert act(z,w+('next',)).history[1:n+1]==w
            count+=1
    def unpositioned(w):return tuple(tuple(x for x in w if x in t) for t in ['pq','os','s'])
    assert unpositioned('pos')==unpositioned('ops')
    assert unpositioned('pop')[1:]==unpositioned('qoq')[1:]
    print('PASS Original R09 verifier and',count,'positioned layered words. Dropping positions can erase order. A move-only list can hide the within-orbit event.')

def components(edges):
    remain=set(edges)
    while remain:
        part={remain.pop()}
        while True:
            add={e for e in remain if any(e[0]==f[0] or e[1]==f[1] for f in part)}
            if not add:break
            part|=add
            remain-=add
        yield part

def witness_views():
    all_edges=list(product(range(2),repeat=3))
    terms=list(product(range(2),repeat=2))
    counts=Counter()
    for bits in range(1,1<<8):
        edges=[e for j,e in enumerate(all_edges) if bits&(1<<j)]
        # Independent exhaustive search over pairs of local functions.
        both=any(all(B[i]==U[j]==e for i,j,e in edges) for B,U in product(terms,repeat=2))
        monochrome=all(len({e[2] for e in p})==1 for p in components(edges))
        local=any(all(U[j]==e for _,j,e in edges) for U in terms)
        joint=any(all(W[2*i+j]==e for i,j,e in edges) for W in product(range(2),repeat=4))
        assert both==monochrome
        assert local==all(len({e for i,j,e in edges if j==v})<=1 for v in range(2))
        assert joint==(len({e[:2] for e in edges})==len(edges))
        assert not both or local
        assert not local or joint
        if len({e[:2] for e in edges})==4 and both:assert len({e[-1] for e in edges})==1
        counts.update(both=both,local=local,joint=joint)
    assert counts['both']<counts['local']<counts['joint']
    print('PASS All 255 nonempty binary labeled view graphs. Both local decoders:',counts['both'],'u alone:',counts['local'],'joint pair:',counts['joint'])

def protected():
    P=('m@b1','n@b0','W1','W0','chi','u','prior-u','q=N','tagA','tagB','residue')
    initial=('earlier',)
    for event in ('alpha','beta'):
        # Logical certificate fixture only. No operative P1 token is asserted.
        token=(event,'successful','B-role','actual-target')
        parent=initial+(token,)
        j=len(initial)
        k=('lineage',j,token,'B-role')
        def accept(x):
            p,h,key=x
            return p==P and h[:j]==initial and len(h)==j+1 and h[j]==token and key==k
        x=(P,parent,k)
        assert accept(x)
        for i in range(len(P)):
            changed=P[:i]+('lost',)+P[i+1:]
            assert not accept((changed,parent,k))
        assert not accept((('n@b1','m@b0')+P[2:],parent,k))
        assert not accept((P,parent+(token,),k))
        assert not accept((P,initial+((event,'failed','B-role','actual-target'),),k))
        assert not accept((P,parent,None))
        assert not accept((P,parent,('lineage',j+1,token,'B-role')))
        def close_forget(y):return (y[0],y[1],None)
        assert close_forget(close_forget(x))==close_forget(x) and not accept(close_forget(x))
    print('PASS Conditional receipt checks. Slot loss, swap, duplicate, wrong position, failed attempt and idempotent forgetting all rejected.')

if __name__=='__main__':
    seam()
    contracts()
    archives()
    source_algebra()
    positions()
    witness_views()
    protected()

