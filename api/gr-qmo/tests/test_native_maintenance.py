"""Native registry persistence, query and rebuild checks; no new physics claims."""
from pathlib import Path
import argparse
import hashlib
import json
import sqlite3
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.rebuild_registry import build, verify_reviewed_edge_update, portable_evidence
from tools.integrity import verify, manifest_key


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(4*1024*1024), b''):
            h.update(block)
    return h.hexdigest()


def read_database(path):
    c = sqlite3.connect(path.resolve().as_uri()+'?mode=ro', uri=True)
    c.row_factory = sqlite3.Row
    tables = {r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    result = {}
    for table, order in [('objects','handle'),('edges','id'),('occurrences','handle,source,line'),('checkpoints','id'),('meta','key'),('revision_definitions','handle')]:
        rows = [dict(r) for r in c.execute(f'SELECT * FROM {table} ORDER BY {order}')] if table in tables else []
        for row in rows:
            for key in ('hypotheses','metadata','definition_json'):
                if key in row and isinstance(row[key],str):row[key]=json.loads(row[key])
        result[table]=rows
    c.close()
    return result


def run(previous_database, output):
    checks=[]
    def check(name, condition, detail=None):
        checks.append({'name':name,'passed':bool(condition),'detail':detail})
        if not condition:raise AssertionError(name)
    paths=[ROOT/'registry/GR_QMO.sqlite',ROOT/'registry/CURRENT_DEFINITION_INDEX.json',ROOT/'api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md',previous_database]
    initial={str(p):digest(p) for p in paths}
    reruns=output.resolve().parent/'verification_builds';reruns.mkdir(exist_ok=True)
    scratch=Path(tempfile.mkdtemp(prefix='native-maintenance-',dir=reruns))
    clean=scratch/'clean.sqlite';updated=scratch/'updated-from-previous.sqlite'
    build(clean)
    build(updated,update_from=previous_database)
    installed=read_database(ROOT/'registry/GR_QMO.sqlite')
    clean_data=read_database(clean);updated_data=read_database(updated)
    previous=read_database(previous_database)
    for table in installed:
        check('clean_build_'+table,clean_data[table]==installed[table])
        check('update_from_previous_'+table,updated_data[table]==installed[table])
    from tools.uv_horizon import RESTORED
    old_objects={r['handle']:r for r in previous['objects']}
    new_objects={r['handle']:r for r in installed['objects']}
    check('all_2397_persistent_object_identities_preserved',len(old_objects)==2397 and
          set(new_objects)-set(old_objects)==RESTORED and all(new_objects.get(k)==val for k,val in old_objects.items()))
    def edge_tuple(row):
        return (row['id'], row['source'], row['relation'], row['target'], row['origin'], json.dumps(row['metadata'],ensure_ascii=False))
    approved_edge_ids=verify_reviewed_edge_update(previous_database,
        [edge_tuple(r) for r in previous['edges']], [edge_tuple(r) for r in installed['edges']])
    review=json.loads((ROOT/'registry/REVIEWED_EDGE_CHANGES.json').read_text(encoding='utf-8-sig'))
    expected_ids={r['edge_id'] for r in review['record_changes']}
    retired_now={r['edge_id'] for r in review['record_changes'] if r['after'] is None}
    check('exact_source_reviewed_record_delta_unaffected_ids_preserved',
        len(installed['edges'])==review['expected_active_edges']
        and len(previous['edges'])-len(retired_now)+sum(r['before'] is None for r in review['record_changes'])==len(installed['edges'])
        and set(approved_edge_ids)==expected_ids,
        {'reviewed_edge_ids':approved_edge_ids,'retired_this_revision':sorted(retired_now)})
    check('previously_retired6918_stays_retired',
        6918 not in {r['id'] for r in installed['edges']}
        and 6918 in review['retired_ids_cumulative'])
    previous_review=json.loads(previous_database.with_name('REVIEWED_EDGE_CHANGES.json').read_text(encoding='utf-8-sig'))
    check('exact_previous_review_source_digest',digest(previous_database.with_name('REVIEWED_EDGE_CHANGES.json'))=='c81fdaf79b369c7c77858c05e90bee148fa159eb8555d85c22ff8e29a18321c7')
    check('previous_complete_review_preserved_after_path_relocation',review.get('previous_review')==portable_evidence(previous_review))
    previous_edges={r['id']:r for r in previous['edges']}
    installed_edges={r['id']:r for r in installed['edges']}
    prior_corrected_ids=set(previous_review['cumulative_direction_corrections'])
    prior_route_ids={21103,21176,74328,74403}
    check('all_previous_direction_repairs_and_four_catalogue_routes_unchanged',
        all(installed_edges.get(i)==portable_evidence(previous_edges[i]) for i in prior_corrected_ids|prior_route_ids))
    check('all_previous_retirements_remain_retired',
        set(previous_review['retired_ids_cumulative'])<=set(review['retired_ids_cumulative'])
        and not set(previous_review['retired_ids_cumulative'])&set(installed_edges))
    closure_pairs=[(13,2107,'@admissibility'),(262,2142,'@continuity_conservation'),
        (130,2127,'@chirality'),(890,2246,'@persistent_topology'),(1104,2283,'@time_shell')]
    closure_query=json.loads(subprocess.run([sys.executable,'-B',str(ROOT/'mk43.py'),'object','@native_constraint_closure','--limit','200'],cwd=ROOT,text=True,encoding='utf8',capture_output=True,check=True).stdout)
    for direct,inverse,dependency in closure_pairs:
        check('normal_query_constraint_closure_pair_'+str(direct),
            any(e['relation']=='FORMALLY_DEPENDS_ON' and e['target']==dependency for e in closure_query['outgoing'])
            and any(e['relation']=='FORMALLY_SUPPORTS' and e['source']==dependency for e in closure_query['incoming']))
    check('all_14_checkpoint_records_preserved',installed['checkpoints']==previous['checkpoints'])
    health=verify(ROOT,manifest=False)
    check('complete_maintained_integrity',health['ok'],health)
    index=json.loads((ROOT/'registry/CURRENT_DEFINITION_INDEX.json').read_text(encoding='utf-8-sig'))
    native={r['handle']:r for r in installed['objects']}
    query_receipts=[]
    for revision in index['revision_definitions']:
        h=revision['handle']
        completed=subprocess.run([sys.executable,'-B',str(ROOT/'mk43.py'),'object',h,'--limit','200'],cwd=ROOT,text=True,encoding='utf8',capture_output=True,check=True)
        result=json.loads(completed.stdout)
        check('normal_query_actual_object_'+h,all(result[k]==native[h][k] for k in native[h]))
        expected=revision['definition_json'];expected=json.loads(expected) if isinstance(expected,str) else expected
        check('normal_query_native_definition_'+h,result['revision_definition']=={'correction_id':revision['correction_id'],'definition':expected})
        check('normal_query_current_canonical_hash_'+h,result['authority']['canonical_sha256']==index['canonical_sha256'])
        query_receipts.append({'handle':h,'query_output':result})
    integration='@integration_genesis_gr_time_shell'
    result=json.loads(subprocess.run([sys.executable,'-B',str(ROOT/'mk43.py'),'object',integration,'--limit','200'],cwd=ROOT,text=True,encoding='utf8',capture_output=True,check=True).stdout)
    integration_edges=[e for e in result['outgoing']+result['incoming'] if e['origin']=='GR_QMO_INTEGRATION']
    check('normal_query_exposes_declared_integration_conditions',bool(integration_edges) and all(e['conditions']==e['metadata']['conditions'] and e['conditions'] for e in integration_edges))
    check('manifest_windows_separator_alias_only',manifest_key('././api\\Name.MD')=='api/Name.MD')
    try:build(clean)
    except FileExistsError:check('existing_output_not_silently_overwritten',True)
    else:check('existing_output_not_silently_overwritten',False)
    check('input_registry_canonical_index_and_previous_snapshot_unchanged',all(digest(Path(p))==h for p,h in initial.items()))
    changed=[r['handle'] for r in installed['objects'] if r != old_objects.get(r['handle'])]
    receipt={'all_passed':all(c['passed'] for c in checks),'named_checks':len(checks),'scope':'Fresh native record persistence, clean rebuild, update from preserved checkpoint and normal query execution. No new mathematical theorem or physical-instance demonstration.','checks':checks,'changed_object_handles':changed,'source_hashes':initial,'scratch_databases':{'clean':str(clean),'updated':str(updated)},'actual_query_receipts':query_receipts}
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'all_passed':receipt['all_passed'],'named_checks':len(checks),'changed_objects':len(changed),'output':str(output)}))


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--previous-database',type=Path,required=True);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();run(args.previous_database,args.output)
