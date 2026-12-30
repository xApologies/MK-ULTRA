"""Cross-check the all-threshold claim from the ordinal case table."""
from pathlib import Path
from collections import defaultdict
from csv import DictReader
base=Path(__file__).resolve().parent
groups=defaultdict(list)
with (base/'pulse.tsv').open() as fp:
    for row in DictReader(fp,delimiter='\t'):
        key=tuple(row[k] for k in ('a1','a2','a3','a4','a1_vs_a3'))
        if row['flippers']=='ABCD':continue   # This cut has S_c < 0
        groups[key].append(row)
assert len(groups)==99
both=only=equal_port=0
for (a1,a2,a3,a4,order),rows in groups.items():
    via=all('B' in r['second_flux_via'] for r in rows)
    unique=all(r['second_flux_via']=='B' for r in rows)
    assert via==(a1!='zero' and a4=='interior')
    assert unique==(via and a3=='zero')
    both+=int(via)
    only+=int(unique)
    for row in rows:
        if '1' not in row['odd_seams'] and '4' not in row['odd_seams']:
            assert row['flippers']=='-'
            if a1==a2 and a3==a4:
                equal_port+=1
                assert row['second_flux_via'] in ('-','BD')
print('Conditional support across every nonnegative threshold:',len(groups),'classes,',both,'via B,',only,'only via B.')
print('Matched slot types and preserved mirror pairs:',equal_port,'unflipped cases. No B-only relay.')
