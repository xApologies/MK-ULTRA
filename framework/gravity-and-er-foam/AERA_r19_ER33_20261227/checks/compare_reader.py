from pathlib import Path
import fitz, itertools,math,json
import sys,hashlib
if not __debug__ or len(sys.argv)!=2: raise ValueError("Run with a single r19 PDF argument, assertions on")
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=='2cb4a6d4c407b452f095d5625b49c360b214df82837ccfa12e09bc07b3669c34', 'Different reader, do not silently substitute'
d=fitz.open(src)
p=d[631]
# Reconstruct the left incidence diagram. No length information from the rendering.
box=fitz.Rect(132,156,246,243)
g={}
def xy(r):return tuple(round(x,3) for x in r)
for t in p.get_drawings():
 if not box.contains(t['rect']) or t['type']!='s' or len(t['items'])!=1:continue
 op,x,y=t['items'][0]
 assert op=='l'
 col=t['color']
 group='shell' if col[2]>.7 and col[0]<.5 else 'core' if col[0]<.5 else 'attach'
 g.setdefault(xy(x),{})[xy(y)]=g.setdefault(xy(y),{})[xy(x)]=group
edges=[(x,y,t) for x in g for y,t in g[x].items() if x<y]
assert len(edges)==15 and len(g)==12
shell=[x for x in g if 'shell' in g[x].values()]
assert len(shell)==9 and sum('core' in g[x].values() for x in g)==3
s0=min([x for x in shell if len(g[x])==3])
cyc=[s0]
for i in range(8):cyc.append(max([x for x in g[cyc[-1]] if x not in cyc and x in shell]))
assert cyc[-1] in g[cyc[0]]
labels={x:'s'+str(i) for i,x in enumerate(cyc)}
for x in g:
 if x not in shell:
  a,=[y for y in g[x] if y in shell]
  labels[x]='c'+str(cyc.index(a))
edges=[(labels[x],labels[y],t) for x,y,t in edges]
joins=sorted([sorted([x,y]) for x,y,t in edges if t=='attach'])
assert joins==[['c0','s0'],['c2','s2'],['c4','s4']]
perms=[]
cores=['c0','c2','c4']
induced=lambda m:{(frozenset([m[x],m[y]]),t) for x,y,t in edges}
identity={x:x for x in labels.values()}
for sense,shift,prm in itertools.product([1,-1],range(9),itertools.permutations(cores)):
 m={**dict(zip(cores,prm)),**{'s'+str(i):'s'+str((shift+sense*i)%9) for i in range(9)}}
 if induced(m)==induced(identity):perms.append(m)
def oriented(m):return all(m['s'+str((i+1)%9)]=='s'+str((int(m['s'+str(i)][1:])+1)%9) for i in range(9))
assert len(perms)==2 and sum(oriented(m) for m in perms)==1
assert sorted([x for x in identity if all(m[x]==x for m in perms)])==['c2','s2']
print('verified',joins,perms)
data=json.loads(Path(__file__).with_name('figure_6_8.json').read_text(encoding='utf-8'))
assert sorted(map(tuple,data['edges']))==sorted(edges) and data['sym']==perms and data['joins']==joins
print('Figure 6.8 adjacency and symmetries match the frozen reader.')
