"""aera | Independent reverse-audit controls through ER200, 31 Dec 2026.

Run with Python 3.11+ and SymPy 1.14.0, without -O. Supply no arguments for
the mathematical tests. Optional argument is a directory containing local
audit materials. Only reads data and never imports or executes archived code.
Use --ledger DIRECTORY for the six numbered ZIPs and SHA256SUMS text file.
This optional check reproduces aggregate recovery counts at the dated baseline.
Synthetic comparisons test implications. No fitted physical values are used.
"""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
from io import BytesIO
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb, prod, factorial
import sys, json
import sympy as sp

if not __debug__:
    raise SystemExit("Run without -O to enable the assertions.")

def verify_sources(folder):
    def find(name):
        for p in folder.rglob(name):
            if p.is_file(): return p
        return None
    def seal(b): return sha256(b).hexdigest()
    checklist="86f731b58606abead8456d744ffe73092bf5f4f7e4bcd401da703e5a123ec44f"
    for name,h in [('Graviton Audit(2).md',checklist),('Graviton Audit(1).md',checklist),
                   ('aera r19.pdf','2cb4a6d4c407b452f095d5625b49c360b214df82837ccfa12e09bc07b3669c34'),
                   ('aera_r19_Private_Review.pdf','2cb4a6d4c407b452f095d5625b49c360b214df82837ccfa12e09bc07b3669c34'),
                   ('ROADMAP.pdf','0c456c6f6234069feeb1e93209c38779d3d4bb5fd9e9d3d3320c8c97e3e53d82')]:
        p=find(name)
        if p:
            assert seal(p.read_bytes())==h,name
            print("Matched",name)
        else: print("Not supplied",name)
    p=find('aera_Graviton_Audit_Evidence.zip')
    if p:
        with ZipFile(p) as z:
            assert seal(z.read('sources/Gravity_Audit_v2.md'))==checklist
            old=z.read('sources/GR_QMO_API_CURRENT_CANONICAL.md').replace(b'\r\n',b'\n')
            assert len(old.splitlines())==66280
            assert seal(old)=='9b0b5cd14d1f27336c34fa1b563126b13cae05b27d6fdb64033500ebbf3f93da'
            archive=z.read('sources/MK43_FINAL_GRAVITY_AUDIT_35_OF_35_v2.zip')
        with ZipFile(BytesIO(archive)) as z:
            def data(name,h):
                names=[k for k in z.namelist() if k.endswith('/'+name)]
                assert len(names)==1
                b=z.read(names[0])
                assert seal(b)==h
                return json.loads(b)
            a=data('AUDIT_RESULTS.json','361db095a6515ff93cad16ae402309a473094dcac9347d4765346746e4a270d1')
            b=data('FINAL_STATUS.json','7615b1f5d16ab4863c9c0968aaa284ef712c50089964ce4aadd726d606c5cde4')
            data('AUDIT_UPDATE.json','e19a8db87835cf892d448961e44da090c38fd0c092c65ce291b6bf8aa8517eab')
            assert {r['id'] for r in a['items'] if r['status'].startswith('PARTIAL')}=={30,32,33,35}
            assert sum(r['status'].startswith('PASS') for r in a['items'])==31
            assert {r['item'] for r in b['items'] if r['status'].startswith('PASS')}==set(range(1,36))
            print('Original score files and promotion record matched. First 31, amended 35.')
        active=folder/'api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md'
        if active.is_file():
            new=active.read_bytes().replace(b'\r\n',b'\n')
            assert new.startswith(old) and len(new.splitlines())==66664
            assert seal(new)=='68e10212b03d08b69e981092f48ba02a3e6029f0a8362fbde5d868103694ed8c'
            print('Maintained QMO retained the 66,280 normalized lines and appended 384.')
        else: print('Pinned checkout absent. QMO prefix comparison skipped.')
    else: print('Private evidence archive absent. Historical score checks skipped.')
    rp=find('MK43_Ultra_API_FULL_CURRENT_RP43_GR.zip')
    if rp:
        with ZipFile(rp) as z:b=z.read('MK43_Ultra_API_FULL_CURRENT/MK43_Ultra_API_CURRENT_CANONICAL.md')
        assert seal(b)=='62123cba4b1bcf064d4bb62c08e2f3f99ff1b27375e2080715373a9d6df8c76b'
        assert b'explicit native-to-soft derivation: open proof obligation' in b and b'pole/residue calculation: open proof obligation' in b
        print('RP43 soft and residue reservations confirmed.')
    else: print('RP43 archive absent. Historical API check skipped.')

if len(sys.argv)>1 and sys.argv[1]!='--ledger': verify_sources(Path(sys.argv[1]))
# Compare the ordered Cradle projections on the registered lower face.
cross=(('s','r'),('s','t'),('p','r'),('p','t'))
subsets=[set(z) for n in range(1,5) for z in combinations(cross,n)]
assert len(subsets)==15 and sum(('s','t') in z for z in subsets)==8
# On two vertices include loops. Each one of the three idempotent functions
# is tested for pointwise compatibility with each of the 16 relations.
def idempotent_test():
    good=bad=0
    for bits in product((0,1),repeat=4):
        for a,b in product((0,1),repeat=2):
            f=(a,b)
            if any(f[f[x]]!=f[x] for x in (0,1)): continue
            if all(x==f[x] or bits[2*x+f[x]] for x in (0,1)):good+=1
            else:bad+=1
    assert (good,bad)==(32,16)
idempotent_test()
# The specific weight-four ordering is immaterial to this control.
word='00001111'
assert sum(all(word[i]==word[j] for i,j in enumerate(order))
           for order in permutations(range(8)))==576
print("Address projection, closure compatibility and serialization controls passed.")


# A mirror acts on each symbol of an address. Parent labels are retained.
def rho(w):return w.translate(str.maketrans('LR','RL'))
for n in range(8):
    for a in product('LR',repeat=n):
        w=''.join(a)
        assert {rho(w+'L'),rho(w+'R')}=={rho(w)+'L',rho(w)+'R'}
        assert all(v[:-1]==w for v in (w+'L',w+'R'))
print('Mirrored parent-prefix test passed for 255 addresses.')

# All loopless directed graphs with nontrivial involutions, up to four labels.
def test_mirror(n):
    v=range(n)
    reflections=[r for r in permutations(v) if all(r[r[i]]==i for i in v) and any(r[i]!=i for i in v)]
    arrows=[(i,j) for i in v for j in v if i!=j]
    maps=list(product(v,repeat=n))
    c=Counter()
    for bits in range(1<<len(arrows)):
        edge={e for j,e in enumerate(arrows) if (bits>>j)&1}
        for r in reflections:
            if not all((r[i],r[j]) in edge for i,j in edge):continue
            c['admissible_graph_reflection_pairs']+=1
            reach=[set([i])|{j for a,j in edge if i==a} for i in v]
            for k in v:
                for i in v:
                    if k in reach[i]:reach[i].update(reach[k])
            eq=lambda i,j:i in reach[j] and j in reach[i]
            assert all(eq(i,j)==(reach[i]==reach[j]) for i,j in product(v,repeat=2))
            classes={frozenset(j for j in v if eq(i,j)) for i in v}
            fixed_test=all(any(i==r[i] for i in cl) for cl in classes if {r[i] for i in cl}==cl)
            def works(f):
                return (all(eq(f[i],i) and f[r[i]]==r[f[i]] for i in v)
                    and all(f[i]==f[j] for i,j in product(v,repeat=2) if eq(i,j)))
            good=[f for f in maps if works(f)]
            assert all(all(f[f[i]]==f[i] for i in v) for f in good)
            assert bool(good)==fixed_test
            c['section_exists' if good else 'section_impossible']+=1
    return c
for n in (2,3,4):print(n,dict(test_mirror(n)))
# ER200's numerator units. Divide all four coordinates by seven.
start = (5, 5, 2, 2)    # s, t, b_0, b_1
edges = {"A": (0,1), "B": (3,2), "X": (0,3), "Y": (1,2)}
words = {}
for n in range(5):
    for letters in permutations(edges, n):
        state = list(start)
        for letter in letters:
            i, j = edges[letter]
            state[i] -= 1
            state[j] += 1
            assert min(state) >= 0 and max(state) <= 7 and sum(state) == sum(start)
        words["".join(letters)] = tuple(state)

def partition(visible):
    buckets = defaultdict(list)
    for word, end in words.items():
        projections = tuple("".join(k for k in word if k in support)
                            for support in visible)
        buckets[(end, projections)].append(word)
    return buckets

assert len(words) == 65
views = ("AXY", "BY", "BX", "AB")
for n, expected in enumerate([15, 32, 43, 54, 65]):
    data = partition(views[:n])
    assert len(data) == expected
    print("endpoint with", views[:n], "classes", len(data),
          "size histogram", dict(sorted(Counter(map(len, data.values())).items())))
pairs = [group for group in partition(views[:3]).values() if len(group)>1]
assert len(pairs) == sum(comb(2,k)*factorial(k+1) for k in range(3)) == 11
for group in pairs:
    assert len(group) == 2
    left, right = sorted(group)
    assert "AB" in left and left.replace("AB","BA") == right
    print("ambiguous", left,right,words[left])
assert words["AB"] == words["BA"] == (4, 6, 3, 1)
assert words["AY"] == words["YA"] == words["XB"] == words["BX"] == (4,5,3,2)

# Address indexing is a chart choice. Eight disjoint octants cover a 4x4x4 grid.
triples = list(product(range(2),repeat=3))
grid = {tuple(2*b+c for b,c in zip(j,r)):(j,r) for j,r in product(triples,repeat=2)}
assert len(grid) == 64
for point,indices in grid.items():
    assert indices == (tuple(x//2 for x in point),tuple(x%2 for x in point))
# Two conditional labeling conventions on exactly the same grid (ER154 lines 73–83).
def label(p, alternating):
    j,r=grid[p]
    return (1 + sum(r) + alternating*sum(j))%2
sides = [(p,q)for p,q in product(grid,repeat=2)
         if p<q and sum(abs(x-y)for x,y in zip(p,q))==1]
assert len(sides)==144
for alternating in (False,True):
    n_fill = sum(label(p,alternating) for p in grid)
    n_flip = sum(label(p,alternating)!=label(q,alternating) for p,q in sides)
    assert n_fill == 32 and n_flip == (96 if alternating else 144)
    print("alternating", alternating,"filled",n_fill,"edge toggles",n_flip)
print("All finite controls agree. Admissibility and actual reader permissions were not assumed.")
"""Check the ordered-word overlap theorem independently of physical admission.
These strings are formal words, with repetitions allowed and no dynamics.
"""
from collections import Counter
from itertools import product
from math import comb, prod

def project(word, allowed):
    return ''.join(letter for letter in word if letter in allowed)

def gap_counts(view):
    local, by, bx = view
    anchors = project(local,'XY')
    # Mark the number of B events before the ith X and the jth Y.
    counts = {}
    for marker,subword in [('Y',by),('X',bx)]:
        before = 0
        counts[marker] = []
        for letter in subword:
            if letter == marker:
                counts[marker].append(before)
            else:
                assert letter == 'B'
                before += 1
    assert by.count('B') == bx.count('B')
    x,y=iter(counts['X']),iter(counts['Y'])
    b = [0] + [next(x) if k=='X' else next(y) for k in anchors] + [by.count('B')]
    assert list(x)==list(y)==[]
    a = [len(gap) for gap in local.replace('Y','X').split('X')]
    return list(zip(a,(end-begin for begin,end in zip(b,b[1:]))))

total = 0
for length in range(8):
    views = Counter(tuple(project(word,v) for v in ('AXY','BY','BX'))
                    for word in product('ABXY', repeat=length))
    for view,n in views.items():
        counts = gap_counts(view)
        assert n == prod(comb(a+b,a) for a,b in counts)
    print(length, sum(views.values()), len(views), max(views.values()))
    total += sum(views.values())
print('Formal words checked',total)

# Ranks on a trial linear contrast space. These are capacity tests in a chart.
# The moment operator is a diagnostic only. No physical readout is installed.
def quadrupole_ranks(branch):
    addresses=list(product(range(2),repeat=3))
    records=[(j,r) for j,r in product(addresses,repeat=2)
             if branch in ('whole','single') or (sum(r)+(sum(j) if branch=='alternating' else 0))%2==0]
    if branch=='single':records=[a for a in records if a[0]==addresses[0]]
    X=[tuple((2*v-1 if branch=='single' else 4*u+2*v-3) for u,v in zip(j,r)) for j,r in records]
    byte_sum=sp.Matrix([[int(j==k) for j,r in records] for k in addresses])
    dip=sp.Matrix(X).T
    bytedip=sp.Matrix([[int(j==k)*(2*r[i]-1) for j,r in records] for k in addresses for i in range(3)])
    Q=sp.Matrix([[x*x-y*y,2*x*y,2*x*z,2*y*z,2*z*z-x*x-y*y] for x,y,z in X]).T
    def restricted(extra):
        B=byte_sum.col_join(extra)
        a=B.rank()
        return len(X)-a,B.col_join(Q).rank()-a,B.col_join(Q[:2,:]).rank()-a
    return restricted(dip),restricted(bytedip)

for mode,target in [('single',((4,3,1),(4,3,1))),('whole',((53,5,2),(32,3,1))),
                    ('repeated',((21,5,2),(0,0,0))),('alternating',((21,5,2),(0,0,0)))]:
    values=quadrupole_ranks(mode)
    assert values==target
    print('Trial space, five-component rank, screen rank',mode,values)

# All small nonempty binary compatibility tables. Equal rows are the minimal
# deterministic labels if the reader must answer every continuation question.
for height,width in [(2,2),(2,3),(3,2),(3,3)]:
    for bits in product((0,1),repeat=height*width):
        M=sp.Matrix(height,width,bits)
        if any(not any(row) for row in M.tolist()+M.T.tolist()):continue
        assert (M.rank()==1)==all(bits)
        labels=sorted(set(map(tuple,M.tolist())))
        L=sp.Matrix([[int(tuple(r)==t) for t in labels] for r in M.tolist()])
        assert L*sp.Matrix(labels)==M
Ccut=sp.eye(2)
assert (sp.ones(1,2)*Ccut*sp.ones(2,1))[0]==2
assert (sp.ones(1,2)*sp.ones(2)*sp.ones(2,1))[0]==4
print('Continuation and path composition controls passed.')

# The effective two-port contrast. Nonzero input does not guarantee a readout.
aa,bb=sp.symbols('a b',positive=True)
w=aa*bb/(aa+bb)
J=sp.Matrix([[1,-1],[-1,1]])
c=sp.Matrix([1,-1])
assert J*c==2*c and -w*J*c==-2*w*c
assert sp.ones(1,2)*c==sp.zeros(1,1)
assert c.T*c==sp.Matrix([[2]])

# GRC-1 and scalar sector checks in symbolic variables.
x=sp.symbols('x',real=True)
sig,lam=sp.symbols('sigma lambda',positive=True)
P,Q=[(sp.sqrt(x*x+sig*sig)+s*x)/(4*lam) for s in [1,-1]]
assert sp.simplify(P*Q-sig**2/(16*lam**2))==0
assert sp.simplify(2*lam*(P-Q)-x)==0
assert P.subs(x,-x)==Q
assert sp.diff(P+Q,x).subs(x,0)==0
print('GRC-1 recovers the signed component. Pair sum loses its sign.')

# E098 plus the inverse cone. The block identification is a hypothesis.
c1,c2,c3,base,ratio=sp.symbols('c1 c2 c3 base ratio',positive=True)
alpha=sp.symbols('alpha',real=True)
C=sp.diag(c1,c2,c3)
n=(base*C.det()*ratio**(-2*alpha))**sp.Rational(1,3)
gamma=n*C.inv()
assert sp.simplify(gamma.det()-base*ratio**(-2*alpha))==0
assert (n*gamma.inv()-C).applyfunc(sp.simplify)==sp.zeros(3)
print('Conditional density-to-spatial-scale reconstruction passed.')

# Jointly affine metric and fixed periodic cell. The required directional
# midpoint gap has the opposite sign to a concave acoustic response for d(d-a)>0.
t,d,a=sp.symbols('t d a',real=True)
f=(1+a*t)/(1+d*t)
mid=(f+f.subs(t,-t))/2-1
assert sp.factor(mid-t**2*d*(d-a)/(1-t**2*d**2))==0
b0,b1=sp.symbols('b0 b1',real=True)
shift=(b0+b1*t)**2/(1+d*t)
assert sp.simplify(sp.diff(shift,t,2).subs(t,0)-2*(b1-d*b0)**2)==0
# Minimizing two serial link energies gives a harmonic effective weight.
u,v,du,dv=sp.symbols('u v du dv',real=True)
a1,a2=u+t*du,v+t*dv
series=a1*a2/(a1+a2)
assert sp.factor(sp.diff(series,t,2).subs(t,0)+2*(du*v-dv*u)**2/(u+v)**3)==0
print('Cone concavity and affine metric midpoint identities passed.')

# Fixed quantum update and fixed observables. Exact second difference of a
# matrix unit is a trigonometric function of its energy gap.
z=sp.symbols('z',real=True)
assert sp.trigsimp(2-2*sp.cos(z)-4*sp.sin(z/2)**2)==0
# Conditional mass protection; a general block-preserving Hamiltonian has
# no matrix element from the complement into a protected sector.
p=sp.diag(1,0)
D=sp.diag(u,v)
assert p*D*(sp.eye(2)-p)==sp.zeros(2)
print('Finite block and energy-gap identities passed.')
print('All mathematical controls passed. No physical admission or observational fit was tested.')

# Optional, read-only verification of the dated six-part recovery ledger.
# e = exact, r = represented only, u = open. Nested counts overlap disk hashes.
if sys.argv[1:2] == ['--ledger']:
    import gzip, csv, io, zipfile, hashlib
    if not __debug__: raise SystemExit('Assertions must be enabled')
    source=Path(sys.argv[2])
    paths=[next(source.glob(f'{i:02}_*.zip')) for i in range(1,7)]
    checks={s.split(maxsplit=1)[1].strip().lstrip('*'):s.split()[0] for s in next(source.glob('SHA256SUMS*.txt')).read_text(encoding='utf-8-sig').splitlines() if s.strip()}
    for p in paths:
     with p.open('rb')as f:
      assert hashlib.file_digest(f,'sha256').hexdigest()==checks[p.name]
    print('All six ZIP hashes agree', flush=True)
    one,two=map(zipfile.ZipFile, paths[:2])
    def gzipreader(z,name):
     return gzip.GzipFile(fileobj=z.open(name))
    def rows(z,name):
     with gzipreader(z,'final-ledger/'+name+'.jsonl.gz') as f:
      yield from map(json.loads,f)
    keys={}; by_hash={}
    for k,h,l,exact,rep in rows(two,'keys'):
     assert k not in keys and h not in by_hash and l>=0
     keys[k]=(h,l,'e' if exact is not None else 'r' if rep else 'u')
     by_hash[h]=k
    local={}; stats=defaultdict(Counter)
    def update(scope,role,l,n):
     t=stats[scope,role];t['occurrences']+=n;t['digests']+=1;t['unique_bytes']+=l;t['placement_bytes']+=n*l
    for h,l,n,nd,k in rows(two,'local-digests'):
     assert k not in local and keys[k][:2]==(h,l) and 0<=nd<=n and n>0
     role=keys[k][2];local[k]=(n,nd)
     update('all',role,l,n)
     if nd:update('roots',role,l,nd)
     else:update('exclusively_nested',role,l,n)
     if n>nd:update('nested',role,l,n-nd)
    def totals(scope):
     for role in ('e','r','u'):
      print(scope,role,dict(stats[scope,role]),flush=True)
     print(scope,'u+r',dict(stats[scope,'u']+stats[scope,'r']),flush=True)
    for scope in ('roots','all','exclusively_nested','nested'):totals(scope)
    assert len(local)==398419
    assert sum(v[0]for v in local.values())==6928706 and sum(v[1]for v in local.values())==2070304
    assert sum(t['placement_bytes']for (s,k),t in stats.items()if s=='roots')==502109945571
    with io.TextIOWrapper(gzipreader(two,'actions/queue_actions.csv.gz'),encoding='utf-8-sig')as f:
     supplemental=set()
     for r in csv.DictReader(f):
      if r['private_action'] not in ('prior-commit','encoding','detached-svg','detached-zip'):continue
      k=by_hash[r['sha256']]; h,l,role=keys[k];n,nd=local[k]
      assert role=='u' and k not in supplemental
      supplemental.add(k)
      update('supplemental_all',r['private_action'],l,n)
      if nd:update('supplemental_roots',r['private_action'],l,nd)
    for scope in ('supplemental_all','supplemental_roots'):
     print(scope,dict(sum((t for (s,k),t in stats.items()if s==scope),Counter())),flush=True)
    assert len(supplemental)==398
    # Validate every local row and the source of the counts.
    def roots():
     for num,(i,p,g,l,h,state)in enumerate(rows(one,'roots'),1):
      assert i==num
      if p.startswith('_organize/'):
       assert g not in ('Clover-live','Linked predecessors') and state=='ok'
       yield i,by_hash[h],l
    def matrix():
     with gzipreader(one,'final-ledger/placements.tsv.gz')as f:
      for row in f:
       i,ch,k,code=row.rstrip(b'\n').split(b'\t')
       yield int(i),ch,int(k),code.decode('ascii')
    m=matrix();v=next(m);all_counts=Counter();root_counts=Counter();bad=0
    for j,k,l in roots():
     assert v[:3]==(j,b'',k) and keys[k][1]==l
     root_counts[k]+=1
     while v and v[0]==j:
      _,ch,key,code=v
      if code=='!':
       assert ch and key==0;bad+=1
      else:
       assert code==keys[key][2];all_counts[key]+=1
      v=next(m,None)
    assert bad==24 and root_counts.total()==2070304 and all_counts.total()==6928706
    assert all((all_counts[k],root_counts[k])==t for k,t in local.items())
    print('All local roots and placement counts agree, held child reads:',bad)
    assert sum(stats['roots',r]['unique_bytes'] for r in ('r','u'))==248527454721
    assert sum(stats['roots',r]['digests'] for r in ('r','u'))==356548
    one.close()
    two.close()
