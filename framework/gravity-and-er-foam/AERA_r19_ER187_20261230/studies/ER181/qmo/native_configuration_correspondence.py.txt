"""Explicit finite frame-replay candidate; not an adopted native dynamics law.

The accepted configuration_lift evaluator is imported unchanged. This module
constructs its events and successor assemblies for a precise proposed carrier:
a normalized, fixed Unit-String path with retained primitive frame decorations,
a marked site, pure-gauge edge transport, and full ordered event history.
All primitive weights and the admitted frame block are input data. No uniform
law, coordinate update, probability over generators, or empty-row repair occurs.
The supplied domain certificate is an assertion to be authenticated separately,
not a proof of native correspondence.
"""
from dataclasses import dataclass,replace
from fractions import Fraction as F
from collections import defaultdict
try:
    from .configuration_lift import validate_kernel,configuration_row,Configuration,Event,GUARDS,rational
except ImportError:
    from configuration_lift import validate_kernel,configuration_row,Configuration,Event,GUARDS,rational

I=((F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(1)))
def matrix(a):
    if len(a)!=3 or any(len(r)!=3 for r in a):raise ValueError("Expected a three-dimensional orientation matrix")
    return tuple(tuple(rational(v) for v in r) for r in a)
def transpose(a):return tuple(zip(*a))
def multiply(a,b):
    return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(3)),F(0)) for j in range(3)) for i in range(3))
def determinant(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
           -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
           +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
def orientation(a):
    a=matrix(a)
    if multiply(transpose(a),a)!=I or determinant(a)!=1:raise ValueError("Orientation must lie in exact rational SO(3)")
    return a

@dataclass(frozen=True)
class Primitive:
    identity:str
    chirality:int
    rho:tuple
    layer:int
    admissible:bool
    def __post_init__(self):
        if self.chirality not in (-1,1) or isinstance(self.chirality,bool):raise ValueError("Invalid chirality label")
        if not isinstance(self.layer,int) or isinstance(self.layer,bool):raise TypeError("Layer must be integral")
        if self.admissible is not True:raise ValueError("Inactive primitive state")
        object.__setattr__(self,"rho",orientation(self.rho))

@dataclass(frozen=True)
class ReplayRecord:
    site:str
    primitive_path:tuple
    frame_word:tuple
    protocol_id:str

@dataclass(frozen=True)
class Decorated:
    path_source:str
    metric_source:str
    valuation:F
    nodes:tuple
    edges:tuple
    connections:tuple
    marked:str
    history:tuple=()

@dataclass(frozen=True)
class Sector:
    block:tuple
    horizon:int
    admitted_edges:tuple
    positive_edges:tuple
    source_certificate:str
    bandwidth_protocol:str
    premise_status:str="PROPOSED_NOT_ADOPTED"

def connection_map(c):return {(a,b):m for a,b,m in c.connections}
def validate_configuration(c,states):
    if not c.path_source or not c.metric_source or rational(c.valuation)!=1:raise ValueError("Retained base is not a declared normalized Unit String")
    node=dict(c.nodes)
    if len(node)!=len(c.nodes) or c.marked not in node:raise ValueError("Invalid marked node carrier")
    if any(s not in states for s in node.values()):raise ValueError("Missing primitive decoration")
    if len(set(c.edges))!=len(c.edges):raise ValueError("Repeated geometric edge")
    if any(a not in node or b not in node for a,b in c.edges):raise ValueError("Missing edge endpoint")
    con=connection_map(c)
    if len(con)!=len(c.connections) or set(con)!=set(c.edges):raise ValueError("Transport endpoints do not match retained edges")
    for (a,b),g in con.items():
        expected=multiply(states[node[b]].rho,transpose(states[node[a]].rho))
        if orientation(g)!=expected:raise ValueError("This implementation is restricted to globally synchronized flat frame decorations")
    last={}
    for r in c.history:
        if not isinstance(r,ReplayRecord):raise TypeError("History must retain explicit replay records")
        if r.site not in node or not isinstance(r.primitive_path,tuple) or len(r.primitive_path)<2 or not r.protocol_id:raise ValueError("Malformed retained history")
        if any(s not in states for s in r.primitive_path):raise ValueError("Missing retained-history state")
        expected_word=tuple(multiply(states[b].rho,transpose(states[a].rho)) for a,b in zip(r.primitive_path,r.primitive_path[1:]))
        if r.frame_word!=expected_word:raise ValueError("Retained history does not match primitive frame replay")
        if r.site in last and last[r.site]!=r.primitive_path[0]:raise ValueError("Retained histories do not concatenate")
        last[r.site]=r.primitive_path[-1]
    if any(node[v]!=s for v,s in last.items()):raise ValueError("Retained history endpoint differs from current state")
    return node

def validate_sector(c,states,kernel,sector):
    validate_kernel(kernel);nodes=validate_configuration(c,states)
    if set(kernel)!=set(states):raise ValueError("Kernel and primitive carrier differ")
    if any(k!=s.identity for k,s in states.items()):raise ValueError("Primitive identity mismatch")
    block=set(sector.block)
    if not block or len(block)!=len(sector.block) or not block<=set(states):raise ValueError("Invalid admitted frame block")
    if nodes[c.marked] not in block:raise ValueError("Retained marked state lies outside the sector")
    if not isinstance(sector.horizon,int) or isinstance(sector.horizon,bool) or sector.horizon<1:raise ValueError("Protocol must declare a positive integer horizon")
    if not sector.source_certificate or not sector.bandwidth_protocol:raise ValueError("Missing proposed domain/action declaration")
    if sector.premise_status!="PROPOSED_NOT_ADOPTED":raise ValueError("Evaluator does not certify author adoption or native scope")
    first=states[sector.block[0]]
    fixed=(first.chirality,first.layer,first.admissible)
    if any((states[s].chirality,states[s].layer,states[s].admissible)!=fixed for s in block):raise ValueError("This branch changes only orientation")
    if len({states[s].rho for s in block})!=len(block):raise ValueError("Duplicate frame-state aliases at one marked site; supply distinct retained microscopic data instead")
    # A covering witness relation proves existence; it selects no dynamical path.
    admitted=set(sector.admitted_edges)
    if len(admitted)!=len(sector.admitted_edges) or any(a not in block or b not in block for a,b in admitted):raise ValueError("Invalid admitted action relation")
    witnesses=sector.positive_edges
    if not witnesses or {a for a,b in witnesses}!=block:raise ValueError("Positive-edge witnesses must cover every admitted state")
    for a,b in witnesses:
        if (a,b) not in admitted or rational(kernel[a].get(b,0))<=0:raise ValueError("Invalid positive-successor certificate")
    return nodes

def assemble(c,states,path,protocol_id):
    """Compute F_c(P) by native component update and incident-edge covariance."""
    nodes=validate_configuration(c,states)
    if not isinstance(path,tuple) or len(path)<2 or path[0]!=nodes[c.marked]:raise ValueError("Replay must start at the retained marked state")
    con=connection_map(c);word=[]
    for before,after in zip(path,path[1:]):
        if before!=nodes[c.marked] or before not in states or after not in states:raise ValueError("Broken primitive replay")
        s,t=states[before],states[after]
        if (s.chirality,s.layer,s.admissible)!=(t.chirality,t.layer,t.admissible):raise ValueError("Not an orientation-sector update")
        h=multiply(t.rho,transpose(s.rho));word.append(h)
        assert multiply(h,s.rho)==t.rho
        next_con={}
        for (a,b),g in con.items():
            left=h if b==c.marked else I
            right=transpose(h) if a==c.marked else I
            next_con[a,b]=multiply(multiply(left,g),right)
        con=next_con;nodes[c.marked]=after
    result=replace(c,nodes=tuple((v,nodes[v]) for v,_ in c.nodes),
                   connections=tuple((a,b,con[a,b]) for a,b in c.edges),
                   history=c.history+(ReplayRecord(c.marked,path,tuple(word),protocol_id),))
    validate_configuration(result,states)
    assert result.path_source==c.path_source and result.metric_source==c.metric_source and result.valuation==c.valuation
    return result

def enumerate_events(c,states,kernel,sector,max_events=100000):
    nodes=validate_sector(c,states,kernel,sector)
    if not isinstance(max_events,int) or max_events<1:raise ValueError("Invalid computational limit")
    frontier=[(nodes[c.marked],)]
    for _ in range(sector.horizon):
        nxt=[]
        for p in frontier:
            for j in sector.block:
                if (p[-1],j) in sector.admitted_edges and rational(kernel[p[-1]].get(j,0))>0:
                    nxt.append(p+(j,))
                    if len(nxt)>max_events:raise OverflowError("Exact enumeration limit exceeded; no partial or renormalized truncation returned")
        frontier=nxt
    if not frontier:raise AssertionError("Positive-successor certificate should ensure an event")
    return tuple(frontier)

def endpoint_key(c):
    """Forget only event history for a displayed marginal; keep full fibers."""
    return (c.path_source,c.metric_source,c.valuation,c.nodes,c.edges,c.connections,c.marked)

def correspondence_row(c,states,kernel,sector,max_events=100000):
    paths=enumerate_events(c,states,kernel,sector,max_events)
    source=c.nodes[tuple(v for v,_ in c.nodes).index(c.marked)][1]
    outputs={};configs={"source":Configuration("source",True,F(1))};events=[]
    for n,p in enumerate(paths):
        key=f"event-{n}"
        outputs[key]=assemble(c,states,p,sector.bandwidth_protocol)
        configs[key]=Configuration(key,True,F(1))
        events.append(Event(p,key,sector.bandwidth_protocol,sector.source_certificate,{g:True for g in GUARDS}))
    accepted=configuration_row(kernel,"source",configs,{source:F(1)},events,realization_source=sector.source_certificate)
    # Each event is identified by its primitive history, not by a duplicated action name.
    endpoint_masses=defaultdict(F);endpoint_fibers=defaultdict(list)
    for key,probability in accepted['kernel_row'].items():
        end=endpoint_key(outputs[key])
        endpoint_masses[end]+=probability
        endpoint_fibers[end].append({"output":key,"primitive_path":events[int(key.split('-')[1])].primitive_path,
                                     "conditional_mass":probability,"complete_successor":outputs[key]})
    # A concrete certificate gives strictly positive admitted mass without choosing dynamics.
    epsilon=min(rational(kernel[a][b]) for a,b in sector.positive_edges)
    bound=epsilon**sector.horizon
    assert F(0)<bound<=accepted["normalizer"]<=1
    assert all(dict(d.nodes)[d.marked] in sector.block for d in outputs.values())
    return {"status":"PROPOSED_EXPLICIT_CORRESPONDENCE_NOT_NATIVE_ADOPTION",
            "source_state":source,"events":paths,"outputs":outputs,"row":accepted,
            "endpoint_marginal":dict(endpoint_masses),"endpoint_fibers":dict(endpoint_fibers),
            "positive_edge_certificate":sector.positive_edges,"positive_mass_lower_bound":bound,
            "step_scope":"single proposed generator" if sector.horizon==1 else "explicit fixed-length composite macrostep, not automatically an Atlas generator edge",
            "ordinary_initialization":"retained marked state, no selected distribution",
            "history_erased":False,"physical_shape_changed":False}

def transport(c,path):
    if not path:raise ValueError("Empty transport path")
    con=connection_map(c);out=I
    for a,b in zip(path,path[1:]):out=multiply(con[a,b],out)
    return out
