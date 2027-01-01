# Which continuations actually differ on the saved ring?

A continuation here is a finite sequence of legal moves appended to the current state. We compare the **set of possible future sequences**. Attaching a different old log to every new sequence would distinguish the records without testing whether a choice changes. The [checker](check_language.py) uses the [108 supplied moves](../input/all_steps.csv). These are projected permissions. The native Bandwidth family needs a separate correspondence to them.

## Two ways of observing the same futures

**Keep every advance.** Each label records a site and a debit, including zero. From a given phase each label has a unique successor. Thus equal phase means exactly the same labelled continuations at every depth, by induction. There are 63 phase profiles and 48 different single-step menus. Recording the successors’ menus as well gives 63 different signatures. Every distinct profile can therefore be distinguished by at most two future marks. Of the 102 unordered pairs of profiles with identical stocks, 87 separate immediately and the remaining 15 separate in two marks. This distinction uses a phase or pending silent action present in the current state.

**Keep only payments.** This time allow any legal silent preparation and remove its marks from the record. The 15 possible stock vectors have two sites holding 8 and four holding 5 in units of $1/36$. The entire language is obtained by allowing each 8 with a preceding 5 to send 3 to that neighbor. No other payment occurs.

To prove the reverse inclusion, test every such sender in every phase. There are 102 sender opportunities. In 72, the sender can pay now. In the other 30, it can advance silently and then pay on its very next mark, with no intervening transfer. Every desired stock move therefore lifts from every phase with those stocks. The resulting phase supports the same test again. Induction lifts every finite paid sequence, with at most one extra silent mark per payment. This is an existence result for continuations in the unrestricted graph. It does not identify marks with empty waits, predict the scheduler, or guarantee a deadline. The count 102 here counts senders and profiles, distinct from the earlier count of equal-stock pairs.

## A controlled separation at mark 11

Take the two openings 14 and 41, then the common middle 03252541, then either 03 or 30. Each digit is a site. All four histories mark every site exactly once per six-mark round. The last two advances are silent and the holdings at mark 11 are $(8,5,5,8,5,5)/36$ in all four.

| Last two digits | Phase after 11 marks | Pending site | Mark 0 next in the unrestricted graph | Mark 3 next |
| --- | --- | --- | --- | --- |
| 03 | 120220 | 3 | Pay $3/36$ | Silent |
| 30 | 220120 | 0 | Silent | Pay $3/36$ |

Changing 14 to 41 preserves all subsequent projected choices after the first two marks. The returned H2 corridor value at 5 is strictly higher for 14 at mark 11. Changing 03 to 30 at a fixed opening preserves every stock snapshot, hence every register of the supplied stock-driven H2 observer. This second change reverses immediate permission at 0. The checker finds 36 disjoint quartets with these properties. There are 120 pairs differing only by this final silent swap, covering all 36 paid orders.

If the next mark **must finish the synchronized round**, only the missing silent mark is eligible under that additional restriction. Both paths reach 120120 at mark 12. If the graph allows overlap, count prefixes ending at the first positive transfer from 0 to 5. Recursion excluding that final payment encounters no cycle. The following are counts of prefixes, without probabilities.

| Starting phase | Length 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 120220 | 1 | 1 | 1 | 1 | 1 |
| 220120 | 0 | 1 | 2 | 3 | 3 |
| 120120 | 1 | 1 | 1 | 1 | 0 |

Every such transfer moves $3/36=1/12$. This is a timing difference at the earlier cut. At the common cut, an effect on activation would require a prior update retaining that difference. The amount moved alone gives no bridge strength.

## What changes with inherited occurrence names?

Use the [archived strands](../input/strand_history.csv) from study 20. As a conditional check, the mark with local count $k$ at site $j$ is assigned exactly the movers listed at that site on layer $k$. Count from zero, stopping after 18 advances per site. Allow overlaps. The checker tracks all 36 individual locations and verifies that the prescribed movers are present on each of the 636 arcs among 373 reachable count vectors. Reaching the same count vector by different routes always gives the same labelled holdings. No projected move inside this horizon is removed by this particular test. The count of complete paths is 31,381,008,427,244,795,342,798,979,072.

Compute all paid suffix languages backwards from the terminal vector, once with site labels and again with site plus the moving triple. A silent arc inherits its target’s possible first letters. A paid arc contributes its letter with the remaining language at the target. The checker verifies that repeated first letters have identical remaining languages. Consequently the complete map from first letters to remaining languages classifies each state exactly, by induction on the remaining horizon. Both classifications give the same 179 classes as the vectors counting payments already made at each site. The finite endpoint matters here.

At both mark-11 states and at mark 12, either site 0 with labels $\{2,6,34\}$ or site 3 with $\{3,7,35\}$ can make the next payment when silent preparation is allowed. All three states have identical complete paid suffix languages, even with those labels. The assignments are supplied witnesses. The test does not derive a native rule that identifies these movers, prove their survival through re-resolution, or settle whether a different source restriction on their ancestry removes a continuation.

The exact H2 comparison uses the archived R2 adjacency, R3 corridor input, R4 shared normalization and surviving R7 update from the earlier study. The observer is initialized empty with unit support and a zero reference. Its numerical fractions have no role in the permission proof.
