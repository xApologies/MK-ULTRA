"""ER102. Exact address assignment on an eight-position comparison graph.
No edge or anchor is inferred from a shared count. Coordinates in xyz order.
"""
from itertools import combinations, permutations, product
def check(test, label):
    if not test: raise AssertionError(label)
    print('PASS',label)

V=tuple(range(8))
pairs=tuple(combinations(V,2))
def edge(i,j): return (i^j).bit_count()==1
def pair(i,j): return tuple(sorted((i,j)))
E={p for p in pairs if edge(*p)}
n=tuple(int(i.bit_count()%2==0) for i in V)
z=tuple(i%2 for i in V)

def registrations(edges, load=None, layer=None, anchors=None):
    """All induced one-bit registrations to vertices 0..7.
    Optional load (positive-bottom convention) and layer are vertex arrays.
    anchors maps source labels to known target vertices. No physical activation
    or domain checks follow from this purely combinatorial test.
    """
    E0={pair(*e) for e in edges}
    if not E0<=set(pairs): raise ValueError('undirected distinct pairs on 0..7 only')
    for f in permutations(V):
        if anchors and any(f[i]!=j for i,j in anchors.items()):continue
        if load is not None and any(n[i]!=load[f[i]] for i in V):continue
        if layer is not None and any(z[i]!=layer[f[i]] for i in V):continue
        if all((pair(f[i],f[j]) in E0)==edge(i,j) for i,j in pairs):
            yield f

autos=list(registrations(E))
fixed=[f for f in autos if all(n[i]==n[f[i]] for i in V)]
layered=list(registrations(E,n,z))
check((len(autos),len(fixed),len(layered))==(48,24,4),
      '40320 assignments give 48 cube symmetries, 24 keep occupancy, four also keep layer')
check(len([f for f in layered if f[0]==0])==2,
      'a marked origin still leaves a horizontal exchange')
check([f for f in layered if f[0]==0 and f[5]==5]==[V],
      'the two ordered ER101 endpoints and the layer and occupancy tags fix the full labeling')
check({(f[4],f[1]) for f in fixed if f[0]==0 and f[5]==5}=={(4,1),(1,4)},
      'without the layer tags the two middles exchange even with fixed endpoints')
check(all({j for j in V if edge(f[0],j) and edge(f[5],j)}=={f[4],f[1]} for f in autos),
      'common neighbors reconstruct the unordered pair of intermediates')

lower=[i for i in V if not z[i]]
upper=[i for i in V if z[i]]
horizontal={(i,j) for i,j in E if z[i]==z[j]}
vertical_options=[]
for order in permutations(upper):
    match=set(zip(lower,order))
    if any(n[i]==n[j] for i,j in match):continue
    A=horizontal|{pair(*e) for e in match}
    vertical_options.append(A)
check(len(vertical_options)==4 and len({frozenset(A) for A in vertical_options})==4,
      'four possible cross-layer matchings after column tags are dropped')
check({((0,1) in A,(4,5) in A) for A in vertical_options}==set(product([False,True],repeat=2)),
      'the two fixed vertical pairs vary independently across these four matchings')
check(all(sum(1 for _ in registrations(A,n,z))==4 for A in vertical_options),
      'every resulting graph is isomorphic as a layer- and occupancy-labeled graph')
check(sum(A==E for A in vertical_options)==1,
      'the inherited column relation picks exactly one matching')

# A reindexing can be harmless. A fixed alignment with incompatible
# orientation transport and a nontrivial permutation can also fail.
def commutes(before,after,internal,external):
    return all(after[internal[u]]==external[before[u]] for u in V)
check(all(commutes(V,V,f,f) and commutes(V,f,V,f) for f in layered),
      'common address transport or a matching change of chart respects registration')
check(all(not commutes(V,V,V,f) for f in layered if f!=V),
      'mismatched transport fails despite agreement on layer and occupancy')
# A single-address value cannot give eight different outputs by forgetting u.
check(len({(0,u) for u in V})==8 and len({0 for u in V})==1,
      'eight component evaluations at one argument project to one outer address')
# Symbols rather than numerical field values from the archived uniform slice.
field={(u,c,p):tuple((k,c,p) for k in range(7)) for u,c,p in product(V,range(2),range(2))}
check(len(field)==32 and sum(map(len,field.values()))==224 and all(
       len({field[u,c,p] for u in V})==1 for c,p in product(range(2),repeat=2)),
       'the stated uniform seed has eight indices per slice with identical seven-channel records')

