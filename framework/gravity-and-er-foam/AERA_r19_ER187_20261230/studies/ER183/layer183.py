"""Finite illustrations of the restricted orbit implication in ER183.
Each step has three diagnostic flags. change local orbit, change other
component's orbit, update an internal label. This supplies no physical law.
"""
from itertools import product

def verify():
    count=strong=parent_moves=0
    events=list(product((0,1), repeat=3))
    for n in range(6):
        for word in product(events,repeat=n):
            local=other=value=0
            count+=1
            within=[]
            changes=[]
            parent=[]
            strata=[]
            common_stratum=[]
            observed=[]
            for index,(a,b,d) in enumerate(word,1):
                before=(local,other)
                local,other,value=local^a,other^b,value^d
                if local!=before[0]:
                    changes.append(index)
                # Compare the fine and common partitions.
                for classes,log in [((0,1),strata),((0,0),common_stratum)]:
                    if classes[before[0]]!=classes[local]:log.append(index)
                else:
                    within.append((index,value))
                if before!=(local,other):parent.append(index)
                observed.append(local)
            assert common_stratum==[] and strata==changes
            if all(x==0 for x in observed):
                strong+=1
                assert changes==[] and strata==[] and len(within)==n
                parent_moves+=bool(parent)
    assert strong==sum(4**n for n in range(6))
    assert parent_moves==strong-sum(2**n for n in range(6))
    print('PASS',count,'diagnostic histories,',strong,'preserve the local orbit at all cuts. Of these,',parent_moves,'still change the parent orbit.')
if __name__=='__main__':verify()
