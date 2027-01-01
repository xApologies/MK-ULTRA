"""Necessary information at a cut that must reproduce the six-site comparison.
Use the saved graph as evidence. Independently check the state coordinates and closure.
"""
from pathlib import Path
import csv,sys,io
from itertools import combinations,product
from collections import Counter,defaultdict
if not __debug__:raise RuntimeError('Assertions required')
base=Path(__file__).resolve().parents[1]
J=range(6)
def parity(h):
    return tuple(h.count(j)%2 for j in J)
def same(t):
    return tuple(t[j]==t[j-1] for j in J)
def decide(x,e):
    # Verify strictly conditional output. -1 encodes an unavailable site.
    answer=[]
    for j in J:
        a,b=x[j],x[j-1]
        if a==min(x):answer.append(-1)
        elif e[j]:answer.append(a-b)
        else:answer.append(0 if a>b else -1)
    return tuple(answer)
def successor(z,j):return tuple((v-(i==j))%3 for i,v in enumerate(z))
def addr(h):return tuple((i-h.count(i))%3 for i in J)
def bits(xs):return ''.join(str(int(v)) for v in xs)
def word(s):return tuple(map(int,s.split()))
def inputs():
    data={}
    for r in csv.DictReader((base/'source/all_steps.csv').open()):
        h=word(r['input_word']);z=addr(h);x=word(r['stocks_before']);j=int(r['mark'])
        assert bits(z)==r['phase_before'] and sorted(x)==[5]*4+[8]*2
        X,H,M=data.setdefault(z,(x,h,{}))
        assert x==X and H==h and j not in M
        M[j]=int(r['debit'])
    return data
def derive():
    data=inputs();z0=addr(())
    X={z:q[0] for z,q in data.items()}
    E={z:same(parity(h)) for z,(x,h,m) in data.items()}
    D={z:tuple(m.get(j,-1) for j in J) for z,(x,h,m) in data.items()}
    for z,(x,h,M) in data.items():
        cur=z0
        for j in h:
            assert j in data[cur][2];cur=successor(cur,j)
        assert cur==z and decide(x,E[z])==D[z]
        for j in J:
            assert abs(h.count(j)-h.count((j-1)%6))<=1
            assert E[z][j]==(h.count(j)==h.count((j-1)%6))
        for j,v in M.items():
            t=successor(z,j)
            assert E[t]==tuple(e^(k in (j,(j+1)%6)) for k,e in enumerate(E[z]))
            assert E[t]==same(parity(h+(j,)))
            y=list(x);y[j]-=v;y[j-1]+=v
            assert tuple(y)==X[t]
    return data,X,E,D
def main():
    data,X,E,D=derive()
    targets=Counter(d for m in D.values() for d in m)
    assert len(data)==63 and targets=={3:72,0:36,-1:270}
    print('PASS table closure. Parity readout and two incident comparisons update correctly on all 108 steps. 378 decisions agree.')
    def groups(feature):
        w=defaultdict(set)
        for z in data:w[X[z]].add(feature[z])
        return len(set((X[z],feature[z]) for z in data)),Counter(map(len,w.values()))
    P={z:tuple(d>0 for d in v) for z,v in D.items()}
    # Count all six changes in eligibility per performed advance.
    changes=Counter()
    for z,(x,h,M) in data.items():
        for j,d in M.items():
            t=successor(z,j)
            for i in J:
                if P[z][i]==P[t][i]:
                    changes['kept' if P[z][i] else 'off']+=1
                elif P[z][i]:
                    assert d==3 and i==j
                    changes['closed']+=1
                else:
                    changes[d,(i-j+2)%6-2]+=1
    assert changes=={'kept':60,'off':444,'closed':72,(3,-1):30,(3,1):12,(0,0):30}
    print('PASS 648 positive-support comparisons. 72 close, 30 open downstream, 12 upstream, 30 after a silent mark. 60 stay on, 444 stay off.')
    assert groups(P)==(42,{2:6,3:6,4:3})
    assert groups(D)==(48,{3:12,4:3})
    assert groups(E)==(63,{4:12,5:3})
    # Distinguish full decisions now or with just one common enabled mark.
    pairs=0;collisions=[];tests=[]
    for z,t in combinations(data,2):
        if X[z]!=X[t]:continue
        pairs+=1
        if D[z]!=D[t]:continue
        shared=[j for j in J if D[z][j]>=0]
        diff=[j for j in shared if P[successor(z,j)]!=P[successor(t,j)]]
        assert diff
        collisions.append((z,t,diff))
    assert pairs==102 and len(collisions)==15
    # A current description sufficient for recursive outputs can be coded by
    # ranking the allowed E words separately for each current stock.
    group=defaultdict(set)
    for z in data:group[X[z]].add(E[z])
    tags={z:sorted(group[X[z]]).index(E[z]) for z in data}
    assert max(tags.values())==4 and len(set((X[z],tags[z]) for z in data))==63
    print('PASS 15 holdings, 42 holdings with positive masks, 48 with full current answers, 63 when updating. All 15 unresolved pairs split after one common mark.')
    cols=[]
    for n in range(7):
        for q in combinations(J,n):
            if len(set((X[z],tuple(E[z][i] for i in q)) for z in data))==63:cols.append(q)
    assert min(map(len,cols))==4
    assert [q for q in cols if len(q)==4]==[(0,1,3,4),(0,2,3,5),(1,2,4,5)]
    print('PASS four current alternatives and five recursive distinctions at opposite high sites. Any two of three opposite edge pairs suffice with stocks.')
    def follow(h):
        z=addr(())
        for j in h:
            assert D[z][j]>=0;z=successor(z,j)
        return z
    opening=(1,4,0,3,2,5,2,5,1,4,3,0)
    assert set(opening.count(i) for i in J)=={2}
    h1,h2=(1,4),opening
    z,t=follow(h1),follow(h2)
    assert X[z]==X[t]==(8,5,5,8,5,5) and D[z]==D[t]==(3,-1,-1,3,-1,-1)
    a,b=follow(h1+(3,)),follow(h2+(3,))
    assert X[a]==X[b]==(8,5,8,5,5,5) and (D[a][2],D[b][2])==(0,3)
    assert E[a][2]==E[z][2]==False and E[b][2]==E[t][2]==True
    # Common positive ledger, then zero, one or two silent advances.
    common=(1,4,0,3)
    assert all(D[follow(common[:i])][j]>0 for i,j in enumerate(common))
    alternatives=set()
    for tail in ((),(2,),(5,),(2,5)):
        for i,j in enumerate(tail):assert D[follow(common+tail[:i])][j]==0
        y=follow(common+tail)
        assert X[y]==(5,5,8,5,5,8)
        alternatives.add((D[y][2],D[y][5]))
    assert alternatives==set(product((0,3),repeat=2))
    print('PASS both explicit witnesses. At identical stocks and identical current choices, the same receipt can precede either 0 or 3.')
    f=io.StringIO(newline='');w=csv.writer(f,lineterminator='\n')
    w.writerow('example_prefix holdings edge_same mark decision post_holdings post_edge_same'.split())
    for z,(x,h,M) in sorted(data.items()):
        for j in J:
            t=successor(z,j) if j in M else None
            w.writerow((' '.join(map(str,h)),bits(x),bits(E[z]),j,{-1:'wait',0:'phase',3:'send'}[D[z][j]],bits(X[t]) if t else '',bits(E[t]) if t else ''))
    path=base/'transport/decisions.csv'
    if sys.argv[1:]==['--write']:path.write_bytes(f.getvalue().encode())
    else:assert path.read_bytes()==f.getvalue().encode()
if __name__=='__main__':main()
