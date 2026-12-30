"""ER145. Check the unchanged GR-QMO frame fixtures with different exact histories.
Run with Python 3 (without -O) and the repository root as sole argument.
The three original files may instead be supplied together in one directory.
"""
import contextlib
from dataclasses import replace
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
if not __debug__:
    raise RuntimeError("Run without -O")
base = Path(sys.argv[1]).resolve()
api = base / "api" / "gr-qmo"
def source(relative, digest):
    f = api / relative if api.exists() else base / Path(relative).name
    if hashlib.sha256(f.read_bytes()).hexdigest() != digest:
        raise ValueError("Source SHA-256 mismatch: " + str(f))
    return f

accepted = source("mk43_integration/configuration_lift.py",
                  "c0e8d15a5d0743283df92da5d9673f7dc5ca0d16bdba25fed6d0f72efd513b84")
module = source("mk43_integration/native_configuration_correspondence.py",
                "60a7cdfee71b258b6de05107c450c275f38feeff13d7ff0c11c3f8c46e82ea95")
fixture = source("tests/test_native_configuration_correspondence.py",
                 "d0727b6e4c25eb1c9bd64c1418d5858d280c345c94cc72ba77a3b558e78b4148")
with tempfile.TemporaryDirectory() as temp:
    report = Path(temp) / "checks.json"
    store = {"__name__": "__main__", "__file__": str(fixture)}
    sys.argv = [str(fixture), "--module", str(module), "--accepted-module", str(accepted),
                "--output", str(report)]
    with contextlib.redirect_stdout(io.StringIO()):
        try:
            exec(compile(fixture.read_bytes(), str(fixture), "exec"), store)
        except SystemExit as result:
            if result.code != 0:
                raise
    checks = json.loads(report.read_text())
    assert checks["failed"] == 0 and checks["passed"] == 231
print("Original GR-QMO fixture checks passed:", checks["passed"])


from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import product,combinations
from math import prod
m=store['m']
c=store['c']
states=store['states']
wide=store['sector']
thin=store['restricted']
K=store['kernel']
B=wide.block
assert B==thin.block and len(B)==3
def step(c,sec,n):
    row=m.correspondence_row(c,states,K,replace(sec,horizon=n))
    return {d.history[-1].primitive_path:(row['row']['kernel_row'][k],d) for k,d in row['outputs'].items()}
def mat(E):
    return {i:{j:K[i][j] for j in B if (i,j) in E and K[i][j]>0} for i in B}
def mass(M,n):
    Z=[{i:F(1) for i in B}]
    for _ in range(n): Z.append({i:sum(w*Z[-1][j] for j,w in M[i].items()) for i in B})
    return Z
def paths(M,i,n):
    if not n:yield (i,);return
    for j in M[i]:
        for a in paths(M,j,n-1): yield (i,)+a
def event(M,Z,p,mode):
    n=len(p)-1
    if mode=='block':
        return prod(M[i][j] for i,j in zip(p,p[1:]))/Z[n][p[0]]
    if mode=='sequential':
        return prod(M[i][j]/Z[1][i] for i,j in zip(p,p[1:]))
    if mode=='remaining':
        return prod(M[i][j]*Z[n-t-1][j]/Z[n-t][i] for t,(i,j) in enumerate(zip(p,p[1:])))
    raise ValueError(mode)
lines=['sector\tword\tblock\tsequential\tremaining']
p=('a','b','a')
for sec in [wide,thin]:
    M=mat(sec.admitted_edges);Z=mass(M,2)
    a=step(c,sec,2)
    b={(i,j,k):(x*y,d2) for (i,j),(x,d) in step(c,sec,1).items() for (j2,k),(y,d2) in step(d,sec,1).items() if j2==j}
    assert set(a)==set(b)==set(paths(M,'a',2))
    totals=[defaultdict(F),defaultdict(F)]
    for word in sorted(a):
        x,u=a[word]; y,v=b[word]
        assert x==event(M,Z,word,'block')==event(M,Z,word,'remaining')
        assert y==event(M,Z,word,'sequential')
        assert m.endpoint_key(u)==m.endpoint_key(v) and u.history!=v.history
        assert len(u.history)==len(c.history)+1 and len(v.history)==len(c.history)+2
        assert u.history[-1].frame_word==v.history[-2].frame_word+v.history[-1].frame_word
        assert all(d.marked==c.marked and d.edges==c.edges and d.metric_source==c.metric_source and
                   m.transport(d,('u','v','w','u'))==m.I for d in [u,v])
        totals[0][word[-1]]+=x;totals[1][word[-1]]+=y
        lines.append('\t'.join(map(str,('full' if sec==wide else 'restricted',''.join(word),x,y,event(M,Z,word,'remaining')))))
    assert all(sum(row.values())==1 for row in totals)
    print(lines[-len(a):])
    print('One-step admitted mass:',[str(Z[1][i]) for i in B], 'block mass from a:',Z[2]['a'])
    print('Block and sequential endpoint rows:',[[str(t[i]) for i in B] for t in totals])
    print('Total variation, paths and endpoints:',sum(abs(a[w][0]-b[w][0]) for w in a)/2,
        sum(abs(totals[0][i]-totals[1][i]) for i in B)/2)
    if sec==wide:assert totals[0]!=totals[1]
    else:assert totals[0]==totals[1]
# The same input and replay entry can arise in both declarations.
x,u=step(c,wide,2)[p]
y,v=step(c,thin,2)[p]
assert u==v and x!=y and y==1
assert wide.bandwidth_protocol==thin.bandwidth_protocol and wide.source_certificate==thin.source_certificate
assert len(step(u,wide,2))==9 and len(step(v,thin,2))==1
print('Cross-declaration equal Decorated output for aba. Probabilities:',x,y,'Next path counts: 9 and 1.')
# For all starts and all path lengths, check the finite equivalence test against
# synchronous reachability to exhaustion and exact path normalization.
def shortest(M,Z):
    diag={frozenset([i]) for i in B}
    seen=set(diag);new=set(diag);n=0
    while new:
        nxt=set()
        for pair in new:
            for u,v in product(pair,repeat=2):
                for x,y in product(M[u],M[v]):nxt.add(frozenset([x,y]))
        new=nxt-seen;seen.update(new);n+=1
        if any(len({Z[1][i] for i in pair})>1 for pair in new):return n
    return None
def partition(M,Z):
    eq={i:{i} for i in B}
    for n in range(1,len(B)):
        old={i:set(x) for i,x in eq.items()}
        for group in old.values():
            adj={j for i in group for j in M[i]}
            united=set.union(*(eq[j] for j in adj))
            for j in united:eq[j]=united
        if any(len({Z[1][i] for i in group})>1 for group in eq.values()):return n
        if eq==old:return None
    return None
choices=[ss for size in range(1,len(B)+1) for ss in combinations(B,size)]
table=['from_a\tfrom_b\tfrom_c\tearliest_split_length\tfirst_unequal_path_horizon']
ctr=Counter();npath=0
for row in product(choices,repeat=len(B)):
    M=mat({(i,j) for i,targets in zip(B,row) for j in targets})
    Z=mass(M,len(B)+1)
    d=partition(M,Z)
    assert shortest(M,Z)==d
    ctr[d]+=1
    unequal=set()
    for h in range(1,len(B)+2):
        for i in B:
            for w in paths(M,i,h):
                npath+=1
                val=event(M,Z,w,'block')
                assert val==event(M,Z,w,'remaining')
                if val!=event(M,Z,w,'sequential'):unequal.add(h)
    assert (min(unequal) if unequal else None)==(d+1 if d else None)
    table.append('\t'.join([''.join(a) for a in row]+[str(d) if d else 'none',str(d+1) if d else 'none']))
print('All covering subrelations, by first unequal intermediate length:',dict(ctr),'Exact paths through horizon four:',npath)
print('First late diagnostic:',next((r for r in table if r.endswith('\t2\t3')),'none'))
assert sum(ctr.values())==343
def output():
    return {'path_weights.tsv':'\n'.join(lines)+'\n','covering_masks.tsv':'\n'.join(table)+'\n'}
if __name__=='__main__':
    for f,content in output().items():assert Path(__file__).with_name(f).read_text()==content

