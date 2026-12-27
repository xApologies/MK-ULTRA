"""Three explicitly authorized r03 lead/display keeps in browser input only.

The inherited r02 heading helper, scientific sources, mathematical arrays and
figure blocks are preserved. Rules are identified by section, exact lead and
numbered display, rather than by a global text substitution.
"""
from pathlib import Path
import hashlib,json,re
from heading_presentation import group_fingerprint as inherited_fingerprint
R=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rules():return json.loads((R/'records/R03_FLOW_KEEP_RULES.json').read_text(encoding='utf8'))['chapters']
def group_fingerprint(engine,chapters):
 base=inherited_fingerprint(engine,chapters)
 selected={x['id']:rules()[x['id']] for x in chapters if x['id'] in rules()}
 if not selected:return base
 return hashlib.sha256(json.dumps(dict(inherited=base,r03_flow_rules=selected,implementation=sha(__file__)),sort_keys=True).encode()).hexdigest()
def apply_flow_presentation(source,chapter,math_payloads=None):
 selected=rules().get(chapter,[])
 if not selected:return source,[]
 if math_payloads is None:
  row=next(x for x in json.loads((R/'chapter_manifest.json').read_text(encoding='utf8')) if x['id']==chapter)
  math_payloads=json.loads((R/row['prepared']).read_text(encoding='utf8'))['math']
 result=source;receipts=[];openers=[];closer='</div><!-- /aera-r03-flow-keep -->'
 for rule in selected:
  anchor=rule['section_anchor'];heading=list(re.finditer(r'<h([2-6])\b[^>]*\bid="'+re.escape(anchor)+r'"[^>]*>.*?</h\1>',result,re.S))
  assert len(heading)==1,(rule['id'],'section identity');end=heading[0].end()
  next_heading=re.search(r'<h[1-6]\b',result[end:]);limit=end+next_heading.start() if next_heading else len(result)
  lead=rule['lead_html'];scope=result[end:limit];assert scope.count(lead)==1,(rule['id'],'exact scoped lead identity')
  start=end+scope.index(lead);tail=start+len(lead)
  display=re.match(r'\s*<p><span data-math-token="(\d+)"></span></p>',result[tail:limit])
  assert display,(rule['id'],'expected immediately following display')
  token=int(display[1]);payload=math_payloads[token]
  assert payload['display'] is True and re.search(r'\\tag\s*\{'+re.escape(rule['equation'])+r'\}',payload['source']),(rule['id'],'expected numbered display identity')
  finish=tail+display.end();snippet=result[start:finish]
  opener=f'<div data-aera-r03-flow-keep="{rule["id"]}" style="break-inside: avoid; page-break-inside: avoid;">'
  result=result[:start]+opener+snippet+closer+result[finish:];openers.append(opener)
  receipts.append(dict(**rule,chapter=chapter,math_token=token,fragment_sha256=hashlib.sha256(snippet.encode()).hexdigest(),scope='generated browser input only'))
 restored=result
 for opener in openers:restored=restored.replace(opener,'')
 restored=restored.replace(closer,'')
 assert restored==source,'Flow wrappers changed canonical input'
 assert re.findall(r'data-math-token="\d+"',result)==re.findall(r'data-math-token="\d+"',source)
 return result,receipts
