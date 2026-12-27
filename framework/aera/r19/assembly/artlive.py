"""Synchronize live r13 labels at source and check delivered companion records."""
from pathlib import Path
import re,sys,csv,json,hashlib,base64,gzip,html
from functools import lru_cache
def read(p):return Path(p).read_text('utf-8-sig')
def j(p):return json.loads(read(p))
def sha(path):
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def digest(v):return hashlib.sha256(v.encode() if isinstance(v,str) else v).hexdigest()
def rows(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as f:return list(csv.DictReader(f))
def need(ok,msg):
    if not ok:raise ValueError(msg)
K=Path(__file__).resolve().parent
targets=j(K/'targets.json')
def current(row):
    f=row['figure_number']
    old=row.get('current_selected_labels')
    desc=row.get('current_description')
    if f not in targets:return old,desc
    v=targets[f];need(row['figure_id']==v['atlas'],'wrong atlas '+f)
    if f=='4.19':need(row['asset_sha256']==v['source_hash'],'R24 drawing must remain intact')
    need(old in [None,v['before'],v['after']], 'reconcile labels at '+f)
    return list(v['after']),v['description']
def apply(row):
    if row['figure_number'] in targets:
        row['current_selected_labels'],row['current_description']=current(row)
    return row
def sync_live(r,update,edition=None,kit=None,previous_root=None,write=True):
    """Drop-in callback for the copied sync_figures routine in r13."""
    if r['figure_number'] in targets:
        labels,alt=current(r)
        update('current_selected_labels',labels)
        update('current_description',alt)
def rich(s):
    def repl(m):
        t='sub' if m[1]=='_' else 'sup'
        return '<'+t+'>'+m[2]+'</'+t+'>'
    return re.sub(r'([_^])\{([^{}]*)\}',repl,html.escape(s))
def rich_list(f,labels):
    use=jrich().get(f,[])
    return ' · '.join(rich(w) if f in targets or w in use else html.escape(w) for w in labels)
@lru_cache(None)
def jrich():return j(K/'rich12.json')
FIG=re.compile(r'<figure\b[^>]*data-atlas-id="([^"]+)"[\s\S]*?</figure>')
CAP=re.compile(r'<figcaption\b[^>]*>[\s\S]*?</figcaption>')
HR=re.compile(r'<span data-math-token="(\d+)"></span>')
MR=re.compile(r'(?<!\\)(\$\$?)(.*?)(?<!\\)\1',re.S)
def plain(s):return ' '.join(html.unescape(re.sub(r'<[^>]+>','',s)).split())
def unique(data,k,n=2250):
    v={t[k]:t for t in data}
    need(len(v)==len(data)==n,'count or duplicate '+k)
    return v
def active_check(f,values):
    if f in ('10.59','12.42'):
        body=html.unescape(' '.join(str(v)for v in values))
        need(not re.search(r'native\s+(?:readable\s+)?spin[–−— ‑-]+(?:two|2)\s+(?:proof|closure)',body,re.I),'R01 stale claim '+f)
def source(root):
    E=root/'edition';pos=unique(j(E/'records/placements.json'),'figure_id')
    seen={};ms=[];tags=set()
    for m in j(E/'chapter_manifest.json'):
        p=E/m['prepared'];h=sha(p);o=j(p)
        need(h==m['prepared_sha256'] and sha(E/m['path'])==m['reader_sha256'],'chapter hash '+m['id'])
        for t in o['math']:tags.update(re.findall(r'\\tag\{([^}]+)\}',t['source']))
        a={mt[1]:mt[0]for mt in FIG.finditer(o['html'])};md=read(E/m['path'])
        for mt in FIG.finditer(md):
            fid=mt[1];v=pos[fid];f=v['figure_number'];frag=a.pop(fid)
            need(fid not in seen and v['source_asset'] in mt[0] and v['source_asset'] in frag,'asset path '+fid)
            need(sha(E/v['source_asset'])==v['asset_sha256']==v['derived_sha256'],'asset digest '+fid)
            cp=E/v['caption_path'];cap=CAP.search(frag)[0]
            need(read(cp).strip()==v['current_rendered_caption_html']==cap and digest(cap)==v['current_rendered_caption_sha256'] and sha(cp)==v['caption_sha256'],'caption file '+fid)
            x=re.search(r'(?s)<figcaption[^>]*>\s*<strong>(.*?)</strong>(.*?)</figcaption>',mt[0])
            title=plain(re.sub(r'<sub>([^<]+)</sub>',r'_{\1}',x[1]));body=x[2].strip()
            need(title.startswith('Figure '+f+'.'),'number '+fid)
            mat=[z[2]for z in MR.finditer(x[1]+' '+body)]
            idx=[int(z[1])for z in HR.finditer(cap)]
            if len(mat)<len(idx):
                need(fid in ('AERA-V01-0021','AERA-V01-0033','AERA-V02-0052','AERA-V03-0166'),'unexpected interpretation '+f)
                tail=cap[cap.index('<div class="retained-interpretation">'):].split('</figcaption>')[0]
                tail=HR.sub(lambda z:'$'+o['math'][int(z[1])]['source']+'$',tail)
                tail=re.sub(r'<span data-occ="[^"]+">([^<>]+)</span>',r'\1',tail)
                body+=' '+tail;mat.extend(z[2] for z in MR.finditer(tail))
            need([u.strip() for u in mat]==[o['math'][i]['source'].strip()for i in idx],'caption math order '+fid)
            if idx:
                bind=v['current_caption_math_bindings']
                need(bind['prepared_sha256']==h and [(t['token'],t['source_sha256'])for t in bind['tokens']]==[(i,digest(o['math'][i]['source']))for i in idx],'math binding '+fid)
            if f in targets:
                need(current(v)==(v.get('current_selected_labels'),v.get('current_description')),'R13 key missing '+fid)
            active_check(f,[val for key,val in v.items()if key.startswith('current_') or key=='alt_text']+[title,body])
            if f in ('10.81','10.85','33.51','34.79'):
                need(v['asset_sha256']!=targets[f]['source_hash'],'expected revised artwork '+f)
            ms.extend(mat)
            seen[fid]=dict(title=title,caption=body,chapter=m['id'],md_line=md.count('\n',0,mt.start())+1)
        need(not a,'unpaired figure in '+m['id'])
    need(set(seen)==set(pos) and set(targets)<={v['figure_number']for v in pos.values()},'missing figures')
    return pos,seen,list(dict.fromkeys(ms)),tags
def reader_guard(seal,pdf,html_path):
    need(seal!='294f689086ae4c5ed6d3c914fb7f67a2fbba2f6db204d5ec681b3b6e4f7b2401','r12 is only a rehearsal fixture. Bind the r13 reader.')
    need(pdf.parent==html_path.resolve().parent,'same output folder required')
def check(root,pdf,companion,report):
    pdf=pdf.resolve();pos,seen,ms,tagset=source(root);w=root/'art13';assembly=root/'assembly'
    loc=j(assembly/'figure_locations.json')
    links=j(assembly/'FINAL_FIGURE_LINKS.json');targets_by=unique(links['verified'],'id')
    book=j(w/'book.json');labels=unique(j(w/'labels.json'),'id')
    alts=unique(rows(w/'figure_alternatives.csv'),'id')
    need(len(book)==len(alts) and set(alts)==set(pos)==set(labels)==set(targets_by),'figure inventories')
    need(set(ms)==set(j(w/'capmathml.json')),'caption expressions')
    seal=sha(pdf)
    reader_guard(seal,pdf,companion)
    need(seal==links['input_sha256'] and not links['issues'],'unbound reader')
    rx=re.compile(rb'<article id="([^"]+)" data-no="([^"]+)"[^>]*>.*?</article>',re.S)
    raw=companion.read_bytes()
    need(seal.encode()in raw,'reader hash missing')
    matches=set();witness={};changed=j(w/'repairs13.json')
    need(set(targets)<={x['figure']for x in changed},'unrecorded label correction')
    for match in rx.finditer(raw):
        fid=match[1].decode();f=match[2].decode()
        need(fid not in matches and fid in pos and fid==book[f]['id'],'unknown or duplicate atlas '+fid)
        matches.add(fid)
        z=match[0];v=pos[fid];b=book[f];l=labels[fid];a=alts[fid];src=seen[fid]
        need(v['figure_number']==a['number']==l['number']==f and src['title']==a['title']==b['title'] and src['caption']==b['caption'],'figure identity '+f)
        need(v['current_rendered_caption_text']==a['caption']==b['plain'],'prose '+f)
        need(l['selected']==b['labels']==v.get('current_selected_labels',l['selected']) and ' · '.join(l['selected'])==a['selected_labels'],'selected '+f)
        need(b['active']==l['active_svg_math_or_labels'] and ' · '.join(b['active'])==a['active_svg_labels'],'notation '+f)
        need((b['alt'] or b['plain'])==a['description'],'description '+f)
        page=loc[fid]['pages'][0];t=targets_by[fid]
        need(page==int(a['page'])==t['image_page'],'locator '+f)
        need(a['link']==pdf.name+'#page='+str(page) and a['section_link']==pdf.name+'#page='+str(t['destination']),'page links '+f)
        for link in ('link','section_link'):need(('href="'+a[link]+'"').encode() in z,'anchor '+f)
        image=re.search(rb'data-vector="([^"]+)" data-source="([a-f0-9]{64})" data-render="([a-f0-9]{64})"><img alt="([^"]*)"',z)
        need(image is not None,'vector block '+f)
        need(image[2].decode()==l['sha256']==a['asset_sha256']==v['asset_sha256'],'wrong vector '+f)
        need(digest(gzip.decompress(base64.b64decode(image[1],validate=True)))==image[3].decode()==a['embedded_sha256'],'render digest '+f)
        need(html.unescape(image[4].decode())==a['description'],'alternative '+f)
        if fid not in {q['figure_id'] for q in variants_for(root)} and f not in ('12.78','32.168'):
            need(image[2]==image[3],'unapproved render transformation '+f)
        text=z[:image.start()].decode()
        active_check(f,[text,a,b])
        visible=re.findall(r'<strong>Selected labels</strong> (.*?)</p>',text,re.S)
        copy=re.findall(r'<p class="mono selectable">(.*?)</p>',text,re.S)
        if b['labels']:
            need(len(visible)==len(copy)==1,'label blocks '+f)
            plain_label=visible[0].replace('<sub>','_{').replace('</sub>','}').replace('<sup>','^{').replace('</sup>','}')
            need(html.unescape(plain_label)==html.unescape(copy[0])==a['selected_labels'],'copy mismatch '+f)
        else:need(not visible and not copy,'unexpected label '+f)
        if b['plain']:need('<p class="mono">'+html.escape(b['plain'])+'</p>' in text,'caption text '+f)
        if b['active']:need('<p class="mono">'+html.escape('  ·  '.join(b['active']))+'</p>'in text,'active names '+f)
        if f in targets:
            need(visible==[rich_list(f,targets[f]['after'])] and a['description']==targets[f]['description'],'replacement '+f)
            if f=='4.19':
                need('Δv<sub>c</sub>² = v<sub>total</sub>² − v<sub>bar</sub>²' in visible[0] and 'Δv_{c}² = v_{total}² − v_{bar}²'in copy[0],'circular-speed subscript')
            if f=='3.30':need('Coupling g = g<sub>YM</sub>'in visible[0],'coupling')
            witness[f]=dict(id=fid,record=targets[f]['record'],page=page,asset=image[2].decode(),visible=visible[0],copy=html.unescape(copy[0]),alt=a['description'])
    need(matches==set(pos) and witness.keys()==targets.keys(),'missing figures')
    result=dict(reader_sha256=seal,html_sha256=sha(companion),manifest_sha256=sha(root/'edition/chapter_manifest.json'),placements_sha256=sha(root/'edition/records/placements.json'),count=len(matches),changed=len(changed),targeted=witness,scope='Static source and companion agreement. Browser interaction and scientific interpretation require separate evidence.')
    with report.open('x',encoding='utf-8')as h:json.dump(result,h,ensure_ascii=False,indent=2)
    print('Checked',len(matches),'entries and',len(witness),'targeted label groups.')
@lru_cache(None)
def variants_for(root):
    return j(root/'art13/variants.json')
if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='check-source':
        print('Verified',len(source(Path(sys.argv[2]))[0]),'figure bindings.')
    elif len(sys.argv)==6 and sys.argv[1]=='check':check(*map(Path,sys.argv[2:]))
    else:raise SystemExit('Use check-source R13 or check R13 READER HTML NEW_RECEIPT_JSON')
