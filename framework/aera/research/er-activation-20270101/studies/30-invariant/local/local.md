# How much of the local record is enough?

The turning contact joins sites 5 and 0. The prospective donor is 0. The result below concerns the [saved projected graph](../input/all_steps.csv), starting at phase 012012 and the empty H2 environment. It assumes that one clocked mark occurs per sample, including a mark with zero debit. It does not prove that a native ER event supplies those samples or that the physical propensity consumes a reconstructed value.

For each mark, let $M_j$ be its indicator at site $j$, and let $C_j$ be the stock in the table’s units of $1/36$. Given initial stocks, a timed trace of $C_j$ is equivalent to the signed changes $\Delta C_j$. The four sites within one ring edge of the turning contact are 4, 5, 0 and 1. Consider the eight raw channels consisting of one flag and one stock at each of those four sites. These are observation requirements, with no new update parameters.

## A complete local record

Among subsets of those eight channels, exactly five are necessary and sufficient as a minimal set for recovering the H2 corridor entry at 5 whenever a positive mark at 0 is available next, over arbitrary finite paths of the saved graph. They are

$$M_0,\quad M_1,\quad M_4,\quad M_5,\quad \Delta C_1.$$

**Sufficiency.** Suppose the current phase is known. A raised flag identifies the move. If all four are down, only 2 and 3 are possible. When both are permitted, the table always makes a mark at 2 pay into site 1, whereas a mark at 3 leaves site 1 unchanged. Thus the stock change distinguishes them. A unique hidden move needs no extra test. Decrementing the marked site's phase modulo three gives the next phase. The [checker](check_local.py) verifies this rule at every one of the 108 rows from 63 reachable phases, of which 45 branch and 18 have a unique successor. Induction decodes the full word from the known initial phase on every finite prefix. Replay from the specified initial environment then gives all six inputs, their maxima and the surviving corridor entries. This avoids **observing** the shared maximum directly. It still requires that the record and the replay be available. No bound on physical processing time follows.

**Necessity within this menu.** Each row below has equal length, the same count of each marked site, identical paid marks with their post-payment stocks, and the same final phase within the pair. A positive $0\to5$ mark is permitted next in each case. All seven other timed channels agree. Yet the final corridor value at 5 differs, as certified by outward rational enclosures of the study 29 recurrence. The sign compares the first history with the second.

| Sole differing channel | First word | Second word | Final phase | Corridor sign |
| --- | --- | --- | --- | --- |
| $\Delta C_1$ | 104325542310 | 104325543210 | 120120 | + |
| $M_0$ | 104322155403305211 | 104322155433005211 | 002022 | + |
| $M_1$ | 104322150504332544131 | 104322150504332544311 | 002202 | + |
| $M_4$ | 1043221505043534211 | 1043221505043543211 | 002012 | − |
| $M_5$ | 10435542233102 | 10453542233102 | 122020 | − |

Every sufficient subset must therefore include each listed channel. This statement concerns the eight specified raw observations. It does not bound arbitrary joint encodings, additional native data or the number of physical degrees of freedom. The H2 calculation conditioned on these projections takes each snapshot as input. It does not generate the projected words by itself.

## A sharp delay test on the directed donor

Suppose the five channels are available through sample $t-2$, and only the donor's own $M_0,\Delta C_0$ have arrived for the final two marks. Decode the earlier prefix. From the resulting phase list every allowed two-mark suffix agreeing with the donor's final observations. **If any matching suffix makes a positive mark at 0 available next, that suffix is unique.** Otherwise the payment is unavailable in the projection. The checker tests all 198 two-mark suffixes over the 63 initial phases, without imposing the outcome in advance. The same test passes for all 108 one-mark suffixes.

This suffices to recover the full word and the probe value whenever that projected move is available. Three marks of donor-only observations need not suffice. In the $M_1$ witness above the common prefix ends at phase 022002. Suffixes 131 and 311 give identical observations at donor 0. Both allow the projected payment and give different surviving entries. The two-mark limit concerns delays in **availability of records**. It does not prescribe a speed, a delay coefficient or a causal equivalence between marks and ER steps. Whether the next projected mark is allowed is also distinct from whether that branch is selected or passes the native activation gate.

## Earlier prediction on synchronized words

On the narrower family in which each site is marked exactly once per round, the 20 orders in each phase interleave two fixed chains. A binary letter at each mark chooses a chain. A one takes the next unused member of the left chain, a zero the right. These tests use the same local observations.

| Starting phase | Left chain | Right chain | Record one if any listed test holds |
| --- | --- | --- | --- |
| 012012 | 105 | 432 | $M_0$, $M_5$, $\Delta C_1<0$ |
| 201201 | 210 | 543 | $M_0$, $\Delta C_1\ne0$ |
| 120120 | 054 | 321 | $M_0$, $M_5$, $M_4$ |

The first four letters in any round determine all six gross exposure samples. When two marks remain either they are forced, or each is the silent last member of its chain. The latter order can change the word while leaving the stocks unchanged. Consequently, in the 400 two-round controls, records of $M_0,M_5,\Delta C_1$ through mark 10 suffice to **predict** the sample-12 returned memory. There are 280 such observation classes with a single full exposure array in each. By mark 11 there are 400 distinct records. Even the complete global word through mark 9 cannot always predict the value. The two controls 431052254130 and 431052254310 agree through mark 9 and give strictly different corridor values at sample 12.

This prediction needs the synchronization restriction and the specified observer. It does not mean R7 has already written the predicted value at mark 10. No proof of physical continuity identity, invariant descent or consumption in an activation propensity follows from the prediction alone.
