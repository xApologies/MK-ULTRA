"""Finite presentation-only keeps confirmed in the sealed candidate visual review.

No scientific source or mathematical token is edited. Rules affect only generated
browser input, and only the three explicitly reviewed chapter groups.
"""
from pathlib import Path
import hashlib,json,re

RULES={
 'Chirality':[dict(section='7.8',mode='proof_label',page=613)],
 'C17':[dict(section='32.95',mode='heading_intro',page=1881),dict(section='32.327',mode='heading_intro',page=2013)],
 'C19':[dict(section=s,mode='heading_intro',page=p) for s,p in [
  ('34.428',2422),('34.559',2533),('34.669',2612),('34.739',2660),
  ('34.835',2717),('34.836',2718),('34.857',2731),('34.864',2736),
  ('34.938',2783),('34.1134',2919),('34.1201',2965),('34.1410',3095),
  ('34.1588',3182),('34.1674',3218)]]}
RULES['C19'] += [dict(section='34.858',mode='heading_intro',page=2732),
                dict(section='34.1590',parent_section='34.1589',mode='heading_intro',page=3183)]

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def group_fingerprint(engine,chapters):
 data={'engine':engine,'chapters':[(x['id'],x['reader_sha256'],sha(x['prepared'])) for x in chapters]}
 selected={x['id']:RULES[x['id']] for x in chapters if x['id'] in RULES}
 if selected:data.update(presentation_keep_rules=selected,presentation_keep_implementation=sha(__file__))
 return hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()

def apply_layout_keeps(source,chapter):
 result=source;receipts=[];openers=[]
 for rule in RULES.get(chapter,[]):
  section=rule['section'];anchor='section-'+section.replace('.','-')
  pattern=r'<h([2-6])\b[^>]*\bid="'+re.escape(anchor)+r'"[^>]*>.*?</h\1>'
  headings=list(re.finditer(pattern,result,re.S));assert len(headings)==1,(chapter,section,'heading identity')
  h=headings[0];start=h.start();end=h.end()
  if rule['mode']=='proof_label':
   boundary=re.search(r'<h[1-6]\b',result[end:]);limit=end+boundary.start() if boundary else len(result)
   labels=list(re.finditer(r'<p><strong>Proof\.</strong></p>',result[end:limit]));assert len(labels)==1,(chapter,section,'proof identity')
   start=end+labels[0].start();end=end+labels[0].end();blocks=1
  else:blocks=2
  if rule.get('parent_section'):
   parent_anchor='section-'+rule['parent_section'].replace('.','-')
   parents=list(re.finditer(r'<h([2-6])\b[^>]*\bid="'+re.escape(parent_anchor)+r'"[^>]*>.*?</h\1>',result[:start],re.S))
   assert len(parents)==1 and not result[parents[0].end():start].strip(),(chapter,section,'adjacent parent heading')
   start=parents[0].start()
  for _ in range(blocks):
   following=re.match(r'\s*<p\b[^>]*>.*?</p>',result[end:],re.S)
   assert following,(chapter,section,'expected direct following paragraph')
   end+=following.end()
  snippet=result[start:end]
  opener=f'<div data-aera-layout-keep="{anchor}-{rule["mode"]}" style="break-inside: avoid; page-break-inside: avoid;">'
  closer='</div><!-- /aera-layout-keep -->'
  result=result[:start]+opener+snippet+closer+result[end:]
  openers.append(opener)
  receipts.append(dict(rule,chapter=chapter,original_fragment_sha256=hashlib.sha256(snippet.encode()).hexdigest(),scope='generated render input only; scientific bytes and math tokens retained'))
 unwrapped=result
 for opener in openers:unwrapped=unwrapped.replace(opener,'')
 unwrapped=unwrapped.replace('</div><!-- /aera-layout-keep -->','')
 assert unwrapped==source,'Keep wrappers must not change any pre-existing HTML bytes'
 assert re.findall(r'data-math-token="\d+"',source)==re.findall(r'data-math-token="\d+"',result)
 return result,receipts
