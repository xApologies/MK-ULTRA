"""ER124. Three incoming and three receiving roles at a shared contact.
The cube edges and the independent input alphabet below are conditional
comparisons only. They do not assert physical incidence, weights or a relay.
"""
from collections import Counter
from itertools import product, combinations, permutations


def cross_check(r10=None):
    # R01-aligned ER120-123 convention. Coordinates are row, column, height.
    a=('A',0,1,0)
    b=('B',0,0,0)
    joins=[(a,b),
           (('D',0,0,0),('C',0,1,0)),
           (('A',1,0,0),('D',1,1,0)),
           (('B',1,1,0),('C',1,0,0))]
    if r10 is not None:
        import json
        from pathlib import Path
        data=json.loads(Path(__file__).with_name('contact.json').read_text(encoding='utf8'))
        names=dict(q11='A',q12='B',q22='C',q21='D')
        ports={}
        for t in r10['s2'].values():
            h=names[t.name]
            mat=data['input_'+('A' if t.chirality=='L' else 'B')]['matrix']
            ports[h]=[(h,i,j,0) for i,j in product(range(2),repeat=2) if mat[i][j]=='N']
        assert joins==[(ports[names[x]][i],ports[names[y]][j]) for e,x,i,y,j in r10['ep']]
    u,v=a[:-1]+(1,),b[:-1]+(1,)
    def near(x,y):
        return x[0]==y[0] and sum(i!=j for i,j in zip(x,y))==1
    def filled(x):
        h,i,j,z=x
        return bool(int(h in 'AC')^i^j^z)
    for hosts,contacts in [('AB',joins[:1]),('ABCD',joins)]:
        sites=set(product(hosts,range(2),range(2),range(2)))
        pi={x:x for x in sites}
        for x,y in contacts:
            assert not filled(x) and not filled(y)
            pi[y]=x
        q=pi[a]
        adj={x:set() for x in pi.values()}
        for x,y in combinations(sites,2):
            if near(x,y):
                adj[pi[x]].add(pi[y])
                adj[pi[y]].add(pi[x])
        A={x for x in adj[q] if x[0]=='A'}
        B={x for x in adj[q] if x[0]=='B'}
        assert u in A and v in B and len(A)==len(B)==3
        assert all(filled(x) for x in A|B)
        assert {('B',i,1-j,z) for h,i,j,z in A}==B
        # Closed neighborhoods include the local subtraction term of 7.18.
        C={x:T|{x} for x,T in adj.items()}
        assert all(i not in C[j] and C[i]&C[j]=={q} for i,j in product(A,B))
        # Inputs differing anywhere in A can only change q at step one
        # among the arguments read by each of the three B arms at step two.
        touched={x for x in C if C[x]&A}
        assert all(touched&C[j]=={q} for j in B)
        print(f'PASS {hosts} cubes. All nine cross-arm closed-neighborhood intersections equal the singleton q. Only q can mediate two-step A-to-B dependence.')


def partitions(n):
    # Restricted growth strings enumerate every equality pattern exactly once.
    def extend(seq):
        if len(seq)==n:
            yield seq
        else:
            for i in range(max(seq)+2):
                yield from extend(seq+(i,))
    yield from extend((0,))


def verify(r10=None):
    if not __debug__: raise RuntimeError('Enable assertions.')
    cross_check(r10)
    # Three independent two-valued changes in witnessed data, not N or E bits.
    # Compare trials with identical side information at all receivers.
    words=list(product((0,1),repeat=3))
    count=Counter()
    sizes={k:set() for k in range(4)}
    nonspecific=0
    symmetric=0
    for msg in partitions(len(words)):
        out=dict(zip(words,msg))
        recover=[]
        for i in range(3):
            images=[{out[w] for w in words if w[i]==b} for b in (0,1)]
            separate=images[0].isdisjoint(images[1])
            assert separate==all(x[i]==y[i] for x,y in combinations(words,2) if out[x]==out[y])
            recover.append(separate)
        k=sum(recover)
        count[k]+=1
        sizes[k].add(len(set(msg)))
        assert len(set(msg))>=2**k
        # Detecting a change in an isolated trial does not guarantee its
        # recovery when the other two arms can also vary.
        if out[0,0,0]!=out[1,0,0] and not recover[0]:
            nonspecific+=1
        if all(out[w]==out[p] for w in words for p in permutations(w)):
            symmetric+=1
            assert k==0
    assert count=={0:3512,1:582,2:45,3:1}
    assert [min(sizes[k]) for k in range(4)]==[1,2,4,8]
    assert symmetric==15 and nonspecific==3038
    all_patterns=list(partitions(8))
    assert sum(t[0]==t[4] for t in all_patterns)==877
    assert sum(set(t[:4]).isdisjoint(t[4:]) for t in all_patterns)==225
    print(f'PASS all {sum(count.values())} message partitions of three independent binary inputs. Exactly 0, 1, 2, 3 recoverable coordinates occur in 3512, 582, 45, 1 cases. Minimum distinct messages 1, 2, 4, 8.')
    print('PASS 3038 partitions distinguish a single first-arm change at fixed background without recovering that arm under other inputs. None of 15 permutation-invariant partitions identifies an individual arm.')


if __name__=='__main__':verify()
