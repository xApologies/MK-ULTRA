"""ER168 offline replay. Use python -I -B -X utf8 verify.py. Python standard library."""
import csv,json,runpy,sys
from hashlib import sha256,sha1
from pathlib import Path
from urllib.parse import quote
base=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(base))
if not __debug__:raise ValueError("Run without -O")
pin='075e32a6f5307dc493aa98c09cd217384c6545f4'
def load(s):return json.loads((base/s).read_text(encoding='utf-8'))
def sha(b):return sha256(b).hexdigest()
def index():
    rows=list(csv.DictReader((base/'ER168_sources.tsv').open(encoding='utf-8'),delimiter='\t'))
    assert set(int(r['ER168_page']) for r in rows)==set(range(1,15))
    bundled=load('bundled.json')
    full={v:(base/k).read_bytes() for k,v in bundled.items()}
    blobs=load('github_blobs.json')
    wanted={}
    for r in rows:
        p=r['repository_path']
        lo,hi=map(int,[r['first_line'],r['last_line']])
        assert 0<lo<=hi
        assert r['link']=='https://github.com/xApologies/MK-ULTRA/blob/'+pin+'/'+quote(p,safe='/')+f'#L{lo}-L{hi}'
        if p in full:
            b=full[p]
            assert sha(b)==r['file_SHA256'] and hi<=len(b.splitlines())
            assert sha1(b'blob %d\0'%len(b)+b).hexdigest()==blobs[p]
        else:wanted.setdefault(p,set()).update(range(lo,hi+1))
    included={r['repository_path'] for r in rows}
    assert included==set(blobs) and set(full)<=included
    spans={}
    for s in (base/'ER168_passages.txt').read_text(encoding='utf-8').split('\n')[2:]:
        if not s:continue
        if s.startswith('SOURCE  '):p=s[8:];spans[p]=set()
        else:
            number,content=s.split('\t',1)
            assert int(number) not in spans[p]
            spans[p].add(int(number))
    assert spans==wanted
    print('PASS',len(rows),'references across 14 pages,',len(full),'complete originals,',sum(map(len,spans.values())),'indexed lines from',len(spans),'excerpt sources.')
    if len(sys.argv)==2:
        checkout=Path(sys.argv[1])
        for p in sorted(included):
            b=(checkout/p).read_bytes()
            assert all(r['file_SHA256']==sha(b) for r in rows if r['repository_path']==p)
            assert sha1(b'blob %d\0'%len(b)+b).hexdigest()==blobs[p]
            if p in spans:
                lines=b.decode('utf-8').replace('\r\n','\n').split('\n')
                section=(base/'ER168_passages.txt').read_text(encoding='utf-8').split('SOURCE  '+p+'\n')[1].split('\nSOURCE  ')[0]
                assert section.rstrip('\n')=='\n'.join(f'{i}\t{lines[i-1]}' for i in sorted(spans[p])).rstrip('\n')
        print('PASS Complete materialized sources supplied separately.')






def native():
    import sqlite3
    from itertools import product
    from urllib.parse import unquote
    records=list(csv.DictReader((base/'sql_sources.tsv').open(encoding='utf8'),delimiter='\t'))
    assert [r['series'] for r in records]==['Closure', 'R62', 'R47']
    for r in records:
        p=base/r['file']
        data=p.read_bytes()
        assert sha(data)==r['sha256'] and sha1(b'blob %d\0'%len(data)+data).hexdigest()==r['git_blob']
        prefix='https://github.com/xApologies/MK-ULTRA/blob/'+pin+'/'
        assert r['link'].startswith(prefix)
        if len(sys.argv)==2:
            assert (Path(sys.argv[1])/unquote(r['link'][len(prefix):])).read_bytes()==data
        db=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
        try:
            db.execute('pragma trusted_schema=off')
            assert db.execute('pragma quick_check').fetchone()==('ok',)
            if r['series']=='Closure':
                items=dict(db.execute('select qmo_id,qmo_address from qmo_objects'))
                assert items[9]=='@resolution/shared' and items[21]=='@setlift/shared_resolution'
                assert list(db.execute('select * from equations where label="E016"'))[0][2]=='Λ_R(a,b)=(a,b,R[a,b],R[b,a])'
                links=list(db.execute('select * from dependencies where dependency_id between 12 and 15 order by dependency_id'))
                assert [row[1:4] for row in links]==[(20,'maps',14),(20,'produces',15),(21,'depends_on',9),(21,'produces',15)]
                levels=dict(db.execute('select closure_id,closure_level from closure_records where verdict="CLOSED"'))
                assert levels[6]=='COMBINATORIAL_GEOMETRIC' and all(levels[i]=='STRUCTURAL' for i in [3,4,7,12,15])
                print('PASS Closure. E016, dependency 14, the separate lift outputs and structural closure records verified.')
                laws={r[1]:r[2] for r in db.execute('select * from equations')}
                assert laws['E019']=='Γ_C(s)=(γ_1(s),...,γ_k(s))'
                assert 'cardinality of inequivalent available classes' in laws['E021']
                r9=db.execute("select * from closure_records where closure_id=9").fetchone()
                assert r9[1]==25 and r9[3]=='CLOSED' and 'Concrete event selection belongs to update context' in r9[7]
                print('PASS SQL E019 and E021. Record 9 closes joint path typing and leaves selection to the update context.')
                assert laws['E020']=='Avail(Ξ_n)={a∈Cand(Ξ_n): H_n⋆a∈R_Bn}'
                assert laws['E022']=='Ξ_(n+1)=R_c∘ReResolve∘Transport_a(Ξ_n)'
                assert laws['E023']=='H_(n+1)=H_n⋆a_n' and laws['E025']=='∇_B:𝓗_B→𝓗_B'
                print('PASS Closure ledger availability, update, append and connection at SQL E020, E022, E023 and E025.')
                assert items[10]=='@resolution/operator' and items[26].startswith('@')
                assert 'preserving upstream exact state and History' in db.execute('select * from qmo_objects where qmo_id=10').fetchone()[8]
                r12=db.execute('select * from closure_records where closure_id=12').fetchone()
                assert r12[1]==26 and r12[3:5]==('CLOSED','STRUCTURAL') and 'transport kernels downstream' in r12[7]
                print('PASS Structural update status and preservation of upstream inputs by the Resolution operator.')
                assert items[22]=='@gluing/byte_block'
                assert db.execute('select * from qmo_equations where qmo_id=22').fetchall()==[(22,18,'primary')]
                assert db.execute('select * from equations where label="E018"').fetchone()[2]=='G_B=Glue{G_i}'
                assert [r[1:4] for r in db.execute('select * from dependencies where dependency_id in (16,17) order by dependency_id')]==[(22,'glues',15),(22,'produces',16)]
                closure=db.execute('select * from closure_records where closure_id=8').fetchone()
                assert closure[1]==22 and levels[8]=='STRUCTURAL' and 'may fail compatibility' in closure[7]
                tests={i[0]:i for i in db.execute('select * from tests')}
                assert [tests[i][2] for i in (5,6,7)]==['Block parity','Orientation retention','No fake serialization']
                print('PASS Byte gluing QMO. Object 22, dependencies 16 and 17, equation E018, closure record 8 and tests 5 to 7.')
                assert items[13]=='@chirality/tile' and items[18]=='@torus/tile'
                assert 'realized or Void' in db.execute('select * from qmo_objects where qmo_id=13').fetchone()[8]
                assert db.execute('select * from qmo_objects where qmo_id=18').fetchone()[4]=='SOURCE_CANDIDATE'
            elif r['series']=='R62':
                tile=next(row for row in db.execute('select * from objects') if row[0]=='@object/chirality_tile')
                assert tile[3]=='CURRENT' and 'if occupied' in tile[4]
                rec={row[0]:row for row in db.execute('select * from relations')}
                assert [rec[i][4] for i in (12,13,14,31)]==['CURRENT_TOY','RECOVERED_ASSOCIATION','WORKING_ASSOCIATION','CANDIDATE']
                assert rec[12][2:4]==('CARRIES_WHEN_OCCUPIED','@object/color_domain')
                assert rec[14][-1]=='Exact map open.'
                print('PASS R62. The local tile has current status. The color domain is CURRENT_TOY, the density association remains partial and the phase is a candidate.')
            else:
                stages=list(db.execute('select * from bridge_steps order by 1'))
                assert [s[3].split('/')[-1] for s in stages]==['chart_lift_realization','bandwidth_pullback','portal_generator','portal_admissibility','path_category']
                assert 'choose/identify operative lift' in stages[2][2]
                assert all(i[3]==j[1] for i,j in zip(stages,stages[1:]))
                q={t[0]:t for t in db.execute('select * from qmos')}
                assert len(q)==10 and db.execute('select count(*) from edges').fetchone()[0]==9
                assert 'concrete formula not supplied' in q['@r47/continuation_operator'][3]
                assert 'concrete local portal action not supplied' in q['@r47/inheritance_morphism'][3]
                assert 'id_p,x,ell,y,h_p' in q['@r47/portal_generator'][3]
                assert 'target equals selected transport output' in q['@r47/portal_admissibility'][3]
                assert 'recursive closure exists' in q['@r47/portal_admissibility'][3]
                assert q['@open/portal_to_hidden_edge'][2]=='ROADBLOCK'
                print('PASS R47. Ten objects, nine edges, five bridge steps. Continuation and inheritance formula scope checked.')
        finally:db.close()
    c=load('records/contact.json')
    assert set(c['operative_layer'])=={'bandwidth_condition','resolution_role'}
    assert c['construction']['shared_state_label']=='N'
    assert c['construction']['identifications']==['l_12 ~ r_11']
    assert c['formal_result']['physical_realization']=='NOT_CLAIMED'
    print('PASS R01 one shared null and operative conditions.')
if __name__=='__main__':
    index()
    native()
    runpy.run_path(str(base/'test168.py'),run_name='__main__')
