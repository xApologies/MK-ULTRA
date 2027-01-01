# Does the signal reach the returning contact in time?

**In the H2 reconstruction, the returning contact first shows a difference after the next transfer.** This result uses a supplied sampling clock and the synchronized pair of words. Five other candidate entries already differ before the transfer. Both candidate maps pass the same selection and survival gates. The delayed difference comes from normalization of a stock record. No transported angle or activation propensity enters that calculation.

## A matched comparison

Read [all_steps.csv](../input/all_steps.csv) with the inherited synchronized walk. The two words A = 210543 and B = 215043 exchange the silent mark at 0 with the transfer from 5 to 4. In A the last mark on the returning edge is the positive mark at 5. In B it is the silent mark at 0. Both next fire at 0. Thus the last **endpoint** and last **silent** endpoint are different questions.

The [checker](check_selection.py) submits copies of the six stocks after each mark. At contact i the two H2 copies hold $C_i$ and $C_{i+1}$ with indices modulo six. Each copy has total 36 in the recorded units. These are duplicate probes of the same ring. Add one zero reference slot, unit shell on the six contacts, constant potential input, identical chirality and unit recovery, resistance, vacancy and pair source on the contacts. Only the returned environment passes to the next call. The prescribed stocks follow the projected graph. This is an observation experiment. An autonomous H2 run would continue with its own R2 inventories and has no silent-mark input.

Under these conditions R1 gives unit surface at each probe. The R2 normalized gross input is $E_i=(C_i+C_{i+1})/\max_j(C_j+C_{j+1})$. Only the third sample differs.

| Word | Six unnormalized pair sums at sample three | $E_2$ | $E_5$ |
|---|---|---|---|
| A | 13, 10, 10, 10, 13, 16 | $5/8$ | 1 |
| B | 13, 10, 10, 13, 13, 13 | $10/13$ | 1 |

All five entries away from contact 5 are strictly smaller in A. At every sample in either word the returning contact 5 maximizes E. If the clock advances only after positive transfers, even the supplied stock arrays agree at every observation. Every deterministic H2 ledger and returned array then agrees for matched inputs. With six equal exposed slots and no zero reference slot, the source min–max normalizer sends the constant R1 input to zero. Both candidates disappear. These controls identify dependence on the clock and support.

## Why the signal arrives late

Use $J$ for adjacency memory after R2, $C'$ for corridor memory after R3 and $Z=J+C'$ for the R4 input. The zero reference remains zero. On the exposed entries the exact H2 candidate is
$$
 K_i=\frac{1+Z_i/\max Z}{2}.
$$
The factor here is the source mixture. The reasoning works for any strict convex mixture with the same two inputs, positive retention and positive writes, with the source normalization guards active. R5 recovery is one with zero burdens, so the margin is one. R6 passes. Because $\max K=1$ and the reference slot is zero, the returned corridor memory includes K itself through the existing survival write, followed by R7 relaxation.

Start both words with equal environmental records. At sample three $Z^A_5=Z^B_5>0$ while $Z^A_i<Z^B_i$ for every other exposed address. This follows from the R2 gross write and common R3 surface. As long as 5 maximizes $Z^B$, both denominators are equal to the common entry at 5. The candidate at 5 is one in both. All the other candidates are strictly smaller in A. The R7 write preserves this order. Later identical gross inputs preserve the strict adjacency inequalities at every finite step in exact arithmetic. The common R3 surface and positive corridor retention propagate the same order to the next Z. With balanced zero initial records, 5 remains maximal through the end of the two words by induction since it maximizes each gross input.

At the **first** step when $\max Z^B>Z^B_5$, every component of $Z^A$ is strictly below that maximum. Hence $K^A_5>K^B_5$ even though the two raw inputs at 5 still agree. The returned corridor memories at 5 separate on that step. This proves the exact first-separation criterion under the indicated order and support. A finite-precision implementation can eventually lose small differences.

## Source replay

Run the checker without arguments for rational stock tests. Pass a pinned MK-ULTRA checkout to replay only the verified H2 function bodies with their archived settings. The following delays are observations of those settings. No physical coefficient was selected.

- On the uninterrupted 72-mark walk, 5 alone maximizes K after both 12 and 48 marks. The other five entries differ. Those two passages have different past environments.
- To isolate the swap, compare A and B separately after **identical prefixes** of length 6 or 42 from that walk. Carry the environment through each prefix and follow both words with the same continuation 054321. Both comparisons give different returned corridor memories away from 5 by the end of the words. At 5 the first difference in K and returned corridor memory occurs after respectively **two or three further marks**. The first further mark already fires at 0. These are alternate continuations, separate from the uninterrupted replay.
- Restricting the probe to contacts 5 and 2 with a closed third slot gives the same initial split at 2 alone. The stock columns are $(5,3,4)$ and $(0,2,1)$ in site labels. Each supplies 18 units throughout the compared words.

## Boundary of the inference

R3 can carry contact history into R4. The r19 contracts N.22–26 allow ordered information at R5 and R6 and preserve the candidate identity inclusion. They leave the actual comparison and geometry to the realization. In H2 the one selected object is the pair of manifolds. The six entries probe its candidate map. They are not six independent selected ER links. The environmental chirality array is written and reported, while the R4 alignment reads the two manifolds' chirality. Neither reads the last marked endpoint. The monitored pooled candidate strength does not enter the R5 margin as an extra input.

A genuine early effect could still come through a different contact via the native neighbor term, or via another supplied pre-decision read. The relevant test is an independent evaluation of the propensities, neighbor term and base for the same directed occurrence before the update. The H2 code returns no such evaluation. QMO explicitly leaves the assembly into metric strengths open. A selected pair, a different candidate map and a different effective bridge weight require separate evidence.

**Pinned sources** at MK-ULTRA b64366b63976aba49dfb657ad3d87b3bd4ddfe14 are MK43U_H2_concurrent_traversal_reconstructed.py.txt lines 13–28, 75–106, 132–146, 187–193 and 370–533, phase3_ready_pipeline.json lines 87 and 157–158, r19 N-Nature.md lines 653–794, 0032-C17.md lines 2520–2590 and GR_QMO_API_CURRENT_CANONICAL.md lines 66246–66276. The archival configuration name inside the source is unrelated to the suspended P1 investigation.
