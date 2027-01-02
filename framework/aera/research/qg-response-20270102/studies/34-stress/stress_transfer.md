# From stress to a circulating field on the saved History

## What the native equation actually permits

The GR QMO at 53632–53706 and r19 (2.2–5) supply the homogeneous equation for an admitted mode. In particular r19 Gravity line 54 sets the native modal drive to zero. This does not eliminate source response through changes in the Laplacian itself. Let $D$ be the oriented difference $(D X)_j=X_j-X_{j+1}$, $X=H/h_{\rm ref}$ and $w_j=W_{j,j+1}/u^2$. On the six-site record, $c_A^2 u^2=1/3$. Differentiating the wave law, with this normalization and clock fixed, gives
$$
\delta X_{n+1}-2\delta X_n+\delta X_{n-1}
+\tfrac13 D^T\operatorname{diag}(w_n)D\delta X_n
=F_n,\qquad F_n=-\tfrac13 D^T\operatorname{diag}(DX_n)\delta w_n.
$$
$F_n$ denotes the term obtained by varying the weights. No external force was added to the native equation. If both initial fields vanish, weight changes alone leave the homogeneous classical field zero for all time. This follows by induction even for a changing graph. A populated History changes the question. A vanishing quantum mean also need not imply a vanishing operator or covariance.

For the mixed matter experiment in [the joint test](joint_test.md), this is the direct weight derivative when the lower-order variations vanish. If the first matter variations already alter the graph or wave, add the two terms $-\delta_1 L\,\delta_2 X/3-\delta_2 L\,\delta_1 X/3$ with the dimensionless Laplacian and any changing normalization or context. For the single stress impulse below only first order is needed.

## 1. The exact accessible directions at one cut

Use the [record](input/joint_history.csv), indexed modulo six. The two central sites $j=n\bmod 3$ have $X_j=2(-1)^n$, with both neighbors at $-(-1)^n$. Four links have nonzero gap and two have zero gap. The four nonzero incidence columns are independent. Their range is precisely the set of signals with zero sum on each of the two disconnected three-site stars. Therefore the full weight derivative has rank four, with no instantaneous sensitivity to the two low links.

Restrict first to equal perturbations on opposite copies. Call $\ell,r$ the normalized weight variations on the left and right links of each center. In center, right, left order on each triple,
$$
F_n=(-1)^n(-\ell-r,\ r,\ \ell).
$$
Let $e_+$ repeat $(2,-1,-1)/\sqrt{12}$ twice, and $e_\times$ repeat $(0,-1,1)/2$ twice, in this order. These are orthonormal **site contrasts**. Their subscripts refer to a possible match, not a physical identification. Then
$$
\binom{e_+^T F_n}{e_\times^T F_n}
=(-1)^n M\binom{\ell}{r},\qquad
M=\begin{pmatrix}-\sqrt3&-\sqrt3\\1&-1\end{pmatrix}.
$$
Thus the sum of the two link changes and their difference reach separate orthogonal directions. Equal changes kill the difference. Opposite changes kill the sum. Given a required instantaneous site variation on this plane the two high-link changes are uniquely recoverable. The two low-link changes remain free at that cut. The result is true at all 18 cuts. It gives the range of the differential, without claiming that the actual activation law can produce every input in that range.

## 2. What the r19 metric variation does to the source

Test an explicit geometric identification, inherited from the phase diagnostic of Study 33. It is conditional on taking the recorded phase directions as the transverse projections of the six channel covectors, with equal length, fixed under the small variation. Use one symmetric pair $W_{j,j+1}=W_{j+1,j}$ per link, with no other responding metric terms in this test. This is the many-channel readout (2.16), not the four-channel inverse. Write $\lambda$ for the existing gain times the squared common transverse length in these units. It is held symbolic and never assigned a physical value. If the columns are not so realized, use the actual covectors and derivative (1.334).

With the recorded integer $Z_{n,j}$ in sixths of a turn, write $\psi_j=\pi Z_{n,j}/3$. In the unit Frobenius TT basis, differentiating the symmetric pair gives a vector $b_{n,j}$ with
$$
b_{n,j}^{+}+i b_{n,j}^{\times}
=\sqrt2\,\lambda e^{i(\psi_j+\psi_{j+1})}.
$$
The stress contribution to the action is $h:T/2$. The two rows of the **force conjugate to the weights** on the left and right links, divided by $\lambda$, are
$$
U=\frac{1}{2\sqrt2}\begin{pmatrix}-1&\sqrt3\\-1&-\sqrt3\end{pmatrix}.
$$
This follows from $Z_{n,j}=-n-2j\bmod 6$. The central phase at $j=n\bmod3$ is $-n\pi$ up to full turns. The adjacent phases differ from it by $\pm2\pi/3$. The two tensor patterns have exactly the relative components required by the two site contrasts:
$$
\boxed{M U=\sqrt{3/2}\,I_2.}
$$
No relative gain was chosen. This is a match between geometries. The first map produces a **force** and the second consumes a **change of weight**. They cannot be composed as a law of motion merely because their product is scalar. A physical unit conversion, causal evolution and the native choice of responding links must be supplied. We can test the existing D2 comparison for precisely this missing step.

## 3. Causal test with the existing signed D2 action

Use only the D1–D2 signed comparison, uniform inertia $I$, $W_j=r_j^2$, with the graph configuration and signs from Study 18. Here $r_j$ is a signed bridge amplitude, distinct from the right-link variation used above. Impose the metric coupling already specified in r19 as a **test interaction** $-h^T J/2$ in the Hamiltonian for an integrated stress impulse $J$ at cut $n$. This assumes the matter input, metric and native action are already in matched units. It is not an installed microscopic coupling. This calculation tests an impulse. The source experiment uses a continuously acting wave, so the time conversion requires a separate check.

Hold the initial variations zero. A momentum kick, followed by the existing drift, gives
$$
\delta p_{r,j}=r_{n,j}b_{n,j}^T J,\quad
\delta r_{n+1,j}=\delta p_{r,j}/I,\quad
\delta w_{n+1,j}=\frac{2r_{n+1,j}r_{n,j}}{Iu^2}b_{n,j}^T J .
$$
The wave field itself is unchanged at $n+1$ in this bridge-only experiment. Its first change occurs at $n+2$ through $F_{n+1}$. The relevant pair of links is now centered at $n+1$. Its left link was strong on both cuts, while its right link was weak and becomes strong. Hence the successive products in units of $u^2$ are $1,x$, with $0<x<1$. The phase of all link vectors turns by $-2\pi/3$ in one step. Use $J'=\mathcal R(-2\pi/3)J$ to express the earlier input in the corresponding basis at this later cut. Then
$$
\binom{e_+^T\delta X_{n+2}}{e_\times^T\delta X_{n+2}}
=(-1)^{n+1}\frac{4\lambda}{I}\sqrt{3/2}\,
\underbrace{M\begin{pmatrix}1&0\\0&x\end{pmatrix}M^{-1}}_{L(x)}
J',
$$
where the site basis is the one for cut $n+1$. In particular
$$
L(x)=\frac12\begin{pmatrix}
1+x&-\sqrt3(1-x)\\
-(1-x)/\sqrt3&1+x
\end{pmatrix},\qquad
\det L=x,\quad
\operatorname{tr}(L^T L)-2\det L=\tfrac43(1-x)^2 .
$$

**Result.** Both input directions survive for nonzero gain, yet the two singular values differ at every nonuniform strength. Their squared difference is $4(1-x)^2/3$ after the displayed common normalization. Orthogonal frame transport cannot remove it. The archived record supplies 17 adjacent weight pairs and 16 complete two-step field windows. The test recomputes the transfer from each pair. It does not interpret the table as a measurement of the applied impulses.

The immediate metric response also follows by projecting $\delta W$ at $n+1$. Dividing by $4u^2\lambda^2/I$ gives singular values $2+x$ and $3x$, the direct diagnostic of Study 33. Thus two input directions can reach the site field while their first metric responses are unequal. The site-field transfer calculated here is distinct from the metric response. Neither number is a fitted coupling or a universal prediction for strain in a detector.

## 4. The unresolved native derivative

For a fixed base strength and interior unclipped activation, the earlier activation studies test the derivative of $(1-a)\Gamma^+-a\Gamma^-+\mathcal R$ at fixed prior activation $a$, with opening, closing and neighbor terms evaluated before the update. Include the base-weight derivative and inherited-state terms when they vary. At a gate or clipping boundary use admitted one-sided alternatives. Evaluate those **actual** left and right changes under each of the two signed stress variations in [source.md](source.md), including transport and timing. Their sum and difference in §1 test rank before any assumed equal-gain requirement. The projected stocks and the angular labels do not provide this derivative on their own. A separate channel for the metric or state can also change the joint test.

This separates a causal mechanism present in the comparison from the missing physical identification. It does not promote the D2 action, the site contrasts or the angle assignment to an established microscopic law.
