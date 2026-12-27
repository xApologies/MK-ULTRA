"""Read real link boxes from isolated units while their private locators still exist."""
from checks import *
import csv,os,gzip,concurrent.futures,shutil
sys.path.insert(0,str(B.parent/'r05-working/deps05'))
import pymupdf as pdf
def csvin(path):
    with Path(path).open('r',encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def csvout(path,rows,keys=()):
    rows=list(rows);keys=keys or list(rows[0])
    with Path(path).open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
def archive(path,d):
    path.write_bytes(gzip.compress(json.dumps(d,separators=(',',':'),ensure_ascii=False).encode(),compresslevel=5,mtime=0))
def fetch(version):return json.loads(gzip.decompress((A/(version+'_boundaries.json.gz')).read_bytes()))
def lead(b,t):
    return (t['kind']=='D' and b['kind']=='P' and bool(b['tail']) and not re.search(r'[.?!◻)”]$',b['tail']))
def classify(b,t):
    if b['kind']=='F' and t['kind']=='C':return 'image-caption'
    if b['kind'].startswith('H'):return 'heading'
    if b['strong']:return 'bold-label'
    if b['kind']=='K':return 'notation-forward'
    if b['kind']=='D' and t['kind']=='P' and re.match(r'(where\b|and\b|such that\b|does not\b|is valid\.|hence\b|which\b)',t['preview']):return 'display-continuation'
    if lead(b,t):return 'dependent-lead'
    if t['kind']=='D':return 'other-display'
    if t['kind']=='F':return 'artwork'
    if t['kind'].startswith('H'):return 'new-section'
    return 'paragraph'
def descriptors(g):
    path=F/'volumes'/g
    q=read(path/'receipt.json')
    assert sha(E/'output/volumes'/(g+'.pdf'))==q['pdf_sha256']
    for i,ch in enumerate(q['chapter_render_receipts']):
        u=path/f'unit-{i:03d}'
        assert sha(u/'reader.pdf')==ch['pdf_sha256']
        yield dict(group=g,id=ch['chapter'],unit=i,pages=ch['pages'],unit_sha256=ch['pdf_sha256'],metrics_sha256=sha(u/'metrics.json'),volume_sha256=q['pdf_sha256'],fingerprint=q['fingerprint'])
def examine(q):
    u=F/'volumes'/q['group']/f"unit-{q['unit']:03d}"
    loc=collections.defaultdict(list)
    with pdf.open(u/'reader.pdf') as d:
        for n,p in enumerate(d,q['start']):
            for link in p.get_links():
                url=link.get('uri','')
                if not url.startswith('https://locator.invalid/'):continue
                k,t=url.split('/')[-2:]
                if k not in ('math','figure','block','listitem'):continue
                box=link['from']
                z=[n,round(box.y0,2),round(box.y1,2)]
                if z not in loc[k,t] and box.height>=1:loc[k,t].append(z)
    metrics=read(u/'metrics.json');blocks=metrics['boundaries'];issues=[]
    for i,b in enumerate(blocks):
        for item in b.get('listItems',[]):
            item['bounds']=sorted(loc['listitem',b['key']+'-'+str(item['n'])])
            assert item['bounds'],(q['id'],b['key'],item)
        for item in b.get('extraItems',[]):
            item['bounds']=sorted(loc['listitem','aux-'+str(i)+'-'+str(item['n'])])
            assert item['bounds'],(q['id'],i,item)
        kd=b['kind']
        label=('figure',b['key'])if kd=='F'else ('math',b['key'])if kd=='D'else('block',str(i))
        b['bounds']=sorted(loc[label])
        if not b['bounds']:
            issues.append((q['id'],label,b['preview']))
            continue
        b['first'],b['top']=b['bounds'][0][:2]
        b['last'],_,b['bottom']=b['bounds'][-1]
        b['height']=round(sum(y2-y1 for n,y1,y2 in b['bounds']),2)
        if kd=='D' and b['first']!=b['last'] and not (q['id']=='C19'and b['key']in('769','818')):
            b['unplanned_split']=True
    assert not issues, (len(issues),issues[:5])
    return q['id'],blocks
def collect(name,partial=False):
    groups=list(dict.fromkeys(x['group']for x in read(E/'chapter_manifest.json')))
    if partial:groups=[g for g in groups if (F/'volumes'/g/'receipt.json').is_file()]
    details=[x for g in groups for x in descriptors(g)]
    if not partial:assert len(details)==37 and len(groups)==35
    n=7
    for q in details:
        q.update(start=n,end=n+q['pages']-1)
        n+=q['pages']
    flows=read(F/'r16_flow.json')
    with concurrent.futures.ProcessPoolExecutor(max_workers=5) as pool:
        blocks=dict(pool.map(examine,details))
    turns=[];issues=[]
    current={q['id']:q for q in details}
    for c,t in blocks.items():
        for b,f in zip(t,t[1:]):
            if b.get('unplanned_split'):issues.append([c,'display-interruption',b['key'],b['first'],b['last']])
            if b['first']!=b['last'] and b['kind']=='C':issues.append([c,'caption-continuation',b['key'],b['first'],b['last']])
            if b['last']==f['first']:continue
            kind=classify(b,f)
            turns.append(dict(chapter=c,from_block=b['ordinal'],through=b['last'],to_page=f['first'],kind=kind,last=b['tail'] or b['key'],opening=f['preview'] or f['key'],prior_height_pt=b['height'],next_height_pt=f['height'],available_pt=round(740.16-b['bottom'],2)))
            if kind in ('image-caption','bold-label','heading','dependent-lead','notation-forward','display-continuation'):
                issues.append([c,kind,b['ordinal'],b['last'],f['first']])
        for b in t:
            if b['kind']=='C' and b['first']!=b['last'] and [c,'caption-continuation',b['key'],b['first'],b['last']]not in issues:raise AssertionError(c)
    archive(A/(name+'_boundaries.json.gz'),blocks)
    archive(A/(name+'_flow.json.gz'),flows)
    csvout(A/(name+'_turns.csv'),turns)
    record=dict(render=name,pages=n-1,groups=len(groups),chapters=len(blocks),front=6,engine_sha256=sha(F/'render_engine.js'),flow_sha256=sha(F/'r16_flow.json'),source_manifest_sha256=sha(E/'chapter_manifest.json'),boundary_sha256=sha(A/(name+'_boundaries.json.gz')),reader_sha256=sha(OUT)if OUT.exists() else None,units=details,blocks=sum(map(len,blocks.values())),turn_classes=collections.Counter(q['kind']for q in turns),candidates=collections.Counter(q[1]for q in issues),inspect=issues)
    dump(A/(name+'_census.json'),record)
    print(name,n-1,record['blocks'],dict(record['candidates']),flush=True)
    return blocks
if __name__=='__main__':collect(sys.argv[1],'--partial' in sys.argv)
