"""Resume only navigation after the completed, hash-verified PDF assembly."""
from pathlib import Path
import json
from assemble_master import load_volumes,sha
from link_pdf_sections import add_cross_volume_links
R=Path(__file__).resolve().parents[1]
rows=json.loads((R/'chapter_manifest.json').read_text(encoding='utf8'))
v=load_volumes(rows)
c=json.loads((R/'records/assembly_context.json').read_text(encoding='utf8'))
src=R/'build/master-compact.pdf';assert sha(src)==c['compact_sha256']
dest=R/'build/AERA_Illustrated_Scientific_Edition_unbound.pdf'
targets=c['sections']+[{'anchor':a['old_anchor'],'page':a['page']} for a in c.get('administrative_anchor_aliases',[])]
links=add_cross_volume_links(src,dest,rows,c['chapter_start_pages'],targets)
r=dict(pdf=str(dest),sha256=sha(dest),actual_pages=c['actual_pages'],front_matter_pages=c['front_matter_pages'],
 chapters=len(rows),volume_count=len(v),chapter_start_pages=c['chapter_start_pages'],volume_start_pages=c['volume_start_pages'],
 volumes=[dict(group=x['group'],title=x['title'],pages=x['pages']) for x in v],assembly_fonts=c['assembly_fonts'],attachments_pending=True,
 source_links_restored=links['explicit_cross_volume_references'],visual_links_pending=True,
 assembly_resumed_from_verified_compact_pdf=True)
(R/'records/master_assembly.json').write_text(json.dumps(r,indent=2,ensure_ascii=False),encoding='utf8')
(R/'records/section_navigation.json').write_text(json.dumps(c['sections'],indent=2,ensure_ascii=False),encoding='utf8')
print(json.dumps({k:x for k,x in r.items() if k not in ['volumes','chapter_start_pages','volume_start_pages']}))
