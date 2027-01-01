"""Compare the one-hop target to serial proportional transfers with exact arithmetic."""
from collections import Counter
from csv import DictReader, writer
from fractions import Fraction as F
from io import StringIO
from itertools import combinations, permutations
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
src = here.parent/'source'
def read(name):
    with (src/name).open() as inp:
        return list(DictReader(inp))

sites = range(6)
rows = read('joint_history.csv')
paths = read('strand_history.csv')
assert len(rows) == 108 and len(paths) == 648
obs = {(int(r['n']), int(r['j'])):r for r in rows}
walk = {(int(r['n']), int(r['label'])):r for r in paths}
assert len(obs)==108 and len(walk)==648
def precedence(order):
    return all((j+1)%6 not in order or k < order.index((j+1)%6)
               for k,j in enumerate(order))

def serial(order, frac):
    """Column k is tagged with its origin k. Each step debits all origins equally."""
    mat = [[F(j == k) for k in sites] for j in sites]
    for j in order:
        for k in sites:
            amount = frac[j]*mat[j][k]
            mat[j][k] -= amount
            mat[(j-1)%6][k] += amount
    return mat

targets=[['n','from_site','to_site','amount_in_36ths','opening_sender_stock_in_36ths',
          'fraction_of_opening_stock','saved_labels','must_precede_if_proportional_and_serial']]
hist=Counter()
for n in range(18):
    def column(key):
        return [int(obs[n,j][key]) for j in sites]
    stock = column('C_in_units36')
    after = column('C_out_units36')
    # Infer the target before inspecting any moved, received or labeled records.
    # The stable triple (5,8,5) with a one-turn constraint fixes (3,3,0).
    assert stock == [(5,8,5)[(j-n)%3] for j in sites]
    send = [(3,3,0)[(j-n)%3] for j in sites]
    p = [F(a,b) for a,b in zip(send,stock)]
    assert send == column('sent_to_jminus1_units36')
    nonzero = [j for j in sites if send[j]]
    middle = [j for j in nonzero if send[(j+1)%6]]
    assert len(nonzero)==4 and len(middle)==2
    target = [[F(i==k)+p[k]*(int(i==(k-1)%6)-int(i==k)) for k in sites] for i in sites]
    def apply(mat):
        return [sum(v*w for v,w in zip(row,stock)) for row in mat]
    assert apply(target)==after
    opening=[set() for _ in sites]
    departures=[set() for _ in sites]
    closing=[set() for _ in sites]
    for z in range(36):
        r=walk[n,z]
        j=int(r['j'])
        k=int(r['arrival_j'])
        assert k==int(walk[(n+1)%18,z]['j'])
        opening[j].add(z)
        closing[k].add(z)
        if r['move_or_wait']=='M':
            assert k==(j-1)%6
            departures[j].add(z)
        else:
            assert k==j and r['move_or_wait']=='W'
    assert list(map(len,opening))==stock and list(map(len,departures))==send
    for j in nonzero:
        other=(j+1)%6
        targets.append([n,j,(j-1)%6,send[j],stock[j],str(p[j]),
                        ' '.join(map(str,sorted(departures[j]))),
                        f'X({other},{j})' if j in middle else ''])
    errors=Counter()
    for order in permutations(nonzero):
        M=serial(order,p)
        early=[j for j in middle if order.index((j+1)%6)<order.index(j)]
        errors[len(early)]+=1
        hist[len(early)]+=1
        assert (M==target)==(apply(M)==after)==precedence(order)==(not early)
        expected=[row[:] for row in target]
        for j in early:
            i=(j+1)%6
            expected[(j-1)%6][i]+=p[i]*p[j]
            expected[j][i]-=p[i]*p[j]
            assert p[i]*p[j]==F(9,40)
            assert apply(M)[(j-1)%6]-after[(j-1)%6]==F(9,5)
        assert M==expected
        # Now a labeled transfer keeps the selected opening labels eligible.
        # This is a separate reading of X from the proportional matrix.
        live=[v.copy() for v in opening]
        records=[[len(v)] for v in opening]
        for j in order:
            k=(j-1)%6
            assert departures[j]<=live[j]
            assert not (departures[j]&live[k])
            live[j]-=departures[j]
            live[k]|=departures[j]
            records[j].append(len(live[j]))
            records[k].append(len(live[k]))
            assert min(map(len,live))>=2 and sum(map(len,live))==36
        assert live==closing
        for j in middle:
            assert records[j]==[5, 8 if j in early else 2, 5]
    assert errors=={0:6,1:12,2:6}
    if n==2:
        assert departures[2]=={12,22,32} and departures[3]=={3,7,35}
        assert opening[2]=={12,17,22,27,32}
        assert stock[2]==after[2]==5 and stock[1]==5 and after[1]==8
        # If only the amount 3 is enforced after receipt, the entire set of eight
        # contains three new arrivals. Their identities distinguish the outcomes.
        all_eight=opening[2]|departures[3]
        counts=Counter(len(set(choice)&departures[3]) for choice in combinations(all_eight,3))
        assert counts=={0:10,1:30,2:15,3:1}
        assert F(3,len(all_eight))*len(departures[3])==F(9,8)
        assert F(3,len(all_eight))*len(opening[2])==F(15,8)
assert hist=={0:108,1:216,2:108}
assert len(targets)==73
# A cycle with all senders positive has no admissible precedence order.
assert not any(precedence(order) for order in permutations(sites))
# Each pair of antipodal zero senders leaves six compatible orders.
for r in range(3):
    assert sum(precedence(order) for order in permutations(j for j in sites if j%3!=r))==6
buf=StringIO(newline='')
writer(buf,lineterminator='\n').writerows(targets)
output=here/'targets.csv'
if sys.argv[1:]==['--write']:
    output.write_bytes(buf.getvalue().encode())
else:
    assert output.read_bytes()==buf.getvalue().encode()
print('PASS 72 target debits and their labels. 432 round-order tests with eligible opening labels.')
print('PASS 108 of 432 orders for serial proportional transfers on present stocks. All six senders active would create a precedence cycle.')
print('PASS X(2,1) label test, both intermediate amounts, and 56 alternatives after receipt.')
