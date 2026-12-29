"""Run all offline checks with Python assertions on."""
from pathlib import Path
from hashlib import sha256
import csv,sys,runpy
if not __debug__:
    raise RuntimeError("Remove -O or PYTHONOPTIMIZE to run this audit.")
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d))
for line in (d/'fusion.sha256').read_text().splitlines():
    h,k=line.split('  ',1)
    assert sha256((d/k).read_bytes()).hexdigest()==h
source={r['repository_path']:r['file_SHA256'] for r in csv.DictReader((d/'ER105_sources.tsv').open(encoding='utf-8'),delimiter='\t')}
for row in csv.DictReader((d/'records.tsv').open(encoding='utf-8'),delimiter='\t'):
    assert sha256((d/row['file']).read_bytes()).hexdigest()==row['sha256']==source[row['repository_path']]
print('PASS pinned Fusion inputs and all archived record digests match')
for name in ('registered','relations','halfturn','modes','lap','origin'):
    print('\n'+name+'.py')
    runpy.run_path(str(d/(name+'.py')),run_name='__main__')
print('\nER105 verification complete. Conditional checks only. No physical transport selected.')
