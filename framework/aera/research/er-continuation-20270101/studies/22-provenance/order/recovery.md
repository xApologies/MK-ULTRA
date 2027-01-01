# Infer the memory fractions from readings instead of entering them

**Scope.** This result tests a specified recurrence. It does not derive the recurrence or its coefficients from native ER events. It provides a way to falsify the assumed memory law without prescribing either numerical fraction.

## 1. Data and clock

Reconstruct all permutations of one mark per site from [the prior input records](../inputs/all_steps.csv). The allowed words are the 20 interleavings of $(1,0,5)$ and $(4,3,2)$. Each chain sends three units at each of its first two marks. Its last mark carries no transfer. Initial stocks are $(5,8,5,5,8,5)$. The observational test submits copies of the updated stocks to the H2 routine after each mark. Only the returned environment is handed on. This is the earlier controlled timing, not a physical scheduling law. Use the two exposed pair sums $l=C_1+C_2$ and $r=C_5+C_4$ and the zero reference slot. For each position i,

$$
 E_i=(l,r)/\max(l,r),\qquad m_i=p m_{i-1}+q E_i,\qquad m_0=(0,0).
$$

Test constant common memory fractions $p,q>0$ with $p+q<1$ as implied by strict interior R2 and R7 blends. They are unknown. A new pair of subscripts on m below denotes chronological position and contact index. In the same two-stage architecture, the retained fraction at R7 would be $p+q$ and the fraction of new input at R2 would be $q/(p+q)$. Observing a recurrence cannot uniquely identify its architecture without this constraint.

## 2. Three observations suffice in exact arithmetic

Record both contact memories at positions 3, 5 and 6 only. Write $D_i=m_{i,1}-m_{i,2}$. At positions 5 and 6 both components of E are one in every schedule. Then

$$
 \boxed{p=D_6/D_5,\qquad q=m_{6,1}-p m_{5,1}=m_{6,2}-p m_{5,2}.}
$$

The denominator is never zero on these exact controls. To see why, encode $d_i=104(E_{i,1}-E_{i,2})$. Here 104 is just the least common multiple of the two denominators 8 and 13 in $5/8$ and $10/13$. Each d is 0, $\pm24$ or $\pm39$. With the largest component of E equal to one, d determines E. Enumeration yields the four possible magnitudes of $104D_3/q$, in increasing order,

$$
 24(1-p^2),\quad 24(1+p^2),\quad
 24(1+p^2)+39p,\quad 39+39p+24p^2 .
$$

The differences are $48p^2$, $39p$ and 15. All four values are positive for $0<p<1$. The sign and magnitude specify the first three digits. The fourth is zero or 24 with the sign of $D_3$. Thus

$$
 D_5=p^2 D_3+pq\,d_4/104 \ne 0,\qquad
 d_4=104(D_5-p^2D_3)/(pq).
$$

This recovers exactly 14 distinct exposure streams. Six ambiguities remain. Each is a swap of the last two silent events. No readout of these exposure streams can resolve those swaps. Require consistency of both full component readings on all three positions, a legal stream and valid fractions. The formulas can be ill-conditioned near zero contrasts. Rejection, ambiguity and finite precision should be recorded. The offline [exact calculator](check_order.py) implements exact_predict on the three pairs for the zero-start case.

## 3. Why the old last-reading test depends on the chosen numbers

With p and q supplied, the signed contrast at position 6 alone can merge two streams. For example, the words $(1,0,4,3,5,2)$ and $(1,4,0,5,3,2)$ have digit strings $(-24,-39,-24,0,0,0)$ and $(-24,0,-24,-24,0,0)$. Their final difference is proportional to $p^2(8-13p^2)$, which vanishes at an interior p. Even the full two-component endpoint agrees there because one exposure component is always one in both words.

The [symbolic check](check_order.py) factors all pairwise polynomials and uses exact real-root counting. The final signed contrast encounters an interior collision precisely at the three positive roots, one of each equation,

$$
 13p^2=8,\qquad 16p^3+13p^2=8,\qquad 2p^3=1.
$$

These are exceptional values derived by testing ambiguity. None is proposed as a physical input. The previous result from the final adjacency difference was specific to the archived arithmetic. The three-reading result avoids all three exceptions on this family.

## 4. Independent replay

[replay_order.py](replay_order.py) reads the actual returned adjacency arrays in the pinned H2 reconstruction through the same three-cell control as the preceding checkpoint. It supplies each sampled contact with its saved stocks. It first infers the two coefficients from the output pairs, then tests the predicted class against the input order. The comparison with the archived fractions occurs last. All 20 orders were assigned to their correct 14 classes. See [receipt.txt](receipt.txt). These are observations of software, not independent measurements of physical ER memory. The summarized three-cycle H2 ledger does not contain these six per-contact samples.
