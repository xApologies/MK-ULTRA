"""Conditional shell-incidence tests only. No lock, attachment or path is assigned.
The fixed outer cube graph tests a possible external-vertex boundary. The
figures are structural counts, not values of mass, persistence or transfer.
"""
from pathlib import Path
from itertools import product
import json

def verify(export=False):
    if not __debug__:raise RuntimeError("Enable assertions.")
    d=json.loads((Path(__file__).resolve().parent/'contact.json').read_text(encoding='utf-8'))
    cubes={};ports={};filled={}
    for h in ('A','B'):
        r=d['input_'+h]
        occ=r['matrix']
        cubes[h]=set(product(range(2),repeat=3))
        filled[h]={(i,j,k) for i,j,k in cubes[h] if (occ[i][j]=='E') != bool(k)}
        ports[h]=sorted(v for v in cubes[h]-filled[h] if v[2]==0)
        assert len(ports[h])==2 and len(filled[h])==4
        assert r['interface_locus'][2:]==''.join(str(i+1) for i in ports[h][0][:2])
    def adjacent(v,w):return sum(i!=j for i,j in zip(v,w))==1
    def antipode(v):return tuple(1-i for i in v)
    def read(h,c):
        assert c in filled[h] or c is None
        shell=filled[h]-{c}
        return tuple(sum(adjacent(p,v) for v in shell) for p in ports[h])
    for h in ('A','B'):
        O=filled[h]
        assert not any(adjacent(v,w) for v,w in product(O,repeat=2))
        for p in ports[h]:
            assert {u for u in O if adjacent(u,p)}==O-{antipode(p)}
        for c in O:
            x=read(h,c)
            assert x==tuple(2+int(c==antipode(v)) for v in ports[h])
            assert (x==(2,2))==(c[2]==0)
        assert sorted(read(h,c) for c in O)==[(2,2),(2,2),(2,3),(3,2)]
        assert read(h,None)==(3,3)
    # One core among all eight, or one per host. Each core is a singleton
    # since its nonempty support is assumed connected on occupied edges.
    A=filled['A'];B=filled['B']
    one=[(c,None) for c in A]+[(None,c) for c in B]
    two=list(product(A,B))
    assert (len(one),len(two))==(8,16)
    def tagged(pair):
        a,b=pair
        return read('A',a)+read('B',b)
    X=set(map(tagged,one));Y=set(map(tagged,two))
    def label(c):
        if c is None:return 'none'
        i,j,k=c
        return f'[{i}{j},{k}]'
    rows=['case\tcore_on_A\tcore_on_B\tA0\tA1\tB0\tB1\tq_sum']
    for case,pairs in [('one',one),('two',two)]:
        for pair in sorted(pairs,key=lambda z:tuple(map(label,z))):
            u=tagged(pair)
            rows.append('\t'.join([case,*map(label,pair),*map(str,u),str(u[0]+u[2])]))
    text='\n'.join(rows)+'\n'
    path=Path(__file__).parent/'port_counts.tsv'
    if export:path.write_text(text,encoding='utf-8')
    assert path.read_text(encoding='utf-8')==text
    assert len(X)==6 and len(Y)==9 and X.isdisjoint(Y)
    assert all((x[:2]==(3,3))!=(x[2:]==(3,3)) for x in X)
    assert all((3,3) not in (y[:2],y[2:]) for y in Y)
    def merged(x):
        a0,a1,b0,b1=x
        return a0+b0,a1,b1
    U=set(map(merged,X));V=set(map(merged,Y))
    assert U&V=={(5,2,3),(5,3,2)}
    assert {q for q,_,_ in U}=={5,6} and {q for q,_,_ in V}=={4,5,6}
    print("PASS conditional shell neighbors at each host. Two lower singleton cores yield (2,2), the upper choices yield (2,3) and (3,2).")
    print("PASS 8 single-core and 16 two-core placements give disjoint sets of 6 and 9 four-port records. Merged overlap only at (5,2,3) and (5,3,2).")

if __name__=='__main__':verify()
