"""Conditional ER104 event algebra for exact supplied data. No native values are filled."""
from fractions import Fraction as F
from itertools import product
from dataclasses import dataclass

def clip(x):
    return min(1,max(0,x))

def update(a, opening, closing, forcing):
    if not 0<=a<=1: raise ValueError('activation outside [0,1]')
    return clip(a+opening*(1-a)-closing*a+forcing)

def propagate(interval,opening,closing,forcing):
    """Exact range at next step for fixed controls and full closed input interval."""
    l,h=interval
    if l>h: raise ValueError('empty activation interval')
    return tuple(sorted([update(x,opening,closing,forcing) for x in (l,h)]))

def outcome(interval, threshold):
    l,h=interval
    if not 0<=l<=h<=1: raise ValueError('invalid interval')
    if l>=threshold:return 'active'
    if h<threshold:return 'inactive'
    return 'both'

@dataclass(frozen=True)
class Contact:
    """One registered, directed contact in a specific realization."""
    realization: str
    address: str
    source_port: tuple
    target_port: tuple
    source_site: str
    target_site: str

@dataclass(frozen=True)
class Frame:
    """Inputs supplied after evaluating the readout and identifying its ordered domain.
    This data wrapper checks recorded consistency only, never physical witness validity.
    """
    contact: Contact
    step: int
    history: tuple
    admitted: bool
    activation: object
    threshold: object
    base: object
    amount: object

def frame_status(f):
    if type(f.admitted) is not bool:raise ValueError('unknown ordered-pair admission')
    if not f.admitted: return 'outside admitted domain',None
    if any(x is None for x in (f.activation,f.threshold,f.base,f.amount)):
        raise ValueError('incomplete frame')
    if not (0<=f.activation<=1):raise ValueError('invalid activation')
    active=f.activation>=f.threshold
    if f.amount!=0 and not active:raise ValueError('inactive transfer')
    return ('active' if active else 'inactive'),f.activation*f.base

def follow(f,g,token,opening,closing,forcing):
    """One surviving pair; no defaults for creation, reconnection or new marking."""
    if f.contact!=g.contact or f.step+1!=g.step:raise ValueError('require registered unchanged contact and consecutive steps')
    if f.history+(token,)!=g.history:raise ValueError('no exact history append')
    s,t=frame_status(f),frame_status(g)
    if not (f.admitted and g.admitted):raise ValueError('pair does not persist')
    if g.activation!=update(f.activation,opening,closing,forcing):
        raise ValueError('wrong activation on the new record')
    return s,t

def checks():
    # Finite arithmetic probes, not physical parameter assignments.
    xs=[F(t,4) for t in range(5)]
    n=0
    for a,o,c,r in product(xs,xs,xs,[-1,-F(1,2),0,F(1,2),1]):
        raw=a+o*(1-a)-c*a+r
        b=update(a,o,c,r)
        assert b==clip(o+r+(1-o-c)*a)
        for theta in xs+[2]:
            assert (b>=theta)==(theta<=0 or (theta<=1 and raw>=theta))
            n+=1
    print('PASS affine update, clipping and threshold including boundary',n,'comparisons')
    count=0
    for l,h,o,c,r in product(xs,xs,xs,xs,[-1,0,1]):
        if l>h:continue
        lo,hi=propagate((l,h),o,c,r)
        sweep=[update(x,o,c,r) for x in xs if l<=x<=h]
        assert (lo,hi)==(min(sweep),max(sweep))
        for theta in xs:
            verdicts={x>=theta for x in sweep}
            assert outcome((lo,hi),theta)==({1:'active',0:'inactive'}[next(iter(verdicts))] if len(verdicts)==1 else 'both')
        count+=1
    print('PASS all input interval cases including reversing slopes and collapse',count)
    # Logical extremal values and packet names only, no claim of actual admission.
    mark=Contact('case','p',('r1c1',0),('r1c2',0),'A','B')
    f=Frame(mark,0,(),True,0,1,1,0)
    g=Frame(mark,1,('open',),True,1,1,0,0)
    assert follow(f,g,'open',1,0,0)==(('inactive',0),('active',0))
    print('PASS activation at the successor does not require same-step transfer or a positive weight')
    from dataclasses import replace
    for bad,title in [(lambda:frame_status(replace(f,amount=1)),'premature transfer'),
                      (lambda:frame_status(replace(f,admitted=None)),'unknown pair status'),
                      (lambda:follow(f,g,'other',1,0,0),'mismatched History'),
                      (lambda:follow(f,replace(g,activation=0),'open',1,0,0),'old activation reused'),
                      (lambda:follow(f,replace(g,contact=replace(mark,target_port=('r1c2',1))),'open',1,0,0),'unwitnessed contact substitution')]:
        try:bad()
        except ValueError:print('PASS rejects',title)
        else:raise AssertionError(title)
    assert frame_status(replace(f,activation=F(1,2)))==('inactive',F(1,2))
    print('PASS strictly positive weight below threshold')

if __name__=='__main__':checks()
