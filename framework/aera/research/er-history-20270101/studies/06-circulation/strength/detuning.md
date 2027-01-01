# A small residual mismatch can end persistent mean circulation

**Sharp condition.** On the fixed six-site ring in [the conversion test](../helreview/six.md), restrict to zero-mean real waves equal at opposite sites. Keep the final three positive bond strengths $A,B,C$ repeated twice, including the common squared graph speed in their units. For the unforced recurrence in r19 (1.46–53), (2.2–7), QMO 53635–53683, a bounded trajectory has a nonzero long-time mean signed modal current precisely when the three strengths agree, the occupied doublet lies inside the oscillatory band and its two consecutive slices span the mean-zero plane. For unequal strengths a long initial run of one winding sign is possible. It is insufficient evidence of persistence.

## 1. Reduction, spectrum and sign

Index bonds in cyclic order 01,12,20 on the three-site quotient. The opposite-site condition reduces the six equations exactly to this triangle, with no factor of two at a vertex. The mean-zero plane is invariant. The two nonconstant eigenvalues of its Laplacian are
$$
 \lambda_\pm=S\pm\Delta,\quad S=A+B+C,\qquad
 \Delta^2=\tfrac12[(A-B)^2+(B-C)^2+(C-A)^2].
$$
Indeed the trace is $2S$ and the sum of the three principal second minors is $3(AB+BC+CA)$. Both eigenvalues are positive. Equality requires $A=B=C$.

Use orthonormal eigenvectors $u,v$ on this plane ordered by increasing eigenvalue, oriented by $u\times v=\mathbf1/\sqrt3$. Write $H[n]=x_n u+y_n v$. The two coordinates satisfy $x_{n+1}=(2-\lambda_-)x_n-x_{n-1}$ and its plus counterpart for $y$. Let $D_n=x_ny_{n+1}-y_nx_{n+1}$. Every consecutive vertex determinant in the orientation 01,12,20 equals $\Omega_n=D_n/\sqrt3$, matching the notation in the conversion test. Substitution gives the exact drift
$$
 D_n-D_{n-1}=-2\Delta x_n y_n .
$$
When nonzero, the three pairs $(H_j[n],H_j[n+1])$ form a triangle centered at the origin. With straight interpolation its signed winding on the six-site path is $2\operatorname{sgn}D_n$. At zero determinant the triangle is degenerate and that test cannot assign a winding.

## 2. Current, beating and a finite-window bound

Write $k=(A,B,C)$, $R=\sum_{j=0}^2 k_j^{-1}$ and $V_j=(H_j[n+1]-H_j[n-1])/2$. Use the symmetric modal current $J_j[n]=k_j(H_j-H_{j+1})(V_j+V_{j+1})/2$ from the prior energy-gradient supplement. Indices in this section are cyclic modulo three. Its resistance-weighted spatial average is
$$
 F_n=\frac1R\sum_j J_j[n]/k_j
 =\frac{\sqrt3}{4R}(D_n+D_{n-1})
 =\frac{\sqrt3}{2R}(x_n V_y-y_n V_x).
$$
The local diagonal terms telescope. Each remaining neighboring determinant with the centered velocity is the average of its two adjacent determinants. $F_n$ summarizes the edge currents.

Assume first $0<\lambda_-\le\lambda_+<4$. Write $x_n=X\cos\theta_n$, $y_n=Y\cos\phi_n$, $\theta_n=\omega_- n+\alpha$, $\phi_n=\omega_+ n+\beta$, $X,Y\ge0$, $\cos\omega_\pm=1-\lambda_\pm/2$ with $0<\omega_\pm<\pi$. For $s_\pm=\sin\omega_\pm$,
$$
 x_n V_y-y_n V_x=\tfrac{XY}2[(s_-+s_+)\sin(\theta_n-\phi_n)+(s_- -s_+)\sin(\theta_n+\phi_n)] .
$$
For a split pair set $\delta=\omega_+-\omega_->0$, $\sigma=\omega_++\omega_-<2\pi$, and $g_N(t)=|\sin(Nt/2)|/(N|\sin(t/2)|)$. A geometric series bounds the mean of either sine over any $N$ consecutive updates by $g_N$ at that frequency. Thus
$$
 |\overline F_N|\le\frac{\sqrt3 XY}{4R}[(s_-+s_+)g_N(\delta)+|s_--s_+|g_N(\sigma)].
$$
For an individual edge, add at most $B_E/N$ to this bound. Here $B_E$ is the largest absolute change between the two endpoints of the averaging window in any one site's symmetric modal energy
$$
 E_{j,n}=\tfrac12(H_j[n+1]-H_j[n])^2+
 \tfrac14\sum_{i\sim j} k_{ij}(H_j[n]-H_i[n])(H_j[n+1]-H_i[n+1]).
$$
In fact $J_{j-1}[n]-J_j[n]=E_{j,n}-E_{j,n-1}$ by the unforced update. Any pair of triangle edges is consecutive, so their averages differ by at most $B_E/N$. The weighted mean lies between the smallest and largest of them. Bounded motion keeps $B_E$ bounded.

For a split pair both terms vanish in the long-window limit. The slow difference term can require many periods to average away. Exactly $2\sin(\sigma/2)\sin(\delta/2)=\Delta$. Conversely, for equality $A=B=C=U$ one has $D_n=D_0$, $F_n=U\Omega_0/2$ and every time-mean edge current equals this number. The equal-frequency value $D_0=XY\sin\omega\sin(\alpha-\beta)$ is nonzero precisely for the two independent slices stated above.

At $\lambda=4$ boundedness excludes the linearly growing alternating solution. The remaining alternating solution has zero centered velocity. A distinct oscillatory partner gives only vanishing mean products by the same geometric sum, and two such alternating coordinates have zero determinant. Above the band, boundedness at positive depths requires the decaying root only. Every current term involving this coordinate tends to zero. A single remaining bounded coordinate yields zero mean current because its displacement times its centered velocity sums to endpoint terms. This accounts for the band restrictions in the opening statement.

## 3. How a winding can look persistent

For a split pair inside the band, $|D_n-D_m|\le2\Delta XY|n-m|$. An initially nonzero sign therefore survives at least while $2\Delta XY|n-m|<|D_m|$. For any fixed finite window a sufficiently small nonzero split around an interior uniform case with nonzero initial determinant passes that sign test, by continuity and bounded amplitudes. Nevertheless its infinite-time signed mean current is zero.

If both modes are occupied, $D_n$ must take both signs arbitrarily late. Its sine and cosine expansion contains only the nonzero sum and difference frequencies modulo $2\pi$, so its time mean is zero. It is not identically zero. Otherwise the drift identity forces $x_n y_n=0$ at every step. A nontrivial scalar solution cannot have two successive zeros, so the two coordinates would have to alternate zeros, forcing both eigenvalues to equal 2. This contradicts splitting. After combining coincident frequencies the mean of $D_n^2$ is the sum of squared moduli of its nonzero complex expansion coefficients, by geometric summation. That positive value precludes either eventual sign because $D_n^2\le(\sup|D|)|D_n|$.

This concerns the ideal fixed, unforced, half-turn-even sector. Reliable persistence needs an independent reason for equal final strengths or another persistent mechanism. A short run with nonzero polygon winding, a winding of a structural Helicon and physical spin are three different tests. No parameter here is chosen for stability.

## 4. A common changing strength can preserve circulation

Keep all three strengths equal to a common $U_n\ge0$ that may change with depth. The coherent breathing comparison D4 in the expanded QMO checkpoint MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md §7.2 can have this form on a uniform reference ring. D4 is a proposed extension, outside the adopted core. This result does not assume its nonlinear equation selects or stabilizes a particular history.

Write $X_n=(x_n,y_n)$ for orthonormal coordinates on the same plane, $\eta_n=3U_n$, and $d_n=X_{n+1}-X_n$. The recurrence $d_n-d_{n-1}=-\eta_n X_n$ preserves $D=\det(X_n,X_{n+1})$. The ordinary spatial mean of the symmetric current is $J_{\rm loop}[n]=U_n\Omega/2$, $\Omega=D/\sqrt3$. This includes an instant of zero strength by direct substitution in the currents. At such an instant the geometric polygon alone does not represent an open physical path.

**Bound.** Suppose $D\ne0$ and all relevant slices obey $\|X_n\|\le M$. Put $p_n=\|X_n\|\,\|X_{n+1}\|$. Then
$$
 \|d_n\|^2\ge2(p_n-\sqrt{p_n^2-D^2})\ge2 M^2(1-\sqrt{1-D^2/M^4}).
$$
The first inequality uses the two-dimensional determinant identity and the arithmetic-geometric mean. The second uses $p_n\le M^2$ and $p-\sqrt{p^2-D^2}=D^2/(p+\sqrt{p^2-D^2})$. Sum the recurrence against $X_n$ for $n=m,\dots,m+N-1$. Index shifting gives
$$
 \sum_n\eta_n\|X_n\|^2=\sum_n\|d_n\|^2+
 X_m\cdot d_{m-1}-X_{m+N}\cdot d_{m+N-1}.
$$
The boundary magnitude is at most $4M^2$. Since $\eta_n\ge0$ this yields
$$
 \overline\eta_N\ge 2(1-\sqrt{1-D^2/M^4})-4/N,
 \qquad
 \boxed{\liminf_{N\to\infty}|\overline{J_{\rm loop}}_N|
 \ge \frac{|\Omega|}{3}(1-\sqrt{1-D^2/M^4})>0.}
$$
There is no assumption that the mean strength has a limit. The long-window bound is sharp for a circular solution of radius $M$ with constant positive phase advance at most $\pi/2$, for which $D=M^2\sin\omega$ and $\eta=2(1-\cos\omega)$. Sharpness concerns the scalar recurrence, without claiming this solution is selected by D4. A fixed nonzero determinant alone does not imply bounded motion. Common strength also cannot create circulation from zero in this sector. This bound concerns the spatially averaged current. With changing graph work, individual time-mean currents need not obey the same bound.

Run `python3 -I -B check_detuning.py`.
