from pathlib import Path
import sys
sys.path.insert(1,str(Path(__file__).resolve().parents[1]/"edition/build"))
from io import BytesIO
import json,hashlib,collections,textwrap,os,copy,re
from pypdf import PdfReader,PdfWriter
from editorial_presentation import group_fingerprint
from heading_aliases import resolve_heading_aliases
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor,white
from pypdf.generic import NameObject,ArrayObject,NullObject
from pypdf.generic import DecodedStreamObject,DictionaryObject
A=Path(__file__).resolve().parent
def read(p):return json.loads(Path(p).read_bytes())
def dump(p,d):
    p=Path(p)
    p.parent.mkdir(exist_ok=True,parents=True)
    p.write_bytes((json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode('utf8'))
R=Path(__file__).resolve().parents[1]/"edition"
FONT='Arial';BOLD='ArialBold'
BLUE=HexColor('#12334a');TEAL=HexColor('#2d6e79');INK=HexColor('#17242b')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def content_hashes(page):
 streams=page['/Contents']
 if not isinstance(streams,ArrayObject):streams=[streams]
 return [hashlib.sha256(stream.get_object()._data).hexdigest() for stream in streams]

def stamp(writer,footerreader):
 """Wrap each unmodified body stream in save/restore, then paint the original folio.

 No body operators or embedded vector glyphs are rewritten. Give the two folio
 font resources private page-local names and validate the font commands.
 """
 def attach(data):
  s=DecodedStreamObject();s.set_data(data)
  return writer._add_object(s)
 for n,page in enumerate(writer.pages,1):
  # pypdf 6.21 clones each stream reference in a Contents array as a
  # separate object. Use a page-local save to keep the writer population
  # consistent with that of the source during the navigation clone.
  prefix=attach(b'q\n')
  foot=footerreader.pages[n-1]
  resources=DictionaryObject(page['/Resources'])
  fonts=DictionaryObject(resources.get('/Font',DictionaryObject()).get_object())
  data=foot['/Contents'].get_data()
  mf=foot['/Resources']['/Font']
  assert set(mf)=={'/F1+0'},set(mf)
  for k,ref in mf.items():
   unique=NameObject('/AERAFolio'+str(k)[1:])
   assert unique not in fonts
   fonts[unique]=ref.clone(writer)
   data=data.replace(k.encode('ascii')+b' ',unique.encode('ascii')+b' ')
  assert b'/F1+0 ' not in data
  assert b'0 0 612 32 re' in data and (n==1 or b'('+str(n).encode()+b') Tj' in data)
  resources[NameObject('/Font')]=fonts
  page[NameObject('/Resources')]=resources
  original=page.raw_get('/Contents')
  refs=original.get_object()
  if not isinstance(refs,ArrayObject):refs=[original]
  page[NameObject('/Contents')]=ArrayObject([prefix,*refs,attach(b'\nQ\nq\n'+data+b'\nQ\n')])

def register_fonts():
 directory=Path(os.environ.get('TOME_FONT_DIR',str(Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts')))
 paths={FONT:Path(os.environ.get('TOME_FONT_REGULAR',str(directory/'arial.ttf'))),BOLD:Path(os.environ.get('TOME_FONT_BOLD',str(directory/'arialbd.ttf')))}
 for name,p in paths.items():
  if not p.is_file():raise FileNotFoundError(f'Missing licensed publication font: {p}. Set TOME_FONT_REGULAR and TOME_FONT_BOLD (and install the same Arial faces for Chromium).')
  pdfmetrics.registerFont(TTFont(name,str(p)))
 return {name:{'filename':p.name,'sha256':sha(p)} for name,p in paths.items()}

def load_volumes(rows):
 if not rows or len({x['id'] for x in rows})!=len(rows):raise RuntimeError('Empty or duplicate chapter manifest')
 volumes=[]
 for group in dict.fromkeys(x['group'] for x in rows):
  v=json.loads((R/'build/volumes'/group/'receipt.json').read_text(encoding='utf8'))
  expected=[x['id'] for x in rows if x['group']==group]
  if v['group']!=group or v['chapter_ids']!=expected:raise RuntimeError(f'{group}: receipt chapter order differs from current manifest')
  selected=[x for x in rows if x['group']==group]
  for x in selected:
   path=Path(x['path']);path=path if path.is_absolute() else R/path
   if sha(path)!=x['reader_sha256']:raise RuntimeError(f'{group}: source changed after render')
  def prepared_hash(x):
   p=Path(x['prepared']);return sha(p if p.is_absolute() else R/p)
  active=sha(R/'build/render_engine.js')
  engine=v.get('engine_sha256',active)
  if engine!=active:
   assert re.fullmatch(r'[0-9a-f]{64}',engine),group
   captured=R.parent/'evidence'/'engines'/(engine+'.js')
   assert captured.exists() and sha(captured)==engine,('Missing versioned rendering engine',group,engine)
  fingerprint=group_fingerprint(engine,[{**x,'prepared':str(R/x['prepared'])} for x in selected])
  if v['fingerprint']!=fingerprint:raise RuntimeError(f'{group}: volume is not the current verified source/renderer combination')
  # Fresh rebuilds and relocated working copies must use their own volume.
  local=R/'output/volumes'/f'{group}.pdf'
  if not local.is_file():raise FileNotFoundError(f'Missing local rebuilt volume: {local}')
  if sha(local)!=v['pdf_sha256']:raise RuntimeError(f'{group}: volume hash mismatch')
  if len(PdfReader(local).pages)!=v['pages']:raise RuntimeError(f'{group}: page-count mismatch')
  if set(v['chapter_starts'])!=set(expected) or any(not 1<=v['chapter_starts'][x]<=v['pages'] for x in expected):raise RuntimeError(f'{group}: invalid chapter page map')
  v['pdf']=str(local);volumes.append(v)
 return volumes
def wrapped(s,width,font=FONT,size=10):
 words=s.split();lines=[];line=''
 for w in words:
  new=(line+' '+w).strip()
  if pdfmetrics.stringWidth(new,font,size)>width and line:lines.append(line);line=w
  else:line=new
 if line:lines.append(line)
 return lines
def draw_foreword(c):
 """Exact supplied paragraphs; existing Arial, colors, 14pt leading and paragraph gap."""
 source=R/'front_matter/AERA_Foreword.md'
 raw=source.read_bytes()
 assert hashlib.sha256(raw).hexdigest()=='b2b43e15532a3ccca627f8091b9127b0f900db65b02ffccd78fd1c063a57b451'
 md=raw.decode('utf8');assert md.startswith('# Foreword\n\n')
 # The single final LF terminates the Markdown file; paragraph separators remain exact.
 body_markdown=md[len('# Foreword\n\n'):]
 if body_markdown.endswith('\n'):body_markdown=body_markdown[:-1]
 paras=body_markdown.split('\n\n')
 while paras and not paras[-1]:paras.pop()
 assert len(paras)==30 and all('\n' not in p for p in paras)
 c.setFillColor(BLUE);c.setFont(BOLD,19);c.drawString(48,732,'Foreword')
 y=690;page=2;placed=[]
 for index,paragraph in enumerate(paras,1):
  bold=paragraph.startswith('**') and paragraph.endswith('**')
  body=paragraph[2:-2] if bold else paragraph
  assert '**' not in body
  font=BOLD if bold else FONT
  lines=wrapped(body,516,font,10)
  assert ' '.join(lines)==body,'Unexpected source spacing would be altered'
  height=14*len(lines)
  if y-height+14<60:
   c.showPage();page+=1;y=732
  top=y;c.setFont(font,10);c.setFillColor(INK)
  for line in lines:c.drawString(48,y,line);y-=14
  placed.append({'paragraph':index,'physical_page':page,'text':body,'source_markdown':paragraph,'bold':bold,'font':font,'top_baseline':top,'last_baseline':y+14,'line_count':len(lines),'paragraph_gap':14})
  y-=14
 c.showPage()
 receipt={'source':str(source),'source_sha256':hashlib.sha256(raw).hexdigest(),'paragraph_count':30,'bold_paragraphs':[29,30],'physical_start_page':2,'physical_end_page':page,'foreword_pages':page-1,'paragraphs':placed,'source_bytes_preserved':True,'original_typography_preserved':True}
 (R/'records/foreword_layout.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf8')
 return page-1

def draw_abstract(c,start_page):
 """Author-supplied text, matching Arial body and heading styles; one new page."""
 source=R/'front_matter/AERA_Abstract.md';raw=source.read_bytes()
 assert hashlib.sha256(raw).hexdigest()=='7c7cc7fb01d9912fd31f035b64632d48184a76f0cf78ef7f81252620488a69f3'
 md=raw.decode('utf8');assert md.startswith('# Abstract\n\n')
 paras=md[len('# Abstract\n\n'):].rstrip('\n').split('\n\n');assert len(paras)==12 and all('\n' not in p for p in paras)
 c.setFillColor(BLUE);c.setFont(BOLD,19);c.drawString(48,732,'Abstract')
 y=690;placed=[]
 for i,paragraph in enumerate(paras,1):
  bold=paragraph.startswith('**') and paragraph.endswith('**');body=paragraph[2:-2] if bold else paragraph;assert '**' not in body
  font=BOLD if bold else FONT;lines=wrapped(body,516,font,10);assert ' '.join(lines)==body
  top=y;c.setFillColor(INK);c.setFont(font,10)
  for line in lines:assert y>=60,('Abstract overflow',i,y);c.drawString(48,y,line);y-=14
  placed.append({'paragraph':i,'physical_page':start_page,'text':body,'source_markdown':paragraph,'bold':bold,'font':font,'top_baseline':top,'last_baseline':y+14,'line_count':len(lines),'paragraph_gap':10})
  y-=10
 c.showPage()
 receipt={'source':str(source),'source_sha256':hashlib.sha256(raw).hexdigest(),'paragraph_count':12,'bold_paragraphs':[12],'physical_start_page':start_page,'physical_end_page':start_page,'abstract_pages':1,'paragraphs':placed,'font_size':10,'line_leading':14,'paragraph_gap':10,'source_text_preserved':True}
 (R/'records/abstract_layout.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf8')
 return 1

def front(path,rows,volumes,offset):
 title=json.loads((R/'front_matter/title_page.json').read_text(encoding='utf8'))
 c=canvas.Canvas(str(path),pagesize=(612,792),initialFontName=FONT);c.setTitle(title['pdf_title']);c.setAuthor(title['attribution'])
 c.setFillColor(BLUE);c.setFont(BOLD,50);c.drawCentredString(306,525,title['title'])
 c.setFillColor(TEAL);c.setFont(BOLD,21);c.drawCentredString(306,474,title['subtitle'])
 c.setFont(FONT,12);c.drawCentredString(306,400,title['attribution'])
 c.showPage();page=2
 foreword_count=draw_foreword(c)
 abstract_start=2+foreword_count;abstract_count=draw_abstract(c,abstract_start)
 guide_page=abstract_start+abstract_count
 c.showPage()  # The separately prepared one-page guide occupies this slot.
 page=guide_page+1;y=735
 def contents_header():
  nonlocal y
  c.setFillColor(BLUE);c.setFont(BOLD,19);c.drawString(48,735,'Contents');y=705
 contents_header();running=offset
 c.setFillColor(INK);c.setFont(FONT,10);c.drawString(48,y,'Foreword');c.drawRightString(564,y,'2');y-=14
 c.drawString(48,y,'Abstract');c.drawRightString(564,y,str(abstract_start));y-=14
 c.drawString(48,y,'Notation guide');c.drawRightString(564,y,str(guide_page));y-=14
 chapterstarts={};volumestarts={}
 for v in volumes:
  # Build groups are cache partitions, not reader-facing volumes. A single
  # chapter hierarchy follows the manifest, with Nature before the Graviton.
  volumestarts[v['group']]=running+1
  for cid in v['chapter_ids']:
   x=next(z for z in rows if z['id']==cid);p=running+v['chapter_starts'][cid];chapterstarts[cid]=p
   lines=wrapped(x['displayTitle'],475,FONT,9.5)
   if y-len(lines)*13<55:c.showPage();page+=1;contents_header()
   c.setFillColor(TEAL);c.setFont(FONT,9.5)
   for line in lines:c.drawString(48,y,line);y-=13
   c.drawRightString(564,y+13,str(p));y-=3
  running+=v['pages']
 note='The attachments reconstruct the r04 archive. The separate r19 source package rebuilds this edition.'
 if y<68 or pdfmetrics.stringWidth(note,FONT,10)>516:raise ValueError('Reflow the contents note with the final chapter entries.')
 c.setFillColor(TEAL);c.setFont(FONT,10);c.drawString(48,62,note)
 c.save();return page,chapterstarts,volumestarts
def main():
 rows=json.loads((R/'chapter_manifest.json').read_text(encoding='utf8'))
 fonts=register_fonts();volumes=load_volumes(rows)
 (R/'output').mkdir(parents=True,exist_ok=True);(R/'records').mkdir(parents=True,exist_ok=True)
 path=R/'build/front-matter.pdf';count=0
 for n in range(5):
  total,cs,vs=front(path,rows,volumes,count)
  if total==count:break
  count=total
 else:raise RuntimeError('Front pagination did not stabilize')
 w=PdfWriter();readers=[];hashes=[]
 # Build one explicit navigation tree after page import. Chunk-local browser
 # destination names are not a reliable cross-unit namespace.
 for src in [str(path)]+[v['pdf'] for v in volumes]:
  reader=PdfReader(src);readers.append(reader)
  for pi,page in enumerate(reader.pages):
   if str(src)==str(path) and pi==4:
    guide=PdfReader(R/'front_matter/Notation_Guide.pdf');readers.append(guide)
    assert len(guide.pages)==1
    page=guide.pages[0];assert list(map(float,page.mediabox))==[0,0,612,792]
   hashes.append(content_hashes(page))
   clean=copy.copy(page);clean.pop('/Annots',None);w.add_page(clean)
 dump(A/'rendered_streams.json',hashes)
 print('Imported and fingerprinted',len(hashes),'pages',flush=True)
 # One footer document shares the font resource across all pages.
 footerpath=R/'build/continuous-footers.pdf';c=canvas.Canvas(str(footerpath),pagesize=(612,792),initialFontName=FONT)
 for n in range(1,len(w.pages)+1):
  c.setFillColor(white);c.rect(0,0,612,32,fill=1,stroke=0)
  if n>1:
   c.setFillColor(HexColor('#607783'));c.setFont(FONT,7);c.drawRightString(564,19,str(n))
  c.showPage()
 c.save();footerreader=PdfReader(footerpath)
 stamp(w,footerreader)
 print('Continuous folios attached separately',flush=True)
 if '--control' in sys.argv:
  path=A/'tmp/control.pdf'
  assert not path.exists(),'Retain the original control'
  w.write(path);w.close()
  with PdfReader(path) as r:
   assert len(r.pages)==len(hashes) and len(r.pages)>6
  dump(A/'CONTROL_RECEIPT.json',dict(status='Control render. Continuous folios, complete text, figures and contents. No final navigation or attachments.',volumes=len(volumes),pages=len(hashes),chapters=cs,sha256=sha(path),streams=hashes,flow=sha(R/'build/r16_flow.json'),manifest=sha(R/'chapter_manifest.json'),assets=sha(A/'effective_figure_inputs.json')))
  return
 w.add_outline_item('Foreword',1)
 w.add_named_destination('foreword',1)
 layout=json.loads((R/'records/foreword_layout.json').read_text(encoding='utf8'))
 abstract_layout=json.loads((R/'records/abstract_layout.json').read_text(encoding='utf8'))
 w.add_outline_item('Abstract',abstract_layout['physical_start_page']-1)
 w.add_named_destination('abstract',abstract_layout['physical_start_page']-1)
 w.add_outline_item('Notation guide',abstract_layout['physical_end_page'])
 w.add_named_destination('notation-guide',abstract_layout['physical_end_page'])
 w.add_outline_item('Contents',abstract_layout['physical_end_page']+1)
 w.add_named_destination('contents',abstract_layout['physical_end_page']+1)
 bookmark_titles={x['source']:x['label'] for x in json.loads((A/'heading_titles.json').read_bytes())}
 section_destinations=[];unnumbered_destinations=[]
 for v in volumes:
  page_text=json.loads((R/'build/volumes'/v['group']/'page_text.json').read_text(encoding='utf8'))
  for cid in v['chapter_ids']:
   x=next(z for z in rows if z['id']==cid);chapter_outline=w.add_outline_item(x['displayTitle'],cs[cid]-1)
   w.add_named_destination('chapter-'+str(x['number']),cs[cid]-1)
   source=Path(x['path']);source=source if source.is_absolute() else R/source
   import re
   cursor=v['chapter_starts'][cid]-1
   heading_stack=[]
   for m in re.finditer(r'^(#{2,6})\s+([^\n]+)$',source.read_text(encoding='utf8'),re.M):
    numbered=re.match(r'((?:\d+|N)\.\d+)\s+(.+?)\s*\{#([^}]+)\}\s*$',m[2])
    if numbered:
     number=numbered[1];title=re.sub(r'[\$*_`]|\\[A-Za-z]+','',numbered[2]).strip();anchor=numbered[3]
     # Explicit plain labels preserve indices without raw math markup.
     if m[0] in bookmark_titles:
      no,title=bookmark_titles[m[0]].split(' ',1)
      assert no==number
     elif anchor=='section-28-25':
      assert numbered[2]=='BA-D12 --- Historical scalar `PastBand_d`'
      title=numbered[2].replace('`','')
     elif anchor=='section-32-391':
      assert numbered[2]==r'Historical $\mathrm{HelOp}$ Identification Bound'
      title=numbered[2].replace(r'$\mathrm{HelOp}$','HelOp')
     # PDF extraction preserves the section prefix when a title wraps.
     hit=next((i for i in range(cursor,len(page_text)) if re.search(r'(?m)^\s*'+re.escape(number)+r'\s+',page_text[i])),None)
     label=number+' '+title
    else:
     assert '{#' not in m[2],('Unexpected non-numbered persistent heading',cid,m[2])
     number=None;anchor=None;title=re.sub(r'[\$*_`]|\\[A-Za-z]+','',m[2]).strip();label=title
     normalized=lambda value:re.sub(r'\s+','',value)
     hit=next((i for i in range(cursor,len(page_text)) if normalized(title) in normalized(page_text[i])),None)
    if hit is None:raise RuntimeError('Heading navigation not found: '+cid+' '+label)
    cursor=hit;absolute=vs[v['group']]-1+hit
    level=len(m[1])
    while heading_stack and heading_stack[-1]['level']>=level:heading_stack.pop()
    parent_outline=heading_stack[-1]['outline'] if heading_stack else chapter_outline
    parent_anchor=heading_stack[-1]['anchor'] if heading_stack else 'chapter-'+str(x['number'])
    section_outline=w.add_outline_item(label,absolute,parent=parent_outline)
    heading_stack.append({'level':level,'outline':section_outline,'anchor':anchor})
    entry={'chapter':cid,'title':title,'page':absolute+1,'heading_level':level,'parent_anchor':parent_anchor}
    if numbered:section_destinations.append({**entry,'section':number,'anchor':anchor})
    else:unnumbered_destinations.append({**entry,'numbered_identity_invented':False})
 for x in section_destinations:w.add_named_destination(x['anchor'],x['page']-1)
 aliases=resolve_heading_aliases(R,section_destinations)
 for item in aliases:w.add_named_destination(item['old_anchor'],item['page']-1)
 (R/'records/retired_administrative_alias_verification.json').write_text(json.dumps({'status':'PASS','aliases':aliases,'scientific_text_added':False},indent=2),encoding='utf8')
 (R/'records/unnumbered_heading_navigation.json').write_text(json.dumps(unnumbered_destinations,indent=2,ensure_ascii=False),encoding='utf8')
 title=json.loads((R/'front_matter/title_page.json').read_text(encoding='utf8'))
 w.add_metadata({'/Title':title['pdf_title'],'/Author':title['attribution'],'/Subject':title['subtitle'],'/Producer':'KaTeX, Chromium, ReportLab and pypdf','/Keywords':'aera, transduction, gravitation','/AERAAtlasPlates':str(len(json.loads((R/'records/placements.json').read_text(encoding='utf8'))))})
 destination=R/'build/AERA_Illustrated_Scientific_Edition_unbound.pdf'
 # The pages already use their original compressed streams. No temporary page
 # merge streams, recompression or coalescing are necessary.
 compact=R/'build/master-compact.pdf';w.write(compact)
 print('Saved compact master',flush=True)
 context={'front_matter_pages':count,'chapter_start_pages':cs,'volume_start_pages':vs,'assembly_fonts':fonts,'sections':section_destinations,'administrative_anchor_aliases':aliases,'unnumbered_headings':unnumbered_destinations,'compact_sha256':sha(compact),'actual_pages':len(w.pages),'reader_hierarchy':'one master contents and chapter hierarchy; internal build groups have no visible front matter','chapter_order':[x['id'] for x in rows],'nature_before_graviton':cs['Nature']<cs['Graviton']}
 (R/'records/assembly_context.json').write_text(json.dumps(context,indent=2,ensure_ascii=False),encoding='utf8')
 (R/'records/section_navigation.json').write_text(json.dumps(section_destinations,indent=2,ensure_ascii=False),encoding='utf8')
 dump(A/'compact_checkpoint.json',dict(pages=len(w.pages),cs=cs,vs=vs,front=count,sha256=context['compact_sha256']))
 dump(A/'expected_offsets.json',dict(groups=vs,chapters=cs,pages=len(w.pages)))
 compact_pages=['']*count
 for v in volumes:compact_pages+=read(R/'build/volumes'/v['group']/'page_text.json')
 dump(A/'compact_text.json',compact_pages)
 from link_pdf_sections import add_cross_volume_links
 link_targets=section_destinations+[{'anchor':a['old_anchor'],'page':a['page']} for a in aliases]
 link_receipt=add_cross_volume_links(compact,destination,rows,cs,link_targets)
 rec={'pdf':str(destination),'sha256':sha(destination),'actual_pages':len(w.pages),'front_matter_pages':count,'chapters':len(rows),'volume_count':len(volumes),'chapter_start_pages':cs,'volume_start_pages':vs,'volumes':[{'group':v['group'],'title':v['title'],'pages':v['pages']} for v in volumes],'assembly_fonts':fonts,'attachments_pending':True,'source_links_restored':link_receipt['explicit_cross_volume_references'],'visual_links_pending':True}
 (R/'records/master_assembly.json').write_text(json.dumps(rec,indent=2,ensure_ascii=False),encoding='utf8');print(json.dumps({k:v for k,v in rec.items() if k not in ('chapter_start_pages','volume_start_pages','volumes')}))
 (R/'records/section_navigation.json').write_text(json.dumps(section_destinations,indent=2,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':
 if (Path(__file__).resolve().parent/'ASSEMBLY_HOLD').exists():raise SystemExit('Prior reader held for coordinated caption updates.')
 main()
