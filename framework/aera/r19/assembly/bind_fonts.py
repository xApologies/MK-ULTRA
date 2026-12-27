"""Prepare exact vector wrappers under a computed family and weight binding."""
from checks import *
import base64
def bind():
 styles=[]
 fonts={}
 for name,weight in [('DejaVuSans.ttf',400),('DejaVuSans-Bold.ttf',700)]:
    path=W/'art12/fonts'/name
    fonts[name]=sha(path)
    data=base64.b64encode(path.read_bytes()).decode()
    styles.append("@font-face{font-family:'DejaVu Sans';font-weight:%s;src:url(data:font/ttf;base64,%s) format('truetype');}"%(weight,data))
 mode='<style>'+''.join(styles)+'</style>'
 files=[]
 for stem in ('AERA-V12-0107-r10.svg','AERA-V32-0174-r10.svg'):
    path=E/'assets/repaired'/stem
    src=path.read_text('utf8')
    assert 'font-family="DejaVu Sans, sans-serif"'in src and src.count('<desc id="desc">')==1
    rendered=src.replace('<desc id="desc">',mode+'<desc id="desc">',1)
    assert rendered.replace(mode,'')==src
    target=F/'volumes/render-art'/stem
    target.parent.mkdir(parents=True,exist_ok=True)
    if not target.exists()or target.read_bytes()!=rendered.encode():target.write_bytes(rendered.encode())
    files.append(dict(asset=stem,sha256=sha(path),transient_sha256=sha(target)))
 # Generate qR outputs independently from each tree's locked originals.
 import importlib.util
 spec=importlib.util.spec_from_file_location("render_qr",W/'art12/render_qr.py')
 mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 qr=mod.render(E,F/'volumes/render-art')
 for row in read(W/'art12/qr/renders.json'):
    r=qr[row['figure_id']]
    assert r['transient_sha256']==row['rendered_sha256']==sha(W/'art12/qr'/row['rendered'])
    assert r['sha256']==row['sha256'] and r['asset']==row['asset']
 dump(A/'BOUND_QR.json',qr)
 dump(A/'BOUND_FONT_FACES.json',dict(fonts=fonts,vectors=files))
if __name__=='__main__':bind()

