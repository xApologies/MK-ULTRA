"""ER200 offline replay. Use python -I -B -X utf8 verify.py. Python standard library."""
import csv,json,sys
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
    rows=list(csv.DictReader((base/'ER200_sources.tsv').open(encoding='utf-8'),delimiter='\t'))
    assert set(int(r['ER200_page']) for r in rows)==set(range(1,13))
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
    for s in (base/'ER200_passages.txt').read_text(encoding='utf-8').split('\n')[2:]:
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
                section=(base/'ER200_passages.txt').read_text(encoding='utf-8').split('SOURCE  '+p+'\n')[1].split('\nSOURCE  ')[0]
                assert section.rstrip('\n')=='\n'.join(f'{i}\t{lines[i-1]}' for i in sorted(spans[p])).rstrip('\n')
        print('PASS Complete materialized sources supplied separately.')






def native():
    import sqlite3
    from itertools import product
    from urllib.parse import unquote
    records=list(csv.DictReader((base/'sql_sources.tsv').open(encoding='utf8'),delimiter='\t'))
    assert [r['series'] for r in records]==['Closure', 'R62', 'R47', 'Resolution', 'R65', 'R66', 'GF', 'R63', 'R61', 'Torus','R43','R45','R46','R68']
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
            if r['series'] in ('R61','R62'):
                q={t[0]:t for t in db.execute('select * from equations')}
                assert q['@eq/fixed_transfer'][2]=='T_e,delta(x)=x+delta b_e'
                assert q['@eq/fixed_transfer'][7]=='White/midpoint working realization.'
                assert q['@eq/color_weights'][2]=='R=1,O=2,Y=3,G=4,B=5,V=6'
                assert q['@eq/color_weights'][4]==q['@eq/domain_color_readout'][4]=='CURRENT_TOY'
                assert q['@eq/domain_color_readout'][2]=='C(D)=trunc((1/N_D) sum_i w(c_i))'
                assert q['@eq/torus_winding'][7]=='Not complete History.'
                print('PASS', r['series'], 'White model, discrete color comparator and winding scope checked separately.')
            if r['series']=='R45':
                clauses=list(db.execute('select * from mask_clauses order by 1'))
                assert [t[1] for t in clauses]==['environment_address','joint_readability','persistent_boundary','projection_admissibility','bandwidth','history','occupancy','invariant_residue']
                assert all(t[3]=='SOURCE_TYPED_CLAUSE' for t in clauses)
                assert 'recursive ordering' in clauses[1][2]
                th={t[0]:t[3] for t in db.execute('select * from theorems')}
                assert th['@thm/r45_address_joint_readout']=='CLOSED_SOURCE_TYPING'
                assert th['@thm/r45_mask_not_numeric']=='CLOSED_FIREWALL'
                assert db.execute("select * from roadblocks").fetchone()[0]=='@open/localization_predicate_evaluator'
                print('PASS R45 eight typed clauses, joint readability type and evaluator status.')
            elif r['series']=='R46':
                rows=list(db.execute('select * from mask_clause_status order by 1'))
                assert [z[2] for z in rows]==['PARTIAL']*4+['STRONG_PARTIAL']*2+['OPEN','STRONG_PARTIAL']
                assert db.execute('select * from roadblocks').fetchone()[0]=='@open/torus_lift_to_network_edge'
                print('PASS R46 source carrier status by clause. No transfer of its values to P1.')
            elif r['series']=='R68':
                q={t[0]:t for t in db.execute('select * from qmos')}
                assert q['@qmo/composite_relational_transport_object'][2]=='CLOSED_STRONG_CANDIDATE'
                status={v[0]:v[1] for v in db.execute('select * from results')}
                assert status['@result/r68_profile_transport']==status['@result/r68_formalism']=='CLOSED'
                assert db.execute('select * from roadblocks').fetchone()[0]=='@roadblock/r68_profile_match'
                print('PASS R68 architecture and profile preservation scope at that revision.')
            elif r['series']=='R43':
                q={x[0]:x for x in db.execute('select * from qmos')}
                th={x[0]:x for x in db.execute('select * from theorems')}
                assert 'selected lift' in q['@r43/horizontal_candidate'][3]
                assert 'evidence' in q['@r43/selection_witness'][3]
                assert q['@open/domain_preference_or_state_instance'][2]=='ROADBLOCK'
                assert th['@thm/r43_resolution_upstairs'][3]=='CLOSED_SOURCE_FIREWALL'
                assert 'unless Resolution changes actual admissibility/information' in th['@thm/r43_resolution_upstairs'][2]
                print('PASS R43 selection witness, horizontal type and conditional Resolution timing verified.')
            elif r['series']=='GF':
                from graph186 import gf
                gf(db)
            elif r['series']=='Torus':
                assert next(z for z in db.execute("select * from qmo_objects") if z[0]=='@model/old360')[3]=='SUPERSEDED_PRIMITIVE_CANDIDATE'
                row,=list(db.execute('select * from supersession'))
                assert row[:3]==('@sup/360_to_t2','@model/old360','@geometry/T2') and row[-1]=='ACTIVE'
                lack={t[0]:t for t in db.execute("select * from open_debt")}
                assert lack['@open/bandwidth_tangent'][3]=='OPEN'
                assert lack['@open/connection_instance'][3]=='BLOCKED'
                print('PASS Torus v6. The local availability rule is open in this source.')
                print('PASS Torus v6. The 360-edge model is superseded as a primitive candidate in this branch.')
            elif r['series']=='R63': 
                assert db.execute("SELECT status FROM qmos WHERE address='@qmo/shared_relational_bandwidth'").fetchone()==('CLOSED_LOCAL',)
                assert db.execute("SELECT status FROM theorems WHERE address='@thm/r63_history'").fetchone()==('CLOSED_LOCAL',)
                assert db.execute("SELECT status FROM branches WHERE address='@branch/rel12_choice'").fetchone()==('EARNED_BRANCH',)
                print('PASS R63. The relation domain remains a branch. History and Bandwidth roles verified.')
            elif r['series']=='Closure':
                items=dict(db.execute('select qmo_id,qmo_address from qmo_objects'))
                r21=db.execute('select * from qmo_objects where qmo_id=21').fetchone()
                assert r21[1]=='@setlift/shared_resolution' and r21[6]=='Seed to byte' and r21[10]=='STRUCTURAL_CLOSED'
                assert 'preserving orientation and History' in r21[9]
                assert db.execute('select * from qmo_equations where qmo_id=21').fetchall()==[(21,16,'primary')]
                assert db.execute('select * from closure_records where closure_id=7').fetchone()[1:5]==(21,'2026-08-30','CLOSED','STRUCTURAL')
                t6=db.execute('select * from tests').fetchall()
                assert any(row[0]==6 and row[1]==r21[1] and row[4]=='PASS' and 'before coarse quotient' in row[3] for row in t6)
                print('PASS Object 21, primary equation E016, orientation test 6 and structural closure record 7.')
                assert items[9]=='@resolution/shared' and items[21]=='@setlift/shared_resolution'
                assert list(db.execute('select * from equations where label="E016"'))[0][2]=='Λ_R(a,b)=(a,b,R[a,b],R[b,a])'
                links=list(db.execute('select * from dependencies where dependency_id between 12 and 15 order by dependency_id'))
                assert [row[1:4] for row in links]==[(20,'maps',14),(20,'produces',15),(21,'depends_on',9),(21,'produces',15)]
                levels=dict(db.execute('select closure_id,closure_level from closure_records where verdict="CLOSED"'))
                assert levels[6]=='COMBINATORIAL_GEOMETRIC' and all(levels[i]=='STRUCTURAL' for i in [3,4,7,12,15])
                print('PASS Closure. E016, dependency 14, the separate lift outputs and structural closure records verified.')
                laws={r[1]:r[2] for r in db.execute('select * from equations')}
                links=list(db.execute("select * from dependencies where dependency_id between 20 and 22 order by dependency_id"))
                assert [r[1:4] for r in links]==[(6,'conditions',26),(4,'conditions',26),(25,'is_event_class_of',26)]
                assert [r[-1] for r in links]==['History-extension admissibility.','Maintained domain.','Nonfactorized support.']
                assert links[-1][4:6]==('CURRENT_CANDIDATE','ACTIVE')
                print("PASS Dependencies 20 to 22. Joint event is a candidate class of the update.")
                assert items[14]=='@chirality/seed' and items[19]=='@torus/seed'
                assert laws['E013']=='T²=S¹_A×S¹_B'
                assert laws['E014']=='Q_3=Q_2 □ K_2' and laws['E015']=='o~(v,ε)=o(v)⊕ε'
                assert db.execute('select * from qmo_objects where qmo_id=19').fetchone()[4]=='SOURCE_CANDIDATE'
                print('PASS E013–E016. Candidate torus, complementary cube, and distinct ordered profile lift.')
                assert items[9]=='@resolution/shared' and laws['E008']=='𝓡_0 = C × C'
                r4=db.execute('select * from closure_records where closure_id=4').fetchone()
                assert r4[3:5]==('CLOSED','STRUCTURAL') and '36 ordered profiles' in r4[5]
                print('PASS Ordered Resolution profiles are structurally closed in the later ledger.')
                assert laws['E019']=='Γ_C(s)=(γ_1(s),...,γ_k(s))'
                assert 'cardinality of inequivalent available classes' in laws['E021']
                r9=db.execute("select * from closure_records where closure_id=9").fetchone()
                assert r9[1]==25 and r9[3]=='CLOSED' and 'Concrete event selection belongs to update context' in r9[7]
                print('PASS SQL E019 and E021. Record 9 closes joint path typing and leaves selection to the update context.')
                assert laws['E020']=='Avail(Ξ_n)={a∈Cand(Ξ_n): H_n⋆a∈R_Bn}'
                assert laws['E022']=='Ξ_(n+1)=R_c∘ReResolve∘Transport_a(Ξ_n)'
                assert laws['E023']=='H_(n+1)=H_n⋆a_n' and laws['E025']=='∇_B:𝓗_B→𝓗_B'
                print('PASS Closure ledger availability, update, append and connection at SQL E020, E022, E023 and E025.')
                o=db.execute("select * from qmo_objects where qmo_id=25").fetchone()
                assert o[1]=='@joint_event' and o[6]=='Connected support region' and 'Non-factorized' in o[8]
                assert r9[4]=='SEMANTIC' and r9[5].startswith('Joint event is a nonfactorized')
                assert [row[4] for row in db.execute('select * from tests') if row[0]==7]==['PASS']
                print('PASS Joint path. Semantic closure record 9 and no forced serialization test 7.')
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
                bykey={row[0]:row for row in db.execute('select * from objects')}
                assert bykey['@object/chirality_seed'][3]=='CURRENT'
                assert bykey['@object/seed_torus'][3]=='STRONG_CANDIDATE'
                assert bykey['@object/recursive_closure'][-1]=='Specific tile law not supplied.'
                assert rec[1][1:5]==('@object/chirality_tile','COMPOSES','@object/chirality_seed','CURRENT')
                assert rec[32][1:5]==('@object/chirality_seed','HAS_CONFIGURATION_SPACE','@object/seed_torus','STRONG_CANDIDATE')
                assert rec[16][1:4]==('@eq/torus_update','CHANGES','@object/relationship')
                assert rec[35][2]=='PRECEDES_READOUT_AS'
                print('PASS R62 relations 1, 16, 32, 35. The joint phase model is a candidate and no specific tile closure is supplied by the recursive closure entry.')
                assert bykey['@object/joint_update_event'][3]=='OPEN_TYPE'
                assert rec[38][1:5]==('@object/joint_update_event','ADDRESSES','@open/joint_event_closure','OPEN')
                eqn={row[0]:row for row in db.execute('select * from equations')}
                assert eqn['@eq/joint_update_path'][4]=='OPEN_CANDIDATE'
                debt={row[0]:row for row in db.execute('select * from open_debt')}
                assert eqn['@eq/torus_seed_space'][4]=='STRONG_CANDIDATE' and eqn['@eq/torus_seed_space'][-1]=='Local only.'
                assert eqn['@eq/seed_torus_path'][2:5]==('gamma_seed:[0,1]->T2','Joint two-tile History path.','CANDIDATE')
                assert eqn['@eq/torus_update'][-1]=='Selector open.'
                assert debt['@open/torus_path_selector'][3:6]==('Determine direction, reach, speed, primitive/composed status, and coupled tile flow.','ACTIVE','@open/bandwidth_semantics')
                print('PASS R62. Local torus, candidate joint seed path and active primitive/composed question.')
                assert debt['@open/joint_event_closure'][4:6]==('OPEN','@open/simultaneous_update_semantics')
                assert debt['@open/simultaneous_update_semantics'][4:6]==('OPEN','@open/tile_coupling_law')
                print('PASS R62. Joint closure, simultaneous semantics and coupling dependencies verified.')
                assert debt['@open/tile_coupling_law'][3:6]==('Determine what one tile update forces on a related tile.','ACTIVE','@open/native_multiscale_update_law')
                print('PASS Coupling-law dependency is active in the R62 record.')
                assert rec[14][-1]=='Exact map open.'
                print('PASS R62. The local tile has current status. The color domain is CURRENT_TOY, the density association remains partial and the phase is a candidate.')
            elif r['series']=='R65':
                q={z[0]:z[2] for z in db.execute('select * from qmos')}
                assert q['@qmo/triangle_resolution_presheaf']=='CLOSED_LOCAL'
                assert q['@qmo/triangle_resolution_sheaf']=='CONDITIONAL'
                assert q['@qmo/rainbow_section_transport']=='CLOSED_CANDIDATE'
                assert q['@qmo/bandwidth_admissible_subpresheaf']=='CLOSED_CANDIDATE'
                print('PASS R65 QMO. Compatible restrictions, conditional gluing and candidate Bandwidth and Road morphisms.')
            elif r['series']=='R66':
                assert any(z[0]=='@revision/r65_sheaf' and 'boundary' in z[2] for z in db.execute('select * from revisions'))
                q={z[0]:z[2] for z in db.execute('select * from qmos')}
                r66={z[0]:z[2] for z in db.execute('select * from results')}
                assert r66['@result/r66_r65_correction']=='CLOSED_CORRECTION'
                assert q['@qmo/cellular_resolution_section']=='STRONG_CANDIDATE'
                assert q['@qmo/rainbow_cellular_transport']=='STRONG_CANDIDATE'
                print('PASS R66 QMO and the correction on boundary versus interior coverage.')
            elif r['series']=='Resolution':
                dep=next(z for z in db.execute('select * from dependencies') if z[0]==2)
                assert dep[1:5]==(1,17,'preserves','CURRENT')
                assert 'upstream' in dep[5]
                assert db.execute('select count(*) from qmo_objects').fetchone()[0]>=16
                eq={z[1]:z for z in db.execute('select * from equations')}
                assert '⇏' in eq['EQ-R05'][2] and eq['EQ-R05'][4:] == ('ACTIVE','CURRENT')
                assert eq['EQ-R07'][4:]==('CANDIDATE','CANDIDATE')
                assert eq['EQ-R08'][4]==eq['EQ-R09'][4]=='OPEN'
                questions={r[0]:r for r in db.execute('select * from open_questions')}
                assert all(questions[i][4]=='OPEN' for i in [1,2,4])
                tests={r[0]:r for r in db.execute('select * from closure_tests')}
                assert [tests[i][4] for i in range(1,6)]==['ACTIVE']*3+['OPEN']*2
                print('PASS Resolution ledger. Equality of readouts does not prove identity. Selection is separate. Scale consistency and coupling remain open in this source.')
            elif r['series']=='R61':
                assert db.execute('select count(*) from relations').fetchone()[0]>=20
            else:
                stages=list(db.execute('select * from bridge_steps order by 1'))
                assert [s[3].split('/')[-1] for s in stages]==['chart_lift_realization','bandwidth_pullback','portal_generator','portal_admissibility','path_category']
                assert 'choose/identify operative lift' in stages[2][2]
                assert all(i[3]==j[1] for i,j in zip(stages,stages[1:]))
                q={t[0]:t for t in db.execute('select * from qmos')}
                assert len(q)==10 and db.execute('select count(*) from edges').fetchone()[0]==9
                assert 'concrete formula not supplied' in q['@r47/continuation_operator'][3]
                assert 'concrete local portal action not supplied' in q['@r47/inheritance_morphism'][3]
                assert 'selected Bandwidth-available horizontal lift' in q['@r47/portal_generator'][3]
                assert 'distinguishing same-endpoint transactions' in q['@r47/portal_generator'][3]
                assert 'source/target are sufficiently distinguishable' in q['@r47/portal_admissibility'][3]
                th={t[0]:t[3] for t in db.execute('select * from theorems')}
                assert th['@thm/r47_carrier']=='CLOSED_TYPE_BRIDGE'
                assert th['@thm/r47_edge_token']=='CLOSED_SOURCE_ALIGNED'
                assert th['@thm/r47_local_mask']=='CLOSED_DERIVED'
                print('PASS R47 carrier uses a selected lift. Token and admissibility scopes checked.')
                assert 'id_p,x,ell,y,h_p' in q['@r47/portal_generator'][3]
                assert 'target equals selected transport output' in q['@r47/portal_admissibility'][3]
                assert 'recursive closure exists' in q['@r47/portal_admissibility'][3]
                assert 'Objects=resolved states' in q['@r47/path_category'][3]
                assert 'U_b,x_b' in q['@r47/chart_lift_realization'][3]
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
    from tile_records186 import check
    check(base/'data/genesis_chirality_recovery.sqlite',base/'data/S21398',base/'data/S23519')
    from test199 import check as run
    run()
    from test200 import check as nextchecks
    nextchecks()
