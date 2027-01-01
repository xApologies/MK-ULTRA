# Which occurrences are ready before departure?

The [archived projection](../language/relay.md) separates **presence**, **readiness on the current layer**, and **selection to leave**. A newly arrived occurrence can be present and already finished with the layer the receiver is about to process. This gives a precise exclusion before the next payment under the archived layer convention. It leaves the physical R5 reader to be established.

## Reconstructing readiness from the prefix

Let $u_j$ count the marks already processed at site $j$. For each occurrence $a$, let $x_a$ be its current site and $\ell_a$ its next unprocessed layer. Start at the [recorded initial sites](../input/strand_history.csv) with every counter zero. Just before a legal mark at $j$ compute

$$
P_j=\{a:x_a=j\},\qquad
R_j=\{a\in P_j:\ell_a=u_j\},\qquad s_j=(j-u_j)\bmod 3.
$$

Only after forming $R_j$ read the movers $B_j$ from the site and layer table. Require $B_j\subseteq R_j$. Each mover goes to $j-1$ modulo six. Every member of $R_j$ advances its counter once, including those who wait. Advance $u_j$ once. Everyone else retains their counter. The rule expresses one action per occurrence per recorded layer. It assumes the identification of a site's local mark number with its archived layer. It introduces no physical time scale.

The [checker](readiness.py) verifies the following results on all 636 arcs in the finite 18-layer projection. At each of the 373 count states, every incoming path agrees on all 36 positions and counters. This follows by induction in the sum of the site counts, comparing all predecessor updates. At every legal mark $R_j$ is exactly the synchronous population at that site and layer, including the recorded waiters. Every other occupant there has $\ell_a=u_j+1$.

Define $A$ by taking the **latest paid** mark from $j+1$ in the prefix. Its three arrivals are all still present whenever this mark exists. The counts below concern arcs from count states, without weighting them by the number of paths that reach each state.

| Local phase | Marks | Present | Ready | Ready from $A$ | Departing | Departing from $A$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 212 | 8 | 5 | 0 | 3 | 0 |
| 2 | 212 | 8 | 5 | 0 | 0 | 0 |
| 1 with prior payment | 204 | 8 | 8 | 3 | 3 | 1 in the saved assignment |
| 1 with no earlier payment in the record | 8 | 8 | 8 | unknown | 3 | unknown |

In phases 0 and 2 the three arrivals are precisely $P_j\setminus R_j$. In phase 1 the full population is ready. Consequently the **number** ready is already determined by the present local phase, $|R_j|=5+3\mathbf1_{\{s_j=1\}}$, at these marks. Two histories matched on this phase cannot differ in that count. Identifying *which* three arrived requires a witness of the incoming transfer or equivalent data.

## Two visits on one History

On the single word **14055322104305**, the first arrival from 0 is on layer 0. At the next mark, site 5 processes layer 0 silently. The three arrivals have already advanced to layer 1 and do not wait a second time. At the paid mark on layer 1, all eight are ready. The archived selection takes one of the three arrivals. Later, site 0 pays on layer 2 and site 5 pays on layer 2. The new arrivals have already advanced to layer 3. Every same-layer departure must use residents. Both paid marks at site 5 send $3/36=1/12$.

The check finds 314 directed starts followed immediately by a paid receiver mark or by the receiver's silent and paid marks in succession. On 178 starts both payments use the same layer. No arrival is ready for the second. On 136 starts the receiver pays on the following layer. All three arrivals are ready and the archive sends one. These totals refer to this restricted ordering of marks within the finite horizon.

## Can readiness, return and winding force one?

**No.** Keep the named prefix through **1405**, the [site and layer flows](../input/joint_history.csv), positions at the start and finish, local angular increment rule, and each occurrence's total signed angular and site winding. Allow the later individual movement sequences to vary. This intentionally relaxes the fixed second layer and inherited routing key used in the [seven-rule comparison](../language/routes.py).

At the first paid 5 the arriving triple is $A=\{0,16,26\}$ and the archived departure is $B=\{0,5,9\}$. For example, occurrence 0 moves then waits on layers 1 and 2, while 13 waits then moves. Both begin at site 5 and reunite at site 4 at layer 3. Exchange just those two segments. Both keep one move and one wait. The departure becomes $\{13,5,9\}$ with zero arrivals. The two paths preserve the same site-layer flows and rejoin with the same respective signed displacements and angles.

More generally, each member of $B$ can be paired with any of the other five occupants. For all 15 pairs the checker finds a later layer at which the two have made equally many moves since layer 1. They have therefore reached the same site and accumulated the same signed angle **over that segment**. For any desired triple, pair the removed and added occupants one to one, exchange each pair's segments up to its meeting, and retain the remainder of each path. The pairs are disjoint. The checker reconstructs all 636 advances for each triple, verifies the common prefix, all site-layer stocks and debits, the signed angular increments and each strand's return with total site displacement and angular increment both $-6$ in the recorded units.

| Number of arrivals sent onward $k$ | 0 | 1 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: |
| Distinct triples $\binom{3}{k}\binom{5}{3-k}$ | 10 | 30 | 15 | 1 |

These are realizable choices under the listed weaker constraints. They supply neither probabilities nor a claim of physical admission. The segment exchanges can change the individual intermediate Histories and need not obey a fixed routing key. They establish exactly why the extra routing information matters. At the later same-layer departure the readiness test alone permits choosing only from five residents.

## What the native sources license

- [r19 §§34.262–263](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/r19/edition/chapters/0034-C19.md#L3894-L3917) requires a composition carrying inherited History to continue from the actual arrival or an admitted change of representative preserving the required data, History and onward transport. If occurrences are declared as these representatives, an unrelated resident's departure cannot by itself certify continuation of the arrival. A separate resident departure can still be legal.
- [r19 §§34.1362–1364](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/r19/edition/chapters/0034-C19.md#L34322-L34395) explains why preservation of declared ancestry can leave multiple transports. The [R5 organization test](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/r19/edition/chapters/N-Nature.md#L701-L726) requires a supplied joint occupancy and recoverability assessment. [GR QMO](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L66116-L66120) limits the R4–R6 inclusion guarantee to corridor ancestry. These statements leave open whether the physical carrier exposes a share's counter or arrival witness.
- The [ER/Time-Shell sector in r19 (12.92a–b)](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/r19/edition/chapters/0012-FormalFoundations.md#L1220-L1240) first filters on chirality, Bandwidth, ancestry and recoverability. Among survivors with identical boundary adjacency, bulk projection and all other score inputs, every term agrees. Thus if one such candidate attains the minimum, all of them do. This remains true for any common supplied weights. The prefilter or an actual difference in the score data would have to distinguish those alternatives before selection could discriminate them. The projection supplies no calculation of these boundary inputs for the exchanged routes.

The same-layer exclusion is a kinematic result under the stated assignment. A physical feedback claim additionally requires a pre-firing map from the admitted occurrence data to a native gate or propensity and its resulting strength. No coefficient or extra activation rule is inferred from these counts.
