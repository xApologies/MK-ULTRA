# What would a re-resolution have to transmit to admit the resonant disturbance?

**Three tests at one update.** On a sufficiently narrow version of the outward region in the [resonance proof](../prior/resonance.md), every sufficiently small nonzero excursion has all three properties below.

- At least one of the two nominally weak contacts carries nonzero signed **modal** current. Its magnitude is bounded below by a positive multiple of the squared disturbance size.
- At least one signed strong current differs from its opposite at first order.
- On at least one of two opposite site pairs the residual of the modal storage and current balance differs between the sites. The difference is already first order in the disturbance size.

These facts hold on a short segment of the certified resonance curve. They separate three possible obstacles to a native realization. Exact closure of both weak links would exclude the disturbance under a direct transfer identification. Even with both weak contacts open, exact equality between opposite strong transfers would also exclude it under that identification. A correction to the modal accounts that is the same on opposite sites would fail even with every link open. The native source has yet to specify the correspondence, the activation thresholds on these links or the admission of the perturbation.

## 1. Which quantities would have to agree?

Use the undriven homogeneous D2 comparison and the moving frame in the resonance proof. Fix the two mean-free field slices and positive amplitude branch as the comparison domain, allowing their values to vary. Let $X$ be the real field in fixed units, $R=r/u$, $g_j=X_j-X_{j+1}$, $v=(X^+-X^-)/2$ and $K_j=R_j^2/3$. All sites and edges are labeled modulo six. At update n the moving index i designates laboratory address $n+i$ mod six. The two nominally weak edges have moving indices 1 and 4. An edge j goes from j to $j+1$.

The earlier symmetric split of r19 Gravity (2.7) gives, in the chosen field units squared,
$$
 E_i[n]=\tfrac12(X_i^+-X_i)^2+\tfrac14\sum_{e\ni i}K_e g_e g_e^+,
 \quad J_j[n]=\tfrac16 R_j^2 g_j(v_j+v_{j+1}),
 \quad G_j[n]=\tfrac16(R_j^2-(R_j^-)^2)g_j^-g_j.
$$
Use fixed laboratory labels for temporal differences. Multiplying the field update by v and differencing the two adjacent cross terms gives
$$
 S_i[n]=E_i[n]-E_i[n-1]+J_i[n]-J_{i-1}[n]=(G_{i-1}[n]+G_i[n])/2.
$$
This comparison and the edge allocation are explicit choices from the preceding bridge-energy work. Native continuity in r19 (32.193) has zero residual. If native site continuity and net oriented transfer are put in these same units, denote the respective differences from $E_i[n-1]$ and $J_j[n]$ by $d_i[n]$ and $p_j[n]$. Thus a necessary condition is
$$
 d_i[n+1]-d_i[n]+p_i[n]-p_{i-1}[n]=-S_i[n].
$$
These symbols measure discrepancies in a proposed identification. They add no source or physical force. A single common nonzero conversion of the modal account scales its residual by the same factor. If the two transfers at a weak link are both forbidden by (32.194), their net is zero. For a direct proportional identification that requires $J_j=0$. With a separate correction, the missing current has to be accounted for independently. A binary low label alone implies no such threshold condition.

## 2. The weak contacts in the growing family

Use $X=H/(u\sqrt I)$ in this section. Set $m=\sqrt{b/3}$ as in the prior proof. On one triple at the reference the present and preceding gaps in the current frame are $m(3,0,-3)$ and $m(0,3,-3)$ up to their common sign. Both the gap and endpoint velocity sum vanish on the weak edge. The first nonzero contribution to its current can be quadratic.

Let q, p be the odd and even position eigenvectors at $\mu,\eta$ with $\mu^2\eta=1$ and $\kappa_\mu,\kappa_\eta>0$ as in the resonance proof. Use the same adjugate columns. For a position vector Q of parity $s=\pm1$ and multiplier z, define
$$
 h(Q)=Q_{X,1}-Q_{X,2},\qquad
 w(Q,z,s)=\tfrac12[-z(Q_{X,0}+Q_{X,1})+z^{-1}(Q_{X,2}+s Q_{X,0})].
$$
These are the moving weak gap and endpoint velocity sum on the mode, since the forward and backward field variations in the current frame are $-z P_s Q_X$ and $-z^{-1}P_s^T Q_X$. The common sign of the laboratory field cancels in their product.

Write $T=V'''(U)[q,q,p]$ in the prior coordinates and put
$$
 \omega=\frac{i\bar T}{|T|}\sqrt{\frac{\kappa_\mu}{2\kappa_\eta}},\qquad
 h_1=h(q),\quad w_1=w(q,\mu,-1),\qquad
 h_2=\omega h(p),\quad w_2=\omega w(p,\eta,1).
$$
The ratio $\omega$ follows from undoing the two amplitude normalizations in the prior proof at the center $B=L e^{-2i\theta}$ of its growing region. The factors of two from using both triples cancel. Absorb the linear rotation into $z=e^{i\theta}\mu^n$. After division by a common positive multiple of L, the two leading gaps and velocity sums are
$$
 H_\pm=\Re(h_2\bar z^2)\pm\Re(h_1z),\qquad
 V_\pm=\Re(w_2\bar z^2)\pm\Re(w_1z).
$$
The labels $\pm$ designate opposite edges. This uses one common phase z for the two resonant modes. Independent freely chosen mode phases would give a different test.

The [certificate](check_mode.py) obtains the following strict inequalities at the exact resonance by rational intervals. All four imaginary parts have magnitude below $1/10^6$.
$$
 \Re h_1<-7/10,\quad 6/10^4<\Re w_1<7/10^4,\quad
 1/100<\Re h_2<1/50,\quad 7/10^4<\Re w_2<8/10^4 .
$$
They hold also on a short segment of the curve by continuity. These are bounds on calculated eigenvector components. None is used in the equations of motion.

If $|\Re z|\ge1/10$, both $|H_\pm|$ exceed $1/25$, and at least one $|V_\pm|$ exceeds $1/20000$ by the odd contribution. Otherwise $|\Re \bar z^2|>49/50$. Now both $|V_\pm|$ exceed $1/2000$, and at least one $|H_\pm|$ exceeds $1/125$ by the even contribution. Hence
$$
 \max_\pm |H_\pm V_\pm|>1/500000 .
$$
For the full nonlinear cone the divided observations differ from these leading terms by $O(\delta)+O(L)$ uniformly in phase. The first error is due to the cone width and the second to the smooth coordinate change and higher terms. Both can be made small by first narrowing the cone and then shrinking the exit scale, as permitted by the prior growth proof. Positive weights remain bounded away from zero. This proves the claimed lower bound for the actual weak current on every step of this smaller escape family. It does not assert either failure of winding or unbounded field growth.

## 3. One local balance comparison detects the dangerous mode

Write $A,H,C$ for the linearized changes of $6G_j$ at indices 0, 1 and 2 on the odd eigenvector, divided by m in the present field convention. Direct differentiation gives
$$
 A=-3(1-x^2)\mu^{-1}h_1,\qquad H=-3(1-x^2)h_1,\qquad
 C=18m(q_{R,2}+\mu^{-1}q_{R,0}).
$$
Therefore the first two rows of the site residual, ignoring a common scalar, are $A-C$ and $A+H$. The opposite rows reverse sign. Even perturbations cancel upon subtraction. The certificate gives
$$
 \Im\big((A-C)\overline{(A+H)}\big)>1/100 .
$$
Thus the real and imaginary quadratures of this mode map invertibly into the two simultaneous site differences $S_0-S_3,S_1-S_4$ in the moving frame. For a unit phase the pair has norm bounded away from zero by compactness. The same cone narrowing as in §2 keeps this pair bounded below by a positive multiple of L. Global totals would lose the entire first-order odd contribution. Any actual native correspondence to this family must therefore supply a difference in the correction in §1 at opposite sites, already at first order.


**A more direct test on the four strong transfers.** The current differences on the two opposite strong pairs also separate the odd resonant plane even without any storage identification. Write $h_j=q_{X,j}-q_{X,j+1}$ with odd extension to the second half. Write $v_j$ for the j component of the field velocity variation $(-\mu P_-q_X+\bar\mu P_-^T q_X)/2$, again with odd extension. The two derivatives of $6J/m$ in the same units as above are
$$
 j_0=-9m q_{R,0}-\tfrac32 h_0+3(v_0+v_1),\qquad
 j_2=-9m q_{R,2}+\tfrac32 h_2-3(v_2+v_3).
$$
Here the indexed h values are spatial gaps on q, distinct from the harmonic labels in §2. The certificate gives $\Im(j_0\overline{j_2})>1/20$. Hence on the narrow growth cone at every small nonzero step, at least one signed current differs from its opposite by at least a positive multiple of L. A schedule can preserve the high and low classifications through that step. Matching the **magnitudes of the directed transfers** on opposite strong contacts requires more, and would exclude this family if the transfer is represented proportionally by J.

## 4. Six consecutive comparisons force exact symmetry

This stronger test applies to **all** nearby states at the resonance under study. Consider the two opposite pairs of residual observations in §3 over six consecutive cuts. If each pair agrees on every cut, all odd field and amplitude differences are zero on both time slices. The even state remains free. If the four specified site residuals themselves all vanish throughout those cuts, the entire state equals the reference locally.

To prove this, rescale to $X=H/h$ and use the current and preceding slices in their own moving frames. In either parity s let $L_s$ be the reduced derivative of the map at the wave. It is constructed by differentiating the prior map in these field units in the checker. Write $U_j,V_j$ for the variations in X and R and $U'_j,V'_j$ for those on the preceding moving slice. The derivative rows for $6G$ on the triple become
$$
 A=-3(1-x^2)(U'_1-U'_2),\quad H=-3(1-x^2)(U_1-U_2),\quad C=18(V_2-s V'_0).
$$
The two relevant rows of $12S$ are $N_s=(A+sC,A+H)^T$. The stack $N_s L_s^j$ for $0\le j<6$ in odd parity has rank 12. For $0\le j<5$ in even parity it has rank 10 after mean removal. The checker computes the square determinants and proves nonvanishing on the entire resonance bracket. The matrix entries are rational functions of x and y, so the same rank holds generically in this family.

In the full unforced nonlinear map, every even initial state has zero opposite differences by symmetry. The inverse function theorem with the even state as parameter now gives the odd state uniquely from the twelve differences nearby. In particular zero differences force the exact even branch. The five-step even test then proves the last assertion for vanishing site residuals. These statements use labeled comparisons, with no gluing of time endpoints.


**The same six-cut conclusion follows from strong currents alone.** In units $X=H/h$, use the two derivative rows of $6J_0,6J_2$ from §3 with m replaced by one and $v$ evaluated by the two-slice derivative. The same square stack tests give rank 12 on odd perturbations and 10 on even ones. Equality of each signed strong current with its opposite for six successive updates forces exact half-turn symmetry locally, even if their common values vary freely from one cut to the next and the weak readings are absent. With only one moving pair, either the two opposite donors at residue 0 or the two opposite relays at residue 2, twelve successive comparisons suffice by the corresponding single-row stacks. These lengths are sufficient bounds. If every observed strong current in the six-cut test also equals the known reference value, the even test leaves only the reference nearby under a fixed law and common scale.

The [finite record](../input/joint_history.csv) has sixteen consecutive interior cuts with all four strong currents equal to $-1/12$ after division of J in these units by the reference total 9. The program compares both the field-derived currents and the recorded directed transfers. They agree, as expected for the constructed reference. This verifies a comparison on that record. It does not establish that native transfer equals the modal current on perturbed trajectories, or that equality of opposite transfers is required at new events. Labels, equalities only after averaging, and individual share identities are separate questions.

## 5. A separate long-record test using only the weak gate

Even without any site-storage assumption, exact silence $J_1=J_4=0$ at each moving weak pair for **123 consecutive updates** forces the reference locally near this resonance. This sufficient length is an algebraic bound, not a minimum or a claim about the 18-cut archived data.

Suppose there were distinct states approaching the wave with this property. Normalize their initial differences to unit length and take a subsequence converging to a nonzero tangent. The leading weak current at each of the finitely many times is quadratic in that tangent as both factors in §2 vanish on the wave. Add the two opposite leading currents. Odd-even cross terms cancel. The remaining sequence is a sum of exponentials with frequencies equal to products of two multipliers in the same parity. There are at most $10\cdot11/2-5=50$ nonreciprocal even products and $12\cdot13/2-6=72$ nonreciprocal odd products, plus the common reciprocal product one. Thus 123 consecutive zeros force all distinct frequency coefficients to vanish by the Vandermonde determinant.

For each of the 22 eigenvalues z the product $z^2$ is isolated from every other product, as verified by the interval test in the checker. Its coefficient is a nonzero common factor times the square of the tangent's mode coefficient times $h(Q)w(Q,z,s)$. Neither observation vanishes on any eigenvector, since the individual stacks of the gap and velocity rows against successive powers of $L_s$ have full rank in both sectors. The checker verifies these four determinants as well. All modal coefficients of the tangent must vanish, contradicting its unit norm. The strict tests continue on a short resonance segment. No finite data from the archived record are extrapolated to 123 updates.

## 6. Sources and interpretation

- MK-ULTRA b64366b63976aba49dfb657ad3d87b3bd4ddfe14, ER–Time Shell REPORT.md lines 236–265 for D2, GR_QMO_API_CURRENT_CANONICAL.md lines 63307–63319 for its exploratory scope, 0002-Gravity.md lines 38–106 for the fixed-weight invariant and 0032-C17.md lines 2520–2602 for activation and continuity.
- The signed current and work use the conventions in the earlier return study, cycle/forecast.md §2, and bridge-energy study, balance/balance.md §2. The [basis checker](resonance_base.py) reproduces the earlier resonance certificate and exposes its calculated vectors.
- The determinant checks in §§4–5 use the exact rational section of the prior proof. For each determinant polynomial in y, the constant term after centering on the bracket exceeds in absolute value the sum of bounds for the other terms over that bracket. This certifies nonvanishing without evaluation at a rounded root.

These tests can reject a literal projection from D2 to native continuity. Rejection of a projection does not show that the native graph removes perturbations dynamically. Admission of any corrected correspondence requires its own source-defined storage, transport, ordering and physical identity through re-resolution.
