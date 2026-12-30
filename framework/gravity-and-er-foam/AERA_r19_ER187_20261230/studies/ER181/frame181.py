"""Replay the published finite fixture's frame words. No kinetic weights or P1 mapping."""
import ast
from pathlib import Path
from itertools import product
from fractions import Fraction
from collections import Counter
def transpose(a):
    return tuple(zip(*a))
def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,s)) for s in transpose(b)) for r in a)
def source_matrix(tree,key):
    # I, R, S are literal exact integer rotations already in the published test.
    node,=[n.value for n in tree.body if isinstance(n,ast.Assign)
           and isinstance(n.targets[0],ast.Name) and n.targets[0].id==key]
    assert isinstance(node,ast.Call) and node.func.id=='mat'
    return tuple(tuple(row) for row in ast.literal_eval(node.args[0]))
def check(fixture,conf):
    t=ast.parse(Path(fixture).read_text(encoding='utf-8'))
    code=ast.parse(Path(conf).read_text(encoding='utf-8'))
    replay,=[n for n in code.body if isinstance(n,ast.ClassDef) and n.name=='ReplayRecord']
    assert [n.target.id for n in replay.body if isinstance(n,ast.AnnAssign)]==['site','primitive_path','frame_word','protocol_id']
    I,R,S=[source_matrix(t,n) for n in 'IRS']
    assert all(mul(g,transpose(g))==I for g in (I,R,S)) and mul(R,S)!=mul(S,R)
    # The test uses u=a=I, v=b=R, w=c=S. v and w play the roles s and b1 here.
    rho=dict(a=I,b=R,c=S)
    def triangle(a):
        return (mul(R,transpose(S)),mul(rho[a],transpose(R)),mul(rho[a],transpose(S)))
    def change(record,h):
        x,l,r=record
        return x,mul(h,l),mul(h,r)
    by_pair=Counter()
    witnesses=set()
    for first,last in product('abc',repeat=2):
        path=('a',first,last)
        h=tuple(mul(rho[v],transpose(rho[u])) for u,v in zip(path,path[1:]))
        trace=[triangle('a')]
        for j,g in enumerate(h,1):
            x,l,r=cur=change(trace[-1],g)
            assert cur==triangle(path[j]) and x==mul(transpose(l),r)
            trace.append(cur)
        back=[trace[-1]]
        for g in reversed(h):
            back.append(change(back[-1],transpose(g)))
        assert back[::-1]==trace
        by_pair[trace[-1][1:]]+=1
        witnesses.add((trace[-1][1:],h))
    assert sorted(by_pair.values())==[3,3,3] and len(witnesses)==9
    print('PASS Exact flat-frame comparison. Nine retained words, three incident endpoint pairs, all 18 primitive cuts invertible.')
if __name__=='__main__':
    import sys
    check(*sys.argv[1:])
