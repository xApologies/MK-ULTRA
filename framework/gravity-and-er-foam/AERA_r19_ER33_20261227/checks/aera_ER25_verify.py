"""Exact arithmetic for aera ER25, Python 3.10+, standard library.

Run python aera_ER25_verify.py for the examples in the note.
An optional JSON file checks an actual *supplied* finite R5 family.
Run python aera_ER25_verify.py candidates.json with a record such as

{
  "previous": ["12", "16"],
  "range": ["0", null],
  "candidates": {
    "A": {"mismatch": 0, "penalty": 2, "links": ["12", "13"]},
    "B": {"mismatch": 2, "penalty": 0, "links": ["12", "14"]},
    "C": {"mismatch": 1, "penalty": 1, "links": ["12", "15"]}
  }
}

Use exact integers or fractional/decimal strings. Null upper limit means
no finite upper bound. Each record is one complete alternative after
admissibility, with active-link IDs on a common carrier. Assume the
candidate family, remaining score inputs and active sets stay fixed over
the declared closed interval. No physical choices or tie breaks are made.
Forced changes refer to endpoint activity. They cannot pair reconnections.
"""
from fractions import Fraction as Q
import argparse
import json
from pathlib import Path

def require(ok, label):
    if not ok:
        raise ValueError(label)

def number(x):
    require(type(x) in (int,str,Q), 'Expected an integer or rational string')
    return Q(x)

def linkset(values):
    require(isinstance(values,list) and
            all(isinstance(x,str) and x for x in values),'Supply string link IDs')
    require(len(values)==len(set(values)),'Duplicate link ID')
    return set(values)

def classify(data):
    old=linkset(data['previous'])
    low,high=data['range']
    low=number(low)
    high=None if high is None else number(high)
    require(high is None or low<=high,'Empty penalty interval')
    entries=data['candidates']
    require(isinstance(entries,dict) and entries,'A nonempty family is required')
    rows={key:(number(c['mismatch']),number(c['penalty']),linkset(c['links']))
          for key,c in entries.items()}
    feasible={}
    for key,(m,p,links) in rows.items():
        a,b=low,high
        for other_m,other_p,_ in rows.values():
            # (p - other_p) times the free weight is at most other_m - m.
            delta=p-other_p
            if not delta:
                if m>other_m:
                    break
                continue
            cross=(other_m-m)/delta
            if delta>0:
                b=cross if b is None else min(b,cross)
            else:
                a=max(a,cross)
            if b is not None and a>b:
                break
        else:
            feasible[key]=[str(a),None if b is None else str(b)]
    require(feasible,'Finite family has no minimizers. Check inputs.')
    sets=[rows[k][2] for k in feasible]
    certain=set.intersection(*sets)
    possible=set.union(*sets)
    return {'minimizer_intervals':feasible,'always_active':sorted(certain),
            'possible_active':sorted(possible),'forced_open':sorted(certain-old),
            'forced_closed':sorted(old-possible),'retained':sorted(old & certain),
            'ambiguous':sorted(possible-certain)}

def coefficients(terms):
    p,q,r=map(number,terms)
    return 1-p-q,p+r

def activation(a,terms):
    m,b=coefficients(terms)
    return min(Q(1),max(Q(0),m*number(a)+b))

def tagged_mean(a,events):
    """Effective decomposition for a disjoint set of labelled outcomes."""
    a=number(a)
    require(0<a<1,'Use interior activation only')
    sums={k:Q(0) for k in ['open','close','joint','same']}
    total=mean=Q(0)
    for label,weight,successor in events:
        w,b=number(weight),number(successor)
        require(w>=0 and 0<=b<=1 and label in sums,'Invalid event')
        if label=='open': require(b>=a,'Opening decreases activation')
        if label=='close': require(b<=a,'Closing increases activation')
        if label=='same': require(b==a,'Unchanged label mismatch')
        total+=w
        mean+=w*b
        sums[label]+=w*(b-a)
    require(total==1,'Normalize admitted weights first')
    terms=sums['open']/(1-a),-sums['close']/a,sums['joint']
    m,b=coefficients(terms)
    require(m*a+b==mean,'Partition failed')
    return terms,mean

def tests():
    # The two exact affine coefficients suffice for equality for every a,
    # including after clipping. The third law supplies a different output.
    one=('1/4','1/4',0)
    two=('1/8','3/8','1/8')
    three=('1/8','3/8',0)
    require(coefficients(one)==coefficients(two)==(Q(1,2),Q(1,4)),'Affine identity')
    require(activation('1/2',one)==Q(1,2) and
            activation('1/2',three)==Q(3,8),'Threshold at half')
    print('I and II agree on the entire activation interval. III closes at the example threshold.')
    # Equal and opposite transfers at one site.
    require(sum([-1,1])==0 and sum(map(abs,[-1,1]))==2,'Stress versus transfer')
    data=json.loads(__doc__[__doc__.index('{'):__doc__.rindex('}')+1])
    result=classify(data)
    require(result['minimizer_intervals']=={'A':['0','1'],'B':['1',None],'C':['1','1']},
            'Single-point tie lost')
    require(result['retained']==['12'] and result['forced_closed']==['16']
            and result['ambiguous']==['13','14','15'],'Forced changes')
    print('Link 12 retained, 16 closed, 13/14/15 ambiguous. C matters at exactly 1.')
    data['range']=['1/5','1/4']
    require(classify(data)['forced_open']==['13'],'Interval restriction')
    data['candidates']['D']={'mismatch':1,'penalty':2,'links':['17']}
    require('D' not in classify(data)['minimizer_intervals'],'Dominated candidate')
    # Joint probabilities for two successive binary measurements.
    p00,p01,p10,p11=map(Q,['2/5','1/10','1/10','2/5'])
    f=p11+p10
    c=(p11-f*f)/(f*(1-f))
    require(p01/(p00+p01)==f*(1-c) and p10/f==(1-f)*(1-c),'Activity statistics')
    events=[('open','1/4',1),('close','1/4',0),('joint','1/2','3/4')]
    coeff,mean=tagged_mean('1/2',events)
    require(mean==Q(5,8) and coeff==(Q(1,4),Q(1,4),Q(1,8)),'Event example')
    print('Binary crossing identity and disjoint tagged-event decomposition verified.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description='ER25 exact finite corridor check')
    parser.add_argument('file',type=Path,nargs='?')
    args=parser.parse_args()
    if args.file is None:
        tests()
    else:
        record=json.loads(args.file.read_text(encoding='utf-8'),parse_float=str)
        print(json.dumps(classify(record),indent=2))
