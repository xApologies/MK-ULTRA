# What ER activation can distinguish

## One passage and three identities

At synchronized update 2 the recorded shares 12, 22 and 32 have each waited at site 2 twice. All cross the ordered link from site 2 to site 1 at the same recorded layer. The [site record](../source/joint_history.csv) supplies one three-unit transfer. The [strand record](../source/strand_history.csv) retains their names for verification. Reading the names as an already certified matching would assume the result. Here the five residents at the receiving end are assumed independently accounted for.

The source distinguishes three objects.

- Pipeline 2 D4 audits artifact-channel integrity at R0, identifies gates at R1 and regulates exchange at R2. D5 records exchange History and saturation.
- The GR QMO definition numbered D4 specifies a **dependency edge** between occurrences. Parallel tokens can have the same realized vertices. Its number is unrelated to Pipeline 2's channel number.
- R19 (32.183–196) assigns LinkAct to an admissible ordered pair and forbids a nonzero transfer below the ER threshold. A permitted link can carry zero. The site activation flag, the Boolean compatibility test, the ER threshold and the historical orientation affinity are separate tests.

**Result at the observed site resolution.** Any test common to the same active ordered link and crossing step either excludes all three-way matches or preserves every match otherwise possible. If only the six permutations of the arriving triple remain, that count becomes zero or six. If the D4 and inherited records already leave a sole assignment, the link can permit or veto it. This result is independent of the value of the activation and of how it was calculated. It applies when competing assignments use the same observed link record. It does not assume that every possible ER realization must use six sites.

Even a separate pass flag for each sender, with no dependence on the receiving occurrence, would give no further distinction among complete matches of these three. Any complete assignment uses every sender once, and the same argument applies to receiver-only permissions. A flag can matter for **which subset** crosses among eight candidates and still fail to say **who is who** within the three arrivals.

## When the activation evolution can retain an inherited difference

Write the r19 update (32.191) for one pair at step $n$ as
$$
 F_n(a)=\operatorname{Clip}_{[0,1]}(s_n a+t_n),\quad
 s_n=1-\Gamma^+_n-\Gamma^-_n,\quad
 t_n=\Gamma^+_n+R_n .
$$
These two expressions regroup existing terms. No rate is specified. The propensities can depend on the local Helicon mode, chirality, Bandwidth, Resolution, invariant data and other context. The sixth foam field in (32.182) is not identified as a share label by (32.183–185). Its possible role in a fuller context is left open.

Suppose even separate candidate incidences were supplied, with **common realized** $s_n,t_n$ at each step. Equal initial readings give equal entire activation histories by induction. Clipping can merge distinct readings. Once merged, all later readings remain equal under continued common forcing. Earlier retained evidence could still distinguish them. Each update is monotone, either increasing in the weak sense or decreasing in the weak sense. Thus at any fixed step the threshold selects an initial segment or a final segment of the original ordering, possibly empty or full. It cannot split a tie. No positivity assumption on $s_n$ is required. Quantitatively, since clipping cannot increase distances,
$$
 |a_N-a_N'|\le |a_0-a_0'|\prod_{n=0}^{N-1}|s_n|.
$$
The product need not contract. A single zero factor removes all earlier activation differences from the current value under this hypothesis. If a new distinction appears after equal readings, at least one of the realized inputs must differ, or the comparison must now concern different indexed events. Source dependence on an inherited witness could supply such an input. A common list of permitted dependencies does not establish different values.

## Exact conditional test for a finer realization

Suppose source data independently identify the three origins and three receiving records as possible participants. Fix the History prefix. For this test assume every other requirement for pairing is expressible as a Boolean relation $D_{ij}$, and that all jointly feasible assignments are exactly its perfect matches after applying ER permissions. A perfect match uses each origin and each destination once. If approvals are correlated, use the complete-record test below.

Let $a_{ij}$ be actual ER data for a proposed origin–destination pair, if the realization supplies that resolution. Write $T$ for the source threshold. For every permutation $\pi$ allowed by $D$, define
$$
 b(\pi)=\min_{i}a_{i,\pi(i)} .
$$
A complete match passes the active-link condition exactly when $T\le b(\pi)$. Hence a specified $\pi_*$ is singled out precisely when
$$
 \max_{\pi\ne\pi_*} b(\pi)<T\le b(\pi_*) .
$$
The maximum over no rivals is $-\infty$. With no allowed assignment, there is no match. The inequality tests the actual threshold on a supplied set of records. It gives no authority to fit a threshold, maximize a score or ignore other guards. For a single shared $a_{21}$ every admissible bottleneck is identical.

A purely Boolean test gives a second form of this result. Place a proposed accepted match on the diagonal by indexing each receiving slot by its proposed origin. Draw an arrow $i\to j$ for every allowed off-diagonal pair. A different complete assignment exists **exactly when these arrows contain a directed cycle**. A cycle can be substituted for those diagonal pairs. Conversely every nonidentity permutation contains such a cycle. Among three origins, one must rule out at least one direction of each of the three possible two-way swaps and both directed three-cycles. Therefore at least three of the six off-diagonal pairs must be absent. Three exclusions suffice if the remaining arrows have no cycle. This is a lower bound on excluded possibilities, not on the number of fields or gates.

A conditional positive example illustrates how two records can work together. With aligned indexes, let one allow only the identity and exchange of the first two. Let another allow only the identity and exchange of the last two. Together they isolate the identity. Such a result needs independently witnessed **pair-dependent** restrictions or another joint correspondence constraint. A common link flag cannot implement this example. Across all 512 possible three-by-three Boolean relations, 265 have no complete correspondence, 150 have one and 97 have several. Of all 262,144 ordered pairs of relations, 4,476 are separately ambiguous and jointly unique. These counts describe possible logical tests. They are neither native frequencies nor probabilities.

## The same History through re-resolution

For correlated evidence retain complete candidate records $h$ including transport, re-resolution and closure. They must account for the same incoming origins, receipt, slot witnesses, resident continuations and any stage-to-stage restrictions. Use the actual permitted comparison class, with every other guard enforced. For each record let $A_h$ be the tested incidences required to be active, and $I_h$ those required inactive. An index includes the ordered pair and recursive step. Every positive transfer requires activity. A zero transfer by itself does **not** require inactivity. If a complete run is asserted, include the two bounding inactive steps where declared by r19 (32.186–189).

For given candidate activations, a common threshold passes the complete activation test exactly when
$$
 \max_{q\in I_h} a_q(h)<T\le \min_{q\in A_h} a_q(h),
$$
using $-\infty$ and $+\infty$ for the respective empty extrema. This is a check on a consistent record. If changing $T$ would change the candidate's dynamics, the same fixed data cannot be extrapolated to other runs.

Project the surviving records to the required sequence of occurrence associations. A nonempty singleton gives an identifiable sequence at this resolution if the evidence is recoverable. A unique endpoint permutation alone can conceal intermediate substitutions. A witness of the actual event can narrow the record further. If the native quotient identifies different associations, a single resulting class need not preserve individual identities. To use the witness composition theorem the same three must be protected and matched at every stage. Distinct closing steps may help when independently attached to distinct occurrences. Closing one common bridge is no record of which arrival continued into which slot.

The [verification program](check_activation.py) checks the supplied prefix, all finite Boolean cases, all three-rank arrays on the nine possible pairs, monotone controls and the boundary inequalities. Ranks test order and ties only. The general proofs above do not require discrete activations. No per-pair activation array, stage-specific occupancy correspondence, or origin-specific bridge chronology for the three shares has been verified in the examined records.

## Source locations

Revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14 in MK-ULTRA.

- framework/aera/r19/edition/chapters/0032-C17.md lines 2520–2620, 3187–3225 and 4654–4676. The last passage is a separate binary process. It is not an extra identity rule.
- framework/aera/r19/edition/chapters/0008-DarkEnergy.md lines 48–85, (8.3–5), for the identity quotient, representative and composition tests.
- framework/gravity-and-er-foam/AERA_r19_ER33_20261227/ER17-33.md lines 37–43, ER25–26, for what can be read from activation and the distinction between admission and realization.
- pipeline2_v0_4_phase4_completion.json lines 172–259, especially 181, 213, 245–246 and 258, for the R0–R2 role of D4.
- api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md lines 64588–64668, 65802–65814 and 66160–66197, for distinct occurrence and vertex data, retained microdata, compatibility and weighted geometry.
- api/gr-qmo/checkpoints/expanded/Genesis_GR_Native_Equivalence_Analysis/evidence/S09_02_IDENTITY_WITNESS_TRANSPORT.md lines 29–79 for composition and observed versus formal identity.
