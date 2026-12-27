"""Finite r02 heading keeps and invisible aliases, in generated browser input only."""
from pathlib import Path
from html.parser import HTMLParser
import hashlib,json,re
from layout_keep_rules import group_fingerprint as inherited_fingerprint
R=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rules():return json.loads((R/'records/HEADING_PRESENTATION_RULES.json').read_text(encoding='utf8'))['chapters']
def group_fingerprint(engine,chapters):
 base=inherited_fingerprint(engine,chapters);selected={x['id']:rules()[x['id']] for x in chapters if x['id'] in rules()}
 if not selected:return base
 return hashlib.sha256(json.dumps(dict(inherited=base,heading_presentation=selected,implementation=sha(__file__)),sort_keys=True).encode()).hexdigest()
class Blocks(HTMLParser):
 def __init__(self,source):
  super().__init__(convert_charrefs=False);self.source=source;self.offsets=[0];self.stack=[];self.nodes=[];self.current=None
  for m in re.finditer('\n',source):self.offsets.append(m.end())
  self.feed(source);self.close();assert not self.stack,('Unbalanced prepared HTML',self.stack[-10:])
 def char_offset(self):
  line,col=self.getpos();return self.offsets[line-1]+col
 def handle_starttag(self,tag,attrs):
  if tag in {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}:
   if not self.stack:self.nodes.append(dict(tag=tag,start=self.char_offset(),end=self.char_offset()+len(self.get_starttag_text()),attrs=dict(attrs)))
   return
  if not self.stack:self.current=dict(tag=tag,start=self.char_offset(),attrs=dict(attrs))
  self.stack.append(tag)
 def handle_startendtag(self,tag,attrs):
  if not self.stack:self.nodes.append(dict(tag=tag,start=self.char_offset(),end=self.char_offset()+len(self.get_starttag_text()),attrs=dict(attrs)))
 def handle_endtag(self,tag):
  assert self.stack and self.stack[-1]==tag,('Unexpected closing tag',tag,self.stack[-5:])
  self.stack.pop()
  if not self.stack:
   self.current['end']=self.source.index('>',self.char_offset())+1;self.nodes.append(self.current);self.current=None
def apply_heading_presentation(source,chapter):
 rule=rules().get(chapter)
 if not rule:return source,[]
 result=source;aliases=set(rule['aliases']);active=set(rule['surviving_headings']);hidden=[]
 for anchor in sorted(aliases):
  old=f'<span id="{anchor}"></span>';new=f'<span id="{anchor}" style="display: none;"></span>'
  assert result.count(old)==1;result=result.replace(old,new,1);hidden.append((old,new))
 nodes=Blocks(result).nodes;intervals=[];found=set()
 for i,n in enumerate(nodes):
  anchor=n['attrs'].get('id')
  if anchor not in active:continue
  assert n['tag'] in {'h2','h3','h4','h5','h6'};found.add(anchor)
  if any(start<=n['start']<end for start,end,_ in intervals):continue
  j=i+1;included=[anchor]
  while j<len(nodes):
   q=nodes[j];qid=q['attrs'].get('id')
   if q['tag'].startswith('h') and q['tag'] in {'h2','h3','h4','h5','h6'}:
    if qid in active:included.append(qid)
    j+=1;continue
   if q['tag']=='span' and qid in aliases:j+=1;continue
   if q['tag']=='hr':j+=1;continue
   break
  assert j<len(nodes),'Heading has no following substantive content'
  q=nodes[j];text=re.sub('<[^>]+>','',result[q['start']:q['end']]).strip()
  while (q['tag']=='p' and 'data-math-token=' not in result[q['start']:q['end']] and
         (text.rstrip().endswith(':') and len(text)<180 or text.casefold() in {'let','define','proof.','proof','definition','where','then','because','introduce'})):
   j+=1;assert j<len(nodes) and nodes[j]['tag'] not in {'h1','h2','h3','h4','h5','h6'},('Bare lead has no following block',anchor)
   q=nodes[j];text=re.sub('<[^>]+>','',result[q['start']:q['end']]).strip()
  intervals.append((n['start'],q['end'],dict(anchor=anchor,covered_headings=included,first_substantive_tag=q['tag'],first_substantive_preview=text[:180])))
 assert found==active,('Affected heading not at prepared root',sorted(active-found))
 receipts=[];openers=[];closer='</div><!-- /aera-r02-heading-keep -->'
 for start,end,record in reversed(intervals):
  snippet=result[start:end];opener=f'<div data-aera-r02-heading-keep="{record["anchor"]}" style="break-inside: avoid; page-break-inside: avoid;">'
  result=result[:start]+opener+snippet+closer+result[end:];openers.append(opener)
  receipts.append(dict(record,fragment_sha256=hashlib.sha256(snippet.encode()).hexdigest()))
 restored=result
 for opener in openers:restored=restored.replace(opener,'')
 restored=restored.replace(closer,'')
 for old,new in hidden:restored=restored.replace(new,old)
 assert restored==source,'Presentation pass changed canonical content'
 assert re.findall(r'data-math-token="\d+"',source)==re.findall(r'data-math-token="\d+"',result)
 return result,[dict(chapter=chapter,hidden_aliases=sorted(aliases),heading_keeps=list(reversed(receipts)),canonical_html_exactly_recovered=True)]
