# Which part of the past carries the information?

The last **silent endpoint** and the last **endpoint to move** need to be distinguished. In our matched test the last silent endpoint is always site 0. The informative question is whether the silence at site 0 came before or after site 5 made its transfer. The answer can be recovered before the next decision from the ordered phase record. There is an even simpler way to recover it from one appropriately timed transfer elsewhere.

## 1. Projection and timing

Read [the previous input table](../input/all_steps.csv) as an adjacency table for a six-cycle. A mark at j decrements its phase $Q_j$ by one modulo six and debits either zero or three units of $1/36$ to $k=j-1\bmod6$. The initial Q is $(0,4,2,0,4,2)$. The table is keyed by $z=Q\bmod3$. The [checker](check_clock.py) checks all 108 rows. A permitted mark is silent exactly when the marked site's incoming z is 2. The site with a positive debit is called the donor. A mark of k itself refers to the transfer from k to its neighbor, not the subsequent transfer from j to k.

For the edge $j\to k$, look back only at records addressed to j or k. At a positive decision at j, on every reachable path from this initial state, the most recent silent endpoint is j if any silence was recorded there. There is no second possible silent identity once that memory exists. The current pulse may still differ in the timing of its silent precursor. In particular a positive mark at j with $z_j=1$ has two possible last endpoint events once either endpoint has moved. These are j's silent advance or k's positive advance. At a positive mark with $z_j=0$, the last endpoint, if recorded, is k.

These are statements about the supplied projection. They require the continuation options of a row to be available after any walk reaching that profile. No new physical clock is assumed.

## 2. An exact decoder from one past transfer

Number the most recent completed mark as lag one. When $z_j=1$ and an endpoint has already moved, read the profile from j in increasing cyclic order. Ask just whether k transferred at the indicated lag.

| Current phase profile starting at j | Lag |
|---|---:|
| 120200 | 1 |
| 120220 | 2 |
| 120120 | 3 |
| 120020 | 4 |
| 122020 | 5 |
| 112020 | 6 |

A yes means k moved last. A no means the silent move at j came last. For a known start, a lag beyond the start contains no event. A truncated record with unknown initial state is different.

**Proof by finite exhaustion.** Carry the signed phase tuple, the last silent endpoint, the last endpoint, and the suffix of at most six indicators of a positive debit at k. Start with the latter three records empty. Append every allowed outgoing edge until the set of such tuples stops growing. The quantities tracked suffice to define the next tuple. Induction on word length covers every finite walk. The six choices of j give respectively 471, 545, 494, 471, 545 and 494 reachable tuples. At each eligible decision the checker verifies the claims above. Both outcomes occur for every row. These lag numbers are exact positions in the event list, with no reference to physical durations.

In this restricted observation scheme the maximum six is necessary. For j = 0 the histories 104322155043321 and 104322150543321 have identical current signed state $(4,1,5,3,2,0)$ and no positive transfer by 5 during the most recent five marks. In one case 0 moved last on the edge and in the other it was 5. The sixth most recent mark resolves them. This is a lower bound only for the specified observation scheme, not a minimum memory dimension.

## 3. The synchronized round

At the opening after the six marks 432105, legal one-mark-per-site rounds are precisely the 20 shuffles of the chains $(2,1,0)$ and $(5,4,3)$. Each chain has two positive transfers followed by one silent mark. The next donor 0 can fire to 5. The silent mark at 0 comes before 5 only if the first chain is already finished when the second starts. That is exactly the order 210543. It is also exactly when 5 transfers at the fourth mark. This is the lag-three row in the table. Opposite donor 3 has the rotated test. Eighteen words leave the silence last on both pairs and one each leaves a positive transfer last on just one pair. No schedule probabilities are assumed.

| Name | Common prefix | Compared round | Positive order | Last silent mark on 5–0 | Last mark on 5–0 | Next donor |
|---|---|---|---|---|---|---|
| A | 432105 | 210543 | 2,1,5,4 | 0 | 5 | 0 |
| B | 432105 | 215043 | 2,1,5,4 | 0 | 0 | 0 |

The last mark anywhere is 3 in both. Both are at the same elapsed mark count with the same initial six marks. Their phase states differ only between marks nine and ten. Both can be followed by 054321. The earlier continuous replay instead uses the six rounds 432105, 210543, 054321, 105432, 210543, 321054 and repeats them with the second round changed to B. The counterfactual comparisons here align the past as well, so the order effect can be isolated.

## 4. Does the frame evaluator use that distinction?

The [pinned-source replay](../replay/frames.py) extends one incoming QMO configuration along all 20 schedules. It uses the previous sixth-turn representation, one supplied transition per primitive and the fixed R2 corridor declaration. The schedule comes from the projection. The QMO frame routine itself receives no debit column. The signed phase binding $\rho_j=R^{-Q_j}$ and the checked phase condition allow the inferred silence to be decoded from the primitive path before selecting the next event. A primitive path outside this binding would need its own evidence of silence.

All 20 full records differ. Each next donor sees one displayed input after marking that donor, one common event law, and the same next displayed output law across those records. The A and B inputs even agree on the last global address before retargeting. All six further steps for A and B agree on the displayed data and retain different earlier words. The edge residuals are identity throughout.

This conclusion extends to branching primitive rows **with the same supplied inputs**. The validator checks record structure and sitewise concatenation. Once both inputs pass validation, the enumeration routine reads the current marked primitive, kernel, support and horizon. The accepted masses depend on the primitive paths and supplied guards. The node and connection updates read those paths and the current display. Appending a distinct prior word retains it in the output without changing that computation. Matching future markings and other supplied data therefore give identical displayed laws by induction, for any common finite continuation in this implementation. A history-dependent choice of marking, kernel, eligibility or physical action would require a separate input mechanism.

See [source ledger](../sources.csv), especially native_configuration_correspondence.py 74–196, configuration_lift.py 21–115 and corridor_geometry.py 78–166. The [transport proof](../transport/transport.md) addresses a wider geometric question than the implemented flat-frame case.
