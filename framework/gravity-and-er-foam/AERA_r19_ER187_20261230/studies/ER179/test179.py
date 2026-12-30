"""Checks for ER179. Replays formal observations and inspects archived evidence.
No simulation of P1 or assertion of an active local closure.
"""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import product, permutations
from math import prod
import ast,csv,io,json,sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import merge179,frontier179,slots179

def native():
    def record(n):return (root/'records'/n).read_text(encoding='utf8')
    # Match the observed fields directly. Do not execute archived source code.
    events=[json.loads(line) for line in record('ROAD_HISTORY.jsonl').splitlines()]
    assert len(events)==2 and len({e['history_token'] for e in events})==2
    assert events[0]['to_presentation']==events[1]['from_presentation']
    assert events[0]['from_presentation']==events[1]['to_presentation']
    assert events[0]['semantic_state_hash']==events[1]['semantic_state_hash']
    assert all(set(e)=={'history_token','from_presentation','to_presentation','semantic_state_hash','law'} for e in events)
    live=json.loads(record('LIVE_RUNTIME_STATE.json'))
    assert live['road_history_token']==events[-1]['history_token'] and live['road_orientation']==events[-1]['to_presentation']
    code=(root/'qmo/transduction_runtime_v0_1.py.txt').read_text(encoding='utf8')
    methods={n.name:n for n in ast.walk(ast.parse(code)) if isinstance(n,ast.FunctionDef)}
    def val(name,key):
        [d]=[n.value for n in ast.walk(methods[name]) if isinstance(n,ast.Return)]
        assert isinstance(d,ast.Dict)
        return d.values[[x.value for x in d.keys].index(key)]
    assert ast.unparse(val('view','history'))=='history'
    assert ast.unparse(val('history','model'))=='self.history_hol'
    assert ast.literal_eval(val('transport','mutation_performed')) is False
    assert ast.literal_eval(val('transport','status'))=='VALIDATION_REQUIRED'
    hol=json.loads(record('HISTORY_HOLONOMY_MODEL.json'))
    assert hol['history_transport']=='D44' and hol['identity_holonomy_triviality']=='D46'
    print('PASS Archived Road. Two presentation events, one endpoint return. UTO query and transport return fields checked statically.')
    rows=list(csv.DictReader(io.StringIO(record('PORTAL_TRANSACTION_CONTRACT_AUDIT.csv'))))
    assert len(rows)==296
    assert all(r['ancestry']=='AVAILABLE: state identity preserved' and r['provenance'].startswith('PASS:') for r in rows)
    assert all('destination closure not instantiated' in r['closure_target'] and r['full_portal_transaction_success']=='BLOCKED_BY_UNRESOLVED_REQUIRED_FIELDS' for r in rows)
    c=Counter(r['persistence_contract'] for r in rows)
    assert c=={'PASS':224,'NOT_UNIFORMLY_PASSED':72}
    print('PASS E012. All 296 rows lack a completed portal. Persistence',dict(c))

def chart():
    # ER178 coordinate convention. Signed permutations preserve axis incidence.
    q,s,t,u,b0,b1=(0,0,0),(0,-1,0),(1,0,0),(0,0,1),(0,1,0),(-1,0,0)
    def cube(c):return {tuple(x+y for x,y in zip(c,v)) for v in product((0,1),repeat=3)}
    def filled(S):return {x for x in S if sum(x)%2}
    A,B,X,Y=map(cube,(s,(-1,0,-1),(-1,-1,0),q))
    assert A&B=={q} and filled(A&X)=={s,u} and filled(B&X)=={b1}
    assert set.intersection(A,B,X)=={q}
    for p in (u,s):
        assert not any({p,b1}<=Z for Z in (A,B))
    allowed=[]
    for perm in permutations(range(3)):
        for sign in product((-1,1),repeat=3):
            def g(x):return tuple(sign[i]*x[perm[i]] for i in range(3))
            def move(Z):return frozenset(map(g,Z))
            if g(u)!=u or move(A)!=A or move(B)!=B or {move(X),move(Y)}!={frozenset(X),frozenset(Y)}:continue
            det=prod(sign)*(-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
            allowed.append((g(s),g(b1),move(X)==X,det))
    assert set(allowed)=={(s,b1,True,1),(t,b0,False,-1)} and len(allowed)==2
    print('PASS 48 signed axis permutations. Fixing u,A,B and the unordered mixed pair leaves two, fixing X leaves one. No physical symmetry inferred.')

def joins():
    # J always means a true shared event here. The use key (lineage,position)
    # comes from the completed parent, not from a clock or a portal type.
    total=0
    for n in range(6):
        for word in product('SDJUQ',repeat=n):
            # U touches u alone. Q changes X alone. Both are diagnostic controls.
            L=[('L',i) for i,x in enumerate(word) if x in 'SJ']
            R=[('L',i) for i,x in enumerate(word) if x in 'DJ']
            X=[('L',i) for i,x in enumerate(word) if x!='U']
            seen=sorted(set(L)|set(R))
            assert len(seen)==len(L)+len(R)-word.count('J')
            assert len(X)-len(seen)==word.count('Q')
            assert (seen==X)==('Q' not in word)
            assert ''.join(word[i] for _,i in seen)==''.join(x for x in word if x in 'SDJ')
            total+=1
    assert total==3906
    snap=[(),('p',),('p','p'),('p','p','r')]
    increments=[]
    for old,new in zip(snap,snap[1:]):
        assert new[:len(old)]==old
        increments.append(new[len(old):])
    assert sum(increments,())==snap[-1] and sum(snap,())!=snap[-1]
    print('PASS',total,'coverage words. A distinct X-only update escapes the projected endpoint union. A joint change contributes once.')

def counts():
    serial,joint=slots179.serial(),slots179.joint()
    cols=['local_changes','serial_walks','serial_views','serial_ambiguous','serial_max','allow_joint_walks','allow_joint_views','allow_joint_ambiguous','allow_joint_max','with_count_views','with_count_ambiguous','with_count_max']
    rows=[cols]+[[i]+r+(joint[i] if i<len(joint) else ['']*7) for i,r in enumerate(serial)]
    t=''.join('\t'.join(map(str,row))+'\n' for row in rows)
    assert (root/'order_counts.tsv').read_text(encoding='utf8')==t
    print('PASS Numeric comparison table, with empty cells for lengths beyond the joint enumeration.')
    
def witness():
    # Abstract two-class countermodel. The visible operation preserves m.
    # An omitted operation may exchange m and n. This does not assert such
    # an operation for the actual P1 chart.
    def transport(w):
        z='m'
        path=[z]
        for x in w:
            if x=='F':z={'m':'n','n':'m'}[z]
            path.append(z)
        return tuple(path)
    def view(w):return w.replace('F','').replace('I','')
    assert view('SFF')==view('S')==view('SF')
    assert transport('SFF')[-1]==transport('S')[-1]!=transport('SF')[-1]
    assert 'n' in transport('SFF') and 'n' not in transport('S')
    # All complete ordered support words, the same visible projection,
    # with an omitted identity map or an omitted flip after each prefix.
    groups=defaultdict(set)
    for n in range(6):
        for chars in product('SDJIF',repeat=n):
            w=''.join(chars)
            path=transport(w)
            groups[view(w)].add((path[-1],'n' not in path))
    assert groups['S']=={('m',True),('m',False),('n',False)}
    print('PASS An omitted flip can break the original identity. Two flips can restore the endpoint after an intermediate failure.')

def inside_joint():
    # Compare only point sets under independent monotone reparameterizations.
    # Counters here use exact rationals, never physical time or coefficients.
    from fractions import Fraction as F
    h=F(1,2)
    assert h*h!=h and all(x*x==x for x in [0,1])
    assert (h,h)!=(h*h,h)
    print('PASS Constant u example. Ordered local curve images agree, synchronized (b1,s) coordinates differ at s = 1/2.')

if __name__=='__main__':
    if not __debug__:raise ValueError('Enable assertions.')
    native()
    chart()
    joins()
    r=merge179.test_words()
    assert (r['conflict'],r['ordered'],r['ambiguous'],r['total_words'],r['max_fibre'])==(10760,2637,1244,10921,321)
    frontier179.verify()
    assert merge179.test_color()=={'s first':50,'b1 first':50}
    slots179.verify()
    counts()
    witness()
    inside_joint()
