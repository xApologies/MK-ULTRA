"""Portable independent finite tests. Fixtures are diagnostics, not native data."""
from pathlib import Path
from fractions import Fraction as F
from dataclasses import replace
from collections import defaultdict
import argparse, hashlib, importlib.util, json, sys, traceback

ap=argparse.ArgumentParser()
ap.add_argument('--module',required=True)
ap.add_argument('--output',required=True)
ap.add_argument('--accepted-module')
args=ap.parse_args()
module=Path(args.module).resolve()
if args.accepted_module:
 accepted=Path(args.accepted_module).resolve()
else:
 candidates=[module.parent/'configuration_lift.py']
 candidates += [p/'GR_QMO_API_FULL_v1_0_0/mk43_integration/configuration_lift.py' for p in module.parents]
 accepted=next((p for p in candidates if p.is_file()),None)
 if accepted is None: raise SystemExit('Pass --accepted-module with the unchanged accepted evaluator path')
sys.path.insert(0,str(accepted.parent))
spec=importlib.util.spec_from_file_location('reviewed_correspondence',module)
m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m)
import configuration_lift as accepted_module

checks=[]
def check(name,truth,detail=None):
 checks.append({'name':name,'passed':bool(truth),'detail':detail})
def rejects(name,call,kinds=(ValueError,TypeError,OverflowError)):
 try: call()
 except kinds as e:check(name,True,{'exception':type(e).__name__,'message':str(e)})
 except Exception as e:check(name,False,{'unexpected_exception':type(e).__name__,'message':str(e)})
 else:check(name,False,'Accepted invalid input')
def mat(rows):return tuple(tuple(F(x) for x in row) for row in rows)
I=mat([[1,0,0],[0,1,0],[0,0,1]])
R=mat([[0,-1,0],[1,0,0],[0,0,1]])
S=mat([[0,0,1],[0,1,0],[-1,0,0]])
Q=mat([[F(3,5),-F(4,5),0],[F(4,5),F(3,5),0],[0,0,1]])
states={k:m.Primitive(k,1,rho,7,True) for k,rho in [('a',I),('b',R),('c',S),('outside',Q)]}
kernel={'a':{'a':F(1,4),'b':F(1,2),'c':F(1,8),'outside':F(1,8)},
        'b':{'a':F(1,3),'b':F(1,6),'c':F(1,6),'outside':F(1,3)},
        'c':{'a':F(1,8),'b':F(1,8),'c':F(1,2),'outside':F(1,4)},
        'outside':{'outside':F(1)}}
nodes=(('u','a'),('v','b'),('w','c'))
edges=(('u','v'),('v','w'),('w','u'),('v','u'),('w','v'),('u','w'),('u','u'))
con=tuple((a,b,m.multiply(states[dict(nodes)[b]].rho,m.transpose(states[dict(nodes)[a]].rho))) for a,b in edges)
prior=m.ReplayRecord('u',('a','b','a'),(R,m.transpose(R)),'earlier-diagnostic')
c=m.Decorated('diagnostic-normalized-base','diagnostic-invariant-metric',F(1),nodes,edges,con,'u',(prior,))
sector=m.Sector(('a','b','c'),2,tuple((a,b) for a in ('a','b','c') for b in ('a','b','c')),(('a','a'),('a','b'),('b','a'),('b','b'),('c','c'),('c','a')),'diagnostic-domain-only','diagnostic-frame-protocol')
before=repr((states,kernel,c,sector))
row=m.correspondence_row(c,states,kernel,sector)
check('accepted evaluator imported from requested unchanged file',Path(accepted_module.__file__).resolve()==accepted)
check('accepted evaluator prior verified hash unchanged',hashlib.sha256(accepted.read_bytes()).hexdigest()=='c0e8d15a5d0743283df92da5d9673f7dc5ca0d16bdba25fed6d0f72efd513b84')
check('source data unchanged after evaluation',repr((states,kernel,c,sector))==before)
check('three exact noncommuting rotations valid',all(m.orientation(x)==x for x in (I,R,S,Q)))
check('noncommutative fixture',m.multiply(R,S)!=m.multiply(S,R))
check('nine horizon-two events',len(row['events'])==9)
check('events have exact common horizon',all(len(p)==3 and p[0]=='a' for p in row['events']))
check('events unique without duplicate presentations',len(set(row['events']))==len(row['events']))
check('no unapproved external state event',all(set(p)<=set(sector.block) for p in row['events']))
check('explicit proposed status',row['status']=='PROPOSED_EXPLICIT_CORRESPONDENCE_NOT_NATIVE_ADOPTION')
check('no source adoption claim',sector.premise_status=='PROPOSED_NOT_ADOPTED')
check('no physical shape change claimed',row['physical_shape_changed'] is False)
check('history retained flag',row['history_erased'] is False)
check('initialization retained without selection','retained marked state' in row['ordinary_initialization'])
manual={p:kernel[p[0]][p[1]]*kernel[p[1]][p[2]] for p in row['events']}
Z=sum(manual.values(),F(0));check('normalizer independently recomputed',row['row']['normalizer']==Z)
check('normalizer positive and at most one',0<Z<=1)
check('leakage excluded rather than redistributed primitively',Z<1)
check('raw weight products inherited',all(e['primitive_mass']==manual[e['path']] for e in row['row']['event_receipts']))
check('conditional path weights exact',all(row['row']['kernel_row'][e['destination']]==manual[e['path']]/Z for e in row['row']['event_receipts']))
check('row normalized exactly',sum(row['row']['kernel_row'].values(),F(0))==1)
check('positive covering-relation bound',row['positive_mass_lower_bound']==F(1,8)**2 and row['positive_mass_lower_bound']<=Z)
check('all relation witness alternatives retained',row['positive_edge_certificate']==sector.positive_edges)
for key,out in row['outputs'].items():
 p=out.history[-1].primitive_path;prefix='output '+key+': '
 check(prefix+'base, metric, valuation fixed',(out.path_source,out.metric_source,out.valuation)==(c.path_source,c.metric_source,c.valuation))
 check(prefix+'nodes and geometric edges fixed',tuple(v for v,_ in out.nodes)==tuple(v for v,_ in c.nodes) and out.edges==c.edges)
 check(prefix+'prior full history unchanged',out.history[:-1]==c.history)
 check(prefix+'new full path retained',out.history[-1].primitive_path==p and len(p)==3)
 check(prefix+'typed frame word retained',len(out.history[-1].frame_word)==2)
 check(prefix+'rho prime equals g rho',all(m.multiply(g,states[i].rho)==states[j].rho for i,j,g in zip(p,p[1:],out.history[-1].frame_word)))
 check(prefix+'unmarked primitive states unchanged',all(dict(out.nodes)[v]==s for v,s in c.nodes if v!=c.marked))
 target=states[dict(out.nodes)[c.marked]]
 check(prefix+'chirality layer status retained',(target.chirality,target.layer,target.admissible)==(states['a'].chirality,states['a'].layer,states['a'].admissible))
 net=m.multiply(states[p[-1]].rho,m.transpose(states[p[0]].rho))
 expected={}
 for a,b,t in c.connections:
  left=net if b==c.marked else I;right=m.transpose(net) if a==c.marked else I
  expected[a,b]=m.multiply(m.multiply(left,t),right)
 check(prefix+'incident covariance independently calculated',m.connection_map(out)==expected)
 check(prefix+'flat directed loop',m.transport(out,('u','v','w','u'))==I)
 check(prefix+'flat reverse loop',m.transport(out,('u','w','v','u'))==I)
 check(prefix+'marked self-edge remains identity',m.transport(out,('u','u'))==I)
 check(prefix+'successor marked state remains admitted',dict(out.nodes)[c.marked] in sector.block)
 check(prefix+'successor validates and supports another row',bool(m.validate_sector(out,states,kernel,sector)))
check('three endpoint marginal fibers',len(row['endpoint_marginal'])==3)
check('three histories per endpoint retained',all(len(v)==3 for v in row['endpoint_fibers'].values()))
for end,fibers in row['endpoint_fibers'].items():
 check('endpoint aggregation '+str(dict(end[3])[end[-1]]),row['endpoint_marginal'][end]==sum((manual[f['primitive_path']]/Z for f in fibers),F(0)))
 check('full histories distinguish same endpoint '+str(dict(end[3])[end[-1]]),len({f['complete_successor'].history for f in fibers})==len(fibers))
alternate=replace(sector,positive_edges=(('a','b'),('b','a'),('c','c')))
alt=m.correspondence_row(c,states,kernel,alternate)
check('witness relation selects no dynamical path',alt['events']==row['events'] and alt['row']==row['row'])
check('witness relation changes bound only',alt['positive_mass_lower_bound']==F(1,3)**2 and alt['positive_mass_lower_bound']!=row['positive_mass_lower_bound'])
one=m.correspondence_row(c,states,kernel,replace(sector,horizon=1))
check('horizon one generator scope',one['step_scope']=='single proposed generator')
check('horizon two macrostep qualified','composite macrostep' in row['step_scope'])
check('horizon one three events',len(one['events'])==3)
iterated=defaultdict(F)
for k,p1 in one['row']['kernel_row'].items():
 second=m.correspondence_row(one['outputs'][k],states,kernel,replace(sector,horizon=1))
 for end,p2 in second['endpoint_marginal'].items():iterated[end]+=p1*p2
check('sequential conditioning not silently equated to macrostep',dict(iterated)!=row['endpoint_marginal'])
reordered=m.correspondence_row(c,states,kernel,replace(sector,block=('c','a','b')))
check('block enumeration order does not alter event weights',{e['path']:e['primitive_mass'] for e in reordered['row']['event_receipts']}==manual)
check('event limit exact boundary works',len(m.correspondence_row(c,states,kernel,sector,max_events=9)['events'])==9)

# An admitted Bandwidth relation is independent of primitive positive support.
restricted=replace(sector,admitted_edges=(('a','b'),('b','a'),('c','c')),positive_edges=(('a','b'),('b','a'),('c','c')))
limited=m.correspondence_row(c,states,kernel,restricted)
check('nonfull admitted relation excludes positive primitive pairs',limited['events']==(('a','b','a'),))
check('restricted event mass remains inherited',limited['row']['normalizer']==F(1,2)*F(1,3))
check('restricted normalized row positive',sum(limited['row']['kernel_row'].values(),F(0))==1)
check('restricted action preserves complete path',next(iter(limited['outputs'].values())).history[-1].primitive_path==('a','b','a'))
check('restriction does not alter primitive kernel',kernel['a']['a']==F(1,4) and kernel['a']['c']==F(1,8))
check('restricted certificate bound verified',limited['positive_mass_lower_bound']==F(1,3)**2 and limited['positive_mass_lower_bound']<=limited['row']['normalizer'])
for output in limited['outputs'].values():
 check('restricted successor still admits protocol',m.correspondence_row(output,states,kernel,restricted)['row']['normalizer']>0)
rejects('reject certificate positive but absent from admitted relation',lambda:m.correspondence_row(c,states,kernel,replace(restricted,positive_edges=(('a','a'),('b','a'),('c','c')))))
rejects('reject duplicate admitted edge',lambda:m.correspondence_row(c,states,kernel,replace(sector,admitted_edges=sector.admitted_edges+(('a','b'),))))
rejects('reject admitted endpoint outside block',lambda:m.correspondence_row(c,states,kernel,replace(sector,admitted_edges=sector.admitted_edges+(('a','outside'),))))
rejects('reject empty admitted relation with positive witnesses',lambda:m.correspondence_row(c,states,kernel,replace(sector,admitted_edges=())))

# Retained history is structurally verified, including independent site chains.
def replay(site,path,protocol='diagnostic-replay',carrier=states):
 return m.ReplayRecord(site,path,tuple(m.multiply(carrier[b].rho,m.transpose(carrier[a].rho)) for a,b in zip(path,path[1:])),protocol)
interleaved=replace(c,history=(prior,replay('v',('b','c','b')),replay('u',('a','c','a'))))
check('per-site interleaved retained histories valid',bool(m.validate_configuration(interleaved,states)))
interleaved_row=m.correspondence_row(interleaved,states,kernel,sector)
check('complete interleaved histories retained',all(d.history[:-1]==interleaved.history for d in interleaved_row['outputs'].values()))
rejects('reject forged history absent site',lambda:m.validate_configuration(replace(c,history=(replace(prior,site='absent'),)),states))
rejects('reject history empty protocol',lambda:m.validate_configuration(replace(c,history=(replace(prior,protocol_id=''),)),states))
rejects('reject history path list',lambda:m.validate_configuration(replace(c,history=(replace(prior,primitive_path=list(prior.primitive_path)),)),states))
rejects('reject history path length one',lambda:m.validate_configuration(replace(c,history=(replace(prior,primitive_path=('a',),frame_word=()),)),states))
rejects('reject history unknown primitive',lambda:m.validate_configuration(replace(c,history=(replace(prior,primitive_path=('missing','a')),)),states))
rejects('reject history wrong frame word',lambda:m.validate_configuration(replace(c,history=(replace(prior,frame_word=(I,I)),)),states))
rejects('reject history missing frame factor',lambda:m.validate_configuration(replace(c,history=(replace(prior,frame_word=(R,)),)),states))
rejects('reject history per-site discontinuity',lambda:m.validate_configuration(replace(c,history=(prior,replay('u',('b','a')))),states))
rejects('reject history final state differs from current',lambda:m.validate_configuration(replace(c,history=(replay('u',('a','b')),)),states))
alias_states={**states,'b':m.Primitive('b',1,I,7,True)}
alias_connections=tuple((a,b,m.multiply(alias_states[dict(nodes)[b]].rho,m.transpose(alias_states[dict(nodes)[a]].rho))) for a,b in edges)
alias_c=replace(c,connections=alias_connections,history=(replay('u',('a','b','a'),carrier=alias_states),))
check('alias fixture independently valid geometric history',bool(m.validate_configuration(alias_c,alias_states)))
rejects('reject duplicate admitted orientation alias',lambda:m.correspondence_row(alias_c,alias_states,kernel,sector))

rejects('reject nonorthogonal orientation',lambda:m.Primitive('bad',1,mat([[1,1,0],[0,1,0],[0,0,1]]),7,True))
rejects('reject improper determinant minus one',lambda:m.Primitive('bad',1,mat([[-1,0,0],[0,1,0],[0,0,1]]),7,True))
rejects('reject orientation float',lambda:m.Primitive('bad',1,((1.0,0,0),(0,1,0),(0,0,1)),7,True))
rejects('reject wrong matrix size',lambda:m.orientation(((1,0),(0,1))))
rejects('reject chirality outside labels',lambda:m.Primitive('bad',0,I,7,True))
rejects('reject bool chirality',lambda:m.Primitive('bad',True,I,7,True))
rejects('reject noninteger layer',lambda:m.Primitive('bad',1,I,F(1,2),True))
rejects('reject inactive state',lambda:m.Primitive('bad',1,I,7,False))
rejects('reject nonflat or mismatched connection',lambda:m.validate_configuration(replace(c,connections=((con[0][0],con[0][1],I),)+con[1:]),states))
rejects('reject missing marked site',lambda:m.validate_configuration(replace(c,marked='absent'),states))
rejects('reject absent retained base source',lambda:m.validate_configuration(replace(c,path_source=''),states))
rejects('reject absent metric declaration',lambda:m.validate_configuration(replace(c,metric_source=''),states))
rejects('reject nonunit valuation',lambda:m.validate_configuration(replace(c,valuation=F(2)),states))
rejects('reject repeated node',lambda:m.validate_configuration(replace(c,nodes=c.nodes+(c.nodes[0],)),states))
rejects('reject missing primitive decoration',lambda:m.validate_configuration(replace(c,nodes=(('u','unknown'),)+c.nodes[1:]),states))
rejects('reject duplicate edge',lambda:m.validate_configuration(replace(c,edges=c.edges+(c.edges[0],)),states))
rejects('reject unknown edge endpoint',lambda:m.validate_configuration(replace(c,edges=c.edges+(('u','absent'),)),states))
rejects('reject absent connection',lambda:m.validate_configuration(replace(c,connections=con[:-1]),states))
rejects('reject duplicate connection',lambda:m.validate_configuration(replace(c,connections=con+(con[0],)),states))
rejects('reject arbitrary history object',lambda:m.validate_configuration(replace(c,history=('not a replay',)),states))
rejects('reject missing positive successor coverage',lambda:m.correspondence_row(c,states,kernel,replace(sector,positive_edges=(('a','b'),))))
rejects('reject certificate target outside block',lambda:m.correspondence_row(c,states,kernel,replace(sector,positive_edges=(('a','outside'),('b','a'),('c','a')))))
zero={**kernel,'a':{'outside':F(1)}}
rejects('reject zero admitted mass certificate',lambda:m.correspondence_row(c,states,zero,sector))
rejects('reject missing domain premise',lambda:m.correspondence_row(c,states,kernel,replace(sector,source_certificate='')))
rejects('reject missing bandwidth protocol',lambda:m.correspondence_row(c,states,kernel,replace(sector,bandwidth_protocol='')))
rejects('reject native adoption claim',lambda:m.correspondence_row(c,states,kernel,replace(sector,premise_status='NATIVE_ADOPTED')))
mixed={**states,'c':m.Primitive('c',-1,S,7,True)}
rejects('reject mixed chirality block',lambda:m.correspondence_row(c,mixed,kernel,sector))
mixedlayer={**states,'c':m.Primitive('c',1,S,8,True)}
rejects('reject mixed layer block',lambda:m.correspondence_row(c,mixedlayer,kernel,sector))
rejects('reject resource truncation without partial row',lambda:m.correspondence_row(c,states,kernel,sector,max_events=8),(OverflowError,))
rejects('reject invalid resource limit',lambda:m.correspondence_row(c,states,kernel,sector,max_events=0))
rejects('reject zero horizon',lambda:m.correspondence_row(c,states,kernel,replace(sector,horizon=0)))
rejects('reject bool horizon',lambda:m.correspondence_row(c,states,kernel,replace(sector,horizon=True)))
rejects('reject duplicate admitted block',lambda:m.correspondence_row(c,states,kernel,replace(sector,block=('a','b','c','a'))))
rejects('reject marked state outside block',lambda:m.correspondence_row(c,states,kernel,replace(sector,block=('b','c'))))
rejects('reject empty block',lambda:m.correspondence_row(c,states,kernel,replace(sector,block=())))
rejects('reject malformed primitive identity',lambda:m.correspondence_row(c,{**states,'a':replace(states['a'],identity='different')},kernel,sector))
rejects('reject kernel carrier mismatch',lambda:m.correspondence_row(c,{**states,'extra':m.Primitive('extra',1,I,7,True)},kernel,sector))
rejects('reject subnormalized primitive law',lambda:m.correspondence_row(c,states,{**kernel,'a':{'a':F(1,2)}},sector))
rejects('reject negative primitive mass',lambda:m.correspondence_row(c,states,{**kernel,'a':{'a':F(2),'b':F(-1)}},sector))
rejects('reject replay wrong start',lambda:m.assemble(c,states,('b','a'),'diagnostic'))
rejects('reject replay too short',lambda:m.assemble(c,states,('a',),'diagnostic'))
rejects('reject mixed-label replay',lambda:m.assemble(c,mixed,('a','c'),'diagnostic'))
conf={'source':m.Configuration('source',True,F(1)),'target':m.Configuration('target',True,F(1))}
ev=m.Event(('a','b'),'target','diagnostic','diagnostic',{g:True for g in m.GUARDS})
rejects('unchanged evaluator rejects duplicate event injection',lambda:m.configuration_row(kernel,'source',conf,{'a':F(1)},[ev,ev],realization_source='diagnostic'))
report={'scope':'Independent exact-rational finite diagnostics; not recovered native data or source authentication. No assertions of physical shape update or native adoption.','module':str(module),'module_sha256':hashlib.sha256(module.read_bytes()).hexdigest(),'accepted_module':str(accepted),'accepted_module_sha256':hashlib.sha256(accepted.read_bytes()).hexdigest(),'fixture_status':'ILLUSTRATIVE_DIAGNOSTIC_ONLY','checks':checks,'total':len(checks),'passed':sum(c['passed'] for c in checks),'failed':sum(not c['passed'] for c in checks)}
out=Path(args.output);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({k:report[k] for k in ['total','passed','failed','module_sha256','accepted_module_sha256']}))
raise SystemExit(0 if report['failed']==0 else 1)
