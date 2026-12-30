from dataclasses import replace
from fractions import Fraction as F

from pathlib import Path
import sys
from types import ModuleType

root = Path(__file__).resolve().parent
qmo = root / 'qmo'


def load_sources():
    """Use the original modules, including their own primitive checks."""
    names = ['configuration_lift', 'native_configuration_correspondence']
    saved = {name:sys.modules.get(name) for name in names}
    try:
        for name in names:
            source = qmo / (name + '.py.txt')
            mod = ModuleType(name)
            mod.__file__ = str(source)
            sys.modules[name] = mod
            exec(compile(source.read_text(encoding='utf-8'), str(source), 'exec'), vars(mod))
        fixture = qmo / 'test_native_configuration_correspondence.py.txt'
        lines = fixture.read_text(encoding='utf-8').splitlines()
        ns = {'F': F, 'm': mod}
        # Lines 34 through 49 contain only the original fixture definitions.
        exec(compile('\n'.join(lines[33:49]), str(fixture), 'exec'), ns)
        return mod, ns['c'], ns['states'], ns['kernel'], ns['sector']
    finally:
        for name, old in saved.items():
            if old is None:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = old



def audit():
    """Track raw incoming edges, delivered frames and occurrence words."""
    m,c,states,kernel,sector=load_sources()
    sector=replace(sector,horizon=1)
    assert c.marked=='u' and dict(c.nodes)==dict(u='a',v='b',w='c')
    def rho(x,k):
        return states[dict(x.nodes)[k]].rho
    def edge(x,k):
        return m.transport(x,('u',k))
    mul,inv=m.multiply,m.transpose
    rows=[(c,(),())]
    reads=changes=0
    for depth in range(1,5):
        layer=[]
        for x,path,obs in rows:
            r=m.correspondence_row(x,states,kernel,sector)
            assert len(r['outputs'])==3
            for y in r['outputs'].values():
                a,b=dict(x.nodes)['u'],dict(y.nodes)['u']
                assert y.marked==c.marked and y.history[:-1]==x.history
                assert y.history[-1].primitive_path==(a,b)
                h,=y.history[-1].frame_word
                assert x.edges==y.edges and m.validate_sector(y,states,kernel,sector)
                assert all(dict(y.nodes)[k]==dict(c.nodes)[k] for k in ('v','w'))
                for k in ('v','w'):
                    e,f=edge(x,k),edge(y,k)
                    assert mul(inv(f),e)==h
                    assert mul(e,rho(x,'u'))==mul(f,rho(y,'u'))==rho(c,k)
                    assert (e!=f)==(a!=b)
                    reads+=1
                    changes+=int(e!=f)
                layer.append((y,path+(b,),obs+(h,)))
        rows=layer
        assert len(rows)==3**depth==len({v for y,p,v in rows})
        assert len({v.history for v,_,_ in rows})==len(rows)
    from collections import Counter
    assert (reads,changes)==(240,160)
    for k in ('v','w'):
        assert sorted(Counter(edge(y,k) for y,_,_ in rows).values())==[27]*3
        assert sum(edge(y,k)==edge(c,k) for y,_,_ in rows)==27
    print('PASS Restricted fixture. 120 one-step extensions, 240 incident reads, 160 raw changes, 0 changes of delivered frame. At depth 4 each receiver sees 3 final matrices for 81 histories, each with 27 preimages.')
if __name__=='__main__':
    audit()

