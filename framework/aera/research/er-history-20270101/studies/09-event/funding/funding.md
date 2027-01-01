# Which serial transfers reproduce the same History?

**Result.** If each predicted fraction is applied to the amount present when its transfer fires, an outgoing transfer must precede any incoming one at that site. Exactly 6 of 24 orders work for each saved update. If the eligible amounts and identities are instead retained from the start of the wave update, all 24 orders give the required balances and labeled destinations. These are different candidate implementations of the same simultaneous data.

R19 chapter 0032, lines 2516–2620, gives a working ER formalization. Equations (32.182–192) describe activation and its candidate evolution. Equations (32.193–194) give the balance and forbid transfer below threshold. Equations (32.195–196) distinguish nucleation N, persistence P, transfer X, reconnection R and closure C. They leave permitted compositions to the local algebra. Below we test only the **transfer subsequence** of a proposed word. No N, P, R or closure step, threshold, event probability or physical time conversion is inferred by fitting a schedule. A complete word would still have to make each ordered link active and each composition admissible at its actual prefix.

## 1. Exact test at update 2

Take [the recorded balances](../source/joint_history.csv) in units of one thirty-sixth of total wave content. Compare one round with one update n. Each positive transfer moves 3 units to the preceding site. At n = 2 the positive support has two disjoint chains, $3\to2\to1$ and $0\to5\to4$. Write $X_{ij}$ for a transfer from i to j. The first chain has the following required data from [the saved labeled realization](../source/strand_history.csv).

| Site | Start | Required outgoing labels | Incoming labels | End |
|---|---:|---|---|---:|
| 3 | 8 | 3, 7, 35 | none | 5 |
| 2 | 5 | 12, 22, 32 | 3, 7, 35 | 5 |
| 1 | 5 | none | 12, 22, 32 | 8 |

An isolated $X_{21}$ of the predicted size changes the six-site stock vector by $3(e_1-e_2)$, with $e_j$ the unit vector at site j. The five opening identities at site 2 are 12, 17, 22, 27 and 32. Only 17 and 27 remain there from that group. A different valid matching might use different identities. These are the exact targets if the existing labeled History is to be reproduced.

Under one isolated X per positive channel and no other material operation in the round, the middle stock between its two events must be **2** if $X_{21}$ fires first or **8** if $X_{32}$ fires first. Measuring the middle stock only before and after the round gives 5 in either case. If the transfers are genuinely simultaneous, an intermediate ordered stock need not exist. An event-resolved debit and credit tied to the same identities then tests the proposed correspondence.

## 2. A necessary and sufficient order condition

Write $p_j$ for the predicted fraction of the **opening** stock at j that moves to $j-1$ in the round. At positions $s=(j-n)\bmod3$ the three pairs of opening stock and fraction are $(5,3/5),(8,3/8),(5,0)$. These predictions are held fixed while testing a candidate serial implementation. All indices wrap modulo six.

If an X takes this fraction from the **current** stock, its linear action on a column of site amounts is
$$
 A_j=I+p_j(e_{j-1}-e_j)e_j^T.
$$
The target for simultaneous movement is
$$
 T=I+\sum_j p_j(e_{j-1}-e_j)e_j^T.
$$
The same matrices can be applied to separate passive columns recording the origin of content. Passive columns impose no new dynamics. They test the additional hypothesis that each transfer treats all origins in its sender proportionally.

Suppose all opening amounts are positive and each positive edge fires once. For each j with $p_jp_{j+1}>0$, the transfer $X_{j,j-1}$ **must precede** $X_{j+1,j}$ to reproduce the predicted edge amounts. If a positive incoming transfer fires earlier, the sender now has more content than at opening. Applying its positive fraction transfers too much. Conversely, obeying these precedences makes each sender fire from its opening stock. The action then equals T, including on all passive origin columns. This argument needs no probability law for choosing among orders.

For $X_{32}$ first and $X_{21}$ second the composition includes the extra term
$$
 (A_2-I)(A_3-I)=\frac{9}{40}(e_1-e_2)e_3^T .
$$
Site 2 receives 3, reaches 8 and sends $8(3/5)=24/5$, exceeding the required 3 by $9/5$. In reverse order the cross term vanishes. For both chains the accumulation of two independent precedence constraints leaves $4!/2^2=6$ orders. At update 2 these satisfy $X_{21}$ before $X_{32}$ and $X_{54}$ before $X_{05}$. This statement concerns proportional debits, not a rule based on exchanging a difference of neighboring amounts.

## 3. Which wave phases allow serialization?

For the six-site pure traveling wave, put $\xi=\exp(2\pi i/3)$ and let $Y_0$ be its unit complex phase squared at the origin. In the symmetric wave allocation, the fraction of total stock sent from a site is
$$
 S_s=\frac{1-\Re(\xi^{s+1}Y_0)}{18},
 \qquad C_s=\frac{3+\Re(\xi^{s-1}Y_0)}{18}>0,
 \qquad p_s=S_s/C_s.
$$
These are the incoming phase formulas of the preceding Bandwidth study, in total fractions rather than thirty-sixths. A transfer vanishes exactly when $\xi^{s+1}Y_0=1$. Such a position exists if and only if $Y_0^3=1$.

If no transfer vanishes, the preceding order constraints form a strict cycle of six events, impossible in a serial word. If one position vanishes, so does its antipode. The remaining two chains each have two transfers, giving the six orders above. Thus **the three translated phases are exactly those permitting a serial implementation by one immediate proportional X per positive link**. This criterion is independent of any symmetry of path weights. It does not apply to simultaneous moves, fixed debits evaluated on opening amounts, or genuinely different X laws. It is a selection test on the fixed graph traveling family, without the assumption that arbitrary phase shifts solve a changing bridge equation.

## 4. Why matching the debit alone is insufficient

Suppose $X_{32}$ occurs first and $X_{21}$ still sends exactly 3. Under uniform treatment of all origins the fraction now has to be $3/8$. It would send $9/8$ units newly received from 3 and $15/8$ units initially at 2. Site amounts would then close exactly, while some content traversed two links in a single round. More generally any positive proportional discharge following a positive receipt sends some of that receipt onward, even if a link is split into smaller positive operations. The one-hop requirement therefore forces all such discharges to precede the first positive receipt unless an eligibility distinction is retained.

For individually tracked unit labels, after that receipt there are 56 possible three-label subsets of the eight present. Exactly 10 are entirely from the initial five, and only one matches the saved set. The counts with 0, 1, 2 or 3 new arrivals in the outgoing set are 10, 30, 15 and 1. These are alternatives, with no assigned probabilities. A test of origin excludes immediate relay. A test of exact labels further distinguishes different no-relay matchings.

Retaining the sender's designated opening labels until its own X fires gives an alternative realization. Their identities cannot have moved earlier in the round. The newly arrived labels are ineligible to depart. All 24 orders then give the saved labels and positive balances because the opening stock already funds each departure. The native question is whether a permitted operation has that behavior. The existence of an ordered log for frames alone cannot establish it.

## 5. Reproducible checks

[check_funding.py](check_funding.py) verifies the 72 positive transfers, the two order tests for all 24 orders in each of 18 rounds, both possible intermediate stocks for each middle site, the cross term, the identity counts and the impossibility of precedence around an unbroken cycle. [targets.csv](targets.csv) lists the predicted sends and saved labels, with required ordering only for the immediate proportional interpretation. Its rows are comparison targets, not observations of native permissions.
