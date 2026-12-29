"""Optional source check. Supply the 'native' directory of the r19 snapshot.
Scans active registry edges only. An edge does not supply an operator.
"""
from pathlib import Path
import csv, json, sys

def inspect(root):
    names=('@mote_site','@mote_lattice','@chirality_occupancy_cube','@mote_configuration_space',
           '@mote_occupancy_function','@mote_ensemble')
    with (root/'handles.tsv').open(encoding='utf-8') as f:
        handles={r['handle']:r for r in csv.DictReader(f,delimiter='\t')}
    ids=set()
    results={n:[] for n in names}
    for p in sorted((root/'edges').glob('*.jsonl')):
        with p.open(encoding='utf-8') as stream:
            for line in stream:
                rec=json.loads(line)
                eid=rec['id']
                if eid in ids:raise ValueError('Duplicate edge ID')
                ids.add(eid)
                for n in set((rec['source'],rec['target'])) & set(names):
                    results[n].append((eid,rec['source'],rec['relation'],rec['target']))
    print('handles',len(handles),'active edges',len(ids))
    for n in names:
        h=handles[n]
        obj=json.loads((root/h['file']).read_text(encoding='utf8').splitlines()[int(h['line'])-1])
        assert obj['object']['handle']==n
        incoming=sorted(i for i,a,b,c in results[n] if c==n)
        outgoing=sorted(i for i,a,b,c in results[n] if a==n)
        assert incoming==sorted(obj['incoming']) and outgoing==sorted(obj['outgoing'])
        assert len(incoming)==int(h['incoming_count']) and len(outgoing)==int(h['outgoing_count'])
        if n=='@mote_site':
            assert not incoming and not outgoing and obj['object']['equation'] is None
        print(n,h['file'],h['line'],'in',incoming,'out',outgoing)
        for item in sorted(results[n]):print(' ',*item)
    assert len(handles)==2397 and len(ids)==74191
if __name__=='__main__':
    if sys.flags.optimize:raise RuntimeError('Run without -O')
    inspect(Path(sys.argv[1]))

