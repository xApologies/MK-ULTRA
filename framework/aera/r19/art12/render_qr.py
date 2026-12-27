"""Renderer-only correction for the qR, candidate-set and repeated guide/connector contacts. The approved edition remains untouched."""
from pathlib import Path
import re,hashlib,json
numbers='16.10 16.19 16.22 16.23 16.35 16.38 16.40 16.46 16.52 16.53 16.61 16.115 16.121 16.122 16.123 16.124 16.127 16.133 16.154 16.163 16.164 16.165'.split()
extras={'e7dcd4a68ccd08af6b1c7ea1a44cd6f39d77822cf7f7d195a989787be473a70f':'1.31','e0b6d67f66f9f2de16bca7252513e2342318821568b930d5b6e19a327eb20d4a':'31.18','9bb9fd7c6415cdf38b9873860617e560aa99e712141fd9ea1547793fd3370679':'31.75','23a11d2a9b40a7ef9cced8688667930f7678ff87247da37f871be86a8660f20b':'34.510','4b2ef2741b104f43355d4c146d128fb402f6a60ed79794c8b1215ef9c7a42640':'34.544'}
numbers+=list(extras.values())
def digest(b):return hashlib.sha256(b).hexdigest()
def corrected(raw):
 f=extras.get(digest(raw),'')
 if f=='1.31':
  s=raw.decode()
  for x in (347.684801,358.612446,365.147326,372.430874,379.963977):
   before='x="%.6f"'%x;after='x="%.6f"'%(x-46)
   assert s.count(before)==1
   s=s.replace(before,after)
  return s.encode()
 if f.startswith('31.'):
  s=raw.decode()
  for x in ('137.66505','288','438.33495'):
   old=f'M {x} 118.879251 L {x} 269.883836 '
   assert s.count(old)==1
   new=' '.join(f'M {x} {y0} L {x} {y1}'for y0,y1 in [('123.654268','151.435390'),('170.215418','187.509513'),('206.285624','223.583635'),('242.359747','269.883836')])
   s=s.replace(old,new)
  return s.encode()
 if f.startswith('34.'):
  from xml.etree import ElementTree as ET
  root=ET.fromstring(raw);s=raw.decode()
  paths=[x.get('d')for x in root.find('.//*[@id="surface1"]').iter('{http://www.w3.org/2000/svg}path')]
  assert len(paths)==17 and paths[3].startswith('M 141.120713 146.236113 C')
  new=['M 156.557076 146.236113 L 418.792924 146.236113',
       'M 413.593380 148.835885 L 418.792924 146.236113 L 413.593380 143.636341 Z',
       'M 434.879287 159.366353 L 434.879287 256.250438',
       'M 432.279515 251.050894 L 434.879287 256.250438 L 437.479059 251.050894 Z',
       'M 419.442924 270.030678 L 157.207076 270.030678',
       'M 162.406620 267.430906 L 157.207076 270.030678 L 162.406620 272.630450 Z',
       'M 141.120713 256.900438 L 141.120713 160.016353',
       'M 143.720485 165.215897 L 141.120713 160.016353 L 138.520941 165.215897 Z']
  for x,y in zip(paths[3:11],new,strict=True):
   assert s.count(x)==1
   s=s.replace(x,y)
  return s.encode()
 assert raw.count(b'239.062294 213.128683')==1
 out=raw
 for x in (b'267.28963',b'274.884929'):
  coord=b'x="'+x+b'" y="155.699625"'
  assert out.count(coord)==1 and out.count(coord.replace(b'155.',b'152.'))==0
  out=out.replace(coord,coord.replace(b'155.',b'152.'))
 assert len(out)==len(raw) and sum(u!=v for u,v in zip(raw,out))==2
 return out
def diagnostic634(raw):
 assert digest(raw)=='7fc480a0cbce3451eca1868212b1bd8ef0426d36238c136a4bb781227326cb9c'
 s=raw.decode()
 original="A positive constraint norm need not be conserved energy"
 updated=original.replace("norm","diagnostic")
 rx=r'<use xlink:href="#glyph13-(\d+)" x="([\d.]+)" y="23.320865"/>'
 refs=list(re.finditer(rx,s));codes={};advance={}
 assert len(refs)==len(original)==55
 for i,(letter,m) in enumerate(zip(original,refs)):
  assert codes.setdefault(letter,m[1])==m[1]
  if i+1<len(refs):advance.setdefault(letter,float(refs[i+1][2])-float(m[2]))
 advance['y']=advance['v']
 start,end=refs[0].start(),refs[-1].end()
 assert not re.sub(rx+r'|</?g[^>]*>|\s+','',s[start:end])
 x0=x=float(refs[0][2])
 scale=(544-x0)/sum(advance[c] for c in updated)
 assert .82<scale<1
 header=[f'<g transform="translate({x0} 23.320865) scale({scale:.9f}) translate(-{x0} -23.320865)">']
 for char in updated:
  header.append(f'  <use xlink:href="#glyph13-{codes[char]}" x="{x:.6f}" y="23.320865"/>')
  x+=advance[char]
 header.append('</g>')
 val=s[:start]+'\n'.join(header)+s[end:]
 import xml.etree.ElementTree as ET
 ET.fromstring(val)
 assert ''.join({v:k for k,v in codes.items()}[q[0]] for q in re.findall(rx,val))==updated
 return val.encode()
numbers.append('6.34')
def render(edition,directory):
 edition=Path(edition);directory=Path(directory);directory.mkdir(exist_ok=True,parents=True)
 records=json.loads((edition/'records/placements.json').read_text('utf-8-sig'));result={}
 for v in records:
  if v['figure_number'] not in numbers:continue
  path=edition/v['source_asset'];data=path.read_bytes();src=digest(data)
  assert src==v['asset_sha256']
  new=diagnostic634(data) if v['figure_number']=='6.34' else corrected(data);target=directory/path.name
  if not target.exists() or target.read_bytes()!=new:target.write_bytes(new)
  result[v['figure_id']]=dict(number=v['figure_number'],asset=v['source_asset'],basename=target.name,sha256=src,transient_sha256=digest(new))
 assert len(result)==len(numbers)
 return result
if __name__=='__main__':
 W=Path(__file__).resolve().parent.parent
 m=render(W/'edition',W/'art12/qr')
 (W/'art12/qr/renders.json').write_text(json.dumps([dict(figure_id=k,asset=v['asset'],sha256=v['sha256'],rendered=v['basename'],rendered_sha256=v['transient_sha256'],number=v['number'])for k,v in m.items()],indent=1),encoding='utf8')
 print(len(m))




