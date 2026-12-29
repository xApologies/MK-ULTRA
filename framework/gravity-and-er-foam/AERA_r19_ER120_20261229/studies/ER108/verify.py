"""ER108. Exact finite tests of the claimed implications. Python 3.9+.
No actual physical event is supplied by this program. The 256 masks are
possible sets of directed edges in a separate static graph comparison.
"""
from pathlib import Path
from itertools import product
from collections import Counter
import json, csv, hashlib, sys
import reciprocity
if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
HERE = Path(__file__).resolve().parent
P,U,Q,V = ('00','01','11','10')
bits=(0,1)
vertices=(P,U,Q,V)
F=tuple(zip(vertices,vertices[1:]+vertices[:1]))
R=tuple((b,a) for a,b in F)
def flip(z,idx):
    return ''.join(str(int(b)^int(i==idx)) for i,b in enumerate(z))
def walk(x,word):
    out=[x]
    for symbol in word:
        out.append(flip(out[-1],'OI'.index(symbol)))
    return tuple(out)
def test_record():
    w=json.loads((HERE/'contact.json').read_text())
    for s,expected in [('A',U),('B',P)]:
        slot=w['input_'+s]
        ij=slot['interface_locus'].split('_')[1]
        digits=''.join(str(int(v)-1) for v in ij)
        assert digits==expected
        assert slot['matrix'][int(digits[0])][int(digits[1])]=='N'
    m=w['input_B']['matrix']
    assert m==[['N','E'],['E','N']]
    assert w['construction']['identifications']==['l_12 ~ r_11']
    assert w['construction']['shared_state_label']=='N'
    assert w['formal_result']['physical_realization']=='NOT_CLAIMED'
    assert U[-1]!=P[-1] and U[-1]==Q[-1]
    print("PASS R01 registered A[01] ~ B[00]. Their literal inner digits differ.")
    for entrance,d in ((P,'1'),(Q,'0')):
        a,b=walk(entrance,'IO'),walk(entrance,'OI')
        assert a[2]==b[2] and a[2]!=entrance
        assert a[1][-1]==d and b[1][-1]!=d
        for word,path in [('IO',a),('OI',b)]:
            # Input is stored as an ordered tag. Appending a word retains it.
            H=(('departure',d,'B',entrance),)
            Y=H+tuple(zip(path,word,path[1:]))
            assert Y[:len(H)]==H and Y[0][1]==d
            assert ('1' if Y[0][3]==P else '0')==d
    print("PASS IO and OI reach the same address. Both preserve the full starting tag under append.")
def test_partial_words():
    # An illustrative prefix tree on two labeled moves. All records preserve
    # the initial tag. History-language membership varies between tests, never
    # between branches within one test. No path law is inferred from its endpoint.
    words=('IO','OI')
    options={0:(),1:('first',),2:('first','finish')}
    stats=Counter()
    for s,t in product(options,repeat=2):
        allowed={''}
        for word,n in zip(words,(s,t)):
            allowed.update(word[:j] for j in range(1,n+1))
        assert all(w[:-1] in allowed for w in allowed)
        first=tuple(w[0] for w in words if w[0] in allowed)
        done=tuple(w for w in words if w in allowed)
        assert all(w[0] in first for w in done)
        stats[len(first),len(done)]+=1
        if (s,t)==(2,1):
            assert first==('I','O') and done==('IO',)
    assert stats=={(0,0):1,(1,0):2,(1,1):2,(2,0):1,(2,1):2,(2,2):1}
    # Common readout keeping only B1. Proper restrictions cannot be recovered.
    for mask in product(bits,repeat=2):
        A={w for w,on in zip(words,mask) if on}
        seen={walk(P,w)[-1] for w in A}
        sat={w for w in words if walk(P,w)[-1] in seen}
        assert (sat==A)==(len(A)!=1)
    print("PASS nine prefix patterns. A sole full word can coexist with two possible first moves.")
    print("PASS all endpoint saturations. A shared B1 readout cannot certify a singleton restriction.")
def test_decoders():
    nonempty=decode=0
    for a,b,c,d in product(bits,repeat=4):
        support={(i,j) for (i,j),x in zip(product(bits,repeat=2),(a,b,c,d)) if x}
        columns=[{j for k,j in support if i==k} for i in bits]
        assert all(1-int(entrance[-1])==i for i,entrance in [(0,Q),(1,P)])
        if not all(columns):continue
        nonempty+=1
        funcs=[f for f in product(bits,repeat=2) if all(f[j]==i for i,j in support)]
        assert bool(funcs)==columns[0].isdisjoint(columns[1])
        if funcs:
            decode+=1
            assert len(funcs)==1 and support in ({(0,0),(1,1)},{(0,1),(1,0)})
            assert columns[0]!=columns[1]
    assert (nonempty,decode)==(9,2)
    print("PASS 16 two-direction corner relations. 9 serve both, 2 allow direction decoding by corner alone.")
def scan():
    rows=[]
    def only(graph,start,target):
        return {b for a,b in graph if a==start}=={target}
    for mask in product(bits,repeat=8):
        graph={edge for edge,active in zip(F+R,mask) if active}
        def classify(p,m,q):
            through=reciprocity.through(graph,p)=={m}
            first=through and only(graph,p,m)
            both=first and only(graph,m,q)
            return [int(x) for x in (through,first,both)]
        a=classify(P,U,Q)
        b=classify(Q,V,P)
        pair=[x*y for x,y in zip(a,b)]
        reverse={(y,x) for x,y in graph}
        if graph==reverse:
            assert not any(pair) and a[-1]==0
        assert pair[0]==int(all(mask[:4]) and not(mask[4] and mask[5]) and not(mask[6] and mask[7]))
        if pair[2]:assert graph==set(F)
        rows.append((*mask,int(graph==reverse),*a,*b,*pair))
    return rows
def main():
    test_record()
    test_partial_words()
    test_decoders()
    reciprocity.verify()
    rows=scan()
    fields=['edge_'+x+'_'+y for x,y in F+R]+['reciprocal']+[d+'_'+a for d in ('from_B0','from_B1','both') for a in ('through','also_first','also_next')]
    assert len(rows)==256
    for s,total in [(rows,[48,32,16,48,32,16,9,4,1]),([x for x in rows if x[8]],[3,2,0,3,2,0,0,0,0])]:
        assert [sum(vals) for vals in list(zip(*s))[9:]]==total
    print("PASS from B0 alone, 48 graphs force the requested completed route, 32 also force its start, 16 force both consecutive choices.")
    print("PASS of 16 reciprocal graphs the corresponding counts are 3, 2, 0.")
    doc='\t'.join(fields)+'\n'+''.join('\t'.join(map(str,r))+'\n' for r in rows)
    if sys.argv[1:]==['--table']:
        (HERE/'directed_graphs.tsv').write_text(doc,encoding='utf-8')
    assert (HERE/'directed_graphs.tsv').read_text(encoding='utf-8')==doc
    print("PASS complete directed_graphs.tsv.")
    print("Native status remains unresolved. No hypothetical graph has been selected.")
if __name__=='__main__':main()

