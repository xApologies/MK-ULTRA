"""ER102. Exact checks for a Boolean gate on distinct positional pairs.

Only the full-diagonal one-bit comparison is tested. All input pairs are
present before the gate. A supplied list of candidate pairs, an independent
relative orientation, or a separate relation need not factor through the
endpoint data used below.
"""
from itertools import combinations
from collections import Counter

def check(ok, message):
    if not ok:
        raise AssertionError(message)
    print("PASS", message)

def edge(u, v):
    return (u ^ v).bit_count() == 1

def partitions(labels=(0,), n=8):
    # Restricted growth words enumerate each equality partition just once.
    if len(labels)==n:
        yield labels
    else:
        for j in range(max(labels)+2):
            yield from partitions(labels+(j,),n)

def signature(u, v, labels):
    return tuple(sorted((labels[u], labels[v])))

def factors(labels):
    outputs={}
    for u,v in pairs:
        k=signature(u,v,labels)
        if outputs.setdefault(k,edge(u,v)) != edge(u,v):
            return False
    return True

points=range(8)                         # binary xyz in the order 000 ... 111
pairs=tuple(combinations(points,2))
cube={(u,v) for u,v in pairs if edge(u,v)}
vertical={(u,v) for u,v in pairs if (u^v)==1}
check(len(cube)==12 and len(vertical)==4,"cube has eight horizontal and four vertical edges")
check(all(any(w!=v and edge(u,w) and not edge(v,w) for w in points)
          for u in points for v in points if u!=v),
      "each ordered pair of different labels has a distinguishing third position")
total,accepted=0,[]
for partition in partitions():
    total+=1
    if factors(partition): accepted.append(partition)
check(total==4140 and accepted==[tuple(points)],
      "only the discrete partition of all 4140 site partitions admits the full endpoint-only cube gate")

for handedness in (1,-1):
    tau=tuple((u%2,(1+handedness*(-1)**u.bit_count())//2) for u in points)
    check(signature(0,1,tau)==signature(0,7,tau) and
          signature(4,5,tau)==signature(4,3,tau) and
          (0,1) in cube and (0,7) not in cube and (4,5) in cube and (3,4) not in cube,
          "the two ER101 vertical edges each share a type with a forbidden pair for sign %d"%handedness)
    keys=sorted({signature(u,v,tau) for u,v in pairs})
    # Each endpoint type appears twice, so all ten unordered pairs of
    # types occur, including pairs of different sites with the same type.
    blocks=[{(u,v) for u,v in pairs if signature(u,v,tau)==k} for k in keys]
    histogram=Counter()
    subgraphs=set()
    for mask in range(1<<len(keys)):
        chosen=set().union(*(b for i,b in enumerate(blocks) if mask & (1<<i)))
        histogram[len(cube ^ chosen)]+=1
        if chosen<=cube: subgraphs.add(frozenset(chosen))
    check(len(keys)==10 and sum(histogram.values())==1024 and min(histogram)==4 and histogram[4]==4,
          "1024 symmetric layer-occupancy gates give a minimum of four errors for sign %d"%handedness)
    check(len(subgraphs)==4 and not any(A & vertical for A in subgraphs),
          "all four gates with no extraneous edges omit every vertical edge for sign %d"%handedness)
    def gate(u,v):
        zu,nu=tau[u]
        zv,nv=tau[v]
        return (zu==zv and nu!=nv) or (zu!=zv and u//2==v//2)
    check({(u,v) for u,v in pairs if gate(u,v)}==cube,
          "layer and occupancy plus the column relation reconstruct the positional cube for sign %d"%handedness)
    admissible=[]
    for word in range(1<<len(points)):
        bits=tuple((word>>u)&1 for u in points)
        augmented=tuple((*tau[u],bits[u]) for u in points)
        if factors(augmented): admissible.append(bits)
    check(len(admissible)==16 and all(all(a[u]!=a[v] for u,v in pairs if tau[u]==tau[v])
                                      for a in admissible),
          "16 of 256 extra bit assignments split all four doublets and allow a gate for sign %d"%handedness)
    # These examples use either existing internal coordinate, not an
    # independent calibration. Each assignment has its own decoding gate.
    for i in (2,1):
        coord=tuple((u>>i)&1 for u in points)
        decoded=[]
        for u in points:
            z,n=tau[u]
            parity=int((2*n-1)!=handedness)
            other=coord[u]^z^parity
            x,y=(coord[u],other) if i==2 else (other,coord[u])
            decoded.append(4*x+2*y+z)
        check(coord in admissible and decoded==list(points),
              "layer, occupancy and %s recover all eight labels for sign %d"%("x" if i==2 else "y",handedness))
