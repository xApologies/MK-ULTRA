# The historical scalar transfer works in sequence under a sharp condition

**Finding.** An isolated symmetric pair update in the historical chirality family reproduces the required signed transfer exactly when the effective multiplier is one at the entering gap of three units. Each relay must receive before sending. Neither the native permissions nor the transport of the specified identities follows from this calculation.

## 1. Source boundary

These references use commit b64366b63976aba49dfb657ad3d87b3bd4ddfe14. Nature and C17 denote r19 chapters N-Nature.md and 0032-C17.md. QMO denotes GR_QMO_API_CURRENT_CANONICAL.md.

- **Nature 251–290, (N.7a–c), QMO 65946–65975 and 66199–66239.** A historical partial action couples continuity differences to chirality and orientation affinity. Local reevaluation can differ from evaluating all edges on one old state. A particular schedule and complete assembly remain unspecified. QMO 65968–65975 gives the nonnegative averaging test on the value operator.
- **C17 2526–2619, (32.183–196), and 2943–2949, (32.227).** The activation threshold can forbid a transfer. Above threshold it supplies no amount. The propensities update activation. $X_{ij}$ denotes transfer **from i to j**. Historical $\Phi_{ij}$ in QMO is signed flux **into i from j**. For the positive branch tested here, $X_{j,i}$ carries the positive historical contribution into i. Each debit matches one credit. Neither the separate binary activation process (C17 4656–4678) nor represented stress exchange (C17 2901–2925) determines the bead transfer.
- **Nature 628–651, QMO 53773–53805 and 66241–66262.** R1 maps eligible contacts and R2 tests exchange against identity and recovery. Null interaction remains possible. The gravitational fixed-point equation contains a redistribution operator as input. It does not evaluate this contact. A typed Bandwidth action on the assembled Unit-String requires a separate admission test.

## 2. The pair test

In [the recorded comparison](../source/joint_history.csv), let one displayed unit denote $u>0$ in actual continuity units. This requires agreement up to common scale and common baseline. Take an event whose historical interaction neighborhood is exactly one symmetric pair, evaluated on one pre-event state. A disjoint edge can be processed independently at this level. The native interaction domain must permit isolation.

Let $x,y$ be the sender and recipient contents, $a=(1+\chi_x\chi_y\cos\theta)/2$ the historical affinity and $\beta=\kappa a$ the effective multiplier. Here $\kappa$ denotes FluxPair. Historical a is distinct from ER activation. Equation (N.7b) gives
$$
 (x',y')=(x-\beta(x-y),\ y+\beta(x-y)).
$$
At update 2 the stocks in site order $(3,2,1)$ are $(8,5,5)$. Direct $X_{21}$ would have zero flux. Instead test
$$
 (8,5,5)\ \xrightarrow{X_{32}}\ (5,8,5)\
 \xrightarrow{X_{21}}\ (5,5,8).
$$
Each transfer requires $3u\beta=3u$, hence **$\beta=1$**. The scalar entries exchange places. The other three sites form a disjoint chain with the same profile. Each round permits six interleavings of the two two-event chains among the 24 permutations of four transfers, before testing native permission.

This result extends to any finite number of symmetric pair updates in the averaging range $0\le\beta\le1$. Each gives
$$
 x^2+y^2-(x')^2-(y')^2=2\beta(1-\beta)(x-y)^2\ge0 .
$$
The target stock vector permutes the initial entries. The sum of all deficits vanishes, so every nonzero exchange must be a swap. Repeated strictly partial averaging cannot achieve this exact comparison. With the prescribed one-way movements and no outside sources this forces the two chains above. Outside the averaging range the deficit need not be positive. The single-event test still applies at the required gap.

The gain saturates the nonnegative row bound $\kappa\sum_j a_{ij}\le1$ at both endpoints. An additional positive coefficient incident on either endpoint in the same substep violates this bound, even on an equal-content neighbor. Also, with fixed mismatch the two endpoints see identical pair stress and hence flip together or stay together. Their affinity is unchanged by (N.7c). Immediate reevaluation of that same contact would reverse the flux. The interaction domain or actual operations must prevent this. Imposing the desired mask by hand would assume the sought permission.

### An independent phase test

Consider the earlier fixed-graph family of pure waves. In displayed units its prescribed movements and stocks are $m_s=2-2\Re(\xi^{s+1}Y_0)$ and $C_s=8-m_{s+1}$, where $\xi=\exp(2\pi i/3)$ and $|Y_0|=1$. Require one isolated pair exchange per positive link and the averaging bound. Before the **first** positive exchange, its available gap is $C_s-C_{s-1}=m_s-m_{s+1}$. Its target would require
$$
 m_s=\beta(m_s-m_{s+1})\le m_s-m_{s+1}\le m_s .
$$
The gap must be positive, and equality forces $\beta=1$ and $m_{s+1}=0$. Thus $Y_0^3=1$. Conversely the three translated patterns have the two-chain scalar solution if the supplied multipliers and interactions pass the tests. The phase exclusion here uses one full firing per positive link. It does not assume reflected path weights, and it does not extend without proof to arbitrary repeated firings per link.

## 3. Exact chirality test

The required affinity is $1/\kappa$, hence $\kappa\ge1$. The endpoint stress is $3u/\kappa$ at every exchange. For a common source threshold $S_c$ put
$$
 e=(-1)^{\mathbf{1}_{\{3u/\kappa>S_c\}}},\qquad q=2/\kappa-1 .
$$
Both participating signs are multiplied by e. Assume no other flips occur. Protecting each sign at every prefix would require $e=1$, a stronger condition than preserving the current pair product.

For sender j, let $s=j-n\bmod3$ and $d_j=\chi_j\chi_{j-1}\cos\theta_{j,j-1}$ at the start of round n. With fixed mismatch on each edge the necessary and sufficient initial sign test for repeated scalar exchanges within this schedule is
$$
 (d_j)_{s=0,1,2}=(e q,q,q)
$$
on both copies of the triple. The first sender has $s=1$ and must see q. The relay has $s=0$ and has already acquired one factor e before it sends, so it must start at $e q$. The unused sender has $s=2$. Both ends of its edge change by e before the next round, when it must see q. Across each round the site sign factors at the three residues are $(1,e,e)$. The pair products acquire factors $(e,e,1)$, precisely transporting the test as $s$ decreases by one. After three rounds every site's sign returns. No coupling or threshold is chosen.

## 4. Optional test using live wave angles

Compare historical mismatch with the current site phase difference, measured in sixths of a turn by $-2j-m_j$ at site j, where $m_j$ counts local advances. Each site advances once per round. A sender rotates just after its transfer. Only the two endpoints of an executed transfer enter its stress. A site with no outgoing transfer still advances at its mark. These assumptions go beyond frame assembly.

Write $h_j=-\chi_j\chi_{j-1}/2$ at the start of the round. The first sender in each chain acts before its relay, so it sees cosine $-1/2$ and $h_j=q$. This forces $q=\pm1/2$ and correspondingly $\kappa=4/3$ or $4$. These are **alternative tests** on the supplied coupling, with required firing sign product $-1$ or $+1$, respectively. The equations do not choose either one.

For the second sender the boundary value must be $h_j=e q$. Its edge was the first edge in the preceding round, and its endpoints acquired a combined factor e across that round. At the initial boundary the same conclusion follows by looking forward two rounds to its next use as first edge. The first exchange has now multiplied the relay sign by e. If the final receiver has not advanced yet, its mismatch with the relay has cosine $-1/2$ and the equation works. If it has advanced, cosine is $+1/2$. The effective signed product is then $-q$, incompatible with $q\ne0$.

Thus the order inside each three-mark chain must be **donor, relay, final receiver**, including the receiver's zero-debit mark. Exactly $\binom63=20$ of 720 orders survive per round, conditional on the sign, threshold and coupling checks. The boundary sign test agrees with §3, with $h_j$ in place of $d_j$. For each forced q and each threshold case the two possible initial sign vectors differ by global reversal. The actual state must supply one. These restrictions apply specifically to the live-angle comparison and do not invalidate the earlier 720-order balance calculation.

## 5. Why the scalar result does not settle identity

The averaging matrix at $\beta=1$ swaps the two numerical entries. If that matrix were applied **separately to each labeled share**, the eight original units at the donor and five at the recipient would exchange places. That gives the same signed difference of three but carries five units in reverse.

Under these componentwise swaps, the initial eight-unit packets move backward by two sites per round. The five-unit packets move forward by one. Relative to the advancing pattern each stays in its own residue. After 18 rounds, 16 initially high-site labels each have spatial winding $-6$ and the 20 others each have winding $+3$. Every label returns to its start. The mean winding is $-1$, yet none executes the required single backward circuit. On the indicated lift $-2j-n$ at completed rounds the phase degrees would be $+9$ and $-9$, also averaging $-1$. A half turn alone does not fix this lift.

One can instead debit only three units and retain the departures in [the previous strands](../source/strand_history.csv). The relay spends from the five original units present even though the earlier reception creates the triggering gap. This meets scalar balance. Determining which actual identities leave requires the native witness rule. QMO 65973–65975 distinguishes the value map from primitive-state probabilities.

[check_origin.py](check_origin.py) verifies the norm identity, pair interleavings, fixed-angle parity recurrence, live-angle order and sign counts, and the identity counterexample over all 18 recorded rounds.

