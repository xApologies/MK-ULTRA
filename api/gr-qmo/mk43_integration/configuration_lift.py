"""Finite evaluator for the explicitly conditional Unit-String lift theorem.

This evaluates supplied realization data. It does not recover or choose a native
generator action, initialization, event partition, stopping rule or physical
model. Source-backed disjointness is a mathematical premise; prefix checks below
can reject inconsistent presentations but cannot certify native interpretation.
Witness strings and guard booleans do not authenticate native correspondence.
The orientation guard includes both chirality and orientation conditions.
"""
from fractions import Fraction
from dataclasses import dataclass
from collections import defaultdict
from typing import Mapping

GUARDS = frozenset(("typed_generator","bandwidth","orientation","topology",
                    "unit_normalization","persistence","admissibility","boundary"))

class UndefinedLift(ValueError):
    """No normalized row is established for the supplied realization."""

def rational(x):
    if isinstance(x,bool) or not isinstance(x,(int,Fraction)):
        raise TypeError("Use exact real rational data; no implicit complex/float conversion")
    return Fraction(x)

def validate_kernel(kernel):
    if not kernel: raise ValueError("Primitive state carrier is empty")
    states=set(kernel)
    for i,row in kernel.items():
        if not set(row)<=states: raise ValueError("Primitive endpoint missing")
        if any(rational(a)<0 for a in row.values()): raise ValueError("Negative scalarized admissibility")
        if sum(map(rational,row.values()),Fraction(0))!=1:
            raise ValueError("Source primitive row conservation must already hold")

def primitive_from_factors(alpha,theta,gamma):
    """Preserve A_ij=alpha_ij theta_ij gamma_ij; never renormalize the primitive."""
    if set(alpha)!=set(theta) or set(alpha)!=set(gamma):
        raise ValueError("Factor carriers differ")
    result={}
    for i,row in alpha.items():
        if set(row)!=set(theta[i]) or set(row)!=set(gamma[i]):
            raise ValueError("Factor transition domains differ")
        result[i]={}
        for j,a in row.items():
            a,t,g=map(rational,(a,theta[i][j],gamma[i][j]))
            if not 0<=a<=1 or g not in (0,1):
                raise ValueError("Violates source alpha/gamma domains")
            result[i][j]=a*t*g
    validate_kernel(result)
    return result

@dataclass(frozen=True)
class Configuration:
    identifier: str
    admissible: bool
    valuation: Fraction

@dataclass(frozen=True)
class Event:
    primitive_path: tuple
    destination: str
    generator: str
    source_witness: str
    guards: Mapping[str,bool]

def configuration_row(kernel,source,configurations,initialization,events,*,realization_source):
    """Return the normalized push-forward of a supplied finite cylinder family.

    All configurations, primitive probabilities, initialization and event readout
    are caller-supplied. Repeated/overlapping path cylinders are rejected. A
    source-defined event subdivision with the same scalar state path requires a
    richer realization, not invented equal weights or duplicate path counting.
    """
    validate_kernel(kernel)
    if not realization_source: raise ValueError("Missing realization provenance")
    if source not in configurations: raise ValueError("Missing source configuration")
    for key,c in configurations.items():
        if c.identifier!=key or c.admissible is not True or rational(c.valuation)!=1:
            raise ValueError("Configuration is outside the declared U_1 sector")
    if not set(initialization)<=set(kernel): raise ValueError("Initial state missing")
    mu={i:rational(v) for i,v in initialization.items()}
    if any(v<0 for v in mu.values()) or sum(mu.values(),Fraction(0))!=1:
        raise ValueError("A source-supplied normalized initialization is required")
    events=list(events);paths=[]
    for e in events:
        p=e.primitive_path
        if not isinstance(p,tuple): raise TypeError("Primitive paths must be tuples; no mixed presentation types")
        if not p or any(i not in kernel for i in p): raise ValueError("Invalid primitive path")
        if e.destination not in configurations: raise ValueError("Output outside U_1")
        if not e.generator or not e.source_witness: raise ValueError("Missing typed realization witness")
        if set(e.guards)!=GUARDS or any(type(v) is not bool for v in e.guards.values()):
            raise ValueError("All source-declared guards must be explicitly supplied")
        for q in paths:
            if p[0]==q[0] and (p[:len(q)]==q or q[:len(p)]==p):
                raise ValueError("Duplicate or overlapping primitive cylinder; no multiplicity rule invented")
        paths.append(p)
    mass=defaultdict(Fraction);receipts=[]
    for e in events:
        weight=mu.get(e.primitive_path[0],Fraction(0))
        for i,j in zip(e.primitive_path,e.primitive_path[1:]):
            weight*=rational(kernel[i].get(j,0))
        accepted=all(e.guards.values())
        if accepted:mass[e.destination]+=weight
        receipts.append({"path":e.primitive_path,"destination":e.destination,
                         "primitive_mass":weight,"accepted":accepted,
                         "generator":e.generator,"source_witness":e.source_witness})
    z=sum(mass.values(),Fraction(0))
    if z<=0: raise UndefinedLift("No positive admitted primitive mass; no default self-loop or zero-row normalization")
    if z>1: raise ValueError("Disjoint primitive events cannot exceed total initialized mass")
    row={d:v/z for d,v in mass.items() if v>0}
    assert sum(row.values(),Fraction(0))==1
    return {"kernel_row":row,"normalizer":z,"raw_masses":dict(mass),
            "event_receipts":receipts,"realization_source":realization_source,
            "status":"CONDITIONAL_SUPPLIED_REALIZATION_ONLY"}

def transition(row,f):
    """Evaluate T_U f at one row; summation requires all positive-support values."""
    return sum((p*f[d] for d,p in row.items() if p != 0),0)

def defect(source,row,f):
    """Evaluate (I-T_U)f at a row on its declared domain."""
    return f[source]-transition(row,f)

def verify_closed_sector(rows):
    """Only a supplied successor-closed positive-row sector supports powers."""
    states=set(rows)
    if not states: raise ValueError("Empty endomorphism sector")
    for row in rows.values():
        if any(rational(v)<0 for v in row.values()) or sum(map(rational,row.values()),Fraction(0))!=1:
            raise ValueError("Undefined or unnormalized sector row")
        if not {d for d,p in row.items() if rational(p)>0}<=states: raise ValueError("Successor leakage; no default closure")
    return True
