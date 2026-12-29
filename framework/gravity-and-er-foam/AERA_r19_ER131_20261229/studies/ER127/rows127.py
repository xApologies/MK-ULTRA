"""Syntax of (7.18), using formal terms. Unequal trees need not have unequal
projected values. The finite comparisons never evaluate a physical action.
"""
from collections import Counter
from itertools import product

def row(here,neighbors,X,index):
    # 'index' names a source weight. Reusing the same index across the
    # split and joined presentations is the matched-controls assumption.
    bag=Counter(('term',index(j),X[j]) for j in neighbors)
    return ('Pi',frozenset(bag.items()),('self',X[here]))

def check(t):
    Q,G,g,pi,v,q,b,v0=t.Q,t.G,t.g,t.pi,t.v,t.q,t.b,t.v0
    J={p:('X',p) for p in Q}
    B={p:J[K] for p,K in pi.items() if p[0]=='B'}
    J1={p:row(p,G[p],J,lambda z:z) for p in Q}
    B1={p:row(p,g[p],B,pi.get) for p in B}
    lower=g[b]
    assert g[t.a].isdisjoint(lower)
    AQ,BQ=({pi[z] for z in g[p]} for p in (t.a,b))
    assert AQ.isdisjoint(BQ) and AQ|BQ==G[q]
    assert J1[q][1]==B1[b][1]|row(t.a,g[t.a],{p:J[k] for p,k in pi.items()},pi.get)[1]
    assert J1[q][2]==B1[b][2]
    assert sum(dict(J1[q][1]).values())==6
    assert {pi[p] for p in g[v0]}==G[v] and len(g[v0])==len(G[v])
    assert sum(int(pi[p]==q) for p in g[v0])==1
    assert sum(len(k) for k in G[v])==4 # inverse image would overcount q
    # The first receiver expression and the two other input rows match
    # exactly. The seam expression has additional A terms.
    assert {p for p in g[v0]|{v0} if B1[p]!=J1[pi[p]]}=={b}
    JB=dict(J1); JB[q]=B1[b]
    assert row(v,G[v],JB,lambda z:z)==row(v0,g[v0],B1,pi.get)
    assert row(v,G[v],J1,lambda z:z)!=row(v0,g[v0],B1,pi.get)
    # When the seam is omitted a missing operand need never be accessed.
    without={i:d for i,d in J1.items() if i!=q}
    r=row(v,G[v]-{q},without,lambda z:z)
    assert r==row(v,G[v]-{q},J1,lambda z:z)
    try: row(v,G[v],without,lambda z:z)
    except KeyError as e: assert e.args==(q,)
    else:raise AssertionError('an absent operand was evaluated')
    # Compare edges and independently needed parent references.
    c=lambda i: G[i]|{i}
    assert len(set().union(*(c(i) for i in c(v)))-c(q))==3
    assert sum(len(c(i)) for i in c(v))==19
    print(f'PASS {t.hosts}. Joined and B-only first rows at v match. One q term, six inputs at q plus self. The second row differs in syntax only via q. Three other initial addresses lie outside its first row.')

def reduce_word(word):
    stack=[]
    for s in word:
        if stack and s==stack[-1].swapcase():stack.pop()
        else:stack.append(s)
    return ''.join(stack)

def marks():
    # Upper/lower case letters are formal group inverses. No numeric rotations.
    n=0
    for m in ['q','v','elsewhere']:
        for length in range(5):
            for w in product('hHkK',repeat=length):
                h=''.join(reversed(w))
                i=h if m=='q' else ''
                j=h if m=='v' else ''
                inv=lambda s:s[::-1].swapcase()
                G=j+'g'+inv(i)
                assert reduce_word(G+i+'r')==reduce_word(j+'gr')
                assert reduce_word(inv(j+'t')+G+i+'r')=='Tgr'
                if m=='q':
                    assert reduce_word(G+i+'r')=='gr'
                assert not (m=='q' and m=='v')
                n+=1
    assert n==1023
    print('PASS Retained-frame cancellations for 1023 formal word and mark cases through length four.')

