"""Continuous chapter rendering, without compilation-title or contents pages.

Each complete chapter is one bounded browser job. No arbitrary section boundary
creates a page break; the browser handles natural pagination within the chapter.
Group directories are retained only as internal assembly/cache identifiers.
"""
from pathlib import Path
import argparse, collections, hashlib, html, json, os, re, shutil, subprocess, sys
from pypdf import PdfReader,PdfWriter
import pypdfium2 as pdfium
from flow11 import transform
from layout_keep_rules import apply_layout_keeps
from heading_presentation import apply_heading_presentation
from flow_presentation import apply_flow_presentation
from nature_presentation import apply_nature_presentation
from editorial_presentation import group_fingerprint,apply_editorial_presentation
R=Path(__file__).resolve().parents[1]
NODE=os.environ.get('TOME_NODE',r'@PROFILE_ROOT@\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe')
PW=os.environ.get('TOME_PLAYWRIGHT',r'@PROFILE_ROOT@\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\node_modules\playwright-core')
BROWSER=os.environ.get('TOME_BROWSER',r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf8')
def extract(path):
 out=[]
 with pdfium.PdfDocument(path) as d:
  for p in d:
   t=p.get_textpage();out.append(t.get_text_range());t.close();p.close()
 return out
def chunks(prepared):
 # Complete chapter units eliminate the old 150 kB/32-figure artificial seams.
 return [prepared['html']]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--only',nargs='*');args=ap.parse_args()
 rows=json.loads((R/'chapter_manifest.json').read_text(encoding='utf8'));groups=collections.defaultdict(list)
 for x in rows:
  x={**x,'path':str(R/x['path']),'prepared':str(R/x['prepared'])}
  assert sha(x['path'])==x['reader_sha256'];groups[x['group']].append(x)
 os.environ.setdefault('AERA_LAYOUT',str((R/'build/bound.json').resolve()))
 os.environ.setdefault('AERA_TRIALS',(R/'build/choices11.json').read_text('utf-8'))
 discover=json.loads(os.environ['AERA_TRIALS']).get('discover',False)
 engine=sha(R/'build/render_engine.js')
 for group,items in groups.items():
  if args.only and group not in args.only:continue
  # R19: measured 3.05 GiB per prior tree incl. assets. Keep 48 GiB free on every volume, budget 12 GiB for concurrent prints.
  if shutil.disk_usage(R).free<48*1024**3:raise RuntimeError('48 GiB r19 private print reserve')
  work=R/'build/volumes'/group;work.mkdir(parents=True,exist_ok=True)
  out=R/'output/volumes'/f'{group}.pdf';out.parent.mkdir(parents=True,exist_ok=True)
  receipt=work/'receipt.json';fingerprint=group_fingerprint(engine,items)
  if receipt.exists() and out.exists():
   old=json.loads(receipt.read_text(encoding='utf8'))
   if old.get('layout_policy')=='complete-chapter-natural-flow-v1' and old['fingerprint']==fingerprint and old['pdf_sha256']==sha(out):print(group,'verified build reused',old['pages'],flush=True);continue
  units=[]
  for x in items:
   p=json.loads(Path(x['prepared']).read_text(encoding='utf8'))
   blocks=chunks(p)
   assert ''.join(blocks)==p['html']
   for n,block in enumerate(blocks):
    block,presentation_receipt=apply_heading_presentation(block,x['id'])
    block,keep_receipt=apply_layout_keeps(block,x['id'])
    block,flow_receipt=apply_flow_presentation(block,x['id'],p['math'])
    block,nature_receipt=apply_nature_presentation(block,x['id'],p['math'])
    block,editorial_receipt=apply_editorial_presentation(block,x['id'],p['math'])
    block,turns=transform(block,x['id'])
    if turns:write(work/f'{x["id"]}-turns.json',turns)
    if editorial_receipt:write(work/f'{x["id"]}-editorial-presentation-receipt.json',dict(status='PASS',records=editorial_receipt,canonical_prepared_sha256=sha(x['prepared']),reversible_layout_only=True))
    if nature_receipt:write(work/f'{x["id"]}-nature-presentation-receipt.json',dict(status='PASS',records=nature_receipt,canonical_prepared_sha256=sha(x['prepared']),reversible_layout_only=True))
    if flow_receipt:write(work/f'{x["id"]}-flow-presentation-receipt.json',dict(status='PASS',records=flow_receipt))
    if presentation_receipt:write(work/f'{x["id"]}-heading-presentation-receipt.json',dict(status='PASS',records=presentation_receipt))
    dest=work/f'{x["id"]}-{n+1:03d}.json';write(dest,{**p,'html':block})
    if keep_receipt:write(work/f'{x["id"]}-layout-keep-receipt.json',dict(status='PASS',source_prepared_sha256=sha(x['prepared']),render_prepared_sha256=sha(dest),keeps=keep_receipt,scientific_bytes_unchanged_after_removing_layout_wrappers=True))
    units.append(dict(chapter=x,part=n,prepared=dest,html=block))
  starts={};alltexts=[];metrics=[];pdfs=[]
  def render_unit(u,i):
   unit=work/f'unit-{i:03d}';unit.mkdir(exist_ok=True)
   pdf=unit/'reader.pdf';mp=unit/'metrics.json'
   chapter={**u['chapter'],'prepared':str(u['prepared'])}
   cfg=dict(measureOnly=discover,title='aera',headerText='aera | A Transduction Framework',chapters=[chapter],omitFront=True,continuousChapter=True,pdfPath=str(pdf),htmlPath=str(unit/'reader.html'),metricsPath=str(mp),playwrightCorePath=PW,browserExecutable=BROWSER)
   fp=hashlib.sha256(json.dumps({'group':fingerprint,'engine':engine,'prepared':sha(u['prepared']),'config':cfg},sort_keys=True).encode()).hexdigest();rp=unit/'receipt.json'
   if rp.exists() and pdf.exists():
    old=json.loads(rp.read_text())
    if old['fingerprint']==fp and old['sha256']==sha(pdf):return pdf,json.loads(mp.read_text(encoding="utf8")),json.loads((unit/'text.json').read_text(encoding='utf8'))
   write(unit/'config.json',cfg);print(group,'unit',i+1,'of',len(units),'rendering',flush=True)
   p=subprocess.run([NODE,str(R/'build/render_engine.js'),str(unit/'config.json')],capture_output=True,text=True,encoding='utf8')
   if p.returncode:raise RuntimeError(p.stderr[-10000:])
   met=json.loads(mp.read_text(encoding="utf8"))
   if discover:
    write(work/(u['chapter']['id']+'-discovery.json'),dict(id=u['chapter']['id'],engine=engine,source=sha(u['prepared']),fingerprint=fp,blocks=met['boundaries'],math=met['mathLayout']))
    return pdf,met,[]
   texts=extract(pdf)
   expected=len(re.findall(r'data-math-token="\d+"',u['html']))
   assert met['displayEquations']+met['inlineEquations']==expected
   bodytexts=[t.replace('aera | A Transduction Framework','').strip() for t in texts]
   assert all(bodytexts),'Unexpected empty scientific page'
   assert not any('Volume contents' in t or 'relative to this volume' in t for t in texts)
   first_heading=re.search(r'<h1\b[^>]*>(.*?)</h1>',u['html'],re.S)
   assert first_heading,'Chapter lacks its scientific heading'
   norm=lambda s:re.sub(r'\W+','',html.unescape(re.sub('<[^>]+>','',s)))
   assert norm(first_heading[1]) in norm(texts[0]),'Chapter heading is not on its opening scientific page'
   assert not met['mathLayout']['remainingOverflow']
   assert not any(f['horizontalOverflow'] or f['exceedsPageHeight'] for f in met['figureLayout']),('Figure layout requires review',group,i,[f for f in met['figureLayout'] if f['horizontalOverflow'] or f['exceedsPageHeight']])
   write(unit/'text.json',texts);write(rp,dict(fingerprint=fp,sha256=sha(pdf),pages=len(texts)))
   return pdf,met,texts
  for i,u in enumerate(units):
   pdf,met,texts=render_unit(u,i)
   if u['part']==0:starts[u['chapter']['id']]=len(alltexts)+1
   alltexts+=texts;metrics.append(met);pdfs.append(pdf)
   write(R/'checkpoints'/f'003-render-progress-{group}.json',dict(status='RENDERING',group=group,unit=i+1,units=len(units),completed_groups=[p.parent.name for p in (R/'build/volumes').glob('*/receipt.json')]))
  if discover:continue
  w=PdfWriter()
  for p in pdfs:w.append(str(p),import_outline=False)
  w.write(out);w.close()
  assert len(PdfReader(out).pages)==len(alltexts)
  assert sum(m['displayEquations']+m['inlineEquations'] for m in metrics)==sum(x['math_expressions'] for x in items)
  for x in items:assert sha(x['path'])==x['reader_sha256']
  chapter_receipts=[]
  for u,mpdf,met in zip(units,pdfs,metrics):
   x=u['chapter'];chapter_receipts.append(dict(chapter=x['id'],source=x['path'],source_sha256=x['reader_sha256'],prepared=str(u['prepared']),prepared_sha256=sha(u['prepared']),pdf=str(mpdf),pdf_sha256=sha(mpdf),pages=len(PdfReader(mpdf).pages),start_in_group=starts[x['id']],math_expressions=met['displayEquations']+met['inlineEquations'],figures=met['figures'],first_heading_on_opening_page=True,artificial_intra_chapter_boundaries=0,volume_front_pages=0))
  result=dict(group=group,engine_sha256=engine,layout_sha256=sha(os.environ['AERA_LAYOUT']),trial_options=json.loads(os.environ['AERA_TRIALS']),title=items[0]['group_title'],fingerprint=fingerprint,pdf=str(out),pdf_sha256=sha(out),pages=len(alltexts),chapter_starts=starts,chapter_ids=[x['id'] for x in items],displays=sum(m['displayEquations'] for m in metrics),inline_math=sum(m['inlineEquations'] for m in metrics),figures=sum(m['figures'] for m in metrics),no_blank_pages=True,math_render_count_verified=True,math_layout={'remainingOverflow':[],'units':len(units)},figure_layout=[f for m in metrics for f in m['figureLayout']],renderer_units=len(units),layout_policy='complete-chapter-natural-flow-v1',volume_front_pages=0,artificial_intra_chapter_boundaries=0,chapter_render_receipts=chapter_receipts)
  write(receipt,result);write(work/'page_text.json',alltexts);print(group,'COMPLETE',len(alltexts),'pages',flush=True)
 if not args.only:write(R/'records/volume_build_summary.json',[json.loads(p.read_text()) for p in (R/'build/volumes').glob('*/receipt.json')])
if __name__=='__main__':main()
