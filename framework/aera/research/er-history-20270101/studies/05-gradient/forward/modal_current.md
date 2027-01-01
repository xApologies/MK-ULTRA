# What crosses an ER edge when a Helicon wave passes?

**Result.** The admitted modal equation gives an exact signed transfer per update. It uses an amplitude difference and the motion of the endpoints. A scalar downhill energy rule can describe relaxation, but it cannot reproduce this transfer for every wave. The distinction persists when all quantities are symbolic.

## 1. Source and scope

- Genesis, Chat 00, messages 0143, 0198 and 0206. Neighboring beads can connect, the local degrees of freedom can carry more than a scalar, and transfer across a gradient is the proposed smoothing mechanism.
- QMO, `GR_QMO_API_CURRENT_CANONICAL.md` lines 53635–53683, and r19, (2.2–7). These supply the fixed-graph inertial recurrence of an **already admitted** gravitational Helicon component, its dispersion and its quadratic invariant. The expanded QMO checkpoint `MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md` lines 32–82 gives the same branch as N1–N5. The zero-drive recurrence is the source law.
- r19, (2.269–271), (4.108–114), (32.50) and (32.65). Site balance, a scalar gradient schema, directed exchange and storage are distinct. QMO lines 66199–66239 and (N.7b) transport continuity. They do not identify that field with the following invariant or with shell energy density.

All calculations here concern finite symmetric nonnegative weights on fixed site labels and real amplitudes. We retain integer depth, with no assigned seconds, meters or energy unit. A supplied sequence of weights and an external drive are conditional extensions for testing a proposed History. This calculation does not choose either.

## 2. An exact local balance on changing contacts

Write $H=H_n$, $H^\pm=H_{n\pm1}$, $v=(H^+-H^-)/2$, $D_{ij}H=H_i-H_j$ and $K^n_{ij}=c_A^2 W^n_{ij}$, using the source GraphSpeed $c_A$. Set $L_n=\operatorname{diag}(K^n\mathbf1)-K^n$. The equation at the central update is

$$H^+-2H+H^-=F_n-L_n H.$$

Use the current graph on the outgoing interval. Divide each pair contribution to StepInv equally between its two endpoints, the unique split independent of the field and symmetric under endpoint exchange. This defines a local bookkeeping convention. With $F_n=0$ and fixed weights it sums to (2.7). Define an outgoing current and a graph-change term by

$$
\begin{aligned}
E_{i,n}&=\tfrac12(H_i^+-H_i)^2
  +\tfrac14\sum_j K^n_{ij}(D_{ij}H)(D_{ij}H^+),\\
J^n_{i\to j}&=\tfrac12 K^n_{ij}(D_{ij}H)(v_i+v_j),\\
R_{i,n}&=\tfrac14\sum_j(K^n_{ij}-K^{n-1}_{ij})(D_{ij}H^-)(D_{ij}H).
\end{aligned}
$$

Then $J^n_{i\to j}=-J^n_{j\to i}$ and

$$
\boxed{E_{i,n}-E_{i,n-1}+\sum_j J^n_{i\to j}=v_i F_{i,n}+R_{i,n}.}
$$

**Proof.** The kinetic difference is $v_i(F_{i,n}-(L_n H)_i)$. First use $K^n$ in both potential terms. Their difference is $\tfrac12\sum_j K^n_{ij}(D_{ij}H)(v_i-v_j)$. Restoring the actual previous weights adds $R_{i,n}$. Adding both differences gives the formula. This is the flux obtained directly from the edge forces and the symmetric split. Conservation by itself allows adding divergence-free circulations and cannot establish the physical choice of local readout.

Summing over a region leaves only outward crossing currents. Summing over all sites gives graph work

$$
\sum_i R_{i,n}=\tfrac12(H^-)^T(L_n-L_{n-1})H.
$$

A closed changing graph can therefore change the wave invariant. Universal zero graph work for arbitrary incoming pairs requires $L_n=L_{n-1}$ by the bilinear identity, so every off-diagonal weight agrees. On a common wave subspace it suffices that the two Laplacians act identically there. Even a changed graph can pass that restricted test. A single trajectory can also have zero work by cancellation. No term here implies where the compensating energy is stored in the coupled system.

The local records need not be positive. On one isolated edge of strength $0<K<2$, admissible neighboring slices $(0,r)$ and $(0,-r)$ give $E_{1,n}=-Kr^2/4$ at the first site. Any neighboring slices admit a predecessor from the unforced recurrence. The total invariant is nonnegative on the stable band, but substitution of this $E_i$ into a logarithmic density law fails in general.

### A local nonnegative allocation on a controlled domain

There is a useful alternative that retains the same global invariant. Put $d=H^+-H$, $m=(H^++H)/2$ and $\delta_i=\sum_{j\ne i}K^n_{ij}$. Omit self-edges. Regroup the squared terms of (2.7) as

$$
E'_{i,n}=\left(\tfrac12-\tfrac14\delta_i\right)d_i^2+
\sum_{j\ne i} K^n_{ij}\left[\tfrac14(D_{ij}m)^2+\tfrac1{16}(d_i+d_j)^2\right].
$$

This is nonnegative at each site when every $\delta_i\le 2$. This bound suffices for local nonnegativity and implies the non-strict spectral bound of four. An oscillatory mode still needs the strict band condition. Expand the squares to obtain
$E'_{i,n}=E_{i,n}+\sum_j B^n_{ij}$ with $B^n_{ij}=K^n_{ij}(d_j^2-d_i^2)/8$ antisymmetric. Thus the same local balance holds, with the same drive and graph work, for

$$J'^n_{i\to j}=J^n_{i\to j}-(B^n_{ij}-B^{n-1}_{ij}).$$

On changing graphs this alternative current can retain a term from a just-closed edge. It is then an accounting identity, not transfer on that inactive edge. To impose active support, keep the original current and include the change in the local allocation as an explicit storage correction. A bounded redistribution leaves the long-run mean current unchanged by telescoping. The new assignment can vanish, has no fixed physical units and still needs an independent identification with a measured density. It provides a local test of that identification on the positive subset.

## 3. Which waves can carry a sustained current?

On a fixed unforced graph take

$$H_i[n]=\operatorname{Re}(z_i e^{-i\omega n}),\qquad
Lz=(2-2\cos\omega)z,\qquad 0<\omega<\pi.$$

Write a bar for the long-run mean over updates. The average of $e^{-2i\omega n}$ vanishes on this open band. Using $v_i=\operatorname{Re}(-i\sin\omega\,z_i e^{-i\omega n})$ gives

$$
\begin{aligned}
\overline J_{i\to j}
 &=\tfrac12 K_{ij}\sin\omega\ \operatorname{Im}(\bar z_i z_j),\\
\overline E_i
 &=\tfrac12(1-\cos\omega)|z_i|^2
   +\tfrac18\cos\omega\sum_j K_{ij}|z_i-z_j|^2 .
\end{aligned}
$$

Here $\bar z_i$ means complex conjugation. Conjugating the whole mode preserves each mean site record and reverses all mean currents. In fact time reversal of any unforced solution preserves $H$ and the centered record $(E_{i,n}+E_{i,n-1})/2$ at the reversal slice, while reversing the instantaneous $J$.

The eigenvalue equation implies $\sum_j\overline J_{i\to j}=0$ at every site. A cut with a single crossing edge has zero mean flux through that edge. Nonzero stationary currents require loops. In graph terminology a cut edge has a specific connectivity property that an ER contact need not have.

**Exact criterion.** If arbitrary quadratures inside the real eigenspace are admitted, a positive edge can carry nonzero mean current at this frequency precisely when restricting that eigenspace to its two endpoints has rank two. Indeed for $z=x+iy$, the imaginary part is $x_i y_j-y_i x_j$. This is the determinant of the two endpoint evaluations. A simple eigenvalue cannot carry such a mean. Degeneracy alone does not ensure the determinant on any particular edge. The test compares phases at the same update depth. Multiplying $z$ by a common unit complex number preserves the result.

## 4. A direct test without a fitted strength

Take a periodic nearest-neighbor ring with common $K>0$, lattice phase $k=2\pi m/N$ in $(0,\pi)$ and a mode on the open band. The amplitude $A\ne0$ is initial data. Set

$$H_\ell[n]=A\cos(k\ell-\omega n),\qquad
1-\cos\omega=K(1-\cos k).$$

Angle addition gives

$$J^n_{\ell\to\ell+1}
=K A^2\sin k\sin\omega\,\sin^2(k\ell-\omega n+k/2).$$

All these oriented currents are nonnegative. For a four-site ring take the first nonconstant traveling harmonic $k=\pi/2$ with $0<K<1$ so every nonconstant mode lies in the open band. At depth zero each clockwise edge carries $K A^2\sin\omega/2>0$. This example also has $\delta_i=2K<2$. At depth zero the four-component displacement and centered velocity are proportional to $(1,0,-1,0)$ and $(0,1,0,-1)$ respectively. The incoming and outgoing squared increments then coincide site by site, so the nonnegative allocation has exactly the same currents. A law $J_{ij}=\gamma_{ij}(u_i-u_j)$ with finite nonnegative conductances would require strict decrease all the way around the ring, which is impossible. This disproves such an instantaneous identification for this symmetric modal current, even allowing arbitrary state-dependent potentials and conductances. It leaves the source's separate scalar relaxation law intact.

The general ring has uniform $\overline E=A^2\sin^2\omega/2$ and $\overline J=K A^2\sin k\sin\omega/2$. Hence

$$
\boxed{\frac{\overline J}{\overline E}
=\frac{K\sin k}{\sin\omega}
=\frac{\tan(\omega/2)}{\tan(k/2)}
=\frac{d\omega}{dk}.}
$$

The middle equality eliminates the strength by dispersion. The last derivative is of the continuous dispersion branch sampled by the finite ring. This ratio is in sites per update. It tests energy transport against wave propagation without a fitted amplitude, strength or speed. It does not supply a physical clock.

**Consequence for the Time Shell.** Preserve the incoming and outgoing amplitudes or their phase differences alongside any density and link record. Test the region balance including graph work before identifying transfer with smoothing. Zero net influx is compatible with a steady circulation. Neither the scalar potential alone nor an occupancy count distinguishes the two senses of travel. A common physical energy account would still have to specify the map to positive shell density, the compensating sector for graph work, and the admitted contact history. P1 and the conditional metric reconstruction are untouched.

Run `python3 -I -B check_modal_current.py` with SymPy. The symbolic identities check the stated hypotheses. They supply no new physical coefficients.
