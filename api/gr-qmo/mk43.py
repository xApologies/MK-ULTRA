#!/usr/bin/env python3
"""Local query surface for the complete active GR/QMO. No network access."""
from pathlib import Path
import argparse,json,sqlite3,sys
sys.dont_write_bytecode=True
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parent

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    sub.add_parser('status');sub.add_parser('verify')
    obj=sub.add_parser('object');obj.add_argument('handle');obj.add_argument('--limit',type=int,default=64)
    find=sub.add_parser('find');find.add_argument('text');find.add_argument('--limit',type=int,default=30)
    from tools.uv_horizon import RECORDS
    audit=sub.add_parser('audit',help='Read one distinct gravity decision or supporting record')
    audit.add_argument('layer',choices=('inherited',)+RECORDS)
    audit.add_argument('--item',type=int,choices=range(1,36))
    sub.add_parser('unresolved',help='Scoped references without unconditional aliases')
    sub.add_parser('demo')
    args=parser.parse_args()
    if args.command=='verify':
        from tools.integrity import verify
        result=verify(ROOT);print(json.dumps(result,indent=2));return 0 if result['ok'] else 1
    if args.command=='demo':
        from examples.evaluated_handoff import main as run
        run();return 0
    con=sqlite3.connect((ROOT/'registry/GR_QMO.sqlite').as_uri()+'?mode=ro',uri=True);con.row_factory=sqlite3.Row
    if args.command=='status':
        result={'entrypoints':json.loads((ROOT/'registry/ENTRYPOINTS.json').read_text(encoding='utf8')),
          'registry':{row['key']:json.loads(row['value']) for row in con.execute('SELECT * FROM meta')},
          'active_checkpoints':[dict(r) for r in con.execute("SELECT id,activation,scope FROM checkpoints WHERE activation='active'")],
          'historical_installation_results':{'status':'inherited assessment; not a freshly executed maintenance receipt','source':'results/INSTALLATION_VALIDATION.json','record':json.loads((ROOT/'results/INSTALLATION_VALIDATION.json').read_text(encoding='utf8')) if (ROOT/'results/INSTALLATION_VALIDATION.json').exists() else None}}
    elif args.command=='audit':
        if args.layer=='inherited':
            result=json.loads((ROOT/'registry/GRAVITY_AUDIT_INHERITED.json').read_bytes())
        else:
            result=json.loads(con.execute('SELECT record_json FROM gravity_audit_records WHERE id=?',(args.layer,)).fetchone()[0])
        if args.item is not None:
            matches=[r for r in result.get('items',[]) if r['item']==args.item]
            if len(matches)!=1: parser.error('No such item in this record')
            result={k:result[k] for k in ('id','date','scope','source','section') if k in result}
            result['item']=matches[0]
    elif args.command=='unresolved':
        result={r[0]:json.loads(r[1]) for r in con.execute('SELECT * FROM unresolved_references ORDER BY handle')}
    elif args.command=='find':
        term='%'+args.text+'%';limit=max(1,min(args.limit,200))
        result=[dict(r) for r in con.execute('SELECT handle,kind,title,status,source FROM objects WHERE handle LIKE ? OR title LIKE ? ORDER BY handle LIMIT ?',(term,term,limit))]
    else:
        row=con.execute('SELECT * FROM objects WHERE handle=?',(args.handle,)).fetchone()
        if not row:
            ref=con.execute('SELECT disposition_json FROM unresolved_references WHERE handle=?',(args.handle,)).fetchone()
            if ref:
                print(json.dumps({'unresolved_reference':args.handle,'disposition':json.loads(ref[0])},indent=2))
                return 2
            print(json.dumps({'error':'unknown handle','handle':args.handle}));return 2
        result=dict(row); result['hypotheses']=json.loads(result['hypotheses']);limit=max(1,min(args.limit,200))
        result['outgoing']=[dict(r) for r in con.execute('SELECT id,relation,target,origin,metadata FROM edges WHERE source=? ORDER BY origin,relation,target LIMIT ?',(args.handle,limit))]
        result['incoming']=[dict(r) for r in con.execute('SELECT id,source,relation,origin,metadata FROM edges WHERE target=? ORDER BY origin,relation,source LIMIT ?',(args.handle,limit))]
        for edge in result['outgoing']+result['incoming']:
            edge['metadata']=json.loads(edge['metadata'])
            edge['conditions']=edge['metadata'].get('conditions')
            edge['condition_record_status']='explicitly recorded' if edge['conditions'] is not None else 'not separately recorded; do not infer unconditional validity'
        amendment=con.execute('SELECT correction_id,definition_json FROM revision_definitions WHERE handle=?',(args.handle,)).fetchone()
        result['revision_definition']=None if amendment is None else {'correction_id':amendment['correction_id'],'definition':json.loads(amendment['definition_json'])}
        result['authority']={r['key']:json.loads(r['value']) for r in con.execute("SELECT key,value FROM meta WHERE key IN ('maintenance_revision','canonical_sha256','current_definition_index_sha256')")}
        result['source_locations']=[dict(r) for r in con.execute('SELECT source,line FROM occurrences WHERE handle=? ORDER BY line LIMIT ?',(args.handle,limit))]
        if args.handle=='@native_uv_completion':
            result['proof_supersessions']=[dict(r) for r in con.execute('SELECT * FROM proof_supersessions WHERE source=?',(args.handle,))]
            result['restricted_references']={r[0]:json.loads(r[1]) for r in con.execute('SELECT * FROM unresolved_references')}
        result['truncation_limit']=limit
    print(json.dumps(result,indent=2,ensure_ascii=False));con.close();return 0
if __name__=='__main__':raise SystemExit(main())
