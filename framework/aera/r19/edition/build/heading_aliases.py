"""Resolve invisible section aliases against actual surviving source headings."""
from pathlib import Path
import json,re
def resolve_heading_aliases(root,section_destinations):
 root=Path(root);path=root/'records/RETIRED_ADMINISTRATIVE_HEADING_ALIASES.json'
 if not path.exists():return []
 records=json.loads(path.read_text(encoding='utf-8-sig'))['aliases'];live={x['anchor']:x for x in section_destinations}
 mapping={x['old_anchor']:x for x in records};assert len(mapping)==len(records),'Duplicate alias identity'
 manifest=json.loads((root/'chapter_manifest.json').read_text(encoding='utf8'))
 html='\n'.join(json.loads((root/r['prepared']).read_text(encoding='utf8'))['html'] for r in manifest)
 result=[]
 for row in records:
  old=row['old_anchor'];assert old not in live
  assert len(re.findall(r'<span id="'+re.escape(old)+r'"></span>',html))==1,('Missing or duplicate retired source anchor',old)
  assert not re.search(r'<h[1-6]\b[^>]*id="'+re.escape(old)+'"',html)
  target=row['target_anchor'];chain=[old]
  while target in mapping:
   assert target not in chain,('Cyclic heading alias',chain,target)
   chain.append(target);target=mapping[target]['target_anchor']
  assert target in live,('Alias has no surviving scientific heading',old,target)
  result.append({**row,'resolved_target_anchor':target,'alias_chain':chain+[target],'page':live[target]['page'],'bookmark_created':False,'source_span_verified':True})
 return result
