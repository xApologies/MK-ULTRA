# Which transfer can a coarse reader identify?

**New conditional result.** If a reader knows the initial ordered pair and can recognize an X step, two prospective X steps suffice to determine the B transfer even when the only later numerical reading is the truncated A midpoint. A single positive two-step record can rule out one of the handoff alternatives without assuming every transfer is available. Neither conclusion supplies the actual P1 permissions or either resident’s transport.

## 1. Check the type of the proposed reader

Use the order $(s,t,b_0,b_1)$ and write $P=(1,1,3,4)$, $Q=(1,1,4,3)$ for the two B receivers of $(1,1,2,5)$. The registered Fusion identifies the null and carries two distinct B loci. It gives no such numbers. In the literal registered graph the proposed X and Y squares each lack a second common side neighbor. The comparison uses a larger parent, with lower X stored as $(b_1,s)$ and its upper arguments read as $(s,b_1)$. Y uses $(b_0,t)$. These are separate keyed records. A requirement that all three upper pairs coincide would already reject the initial quartet, since that requires $s=b_0$ and $t=b_1$.

R17 uses all integers from 0 to 7 in seventh parts. The R61 toy model assigns occupied tiles one of six colors with weights 1 through 6. For a separate comparison, **assume** the grid numerators equal those weights, still use nonzero one-edge conservative transfers in either direction, and keep every occupied tile in the six-color alphabet. R34 does not impose this identification. It treats the basins as structural states. If both B colors themselves are protected, both proposed initial B changes fail in the literal color model. The following test allows color change, subject to separate identity checks.

| Grid | Only from P | Only from Q | Reason |
|---|---|---|---|
| 0 through 7 | $(5,1)$ | $(1,5)$ | The donor of four reaches 0. |
| 1 through 6 | $(4,1)$ | $(1,4)$ | The donor of three reaches 1. |

These are the exclusive next ordered A values in the respective complete squares. In the second comparison, reaching 0 would leave the color alphabet. This says nothing about loss of physical occupancy. For both receivers the truncated A, X and Y pair means are $(1,2,2)$. The full ordered mixed arguments already discriminate the receivers if made available.

## 2. A sufficient prospective record on any integer interval

Fix bounds $L<U$, known $s,t$ and an unknown $j=b_1$ immediately after a pure B step. Assume that X alone exchanges $s$ with $b_1$, keeps $t$ fixed, and preserves the tested values through closure. Use nonzero transfers. Write

$$
 I_j=[\max(L,s+j-U),\min(U,s+j-L)]\cap\mathbb Z,
 \qquad m(v)=\lfloor(v+t)/2\rfloor.
$$

In the complete X family, every distinct pair of values in $I_j$ is joined by an X step. Indeed the other endpoint is always $s+j-v$, and both endpoints lie within bounds precisely on this interval. Require that the relevant one- and two-step words survive the actual updated guards. Each word starts at the same candidate receiver. No trial is appended to the actual prefix.

For each reading $r$, let $a_r$ mean one X step can report $r$ and $d_r$ mean two consecutive X steps can report $r,r$ along a single branch. At $r_0=m(s)$, the initial $s$ is already present. The exact number $n_r$ of integers in $I_j$ giving $r$ is

$$
 n_{r_0}=1+[a_{r_0}],\qquad n_r=[a_r]+[d_r]\quad(r\ne r_0).
$$

Each bucket contains at most two consecutive integers. Two consecutive readings outside the starting bucket must use distinct values because each X step is nonzero. Conversely any two such values can be visited in succession. In the starting bucket a second X could merely return to $s$, which explains the special rule.

**Uniqueness.** The count $N=\sum n_r$ leaves at most two possible intervals, $[L,L+N-1]$ and $[U-N+1,U]$. Their candidate sums $s+j$ are $2L+N-1$ and $2U-N+1$. If $N\ge2$ and these intervals differ, translating the left interval to the right raises at least one rounded reading and lowers none. Its histogram changes. If $N=1$, the interval must contain the known $s$. Hence $j$ and the transfer $j_{\rm old}-j$ are unique. R17 divides that difference by seven. This argument requires neither the X direction nor its amount as a readable label.

**Partial support.** Count only positively witnessed questions, including the first step of a witnessed double. The same formula gives lower bounds on the histogram. A feasible $j$ must cover each bound. This condition is sufficient for the *positive numerical word tests alone* in the unrestricted comparison because each word can be built on its interval. Other guards, shared identities or negative answers can impose further restrictions. Unknown availability remains unknown.

For the six-color challenge, ask whether two consecutive X steps can both report 2. From P take $s=1\to3\to4$ and $b_1=4\to2\to1$. From Q, $s+b_1=4$ leaves only $s=3$ in the bucket $\{3,4\}$. Repeating 3 would require an idle step. A positive answer therefore excludes Q even if other branches are absent. A negative answer identifies Q only if the relevant route from P is guaranteed. The transposed Y question supplies a positive test for Q. The complete sets of single-step outcomes from P and Q are identical even if all four undirected edge names are retained with the truncated A reading. For the full R17 pair one X reading of 3 already excludes Q.

The executable also tests the entire four-edge family. At depth zero it uses the truncated A reading. At each further depth it retains the prior class and the set of pairs consisting of the X indicator and the successor’s previous class. Counts concern distinct nonzero B proposals from the same known source.

| Comparison | B pairs | Still tied at depth one | Still tied at depth two |
|---|---:|---:|---:|
| Full R17 | 37,632 | 2,378 | 0 |
| Six-color restriction | 5,400 | 406 | 0 |

This is a worst-case depth bound for that observation. If no edge distinction is retained, reflection $(s,t,b_0,b_1)\mapsto(t,s,b_1,b_0)$ preserves the midpoint and matches all continuations of P with those of Q indefinitely. A single binary edge distinction suffices in the stated family. A reader of parallel or idle steps, or of merged histories with indistinguishable extra moves, needs a fresh test.

## 3. Protect the two original residents

For one fixed receiving realization, require comparisons at tile transport, incident refresh, re-resolution and closure, as well as at any finer stages required by the profile. At stage $k$ and role $i$, carry the previous witness by its supplied map $T_{k,i}$. Compare the result with the B extraction, the Y extraction for role 0 or X extraction for role 1, and the independently specified continuing receiver. All refer to the same occurrence, prefix, event, stage and controls. Preserve the mark, tagged null, chirality and protected residue. At multiple depths require the transport and projection squares to commute. For a positive two-step question with resident preservation, retain a single chain from the initial B event through both X events and recheck the guards at each successor.

The replay uses two distinct original tokens and strict role equality on a single depth. Identity maps at every stage pass. Substituting another token for the second original during re-resolution and restoring it at closure passes the endpoint test and fails the prefix test, even if B and X agree with each other throughout. A substitution at closure, a stale X receipt, or a Y receipt from another realization also fails. An unavailable map leaves an unknown. These are explicit logical controls for both numerical receivers. They make no assertion that such maps or failures occur in the physical domain.

**Stopping point.** The missing P1 evidence begins before either candidate can be tested physically. The record needs an admitted parent carrying the mixed relations, a proposal-specific preselection read at $u$, the actual event and receiving controls, and both chains on that realization. A complete branch calculation at the parent need not be visible at $u$. The R47 token names a selected lift. Its identity does not identify both residents. The successful append can inform a later decision.

## Sources and replay

All line references use the handoff snapshot at [b64366b](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14), under `05_Sources/Repository`. Study paths below are relative to `framework/gravity-and-er-foam`.

- `AERA_r19_ER200_20261230/studies/ER200/` includes `records/contact.json` 7–83, `registration.tsv` 2–5, `conditional_charts.tsv` 2–5 and `ER200_decision.md` 245–301. Its `qmo/` contains the next four source groups.
- `ASTRAEUS_R17_R21_EXECUTION_UNTIL_FAILURE_20260827.md` 20–63 and `R16_LOCAL_TILE_REDISTRIBUTION_KERNEL.md` 6–8, 105–187 define the comparison.
- `ASTRAEUS_RESOLUTION_HISTORY_NETWORK_R34_20260827.md` 25–47, 140–165 and `R61_MULTISCALE_TORUS_UPDATE_FORMALIZATION.md` 28–54, 185–216, 250–282 give the basin, readout and stage qualifications.
- `R47_TORUS_LIFT_PORTAL_CARRIER_BRIDGE.md` 25–72 and `R72_PROFILE_LEVEL_EQUIVALENCE_CLASSIFIER.md` 76–120 distinguish the transaction, receiver and identity contract.
- `R73_CLOSED_FRACTAL_PROPAGATION_ENGINE.md` 126–149 and `S09_02_IDENTITY_WITNESS_TRANSPORT.md` 5–59 specify coherent transport.
- `AERA_r19_ER170_20261230/studies/ER135/ER135_decision.md` 5–12, 32–40 and `ER161/ER161_decision.md` under the same studies directory, 5–11, delimit the physical occurrence.
- `AERA_r19_ER187_20261230/studies/` includes `ER172/ER172_decision.md` 78–97 on LayerLog ancestry, `ER176/ER176_decision.md` 134–145 on exact upper agreement, `ER177/ER177_decision.md` 29–94 on chart order and `ER179/ER179_decision.md` 272–291 on witness continuity.
- Under `framework/aera/r19/edition/chapters/`, see `0017-C02.md` 196–210, 382–427 (17.9a–b, 17.22a, 17.23), `0030-C15.md` 119–131, 194–206 (30.10, 30.15), and `0034-C19.md` 1555–1568, 32664–32745, 41227–41233, 41916–41945 (34.77, 34.1944–48, 34.2403, 34.2438–40).

Run `python3 -B paired_probe.py` and compare with `paired_probe.json`. The replay enumerates signed moves directly and checks the two-step histogram against all feasible endpoint values, independently of the interval proof.
