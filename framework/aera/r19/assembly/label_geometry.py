"""Match every printed number to its own measured equation or illustration."""
from checks import *
sys.path.insert(0,str(B.parent/'r05-working/deps05'))
import pymupdf as pdf
import csv
def csvout(path,rows):
    with path.open('w',encoding='utf-8-sig',newline='')as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]))
        out.writeheader()
        out.writerows(rows)
def main():
    by=collections.defaultdict(list)
    for ch,marks in read(A/'math_locations.json').items():
        for t,r in marks.items():
            if not r.get('tag'):continue
            n,x,y,u,v=r['boxes'][0]
            by[n].append((ch,t,r['tag'],x,y,u,v))
    fig=read(A/'figure_locations.json')
    refs={q['figure_number']:dict(id=q['figure_id'],page=q['final_pdf_page'],rect=fig[q['figure_id']]['boxes'][0][1:]) for q in read(E/'records/placements.json')}
    from blocks11 import fetch
    captions={b['key']:b['bounds']for v in fetch('final').values()for b in v if b['kind']=='C'}
    assert len(captions)==2250
    labels=[];figs=[];issues=[];tall_first=[]
    contents=read(A/'expected_offsets.json')['chapters']
    toc=[];seen=set()
    caption_ids=set();coincident=[]
    with pdf.open(OUT) as doc:
        for n,p in enumerate(doc,1):
            tp=p.get_textpage()
            words=tp.extractWORDS()
            for ch,t,tag,x,y,u,v in by[n]:
                value='('+tag+')'
                hits=[list(q[:4])for q in words if q[4]==value and q[0]>480 and abs(q[2]-u)<13 and y<q[3] and abs(q[3]-v)<11]
                if len(hits)!=1:
                    hits=[list(q.rect) for q in tp.search(value,quads=True) if q.rect.x0>480 and abs(q.rect.x1-u)<13 and y<q.rect.y1 and abs(q.rect.y1-v)<11]
                if len(hits)!=1:
                    issues.append(dict(kind='tag',chapter=ch,token=t,tag=tag,page=n,panel=[x,y,u,v],matches=hits))
                else:
                    r=hits[0]
                    labels.append(dict(chapter=ch,token=t,tag=tag,page=n,panel=[x,y,u,v],printed=[round(b,3) for b in r]))
            txt=tp.extractText()
            links=p.get_links()
            if n==6:
                expected={2,4,5,*contents.values()}
                assert {q['page']+1 for q in links}==expected and len(links)==len(expected)
                for q in links:
                    label=tp.extractTextbox(q['from']+(-1,-2,1,2)).strip()
                    toc.append(dict(source=n,rect=list(q['from']),label=label,destination=q['page']+1))
                assert len(toc)==40
            for ref,expected in collections.Counter(re.findall(r'Figure\s+((?:\d+|N)\.\d+)(?!\d)',txt)).items():
                info=refs[ref]
                dest=info['page']
                quads=tp.search('Figure '+ref,quads=True)
                if not quads:
                    quads=tp.search('Figure'+ref,quads=True)
                rectangles=[]
                for q in quads:
                    hit=q.rect
                    x=sorted([(pdf.Rect(hit).intersect(v['from']).get_area(),v['xref']) for v in links if v.get('page',-1)+1==dest],reverse=True)
                    if not x or x[0][0]<1:
                        issues.append(dict(kind='figure-reference',page=n,number=ref,destination=dest,rect=list(q.rect)))
                        continue
                    matches=[idx for area,idx in x if area==x[0][0]]
                    if len(matches)>1:
                        rects=[list(v['from']) for v in links if v['xref'] in matches]
                        assert len(set(map(tuple,rects)))==1 and ref=='10.64'
                        coincident.append(dict(figure=ref,page=n,target=dest,rect=rects[0],ids=matches))
                    seen.update(matches)
                    rectangles.append([round(k,3)for k in q.rect])
                if len(rectangles)<expected:
                    issues.append(dict(kind='figure-word-count',page=n,number=ref,expected=expected,found=len(rectangles)))
                cap=[]
                if dest==n:
                    left,top,right,bottom=info['rect']
                    parts=captions[info['id']]
                    cap_page,top_y,end_y=parts[0]
                    if len(parts)!=1:
                        assert len(parts)==2 and info['id']=='AERA-V10-0128' and ref=='10.23'
                        nxt,yt,yb=parts[1]
                        assert nxt==n+1 and end_y>724 and 45<yt<59 and yt<yb<725
                        bindings=read(A/'FINAL_FIGURE_LINKS.json')
                        assert bindings['input_sha256']==sha(OUT)and bindings['continuations']==1
                        att,=[w for w in bindings['verified']if w['id']==info['id']]
                        assert att['image_page']==n and att['section_page']==nxt and att['citation']=='§10.28'
                        dump(A/'caption_split.json',dict(reader=sha(OUT),parts=parts,validated_link=att))
                    assert cap_page==n and -0.5<top_y-bottom<10,(n,ref,top_y,bottom)
                    cap=[q for q in rectangles if 46<=q[0]<=52 and -2<q[1]-top_y and (q[1]-bottom<14 or ref in {'3.50','4.38','12.42'} and q[1]-top_y<15) and q[3]<=end_y+3]
                    if cap and cap[0][1]-bottom>=14:
                        # Inline matrices vertically center the title in a taller line.
                        # Check the actual measured caption, including ascenders above the title.
                        assert ref in {'3.50','4.38','12.42'}
                        tall_first.append(dict(figure=ref,page=n,caption_top=top_y,image_bottom=bottom,title=cap[0]))
                    if len(cap)!=1:
                        issues.append(dict(kind='caption-start',page=n,number=ref,bottom=bottom,hits=rectangles))
                    else:caption_ids.add(info['id'])
                figs.append(dict(source_page=n,figure_number=ref,target_page=dest,mentions=expected,rectangles=rectangles,caption_start=cap))
            if n%150==0:pdf.TOOLS.store_shrink(100)
    csvout(A/'EQUATION_LABEL_BOXES.csv',labels)
    csvout(A/'FIGURE_CITATION_BOXES.csv',figs)
    cross=read(E/'records/cross_volume_link_verification.json')
    inherited=next(v for v in read(B/'edition/records/placements.json') if v['figure_number']=='10.64')['final_pdf_page']
    with pdf.open(REF) as doc:
        old=doc[inherited-1].get_links()
        for q in coincident:
            assert q['page']==q['target']
            q['baseline_page']=inherited
            q['baseline_ids']=[v['xref'] for v in old if v['page']+1==inherited and list(v['from'])==q['rect']]
            assert len(q['ids'])==len(q['baseline_ids'])
    summary=dict(tall_first_lines=tall_first,coincident_same_target=coincident,reader=sha(OUT),positions_sha256=sha(A/'math_locations.json'),equation_label_boxes=len(labels),figure_captions=len(caption_ids),figure_mentions=sum(v['mentions']for v in figs),figure_link_boxes=len(seen),contents_links=len(toc),source_reference_boxes=cross['link_annotations'],issues=issues,
    method='Compare the printed right-hand tag at the foot of each first measured display panel with its exact equation ID. Intersect Figure mentions with local links to the expected destination. Confirm each caption begins below its own image. Match the contents links to the physical chapter starts and three front entries.',contents=toc)
    print({k:v for k,v in summary.items()if k not in ('issues','contents')},len(issues),issues[:5],flush=True)
    dump(A/'LABEL_GEOMETRY.json',summary)
    assert not coincident and not issues and len(labels)==6597 and len(caption_ids)==2250
    assert len(toc)+len(caption_ids)+len(seen)+cross['link_annotations']==read(E/'records/final_navigation_verification.json')['local_link_annotations']
if __name__=='__main__':main()

