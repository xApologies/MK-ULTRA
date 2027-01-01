# Do individual windings force the departing identities?

**All ten possible opening triples extend to a complete circuit.** The calculation keeps every label's observed past up to the decision, every other label's entire path, the aggregate six-site data at every update, and every label's final position and signed winding. This proves an ambiguity in those tests. The alternative completions are distinct labeled Histories after the decision. They are mathematical witnesses, with no assumption that the native generator admits every one.

## A local witness

The [saved labeled record](../source/strand_history.csv) has five opening residents at site 2 at update 2. Their labels are 12, 17, 22, 27 and 32. The [site record](../source/joint_history.csv) requires three departures to site 1. Hold all 31 other paths fixed, including every arrival from site 3. Restrict each label to at most one move per update. At updates 2 through 5 consider this change alone. M moves to the preceding site, W waits.

| Label | Saved actions | Alternative actions |
|---|---|---|
| 12 | MWWW | WWWM |
| 17 | WWWM | MWWW |

Both labels start that interval at site 2. The same two trajectories are followed in either case. Both end at site 1 with one move and three waits, so each has displacement −1 and angle change −2 sixths over that interval. The remaining data starting at boundary 6 can be copied exactly. In the alternative the departing triple is 17, 22, 32. A receipt matching only amounts, phases and eventual winding cannot detect this change. A record retaining the identity attached to the move can.

## Exact count

Let $p_i$ count moves of each of the five labels since the opening of update 2. At boundary $n$ each is at $(2-p_i)\bmod 6$. Its changes in lifted position and lifted phase since that opening are $-p_i$ and $2p_i-(n-2)$ in site steps and sixths of a turn. A candidate assignment is a vector $a$ of five zeros and ones. At each site the number of each action among these five must match the saved count there at this update, since every other path is fixed. The local phase is consistent at each arrival because its residue is $-2j-n$ modulo six. A move changes it by one sixth, a wait by minus one sixth.

Start with one path at $p=0$. For each vector passing the count test, add the multiplicity of $p$ to that of $p+a$, retaining the initial departing triple as a separate key. This counts each sequence of labeled moves once. At a prospective rejoin boundary require equality with all five original cumulative move counts. This suffices to copy the remaining suffix and restore every final lift. It does not erase differences in retained histories.

| Overlap with the recorded departing triple | Triples | Completions per triple | Total |
|---|---:|---:|---:|
| One | 3 | 312 | 936 |
| Two | 6 | 408 | 2,448 |
| Three | 1 | 504 | 504 |
| **All** | **10** | | **3,888** |

An independent check multiplies the binomial choices of movers at every site at every update. The nontrivial factors give $10\cdot3\cdot4\cdot3\cdot3\cdot2\cdot2\cdot3\cdot3=38{,}880$ histories before the endpoint condition. The five labels begin this interval together. Permuting their future paths distributes the three paths of six moves and two of five moves equally over ten possible assignments of final groups. The lifted endpoint counts are fixed as a multiset because labels at each occupied site of this five-label subsystem always have equal move counts before splitting. This follows inductively from the saved counts, which have this property. Exactly one assignment of final groups restores each label's original lift. This gives $38{,}880/10=3{,}888$. Counting completions gives no physical weighting or preference.

The [checker](check_forward.py) tests the count and [ten explicit witnesses](continuations.csv) against every row. All triples admit a return to the recorded positions and individual lifts by boundary 14. Exactly 504 completions start with the recorded triple. These are counts of possible later routes, not counts of internal re-resolution maps.

## What can still select the intended triple?

In the supplied opening History, 12, 22 and 32 waited twice. The other two moved and then waited. If the native selector uses only these prior actions within the opening pool and treats equal histories identically in a deterministic indivisible choice, the only three-element union of whole classes is the recorded triple. The counterexample violates that additional symmetry. Thus verifying the selector's actual inputs and symmetry is decisive. A rule using finer data, a probabilistic rule, or divisible content need not select an entire class. A selected source group also needs a receiving identity record.
