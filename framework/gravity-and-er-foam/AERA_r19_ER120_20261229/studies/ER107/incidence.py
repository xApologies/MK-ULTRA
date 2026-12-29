"""ER107 • Exact checks of incident directions in the declared seed charts.

Positive means following the displayed cyclic orientation. The tests evaluate
geometric consequences, not availability of a physical lift or transfer.
"""
from itertools import product, permutations
from collections import defaultdict

Q = tuple(product(range(2),repeat=2))
HAND = dict(zip('ABCD','LRLR'))
POSITIVE = {'L': ((0,0),(1,0),(1,1),(0,1)),
            'R': ((0,0),(0,1),(1,1),(1,0))}
def occupied(hand, x):
    return (x[0] == x[1]) == (hand == 'L')
def port(hand, k):
    (v,) = (x for x in Q if not occupied(hand,x) and x[0] == k)
    return v
def adjacent(x, y):
    return sum(a!=b for a,b in zip(x,y))==1
def diff(x, y):
    return tuple(a-b for a,b in zip(x,y))
def dot(x, y):
    return sum(a*b for a,b in zip(x,y))
def det(x, y):
    return x[0]*y[1]-x[1]*y[0]
def sqnorm(x):
    return dot(x,x)
def step(hand, x, sense=1):
    assert sense in (-1,1)
    order = POSITIVE[hand]
    return order[(order.index(x)+sense)%4]

def directions():
    # Test all marked contact-preserving isomorphisms, without choosing one.
    cases=0
    for h,g in (('L','R'),('R','L')):
        for k in (0,1):
            a,b=port(h,k),port(g,k)
            count=0
            for images in permutations(Q):
                f=dict(zip(Q,images))
                if f[a]!=b or not all(adjacent(x,y)==adjacent(f[x],f[y])
                                      for x,y in product(Q,repeat=2)):
                    continue
                count+=1
                assert all(occupied(h,x)==occupied(g,f[x]) for x in Q)
                for x in Q:
                    if not occupied(h,x):
                        continue
                    # Transport the incoming oriented step by the chosen chart map.
                    d=diff(f[a],f[x])
                    assert sqnorm(d)==1
                    axes={y:diff(y,b) for y in Q if occupied(g,y)}
                    assert all(sqnorm(v)==1 and v!=d for v in axes.values())
                    assert dot(d,axes[f[x]])==-1
                    (z,)=(y for y in axes if y!=f[x])
                    assert dot(d,axes[z])==0
                    assert sqnorm(diff(d,axes[f[x]]))==4
                    assert sqnorm(diff(d,axes[z]))==2
                    # Use the doubled radius from the target center.
                    radius=diff(b,port(g,1-k))
                    assert abs(det(radius,d))==1
                    assert det(radius,d)==det(radius,axes[z])
                    assert det(radius,d)==-det(radius,axes[f[x]])
                    if all(f[i,j]==(i,1-j) for i,j in Q):
                        # The pictured A arrival transported by column reflection
                        # has the angular sign of the pictured B continuation.
                        if step(h,x)==a:
                            assert z==step(g,b)
                            assert det(radius,d)==(1 if g=='L' else -1)
                    # The two source occurrences are different vertices even
                    # if one chart makes them appear coincident.
                    assert (h,x)!=(g,f[x])
                    cases+=1
            assert count==2
    print('PASS',cases,'transported incident steps. One opposite ray, one perpendicular, no equality.')

    print('PASS angular sign picks the other anchor for each transported incidence.')
def incidence():
    # Each contact gets its original R10 seam index. Show that preserving the
    # displayed orders still leaves two possible continuations at each seam.
    pairs={1:('A','B',0), 4:('B','C',1), 2:('C','D',0), 3:('D','A',1)}
    q={(s,port(HAND[s],k)):p for p,(u,v,k) in pairs.items() for s in (u,v)}
    assert len(q)==8
    ring=(1,4,2,3)
    for eps in (1,-1):
        edges=defaultdict(list)
        for s,h in HAND.items():
            for x in Q:
                y=step(h,x,eps)
                assert adjacent(x,y)
                u,v=q.get((s,x),(s,x)),q.get((s,y),(s,y))
                edges[u].append(v)
        assert len(edges)==12
        assert all(len(row)==(2 if x in ring else 1) for x,row in edges.items())
        assert all(u not in edges[v] for u,row in edges.items() for v in row)
        paths={p:{mid:edges[mid][0] for mid in edges[p]} for p in ring}
        for j,p in enumerate(ring):
            assert set(paths[p].values())=={ring[j-1],ring[(j+1)%4]}
            assert {s for s,x in paths[p]}==set(pairs[p][:2])
        if eps==1:
            assert paths[1]=={('A',(0,0)):3, ('B',(0,1)):4}
            assert paths[3]['A',(1,1)]==1
        else:
            assert paths[1]=={('A',(1,1)):3, ('B',(1,0)):4}
            assert paths[3]['A',(0,0)]==1
    print('PASS both senses. Each seam has two outgoing arcs and exactly one per host.')
    print('PASS suppressing the occupied corners gives the bidirected seam square.')
    print('PASS positive order at p1 goes via A00 to p3 or via B01 to p4.')

if __name__=='__main__':
    directions()
    incidence()
