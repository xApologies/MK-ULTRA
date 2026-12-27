"""Two source-exact, reversible presentation operations only. Prepared input stays canonical."""
from pathlib import Path
import json,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def transform(s,ch):
    spec=json.loads((ROOT/'build/r08_flow.json').read_bytes())[ch]
    receipts=[]
    for op in spec.get('transforms',[]):
        i=op['id'];start=op['start'];end=op['end']
        assert s.count(start)==1,(ch,start)
        a=s.index(start);b=s.index(end,a)+len(end)
        old=s[a:b]
        assert sha(old)==op['source'],(i,'stale binding')
        if i=='TURN-010':
            assert ch=='C14' and old.count(' A source element exists exactly when')==1
            before,after=old.split(' A source element exists exactly when')
            middle='</p>\n<p style="margin-top:0;break-inside:avoid">A source element exists exactly when'
            new=before.replace('<p>','<p style="margin-bottom:0">',1)+middle+after
            undo=new.replace(middle,' A source element exists exactly when').replace('<p style="margin-bottom:0">','<p>',1)
        elif i=='TURN-015':
            assert ch=='C19'
            ix=old.index('<h2 id="section-34-263">')
            j=old.index('</h2>',ix)+5
            then='<p>Then:</p>\n\n'
            assert old.startswith(then+'<!-- ATLAS-BEGIN AERA-V34-0140 -->')
            art=old[len(then):ix];title=old[ix:j];rest=old[j:]
            assert art.endswith('<!-- ATLAS-END AERA-V34-0140 -->\n') and 'href="#section-34-262"' in art
            assert 'data-math-token="498"' in rest and 'inherited route' in rest and 'common domain' in rest
            new=title+'\n'+then.rstrip()+rest+'\n'+art.rstrip('\n')
            undo=then+new[-len(art):].lstrip('\n')+'\n'+new[:len(title)]+new[len(title)+1+len(then.rstrip()):-len(art)]
        else:raise AssertionError(i)
        assert old==undo and s==s[:a]+undo+s[b:]
        for rx in (r'data-math-token="\d+"',r'data-atlas-id="[^"]+"',r'href="[^"]+"',r'data-occ="[^"]+"'):
            assert re.findall(rx,old)==re.findall(rx,new),(ch,i,rx)
        receipts.append(dict(id=i,original=old,presented=new,restored_sha256=sha(undo),before_sha256=sha(s)))
        s=s[:a]+new+s[b:]
    return s,receipts
