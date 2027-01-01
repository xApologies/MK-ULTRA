"""Read both ledgers as finite intervals. Do not join the last row to the first."""
from collections import Counter,defaultdict
import csv,hashlib,io,sys
from pathlib import Path
here=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError("Enable assertions")
def read(name,digest):
    f=here.parent/'input'/name
    assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
    return list(csv.DictReader(f.read_text().splitlines()))
S=read('strand_history.csv','8ab00acb4840cfe1aa6749eabb357e0e69f05e901abe99662042b191b558de04')
J=read('joint_history.csv','34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0')
sites={(int(z['n']),int(z['j'])):z for z in J}
assert len(sites)==len(J)==108 and len(S)==648
sent=defaultdict(list); stock=Counter(); times=Counter()
out=io.StringIO();w=csv.writer(out,lineterminator='\n')
w.writerow(['share','start','first_move','site_return_cut','next_same_departure_in_window','outgoing_bond_at_site_return','next_action_at_site_return','directed_bonds_used'])
for label in range(36):
    v=[s for s in S if int(s['label'])==label]
    assert len(v)==18
    initial=j=int(v[0]['j'])
    edges=[]; phase=0
    for n,s in enumerate(v):
        assert int(s['n'])==n and j==int(s['j'])
        stock[n,j]+=1
        assert s['move_or_wait'] in ('M','W')
        mov=s['move_or_wait']=='M'
        phase+=1 if mov else -1
        assert phase==int(s['accumulated_angle_sixths'])
        if mov:
            sent[n,j].append(label)
            edges.append((n,j))
            j=(j-1)%6
        assert j==int(s['arrival_j']) and -len(edges)==int(s['accumulated_site_steps'])
    assert phase==-6 and j==initial
    assert len(edges)==6 and set(j for n,j in edges)==set(range(6))
    t=edges[-1][0]+1
    times[t]+=1
    action='unobserved' if t==18 else v[t]['move_or_wait']
    bond='unobserved' if t==18 else sites[t,(initial-1)%6]['bond_to_jplus1']
    if t<18:assert action=='W'
    w.writerow([label,initial,edges[0][0],t,'none',bond,action,len(edges)])
assert times==Counter({14:4,15:4,16:6,17:10,18:12})
for (n,j),z in sites.items():
    bond=sites[n,(j-1)%6]
    assert len(sent[n,j])==int(z['sent_to_jminus1_units36'])==-int(bond['F_to_jplus1_units36'])==3*int(bond['Q'])
    assert stock[n,j]==int(z['C_in_units36'])
for j in range(6):
    groups=[set(sent[n,j]) for n in range(18) if sent[n,j]]
    assert len(groups)==12 and set.union(*groups)==set(range(36)) and sum(map(len,groups))==36
p=here/'visits.csv'
if sys.argv[1:]==['--record'] and not p.exists():p.write_text(out.getvalue())
assert p.read_text()==out.getvalue()
print("PASS 36 circuits, each directed bond crossed once per share, 12 disjoint triples per address")
print("PASS first completed site returns after cut counts",sorted(times.items()))
print("PASS no observed second departure on a previously used directed bond. No periodic join.")

