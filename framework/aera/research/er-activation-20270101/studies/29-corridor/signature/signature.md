# Which record could the returning bridge read?

The [check](check_signatures.py) distinguishes three readings of contact 5 in the archived H2 comparison. The next marked donor is 0, paying toward site 5. Compare the two histories after twelve marks and before that donation. Each digit marks a site, including silent marks. The signs compare the first history with the second.

| Pair | First history | Second history | R4 candidate K | Returned corridor H | Returned persistent record P |
| --- | --- | --- | ---: | ---: | ---: |
| P/Q | 410352 254103 | 410532 254103 | + | − | − |
| X/Y | 431025 521043 | 431025 521403 | + | + | − |
| U/V | 140352 254103 | 140532 254103 | − | − | − |

The [same projected event graph](../input/all_steps.csv) supplies all six histories. Within each pair the stocks at 5 and 0, the direct normalized exchange exposure and the adjacency input at 5 match at every sample. U/V keeps the same last round and the same older swap as P/Q, with a different common first three marks. Only the fourth stock sample differs in each of P/Q and U/V. Only contacts 1 and 3 change their gross sums there. Contact 2 sets the final maximum in both branches of both pairs. In X/Y the maximum is at 5 for X and at 2 for Y. All pair gates pass. Sampling only paid events erases the differences within each pair.

## A test without a fitted response

Read down a column. The three columns and their three negatives are all distinct. If the effective product varies strictly monotonically with a **single** listed input on all three comparisons, with the other inputs matched within each pair and one common direction of monotonicity, the signs identify that input and direction. For example, an increasing read of the returned corridor would give lower, higher, lower. An increasing read of the candidate gives higher, higher, lower.

This distinguishes inputs only within those hypotheses. Opening, reconnection and a changing base could all have an increasing effect. Clipping, a closed gate, an endpoint activation or compensating terms can erase a difference. None of the six signatures supplies native ER admission or a physical response function.

## The existing exchange gives a separate prediction

In the archived reconstructed H2 runner, lines 370–425, the surface S depends on fixed state inputs and channels. The two R2 fluxes at each slot are

$$
F_{AB}=k_x S C_A,\qquad F_{BA}=k_x S C_B .
$$

Later stages read and write the environment, leaving the incoming states for the next closed R cycle independent of those writes. In particular, the updated environment chirality is separate from the two input chirality arrays. Lines 429–533 do not feed either survivor record into the R2 state update. Adding and subtracting the two inventory updates gives

$$
(C_A+C_B)'=C_A+C_B,\qquad
(C_B-C_A)'=(1-2k_x S)(C_B-C_A).
$$

At mark twelve the probe supplies A = 5/36 and B = 8/36 at slot 5, with S = 1. The archived coupling setting is 3/25. The B-to-A amount is 2/75 and the reverse is 1/60. The net is **1/100** in every branch. Carrying the actual output states and environment into another R cycle gives **19/2500**. The net after j extra closed cycles is $(19/25)^j/100$. The projected graph assigns 1/12 to the next donation. These are different operations and clocks. Equating their transfers directly fails.

## Why the read time matters

The archived R3, R4 and R7 operations give, on the six exposed slots with the original zero reference,

$$
J'=\tfrac{81}{100}J+\tfrac1{10}E,\quad V=m+vH,\quad Z=J'+V,\quad
K=\tfrac12(1+Z/\max Z),\quad H'=lV+bK,\quad P'=lP+bK.
$$

Here J denotes the **R2 write before relaxation** and E the gross pair sums divided by their maximum. The settings are $m=11/100$, $v=1-m$, $l=(9/10)(67/100)$ and $b=(9/10)(33/100)$. These fractions reproduce the archived program only. The original probe supplies stocks at each mark. For additional closed R cycles, conservation of each slot sum keeps E fixed without supplying any further stocks.

One additional closed cycle reverses the persistent ranking in X/Y. In P/Q the corridor ranking first reverses after 29 extra closed cycles and the persistent ranking after 76. The latter results concern exact real arithmetic in the archived recurrence. The checker encloses the values with outward rational bounds. Tiny late differences can disappear at machine precision. No such extra cycle is assumed to occur before the projected firing. The optional source replay checks the actual archived functions through the first closed continuation.
