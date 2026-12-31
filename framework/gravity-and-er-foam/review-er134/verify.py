"""Verify the public ER134 review fixtures. Optional historical comparison uses local Git objects."""
from pathlib import Path
from hashlib import sha256
import argparse, json, tempfile, subprocess, sys, math, platform, csv
from itertools import permutations

root = Path(__file__).resolve().parent
PIN = "075e32a6f5307dc493aa98c09cd217384c6545f4"

def sha(b):
    return sha256(b).hexdigest()

def check(ok, what):
    if not ok:
        raise ValueError(what)

def load(name, expected):
    data = (root / "checks" / name).read_bytes()
    check(sha(data) == expected, name)
    return data

def replay(code,results):
    import numpy, scipy, sympy
    print('Replay environment:',platform.python_version(),numpy.__version__,scipy.__version__,sympy.__version__)
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)
        (p/'code').mkdir()
        (p/'results').mkdir()
        (p/'code/check_completion.py').write_bytes(code)
        subprocess.run([sys.executable,'-I','-B',str(p/'code/check_completion.py')],check=True,cwd=p,capture_output=True)
        b=(p/'results/CHECK_RESULTS.json').read_bytes()
        a=json.loads(b)
        check(a['count']==a['passed']==len(a['results'])==52 and a['failed']==0,'UV replay count')
        check([(r['name'],r['pass']) for r in a['results']]==[(r['name'],True) for r in json.loads(results)['results']],'UV replay rows')
        print('Checks passed:',a['passed'],'Byte identity:',results==b,'Replay SHA-256:',sha(b))
        if a != json.loads(results):
            changes=[r["name"] for r, ref in zip(a["results"],json.loads(results)["results"]) if r != ref]
            print("Numerical fields differ from archived records", changes)
            check(a["fixture_parameters"]==json.loads(results)["fixture_parameters"],"Different fixture")
        elif b!=results:
            print("Equivalent parsed numeric fields with different serialization")
def compare(repo,patch,obj):
    def get(k,digest):
        b=subprocess.check_output(["git","--no-replace-objects","-C",str(repo),
                                   "cat-file","blob",PIN+":"+k])
        check(sha(b)==digest,'Unexpected version of '+k+'. Use the pinned Git blobs without EOL conversion.')
        return b
    hb=get('framework/aera/native/handles.tsv','7cd9f0348516ef1b445bd7db3ee5c2a07754565eae5d8e832d7ca51dcca29f42')
    q=get('api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md','b87026acda316dda4eb9404e0c26bbde20dd86d7b548f80ea0139c47b377a283')
    idx=get('api/gr-qmo/registry/CURRENT_DEFINITION_INDEX.json','61dae7b04f8939e73b33b46fbca43a4adc307ffc0b4ae1cb3100a8332ec657de')
    hs={r['handle'] for r in csv.DictReader(hb.decode().splitlines(),delimiter='\t')}
    new=[patch['canonical_handle']]+patch['axiom_handles']
    tgt=[r['target'] for r in patch['dependencies']]
    check(len(hs)==2397 and not set(new)&hs and len(set(tgt)&hs)==8,'handle counts')
    missing=set(tgt)-hs
    for h in new+list(missing):check(h.encode() not in q and h.encode() not in idx,h)
    check(set(tgt)-set(obj['depends_on'])=={'@graviton'} and len(obj['depends_on'])==9,'file-level dependencies')
    print('Active handles:',len(hs),'UV exact names found:',len(set(new)&hs),'Patch targets found:',len(set(tgt)&hs))
    print('Unmapped targets:',', '.join(sorted(missing)))
    rows=list(csv.DictReader((root/'checks/registration.tsv').read_text().splitlines(),delimiter='\t'))
    check([r['handle'] for r in rows]==new+tgt and all((r['present']=='yes')==(r['handle'] in hs) for r in rows),'crosswalk')
def diagnostics(code):
    import numpy as np
    # Read only the literal numerical fixture assignments from the authenticated source.
    import ast
    assign={n.targets[0].id:n.value for n in ast.parse(code).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)}
    def diag(k):return np.diag(ast.literal_eval(assign[k].func.value.args[0]))
    C=diag('C')
    P=diag('Pg')
    check(np.array_equal(C@C,P) and np.linalg.matrix_rank(C@P)==np.linalg.matrix_rank(P)==2,'C^2 = Pg')
    Hdiag=ast.literal_eval(assign['Hsym'].args[0].args[0])
    u=ast.literal_eval(assign['u'])
    w=ast.literal_eval(assign['weights'])
    a=ast.literal_eval(assign['cA'])
    W=np.zeros((len(w),len(w)))
    for i,b in enumerate(w):W[i,(i+1)%len(w)]=W[(i+1)%len(w),i]=b
    ev=np.linalg.eigvalsh(np.diag(W.sum(1))-W)
    gap=4*math.sin(u*(Hdiag[1]-Hdiag[0])/2)**2
    print('C^2=Pg. If C psi=0 is imposed, dimension of physical intersection:',int(np.linalg.matrix_rank(P)-np.linalg.matrix_rank(C@P)))
    print('Assuming one archived unitary step per graph step and linear observables within Pg:')
    print('Nonzero phase-difference factor:',gap,'Lowest positive graph factor:',ev[1]*a*a)
    check(0<gap<ev[1]*a*a,'illustrative comparison')
def words():
    # Four labels, each used at most once, with P1 present.
    seq=[w for k in range(1,5) for w in permutations(range(1,5),k) if 1 in w]
    pairs=[(v,w) for v in seq for w in seq if set(v)==set(w)]
    agreements=sum(v==w for v,w in pairs)
    check((len(seq),len(pairs),agreements)==(49,697,49),'ER134 counts')
    print('ER134 words, same-set pairs, exact agreements:',len(seq),len(pairs),agreements)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--replay", action="store_true")
    ap.add_argument("--diagnostics", action="store_true")
    ap.add_argument("--repo", type=Path, help="Public checkout with full history and local Git")
    args = ap.parse_args()
    code = load("check_completion.py.txt", "96a00da90c74da86a40ffb6cd60862132b927d686eb6b122b376c793a7c2973b")
    results = load("CHECK_RESULTS.json", "5ccbbf69e6ebf00a99692663dfe45c0189cfeadf91e0318ec7becc8af80453f5")
    words()
    if args.replay:
        replay(code, results)
    if args.diagnostics:
        diagnostics(code)
    if args.repo:
        q = args.repo / "api/gr-qmo/sources/uv_horizon/UV/qmo"
        patch = (q / "CANONICAL_API_PATCH.json").read_bytes()
        obj = (q / "NATIVE_UV_COMPLETION_QMO.json").read_bytes()
        check(sha(patch) == "9784312f9b8c1cc1bd50a6a18a958779f1247d5388885f6c9affbbd760b2bf7e", "UV patch")
        check(sha(obj) == "fc52292cb82ad44ea9de2cdc1ee3c26995a50230c327d3e4e2c3835407740973", "UV object")
        load("registration.tsv", "f8b8d43463f1bf4e7c2a7b2ac0082c63a5cb4e715331a940fa094ba1c28d789c")
        print("Historical handle comparison at", PIN)
        compare(args.repo, json.loads(patch), json.loads(obj))
