"""Two inspected Nature flow keeps; canonical source and mathematics stay intact."""
from pathlib import Path
import hashlib,json,re
from flow_presentation import group_fingerprint as inherited_fingerprint
R=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rules():return json.loads((R/'records/NATURE_FLOW_KEEP_RULES.json').read_text(encoding='utf8'))['chapters']
def group_fingerprint(engine,chapters):
 base=inherited_fingerprint(engine,chapters);selected={x['id']:rules()[x['id']] for x in chapters if x['id'] in rules()}
 if not selected:return base
 return hashlib.sha256(json.dumps(dict(inherited=base,nature_flow_rules=selected,implementation=sha(__file__)),sort_keys=True).encode()).hexdigest()
def apply_nature_presentation(source,chapter,math_payloads):
 selected=rules().get(chapter,[])
 if not selected:return source,[]
 result=source;receipts=[];openers=[];closer='</div><!-- /aera-nature-flow-keep -->'
 for rule in selected:
  exact=rule['exact_html'];assert result.count(exact)==1,(rule['id'],'exact fragment match')
  ordinal=rule['display_math_token'];m=math_payloads[ordinal]
  assert m['display'] is True and re.search(r'\\tag\{'+re.escape(rule['equation'])+r'\}',m['source'])
  assert exact.endswith(f'<p><span data-math-token="{ordinal}"></span></p>')
  opener=f'<div data-aera-nature-flow-keep="{rule["id"]}" style="break-inside: avoid; page-break-inside: avoid;">'
  result=result.replace(exact,opener+exact+closer,1);openers.append(opener)
  receipts.append(dict(id=rule['id'],section_anchor=rule['section_anchor'],equation=rule['equation'],display_math_token=ordinal,kind=rule['kind'],fragment_sha256=hashlib.sha256(exact.encode()).hexdigest(),scope='Generated browser input only; no scientific source or math-array edit'))
 restored=result
 for opener in openers:restored=restored.replace(opener,'')
 restored=restored.replace(closer,'')
 assert restored==source
 assert re.findall(r'data-math-token="\d+"',result)==re.findall(r'data-math-token="\d+"',source)
 return result,receipts
