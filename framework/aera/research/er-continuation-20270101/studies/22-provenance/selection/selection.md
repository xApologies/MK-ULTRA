# Exactly when does a different R4 map change the R5 decision?

**Finding.** The binary decision in the earlier three-cell control is insensitive to every supported R4 map in the unit range. This holds independently of the constants used to update memory. There is still a route for the full candidate map to reach a later cycle. The binary decision and this numerical route need separate tests.

## 1. Eliminate the weighted means

Use the reconstructed H2 runner at MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14. The reference file names below are relative to framework/gravity-and-er-foam/AERA_r19_ER33_20261227/sources/H2/.

- RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt, lines 75–98, 387–425, 429–472 and 473–533. The optional sensitivity study after the routine is outside this argument.
- LEDGER/R0_R7_three_cycle_metrics.csv, lines 13–24, 49–60 and 85–96. These are observations from the reconstructed H2 run, separate from the six-site control.

At a resolved input let $K_i$ denote the nonnegative R4 candidate at cell i and $T=\sum_i K_i$. Let $h_i$ denote the existing geometric mean of closure, resistance and environmental admissibility with the code's clipping. Write $r_i$ for redistribution resistance, $v_i$ for open-shell vacancy and $d_i=1-\text{alignment}_i$ for the chirality penalty. Define $[z]_+=\max(z,0)$.

$$
 g_i(k)=k(h_i-d_i)-(1-r_i)k^2-k[k-v_i]_+,\qquad
 G(K)=\sum_i g_i(K_i).
$$

On nondegenerate support the exact R5 margin is $G(K)/T$. This follows by multiplying the four weighted means by their common denominator. The pooled candidate strength is absent from this formula. In the code, support requires T above its numerical guard. Any unsupported map is rejected. In exact arithmetic without the numerical guard require $T>0$.

**Exact test.** For supported maps K and L, R5 differs precisely when one numerator is strictly positive and the other is nonpositive. Equality to zero is rejection. If comparing solely the effect of memory, hold all four channel arrays fixed. If a permutation exchanges the two maps and transports the same arrays into themselves, then the numerators agree. Thus two opposite histories can disagree on their addressed maps and remain indistinguishable at R5. This conclusion requires no choice of update fraction.

**R6 and R7.** With nonnegative costs and nonnegative damping, R5 acceptance implies recovery strictly exceeds each cost and is positive. After damping, strain cannot increase. Ancestry is set to true in this implementation. Consequently all six R6 gates pass. R5 rejection directly sets survival to false. Under these conditions the R6 survival bit is exactly the R5 decision. Nevertheless, when accepted, the runner writes the normalized candidate into corridor memory before R7. With equal preceding corridor records and nonzero write and retention factors, distinct normalized candidates give distinct returned corridor memories. This is a numerical record in the reconstruction. It supplies no numerical ER weight without a further equation.

## 2. What the previous control can and cannot show

The two exposed cells in the three-cell comparison have unit recovery, resistance and vacancy, with equal chirality. The closed cell has zero candidate. For *every* supported map in the unit range, $g_i(K_i)=K_i$ on both exposed cells. The R5 margin is therefore one. Changing any timing, retention or write fraction cannot alter this decision while these conditions hold.

Keeping these channels and allowing chirality penalties, the margin becomes $1-\sum_i K_i d_i/T$. If all active penalties are at most one and at least one with positive weight is strictly below one, selection still cannot change. Strict inequality holds in real arithmetic for the code's positive denominator guard when each input chirality is bounded by the same reference maximum in line 395. This uses a bound on the arrays. The source does not equate that penalty to an arbitrary physical rotation. If only these penalties vary, the recorded R6 score on acceptance reduces to $1-(\sum_i K_i d_i/T)/6$ by the six-term mean in lines 486–492. The R7 write in lines 507–517 uses the candidate and recovery, not this score.

## 3. A test for the two orders without choosing any memory fraction

For the earlier two-prefix comparison keep the exposed surface, pair source and environmental channel equal to one on both contacts and zero reference for normalization. Start with zero adjacency and corridor memories. The endpoint sums are $(10,10)$ and $(16,10)$. Their normalized R2 gross profiles are $(1,1)$ and $(1,t)$ with $t=10/16=5/8$. A positive common exchange factor cancels, provided the normalizer is active.

To check sensitivity, leave the new adjacency and corridor contributions as positive symbols $u$ and $v$. Let $b$ be the fraction of the convex R4 mixture multiplying the normalized memory, with $0<b<1$. These symbols stand for entries already present in the runner. Exploring their range does not give them a physical value. The first R4 maps reduce to

$$
 (1,1),\qquad (1,q),\qquad q=1-b\frac{u}{u+v}(1-t),\qquad t<q<1.
$$

No returned R7 factor appears. Thus a strict R4 difference survives at the first pass for every interior mixture. The exact magnitude depends on the mixture. If the runner's relative weights are kept fixed the possible q values form a smaller set.

For independent supplied channel data satisfying the same exposure and normalization assumptions, put $F(q)=g_1(1)+g_2(q)$. The second contact can have different costs and recovery from the first. On each side of the vacancy $v_2$, F is quadratic, with second derivative $-2(1-r_2)$ below and $-2(2-r_2)$ above. At a positive interior vacancy the derivative drops by $v_2$. Thus F is concave whenever $0\le r_2,v_2\le1$. Its minimum on the closed interval is at an endpoint. Its maximum occurs at an endpoint, at the vacancy or at a stationary point on an applicable quadratic piece.

- For specified q, check the signs of $F(q)$ and $F(1)$ as in §1.
- If both endpoint values are positive, both histories are accepted throughout the interval. If the maximum is nonpositive, both are rejected.
- Over the **full** open range $t<q<1$, the decisions differ for every q exactly when $F(1)=0$, $F(t)\ge0$ and the left derivative $F'_-(1)<0$. Indeed continuity forces the tie at one. The other order must then be accepted throughout. The endpoint and derivative conditions follow by continuity and concavity. Conversely the negative left derivative gives positivity just below one, and concavity with $F(t)\ge0$ extends it over the open interval.

The last criterion rules out a fraction-independent binary split away from the decision boundary for this entire family. Tuning the inputs to manufacture a tie would not establish a physical mechanism. The original control has $F(q)=1+q$ and fails the split throughout.

## 4. A finite exclusion from the archived three-cycle ledger

Use the separate reconstructed H2 ledger, which reports zero chirality cost and R5 margin greater than $1/2$ on all three cycles. This inequality is a conservative comparison of recorded results. The fraction does not enter the update. For the next bound assume $K_i,L_i,h_i,r_i,v_i\in[0,1]$ and unchanged recovery, resistance and vacancy. Allow new nonnegative penalties $d'_i$ and keep the support guard satisfied. The aggregate ledger cannot certify the bounds on all underlying cells.

For zero penalty, the derivative of each contribution below the vacancy is $h_i-2(1-r_i)k$. Above the vacancy subtract $2k-v_i$. All one-sided derivatives lie in $[-4,1]$. Apply these bounds on each side of the possible corner, then subtract the new penalty. If the weighted old penalty vanishes,

$$
 G_{\rm new}(L)\ \ge\ G_{\rm old}(K)-
 \sum_i\big([K_i-L_i]_+ +4[L_i-K_i]_+ + L_i d'_i\big).
$$

Consequently each archived decision is guaranteed unchanged whenever the displayed sum of possible losses is at most $T/2$. With zero new chirality penalty, a sufficient condition is $\|L-K\|_1/T\le1/8$. With K unchanged, a weighted chirality penalty of at most $1/2$ cannot overturn any recorded decision. The exact boundary in the latter case is the old margin on that cycle. Exceeding a sufficient bound is not proof of a decision change.

## 5. Scope and reproduction

The reconstruction itself preserves each cell's paired load sum in R2. Inside an unmodified call to run_R, the surface and exposure factor remain fixed, so the normalized gross profile is constant across its cycles in exact arithmetic. Varying prefixes were supplied to the separate control. Do not infer a spontaneously changing order from the three recorded margins. Neither the fractions above nor the original computational settings determine an ER propensity. The physical orientation and native order-to-strength questions both remain open.

[check_selection.py](check_selection.py) verifies the identities and tests the ledger inequalities from the printed values. Run with Python and SymPy. With a checkout path as its only optional argument it also validates the original ledger digest and rechecks the selected fields.
