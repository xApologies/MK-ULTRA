# Where the difference originates and how to separate its effects

All calculations here concern the [six-location H2 probe](../h2/h2.md). It receives stock snapshots. There is no assertion that a physically admissible ER event is defined by a marked address, that the supplied samples are field times, or that the composite H2 score is an ER weight.

## 1. The original opposite reading has no independent stock content

Let $G_i=C_i+C_{i+1}$ in the archived units of $1/36$. For any conserved total T on the six-cycle,
$$
 G_0+G_2+G_4=T=G_1+G_3+G_5 .
$$
Contacts 0 and 4, the immediate neighbors of 5, determine its opposite sum $G_2$ exactly. This is also true of the normalized observations $E_i=G_i/M$ on the saved profiles. With four stocks of 5 and two of 8, $M$ is 16 when the highs touch and 13 otherwise. At 16 there is only one maximal contact. At least one of contacts 0 and 4 must read $5/8$ or $13/16$. At 13 neither can read either value. Consequently
$$
 E_2=36/M-E_0-E_4
$$
with M determined by the two neighbor readings. [The check](check_profiles.py) covers all 63 stock/phase profiles and every choice of target.

At the distinguishing third sample the two original schedules give

| Word | $G_0,G_2,G_4$ | $G_5$ | $M$ | $E_0,E_4$ | $E_2$ |
|---|---|---:|---:|---|---:|
| A 210543 | 13,10,13 | 16 | 16 | 13/16,13/16 | 5/8 |
| B 215043 | 13,10,13 | 13 | 13 | 1,1 | 10/13 |

Even one of the two near exposures at sample three uniquely identifies A among the 20 orders in this synchronized phase. At that sample the change in the maximum explains the entire opposite contrast. Observing it cannot distinguish transmission from 2 from a calculation based on the nearer contacts. This concerns gross exposure. Later state variables can remember earlier calculations involving other locations.

## 2. An older order can affect the candidate through retained memory at 2

Use two distinct admissible projected histories with a shared start and a common second round. Digits are marked sites. Samples are counted from one.

| History | Round one | Round two | Next donor |
|---|---|---|---|
| P | 410352 | 254103 | 0 |
| Q | 410532 | 254103 | 0 |

These differ only in the order of a transfer at 3 and a silent mark at 5. Their positive donor lists and all stock snapshots just after positive transfers agree. At sample four the gross sums at 1 and 3 change. At every other sample all stocks match. **At contacts 0, 2, 4 and 5 all twelve raw sums and all twelve normalized gross inputs agree exactly.** This control matches contact sums and adjacency inputs. It does not require each endpoint of every summed pair to have the same individual stock.

Write J for the adjacency write, H for the earlier returned corridor record, $Z_i=J_i+m+vH_i$ for the R4 input and $K_i=(1+Z_i/\max Z)/2$ for the candidate. Here m and v are the archived R3 blend and retention. At the four final samples the results are as follows. Rows compare P with Q. The inequalities are strict.

| Completed marks | Maximizer on both histories | $K_5$ | Returned corridor at 5 |
|---:|---:|---|---|
| 9 | 1 | P lower | P lower |
| 10 | 2 | P higher | P lower |
| 11 | 2 | P higher | P lower |
| 12 | 2 | P higher | P lower |

The opposite location is the unique maximizer for the last three samples. Its adjacency J is identical throughout. Its Z difference must therefore come from H, the retained corridor record at that address. The same holds for the differing numerator at 5. The actual computation at the last three samples obeys
$$
 Z_5^P<Z_5^Q,\quad Z_2^P<Z_2^Q,\qquad
 Z_5^P Z_2^Q>Z_5^Q Z_2^P .
$$
With a common denominator the first inequality would force the candidate at 5 lower in P. The observed ordering is reversed exactly by the differing denominator at 2. Contact 2 therefore demonstrably participates in the pre-firing read in this calculation. It need not be the original source of the information. Earlier sample 9 already distinguishes the two histories through contact 1.

The [rational enclosures](check_profiles.py) certify that the final $K_5^P-K_5^Q$ is strictly between $5/10^7$ and $6/10^7$. These numbers bound a computed outcome only. The [source replay](../replay_log.txt) independently verifies the ranking and shows that the returned persistent and corridor memories at 5 still rank the other way. Sampling only positive events gives identical ledgers. The result depends on the existing observer settings and timing. It cannot establish that an actual firing senses an effect of this size.

## 3. A second test reaches the surviving record

For [X and Y after 431025](../h2/h2.md), $Z_2^Y$ alone exceeds $Z_5^Y$ at sample 12. At that sample the source write gives $H_5=lV_5+bK_5$. With the actual inputs,
$$
 H_5^Y < H_5^X < H_5^Y+b(1-K_5^Y).
$$
The right side is what the final formula would give in Y if 2 did not exceed 5 and all other inputs stayed fixed. Thus the denominator at 2 is decisive even for the ordering of the two **returned corridor memories**. The substituted expression is a test of dependence inside the formula. It need not correspond to an independently realizable physical History.

These results are distinct from transport along three successive graph edges. The shared maximum in this observer is a single calculation over all six entries. The gates admit the same pair in both cases, and its actual ER activation and base remain separate inputs.
