"""ER151 offline replay. Use python -I -B -X utf8 verify.py. Python standard library."""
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
    rows=list(csv.DictReader((base/'ER151_sources.tsv').open(encoding='utf-8'),delimiter='\t'))
    assert set(int(r['ER151_page']) for r in rows)==set(range(1,13))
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
    for s in (base/'ER151_passages.txt').read_text(encoding='utf-8').split('\n')[2:]:
        if not s:continue
        if s.startswith('SOURCE  '):p=s[8:];spans[p]=set()
        else:
            number,content=s.split('\t',1)
            assert int(number) not in spans[p]
            spans[p].add(int(number))
    assert spans==wanted
    print('PASS',len(rows),'references across 12 pages,',len(full),'complete originals,',sum(map(len,spans.values())),'indexed lines from',len(spans),'excerpt sources.')
    if len(sys.argv)==2:
        checkout=Path(sys.argv[1])
        for p in sorted(included):
            b=(checkout/p).read_bytes()
            assert all(r['file_SHA256']==sha(b) for r in rows if r['repository_path']==p)
            assert sha1(b'blob %d\0'%len(b)+b).hexdigest()==blobs[p]
            if p in spans:
                lines=b.decode('utf-8').replace('\r\n','\n').split('\n')
                section=(base/'ER151_passages.txt').read_text(encoding='utf-8').split('SOURCE  '+p+'\n')[1].split('\nSOURCE  ')[0]
                assert section.rstrip('\n')=='\n'.join(f'{i}\t{lines[i-1]}' for i in sorted(spans[p])).rstrip('\n')
        print('PASS Complete materialized sources supplied separately.')






def native():
    import sqlite3
    from itertools import product
    from urllib.parse import unquote
    records=list(csv.DictReader((base/'sql_sources.tsv').open(encoding='utf8'),delimiter='\t'))
    assert [r['series'] for r in records]==['Closure','Torus','R43','R47']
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
            elif r['series']=='Torus':
                logs=dict(db.execute('select sequence_no,result from chronology'))
                assert logs[29]=='20 irreducible two-class forks'
                assert logs[32]=='Scalar coupled context failed'
                assert logs[34]=='Resolution-History network distinguishes 20/20'
                failures=dict(db.execute('select qmo_address,statement from failures'))
                assert failures['@fail/R32']=='Scalar gradient failed in 2,880 coupled cases.'
                cells=[json.loads(row[0]) for row in db.execute("select payload_json from qmo_objects where type='resolution_cell'")]
                assert len(cells)==36 and {tuple(d[k] for k in ('left','right')) for d in cells}==set(product('ROYGBV',repeat=2))
                assert all(set(c)=={'left','right'} for c in cells)
                print('PASS Torus. R29 two-class forks, R32 retained failure in 2880 cases, R34 discrimination in 20/20 and all 36 ordered cell payloads.')
            elif r['series']=='R43':
                gates=list(db.execute('select * from watcher_criteria order by 1'))
                assert [g[1] for g in gates]==['ancestry','chirality','invariant','typing','operative_admissibility','minimal_extra_structure']
            else:
                stages=list(db.execute('select * from bridge_steps order by 1'))
                assert [s[3].split('/')[-1] for s in stages]==['chart_lift_realization','bandwidth_pullback','portal_generator','portal_admissibility','path_category']
                assert 'choose/identify operative lift' in stages[2][2]
                assert all(i[3]==j[1] for i,j in zip(stages,stages[1:]))
        finally:db.close()
    print('PASS R43 and R47. Six criteria, five bridge steps. Lift identification precedes the transaction check.')
    def qmo(glob):
        f,=(base/'qmo').glob(glob)
        return f.read_text(encoding='utf-8')
    c=load('records/contact.json')
    assert set(c['operative_layer'])=={'bandwidth_condition','resolution_role'}
    assert c['construction']['shared_state_label']=='N'
    assert c['construction']['identifications']==['l_12 ~ r_11']
    assert c['formal_result']['physical_realization']=='NOT_CLAIMED'
    assert r'\pi(\Delta_L\cup\Delta_R)' in qmo('R01_DERIVATION*')
    r32=qmo('*CONTEXT_R32*')
    assert '{2: 2880}' in r32 and 'can discriminate candidate classes in some configurations' in r32
    assert 'scalar shared-boundary context failed in 2,880 tests' in qmo('CANONICAL_FULL*')
    assert 'R_ij = (basin_i, basin_j, H_ij, provenance_ij)' in qmo('*NETWORK_R34*')
    assert 'a,b,R[a,b],R[b,a]' in qmo('08_CHROMATIC*')
    assert '144 oriented local adjacency edges' in qmo('R37_T2*')
    assert 'p=(id_p,x,ell,y,h_p)' in qmo('R47_TORUS*')
    print('PASS R01 diagonal quotient, R32 table/prose conflict and later record, R34 edge, ordered lift, R37 directions and R47 carrier.')
if __name__=='__main__':
    if len(sys.argv)>2:raise SystemExit('usage: verify.py [materialized source root]')
    index()
    native()
    for name in ('geometry151','forks151','anchors151','records151','slots151','history151'):
        old=sys.argv[:]
        try:
            sys.argv=[name]
            runpy.run_path(str(base/(name+'.py')),run_name='__main__')
        finally:sys.argv=old
    print('PASS ER151. These checks do not assert an active P1 boundary or realized portal.')

