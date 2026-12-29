"""ER107: finite structural tests. Run python -B verify.py (Python 3.9+)."""
from collections import Counter, defaultdict
from itertools import product
from hashlib import sha256
from pathlib import Path
import csv
import json
import arrows, charts, roles, incidence

if not __debug__:
    raise RuntimeError("This checker requires assertions. Remove -O or PYTHONOPTIMIZE.")
ROOT = Path(__file__).resolve().parent
DOC = ROOT / 'originals'
BITS = (0,1)
MASKS = tuple(product(BITS, repeat=4))
seeds = "ABCD"
kind = dict(zip(seeds,(0,1,0,1)))
def port(t,i): return i, 1^t^i
def mark(t,j): return j, t^j
def digits(x): return ''.join(map(str,x))
def mirror(x): return x[0], 1-x[1]
def fliprow(x): return 1-x[0], x[1]
def arrow(t,x): return arrows.step('LR'[t],x,1)

def sources():
    refs=list(csv.DictReader((ROOT/'ER107_sources.tsv').open(encoding='utf-8'), delimiter='\t'))
    registry={r['file_SHA256'] for r in refs}
    for src in DOC.iterdir():
        if src.is_file():
            assert sha256(src.read_bytes()).hexdigest() in registry,src.name
    originals=json.loads((DOC/'R01_SOURCE_RECEIPTS.json').read_text(encoding='utf-8-sig'))
    imgs=list(DOC.glob('*.PNG'))+list(DOC.glob('*.jpg'))
    assert len(imgs)==2
    for f in imgs:
        (r,)=(o for o in originals if o['name']==f.name)
        assert (r['size_bytes'],r['sha256'])==(f.stat().st_size,sha256(f.read_bytes()).hexdigest())
    w=json.loads((DOC/'contact.json').read_text(encoding='utf-8-sig'))
    for t,item in enumerate((w['input_A'],w['input_B'])):
        r,c=tuple(int(x)-1 for x in item['interface_locus'].split('_')[-1])
        assert (r,c)==port(t,0)
        for i in BITS:
            assert item['matrix'][i][port(t,i)[1]]=='N'
            assert item['matrix'][i][mark(t,i)[1]]=='E'
    assert w['construction']['identifications']==['l_12 ~ r_11']
    print('PASS R01 contact and both exact image receipts. All bundled source copies match the pinned index.')

def register():
    # Independent reconstruction of R10, port numbers assigned by edge incidence.
    rows=(('A','B'),('D','C'))
    order=list(rows)+list(zip(*rows))
    hits=Counter()
    graph={}
    for seam,(u,v) in enumerate(order,1):
        assert hits[u]==hits[v] and kind[u]!=kind[v]
        i=hits[u]
        graph[u,i]=(seam,v)
        graph[v,i]=(seam,u)
        hits.update((u,v))
    assert hits==Counter({s:2 for s in seeds})
    assert [graph[u,i] for u,i in zip(seeds,(0,1,0,1))]==[(1,'B'),(4,'C'),(2,'D'),(3,'A')]
    print('PASS R10 incidence P1 A0-B0, P4 B1-C1, P2 C0-D0, P3 D1-A1.')
    return graph

def turns():
    for t,i in product(BITS,repeat=2):
        a,b=port(t,i),port(1-t,i)
        assert a==mark(1-t,i)==arrow(1-t,b)
        assert b==mirror(a)
        assert a!=b and sum(x!=y for x,y in zip(a,b))==1
        pred=mark(t,1-i)
        assert arrow(t,pred)==a
        assert mirror(pred)==mark(1-t,1-i)!=a
        assert charts.quarter(t,pred)==a
        for u in charts.Q:
            assert arrow(t,u)==(mirror(u) if u in [port(t,k) for k in BITS] else fliprow(u))
            assert arrow(t,arrow(t,u))==fliprow(mirror(u))
            assert mirror(arrow(t,u))==arrow(1-t,mirror(u))
            assert charts.quarter(t,u)==arrow(t,u)
            assert arrow(1-t,charts.quarter(t,arrow(t,u)))==charts.quarter(t,u)
    print('PASS both hands and both ports. The named site is the receiver successor. A mirror sends predecessor to predecessor.')

def through(graph,f,swaps=(0,0,0,0)):
    # Start on either side of P1. Each ordered crossing forces the other port
    # as the exit only because these are THROUGH paths. f indicates local sense.
    k=dict(zip(seeds,swaps))
    for first in 'AB':
        u,i=first,0
        lap=[]
        for _ in range(4):
            p,v=graph[u,i]
            src=port(kind[u],i^k[u])
            entry=port(kind[v],i^k[v])
            m=mark(kind[v],i^k[v]^f)
            exitpoint=port(kind[v],1^i^k[v])
            assert arrows.step('LR'[kind[v]],entry,1-2*f)==m
            assert arrows.step('LR'[kind[v]],m,1-2*f)==exitpoint
            d=src[1]^k[u]
            assert d==(m[1]^k[v]^f)==(exitpoint[1]^k[v])==(kind[v]^i)
            lap.append((p,u,v,src,entry,m,d))
            u,i=v,1-i
        assert (u,i)==(first,0)
        yield lap

def records(graph):
    # The 16 ordered/occupied states support two cycles in each reading.
    signs=[]
    for f in BITS:
        records=set()
        common={}
        for lap in through(graph,f):
            sequence=[]
            assert len({x[-1] for x in lap})==1
            for p,u,v,src,b,m,d in lap:
                assert d==src[1]==(m[1]^f)
                common[p,u,v]=d
                sequence.extend([('P',p,u,v),('E',v,m)])
            assert len(set(sequence))==8 and not set(sequence)&records
            records.update(sequence)
        assert len(records)==16
        assert all(common[p,u,v]!=common[p,v,u] for p,u,v in common)
        signs.append(common)
    assert signs[0]==signs[1]
    print('PASS two 8-step cycles in each reading. Ordered seam data are identical, corner extensions opposite.')
    print('PASS each of four seams has two opposite values. No value on the bare seam represents both.')
    uniform=[]
    for k in MASKS:
        for f in BITS:
            laps=list(through(graph,f,k))
            literal=[len({row[3][1] for row in lap})==1 for lap in laps]
            assert all(x==(len(set(k))==1) for x in literal)
            if f==0 and all(literal):uniform.append(k)
    assert len(uniform)==2
    print('PASS 16 chart alignments x 2 senses x 2 circuits. Raw columns constant in 2 alignments. Normalized equality holds in 16.')


def assignment_table():
    # Independently evaluate the actual site match first, then the XOR identity.
    data=['switch_AB_BC_CD_DA\toppose_A_B_C_D\tA\tB\tC\tD\tclosed']
    for switches in MASKS:
        for f in MASKS:
            marks=[mark(kind[u],i^neg) for u,i,neg in zip(seeds,(1,0,1,0),f)]
            direct=[]
            for a,b,s in zip(marks,marks[1:]+marks[:1],switches):
                expect=mirror(a)
                if s:expect=fliprow(mirror(expect))
                direct.append(expect==b)
            assert direct==[b==(1^a^s) for a,b,s in zip(f,f[1:]+f[:1],switches)]
            assert all(m[1]==(1^option) for m,option in zip(marks,f))
            data.append('\t'.join([digits(switches),digits(f),*map(digits,marks),str(int(all(direct)))]))
    return '\n'.join(data)+'\n'

def circuit():
    text=assignment_table()
    assert text==(ROOT/'assignments.tsv').read_text(encoding='utf-8')
    rows=list(csv.DictReader(text.splitlines(),delimiter='\t'))
    assert len(rows)==256
    good=[r for r in rows if r['closed']=='1']
    by_switch=Counter(r['switch_AB_BC_CD_DA'] for r in good)
    assert all(by_switch[digits(s)]==(2 if sum(s)%2==0 else 0) for s in MASKS)
    assert [sum(r['switch_AB_BC_CD_DA'].count('1')==i for r in good) for i in range(5)]==[2,0,12,0,2]
    assert {tuple(r[u] for u in 'ABC') for r in good if r['switch_AB_BC_CD_DA']=='0000'}=={('00','01','00'),('11','10','11')}
    (selected,)=[r for r in good if r['oppose_A_B_C_D']=='0000']
    assert selected['switch_AB_BC_CD_DA']=='1111'
    assert [selected[u] for u in seeds]==['11','01','11','01']
    print('PASS 256 seam/sense cases. 16 marked returns. Exactly one follows all arrows, requiring four exchanges.')
    print('PASS both ER106 mirror-retention triples reproduced. Neither follows every pictured arrow.')

def main():
    sources()
    graph=register()
    turns()
    roles.main()
    print('PASS all selector counts including the extra incoming mark.')
    charts.check()
    print('PASS exactly two registered square isomorphisms per hand and port.')
    arrows.chart_test()
    arrows.selectors()
    arrows.seam_test()
    incidence.directions()
    incidence.incidence()
    circuit()
    records(graph)
    print('Supplemental planar comparison under a separate tiling assumption')
    arrows.planar_test()
    print('Scope: chart identities only. Physical admission and History selection remain undetermined.')

if __name__=='__main__':
    main()

