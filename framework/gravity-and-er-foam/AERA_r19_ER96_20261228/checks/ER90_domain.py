"""Additive domain-aware front end for the exact ER90 diagnostic.
Requires the adjacent preserved ER90 snapshot. --case uses its original format.
"""
import argparse,hashlib,json,runpy
from pathlib import Path
P=Path(__file__).resolve().parents[2]/'AERA_r19_ER90_20261228/checks/aera_ER90_verify.py'
if hashlib.sha256(P.read_bytes()).hexdigest()!='77caf8b97bc4c2705f8f7228a37b7e33917b292bb097b37bc4f6e81ca521da0f':
    raise ValueError('ER90 checker differs')
er=runpy.run_path(str(P))

def diagnose(obj):
    result=er['diagnose'](obj)
    t=er['rat'](result['normalization'])
    s=er['rat'](obj['step_squared']) if 'step_squared' in obj else None
    it=er['valid'](t)
    st=er['valid'](s) if s is not None else None
    result.update(inferred_in_interval=it,supplied_in_interval=st,
                  step_agrees=(s==t if s is not None else None),
                  in_test_interval=(it and st is not False))
    if not result['in_test_interval']:
        result.update(leading_match='outside_test_domain',reason='One or both step values lie outside the sufficient interval')
    return result

def tests():
    for name in ('repeat','alternate','mixed','neither'):
        x=er['example'](name)
        assert diagnose(x)['leading_match']==(name if name in ['repeat','alternate'] else 'neither')
        for step in ('0','-1','1','1/12'):
            x['step_squared']=step
            r=diagnose(x)
            assert r['leading_match']=='outside_test_domain' and not r['in_test_interval'] and not r['supplied_in_interval']
    x=er['example']('repeat')
    x['step_squared']='1/33'
    assert diagnose(x)['leading_match']=='neither'
    x['cone'][0][0]='-1/4'
    assert not diagnose(x)['inferred_in_interval'] and diagnose(x)['supplied_in_interval']
    assert diagnose(x)['leading_match']=='outside_test_domain'
    x.pop('step_squared')
    assert diagnose(x)['supplied_in_interval'] is None and not diagnose(x)['in_test_interval']
    print('PASS. ER90 interval, mismatch and mixed-term cases.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--case',type=Path)
    args=ap.parse_args()
    if args.case:print(json.dumps(diagnose(json.loads(args.case.read_bytes())),indent=2))
    else:tests()
