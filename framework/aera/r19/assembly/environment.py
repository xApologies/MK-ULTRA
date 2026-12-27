from checks import *
import os,platform,subprocess,importlib.metadata as metadata
sys.path.insert(0,str(F))
from render_illustrated import NODE,PW,BROWSER
now=read(B/'edition/BUILD_ENVIRONMENT.json')
now['python'].update(version=sys.version,executable=sys.executable)
for k in now['packages']:now['packages'][k]=metadata.version(k)
now['platform']=platform.platform()
now['node']=subprocess.check_output([NODE,'--version'],text=True).strip()
now['playwright_core_version']=read(Path(PW)/'package.json')['version']
now['bundled_katex']=subprocess.check_output([NODE,'-p',"require("+json.dumps(str(F/'assets/katex/dist/katex.js'))+").version"],text=True).strip()
now['browser'].update(sha256=sha(BROWSER),bytes=Path(BROWSER).stat().st_size,file_version=subprocess.check_output(['powershell','-NoProfile','-Command',"(Get-Item -LiteralPath '"+BROWSER+"').VersionInfo.FileVersion"],text=True).strip())
for k in now['licensed_system_fonts']: k['sha256']=sha(Path('C:/Windows/Fonts')/k['filename'])
for k in now['verification']:now['verification'][k]=metadata.version(k)
now['runtime_scope']=now['runtime_scope'].replace('r15','r19')
dump(E/'BUILD_ENVIRONMENT.json',now)
print(now)
