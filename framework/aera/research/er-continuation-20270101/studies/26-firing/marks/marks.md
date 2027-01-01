# What one silent mark can preserve before a transfer

**Exact result for the saved event graph.** On one uninterrupted projected walk, the same contact returns with a fixed firing cosine and different earlier cosines. Knowing just the positive transfers in order can lose the difference. The last endpoint to make a mark resolves the ambiguity once the two end states, address and elapsed mark count are given. This is a test for a native reader, with no assumption that it exists.

## 1. State and observation

Read [all_steps.csv](../input/all_steps.csv) as an adjacency table, with 63 phase profiles and 108 allowed marked transitions in the preceding comparison. The input word is one route to the row. This calculation assumes that the transitions can be extended at equivalent profiles. It does not assume that two lifted native histories have the same continuations.

Use sites 0 to 5 on the ring. In units of a sixth-turn let
$$
 Q_j=(-2j-m_j)\bmod 6,\quad d_i=(Q_i-Q_{i+1})\bmod6,\quad p_i=\cos(\pi d_i/3).
$$
Here $m_j$ counts completed marks at j. A mark at j reduces $Q_j$ by one and can debit j in favor of $j-1$. The relevant edge index is $i=j-1$. Marked site and edge index differ by one. Both cyclic shift and relative angle sign conventions must be kept fixed during replay. The recorded profile is Q modulo three. Stocks and pending data are checked as functions of that profile. These signed phase differences are temporal phase observations. A claimed physical angle requires its own transport test.

Starting from $(0,4,2,0,4,2)$ gives 126 reachable signed states and 216 transitions. Every state can return to the start. The table counts distinct transitions, with stock units $1/36$.

| Count | Gap | Debit | d before | d after |
|---:|---:|---:|---:|---:|
| 144 | 3 | 3 | 2 | 3 |
| 60 | 3 | 0 | 1 | 2 |
| 12 | 0 | 0 | 2 | 3 |

Thus every positive mark in this graph transfers $3/36=1/12$ with cosine $-1/2$ just before firing. A cosine alone does not determine eligibility. On the opposite edge at that same instant, 84 of 144 have cosine $-1/2$, 36 have $+1/2$ and 24 have $-1$. There are 60 opposite **phase** differences. They need not be simultaneous firings or differences of the field, bridge or signed current at a D2 cut.

## 2. Exhaustive return calculation

Begin just before a positive mark at j. Follow it and every allowed continuation up to, but excluding, the next positive mark there. Record d immediately after the first transfer and subsequently only when either endpoint changes, including a silent mark. Record the final d immediately before the new firing without repeating any hold. The [checker](check_marks.py) rejects a cycle between the two visits. It finds none. This finite search covers all possible consecutive returns to that **address** in the reachable graph. It makes no inference of individual Helicon identity from the address.

| d sequence | Cosines | Paths over six addresses |
|---|---|---:|
| 3, 2 | $-1,-1/2$ | 16,992 |
| 3, 2, 1, 2 | $-1,-1/2,+1/2,-1/2$ | 55,056 |
| 3, 2, 3, 2 | $-1,-1/2,-1,-1/2$ | 1,872 |

The 73,920 paths are combinatorial counts. No measure or rates are assigned. Group them by beginning Q, ending Q, marked site and number of elapsed marks. Of 864 classes, 432 admit one sequence and 432 admit both longer sequences. Further specifying the ordered list of positive donor addresses, without timestamps or silent marks, gives 6,600 classes. Precisely 432 still admit both longer sequences, one for each previously ambiguous class. The direction and amount of every positive transfer follow from its donor address here.

One binary observation resolves all 432 ambiguities. Just before the new firing, look back to the most recent mark at either endpoint of this edge. If that mark was at j, it raised d by one to reach 2, so the previous d was 1. If it was at $j-1$, it reduced d by one, so the previous d was 3. This determines the longer sequence with the given end data. In the ambiguous classes at least two distinguishable outcomes are necessary. No memory variable is added to the physical model. The observation is a question one can ask of a retained ordered record. Reconstructing all holds and their timing needs further information.

## 3. Two passages on one walk

Starting from the initial signed state, perform marks $(1,4,3,2,2)$ to reach $s=(0,3,0,5,3,2)$. Look at donor 0 on the edge between 5 and 0. A superscript star below marks a positive transfer.

| Passage | Five marks, beginning at a firing | d after each mark | Last marked endpoint |
|---|---|---|---|
| A | $0^*,1^*,5,0,5^*$ | 3, 3, 2, 3, 2 | 5 |
| B | $0^*,1^*,5,5^*,0$ | 3, 3, 2, 1, 2 | 0 |

Both reach $e=(4,2,0,5,3,0)$ with stocks $(8,5,5,5,8,5)/36$ and pending site 3. The next mark at 0 transfers the same full gap. Positive donor order is identical including this next event. The last two marks of the five interchange the silent move of 0 with the transfer from 5 to 4. Reading d after mark four distinguishes the passages. This is an earlier observation. At the instant immediately before the next transfer both already read 2.

The checker constructs a return from e to s whose first step is that positive mark at 0. It starts at the original initial state, runs A, follows this return, runs B and follows the return again. The 72-mark cycle after the prefix repeats without reinitialization. The precise address record is printed in [verification.txt](../verification.txt). For a given terminal Q and the retained marked addresses, invert the marks in reverse order by adding one at the indicated address modulo six. This recovers the phases including the silent step.

## 4. Limit of the result

This gives a distinguishable pre-firing record and an exact candidate lookup. The lookup must actually be available before the decision at the correct stage of a surviving occurrence. A projected site address, a D2 wave time and a transported Helicon direction are three different objects. Combining them requires a native lift with the same ancestry, winding, admissible links, timing and frame. In particular the earlier study of projected intermediate states found that they generally fail the necessary tests for separate unforced D2 time slices. Treating these marks as such slices would invalidate the inference to nonlinear resonance. The [QMO control](../retention/retention.md) independently tests the difference between a changing coordinate and a changing transported angle.

## 5. Stronger control with all synchronized boundaries and transfers preserved

Require each site to move exactly once per round. There are 20 legal orders at each synchronized opening. The following is one 12-round example. It satisfies this more restrictive timing. The two columns are successive blocks on one continuous walk. Digits are successive site addresses.

| Phase of round | Rounds 0–5 | Rounds 6–11 |
|---:|---|---|
| 0 | 432105 | 432105 |
| 1 | 210543 | 215043 |
| 2 | 054321 | 054321 |
| 3 | 105432 | 105432 |
| 4 | 210543 | 210543 |
| 5 | 321054 | 321054 |

Only the adjacent marks at sites 0 and 5 in the second row exchange order. Within that row, sites 2, 1, 5 and 4 transfer in that order in both cases. Site 0 moves silently. Across the two blocks all 24 positive addresses and amounts agree in order, with time stamps discarded. The stock vectors, six phase angles and scheduled net donor amounts agree with all 72 site rows of the [archived comparison](../input/joint_history.csv) for rounds 0 to 11 when sampled at their indicated boundaries. The intermediate readings come from the projected graph, not from the synchronized input rows.

After completed marks 9 and 45 (counted from one), edge 5 reads d equal to 3 and 1 respectively. That is the only discrepancy between aligned signed phase states anywhere in the blocks. Already after marks 10 and 46 the states match. Marks 11–12 and 47–48 address other sites. At the opening just after 12 or 48 marks, the same next donor 0 has the same gap and the same firing cosine. Even the most recent mark anywhere in the system is identical, at 3. Looking back to the last endpoint of this **edge** distinguishes the passages. It is site 5 for the first and site 0 for the second. The source replay is described in the [retention note](../retention/retention.md). Nothing in this comparison supplies a physical clock for the intermediate steps.
