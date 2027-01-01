# Where the remaining two-thirds can reside

**Result.** For the r19 modal action on the recorded orbit, the entire amount left when the sole member of a class departs is the site's two-slice kinetic term. The old incident edge contribution leaves, a new one arrives, and the signed difference of site amplitudes reverses. A class-resolved field can carry both angular inputs through this step. The scalar field recorded in the data does not by itself instantiate those inputs.

The inputs are the [saved sites](input/joint_history.csv) and [decision tables](input/decisions.csv). The [exact checker](checks/check_storage.py) works in modal units. Frozen r19 Gravity (2.2–7), lines 39–103, supplies the real graph recurrence, discrete action and fixed-weight invariant. GR QMO lines 53610–53683 begin with an admitted mode. Its ER–Time Shell checkpoint §7.1 D1–D2, lines 236–265, supplies a comparison with evolving bridges, explicitly outside the activated original physics under QMO lines 63307–63319. The continuity balance at r19 (32.193–194) does not identify the modal invariant with site continuity or History energy.

## 1. The field comparison has very little freedom

Let $p=j-n$ modulo three, $q_j(n)=(-1)^n(2,-1,-1)_p$ and $K_j=c_A^2r_j^2=(1,x^2,1)_p/3$ on the edge from j to $j+1$, where $0<x<1$. The six-site orbit has $H=hq$, with $h>0$. Assume, for the angular comparison only, three real amplitudes in aligned frames, independent additive copies of the modal action weighted by $1/3$, and one common D2 bridge response to their mean squared gap. This is the conditional energy hypothesis from the preceding ER feedback calculation. Hold the positive bridge trajectory, parameters and total modal invariant on that orbit fixed.

These premises **force** each field to have the form $H_{j,t}=A_t+q_j f_t$ with $\sum_t f_t^2=3h^2$. Here t is a transported class, $r_{\rm class}=t+n$ modulo three. To see this, subtract the bridge equations. On weak edges the mean of the squared gaps must be zero, so every gap is zero. All weights in the field equation can therefore be replaced by $1/3$ without changing that solution. For the six-cycle difference matrix D, put $M=2I-D^TD/3$, $B_0=[I\ 0]$, $B_1=[0\ I]$ and $B_{n+2}=MB_{n+1}-B_n$. Stack the two weak-edge rows of $DB_n$ at each update. The exact cumulative ranks over six slices are $2,4,6,7,8,9$. The three independent solutions constant, linear in n and q exhaust the null space. Strong edges fix the stated norm. A uniform drift $b_t n$ would increase the three-slot mean invariant by $\sum_t b_t^2$, since $\sum_j(q_j-q_j^-)=0$. Thus all drifts vanish. Spatial constants remain irrelevant to this calculation.

## 2. Identify the site variable and its next read

Suppress t and use a superscript minus or plus for the adjacent time. Differentiating the unweighted r19 (2.5) action for the previous step with respect to its final field gives the signed discrete momentum
$$
 \pi_j=H_j-H_j^-,\qquad
 \pi_j^+=\pi_j-\sum_{k\sim j} K_{jk}(H_j-H_k),\qquad
 H_j^+=H_j+\pi_j^+ .
$$
For the averaged action the canonical momentum of a slot is $\pi_j/3$. Below each slot is first calculated at unit action weight, then weighted once. These variables use native update depth. No physical momentum unit is asserted.

In the first form of (2.7) put $T_j=\pi_j^2/2$, $d_{jk}=H_j-H_k$ and $B_{jk}=K_{jk}^-d_{jk}^-d_{jk}/2$, the full incident bond term before the update. Use the symmetric allocation $E_j=T_j+\sum_{k\sim j}B_{jk}/2$. With $V_j=(\pi_j+\pi_j^+)/2$, the signed export is $J_{jk}=K_{jk}d_{jk}(V_j+V_k)/2$. Changing weights require care. Here $(K_{jk}-K_{jk}^-)d^-_{jk}d_{jk}=0$ on every edge. Taking the exact forward difference gives
$$
 \Delta T_j=-\sum_{k\sim j}K_{jk}d_{jk}V_j,\quad
 \Delta B_{jk}=K_{jk}d_{jk}(V_j-V_k),\quad
 \Delta E_j=-\sum_{k\sim j}J_{jk}.
$$
This check is orbit specific. A general variable-weight D2 step need not conserve (2.7).

In units of one nonzero slot's transfer $\epsilon_t=3f_t^2/4$ before the common factor $1/3$, the ledger is

| p | Site kinetic | Incoming bond halves | Sent left | Received from right | Retained before receipt |
|---|---:|---:|---:|---:|---:|
| 0 | 2/3 | 1 | 1 | 1 | 2/3 |
| 1 | 8/3 | 0 | 1 | 0 | 5/3 |
| 2 | 2/3 | 1 | 0 | 1 | 5/3 |

All entries with $f_t=0$ are zero in absolute units. The total over sites and averaged slots is $9h^2$. In the saved normalization a slot's crossing is $f_t^2/(36h^2)$, summing to $1/12$.

At $p=0$ the centered velocity vanishes, so each individual incident kinetic work vanishes. The left bond initially contributes one half of a bond worth two units and ends at zero. The right bond does the reverse. The entire retained $2/3$ is $T_j$, including for the class with no waiter. At that same site the momentum sequence obeys
$$
 \pi_j^+=-\pi_j,\qquad \pi_j^{++}=2\pi_j^+ .
$$
The next step uses the retained sign in the momentum recurrence. There is no extra term to add to the site balance. Treating the kinetic remainder as an additional store on top of the whole site energy would double-count it.

## 3. What can be decoded?

The incoming difference $q_j-q_j^-=(-1)^n(1,-2,1)_p$ never vanishes. For aligned fields the retained differences give
$$
 f_t=\frac{\pi_{j,t}}{q_j-q_j^-},\quad
 s=\frac13\sum_t f_t,\qquad
 \binom{a}{b}=\frac{C^Tf}{3},\qquad
 C_{t,:}=\sqrt2(\cos(2\pi t/3),\sin(2\pi t/3)).
$$
The independent variables here are angular amplitudes $a,b$ with $f=s\mathbf1+C(a,b)^T$ and $s^2+a^2+b^2=h^2$. The read requires either an aligned frame or the actual transfer of the indices before differencing. The scalar sum of kinetic terms is fixed on this sphere of amplitudes. The three indexed kinetic terms have differential of rank two at the positive scalar solution. Away from it, squares alone can lose signs. The actual scalar record provides one signed difference per site, without three independently varying slots. It cannot distinguish the proposed pair by this calculation.

There is also a phase-space limit. At fixed q and fixed constants, variations on this family have $(\delta H,\delta\pi)=(q\,\delta f,(q-q^-)\delta f)$. The canonical skew product between any two such variations is zero. Two independent polarization coordinates on a common waveform do not constitute a demonstration of two quantized oscillators.

## 4. Could shifting bond energy alone put the remainder on waiters?

No, under the recorded transfer support for each class. For any fraction $\alpha_{jk}$ of $B_{jk}$ assigned to j, with $\alpha_{jk}+\alpha_{kj}=1$, allow new fractions after each step. The pair current consistent with this allocation is
$$
 J^{\alpha}_{jk}=K_{jk}d_{jk} V_j-\Delta(\alpha_{jk}B_{jk}).
$$
It is antisymmetric by the bond identity and zero on the weak edge. Any other current for the same site balances differs by a circulation constant around the six-cycle, fixed to zero by one blocked bond. At $p=0$ all of the old left share therefore leaves, whatever its fraction, and the held term is always $T_j$. If all class currents must themselves equal the symmetric currents, site offsets must be time-independent. Every site reaches $p=1$, when both old bond terms are zero, forcing all such offsets to vanish. The no-waiter obstruction survives all endpoint allocations with the same local kinetic term.

## 5. What scalar bookkeeping alone permits

Relax the local class kinetic identification. The following comparison keeps all aggregate site stocks, class currents, and global totals of each class, while shifting the local allocation of the static part of the kinetic term. It is a diagnostic of nonuniqueness. The r19 action does not authorize equating it to the kinetic energy of each class at that site.

Use units of $1/36$ of the total and $w_t=f_t^2/h^2$, so $\sum_t w_t=3$. At site j let $i=2-j$ modulo three be the missing waiting class at its peak. The modal assignment has stock $(1+\mathbf1_{p=1})w_t+2w_t/3$. Replace the last term by a time-independent $Q_{it}$ with
$$
 Q_{ii}=0,\quad \sum_t Q_{it}=2,\quad \sum_i Q_{it}=2w_t .
$$
These conditions enforce the empty waiting bin, site totals and class totals over the two opposite copies. The unique affine prescription equivariant under simultaneous permutations of class and missing-class names is
$$
 Q_{it}=1+\tfrac23(w_t-w_\ell)\quad(i\ne t,\ \ell\text{ the third index}).
$$
Indeed the row sum and exchange of the two allowed labels force $1+\lambda(w_t-w_\ell)$, then the column sums force $\lambda=2/3$. The prescription is nonnegative exactly when $\max w_t-\min w_t\le3/2$, including a neighborhood of the scalar case. At the scalar point it gives the recorded occurrence counts. Sending $w_t$ on every moving class leaves $Q_{it}$ at a peak and $w_t+Q_{it}$ elsewhere. Every positive remainder has a waiting occurrence available. This construction requires local redistribution of amounts between occupants, without passive individual energy conservation. It demonstrates why the scalar counts alone cannot specify how much angular energy is stored in the local field.

**Conclusion.** Within the additive field test, the existing two-slice action identifies the kinetic remainder and its next read. The independent admission of both angular inputs and the preservation of their signed field indices under actual re-resolution still require evidence. Neither an anonymous aggregate nor a redistribution of bookkeeping entries proves that physical assignment.
