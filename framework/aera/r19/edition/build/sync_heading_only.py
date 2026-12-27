"""Apply approved heading-only edits to prepared HTML without parsing body math."""
from pathlib import Path
import collections,copy,hashlib,json,re,subprocess
R=Path(__file__).resolve().parents[1];W=R.parent;B=W.parent/'revision-01/edition'
PANDOC=R.parents[2]/'aera_publication/manuscript/vendor/pandoc/pandoc-3.14/pandoc.exe'
DIALECT='markdown-yaml_metadata_block-multiline_tables-simple_tables-grid_tables+tex_math_dollars-tex_math_single_backslash+raw_tex+raw_html'
TOKEN=re.compile(r'<span data-math-token="\d+"></span>')
ANCHOR=re.compile(r'\bid="((?:chapter|section)-[^"]+)"')
FIGURE=re.compile(r'<!-- ATLAS-BEGIN ([^ ]+) -->[\s\S]*?<!-- ATLAS-END \1 -->')
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def digest(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
def dump(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def heading_html(line):
 if line.startswith('<span '):
  assert re.fullmatch(r'<span id="section-[A-Za-z0-9-]+"></span>',line);return line
 assert re.fullmatch(r'#{1,6}\s+[^\n]+\s+\{#(?:section|chapter)-[^}]+\}',line)
 assert '$' not in line and '\\(' not in line and '\\[' not in line,'Mathematics in a changed heading requires separate handling'
 p=subprocess.run([str(PANDOC),'-f',DIALECT,'-t','html5','--wrap=none'],input=line+'\n',capture_output=True,text=True,encoding='utf8')
 if p.returncode:raise RuntimeError(p.stderr)
 result=p.stdout.strip();assert re.fullmatch(r'<h([1-6]) id="[^"]+">[^\n]*</h\1>',result)
 return result
def main():
 applied=load(W/'records/APPLIED_HEADING_EDITS.json');assert applied['status']=='PASS'
 proposal=load(Path(applied['patch_source']));assert sha(Path(applied['patch_source']))==applied['patch_source_sha256']
 rows=load(R/'chapter_manifest.json');baseline=load(B/'chapter_manifest.json');assert [x['id'] for x in rows]==[x['id'] for x in baseline]
 groups=collections.defaultdict(list)
 for x in applied['patches']:groups[x['relative_path']].append(x)
 pending=[];reports=[];html_changes=[]
 for row,oldrow in zip(rows,baseline):
  oldbytes=(B/row['path']).read_bytes();newbytes=(R/row['path']).read_bytes();assert sha(B/row['path'])==oldrow['reader_sha256']
  original=load(B/row['prepared']);current=load(R/row['prepared'])
  if row['path'] not in groups:
   assert oldbytes==newbytes and original==current;continue
  expected=oldbytes.decode('utf8');prepared=copy.deepcopy(original);changed=[]
  for p in groups[row['path']]:
   assert expected.count(p['before'])==1;expected=expected.replace(p['before'],p['after'],1)
   old=heading_html(p['before']);new=heading_html(p['after']);anchor=p['anchor']
   assert f'id="{anchor}"' in old and f'id="{anchor}"' in new
   assert prepared['html'].count(old)==1,(row['id'],p['patch_id'],'old prepared heading mismatch')
   prepared['html']=prepared['html'].replace(old,new,1)
   changed.append(dict(patch_id=p['patch_id'],anchor=anchor,before=old,after=new))
  assert expected.encode('utf8')==newbytes,'Source contains changes outside approved heading patches'
  restored=prepared['html']
  for c in reversed(changed):
   assert restored.count(c['after'])==1;restored=restored.replace(c['after'],c['before'],1)
  assert restored==original['html'],'Untouched HTML altered'
  assert prepared['math']==original['math'] and TOKEN.findall(prepared['html'])==TOKEN.findall(original['html'])
  assert ANCHOR.findall(prepared['html'])==ANCHOR.findall(original['html'])
  assert [m[0] for m in FIGURE.finditer(prepared['html'])]==[m[0] for m in FIGURE.finditer(original['html'])]
  assert current in [original,prepared],'Unexpected existing prepared modifications'
  update={**row,'reader_sha256':hashlib.sha256(newbytes).hexdigest(),'reader_bytes':len(newbytes),
   'section_count':len(re.findall(r'<h[2-6] id="section-',prepared['html'])),
   'revision_baseline_reader_sha256':oldrow['reader_sha256'],
   'equation_body_preservation':'r02 heading-only replacement; complete mathematical payload array and token order byte-for-byte equivalent after JSON decoding; body HTML exact.'}
  reports.append(dict(chapter=row['id'],patches=len(changed),baseline_prepared_sha256=sha(B/row['prepared']),math_payload_sha256=digest(original['math']),mathematical_records=len(original['math']),complete_math_array_unchanged=True,token_sequence_unchanged=True,untouched_html_exact=True,all_original_anchor_ids_retained=True,figure_blocks_exact=True))
  pending.append((update,prepared));html_changes.extend(changed)
 aliases=load(B/'records/RETIRED_ADMINISTRATIVE_HEADING_ALIASES.json')['aliases']
 for a in proposal['aliases']:aliases.append(dict(old_anchor=a['alias'],target_anchor=a['target'],reason=a['reason'],group_id=a['group_id'],revision='structural-r02'))
 assert len(aliases)==18 and len({x['old_anchor'] for x in aliases})==18
 for row,prepared in pending:dump(R/row['prepared'],prepared)
 updates={x['id']:x for x,_ in pending};dump(R/'chapter_manifest.json',[updates.get(x['id'],x) for x in rows])
 dump(R/'records/RETIRED_ADMINISTRATIVE_HEADING_ALIASES.json',dict(aliases=aliases,scope='Two inherited aliases plus sixteen r02 heading consolidations; no body changes.'))
 dump(R/'records/heading_only_prepared_sync.json',dict(status='PASS',baseline=str(B),edition=str(R),source_patch_receipt_sha256=sha(W/'records/APPLIED_HEADING_EDITS.json'),changed_chapters=[x['chapter'] for x in reports],heading_edits=len(html_changes),chapters=reports,exact_html_changes=html_changes,body_reparsed=False,math_arrays_changed=False,native_qmo_modified=False,pandoc=str(PANDOC),pandoc_sha256=sha(PANDOC),retired_heading_aliases=len(aliases)))
 print(json.dumps(dict(status='PASS',changed_chapters=[x['chapter'] for x in reports],heading_edits=len(html_changes),aliases=len(aliases),math_arrays_changed=False)))
if __name__=='__main__':main()
