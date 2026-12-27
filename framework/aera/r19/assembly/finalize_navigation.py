"""Resolve illustrated references against actual assembled PDF pages."""
from pathlib import Path
import sys
sys.path.insert(1,str(Path(__file__).resolve().parents[1]/"edition/build"))
import collections,csv,hashlib,json,re,html
import pypdfium2 as pdfium
from pypdf import PdfReader,PdfWriter
from heading_aliases import resolve_heading_aliases
from pypdf.annotations import Link
from pypdf.generic import ArrayObject,NameObject
R=Path(__file__).resolve().parents[1]/"edition"
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(8*1024**2),b''):h.update(b)
 return h.hexdigest()
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf8')
def csvout(p,rows,fields):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',encoding='utf-8-sig',newline='') as h:
  w=csv.DictWriter(h,fieldnames=fields,extrasaction='ignore');w.writeheader()
  for row in rows:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in row.items()})
def main():
 if (Path(__file__).parent/'ASSEMBLY_HOLD').exists():raise SystemExit('Held pending revised figure calibration.')
 chapter_rows=json.loads((R/'chapter_manifest.json').read_text(encoding='utf8'))
 assembly=json.loads((R/'records/master_assembly.json').read_text())
 source=Path(assembly['pdf']);destination=R/'build/AERA_Illustrated_final_unbound.pdf'
 sections=json.loads((R/'records/section_navigation.json').read_text());sectionpages={x['section']:x['page'] for x in sections}
 aliases=resolve_heading_aliases(R,sections)
 for a in aliases:sectionpages[a['old_anchor'].removeprefix('section-').replace('-','.')]=a['page']
 placements=json.loads((R/'records/placements.json').read_text());by_number={x['figure_number']:x for x in placements}
 doc=pdfium.PdfDocument(source);texts=[];figurehits=collections.defaultdict(list)
 for n,p in enumerate(doc,1):
  t=p.get_textpage();s=t.get_text_range();texts.append(s)
  for m in re.finditer(r'(?m)^\s*Figure\s+((?:\d+|N)\.\d+)\.',s):
   if m[1] in by_number:figurehits[m[1]].append(n)
  t.close();p.close()
 assert all(s.strip() for s in texts),'Blank page'
 print('Read',len(texts),'assembled pages',flush=True)
 # Page import, footer stamping and object compaction must preserve every
 # original rendered page's text apart from its page-number footer.
 def body_text(s,assembled=False):
  s=s.strip()
  if assembled:s=re.sub(r'\s+\d+\s*$','',s)
  s=re.sub(r'\s*Page\s+\d+\s*$','',s)
  return re.sub(r'\s+','',s)
 checked_pages=0;page_text_discrepancies=[]
 for volume in assembly['volumes']:
  baseline=json.loads((R/'build/volumes'/volume['group']/'page_text.json').read_text(encoding='utf8'))
  offset=assembly['volume_start_pages'][volume['group']]-1
  for j,s in enumerate(baseline):
   if body_text(s)!=body_text(texts[offset+j],True):page_text_discrepancies.append(offset+j+1)
   checked_pages+=1
 assert not page_text_discrepancies,('Assembly changed rendered page text',page_text_discrepancies[:20])
 print('All rendered volume page text preserved',checked_pages,flush=True)
 assert set(figurehits)==set(by_number),('Missing rendered captions',set(by_number)-set(figurehits))
 # A prose cross-reference can wrap to the start of a line. Disambiguate
 # repeated number matches by the complete source caption heading, never
 # by choosing a convenient page or treating a mention as a second figure.
 caption_disambiguations=[]
 for number,hits in list(figurehits.items()):
  if len(hits)<=1:continue
  caption=(R/by_number[number]['caption_path']).read_text(encoding='utf8')
  heading=re.search(r'<strong>([\s\S]*?)</strong>',caption)[1]
  heading=html.unescape(re.sub(r'<[^>]+>','',heading))
  compact=lambda s:re.sub(r'\s+','',s)
  exact=[p for p in hits if compact(heading) in compact(texts[p-1])]
  assert len(exact)==1,('Caption heading remains ambiguous',number,hits,exact)
  caption_disambiguations.append(dict(figure=number,heading=heading,number_match_pages=hits,verified_caption_page=exact[0]))
  figurehits[number]=exact
 assert all(len(v)==1 for v in figurehits.values()),{k:v for k,v in figurehits.items() if len(v)!=1}
 for row in placements:row['final_pdf_page']=figurehits[row['figure_number']][0]
 print('Located all',len(placements),'unique figure captions',flush=True)
 # Reading order is verified from the rendered PDF, independently of source offsets.
 for ch in dict.fromkeys(str(x['number']) for x in chapter_rows):
  actual=[]
  for pi,s in enumerate(texts,1):
   for m in re.finditer(r'(?m)^\s*Figure\s+('+str(ch)+r'\.\d+)\.',s):
    if pi in figurehits.get(m[1],[]):actual.append(m[1])
  assert actual==[f'{ch}.{n}' for n in range(1,len(actual)+1)],('Nonconsecutive figures',ch)
 # A second incremental write in pypdf 6.21 may reuse the previous /XRef
 # object's number for the first new link. Clone before adding these links
 # so every page annotation receives a new unambiguous object number.
 writer=PdfWriter(clone_from=source);pending=[];unresolved=[]
 def add_rects(text,phrase,page_no,target,tail=None):
  matches=0
  finder=text.search(phrase,match_case=True)
  while True:
   hit=finder.get_next()
   if hit is None:break
   start,count=hit;matches+=1
   if tail is not None:start=start+count-len(tail);count=len(tail)
   raw=[text.get_rect(k) for k in range(text.count_rects(start,count))];lines=[]
   for rect in raw:
    y=(rect[1]+rect[3])/2;line=next((v for v in lines if abs(v[0]-y)<3.5),None)
    if line is None:lines.append([y,[rect]])
    else:line[1].append(rect)
   for _,rs in lines:
    rect=(min(x[0] for x in rs)-.4,min(x[1] for x in rs)-.4,max(x[2] for x in rs)+.4,max(x[3] for x in rs)+.4)
    pending.append((page_no,rect,target,phrase))
  finder.close()
  return matches
 # Only explicit caption hrefs belong to the current section namespace.
 # Plain historical § locators in preserved prose must not acquire guessed links.
 caption_targets=collections.defaultdict(dict)
 baseline_text='\n'.join(json.loads(p.read_text(encoding='utf8'))['html'] for p in (R/'manuscript_source/prepared').glob('*.json'))
 for p in (R/c['prepared'] for c in chapter_rows):
  h=json.loads(p.read_text(encoding='utf8'))['html']
  for m in re.finditer(r'<figure class="atlas-figure"[^>]*data-atlas-id="([^"]+)"[^>]*>([\s\S]*?)</figure>',h):
   row=next(x for x in placements if x['figure_id']==m[1])
   status=re.search(r'<span class="figure-status">([\s\S]*?)</span>',m[2])[1]
   target=re.search(r'<a class="figure-section" href="#[^"]+">([^<]+)</a>',m[2])[1]
   # PDFium exposes some line-ending hyphens as a generated-character marker.
   # Match the exact final status component plus its explicit section href;
   # no historical prose locator or guessed namespace participates.
   phrase=re.split(r'[-‐‑–—]',html.unescape(status))[-1].strip()+' '+target
   def active_caption(kind):
    text=re.search(r'<span class="figure-'+kind+r'">([\s\S]*?)</span>\s*(?:<span class="figure-status"|<a class="figure-section")',m[2])
    if text:return ' '.join(html.unescape(re.sub(r'<[^>]+>','',text[1])).split())
   for role,attr in [('conditions','current_conditions'),('status','current_model_status')]:
    value=active_caption(role)
    if value and value!=row.get(attr)and 'data-math-token'not in m[2]:
     row.setdefault('inherited_r15_'+attr,row.get(attr))
     row[attr]=value
   caption_targets[row['final_pdf_page']-1][phrase]=(target,sectionpages[row['target_section']]-1,m[1])
 caption_section_matches=0;tails=[]
 for pi,s in enumerate(texts):
  phrases={m[0]:('figure',m[1]) for m in re.finditer(r'Figure\s+((?:\d+|N)\.\d+)(?!\d)',s)}
  for m in re.finditer(r'§\s*((?:\d+|N)\.\d+)',s):
   if m[1] not in sectionpages:
    inherited=bool(re.search(r'§\s*'+re.escape(m[1])+r'(?!\d)',baseline_text))
    unresolved.append(dict(page=pi+1,phrase=m[0],inherited_from_baseline=inherited,disposition='Preserved plain source locator; no automatic current-edition target assigned'))
  if not phrases and pi not in caption_targets:continue
  page=doc[pi];text=page.get_textpage()
  for phrase,(tail,target,identity) in caption_targets[pi].items():
   hits=add_rects(text,phrase,pi,target,tail=tail)
   if not hits:
    # A long legend may continue on the next leaf. Only the explicit
    # section link at its end can migrate, never the image destination.
    nxt=doc[pi+1];following=nxt.get_textpage()
    hits=add_rects(following,phrase,pi+1,target,tail=tail)
    match=phrase
    if not hits:
     line=''.join(phrase.split())
     merged=''.join((texts[pi]+texts[pi+1]).split())
     assert line in merged,(identity,pi+1,phrase,texts[pi+1][:160])
     # Status text itself may cross a break. Require a single visible hyperlink in the continuation.
     match=tail
     hits=add_rects(following,tail,pi+1,target,tail=tail)
     assert hits==1,(identity,pi+1,phrase,hits)
    tails.append(dict(figure=identity,image_page=pi+1,section_reference_page=pi+2,section=tail,target=target+1,phrase=phrase,match=match))
    following.close();nxt.close()
   caption_section_matches+=hits
  for phrase,(kind,number) in phrases.items():
   target=sectionpages.get(number) if kind=='section' else (figurehits.get(number) or [None])[0]
   if target is None:unresolved.append(dict(page=pi+1,phrase=phrase));continue
   add_rects(text,phrase,pi,target-1)
  text.close();page.close()
 assert caption_section_matches==len(placements),('Caption href count',caption_section_matches)
 dump(Path(__file__).parent/'caption_continuations.json',tails)
 guide_toc_hits=0;foreword_toc_hits=0;abstract_toc_hits=0
 layout=json.loads((R/'records/foreword_layout.json').read_text(encoding='utf8'))
 abstract_layout=json.loads((R/'records/abstract_layout.json').read_text(encoding='utf8'))
 for pi in range(abstract_layout['physical_end_page']+1,assembly['front_matter_pages']):
  page=doc[pi];text=page.get_textpage()
  guide_toc_hits+=add_rects(text,'Notation guide',pi,abstract_layout['physical_end_page'])
  foreword_toc_hits+=add_rects(text,'Foreword',pi,1)
  abstract_toc_hits+=add_rects(text,'Abstract',pi,abstract_layout['physical_start_page']-1)
  text.close();page.close()
 assert guide_toc_hits==1,('Notation guide link',guide_toc_hits)
 assert foreword_toc_hits==1,('Missing/ambiguous Foreword contents entry',foreword_toc_hits)
 assert abstract_toc_hits==1,('Missing/ambiguous Abstract contents entry',abstract_toc_hits)
 toc_links=0
 for chapter in json.loads((R/'chapter_manifest.json').read_text(encoding='utf8')):
  phrase=' '.join(chapter['displayTitle'].split()[:5]);before=len(pending)
  for pi in range(abstract_layout['physical_end_page']+1,assembly['front_matter_pages']):
   page=doc[pi];text=page.get_textpage()
   add_rects(text,phrase,pi,assembly['chapter_start_pages'][chapter['id']]-1)
   text.close();page.close()
  assert len(pending)>before,('Missing contents reference',phrase)
  toc_links+=1
 unique=[];dropped=[];seen_rects={}
 for pi,rect,target,phrase in pending:
  k=pi,tuple(rect);d=(target,'/Fit')
  if k in seen_rects:
   assert seen_rects[k]==d,('Conflicting click targets',k,d,seen_rects[k])
   dropped.append(dict(page=pi+1,rect=rect,target=target+1,mode='/Fit',phrase=phrase));continue
  seen_rects[k]=d
  unique.append((pi,rect,target,phrase))
 dump(Path(__file__).parent/'DEDUPLICATED_LINKS.json',dict(requested=len(pending),accepted=len(unique),removed=dropped))
 pending=unique
 for pi,rect,target,phrase in pending:
  annotation=writer.add_annotation(pi,Link(rect=rect,target_page_index=target))
  annotation[NameObject('/Dest')]=ArrayObject([writer.pages[target].indirect_reference,NameObject('/Fit')])
 print('Resolved',len(pending),'figure/section/contents link rectangles',flush=True)
 for row in placements:writer.add_named_destination(row['figure_id'],row['final_pdf_page']-1)
 # Superseded Nature images are not retained in the reader. Their permanent
 # PDF destinations remain aliases to the five explicitly supplied replacements.
 figure_alias_path=R/'records/FIGURE_REPLACEMENT_ALIASES.json'
 figure_aliases=json.loads(figure_alias_path.read_text(encoding='utf8'))['aliases'] if figure_alias_path.exists() else []
 by_id={x['figure_id']:x for x in placements};figure_alias_checks=[]
 assert len({x['old_id'] for x in figure_aliases})==len(figure_aliases)
 for a in figure_aliases:
  assert a['old_id'] not in by_id and a['target_id'] in by_id
  target_page=by_id[a['target_id']]['final_pdf_page']
  writer.add_named_destination(a['old_id'],target_page-1)
  figure_alias_checks.append(dict(**a,page=target_page,status='PASS'))
 title=json.loads((R/'front_matter/title_page.json').read_bytes())
 with PdfReader(source)as current:
  info={k:str(v)for k,v in current.metadata.items()}
  assert info['/Title']==title['pdf_title'] and info['/Author']==title['attribution'] and info['/Subject']==title['subtitle'],info
  assert not re.search(r'\bdraft\b|\bworking\b',str(info),re.I),info
  writer.add_metadata(info)
  xmp=current.trailer['/Root'].get('/Metadata')
  if xmp:assert writer._root_object['/Metadata'].get_data()==xmp.get_object().get_data()
 writer.write(destination);writer.close();doc.close()
 with PdfReader(destination)as check:
  assert all(check.metadata[k]==v for k,v in info.items())
  if xmp:assert check.trailer['/Root']['/Metadata'].get_data()==xmp.get_object().get_data()

 verify=PdfReader(destination);ids={p.indirect_reference.idnum:i for i,p in enumerate(verify.pages)}
 named_destinations=verify.named_destinations
 for a in figure_alias_checks:
  assert a['old_id'] in named_destinations and a['target_id'] in named_destinations
  assert verify.get_destination_page_number(named_destinations[a['old_id']])+1==a['page']
  assert verify.get_destination_page_number(named_destinations[a['target_id']])+1==a['page']
 dump(R/'records/figure_replacement_alias_verification.json',dict(status='PASS',aliases=figure_alias_checks,output_sha256=sha(destination),scope='Navigation aliases only; superseded graphics are not present in the reader'))
 bad=[];total_links=0
 for n,page in enumerate(verify.pages,1):
  for ref in page.get('/Annots',[]):
   a=ref.get_object();d=a.get('/Dest',a.get('/A',{}).get('/D'));total_links+=1
   if isinstance(d,list):
    if not d or not hasattr(d[0],'idnum') or d[0].idnum not in ids:bad.append((n,str(d)))
   elif isinstance(d,str):
    if d not in named_destinations:bad.append((n,d))
   else:bad.append((n,'Unresolved/nonlocal action '+str(a.get('/A'))))
 alias_checks=[]
 for a in aliases:
  assert a['old_anchor'] in named_destinations
  got=verify.get_destination_page_number(named_destinations[a['old_anchor']])+1
  assert got==a['page']
  alias_checks.append(dict(old_anchor=a['old_anchor'],target_anchor=a['resolved_target_anchor'],page=got,status='PASS'))
 assert not bad,bad[:10]
 assert len(verify.pages)==assembly['actual_pages']
 expected_equations=[]
 for p in (R/c['prepared'] for c in chapter_rows):
  for m in json.loads(p.read_text(encoding='utf8'))['math']:
   if m['display']:expected_equations+=re.findall(r'\\tag\*?\{([^}]+)\}',m['source'])
 # Localized scientific revisions may append lettered tags without renumbering
 # inherited equations. Treat those as complete labels in the verification.
 printed=set(re.findall(r'\(((?:\d+|N)\.\d+[a-z]*)\)',re.sub(r'\s+','','\n'.join(texts))))
 missing_equations=sorted(set(expected_equations)-printed)
 assert not missing_equations,('Missing printed equation labels',missing_equations[:20])
 for row in placements:assert row['figure_id'] in named_destinations
 fields=list(dict.fromkeys(k for r in placements for k in r));csvout(R/'reports/FIGURE_PLACEMENT_LEDGER.csv',placements,fields)
 csvout(R/'reports/FIGURE_NUMBER_CROSSWALK.csv',placements,['figure_id','figure_number','chapter','target_section','final_pdf_page','source_asset','caption_path'])
 csvout(R/'publication/AERA_Illustrated_Figure_Registry.csv',placements,fields)
 dump(R/'records/placements.json',placements)
 dump(R/'records/final_page_text.json',texts)
 report=dict(status='PASS',pages=len(verify.pages),figure_captions=len(placements),caption_counts_unique=True,consecutive_per_chapter=True,rendered_volume_page_text_preserved=checked_pages,assembly_text_discrepancies=page_text_discrepancies,local_link_annotations=total_links,explicit_atlas_section_links=caption_section_matches,section_namespace_policy='Only explicit current-edition hrefs; inherited plain historical § locators remain unlinked',contents_chapter_links=toc_links,printed_original_equation_labels=len(expected_equations),missing_equation_labels=missing_equations,invalid_destinations=bad,named_destinations=len(named_destinations),caption_or_section_mentions_without_known_target=unresolved,source_sha256=sha(source),output=str(destination),output_sha256=sha(destination),searchable_pages=len(texts),replacement_characters=sum(s.count('\ufffd') for s in texts),permanent_atlas_ids_in_pdf_named_destinations=len(placements))
 report['caption_heading_disambiguations']=caption_disambiguations
 report['heading_alias_verification']=alias_checks
 report['figure_replacement_alias_verification']=figure_alias_checks
 dump(R/'records/final_navigation_verification.json',report);verify.close();print(json.dumps({k:v for k,v in report.items() if k!='caption_or_section_mentions_without_known_target'}))
if __name__=='__main__':
 if (Path(__file__).resolve().parent/'ASSEMBLY_HOLD').exists():raise SystemExit('Prior reader held for coordinated caption updates.')
 main()
