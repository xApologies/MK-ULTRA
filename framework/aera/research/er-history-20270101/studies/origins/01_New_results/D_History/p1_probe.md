# A test for the marked History restriction at P1

**New deductions for the question proposed at the end of ER200.** A natural choice of local context fails a sharp test. If both contexts consist of ordered event prefixes and restriction records one local symbol per event, a left adjoint exists exactly when no histories merge. Retaining the first proposal's name alone can still fail at the following event. For the weaker goal of recovering the transfer in the full numerical comparison, at most three adaptive yes/no questions suffice. The distinction matters because a local reader may answer a physical question without reconstructing the entire History.

## 1. What the source supplies

At the fixed occurrence $u=A[01,1]$, keep the marked contact, tagged null $q=N$, control settings and incoming History $h$ fixed. [ER198 §§3–4](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER200_20261230/studies/ER198/ER198_decision.md#L54-L99) identifies the candidate as the whole arrow $(f,\alpha)$ with the actual receiving object. [r19 (34.1826–36)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0034-C19.md#L31023-L31156) gives a total category, available outgoing family and readout over context. Compatibility with context alone allows forgetting which member was used.

The [environment test](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0016-C01.md#L4887-L4967) filters the family. [Event append](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0017-C02.md#L196-L210) and [NextPairs](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0017-C02.md#L382-L427) give prospective words $h a$ and $h a d$ for admitted events. Evaluate the second event at its own receiving state, including any required re-resolution, closure and History update. This never appends a trial to the actual prefix. Preserve the difference between a rejected proposal, a known terminal and an unevaluated domain. [r19 §17 on prediction](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0017-C02.md#L474-L483) already permits a quotient for the declared deterministic questions. It does not identify the questions accessible to $u$.

## 2. Which restrictions can satisfy the adjunction?

**Test hypothesis.** Model the parent by a prefix-closed tree of admissible words rooted at $h$, ordered by extension, with a separate branch for each distinct receiving realization. Use as local tree the image of a prefix-preserving restriction $R$ with one local symbol per event. Treat both orders as categories. These are candidate fibers for [(34.1930)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0034-C19.md#L32465-L32483). The paper does not impose this model.

**Proposition.** $L\dashv R$ exists on these trees if and only if $R$ is injective on the words.

For any $R(y)=w$, the unit gives $w\preceq R(Lw)$ and the counit gives $Lw\preceq y$. Preservation of length forces $|w|=|Lw|=|y|$. A prefix of equal length is the same word, hence $Lw=y$ for every preimage. Conversely a bijection onto the image preserving prefixes and lengths reflects prefixes. Take the prefix of the unique parent word at the required length and use injectivity. The inverse supplies $L$. The proof does not cover silent steps, equivalence classes with different morphisms or contexts containing sets of histories.

**Application.** In the conditional full R17 square below, writing just the ordered A value at each event merges two first moves at 3,712 of 4,096 sources. Even retaining a unique first-event tag and then just the next ordered A merges second moves after 66,864 of 71,680 first moves. This affects 4,084 sources. Thus this specific realization of the adjunction fails there, even if every symbol is readable. A set of next A values can remain exact when several next events give the same value.

There is a positive comparison. If the ordered A, X and Y charts are read **together on each receiving realization**, $(A,X,Y)=((s,t),(s,b_1),(b_0,t))$ glues uniquely to $(s,t,b_0,b_1)$. In the numerical square each nonzero one-edge step is unique from its endpoints. The joint record therefore gives the inverse on numerical histories at every depth from a fixed start. Parallel lifts, certificate differences and distinct closures require more tags in the native theory. [Sections 34.1298–1301](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0034-C19.md#L32664-L32749) separately require operative access, occupancy, chirality transport and residue accounting.

## 3. An optimal ordered test for one target

Use [ER200 §§5–9](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER200_20261230/studies/ER200/ER200_decision.md#L106-L243) as a **conditional comparison**. All numbers below are grid numerators from 0 through 7. Allow every feasible signed nonzero transfer along exactly one of $s\to t$, $b_1\to b_0$, $s\to b_1$, $t\to b_0$. Assume the source is known, closure preserves the tested data, and each answer belongs to a single proposal. No first-event completeness is needed here.

If ordered A changes, its two differences fix the unique edge and amount. If A stays fixed, the proposal uses B. Put $H=b_0+b_1$ and let $j_0$ be the old $b_1$. The receiving $b_1=j$ belongs to

$$
J=\{\max(0,H-7),\ldots,\min(7,H)\}\setminus\{j_0\},\qquad 7W=j_0-j .
$$

For each threshold $1\le i\le 7$, query one member of the next ordered set $P_j$.

| Range | Ask whether this ordered value occurs | Interpretation of yes |
|---|---|---|
| $i\le 7-s$ | $(s+i,t)$ | $j\ge i$ |
| $i>7-s$ | $(s+i-8,t)$ | $j<i$ |

Only X changes $s$ alone. A rise needs at least $i$ units in $j$. A drop of $8-i$ needs that much free space, equivalent to $j\le i-1$. Thus even at $s=0$ or $7$ every threshold can be tested. Once $j$ is known, the entire numerical target and its full next set follow.

For $n\ge1$ known possible values of $j$, exactly $\lceil\log_2 n\rceil$ adaptive queries suffice in the worst case by binary search, with the binary decision-tree lower bound. Exactly $n-1$ fixed queries suffice by testing each gap. Each X or Y membership question cuts at most one adjacent gap in the sorted possibilities, and A and B outcomes are constant, so fewer fixed queries cannot suffice. The maximum over nonzero proposals is three adaptive or six fixed questions. A missing answer cannot be interpreted as a negative reply.

## 4. Precisely when incomplete rows lose the answer

Suppose a reader retains a subset of each full $P_j$, independently omitting at most $d$ outcomes per row with no insertions. For $j<k$ in $J$ put $a=7-s$, $b=H+t-7$. Then

$$
G=|P_k\setminus P_j|=\sum_{i=j+1}^{k}([i\le a]+[i\le b]),\qquad
D=|P_j\setminus P_k|=2(k-j)-G .
$$

At gap $i-1\to i$, X gains a rise if $i\le a$ and otherwise loses a drop. Y gains a drop if $i\le b$ and otherwise loses a rise as $b_0$ decreases. Distinct gaps use distinct ordered outcomes, so nothing cancels. A and the unchanged pair from a B step are common.

**The two retained rows can coincide exactly when $d\ge\max(G,D)$.** They must discard every exclusive outcome and can retain their full intersection. With one omission each this occurs exactly when $k=j+1$ and $\min(a,b)<k\le\max(a,b)$.

From $(1,1,2,5)$ the proposals B $+1,+2$ give $(1,1,3,4)$ and $(1,1,4,3)$. Their exclusive answers are respectively $(5,1)$ and $(1,5)$. After those omissions, interchanging the hidden assignments of the two named proposals preserves the observations and even complete first B coverage. Their signed transfers differ. This tests a reader lacking another way to tell the assignments apart. The replay finds 5,264 such pairs among 37,632 same-source B pairs, across 2,628 sources. These are combinatorial counts.

For actual partial rows $S$, retain candidate $j$ iff $S\subseteq P_j$ and the justified omission bound holds. If no bound is supplied, use only inclusion. Apply distinctness or full coverage across rows only if separately established, as in [ER200 §8](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER200_20261230/studies/ER200/ER200_decision.md#L191-L217). An unknown domain is outside this test.

## 5. Can two original certificates be inferred from separate matches?

For a fixed proposal, take $N$ compatible whole realizations. Mark three subsets by preservation of original $b_0$ on B and Y, preservation of original $b_1$ on B and X, and permission for the specified outcome $v$. Evaluate preservation along every required stage with actual successive maps under [(34.2403)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0034-C19.md#L41227-L41235). Keep the same marked occurrence, receipts, orders and guards. [ER200 §§10–12](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER200_20261230/studies/ER200/ER200_decision.md#L245-L311) asks for their common intersection.

Let $a,b,c$ count those sets and $p,q,r$ count intersections of the first two, first and third, second and third. If only these counts survive, the sharp range for the joint count $T$ is

$$
\max(0,p+q-a,p+r-b,q+r-c)\le T\le
\min(p,q,r,N-a-b-c+p+q+r).
$$

Indeed the eight membership cells have sizes $T,p-T,q-T,r-T,a-p-q+T,b-p-r+T,c-q-r+T,N-a-b-c+p+q+r-T$. Nonnegativity gives both necessity and construction for each integer in the range under count information alone.

The smallest ambiguity has four realizations. The membership words $000,011,101,110$ and $111,100,010,001$ have identical singles $(2,2,2)$ and pair counts $(1,1,1)$, yet only the second family permits the requested joint witness. Increasing $T$ by one decreases four distinct cells, requiring at least four records. These are logical controls. They do not assert such families occur at P1.

**Handoff.** Obtain the operative candidate-to-receiver restriction at $u$ and its time of access. Test the two specific X and Y questions above against the actual filtered domain on each receiver. Preserve the common realization key through both certificate maps and closure. The examined rules establish neither that early read nor the concrete witness maps. The result tests the proposed History mechanism and introduces no physical transfer law or metric coupling.

Run `python p1_probe.py` with Python 3.9 or newer. Compare stdout with `p1_probe.json`. The independent enumeration constructs legal transfers directly, tests single deletions on both rows, and checks joint-count bounds on every family through six realizations.
