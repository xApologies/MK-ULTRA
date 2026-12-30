"""Finite probes of R10 structural registration, independent of any physical mask."""
from pathlib import Path
from contextlib import redirect_stdout
import io,sys,csv,json,runpy,itertools,collections
import contact127
base=Path(__file__).resolve().parent
def check():
    with redirect_stdout(io.StringIO()):
        r7,r10=[runpy.run_path(str(base/'records'/file)) for file in ('R07_verifier.py.txt','R10_verifier.py.txt')]
    R=json.loads((base/'records/contact.json').read_text())
    for t in contact127.build(R,r7,r10):
        s,z=t.pi['A',0,0,0],t.pi['A',1,1,0]
        assert {s,z,t.u,t.v}<=t.F and t.q not in t.F
        assert s!=z and t.u!=t.v and t.q==frozenset({('A',0,1,0),('B',0,0,0)})
        assert len(t.u)==len(t.v)==1 and not any(t.G[x]&t.F for x in t.F)
    eps=r10["ep"]
    assert [x[0] for x in eps]==['p1','p2','p3','p4']
    assert eps[0][1:]==('q11',0,'q12',0)
    assert not {'q11','q12'}&set(eps[1][1::2])
    A=frozenset(range(4))
    def carrier(w):
        _,cs,labels=r10['quotient'](list(r10['s2'].values()),eps,w)
        assert len(cs)==16-len(w)
        assert all(len(c)==1 or {labels[i] for i in c}=={'N'} for c in cs)
        return tuple(r10['normalized'](cs))
    # The upstream quotient treats an empty order as the full list only when order is None.
    by_word={w:carrier(w) for n in range(5) for w in itertools.permutations(sorted(A),n)}
    assert len(by_word)==65 and len(set(by_word.values()))==16
    assert len({(frozenset(w),c) for w,c in by_word.items()})==16
    tab=['word\tregistered\tunused\tclasses\tP1_position\tseams_incident_to_AB_in_order']
    full=collections.Counter()
    nexts=collections.defaultdict(set)
    count=0
    for w,c in by_word.items():
        def show(q):return ','.join(eps[i][0] for i in q) or '-'
        tab.append('\t'.join([show(w),show(sorted(w)),show(sorted(A-set(w))),str(len(c)),
               str(w.index(0)+1) if 0 in w else '-',show(i for i in w if i!=1)]))
        if len(w)==4:full[w.index(0)+1]+=1
        for j in A-set(w):
            n=w+(j,)
            assert by_word[n]!=c and n[:-1]==w
            nexts[c,j].add(by_word[n])
            count+=1
    assert count==64 and len(nexts)==32 and all(len(q)==1 for q in nexts.values())
    assert full=={1:6,2:6,3:6,4:6}
    local=[w for w in by_word if 0 in w]
    assert len(local)==49 and len({by_word[w] for w in local})==8
    three=[w for w in local if len(w)==3]
    assert len(three)==18 and not set.intersection(*(set(A)-set(w) for w in three))
    # Fix P1 as first, equal prefix length but different next seam.
    sample=[(0,1,2),(0,1,3),(0,2,3)]
    assert {tuple(A-set(w)) for w in sample}=={(1,),(2,),(3,)}
    left=(0,2,3)
    right=left+(1,)
    assert tuple(i for i in right if i!=1)==left and A-set(left)=={1} and not A-set(right)
    print('PASS R10. 65 structural prefixes, 16 marked carriers, 64 extensions, 32 carrier steps. 49 prefixes with P1, 8 distinct remaining sets. P1 ranks:',sorted(full.items()))
    rows=list(csv.DictReader((base/'ER142_first_byte.tsv').open(),delimiter='\t'))
    assert len(rows)==288
    cases=collections.defaultdict(list)
    for row in rows:
        assert row['parent']=='e0'
        cases[row['case']].append(row)
    assert len(cases)==144
    obs=set()
    for pair in cases.values():
        assert {(r['operation'],r['child'],r['model_origin']) for r in pair}=={('carry','e1','root image'),('form','e2','new occurrence')}
        read={(r['changed'],r['sense'],r['old_outer'],r['old_inner'],r['new_outer'],r['new_inner']) for r in pair}
        assert len(read)==1
        obs.update(read)
    assert len(obs)==144
    print('PASS 144 paired ER142 readings, carry and form separate in every full operation record.')
    return '\n'.join(tab)+'\n'
if __name__=='__main__':
    s=check()
    assert s==(base/'registration.tsv').read_text()
