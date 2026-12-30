"""Checks and an explicit restricted frame assembly for corridor-dependent geometry.

The author has specified both corridor regimes. This module does not authenticate
a physical native instance, supply missing changing-geometry assembly, identify
ER and Unit-String carriers, or invent a probability/closure/boundary law.
"""
from dataclasses import dataclass
from fractions import Fraction as F
try:
    from . import native_configuration_correspondence as frame
    from .configuration_lift import rational
except ImportError:
    import native_configuration_correspondence as frame
    from configuration_lift import rational

AUTHOR_STATUS='AUTHOR_CORRIDOR_SCOPE_ADOPTED'
FIXED_REGIMES=('T5','T6','T7',*(f'R{i}' for i in range(8)))

@dataclass(frozen=True)
class ERGeometry:
    """Finite declared component with an explicit finite admissible path family.

    This is an input-restricted checker, not enumeration of all native paths.
    Boundary None means unavailable, while () may explicitly represent no boundary.
    """
    vertices:tuple
    edges:tuple
    weights:tuple
    paths:tuple
    boundary:object
    source:str

def er_metric(g):
    if not isinstance(g,ERGeometry):raise TypeError('ER geometry required')
    vertices=g.vertices
    if not isinstance(vertices,tuple) or not vertices or len(set(vertices))!=len(vertices):raise ValueError('Explicit distinct finite vertices required')
    if any(not isinstance(v,str) or not v for v in vertices):raise ValueError('Invalid vertex identifier')
    if g.boundary is None or not g.source:raise ValueError('Missing source-defined boundary/geometry declaration')
    edge_set=set(g.edges)
    if len(edge_set)!=len(g.edges):raise ValueError('Repeated edge declaration')
    if any(len(e)!=2 or e[0] not in vertices or e[1] not in vertices or e[0]==e[1] for e in g.edges):raise ValueError('This checker requires a finite loop-free declared component')
    if any((v,u) not in edge_set for u,v in g.edges):raise ValueError('Symmetric adjacency required')
    w={ (u,v):rational(x) for u,v,x in g.weights }
    if len(w)!=len(g.weights) or set(w)!=edge_set:raise ValueError('Weight incidence mismatch')
    if any(x<=0 or w[v,u]!=x for (u,v),x in w.items()):raise ValueError('Positive symmetric relational strength required')
    if not isinstance(g.paths,tuple) or len(set(g.paths))!=len(g.paths):raise ValueError('Explicit distinct finite paths required')
    distance={}
    for p in g.paths:
        if not isinstance(p,tuple) or not p or any(v not in vertices for v in p):raise ValueError('Invalid admitted path')
        if any((u,v) not in w for u,v in zip(p,p[1:])):raise ValueError('Path uses a missing edge')
        length=sum((F(1)/w[u,v] for u,v in zip(p,p[1:])),F(0))
        pair=(p[0],p[-1]);distance[pair]=min(distance.get(pair,length),length)
    if set(distance)!={(u,v) for u in vertices for v in vertices}:raise ValueError('Incomplete connected-component distance domain')
    for u in vertices:
        for v in vertices:
            d=distance[u,v]
            if d<0 or (d==0)!=(u==v) or d!=distance[v,u]:raise ValueError('Declared distance is not a metric')
            for z in vertices:
                if d>distance[u,z]+distance[z,v]:raise ValueError('Admitted path family does not yield the required triangle inequality')
    return distance

def fixed_er_check(before,after):
    b=er_metric(before);a=er_metric(after)
    fields=('vertices','edges','weights','paths','boundary')
    changed=[f for f in fields if getattr(before,f)!=getattr(after,f)]
    return {'preserved':not changed and b==a,'changed_components':changed,
            'before_distance':b,'after_distance':a,'metric_equal':b==a,
            'native_instance_verified':False,
            'scope':'Exact supplied full tuple; equal distance or total length alone does not erase changed retained data.'}

def no_shortcut_check(local,ambient):
    a=er_metric(ambient);d=er_metric(local)
    if not set(local.vertices)<=set(ambient.vertices):raise ValueError('Local carrier not contained in ambient carrier')
    # A check of evaluated distances, not an inference from unchanged local edges.
    failures=[(u,v) for u in local.vertices for v in local.vertices if a[u,v]!=d[u,v]]
    return {'ambient_restriction_equal':not failures,'discrepancies':failures,'native_instance_verified':False}

@dataclass(frozen=True)
class UnitStringGeometry:
    curve_definition:object
    metric_definition:object
    vertices:tuple
    incidence:tuple
    boundary:object
    tangent_domain:object
    source:str
    connection_scope:str='internal_frame_representation_on_declared_fixed_base'

def validate_unit_geometry(g,c):
    if not isinstance(g,UnitStringGeometry):raise TypeError('Separate Unit-String geometry declaration required')
    # Identifiers alone were already present in the old evaluator; they are not
    # accepted here as a complete mathematical geometry declaration.
    for value in (g.curve_definition,g.metric_definition):
        if not isinstance(value,(tuple,list,dict)) or not value:raise ValueError('Supply nonempty structured curve/metric declaration data, not a scalar or source name')
    if g.boundary is None or g.tangent_domain is None or not g.source:raise ValueError('Boundary/tangent/source data unavailable')
    if g.vertices!=tuple(v for v,_ in c.nodes) or g.incidence!=c.edges:raise ValueError('Retained address/incidence does not match the actual frame carrier')
    if g.connection_scope!='internal_frame_representation_on_declared_fixed_base':raise ValueError('An additional source-admitted geometric connection equivalence must be supplied for another connection interpretation')
    return True

def fixed_unit_check(before,after):
    for g in (before,after):
        if not isinstance(g,UnitStringGeometry):raise TypeError('Unit-String geometry required')
        if g.boundary is None or g.tangent_domain is None or not g.source:raise ValueError('Missing retained boundary/tangent/source data')
        if any(not isinstance(x,(tuple,list,dict)) or not x for x in (g.curve_definition,g.metric_definition)):raise ValueError('Nonempty structured curve/metric declarations required')
    fields=('curve_definition','metric_definition','vertices','incidence','boundary','tangent_domain','connection_scope')
    changed=[f for f in fields if getattr(before,f)!=getattr(after,f)]
    return {'preserved':not changed,'changed_components':changed,'native_instance_verified':False,
            'definition_semantics_verified':False,'intrinsic_normalization_independently_verified':False,'source_binding_verified':False,
            'scope':'Literal equality of supplied geometric data; no arbitrary isometry, normalization or physical projection.'}

def fixed_frame_row(c,states,kernel,sector,geometry,*,corridor,retained_sector_declaration,max_events=100000):
    if corridor not in FIXED_REGIMES:raise ValueError('T0-T3 and unselected T4 are not automatically admitted fixed objects')
    if not retained_sector_declaration:raise ValueError('Source-scoped retained-sector declaration required')
    validate_unit_geometry(geometry,c)
    old=frame.correspondence_row(c,states,kernel,sector,max_events)
    outputs={}
    for key,successor in old['outputs'].items():
        validate_unit_geometry(geometry,successor)
        # Explicit assembly: the exact supplied base data are carried forward,
        # while the existing verified map changes frames/transport/history only.
        outputs[key]={'configuration':successor,'geometry':geometry,
                      'preservation':fixed_unit_check(geometry,geometry)}
    return {'status':'AUTHOR_SCOPED_CONDITIONAL_FIXED_FRAME_REALIZATION',
            'author_scope_status':AUTHOR_STATUS,'corridor':corridor,
            'conditional_geometry_preserved':all(x['preservation']['preserved'] for x in outputs.values()),
            'outputs':outputs,'accepted_frame_result':old,
            'historical_component_status':old['status'],
            'historical_status_role':'Historical evaluator certification boundary; not a still-unanswered global author choice.',
            'primitive_weights_replaced':False,'history_erased':False,'native_instance_verified':False,
            'definition_semantics_verified':False,'intrinsic_normalization_independently_verified':False,'source_binding_verified':False,
            'unverified':'Source authentication of the supplied realized base, selected whole-object geometry, actual boundary/invariant/persistence predicates and any ER/Unit-String or physical-direction dictionary.'}

def t4_lock_readout(x,*,inherit,stabilize,admitted,close,vacuum):
    """Evaluate only explicitly supplied source maps, without a universal selector.

    No convergence, persistent-geometry or physical Higgs conclusion is inferred.
    """
    inherited=inherit(x);candidate=stabilize(inherited)
    selected=admitted(candidate)
    if type(selected) is not bool:raise TypeError('Admissibility must be Boolean')
    if not selected:
        return {'kind':'NO_SELECTED_LOCK','value':vacuum,'incoming':x,'inherited':inherited,
                'dynamical_convergence_proved':False,'later_fixed_geometry_proved':False}
    lock=close(candidate);lock_admitted=admitted(lock)
    if type(lock_admitted) is not bool:raise TypeError('Admissibility must be Boolean')
    return {'kind':'SELECTED_READOUT' if lock!=vacuum else 'VACUUM_READOUT','value':lock,'incoming':x,'inherited':inherited,
            'nonvacuum':lock!=vacuum,'stabilization_fixed':stabilize(lock)==lock,
            'closure_defined_on_lock':lock_admitted,
            'closure_fixed':close(lock)==lock if lock_admitted else False,
            'dynamical_convergence_proved':False,'later_fixed_geometry_proved':False}

def historical_affinity(chirality_i,chirality_j,cosine):
    if any(isinstance(x,bool) or x not in (-1,1) for x in (chirality_i,chirality_j)):raise ValueError('Historical two-chirality branch required')
    x=rational(cosine)
    if not -1<=x<=1:raise ValueError('Cosine outside admitted range')
    return (1+chirality_i*chirality_j*x)/2

def affinity_flip_pair(chirality_i,chirality_j,cosine,flip_i,flip_j):
    if type(flip_i) is not bool or type(flip_j) is not bool:raise TypeError('Specified before/after component flip pattern required')
    before=historical_affinity(chirality_i,chirality_j,cosine)
    after=historical_affinity((-1 if flip_i else 1)*chirality_i,(-1 if flip_j else 1)*chirality_j,cosine)
    expected=1-before if flip_i!=flip_j else before
    assert after==expected
    return {'before':before,'after':after,'identity_verified':True,
            'geometry_dictionary_established':False,'phase_II_probability_or_ER_strength_identified':False,
            'scope':'Historical affinity with fixed mismatch data and supplied flip pattern; no complete native update schedule/assembly.'}
