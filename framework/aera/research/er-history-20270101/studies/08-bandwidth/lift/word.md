# A transfer and a signed orientation on the same ordered word

**Conditional construction.** A marked phase, an oriented ring and the retained list of advances determine a positive transfer account for every ordering of a six-mark round. The same list preserves a lifted winding even at intermediate states where principal angles are ambiguous. This gives a compatible readout of the original frame assembly under the hypotheses below. The source does not require that every frame re-expression carry material.

## 1. What has to be supplied

Take a normalized Unit-String realization of (32.380a–f), with six distinct addresses in oriented cyclic order and a six-mark schedule. These are addresses on a configuration, not six vertices of the configuration graph. One wave update is compared with a **round** in which each address advances once. This is a proposed identification of time order. No elementary clock duration is specified. A fixed mark cannot execute this comparison on its own.

Require a material comparison to the [traveling wave](../phase/phase.md). The oriented phase at j starts at $Z_j^0=Z_0^0\exp(-2\pi i j/3)$. A marked advance changes that site's phase by $-\pi/3$ in this comparison. These increments are fixed by the measured sample recurrence. Each actual generator, its incident connection changes, the order and the active ER links for each positive transfer must be allowed by the native state, including intermediate controls. Use (32.380b) for the frame and append the actual event to GraphHist. We assume the signed phase increment is readable in that record. A group element without a specified lift does not determine an extra number of full turns. Here the signed minimal temporal increment is the one inherited from the wave.

For the content comparison use the symmetric wave allocation and the one-way net movement on the branch labeled so that the pattern advances to $j+1$. Each sender discharges once from the stock held at the start of its round. The transfer is evaluated before that sender rotates. Newly arrived labels wait until the next round before becoming eligible. These are the conventions of an explicit realization of synchronous transfer. The original equations need not choose this resolution into events.

## 2. Content as a function of the retained word

Let $m_j$ count the marked advances at j in a prefix. Write $\xi=\exp(2\pi i/3)$ and $Y_j^0=(Z_j^0)^2$. The amount sent from j to $j-1$ on its next advance, in units of the total, is
$$
 s_j(m)=\frac{1-\Re(\xi Y_j^0\xi^{-m})}{18}.
$$
This follows by substituting the signed advance into the local wave flux. It can equivalently be computed by cycling the site's [three stored readings](../replay/storage.md). The cumulative amount sent since initialization is the geometric sum
$$
 D_j(m)=\frac{m}{18}-\frac1{18}\Re\left(\xi Y_j^0\frac{1-\xi^{-m}}{1-\xi^{-1}}\right).
$$
Define the content at this prefix by
$$
 \mathcal C_j(\mathbf m)
 =\frac{3+\Re(\xi^{-1}Y_j^0)}{18}+D_{j+1}(m_{j+1})-D_j(m_j).
$$
The difference on appending one event is exactly the corresponding debit and credit in (32.193). The total is one. Each directed link carrying a positive amount must pass (32.194). The formula is forced by the prescribed single-sender debit, initial stock and absence of external flows. Endpoint counts suffice to calculate this balance. Recovering admissibility and identities of the events still requires the ordered word.

At equal counts n this gives exactly the incoming wave stocks at n by induction. During a round each sender before its turn has at least the starting amount. It spends at most $5/8$ of that amount by the local bound, so stocks remain strictly positive, including just after the debit. The same proof applies to every allowed permutation of the round and every pure phase. It does not require permission for all permutations. Outside this schedule nonnegativity requires
$$
 D_j(m_j)-D_{j+1}(m_{j+1})\le\mathcal C_j(\mathbf 0)
$$
at every j and every prefix. For example, six consecutive advances at a lone mark spend $1/3$, more than the maximum starting content $2/9$.

For each j, $D_j(m+3)-D_j(m)=1/6$. After six rounds the phase and contents recur yet each directed edge has carried $1/3$ of the total. After 18 rounds it has carried the entire total. Thus this cumulative transfer cannot be a difference of a single-valued function of the returning phase and stock alone. The term $m/18$ survives in the retained current and cancels from synchronous stock differences. This distinguishes the closed circulation from a mere endpoint change.

## 3. Why the sign in History matters at every partial round

Measure angles in sixths of a turn. On the covering line of the ring take $m_{j+6}=m_j$ and
$$
 \theta_j=\theta_0^0-2j-m_j,\qquad
 \delta_j=\theta_{j+1}-\theta_j=-2+m_j-m_{j+1}.
$$
Start with the short spatial increments $-2$ of the previous wave. Every local advance subtracts one from one incoming increment and adds one to one outgoing increment. Consequently $\sum_{j=0}^5\delta_j=-12$ at every prefix. Dividing by six gives spatial degree **−2**. This also constructs an explicit continuous extension by interpolating the lifted angles on each oriented edge and during the advance, then exponentiating. It never passes through the zero complex number.

At any nonempty proper prefix of a round some site has count n beside a successor of count $n+1$. Hence at least one edge has $\delta_j=-3$. Its endpoints are opposite. Using $+3$ there instead gives the same endpoint phases but increases the computed degree by one. Straight complex interpolation would hit zero. **No sequential order avoids this ambiguity.** Carrying forward the specified lifted increments resolves it. This comparison is distinct from the bilinear extension between whole wave updates and agrees on the degrees at the completed rounds. If a native rule requires strict short arcs at every primitive prefix, this schedule fails that rule.

## 4. The previous labels can be transported through the same prefixes

Use the original [36 labeled strands](../source/strand_history.csv) with no reassignment of moves or waits. At the turn of j, move only the specified departing labels to $j-1$ before the local rotation. Put $\epsilon=m_{j-1}-n$ immediately before the move. The arrival angle change on the lifted backward edge is $2-\epsilon$. If the destination has not yet advanced, the label also experiences its rotation $-(1-\epsilon)$ before the round ends. Thus each moving label gets **+1** in either order. A waiting label gets **−1**. At the seam use the adjacent lift of the destination. Local transfers commute at the level of the final labeled balances because newly received labels cannot move again in that round.

Each original label has six moves and twelve waits. Its signed displacement is −6 sites and its lifted angle is $6-12=-6$ sixths, hence one backward circuit and phase degree **−1**. The ordinary phase rotation returns to identity. This phase winding is not by itself a nontrivial class of a bare loop in a smooth three-sphere. The count-based content and the angle calculation hold for the same prefix. Since each completed round gives the prescribed labeled outcomes regardless of ordering, the result composes for any sequence of the permitted round orders.

[check_word.py](check_word.py) tests the symbolic sum, the two original CSVs, every one of 720 orders at each of 18 rounds, 77,760 prefix occurrences including the ends of rounds, and all 64,800 proper nonempty prefix occurrences. Shared prefixes are counted more than once. The 36 labels test one existing witness. Counts are not probabilities or a derivation of a preferred matching.

## 5. Native status

The formula above defines a candidate readout on retained words with the stated initial data and interpretation. It leaves the normalized path valuation and geometry unchanged. If the site content is required to be an invariant of the fixed geometry alone, no such nontrivial transfer of **that** content can be supplied by these frame operations. See the [frame test](../frames/frames.md). A change of site amounts and a pure circulating current with zero divergence are different tests. The measured pattern requires both a changing stock and a net circulation. To promote the construction, exhibit an allowed history with the phase reference, active links, sender and receiver witnesses, and a native content function whose increments match these transfers. A rule admitting only physically invisible frame changes and a log with no such observable would fail this test.
