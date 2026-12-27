"""Restore explicit cross-volume Markdown links lost by browser printing."""
from pathlib import Path
import sys
sys.path.insert(1,str(Path(__file__).resolve().parents[1]/"edition/build"))
import json,re,hashlib,collections
import pypdfium2 as pdfium
from pypdf import PdfReader,PdfWriter
from pypdf.annotations import Link
from pypdf.generic import NameObject,ArrayObject
R=Path(__file__).resolve().parents[1]/"edition"
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()

def add_cross_volume_links(source,destination,rows,chapter_starts,sections,validate_only=False):
 targets={x['anchor']:x for x in sections};by_id={x['id']:x for x in rows}
 # New named-chapter references use the same verified chapter-start map as
 # the contents and bookmarks. Existing section destinations remain exact.
 for row in rows:
  anchor='chapter-'+str(row['number'])
  assert anchor not in targets
  targets[anchor]={'anchor':anchor,'page':chapter_starts[row['id']]}
 doc=pdfium.PdfDocument(source);pending=[];records=[]
 # A streaming prefilter removes repeated scans of unrelated C19 pages. Actual
 # link rectangles still come exclusively from the precise PDFium text hits.
 pg=Path(__file__).parent/'compact_text.json'
 norm=lambda s:re.sub(r'[\W_]+','',s)
 texts=[norm(s) for s in json.loads(pg.read_bytes())]
 assert len(texts)==len(doc)
 contextual={
  ('C19','§34.924'):['conditions for return after two traversals appear in §34.924'],
  ('C19',"Nature's formation corridors"):['Nature’s formation corridors'],
  ('C19',"Nature's relational organization"):['Nature’s relational organization'],
  ('Higgs',"Nature's retained geometry"):['Nature’s retained geometry'],
  ('Mass','Nature'):['For the fixed local sector of Nature'],
  ('C17','equitable-partition theorem'):['The equitable-partition theorem'],
  ('C17','normalized admissibility construction'):['the normalized admissibility construction'],
  ('C17','below'):['The distinct historical spectral conventions are compared below'],
  ('C17','identification bound'):['addressed in the identification bound'],
  ('AtlasBecoming','Information bounds for recovery'):['as shown in Information bounds for recovery','These are the counting arguments of Information bounds for recovery','the counting bounds in Information bounds for recovery depend'],
  ('AtlasBecoming','Observational congruence and continuation'):['quotient developed in Observational congruence and continuation']}
 for ri,row in enumerate(rows):
  path=Path(row['path']);path=path if path.is_absolute() else R/path
  source_text=path.read_text(encoding='utf8')
  links=re.findall(r'\[([^\]]+)\]\(#([^\)]+)\)',source_text)
  grouped=collections.defaultdict(list)
  linked_word={}
  seen=collections.Counter()
  for label,anchor in links:
   target=targets[anchor]
   key=(row['id'],label);ordinal=seen[key];seen[key]+=1
   phrase=contextual[key][ordinal] if key in contextual else label
   if label=='equivalence' and 'The common definitions of [decorated occurrence and admissibility](#section-17-1), [equivalence](#section-17-2)' in source_text:
    assert anchor=='section-17-2' and ordinal==0
    phrase='admissibility, equivalence and question-relative sufficiency apply here.'
    linked_word[phrase]=label
   grouped[phrase].append(target)
  if not grouped:continue
  first=chapter_starts[row['id']]-1
  end=chapter_starts[rows[ri+1]['id']]-1 if ri+1<len(rows) else len(doc)
  for label,destinations in grouped.items():
   hits=[]
   key=norm(label)
   for pi in range(first,end):
    if key and key not in texts[pi]:continue
    page=doc[pi];text=page.get_textpage()
    needle=label
    if row['id']=='C13' and label=='retained-frame realization':
     # PDFium represents a printed hyphen at this line break by U+FFFE.
     logical=text.get_text_range();split=label.replace('-','\ufffe')
     assert logical.count(label)+logical.count(split)==1
     needle=split if split in logical else label
    finder=text.search(needle,match_case=True)
    while True:
     match=finder.get_next()
     if match is None:break
     start,count=match
     if label in linked_word:
      # Identify the exact linked word inside its source-declared introduction;
      # body uses of equivalence/equivalences are not additional source links.
      matched=text.get_text_range(start,count);word=linked_word[label]
      assert matched.count(word)==1
      start+=matched.index(word);count=len(word)
     raw=[text.get_rect(k) for k in range(text.count_rects(start,count))]
     # Chromium may expose a separate rectangle per glyph. Join only glyphs
     # on the same line, retaining a separate clickable box for a wrapped label.
     lines=[]
     for rect in raw:
      center=(rect[1]+rect[3])/2
      line=next((v for v in lines if abs(v[0]-center)<3.5),None)
      if line is None:lines.append([center,[rect]])
      else:line[1].append(rect)
     rects=[(min(x[0] for x in rr)-1,min(x[1] for x in rr)-1,max(x[2] for x in rr)+1,max(x[3] for x in rr)+1) for _,rr in lines]
     hits.append((pi,rects))
    finder.close();text.close();page.close()
   if len(hits)!=len(destinations):raise RuntimeError(f'{row["id"]}: ambiguous link text {label}: {len(hits)} versus {len(destinations)}')
   for (pi,rects),target in zip(hits,destinations):
    for rect in rects:pending.append((pi,tuple(rect),target['page']-1))
    records.append({'chapter':row['id'],'label':label,'source_page':pi+1,'target_anchor':target['anchor'],'target_page':target['page'],'rectangles':len(rects)})
 doc.close()
 if validate_only:
  return {'status':'PASS','explicit_cross_volume_references':len(records),'link_annotations':len(pending),'references':records,'source_sha256':sha(source),'pdf_mutated':False}
 original=PdfReader(source);writer=PdfWriter(original,incremental=True)
 for pi,rect,target in pending:
  annotation=Link(rect=rect,target_page_index=target)
  # Use an explicit local page object, rather than an unresolved numeric
  # destination, for an intra-document GoTo in an incremental writer.
  inserted=writer.add_annotation(page_number=pi,annotation=annotation)
  inserted[NameObject('/Dest')]=ArrayObject([writer.pages[target].indirect_reference,NameObject('/Fit')])
 writer.write(destination);writer.close();original.close()
 before=Path(source).read_bytes();after=Path(destination).read_bytes();assert after.startswith(before)
 verify=PdfReader(destination);page_ids={p.indirect_reference.idnum:i for i,p in enumerate(verify.pages)}
 for pi,rect,target in pending:
  matches=[]
  for a in verify.pages[pi].get('/Annots',[]):
   a=a.get_object();d=a.get('/Dest',a.get('/A',{}).get('/D'))
   if isinstance(d,list) and d and hasattr(d[0],'idnum') and page_ids.get(d[0].idnum)==target:matches.append(a)
  assert matches,(pi,target)
 verify.close()
 receipt={'status':'PASS','explicit_cross_volume_references':len(records),'link_annotations':len(pending),'original_pdf_prefix_preserved':True,'source_sha256':hashlib.sha256(before).hexdigest(),'linked_pdf_sha256':hashlib.sha256(after).hexdigest(),'references':records,'no_mathematical_or_page_content_changes':True}
 (R/'records/cross_volume_link_verification.json').write_text(json.dumps(receipt,indent=2),encoding='utf8')
 return receipt
