"""Read source anchors from private Chromium units. No temporary URIs enter assembled manuscript."""
from checks import *
from urllib.parse import unquote

def extract(front=6,partial=False):
    mapping={'math':{},'key':{},'figure':{},'occ':{}}
    here=int(front);current=[];flags=[];totals=collections.Counter()
    rows=read(E/'chapter_manifest.json')
    groups=list(dict.fromkeys(x['group'] for x in rows))
    edges=[];checked=[];metrics=[]
    for group in groups:
        root=F/'volumes'/group
        if not (root/'receipt.json').exists() and partial: continue
        receipt=read(root/'receipt.json')
        for no,record in enumerate(receipt['chapter_render_receipts']):
            cid=record['chapter']
            row=next(x for x in rows if x['id']==cid)
            assert row['group']==group
            pos=here+receipt['chapter_starts'][cid]
            checked.append(cid)
            p=read(E/row['prepared'])
            m=p['math']
            idx={kind:{} for kind in mapping}
            html=p['html']
            refs={'math':re.findall(r'data-math-token="(\d+)"',html),'figure':re.findall(r'data-atlas-id="([^"]+)"',html),'key':re.findall(r'data-key="([^"]+)"',html)}
            refs['occ']=re.findall(r'data-occ="([^"]+)"',html)
            lookup={kind:set(values)for kind,values in refs.items()}
            assert all(len(refs[k])==len(lookup[k])for k in refs),cid
            unit=root/f'unit-{no:03d}'
            path=unit/'reader.pdf'; assert sha(path)==record['pdf_sha256']
            measured=read(unit/'metrics.json')
            layout=measured['mathLayout']
            metrics.append(dict(chapter=cid,panels=layout['checked'],tags=len(layout['tags']),scaled=layout['scaled'],spills=[x for x in layout['panels'] if x['spill']>=1],crowded_numbers=[x for x in layout['tags'] if not x['clear']]))
            metrics[-1]['prose']=measured['proseLayout']
            with pypdf.PdfReader(path) as doc:
                for n,page in enumerate(doc.pages):
                    h=float(page.mediabox.height)
                    for a in page.get('/Annots',[]):
                        obj=a.get_object()
                        url=str(obj.get('/A',{}).get('/URI',''))
                        if not url.startswith('https://locator.invalid/'):continue
                        c,k,t=map(unquote,url.split('/')[-3:])
                        if k in ('block','listitem'):continue
                        assert c==cid and t in lookup[k],(cid,k,t,url)
                        x0,y0,x1,y1=map(float,obj['/Rect'])
                        if y1<y0:y0,y1=y1,y0
                        bound=[n+pos,round(x0,4),round(h-y1,4),round(x1,4),round(h-y0,4)]
                        v=idx[k].setdefault(t,dict(pages=[],boxes=[]))
                        if bound[0] not in v['pages']:v['pages'].append(bound[0])
                        if bound not in v['boxes']:v['boxes'].append(bound)
            # An inline anchor can include a sliver of a private link from the
            # preceding footer margin. Remove only after checking for actual ink.
            sys.path.insert(0,str(B.parent/'r05-working/deps05'))
            import pymupdf as fitz
            with fitz.open(path) as private:
                for t,v in idx['math'].items():
                    if len(v['pages'])!=2 or m[int(t)]['display']:continue
                    a,b=v['pages'];left=[z for z in v['boxes']if z[0]==a];right=[z for z in v['boxes']if z[0]==b]
                    if not (a+1==b and min(z[2] for z in left)>736 and min(z[2] for z in right)<55 and max(z[4] for z in right)>62):continue
                    darkest=min(min(private[a-pos].get_pixmap(matrix=fitz.Matrix(5,5),clip=fitz.Rect(z[1:]),colorspace=fitz.csGRAY,alpha=False).samples)for z in left)
                    if darkest<240:continue
                    edges.append(dict(chapter=cid,token=t,removed=left,retained=right,private_minimum_360dpi=darkest))
                    v.update(boxes=right,pages=[b])
            for k in refs:
                totals[k]+=len(refs[k])
                diff=set(refs[k])-set(idx[k])
                for t in sorted(diff):
                    flags.append([cid,k,t,'no locator'])
                for t,v in idx[k].items():
                    if k=='math' and m[int(t)]['display']:
                        v['display']=True
                        tag=re.search(r'\\tag\*?\{([^}]+)\}',m[int(t)]['source'])
                        if tag:v['tag']=tag[1]
                        if len(v['pages'])!=1 and not (cid=='C19' and t in read(F/'display_segments.json') and v['pages']==list(range(min(v['pages']),max(v['pages'])+1)) and len(v['boxes'])==len(read(F/'display_segments.json')[t]['parts'])):flags.append([cid,k,t,'split display',v['pages']])
                    elif k=='figure' and len(v['pages'])!=1:flags.append([cid,k,t,'split figure',v['pages']])
                if k=='figure':
                    assert not set(mapping[k])&set(idx[k])
                    mapping[k].update(idx[k])
                else:mapping[k][cid]=idx[k]
        here+=receipt['pages']
    dump(A/'INLINE_LOCATOR_EDGES.json',edges)
    if not partial:assert checked==[x['id'] for x in rows]
    if 'C19' in mapping['occ']:
        # A page-edge fragment of a measuring link may land in the prior footer even
        # though its parent formula and visible text live entirely on the next leaf.
        note=[]
        for occ in ('O087881','O087883','O087884'):
            v=mapping['occ']['C19'][occ]
            parent=mapping['math']['C19']['3877']
            if len(v['boxes'])==1:continue
            edge,body=v['boxes']
            assert edge[0]+1==body[0] and parent['pages']==[body[0]]
            assert edge[1]==body[1] and edge[3]==body[3]
            assert edge[2]>739 and 0<edge[4]-edge[2]<.35 and body[2]<52 and body[4]-body[2]>10
            note.append(dict(occurrence=occ,parent='C19/3877',removed_link_edge=edge,visible_link=body))
            v.update(boxes=[body],pages=[body[0]])
        dump(A/'C19_LOCATOR_EDGES.json',note)
    for k,items in mapping.items():dump(A/(k+'_locations.json'),items)
    dump(A/'measured_blocks.json',metrics)
    cases=[]
    keys={(x['chapter'],x['key']):x for x in read(B/'assembly/KEYS.json')}
    # KEYS retains prior formula associations, with wording taken from the
    # current edited HTML. The author's introduction log is authoritative.
    for row in rows:
        cid=row['id']
        data=read(E/row['prepared'])
        for m in re.finditer(r'<(p|span|div|b|em|strong|i|li|td|th|code)\b[^>]*data-key="([^"]+)"[^>]*>',data['html']):
            k=m[2]
            obj=keys.setdefault((cid,k),dict(chapter=cid,key=k,token=None))
            obj.pop('text',None)
            obj['source']=row['prepared']+'#data-key='+k
    actual={(cid,name)for cid,items in mapping['key'].items()for name in items}
    if not partial:
        assert set(keys)==actual,('unmatched introduction anchors',list(set(keys)^actual)[:15])
    for x in keys.values():
        if partial and x['chapter'] not in checked: continue
        key=mapping['key'][x['chapter']].get(x['key'],{}).get('pages',[])
        math=mapping['math'][x['chapter']].get(str(x.get('token')),{}).get('pages',[])
        if not partial:
            assert key and (x.get('token') is None or math),(x['chapter'],x['key'],x.get('token'))
        cases.append(dict(x,key_pages=key,math_pages=math,together=bool(set(key)&set(math)) if math else None))
    dump(A/'KEYS.json',cases)
    print('Notation key anchors',len(cases),'prose only',sum(x['together'] is None for x in cases),'separate pages under natural flow',[(x['key'],x['key_pages'],x['math_pages'])for x in cases if x['together'] is False])
    dump(A/'LOCATORS.json',dict(front=front,pages=here,checked=checked,totals=totals,flags=flags,partial=partial))
    print('Measured',totals,'pages',here,'flags',len(flags),flags[:10],flush=True)
    return flags
def check():
    offsets=read(A/'expected_offsets.json')
    receipt=read(A/'LOCATORS.json')
    assert receipt['pages']==offsets['pages'] and not receipt['partial']
    figures=read(A/'figure_locations.json')
    math=read(A/'math_locations.json')
    captions=read(E/'records/placements.json')
    texts=read(E/'records/final_page_text.json')
    assert len(figures)==len(captions)
    for r in captions:assert figures[r['figure_id']]['pages']==[r['final_pdf_page']],r['figure_id']
    tags=[]
    for ch in math:
        for n,entry in math[ch].items():
            if 'tag' in entry:
                p=entry['pages'][0]
                assert ('('+entry['tag']+')') in re.sub(r'\s+','',texts[p-1]),(ch,n,p,entry['tag'])
                tags.append([ch,n,entry['tag'],p])
    assert len(tags)==6597
    dump(A/'LOCATORS_CONFIRMED.json',dict(tags=tags,figures=len(captions),flags=receipt['flags']))
    print('Confirmed',len(tags),'tags and',len(captions),'illustrations.',flush=True)
if __name__=='__main__':
    if '--check' in sys.argv:check()
    else:
        errors=extract(partial='--partial' in sys.argv)
        assert not errors,errors[:10]
