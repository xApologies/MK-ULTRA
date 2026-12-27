"""Map stable paper anchors between the two sealed conventional-notation editions."""
from checks import *
import csv

def textsha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

def index(work):
    edition=work/'edition';records=edition/'records';assembly=work/'assembly'
    context=read(records/'assembly_context.json')
    chapter_pages=read(records/'master_assembly.json')['chapter_start_pages']
    math=read(assembly/'math_locations.json')
    keys=read(assembly/'key_locations.json')
    occ=read(assembly/'occ_locations.json')
    figs=read(assembly/'figure_locations.json')
    placements={p['figure_id']:p for p in read(records/'placements.json')}
    rows={}
    def add(kind,chapter,identity,label,pages,source='',digest=''):
        id=(kind,chapter,str(identity))
        assert id not in rows,id
        assert pages and all(isinstance(x,int)and x>0 for x in pages),id
        rows[id]=(str(label),' '.join(str(n) for n in sorted(set(pages))),source,digest)
    for name,nums in [('title',[1]),('foreword',[2,3]),('abstract',[4]),('notation-guide',[5]),('contents',[6])]:
        add('front','',name,name,nums)
    for n,unit in enumerate(context['sections']+context['unnumbered_headings']):
        if 'anchor' in unit:
            add('section',unit['chapter'],unit['anchor'],unit['title'],[unit['page']])
        else:
            add('heading',unit['chapter'],f"heading-{n+1}",unit['title'],[unit['page']])
    for row in read(edition/'chapter_manifest.json'):
        c=row['id']
        add('chapter',c,'chapter-'+str(row['number']),row['displayTitle'],[chapter_pages[c]],row['path'],sha(edition/row['path']))
        prepared=read(edition/row['prepared'])
        assert len(math[c])==len(prepared['math'])
        for i,m in enumerate(prepared['math']):
            k=math[c][str(i)]
            tag=k.get('tag','')
            assert bool(k.get('display',False))==m['display']
            kind='numbered' if tag else 'unnumbered' if m['display'] else 'inline'
            add(kind,c,i,tag,k['pages'],row['prepared']+'#/math/'+str(i)+'/source',textsha(m['source']))
        for k,e in keys[c].items():
            add('key',c,k,k,e['pages'],row['prepared']+'#data-key='+k)
        for oid,o in occ[c].items():
            add('prose',c,oid,oid,o['pages'],row['prepared']+'#data-occ='+oid)
        for fig in re.findall(r'data-atlas-id="([^"]+)"',prepared['html']):
            p=placements[fig]
            assert figs[fig]['pages']==[p['final_pdf_page']]
            add('figure',c,fig,p['figure_number'],figs[fig]['pages'],p['source_asset'],sha(edition/p['source_asset']))
    return rows

def run():
    heading_deltas()
    base=index(B)
    revised=index(W)
    removed=set(base)-set(revised)
    assert {k[2] for k in removed}==set(TRANSFER) and all(k[0]=='prose' for k in removed)
    assert not removed
    assert base.keys()<=revised.keys(),list(base.keys()-revised.keys())[:5]
    changed=collections.Counter()
    history=[]
    additions=collections.Counter()
    output=A/'SOURCE_PAGE_CROSSWALK.csv'
    with (B/'assembly/SOURCE_PAGE_CROSSWALK.csv').open(encoding='utf-8-sig',newline='')as file:
        reader=csv.DictReader(file);fields=reader.fieldnames
        inherited={(r['kind'],r['chapter'],r['stable_anchor_or_token']):r for r in reader}
    prior_routes=read(B/'assembly/TRANSFER_HISTORY.json')
    recovered={k[2]:str(k[3])for k in prior_routes['r10']}
    recovered.update({k:r['target'].split('#')[1] for k,r in prior_routes['r11'].items()})
    previous=[]
    for k in sorted(set(inherited)-set(base)):
        row=inherited[k]
        assert k[0]=='prose'
        token=row['r15_source'].split('#/math/')[1].split('/')[0]
        assert recovered[k[2]]==token
        p=('inline',k[1],token)
        base[k]=(row['label'],*base[p][1:])
        revised[k]=(row['label'],*revised[p][1:])
        previous.append([*k,token])
    assert inherited.keys()==base.keys() and len(previous)==len(recovered)
    dump(A/'TRANSFER_HISTORY.json',dict(prior_routes,r19=[],verified=previous))

    with output.open('w',encoding='utf-8-sig',newline='')as fp:
        w=csv.writer(fp)
        w.writerow(fields+['r19_physical_pages','r19_source','r19_source_sha256','r15_to_r19_comparison'])
        for k,new in revised.items():
            label,pages,src,digest=new
            oldlabel,oldpages,oldsrc,olddigest=base.get(k,(label,'','',''))
            if oldlabel!=label:
                assert k[0]=='section' and k[2] in HEADING_CHANGES,(k,label,oldlabel)
                assert oldlabel.replace(*HEADING_CHANGES[k[2]],1)==label
            change='anchor retained'
            if oldlabel!=label:change='heading renamed'
            if k not in base:
                additions[k[0]]+=1
                assert k[0] in ('inline','key','prose'),k
                change='new inline expression' if k[0]=='inline' else 'new text anchor'
            elif digest:
                change='identical' if olddigest==digest else 'revised'
                if k in removed:change="prose anchor now in inline formula"
                if change!='identical':
                    changed[k[0]]+=1
            prior=inherited.get(k,{})
            if prior:
                assert prior['r15_physical_pages']==oldpages and prior['r15_source_sha256']==olddigest
                assert prior['r15_source']==oldsrc
                if prior['label']!=oldlabel:
                    assert k[0]=='section' and k[2] in {x['anchor'] for x in read(B/'assembly/HEADING_CHANGES.json')}
                    history.append(dict(anchor=k[2],earlier=prior['label'],r15=oldlabel,r19=label))
                prior['label']=label
            else:prior=dict(zip(fields,(*k,label)))
            w.writerow([*[prior.get(f,'') for f in fields],pages,src,digest,change])
    dump(A/'LABEL_ALIASES.json',history)
    counts=collections.Counter(k[0] for k in base)
    assert counts['numbered']==6597 and counts['unnumbered']==59 and counts['figure']==2250
    assert counts['inline']+6656==read(B/'edition/CURRENT_EDITION.json')['counts']['expressions']
    record=dict(r15=sha(REF),r19=sha(OUT),r15_count=counts,
               r19_count=collections.Counter(k[0] for k in revised),
               old_anchors_retained=len(base),new_anchors=additions,source_changes=changed,
               crosswalk_sha256=sha(output),scope='Physical folios begin with the title at 1. Tokens are zero-based per chapter. Equation, tag and figure identities match the r15 sequence. Formula hashes cover the UTF-8 source strings. Figure digests cover the referenced artwork. Chapter digests cover Markdown bytes. Front and heading rows carry destinations only. Key rows locate individual readings.')
    dump(A/'CROSSWALK_CHECK.json',record)
    print(json.dumps(record,ensure_ascii=False))

if __name__=='__main__':run()

