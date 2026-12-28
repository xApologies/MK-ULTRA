"""ER75. Exact finite tests of the retained-frame algebra. Python 3.10+.
The carrier, permutations and histories are controls, never inferred aera data.
--basis consumes the ER45 --basis export. --example NAME writes a control.
--case PATH tests a supplied schedule on the same 24-site control.
"""
import argparse, json
from pathlib import Path
from itertools import permutations, product
P = tuple(''.join(x) for x in permutations('012'))
I,T,R = '012','102','120'  # image strings, right factor acts first
def mul(x,y): return ''.join(x[int(j)] for j in y)
def inv(x): return ''.join(str(x.index(j)) for j in I)
def move(g,u,v): return mul(mul(v,g),inv(u))
def rel(g,x,y): return mul(mul(inv(y),g),x)
def check(ok,why):
    if not ok: raise ValueError(why)
edges=[(v+i,v+j) for v in (0,12) for i,j in
       ([(k,(k+1)%9) for k in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)])]
contacts=[(12,0),(14,2),(16,4),(15,1)]
edges+=contacts
ports=sorted({i for pair in contacts for i in pair})
examples={'interior':[(9,T),(21,R)],'paired':[(12,T),(0,T)],
          'anchored_return':[(9,T),(21,T),(9,T),(21,T)],
          'twist':[(12,T),(0,T)],'conjugated':[(12,T),(0,move(T,R,R))]}
def example(name):
    raw=[I]*34
    raw[12]=T
    raw[28]=R
    if name in ('twist','conjugated'): raw[30]=R
    return dict(frames=[I]*24,edges=raw,events=[dict(site=v,left=h,protected_equal=True)
                                                   for v,h in examples[name]])
def residual(r,g): return [rel(x,r[u],r[v]) for x,(u,v) in zip(g,edges)]
def replay(data):
    check(type(data)==dict and set(data)=={'frames','edges','events'},'case fields')
    for k,n in [('frames',24),('edges',34)]:
        a=data[k]
        check(type(a)==list and len(a)==n and all(x in P for x in a),k)
    check(type(data['events'])==list,'events')
    r,g=data['frames'][:],data['edges'][:]
    before=residual(r,g)
    hist=[]
    fixed=True
    anchored=True
    for e in data['events']:
        check(type(e)==dict and set(e)=={'site','left','protected_equal'},'event fields')
        m,h=e['site'],e['left']
        check(type(m)==int and 0<=m<24 and h in P and e['protected_equal'] is True,'primitive premises')
        hlist=[I]*24
        hlist[m]=h
        prior=r[m]
        r[m]=mul(h,prior)
        check(mul(r[m],inv(prior))==h,'primitive reconstruction')
        hist.append([m,prior,r[m],h])
        g=[move(x,hlist[u],hlist[v]) for x,(u,v) in zip(g,edges)]
        check(residual(r,g)==before,'relative transport')
        fixed &= g[-4:]==data['edges'][-4:]
        anchored &= all(r[i]==data['frames'][i] for i in ports)
    return dict(raw_final=g[-4:]==data['edges'][-4:],raw_every_step=fixed,
                anchored_every_step=anchored,endpoint_pair_restored=r==data['frames'] and g==data['edges'],
                relative_unchanged=before==residual(r,g),history_added=len(hist),history=hist,
                admission='external premise',scope='formal test only')
def loops(path):
    b=json.loads(Path(path).read_bytes())
    check(b['edges']==list(map(list,edges)) and b['root']==12 and
          set(b['cycles'])==set('A1 A2 A3 A4 B1 B2 B3 B4 r1 r2 r3'.split()),'ER45 carrier')
    def follow(w,g):
        a=12
        z=I
        for j in w:
            check(type(j)==int and 1<=abs(j)<=34,'edge number')
            k=abs(j)-1
            u,v=edges[k] if j>0 else edges[k][::-1]
            check(a==u,'path incidence')
            z=mul(g[k] if j>0 else inv(g[k]),z)
            a=v
        check(a==12 and w,'loop')
        return z
    for j in range(6):
        x=[P[(v+2*j)%6] for v in range(24)]
        g=[P[(k+3*j)%6] for k in range(34)]
        h=[P[(5*v+j)%6] for v in range(24)]
        y=list(map(mul,h,x))
        f=[move(z,h[u],h[v]) for z,(u,v) in zip(g,edges)]
        check(residual(x,g)==residual(y,f),'ER45 relative')
        for word in b['cycles'].values():
            a,d=follow(word,g),follow(word,f)
            check(d==move(a,h[12],h[12]),'based conjugation')
            check(follow(word,residual(x,g))==rel(a,x[12],x[12])==rel(d,y[12],y[12]),'ordered product')
    print('ER45 carrier matched. 34 edges, 11 rooted loops, 66 path checks passed.')
def verify():
    count=0
    for x,y,g,u,v in product(P,repeat=5):
        a,b=mul(u,x),mul(v,y)
        f=move(g,u,v)
        check(rel(f,a,b)==rel(g,x,y),'edge')
        check((mul(a,inv(x)),mul(b,inv(y)))==(u,v),'unique factors')
        check(mul(mul(b,rel(g,x,y)),inv(a))==f,'converse')
        count+=1
    fixed=0
    for g,u,v in product(P,repeat=3):
        same=move(g,u,v)==g
        check(same==(v==move(u,g,g)),'intertwining')
        check(not (same and ((u==I)!=(v==I))),'one endpoint')
        fixed+=same
    check(count==7776 and fixed==36,'counts')
    masks=anchors=0
    for changes in product([I,T],repeat=8):
        h=dict(zip(ports,changes))
        masks+=all(move(I,h[u],h[v])==I for u,v in contacts)
        anchors+=all(h[u]==I for u in ports)
    check((masks,anchors)==(16,1),'binary port counts')
    for name,expected in zip(examples,[(1,1,1,0),(1,0,0,0),(1,1,1,1),(0,0,0,0),(1,0,0,0)]):
        d=example(name)
        row=replay(d)
        check(tuple(row[k] for k in ('raw_final','raw_every_step','anchored_every_step','endpoint_pair_restored'))==expected,name)
        check(row['history_added']==len(d['events']) and row['relative_unchanged'],'record')
    for k,v in [('frames',[]),('edges',[I]*33+['000']),('site',24),('site',True),('left','000'),('protected_equal',False)]:
        d=example('interior')
        (d if k in d else d['events'][0])[k]=v
        try: replay(d)
        except ValueError: continue
        raise ValueError('bad input accepted')
    print('7,776 edge tests. 36 of 216 contact triples preserve raw transport.')
    print('256 port assignments, 16 final contact matches, 1 anchored assignment.')
    print('PASS. ER75 five histories and six rejections. Algebra only.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    flag=p.add_mutually_exclusive_group()
    flag.add_argument('--case',type=Path)
    flag.add_argument('--example',choices=list(examples))
    flag.add_argument('--basis',type=Path)
    a=p.parse_args()
    if a.case or a.example:
        print(json.dumps(replay(json.loads(a.case.read_bytes())) if a.case else example(a.example),indent=2))
    elif a.basis: loops(a.basis)
    else: verify()
