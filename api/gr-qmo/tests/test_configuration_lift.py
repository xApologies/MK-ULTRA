"""Exact-arithmetic diagnostic checks; fixtures are not native model instances."""
from pathlib import Path
from fractions import Fraction as F
import copy
import argparse
import hashlib
import importlib.util
import json
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve()
INSTALLED_TEST = HERE.parent.name == 'tests'
WORK = HERE.parents[1] if INSTALLED_TEST else HERE.parents[2]
DEFAULT_MODULE = WORK/'mk43_integration/configuration_lift.py' if INSTALLED_TEST else WORK/'configuration_lift.py'
DEFAULT_OUTPUT = WORK.parent/'verification/CONFIGURATION_LIFT_TEST_RECEIPT.json' if INSTALLED_TEST else HERE.parent/'MATHEMATICAL_TEST_RECEIPT.json'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--module',type=Path,default=DEFAULT_MODULE)
parser.add_argument('--output',type=Path,default=DEFAULT_OUTPUT)
args = parser.parse_args()
SOURCE = args.module.resolve()
spec = importlib.util.spec_from_file_location('reviewed_configuration_lift',SOURCE)
M = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = M
spec.loader.exec_module(M)
checks = []


def check(name, condition, detail=None):
    checks.append({'name':name,'passed':bool(condition),'detail':detail})


def rejects(name, fn, classes=(ValueError,TypeError)):
    try:
        fn()
    except classes as exc:
        check(name,True,{'rejection':type(exc).__name__,'message':str(exc)})
    except Exception as exc:
        check(name,False,{'unexpected_exception':type(exc).__name__,'message':str(exc)})
    else:
        check(name,False,'Input unexpectedly accepted.')


guards = {k:True for k in M.GUARDS}
configs = {s:M.Configuration(s,True,F(1)) for s in ('c','d','e')}


def event(path,destination='d',**changes):
    values = dict(primitive_path=path,destination=destination,generator='diagnostic typed generator',
                  source_witness='DIAGNOSTIC algebra fixture; not native evidence',guards=dict(guards))
    values.update(changes)
    return M.Event(**values)


def derive(kernel, events, mu=None, configurations=None, provenance='DIAGNOSTIC fixture only'):
    return M.configuration_row(kernel,'c',configurations or configs,mu or {0:F(1)},events,
                               realization_source=provenance)


# Parameter samples exercise the implemented rational algorithm. General proofs
# are supplied separately; these numbers have no physical/native interpretation.
for p in [F(1,5),F(1,3),F(2,3),F(4,5)]:
    kernel = {0:{1:p,2:1-p},1:{1:F(1)},2:{2:F(1)}}
    r = derive(kernel,[event((0,1),'d'),event((0,2),'e')])
    check('exact_path_pushforward_'+str(p),r['kernel_row']=={'d':p,'e':1-p} and r['normalizer']==1)
    check('constant_mode_'+str(p),M.transition(r['kernel_row'],{'d':1,'e':1})==1)
    check('bounded_function_contraction_'+str(p),abs(M.transition(r['kernel_row'],{'d':-3,'e':5}))<=5)
    check('defect_annihilates_constant_'+str(p),M.defect('c',r['kernel_row'],{'c':1,'d':1,'e':1})==0)
    rejected_guard = dict(guards);rejected_guard['orientation']=False
    filtered=derive(kernel,[event((0,1),'d'),event((0,2),'e',guards=rejected_guard)])
    check('filter_is_conditioning_'+str(p),filtered['kernel_row']=={'d':1} and filtered['normalizer']==p)
    same_target=derive({0:{1:p,2:1-p},1:{3:F(1)},2:{3:F(1)},3:{3:F(1)}},
                       [event((0,1,3),'d'),event((0,2,3),'d')])
    check('distinct_paths_same_endpoint_retained_'+str(p),same_target['kernel_row']=={'d':1}
          and len(same_target['event_receipts'])==2)
    mixed=derive(kernel,[event((0,1),'d'),event((0,2,2),'e')])
    check('prefix_free_variable_length_family_'+str(p),mixed['kernel_row']=={'d':p,'e':1-p})

kernel={0:{1:F(1,3),2:F(2,3)},1:{1:F(1)},2:{2:F(1)}}
rejects('reject_duplicate_cylinder_different_labels',lambda:derive(kernel,
        [event((0,1),'d'),event((0,1),'e',generator='different label')]))
rejects('reject_mixed_tuple_list_duplicate',lambda:derive(kernel,[event((0,1),'d'),event([0,1],'e')]))
rejects('reject_prefix_overlap',lambda:derive(kernel,[event((0,),'d'),event((0,1),'e')]))
rejects('reject_empty_event_family',lambda:derive(kernel,[]),classes=(M.UndefinedLift,))
zero_kernel={0:{1:F(1),2:F(0)},1:{1:F(1)},2:{2:F(1)}}
rejects('nonempty_generator_events_do_not_force_positive_mass',lambda:derive(zero_kernel,[event((0,2),'d')]),classes=(M.UndefinedLift,))
false_guards={k:False for k in M.GUARDS}
rejects('reject_all_guarded_events_without_default_loop',lambda:derive(kernel,[event((0,1),'d',guards=false_guards)]),classes=(M.UndefinedLift,))
rejects('reject_missing_realization_provenance',lambda:derive(kernel,[event((0,1))],provenance=''))
rejects('reject_missing_guard',lambda:derive(kernel,[event((0,1),guards={k:v for k,v in guards.items() if k!='topology'})]))
rejects('reject_nonboolean_guard',lambda:derive(kernel,[event((0,1),guards={**guards,'topology':1})]))
rejects('reject_no_generator_witness',lambda:derive(kernel,[event((0,1),generator='')]))
rejects('reject_no_event_source_witness',lambda:derive(kernel,[event((0,1),source_witness='')]))
rejects('reject_unknown_primitive_state',lambda:derive(kernel,[event((0,99))]))
rejects('reject_unknown_configuration_target',lambda:derive(kernel,[event((0,1),'missing')]))
rejects('reject_nonunit_output',lambda:derive(kernel,[event((0,1))],
        configurations={**configs,'d':M.Configuration('d',True,F(2))}))
rejects('reject_nonadmissible_output',lambda:derive(kernel,[event((0,1))],
        configurations={**configs,'d':M.Configuration('d',False,F(1))}))
rejects('reject_unnormalized_initial_law',lambda:derive(kernel,[event((0,1))],mu={0:F(1,2)}))
rejects('reject_negative_primitive_weight',lambda:derive({0:{0:F(-1),1:F(2)},1:{1:F(1)}},[event((0,1))]))
rejects('reject_unnormalized_primitive_without_rescaling',lambda:derive({0:{0:F(2)}},[event((0,))]))
rejects('reject_complex_primitive_kernel',lambda:derive({0:{0:1+0j}},[event((0,))]))
rejects('reject_inexact_float_kernel',lambda:derive({0:{0:1.0}},[event((0,))]))

factor_kernel=M.primitive_from_factors({0:{0:F(1,2)}},{0:{0:F(2)}},{0:{0:1}})
check('theta_not_assigned_unsupported_unit_interval',factor_kernel=={0:{0:F(1)}})
rejects('reject_alpha_outside_source_range',lambda:M.primitive_from_factors({0:{0:F(2)}},{0:{0:F(1,2)}},{0:{0:1}}))
rejects('reject_nonbinary_gamma',lambda:M.primitive_from_factors({0:{0:F(1)}},{0:{0:F(2)}},{0:{0:F(1,2)}}))
rejects('factorization_does_not_renormalize',lambda:M.primitive_from_factors({0:{0:F(1)}},{0:{0:F(2)}},{0:{0:1}}))
rejects('factor_transition_domains_must_match',lambda:M.primitive_from_factors({0:{0:F(1)}},{0:{1:F(1)}},{0:{0:1}}))

check('closed_sector_rows',M.verify_closed_sector({'c':{'d':F(1)},'d':{'c':F(1)}}))
check('transition_uses_only_positive_support',M.transition({'c':F(1),'outside':F(0)},{'c':F(2)})==2)
rejects('reject_positive_successor_leakage',lambda:M.verify_closed_sector({'c':{'d':F(1)}}))
rejects('reject_undefined_sector_row',lambda:M.verify_closed_sector({'c':{}}))
try:
    accepted=M.verify_closed_sector({'c':{'c':F(1),'outside':F(0)}})
except Exception as exc:
    check('zero_weight_outside_key_is_not_leakage',False,str(exc))
else:
    check('zero_weight_outside_key_is_not_leakage',accepted is True)

# Representative independence is a ratio condition after conditioning.
normalize=lambda row:{k:v/sum(row.values()) for k,v in row.items()}
raw1={'d':F(1,6),'e':F(1,3)}
raw2={k:3*v for k,v in raw1.items()}
for t in [F(0),F(1,4),F(2,3),F(1)]:
    mixed={k:t*raw1[k]+(1-t)*raw2[k] for k in raw1}
    check('normalized_block_independence_'+str(t),normalize(mixed)==normalize(raw1))
check('raw_block_equality_not_necessary_after_filtering',raw1!=raw2 and normalize(raw1)==normalize(raw2))
raw3={'d':F(1,3),'e':F(1,6)}
check('different_representative_rows_need_source_choice',normalize(raw1)!=normalize(raw3))

# Finite quotient identity is checked as a linear identity on a complete basis.
rows={
 'a':{'a':F(1,4),'b':F(1,4),'c':F(1,2)},
 'b':{'a':F(1,2),'c':F(1,4),'d':F(1,4)},
 'c':{'a':F(1,4),'c':F(3,4)},
 'd':{'b':F(1,4),'d':F(3,4)}}
classes={'a':0,'b':0,'c':1,'d':1}
quotient={0:{0:F(1,2),1:F(1,2)},1:{0:F(1,4),1:F(3,4)}}
for basis in [0,1]:
    h={0:F(basis==0),1:F(basis==1)}
    lifted={s:h[classes[s]] for s in rows}
    lhs={s:M.transition(row,lifted) for s,row in rows.items()}
    qh={a:M.transition(row,h) for a,row in quotient.items()}
    rhs={s:qh[classes[s]] for s in rows}
    check('quotient_intertwining_basis_'+str(basis),lhs==rhs)
    check('defect_intertwining_basis_'+str(basis),
          {s:lifted[s]-lhs[s] for s in rows}=={s:h[classes[s]]-qh[classes[s]] for s in rows})
bad=copy.deepcopy(rows);bad['b']={'a':F(3,4),'c':F(1,4)}
block=lambda row,cl:sum(v for d,v in row.items() if classes[d]==cl)
check('failure_of_equitability_detected',block(bad['a'],0)!=block(bad['b'],0))
check('restricted_hel_sector_can_leak',sum(rows['a'].get(s,0) for s in ['a','b'])==F(1,2))

# Per-step filtering differs from final-endpoint conditioning.
primitive={0:{1:F(1,2),2:F(1,2)},1:{0:F(1)},2:{1:F(1)}}
two={d:sum(primitive[0].get(j,0)*primitive[j].get(d,0) for j in primitive) for d in primitive}
end_conditioned=normalize({d:two[d] for d in [0,1]})
step_conditioned_two={0:F(1),1:F(0)}
check('do_not_identify_step_conditioning_with_endpoint_conditioning',end_conditioned=={0:F(1,2),1:F(1,2)} and end_conditioned!=step_conditioned_two)

receipt={
 'all_passed':all(c['passed'] for c in checks),'named_checks':len(checks),'checks':checks,
 'evaluator':str(SOURCE),'evaluator_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
 'scope':'Fresh finite exact-arithmetic diagnostics for the conditional construction; not native physical instances, source-realization evidence or global mathematical closure.',
 'general_proofs':'A_U_DERIVATION.md AU-P1 through AU-P6; finite tests supplement rather than replace those proofs.',
 'untested_extensions':['Countably infinite event execution','Native realization of primitive histories as configuration actions','Native truth of supplied guard predicates','Historical L_H identification']}
out=args.output.resolve()
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'all_passed':receipt['all_passed'],'checks':len(checks),
                  'failures':[r['name'] for r in checks if not r['passed']],'receipt':str(out)}))
