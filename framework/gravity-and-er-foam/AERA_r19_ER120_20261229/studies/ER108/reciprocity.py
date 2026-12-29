"""ER108. Independent directed-support test in the aligned B chart.
Conditional on a fixed graph on the four addresses. All consecutive perimeter
edges compose, irrespective of earlier History. No edge value or probability is
chosen. Graphs are counterfactual diagnostic inputs, never native coefficients.
"""
from itertools import permutations, product
from collections import Counter

if not __debug__:
    raise RuntimeError("Please enable Python assertions.")

ports = ('00', '11')
corners = ('01', '10')
arcs = tuple((x,y) for x,y in permutations(ports+corners,2)
             if (x in ports) != (y in ports))
assert len(arcs) == 8


def through(graph,p):
    q, = set(ports)-{p}
    return {m for m in corners if (p,m) in graph and (m,q) in graph}


def relative(p,m):
    # The departing null on the previous seed is the column reflection of p.
    departure = 1-int(p[1])
    return int(m[1]) ^ departure


def verify():
    totals=Counter()
    for mask in product((0,1),repeat=len(arcs)):
        graph={edge for edge,present in zip(arcs,mask) if present}
        reverse={(y,x) for x,y in graph}
        totals["all"]+=1
        reversible=graph==reverse
        if reversible:
            totals["reversible"]+=1
            assert through(graph,'00')==through(graph,'11')
        for p in ports:
            q,=set(ports)-{p}
            assert through(graph,p)==through(reverse,q)
            assert all(relative(p,m)!=relative(q,m) for m in through(graph,p))
        for sense in (0,1):
            # All through paths obey the specified rule for both entrances,
            # and at least one exists for each entrance.
            if not all(through(graph,p)=={m for m in corners if relative(p,m)==sense}
                       for p in ports):continue
            assert not reversible
            totals[sense,"through"]+=1
            if not all(relative(p,m)==sense for p,m in graph if p in ports):
                continue
            totals[sense,"first"]+=1
            if not all((y,x) not in graph for x,y in graph):
                continue
            totals[sense,"no return"]+=1
            assert len(graph)==4
    assert totals["all"]==256 and totals["reversible"]==16
    for s in (0,1):
        assert [totals[s,k] for k in ("through","first","no return")]==[9,4,1]
    print("PASS 256 directed supports, 16 reciprocal. No reciprocal support forces a common sense at both entrances.")
    print("PASS either uniform sense: 9 supports for through paths, 4 also force first steps, 1 also forbids immediate returns.")


if __name__=='__main__':verify()
