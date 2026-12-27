# Where to resume the ER bridge research

**Recorded 27 December 2026 • Private supplement to aera r19 • ER16**

The current question concerns two separate beads in the state before surface lift. Does initialization and transport already distinguish the two sides on each bead? Keep the state fixed for each comparison. When using the archived R1–R4 process, record the initial registration at R1 and recheck it after any intervening R2/R3 change before evaluating R4.

## What the notes establish

A quiet bridge can be compatible with the candidate dynamics. Zero transfer by itself leaves an active link and a closed link observationally indistinguishable. The isolated elastic example gives a stability test under declared coefficients. Activation, identity, support costs, continuous survival and direct permission each need their own evidence. No universal minimum footprint, threshold, Occupancy fraction or lift law has been inferred.

An address in the recovered core need not have a known location in the shell. The complete schematic graph in r19 Figure 6.8 has two ways to match the graph while preserving core and shell roles. One is a reflection that exchanges the two outer attachments. Registration of one complete grid by its chirality pattern is possible in the archived control. That test reads values at sites. Our current question asks what happens along links.

## Exact result within the signed graph test

The labels below belong only to the [stored graph](checks/figure_6_8.json). They index the three core and nine shell sites on one bead. Coordinates in the file are illustration coordinates. An internal spoke is never evidence for an ER link across beads.

| Route | Visit order |
| --- | --- |
| Short loop 0 | c2 → c0 → s0 → s1 → s2 → c2 |
| Short loop 4 | c2 → c4 → s4 → s3 → s2 → c2 |
| Comparison D | c2 → c0 → s0 → s1 → s2 → s3 → s4 → c4 → c2 |
| Long loop | c4 → s4 → s5 → s6 → s7 → s8 → s0 → c0 → c4 |
| Core | c0 → c2 → c4 → c0 |
| Shell | s0 → s1 → s2 → s3 → s4 → s5 → s6 → s7 → s8 → s0 |

Assign each undirected edge a sign of +1 or −1. Write H with a route subscript for its product. The common return occurs twice and cancels. The three core-to-shell loops together traverse every spoke twice and every ring and triangle edge once. For each bead separately,

$$
H_0 H_4 = H_D = H_{\mathrm{core}}H_{\mathrm{shell}}H_{\mathrm{long}}.
$$

In the CRD example, f is the edge constraint bit and x is a local reorientation bit. With the conditional assignment $\sigma_{uv}=(-1)^{f_{uv}\oplus x_u\oplus x_v}$ every site bit cancels in a cycle. Hence $H_D=(-1)^{\sum_{e\in D} f_e}$. A global change of frame leaves this product unchanged. Globally synchronized edge comparisons as in r19 (1.60) give identity on every closed path. The separate connection case requires actual transport data.

| Only negative link, other signs +1 | Short 0 | Short 4 | Comparison | Minimum unit cost |
| --- | --- | --- | --- | --- |
| c2–s2 | −1 | −1 | +1 | 1 |
| c0–s0 | −1 | +1 | −1 | 1 |

Both examples can have the same site labels. A negative cycle forces at least one negative edge under every site reorientation. Each row attains the bound in its own constraint class. The cost example cannot identify which class the parent supplied.

## Decision for a pair of beads

Use this table only for two complete copies of Figure 6.8, both role-preserving matchings, equality of corresponding cycle products and allowance for consistent local sign conventions. With richer chirality, compare the actual transported values under the selected action.

| Evidence | Consequence under the signed test |
| --- | --- |
| A required edge action, matching rule or admitted path is unavailable | Undetermined. Leave the missing value unset. |
| Core products disagree or long-loop products disagree across beads | Neither candidate preserves the four cycle products. |
| Core and long products agree, and each bead has opposite short products | Exactly one matching. Match equal signs to select the ordering. |
| Core and long products agree, and both short pairs are the same constant pair | Both candidates remain. |
| Core and long products agree, and the unordered short pairs differ | Neither candidate passes. |

A unique correspondence does not establish LocalAccess, incident edge creation, measurable transfer or bridge persistence.

## Next research question, parked for a separate task

Read the inherited invariant residue and actual connection through LockInherit and T4 → T5 formation. Can the comparison cycle on each bead be traced to specified parent paths with retained transport? For a fixed binary graph, a retained constraint class must be evaluated on the specific cycle D. A nonzero class somewhere else is insufficient. When the graph changes, require the actual path map or an equivalent witnessed transport rule. Recovery of core identity alone does not imply equality of the core and shell products.

If the two parent traces agree after cancellation and the same parent transport applies, both comparisons agree, with the sign still to be determined. If an inherited edge rule is unavailable, the record remains undetermined. Do not set missing signs to +1, assign them by convenience, use the symmetry of a drawing as a selection rule or relabel a historical hypothesis as a native law.

Read [ER14](notes/aera_LockInherit_and_Shell_Addresses.pdf), [ER15](notes/aera_Chirality_and_PreLift_Reflection.pdf) and [ER16](notes/aera_Genesis_and_Short_Loop_Transport.pdf) together. Relevant r19 locations include pp. 22–26, 74, 630–632, 688, 1154, 1888, 2173, 2361 and 2599. The five-page ER16 note numbers its equations locally.
