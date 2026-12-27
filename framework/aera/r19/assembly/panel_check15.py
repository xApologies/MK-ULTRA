"""Check r15 → r19 presentation equivalence for text-only boxed statements."""
from checks import *
from blocks11 import pdf
def fields(edition):
 out={}
 for row in read(edition/'chapter_manifest.json'):
  for k,x in enumerate(read(edition/row['prepared'])['math']):
   if not x['display']:continue
   s=re.sub(r'\\tag\*?\{[^}]+\}|\\(?:begin|end)\{equation\*?\}|\\label\{[^}]*\}|\\(?:notag|nonumber)\b','',x['source']).strip()
   q=re.fullmatch(r'\\boxed\{\\(text|textbf)\{([^{}\\]+)\}\}\s*[.,]?',s)
   if q:out[(row['id'],str(k))]=(q[2],x['source'])
 return out
def compact(s):return re.sub(r'[\s\u200b]','',s)
osrc=fields(B/'edition');src=fields(E);assert src==osrc and len(src)==15
measured=[]
with pdf.open(REF)as old,pdf.open(OUT)as current:
 for root,d in [(B,old),(W,current)]:
  maps=read(root/'assembly/math_locations.json')
  for (ch,k),(body,source) in src.items():
   mark=maps[ch][k];b,=mark['boxes']
   clip=pdf.Rect(b[1:])+(-11,-7,11,7)
   page=d[b[0]-1];printed=page.get_text(clip=clip)
   assert compact(body) in compact(printed) and '('+mark['tag']+')' in compact(printed),(ch,k,printed,body)
   pix=page.get_pixmap(matrix=pdf.Matrix(2,2),clip=clip,annots=False)
   r=dict(key=ch+'#'+k,tag=mark['tag'],source=source,version='r15'if root==B else 'r19',page=b[0],printed=printed,box=list(clip),pixel_sha256=hashlib.sha256(pix.samples).hexdigest())
   if root==W:
    dest=A/'warning_ink'/('panel-'+mark['tag']+'.png')
    pix.save(dest);r.update(path=dest.relative_to(A).as_posix(),sha256=sha(dest))
   measured.append(r)
dump(A/'PANEL_CHECK.json',dict(before=sha(REF),after=sha(OUT),checks=measured))
print([q['tag']for q in measured if q['version']=='r19'])
