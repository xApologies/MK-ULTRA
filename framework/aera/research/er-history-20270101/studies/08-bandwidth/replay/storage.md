# A forecast from three incoming storage readings alone

This result tests what information the History carries. It requires the unforced traveling sector and the symmetric interval allocation of [the wave calculation](../sector/transfer.md). It predicts the net wave transfer under a specified readout. It does not turn every scalar History into a current or identify the units with those of native continuity.

## 1. One site supplies the amount

Suppose the stored readings are $B_j[n]=k E_j^-[n]+b_j$ where $k>0$ is a common conversion, and $b_j$ is any fixed site offset. For a selected site use only the amounts at depths $n-2,n-1,n$. In that order call them $u,v,w$. Define
$$
 m=(u+v+w)/3,\qquad
 A=\sqrt{\tfrac23[(u-m)^2+(v-m)^2+(w-m)^2]} .
$$
Then the outgoing and incoming amounts in the recorded scale are
$$
 \boxed{S=A+m-u,\qquad R=A+m-w.}
$$
The next reading is $w+R-S=u$. In particular the formula looks back two intervals to decide how much moves. The amount retained from the incoming wave is nonnegative. A fixed offset is not counted as content for this purpose.

**Derivation.** Let $T$ be the conserved wave total. From [the phase readout](../phase/phase.md), $E_j^-/T=(3+\Re(\xi^{-1}Y))/18$, where $\xi=e^{2\pi i/3}$ and the unit complex phase Y changes to $\xi^{-1}Y$ every step. The three centered samples are $kT/18$ times three cosines spaced by a third of a turn. Their sum is zero and sum of squares is $3/2$ before scaling. It follows that $A=kT/18$ and $m=3A+b_j$. The oldest centered reading is $A\Re(\xi Y)$, so the amount sent is $A(1-\Re(\xi Y))$. The current centered reading yields the amount received in exactly the same way. This proves both identities and explains the cancellation of $b_j$. For normalized fractions with no offsets the common mean is $1/6$ and $A=1/18$, so the sent fraction also equals $B_j[n]+B_j[n-1]-5/18$.

The two most recent local readings alone are insufficient for this broader observation model. For instance the chronological triples $(8,5,5)$ and $(2,5,5)$ can occur with opposite phases of the centered storage oscillation and different fixed offsets. They have the same last two readings but send 0 and 4 units respectively. These are exact counterexamples, with the same amplitude 2. Three samples suffice at unknown offset. If an independent wave scale and offset are supplied, fewer data can suffice.

## 2. The ring supplies the direction

For each site subtract its own three-reading mean. Test both shifts $\sigma=+1,-1$. The wave sector requires for both adjacent pairs of recorded depths
$$
 B_j[t]-m_j=B_{j-\sigma}[t-1]-m_{j-\sigma}.
$$
For a nonconstant repeated triple both signs cannot pass. Otherwise the centered triple would have period two and three, hence be constant. This identifies the direction of the advancing storage pattern. The recipient of a transfer from j is $j-\sigma$. The energy travels oppositely in this branch. Reflected inputs reverse the signed bonds and preserve the amounts. The six-site predictor rejects a flat pattern, a missing common amplitude, a failure of opposite-site equality after centering or an inconsistent direction. It requires exact inputs. It performs no fit and does not pick a tolerance.

The incoming amount at site j must equal the outgoing amount at $j+\sigma$. The total energy transported on one update is $6A=kT/3$. The flow is therefore consistent with the [sharp bound](../sector/transfer.md). The local amplitude **selects** the common current here because the traveling-wave rule was independently used in the derivation. Site balance alone permits adding the same circulation to all edges without changing any storage record.

## 3. A stable observation in the sense of r19 chapter 33

For the selected three-phase pattern take the finite states $s=0,1,2$ with label held fixed, the advance operation $s\mapsto s-1\bmod3$, and the present observation $(5,8,5)$. The initial observation classes are $\{0,2\},\{1\}$. The advance from 0 yields 5 while the advance from 2 yields 8. One refinement by r19 §§33.167–172 separates them, leaving three singleton classes. The ordered pair (previous, current) is $(8,5),(5,8),(5,5)$ respectively and realizes this coarsest stable refinement. If changing the marker or selecting paths is also allowed, further distinctions can be required, as [the prefix test](../history/online.md) shows.

## 4. Chronological replay

The original record is [joint_history.csv](../source/joint_history.csv) from the preceding study. Only H is passed to the independent wave forecast and only the incoming C columns to [the storage predictor](predict.py). In increasing order, without wrapping the record, two field readings allow predictions at depths 1 through 17, giving 102 signed bonds. Three storage readings allow depths 2 through 17, giving 96. All 96 sent amounts, signed currents and outgoing amounts match. In 32 of these 96 cases both bond endpoints have equal incoming storage and the measured current is nonzero. See [the complete comparison](predictions.csv).

For example at depth 2 site 2 has history $(5,8,5)$, so $m=6$, $A=2$ and $S=3$. Site 1 currently has 5 and receives those 3. Its own history $(8,5,5)$ tells it to send zero. The two neighbors have equal current amounts and different retained phases.

The [replay checker](check_replay.py) includes symbolic arbitrary-phase identities, tests all shifts of the saved sequence, reflects the spatial order and adds fixed site offsets. The record was generated by the previous mathematical study. This is a test of algebra, chronology and information loss on a known model, with no independent physical observations.
