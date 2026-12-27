"""Targeted exact input-scoped diagnostics, never a source-native realization certificate."""
from pathlib import Path
from dataclasses import replace
from fractions import Fraction as F
from itertools import product
import argparse,copy,hashlib,importlib,json,sys
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
    root=a.root.resolve();sys.path.insert(0,str(root));m=importlib.import_module('mk43_integration.corridor_geometry');f=m.frame
    results=[]
    def check(name,condition):
        results.append({'name':name,'passed':bool(condition)})
        if not condition:raise AssertionError(name)
    def rejects(name,fn):
        try:fn()
        except (ValueError,TypeError,KeyError,AssertionError):check(name,True)
        else:check(name,False)
    def geometry(vertices,undirected,boundary=()):
        edges=tuple((a,b) for u,v,w in undirected for a,b in [(u,v),(v,u)])
        weights=tuple((a,b,F(w)) for u,v,w in undirected for a,b in [(u,v),(v,u)])
        paths=[]
        def walk(path):
            paths.append(path)
            for u,v in edges:
                if u==path[-1] and v not in path:walk(path+(v,))
        for v in vertices:walk((v,))
        return m.ERGeometry(tuple(vertices),edges,weights,tuple(paths),boundary,'DIAGNOSTIC_DECLARED_COMPONENT_NOT_NATIVE_DATA')
    g=geometry(('a','b','c'),(('a','b',F(1)),('b','c',F(1,3))))
    check('finite exact source-form reciprocal metric',m.er_metric(g)['a','c']==4)
    same=m.fixed_er_check(g,g)
    check('full tuple equality preserves all path distances',same['preserved'] and not same['native_instance_verified'])
    swapped=geometry(('a','b','c'),(('a','b',F(1,2)),('b','c',F(1,2))))
    check('equal end-to-end length does not imply full fixed geometry',m.er_metric(swapped)['a','c']==4 and not m.fixed_er_check(g,swapped)['preserved'])
    redundant=geometry(('a','b','c'),(('a','b',1),('b','c',1),('a','c',F(1,10))))
    redundant2=geometry(('a','b','c'),(('a','b',1),('b','c',1),('a','c',F(1,5))))
    verdict=m.fixed_er_check(redundant,redundant2)
    check('unchanged shortest distances do not erase changed retained W',verdict['metric_equal'] and not verdict['preserved'] and 'weights' in verdict['changed_components'])
    changed_carrier=geometry(('a','b','d'),(('a','b',1),('b','d',F(1,3))))
    check('same slot count does not preserve carrier',not m.fixed_er_check(g,changed_carrier)['preserved'])
    check('boundary declaration change is not silently projected away',not m.fixed_er_check(g,replace(g,boundary=('new attachment',)))['preserved'])
    rejects('unknown boundary is not a verified fixed component',lambda:m.fixed_er_check(replace(g,boundary=None),replace(g,boundary=None)))
    rejects('zero strength rejected',lambda:m.er_metric(replace(g,weights=tuple((u,v,F(0)) for u,v,w in g.weights))))
    rejects('asymmetric strengths rejected',lambda:m.er_metric(replace(g,weights=((g.weights[0][0],g.weights[0][1],F(2)),)+g.weights[1:])))
    rejects('missing admissible paths are not filled by invented paths',lambda:m.er_metric(replace(g,paths=tuple(p for p in g.paths if p[0]==p[-1]))))
    rejects('unknown graph endpoints rejected',lambda:m.er_metric(replace(g,edges=g.edges+(('a','x'),))))
    local=geometry(('a','b'),(('a','b',F(1,3)),))
    short=geometry(('a','b','x'),(('a','b',F(1,3)),('a','x',1),('x','b',1)))
    long=geometry(('a','b','x'),(('a','b',F(1,3)),('a','x',F(1,5)),('x','b',F(1,5))))
    check('ambient external shortcut detected',not m.no_shortcut_check(local,short)['ambient_restriction_equal'])
    check('explicit no-shortcut finite diagnostic passes',m.no_shortcut_check(local,long)['ambient_restriction_equal'])
    states={'a':f.Primitive('a',1,f.I,0,True),'b':f.Primitive('b',1,((-1,0,0),(0,-1,0),(0,0,1)),0,True)}
    c=f.Decorated('diagnostic curve definition','diagnostic metric definition',F(1),(('x','a'),('y','a')),
                  (('x','y'),('y','x')),(('x','y',f.I),('y','x',f.I)),'x')
    sector=f.Sector(('a','b'),1,(('a','a'),('a','b'),('b','a'),('b','b')),(('a','b'),('b','a')),
                    'DIAGNOSTIC source declaration, not authenticated native realization','DIAGNOSTIC typed frame action')
    kernel={'a':{'a':F(1,3),'b':F(2,3)},'b':{'a':F(2,5),'b':F(3,5)}}
    original_kernel=copy.deepcopy(kernel)
    u=m.UnitStringGeometry(('diagnostic curve',('t',0,0),('t',F(0),F(1))),
          ('diagnostic Euclidean metric',f.I),('x','y'),c.edges,('declared closed diagnostic boundary',),
          ('specified parameter tangent',),'DIAGNOSTIC geometry, not native source recovery')
    for horizon in (1,2,3):
        current=replace(sector,horizon=horizon)
        result=m.fixed_frame_row(c,states,kernel,current,u,corridor='T5',retained_sector_declaration='DIAGNOSTIC supplied persistent-sector predicates')
        inherited=f.correspondence_row(c,states,kernel,current)
        check('current author status '+str(horizon),result['author_scope_status']=='AUTHOR_CORRIDOR_SCOPE_ADOPTED')
        check('conditional and instance status remain separate '+str(horizon),result['conditional_geometry_preserved'] and result['native_instance_verified'] is False)
        check('declared base is not a fresh semantics/integral/source certificate '+str(horizon),all(result[k] is False for k in ('definition_semantics_verified','intrinsic_normalization_independently_verified','source_binding_verified')))
        check('accepted primitive weights unchanged '+str(horizon),result['accepted_frame_result']['row']==inherited['row'] and kernel==original_kernel)
        check('accepted full path events unchanged '+str(horizon),result['accepted_frame_result']['events']==inherited['events'])
        check('no history erasure '+str(horizon),not result['history_erased'] and all(r['configuration'].history for r in result['outputs'].values()))
        check('actual supplied geometry carried unchanged '+str(horizon),all(r['geometry'] is u and r['preservation']['preserved'] for r in result['outputs'].values()))
        check('historical component status identified as historical '+str(horizon),result['historical_component_status']==inherited['status'] and 'not a still-unanswered' in result['historical_status_role'])
    rejects('T3 cannot be labelled completed fixed object',lambda:m.fixed_frame_row(c,states,kernel,sector,u,corridor='T3',retained_sector_declaration='x'))
    rejects('T4 without selected realized object is not T5',lambda:m.fixed_frame_row(c,states,kernel,sector,u,corridor='T4',retained_sector_declaration='x'))
    rejects('unknown fixed-sector boundary rejected',lambda:m.fixed_frame_row(c,states,kernel,sector,replace(u,boundary=None),corridor='R4',retained_sector_declaration='x'))
    rejects('source identifiers alone are not actual metric definition data',lambda:m.fixed_frame_row(c,states,kernel,sector,replace(u,metric_definition='same name'),corridor='R4',retained_sector_declaration='x'))
    rejects('wrong incidence cannot pass by normalized ell',lambda:m.fixed_frame_row(c,states,kernel,sector,replace(u,incidence=()),corridor='R4',retained_sector_declaration='x'))
    rejects('unbound geometric connection quotient rejected',lambda:m.fixed_frame_row(c,states,kernel,sector,replace(u,connection_scope='arbitrary conjugacy'),corridor='R4',retained_sector_declaration='x'))
    for value in (0,False,(),[],{},'name'):
        rejects('invalid scalar/empty metric '+repr(value),lambda value=value:m.fixed_frame_row(c,states,kernel,sector,replace(u,metric_definition=value),corridor='R4',retained_sector_declaration='x'))
        rejects('invalid scalar/empty curve '+repr(value),lambda value=value:m.fixed_unit_check(u,replace(u,curve_definition=value)))
    rejects('Boolean chirality not an integer native state',lambda:m.historical_affinity(True,1,F(0)))
    check('changing curve cannot pass by same valuation',not m.fixed_unit_check(u,replace(u,curve_definition=('different curve with ell one',)))['preserved'])
    check('changing intrinsic metric fails fixed tuple',not m.fixed_unit_check(u,replace(u,metric_definition=('different metric with same integral',)))['preserved'])
    check('changing tangent domain fails fixed tuple',not m.fixed_unit_check(u,replace(u,tangent_domain=('new tangent',)))['preserved'])
    calls=[]
    def close(x):calls.append(x);assert x=='lock';return x
    maps={'inherit':lambda x:x,'stabilize':lambda x:'lock' if x in {'good','lock'} else x,'admitted':lambda x:x=='lock','close':close,'vacuum':'vacuum'}
    failed=m.t4_lock_readout('bad',**maps)
    check('unselected branch returns source vacuum readout without partial closure',failed['kind']=='NO_SELECTED_LOCK' and failed['incoming']=='bad' and not calls)
    selected=m.t4_lock_readout('good',**maps)
    check('source-admitted fixed lock diagnostics',selected['nonvacuum'] and selected['stabilization_fixed'] and selected['closure_fixed'])
    check('selector does not claim general convergence',not selected['dynamical_convergence_proved'])
    check('selector does not imply later fixed geometry',not selected['later_fixed_geometry_proved'])
    rejects('nonBoolean selector predicate rejected',lambda:m.t4_lock_readout('good',**{**maps,'admitted':lambda x:1}))
    count=0
    for ci,cj,x,fi,fj in product((-1,1),(-1,1),(F(-1),F(-1,2),F(0),F(1,2),F(1)),(False,True),(False,True)):
        result=m.affinity_flip_pair(ci,cj,x,fi,fj);count+=1
        check('historical parity '+str(count),result['after']==(1-result['before'] if fi!=fj else result['before']) and not result['geometry_dictionary_established'] and not result['phase_II_probability_or_ER_strength_identified'])
    result={'all_passed':all(r['passed'] for r in results),'checks':results,'check_count':len(results),
        'module':str(root/'mk43_integration/corridor_geometry.py'),
        'module_sha256':hashlib.sha256((root/'mk43_integration/corridor_geometry.py').read_bytes()).hexdigest(),
        'status_scope':'Finite exact input-scoped diagnostics. No authenticated native physical instance, no new update parameters or probability law, no changed historical test expectations.',
        'historical_affinity_cases':count,'native_qmo_tables_modified_by_test':False}
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps({k:v for k,v in result.items() if k!='checks'}))
if __name__=='__main__':main()
