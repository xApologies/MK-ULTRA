# Which share continues at the next departure?

## Scope

The conclusions below hold inside the seven Study 31 routes. A route is a stationary reversible rule on the recovered 18 keys satisfying the initial observations, phase, 18-layer return and winding tests. A layer advances the strand record by one M (move) or W (wait). Site marks in a serialized execution can occur at different times. A lag of nine means nine earlier entries on that strand, regardless of how many other sites fired meanwhile.

Run `python check_selection.py` with Python 3 and assertions enabled. It reruns the inherited tests, reconstructs the seven routes in their original order, and examines only preceding motion letters as predictor inputs. Route 5 is the one reproducing all 648 archived motions. Its identification uses the full archive. No training or prospective empirical validation is claimed.

## Which occurrences can act?

Let $t$ be the sender's local layer, $j$ its site and $i=j-1$ modulo six. The key at layer $t$ is $(s,ab,r)$ with $s=(j-t)\bmod 3$, $ab$ the two previous letters in chronological order and $r=(\lfloor x/2\rfloor+t)\bmod 3$ for the supplied audit label $x$. The calculation grants that class when specified. Access to the audit label inside native ER has not been demonstrated. A decision $u$ sends the key to

$$
\left((s-1-\mathbf{1}_{u=M})\bmod 3,\ bu,\ (r+1)\bmod 3\right).
$$

At every positive mark in the conditional cyclic lift, the recipient's local layer is also $t$. The checker verifies both cases on all 432 positive marked arcs for each rule. The 18-layer cyclic lift is an explicit hypothesis. Other sites may have to move before the recipient is enabled.

| Sender phase | Recipient phase at receipt | Recipient's next scheduled payment | Eligible cohort | New shares continuing |
|---|---|---|---|---|
| 1 | 0 | Layer $t$ | Five residents | Zero |
| 0 | 2 | Layer $t+1$ after a silent mark | Five residents and three arrivals | One |

Both branches have eight shares physically counted upon receipt. In the first branch the arriving shares have already used their layer-$t$ action. In the second branch all three arrive with WM at the next payment. Their classes are $0,1,2$. Among the 18 keys the only MM key is $(2,\mathrm{MM},2)$. Its unique possible predecessor under a move is $(1,\mathrm{WM},1)$. Reversibility requires that predecessor to move. The other two arrivals must wait. Thus the continuing share is precisely the class-0 sender that becomes class 1 at the receiver. This implication already holds at the level of the reversible key constraint.

## What remains ambiguous?

At phase 1, two residents must also move. The seven rules realize all four ways to choose between MW and WW in each of the classes 0 and 2. At phase 0, WW class 2 always moves and the two choices are in classes 0 and 1. The four possibilities at either phase need not combine independently across phases.

A finite counterexample uses site 3 at layer 2. All seven alternatives have the same first two layers and the same current keys. Of arrivals $\{15,25,35\}$ only 35 continues. The complete departing teams are

$$
\{3,7,35\},\quad \{3,31,35\},\quad
\{7,21,35\},\quad \{21,31,35\}.
$$

Even the supplied class and two-letter record fail to identify the entire team at this point. Without the class, all three incoming two-letter records coincide. Any deterministic rule invariant under their permutations that sees only those records and common site variables must give them the same decision. It cannot select exactly one. This obstruction is confined to that observation set.

## Identifiability from earlier motion alone

Let $L_d$ be one's own motion $d$ layers before the recipient's departure. These tests require access to a linked occurrence history, or equivalent retained information. They do not require a numerical label as an input. The classifier applies only to eligible occurrences on the stated support.

**Archived rule.** An eligible occurrence moves at phase 0 exactly when $L_2=W$, and at phase 1 exactly when $L_7=L_9=W$. Phase 2 is silent. Among the three phase-1 arrivals $L_9=W$ alone selects the continuation. In chronological order the selected arrival has WWWMWWWWM and another has MWWMWWWWM. The last eight letters therefore cannot suffice. For the departure at $t+1$ the discriminating letter is at $t-8$, already earlier than the incoming transfer if this much history exists.

**Seven possible rules.** For a phase-1 arrival, read $(L_9,L_{11},L_{12})$ for each member of its incoming triple. Find the matching multiset in the table and continue its unique indicated member. The route number is an audit reference only.

| Route | Unordered incoming records | Continue |
|---|---|---|
| 1 | MWW, WMW, WWW | WWW |
| 2 | MMM, MWW, WMW | WMW |
| 3 | WMM, WMW, WWW | WMW |
| 4 | MWW, WWM, WWW | MWW |
| 5 | MMW, MWW, WMW | WMW |
| 6 | MWW, WWW, WWW | MWW |
| 7 | WMM, WMW, WWM | WMW |

Within the preceding 12 layers, this is the unique minimum fixed set of lag positions for the collective observation. For an individual known to be in the triple, the unique minimum fixed set is $(3,6,9,10,12)$. The five-letter words that move in that order are MWWWW, WMWWW, WWMMW, WMMMW and WWWWW. These minima concern fixed probes of individual binary motions within this window. They are not lower bounds on general encodings.

In route 7, the chronological words MMWWMWWWMWWM and WMWWMWWWMWWM yield W and M respectively. Their last 11 letters coincide. Even the joint observation of the triple cannot tell these two apart with a shorter contiguous window. All 12 letters plus site phase also determine the decision for every eligible resident across these seven rules.

The checker enumerates masks in order of cardinality. Each observation comprises the phase and the masked word, plus the multiset of all three masked words for the collective test. It succeeds exactly when every occurrence with equal observation has equal next motion. Each key occurs at every layer across the six sites. The checker extracts prefixes inside the 18-layer traces and verifies consistency at every earlier layer where the relevant prefix exists. It supplies no fictitious negative-time letters. At the initial cut, longer-window predictions generally require additional prehistory.

**Winding control.** Given a completed 17-letter prefix of the 18-layer return, six moves in the block force a move after five and a wait after six. Even observing all three incoming move counts jointly, no common preceding window length from 1 through 16 suffices across these routes. Counts contain the same information as the signed angle increment over a known window of length $d$, since that increment in sixths is $2\#M-d$. This identity supplies a late consistency check. It yields no early causal law.

## Physical limit

These comparisons address eligibility and identity. In either branch three shares of $1/36$ depart for a total of $1/12$. The change in overlap from zero to $1/36$ is a change in provenance. Nothing here supplies an ER opening or closure propensity, establishes a native read of the recovered class or linked lags, or derives a change in physical bridge strength. The lag indices are discrete consequences of a finite route search, with no added physical coefficient.
