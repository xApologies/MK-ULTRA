"""Check which adjacent swaps preserve the returned memory in the projected H2 probe."""
from pathlib import Path
from itertools import product, combinations
from collections import Counter, defaultdict
from contextlib import redirect_stdout
import io,runpy,sys
if not __debug__ or len(sys.argv)!=1:
    raise SystemExit('Use plain Python with assertions and no additional arguments')
root=Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    g=runpy.run_path(str(root/'signature/check_signatures.py'))
trace,rows,calc,paid,expose=[g[k] for k in ('trace','rows','intervals','payments','expose')]

def words(q,w=''):
    if len(w)==6:
        yield w
        return
    for key,m in rows:
        if key==q and m not in w:
            i=int(m)
            yield from words(q[:i]+str((int(q[i])-1)%3)+q[i+1:],w+m)
W={x+y:trace(x+y) for x,y in product(words('012012'),words('201201'))}
assert len(W)==400
T={w:list(calc(s)) for w,s in W.items()}

# An identical expression is an equality certificate. Distinct expressions
# alone certify nothing. Every inequality below must use disjoint intervals.
tokens={}
def expr(*inputs):
    return tokens.setdefault(inputs,1+len(tokens))
def expressions(t):
    h=[0]*6
    out=[]
    for (kl,ku),_,_,J,_ in t:
        # A true maximizer has K=1. All slots that might maximize must
        # have the same exact symbolic Z for this simple test to work.
        assert all(x<=y<=1 for x,y in zip(kl,ku))
        Z=list(zip(J,h))
        top={a for a,b in zip(Z,ku) if b==1}
        assert len(top)==1
        M=top.pop()
        k=[0 if z==M else expr('K',z,M) for z in Z]
        h=[expr('H',a,b) for a,b in zip(h,k)]
        out.append((k,h))
    return out
tags={w:expressions(t) for w,t in T.items()}
def different(x,y,n=12,c=1,slot=5):
    X=T[x][n-1][c]
    Y=T[y][n-1][c]
    neq=X[0][slot]>Y[1][slot] or Y[0][slot]>X[1][slot]
    assert neq==(tags[x][n-1][c][slot]!=tags[y][n-1][c][slot]),(x,y,n,c,slot)
    return neq

def profile(seq):
    return tuple((s[5],s[0],expose(s)[5]) for s,_,_ in seq)
G=defaultdict(set)
links=defaultdict(set)
kind=Counter()
stats=Counter()
for w,s in W.items():
    G[tuple(paid(s))].add(w)
    for i in range(11):
        z=w[:i]+w[i+1]+w[i]+w[i+2:]
        if z<=w or z not in W:continue
        t=W[z]
        assert s[i+1][0]==t[i+1][0]
        k=sum(d>0 for _,_,d in s[i:i+2])
        kind[k]+=1
        if k==2:continue
        assert paid(s)==paid(t)
        links[w].add(z)
        links[z].add(w)
        if k==0:
            assert [c for c,_,_ in s]==[c for c,_,_ in t]
            assert T[w]==T[z]
            continue
        assert i+1<11
        assert any(different(w,z,12,1,j) for j in range(6))
        fixed=profile(s)==profile(t)
        stats['fixed']+=fixed
        for n in [11,12]:
            split=different(w,z,n)
            stats[n,'all']+=split
            stats[n,'fixed']+=split and fixed
        if fixed and different(w,z) and not different(w,z,12,0):
            assert T[w][-1][4]==T[z][-1][4]==5
            stats['same K']+=1
assert kind=={0:240,1:320,2:640}
assert stats=={'fixed':120,(11,'all'):204,(11,'fixed'):60,(12,'all'):210,(12,'fixed'):63,'same K':22}
assert len(G)==36
for group in G.values():
    stack=[min(group)]
    seen=set()
    while stack:
        w=stack.pop()
        if w not in seen:
            seen.add(w)
            stack.extend(links[w]-seen)
    assert group==seen
    assert any(any(different(w,z,12,1,j) for j in range(6)) for w,z in combinations(group,2))
for n in [11,12]:
    assert all(tuple(paid(W[w][:n]))==p for p,group in G.items() for w in group)
    assert sum(any(different(w,z,n) for w,z in combinations(group,2)) for group in G.values())==32
print('PASS 400 two-round words, 1200 legal adjacent swaps. 240 silent/silent, 320 mixed and 640 paid/paid.')
print('PASS 36 paid-trace components. All split somewhere at sample 12. Slot 5 splits 32 classes at sample 11 and 32 at 12.')
print('PASS 320 mixed swaps, 204 H5 splits at 11 and 210 at 12. Among 120 locally matched swaps, 60 split at 11 and 63 at 12. 22 split at 12 with K5=1 on both.')
