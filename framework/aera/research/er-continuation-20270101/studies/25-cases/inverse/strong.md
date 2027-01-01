# Can the firing contacts themselves carry the record?

The [five-set inverse](five.md) uses every edge, even when the bridge is weak. Here the gate is allowed to hide the two weak positions on every update. Two distinct issues arise. Missing readings need not destroy the inverse. A transfer rule that fixes the observed values can destroy all its variation.

## 1. Remove both weak readings at every update

Retain only residues $(j-n)\bmod 3=0,2$. This is a hypothesis on availability. A high label in the constructed record does not prove that a link is above the native threshold or that all data remain readable. The phase convention and units are those of [the full inverse](five.md).

For generic fixed reference laws, six consecutive sets of four retained cosines locally recover the full state. This statement also holds throughout the rational bracket in [the resonance proof](../stability/resonance.md) and on a short segment of its resonance curve. Indeed in the half-turn even sector, angular differences sum to zero over the triple at the derivative level. Keeping rows 0 and 2 instead of 0 and 1 changes the sign of the two-row determinant. The earlier five-step proof covers that sector. In the odd sector use the two rows 0 and 2 of $DH$ from the same proof, denoted N. Form the twelve rows
$$
 NL^{-2},\ NL^{-1},\ N,\ NL,\ NL^2,\ NL^3.
$$
This shifts the initial state by two steps and preserves rank by invertibility. At $x=49/50$ its determinant is a polynomial of degree seven in y. Write $p(y_0+t)=\sum_{j=0}^7 b_jt^j$, with $y_0=1170429537620/10^{12}$ and $a=1/10^{12}$. The [rational check](check_strong.py) verifies
$$
 |b_0|-\sum_{j=1}^7 |b_j|a^j>35000 .
$$
The magnitude refers to the same unnormalized derivative rows as in the companion proof. Nonvanishing throughout the bracket suffices. It also proves that the rational determinant in x and y is generically nonzero. The inverse function theorem and continuity now give the claims. Five such sets contain only 20 readings, insufficient for a smooth local inverse of the 22-dimensional state. No unconditional assertion is made about a particular unmeasured parameter pair.

A single address can also suffice generically. In [the other checker](check_order.py), take the first 22 retained observations within 33 cuts at that edge. The fixed-law observation determinants reduce to $109103,109103,593221$ repeated twice at the same reference witness. With unknown ratios the varying-data witness gives rank 24 using 24 retained readings in 36 cuts. This requires ordered readings **and** the elapsed step indices. It does not assume that inactive steps were removed from the dynamics. Neither record is available in the 18-cut archive.

## 2. An ordered transfer test with no assumed response function

Use the historical affinity (N.7b), the earlier isolated-pair interpretation of the recorded exchanges and the same coupling $\kappa$ at every firing. In each of two disjoint triples the chronological movements, in donor-to-recipient order and units of $1/36$, are
$$
 (8,5,5)\ \longrightarrow\ (5,8,5)\ \longrightarrow\ (5,5,8).
$$
The relay would have zero gap before the first movement. In both firings the transfer is the full current gap $3/36$. The native historical expression is $\kappa K$ times that gap. Thus every firing has $\kappa K=1$. This reasoning applies to any nonzero full-gap exchange, independently of its magnitude. The record has 68 nonzero transfers on the 17 cuts with chronological phase data. Their physical implementation by isolated pairs remains a hypothesis.

Suppose that the orientation mismatch **at firing** is the temporal phase difference from the same indexed D2 cut, that it stays on the negative-cosine branch and that the fixed coupling works for the reference as well as nearby data. Then every firing yields
$$
 q_j(n)=-|2K-1|=-|2/\kappa-1|=-1/2 .
$$
The last equality follows from the reference, without choosing a branch of the coupling. Chirality flips do not change this deduction. Therefore if all four strong edges have a full-gap firing on each of six consecutive cuts, their measured angular data coincide exactly with the reference. Section 1 forces the whole nearby D2 state to equal the reference whenever its rank condition holds. Forward and backward uniqueness extend that equality throughout the same autonomous dynamics.

**Consequence.** This combined hypothesis excludes both the nearby nonconstant returns and the growing resonant perturbations. It would eliminate the desired strength variation along with the instability. This is a restriction on admission and measurement. It cannot stabilize a perturbed solution of the unrestricted map. In particular, agreement with the exact recorded exchange is insufficient to license a varying continuation with all these same restrictions.

The conclusion does not require proportionality of strength to affinity or monotonicity. A pre-firing read that subsequently changes, an exchange of only part of the gap, different physical directions or a separate memory carried through the event would have to be located independently in the source. The earlier [simultaneous transfer bound](five.md) concerns a different timing and remains separate.

**Next observation.** On a bound directed occurrence record the mismatch before admission and again at actual firing, the chirality product at both times, the actual before and after continuity, and the ordered intervening events. Evaluate the native rates and base before comparing the withheld effective strength. Failure of the two timing records to agree would identify where to look for the additional information. It would not identify the rate law by itself.

**Sources.** [Pinned ledger](../sources.csv), r19 Nature lines 251–290 and C17 lines 2520–2622, canonical QMO lines 66152–66276, the ER–Time Shell D2 equations and the [finite ledger](../input/joint_history.csv). The isolated-pair comparison extends the earlier activation study, order/lag.md §1.
