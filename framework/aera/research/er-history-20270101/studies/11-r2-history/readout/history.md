# Which part of the ordered History carries the decision?

## Scope

The [continuation test](../dynamics/causal.md) gives a finite directed graph with 63 projected states. The following result is exact on that graph. A mark means one signed advance at a specified address. A silent mark rotates the phase but moves no continuity. A wait at a proposed address means no advance there. The six addresses are oriented and fixed. These are event orderings without an outside time parameter.

For a specified next address, the projected decision can be reconstructed from the two current holdings and the ordered History of **only the silent marks**. A reduced observation of those marks even suffices. This result is about the information needed by an observer. It does not establish that the source R2 reads that History.

## A finite reconstruction

Remember a set $S$ of sites whose silent marks are pending. It has only nine possible values, six singletons and three opposite pairs. At a synchronized opening put in $S$ each low site with a high recipient. Here the high and low stocks observed at initialization are 8 and 5. The recipient of $j$ is $j-1$ modulo six. Thus $S=\{2,5\}$ at update 0 and $S=\{1,4\}$ at update 2. Use the following tests in order.

1. A low sender cannot advance on this graph.
2. A high sender in $S$ advances silently. If two sites were pending, remove that sender. If it was the last, the next pending pair is $\{j+1,j+4\}$ modulo six.
3. A high sender outside $S$ with a low recipient sends their difference and advances. Leave $S$ alone.
4. Otherwise this mark is unavailable.

The rule uses no fitted constant. The opposite pair comes from the six-site spatial period and the next pair is its one-site shift with the traveling pattern. A pair can consist of addresses in different local stages during overlapping updates. The set is a derived summary of History, not a postulated new physical field or a timer. It is not claimed to be the smallest possible internal state.

**Finite proof.** Begin with the given phase and stock pair. For every visited phase profile, check all six proposed marks in this reconstruction against the separate equal-count decision. For each enabled mark compute both successors and require the same six holdings. Reject a profile reached with inconsistent pending sets. Exhaustion gives 63 distinct profile and set-stock pairs in bijection, with 27 profiles carrying a pending pair and 36 carrying one address. All 378 decisions agree. All six synchronized rotations initialize correctly. Equality propagates along every finite prefix by induction. The [108 enabled edges](all_steps.csv) each include a representative input word. The [checker](check_observer.py) uses no earlier output trajectory as its decision table. Its comparison graph relies on the prior traveling-sector assumptions.

For a full ordered log of the signed marked advances in this one protocol, read the sites in order. Any actual advance inside the current set must have been silent. Other recorded advances do not change the set. This gives a reconstruction directly from the ordered QMO site field, even if no debit column is stored. It presumes that every recorded advance is part of this comparison. Additional event types, a different lift or a loss of site recognition require a new check.

## A pair of Histories that a transfer ledger can confuse

Start at synchronized update 0. The first four marks are at sites 1, 4, 0 and 3 in that order. Each sends three. The stocks are now $(5,5,8,5,5,8)$. The next mark may be at either 2 or 5. Both advances are silent.

| Fifth mark | Pending set afterward | Next proposed mark | Actual projected decision |
|---|---|---|---|
| 2 | {5} | 2 | Send 3 to 1 |
| 5 | {2} | 2 | Advance silently |

The complete positive transfer list, step count, all six holdings at every step and even the presence of a zero debit at the fifth mark agree. Their *ordered marked Histories* differ. A deterministic response on only the shared observations cannot give both correct answers. This is a comparison of two viable prefixes earlier in the run. It is not an alternative silent outcome at the specific synchronized update-2 crossing once 3 has supplied 2.

After the first prefix append marks 2 and 5. After the second append 2 and 2. The projected stocks, primitive nodes and connections now coincide again while the appended Histories differ. This is a short test for any proposed data reduction. No assertion is made that an unspecified R2 register necessarily discards this distinction.

## Exactly which fixed tags are sufficient?

Suppose each silent event is observed in order with a fixed tag of its address. Assume the proposed address and the two live holdings are still readable. Positive events need not be reported to this observer. Then complete prediction on the comparison is possible **if and only if** the tag separates each opposite pair, $t(j)\ne t(j+3)$.

For sufficiency, the pending set is a singleton or an opposite pair. The silent tag therefore identifies its site uniquely at each step. Update the set as above. For necessity, the two-prefix example applies to every opposite pair by advancing to the corresponding synchronized opening. The counterexample remains even if the positive events are provided in full and a silent event always leaves a placeholder. A tag common to those opposite sites cannot work. This is a minimal alphabet statement for this specified class of records.

Of the 203 partitions of six named addresses, 87 separate all opposites. Exactly four use two classes, up to exchanging the class names. One is the alternating sign pattern, so **one existing read-only sign per silent event** is sufficient if it is the alternating site sign, is actually recorded at that event and has a common reference. A uniform sign fails. Without a silent-event record, access to the signs at the current endpoints alone is insufficient. The two prefixes share those signs as well. None of this establishes that the source signs alternate or that a channel records them.

A second exhaustive check pairs histories with identical retained observations. Start with two copies of the seed. Advance both on equal observations, allowing either copy to take an unobserved step alone. Stop adding pairs when the finite set stops growing. With positive addresses and anonymous silent placeholders, 69 ordered profile pairs occur. Six are off the diagonal. With only silent parity recorded and all positive records suppressed, there are 459 possible pairs. In the latter set every comparison with equal proposed address and equal two current holdings gives equal decisions. Many whole profiles can remain ambiguous when a local answer is unique.

## What the actual QMO test did

The [adapter](replay_qmo.py) checks the three implementation digests and reruns the original fixed-frame evaluator on the normalized circle and rotation of aera_ER_Selection.zip. For wave samples $(a,b)$ the rotation is $R=2\Pi-P$ where $\Pi$ projects onto the constant triple and $P(x,y,z)=(z,x,y)$. Then $R(a,-b,b-a)=(a-b,-a,b)$. This is the proper rotation implementing the wave recurrence on that plane. The frame at address $j$ is $R^{2j+m_j}$ and incident connections are the corresponding relative rotations. Each mark has one supplied successor within a fixed sign block, so its normalized mass is one. No amount or transported identity enters the evaluator. Stock readings and the pending-set prediction are external calculations.

For each of the uniform and alternating sign patterns, replay a representative prefix for each of 63 profiles. Propose every mark to the original QMO frame code. Its supplied sector accepts all 108 projected advances **and all 270 marks excluded by the continuing comparison**. This shows the lack of selection in that sector. It does not disprove a narrower admitted generator. From the synchronized opening of update 2, a premature site-2 mark is accepted on the frame side. Its interpreted ordered amounts change from $(5,5)$ to $(2,8)$ even though the historical gradient is zero. A separate run takes each of the 14 viable prefixes ending in the required crossing. Each gives $(8,5)$ to $(5,8)$. Native verification remains false throughout. See the [run receipt](qmo_receipt.txt).

QMO 65794–65831 supplies the mark and support, preserves source-distinct microdata and appends the contextual event. QMO 65928–65944 limits projections. Its 65946–65975 and 66199–66239 keep the historical pair law separate. The Python replay record contains site, primitive path, frame word and protocol. The fixed-frame operation called with corridor R2 checks the declared sector and geometry. It does not implement R2 shell exchange or the re-resolution of the three payloads. A richer input might explicitly carry occurrence witnesses. The tested input does not.
