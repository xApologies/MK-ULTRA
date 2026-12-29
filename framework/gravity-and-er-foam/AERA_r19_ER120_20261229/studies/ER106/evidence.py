"""Verify the pinned records. Read only. The API server is never executed."""
from contextlib import redirect_stdout
from pathlib import Path
import csv,hashlib,runpy,sqlite3,io,json
from collections import Counter
from itertools import product
from pushout import SEAMS,mirror
from itinerary import PORTS
D=Path(__file__).resolve().parent
F=D/'fusion'
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def load_inputs():
    for line in (D/'fusion.sha256').read_text().splitlines():
        h,name=line.split('  ',1)
        assert digest(D/name)==h
    sources={r['repository_path']:r['file_SHA256'] for r in csv.DictReader((D/'ER106_sources.tsv').open(),delimiter='\t')}
    paths={}
    for row in csv.DictReader((D/'records.tsv').open(),delimiter='\t'):
        p=D/row['file']
        assert digest(p)==row['sha256']==sources[row['repository_path']]
        paths[row['key']]=p
    print('PASS',len(paths),'indexed source records and all Fusion file digests')
    return paths
def replay():
    env={}
    for n in (7,8,9,10):
        run=next(F.glob(f'R{n:02d}_*VERIFIER.py'))
        capture=io.StringIO()
        with redirect_stdout(capture):
            env[n]=runpy.run_path(str(run))
        if n>=8:assert capture.getvalue()==(run.with_name(run.stem+'_RESULT.txt')).read_text()
    print('PASS original R07 through R10 scripts, complete R08 through R10 transcript matches')
    m,g=env[7],env[10]
    assert len(m['Q'])==7 and m['M_Q'](m['q'])==m['q']
    for side,r,c in m['A']+m['B']:
        assert m['M_raw']((side,r,c))[1:]==mirror((r,c))
    labels=dict(zip(('q11','q12','q22','q21'),'ABCD'))
    order={eid:{labels[a]+str(i),labels[b]+str(j)} for eid,a,i,b,j in g['ep']}
    for k,e in enumerate(['p1','p4','p2','p3']):
        expected={name+str(addr[0]) for name,addr in SEAMS[k]}
        assert order[e]==expected==set(PORTS[2*k:2*k+2])
    assert len(g['cp'])==12
    print('PASS original R07 mirror and R10 incidence register agree with independent representations')
    a=env[9]
    # Structural and History projections of hypothetical words only.
    r1,r2=(('B0->'+u,u+'->B1','B1->C1') for u in ('B10','B01'))
    bc=a['FusionRecord']('Q_BC',('B','C'),'p4',('R','L'),-1,0,2)
    x=a['Augmented'](bc,('incoming A0->B0',))
    y,z=[a['transport_prov'](x,r) for r in (r1,r2)]
    assert y.F is z.F is x.F and y.history==x.history+r1 and z.history==x.history+r2
    assert [a['read_'+k](y)==a['read_'+k](z) for k in ('R0','R1','R2','R3','RH')]==[True]*4+[False]
    print('PASS R09 provenance applied to two trial words, equal structural readings and distinct Histories')
def archives(p):
    w=json.loads(p['T6'].read_text())
    assert w['input_B']['matrix']==[['N','E'],['E','N']]
    assert w['input_A']['matrix']==[['E','N'],['N','E']]
    assert w['construction']['empty_set_mutated'] is False
    db=sqlite3.connect(p['S21981'].as_uri()+'?mode=ro&immutable=1',uri=True)
    try:
        db.execute('PRAGMA query_only=ON')
        assert db.execute('PRAGMA integrity_check').fetchone()==('ok',)
        names={r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        assert names=={'metadata','qmos','edges','watcher_criteria','theorems','roadblocks'}
        criteria=list(db.execute("SELECT * FROM watcher_criteria ORDER BY priority"))
        assert [r[0] for r in criteria]==list(range(1,7))
        assert [r[1] for r in criteria]==['ancestry','chirality','invariant','typing','operative_admissibility','minimal_extra_structure']
        assert db.execute("SELECT COUNT(*) FROM theorems").fetchone()==(5,)
        assert [r[0] for r in db.execute("SELECT * FROM roadblocks")]==['@open/domain_preference_or_state_instance']
    finally:db.close()
    print('PASS R43 database integrity, six criteria, five theorems, one unsolved instance request')
    trial=p['S21816'].read_text()
    assert '{2: 2880}' in trial and 'Representative nontrivial cases:\n\n[]' in trial
    assert 'can discriminate' in trial
    assert 'failed in 2,880 tests' in p['S21823'].read_text()
    assert '20/20 forks become distinguishable' in p['S21820'].read_text()
    print('PASS R32 tally disagrees with its positive claim, later summary confirms failed separation')
    with p['S10931'].open() as f:rows=list(csv.DictReader(f))
    assert len(rows)==8
    assert [(r['environment'],r['formal_LiftSet_size'],r['operative_LiftSet_B_size']) for r in rows if r['arrow']=='+corridor_memory']==[('fresh','1','0'),('conditioned','1','1')]
    with p['S10684'].open() as f:rows=list(csv.DictReader(f))
    assert len(rows)==296 and all('UNRESOLVED' in r['invariant_residue'] and 'not instantiated' in r['closure_target'] and r['full_portal_transaction_success']=='BLOCKED_BY_UNRESOLVED_REQUIRED_FIELDS' for r in rows)
    print('PASS E032 contextual reveal and all 296 E012 audit rows checked in their own domains')
if __name__=='__main__':
    p=load_inputs()
    replay()
    archives(p)
