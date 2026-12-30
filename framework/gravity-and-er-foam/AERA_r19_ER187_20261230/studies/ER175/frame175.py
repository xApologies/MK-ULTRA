"""Recheck the inherited GR QMO fixed-frame diagnostic by primitive event.

No source data or weights are edited. A corridor name is only the wrapper's
scope check. This is not a simulation of T7 or R2 and does not realize P1.
Run with Python 3.11+ and assertions enabled.
"""
import ast
import copy
from fractions import Fraction as F
from pathlib import Path
import sys
from types import ModuleType
from unittest.mock import patch


ROOT = Path(__file__).resolve().parent / 'qmo'


def read(module):
    return (ROOT / (module+'.py.txt')).read_text(encoding='utf-8')


def module(name):
    m = ModuleType(name)
    m.__file__ = str(ROOT / (name+'.py.txt'))
    sys.modules[name] = m
    exec(compile(read(name), m.__file__, 'exec'), m.__dict__)
    return m


def fixture(m):
    # Load only the original test's data definitions and scope declaration.
    main, = [f for f in ast.parse(read('test_corridor_geometry')).body
             if getattr(f,'name',None)=='main']
    setup = [n for n in main.body if isinstance(n,ast.Assign) and 51<=n.lineno<=60]
    assert [n.lineno for n in setup]==[51,52,54,56,57,58]
    env = dict(F=F, copy=copy, m=m, f=m.frame)
    exec(compile(ast.Module(setup, type_ignores=[]),'test_corridor_geometry.py.txt','exec'), env)
    call, = [n for n in ast.walk(main) if isinstance(n,ast.Call) and n.lineno==63]
    declaration, = [ast.literal_eval(a.value) for a in call.keywords
                    if a.arg=='retained_sector_declaration']
    return env,declaration


def three_sites(f):
    # The diagnostic has two genuinely distinct unmarked slots v,w.
    # Its marked 'u' is a test label and has no correspondence to P1.
    from dataclasses import replace
    data = ast.parse(read('test_native_configuration_correspondence'))
    data.body=[x for x in data.body if 34<=x.lineno<=49]
    env=dict(F=F,m=f)
    exec(compile(data,'test_native_configuration_correspondence.py.txt','exec'),env)
    start=env['c']
    states,kernel=env['states'],env['kernel']
    # Original horizon-one mode in the same test, line 106.
    sector=replace(env['sector'],horizon=1)
    S=set(sector.block)
    assert S=={'a','b','c'}
    back=dict(start.nodes)
    assert back=={'u':'a','v':'b','w':'c'} and start.marked=='u'
    prior=start.history
    assert len(prior)==1 and prior[0].primitive_path==('a','b','a')
    layers=[[start]]
    common=[]
    pathsets=[]
    n=0
    for depth in range(4):
        assert len(layers[-1])==3**depth
        after=[]
        for c in layers[-1]:
            k=dict(c.nodes)['u']
            row=f.correspondence_row(c,states,kernel,sector)
            paths=set(row['events'])
            assert paths=={(k,j) for j in S}
            pathsets.append(paths)
            local=set()
            for nextc in row['outputs'].values():
                assert f.validate_sector(nextc,states,kernel,sector)
                n+=1
                assert nextc.history[:-1]==c.history
                assert nextc.history[:len(prior)]==prior
                assert nextc.marked==c.marked==start.marked
                nodes=dict(nextc.nodes)
                assert all(nodes[v]==back[v] for v in ('v','w'))
                assert states[nodes['u']].chirality==states['a'].chirality
                assert states[nodes['u']].layer==states['a'].layer
                for a in ('v','w'):
                    for b in ('v','w'):
                        expected=f.multiply(states[back[b]].rho,f.transpose(states[back[a]].rho))
                        direct=(a,b) if a!=b else (a,)
                        for path in (direct,(a,'u',b),(a,'u','u',b)):
                            assert f.transport(nextc,path)==expected==f.transport(start,path)
                assert nextc.history[-1].primitive_path==(k,nodes['u'])
                h,=nextc.history[-1].frame_word
                local.add(h)
                after.append(nextc)
            common.append(local)
        assert len({s.history for s in after})==3**(depth+1)
        layers.append(after)
    assert n==120
    assert not set.intersection(*pathsets)
    assert set.intersection(*common)=={f.I}
    # Test fixed source vs all three source states.
    family=[c for c in layers[3] if dict(c.nodes)['u']=='a']
    assert len(family)==9 and len({f.endpoint_key(c) for c in family})==1
    # The prior is fixed. Distinct immediately preceding uses can be read
    # from individual full words and cannot be recovered from equal receipts.
    assert len({c.history[-1] for c in family})==3
    observations=[]
    for src in family:
        row=f.correspondence_row(src,states,kernel,sector)
        assert set(row['events'])=={('a',j) for j in S}
        observations.append(row['row']['event_receipts'])
        for out in row['outputs'].values():
            assert out.history[-2]==src.history[-1]
            assert out.history[:-1]==src.history
    assert all(obs==observations[0] for obs in observations)
    restored=[c for c in layers[-1] if f.endpoint_key(c)==f.endpoint_key(start)]
    assert len(restored)==27
    # Only count the NEW steps. The fixture already carries a composite loop.
    assert sum(all(r.primitive_path==('a','a') for r in c.history[len(prior):])
               for c in restored)==1
    print('PASS Three-site diagnostic. Across all 120 extensions, direct and via-mark transport between unmarked endpoints agrees with the original. Both directions, returns and an intermediate marked self-edge were checked.')
    print('PASS Three-site diagnostic. 40 prefixes, 120 extensions. The unmarked v and w labels survive every prefix. Across all three marked source states, no common directed pair and only the identity frame matrix are shared.')
    print('PASS Nine distinct depth-three prefixes ending in a share all three directed next events and identical next receipts. Full History distinguishes three preceding primitive pairs. The appended path retains the preceding entry at slot minus two.')
    print('PASS Of 81 depth-four words, 27 return to the starting endpoint and only one keeps the starting primitive label at each new prefix.')


def check():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    with patch.dict(sys.modules):
        base=module('configuration_lift')
        f=module('native_configuration_correspondence')
        m=module('corridor_geometry')
        args,decl=fixture(m)
        c0,g=args['c'],args['u']
        states,kernel,sector=args['states'],args['kernel'],args['sector']
        assert sector.horizon==1 and c0.marked=='x'
        assert set(states)==set(sector.block)=={'a','b'}
        assert len(sector.admitted_edges)==4
        assert all(kernel[i][j]>0 for i,j in sector.admitted_edges)
        G=states['b'].rho
        assert states['a'].rho==f.I and G!=f.I and f.transpose(G)==G and f.multiply(G,G)==f.I
        assert [G[i][i] for i in range(3)]==[-1,-1,1]
        def row(c,corridor):
            result=m.fixed_frame_row(c,states,kernel,sector,g,corridor=corridor,
                                     retained_sector_declaration=decl)
            assert result['conditional_geometry_preserved'] and result['author_scope_status']=='AUTHOR_CORRIDOR_SCOPE_ADOPTED'
            assert not any(result[k] for k in ('native_instance_verified','source_binding_verified',
                        'definition_semantics_verified','history_erased','primitive_weights_replaced'))
            return result
        front=[c0]
        quotient={}
        literal={}
        projected={}
        all_paths=[]
        nontrivial=[]
        for depth in range(4):
            assert len(front)==2**depth==len({c.history for c in front})
            after=[]
            for c in front:
                assert c.marked=='x' and len(c.history)==depth
                assert dict(c.nodes)['y']==dict(c0.nodes)['y']
                src=dict(c.nodes)['x']
                r=row(c,'T7')
                # The wrapper permits the same fixture under the R2 scope label.
                # This asserts no runtime transition between those regions.
                assert r['outputs']==row(c,'R2')['outputs']
                accepted=r['accepted_frame_result']
                assert len(accepted['events'])==2
                current={}
                literal[c]={}
                paths=set()
                words=set()
                opposite=[]
                for key,p in accepted['row']['kernel_row'].items():
                    item=r['outputs'][key]
                    target=item['configuration']
                    assert item['geometry'] is g and item['preservation']['preserved']
                    assert c.marked==target.marked and c.edges==target.edges
                    assert target.history[:-1]==c.history and len(target.history)==len(c.history)+1
                    rec=target.history[-1]
                    assert rec.site=='x' and rec.protocol_id==sector.bandwidth_protocol
                    tgt=dict(target.nodes)['x']
                    assert rec.primitive_path==(src,tgt)
                    assert states[src].chirality==states[tgt].chirality
                    assert states[src].layer==states[tgt].layer
                    assert dict(target.nodes)['y']==dict(c.nodes)['y']
                    assert p==kernel[src][tgt]
                    h,=rec.frame_word
                    assert h==(f.I if src==tgt else G)
                    assert (states[src].identity==states[tgt].identity)==(h==f.I)
                    assert f.validate_sector(target,states,kernel,sector)
                    assert f.transport(target,('x','y','x'))==f.I
                    current[tgt]=p
                    literal[c][target]=p
                    paths.add(rec.primitive_path)
                    words.add(h)
                    if h!=f.I:opposite.append(target)
                    after.append(target)
                assert len(opposite)==1
                assert quotient.setdefault(src,current)==current
                assert projected.setdefault(src,f.endpoint_key(c))==f.endpoint_key(c)
                assert words=={G,f.I}
                all_paths.append(paths)
                nontrivial.append(words-{f.I})
            front=after
        assert len(literal)==15 and sum(map(len,literal.values()))==30
        assert len(front)==16==len({c.history for c in front})
        assert not set.intersection(*all_paths)
        assert set.intersection(*nontrivial)=={G}
        assert len(projected)==2 and quotient==kernel==args['original_kernel']
        assert base.verify_closed_sector(quotient)
        try:base.verify_closed_sector(literal)
        except ValueError as e:
            assert 'Successor leakage' in str(e)
        else:raise AssertionError('The finite prefix tree cannot be successor closed')
        fixed=[c for c in front if f.endpoint_key(c)==f.endpoint_key(c0)]
        assert len(fixed)==8
        assert sum(all(r.primitive_path==('a','a') for r in c.history) for c in fixed)==1
        print('PASS Two-site diagnostic. Of 16 depth-four words, eight return to the starting endpoint but only one keeps the original marked label at every prefix.')
        print('PASS GR QMO diagnostic. All 15 prefixes through depth three, 30 one-step extensions and 16 distinct depth-four words. T7 and R2 wrapper labels give the same outputs on each supplied state.')
        print('PASS One common nonidentity frame operation across both starts. No common directed primitive path across both starts. The nonidentity action changes the marked primitive identity field. The opposite site, geometry, chirality, mark and ordered prefixes survive.')
        print('PASS The two-state projection is successor closed. Truncating the unabridged History tree is not. This is a diagnostic of frame updates only. No P1 availability or recursive closure is inferred.')
        three_sites(f)


if __name__=='__main__':check()
