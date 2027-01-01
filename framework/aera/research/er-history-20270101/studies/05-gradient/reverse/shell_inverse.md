# What an energy transfer would have to do to a Time Shell patch

**Result.** Within the short-time areal energy interpretation, genuine symmetric averaging of density fails to conserve shell energy on equivalent moving patches except at the degenerate exponent $\alpha=1$. A symmetric averaging of *energy per patch* admits an exact evolution of area. It predicts the linear propagation of shape without a choice of the shell exponent. The identification with a native energy is still conditional. P1 stays paused and the ER200 conditional metric reconstruction is unchanged.

## 1. Exactly which measure is moving?

- Chat 00, Genesis 0137, 0198 and 0206, links interior density, bead geometry and energy crossing bridges. Assistant 0142 §6 proposes short-time conservation of $\int \mu\,dS$. It is a separate *surface* branch. For a bulk density, one would need the actual volume measure or its reduction. A fixed reference weight has zero derivative. Neither can be substituted for a moving area in the proof below.
- Use r19 (4.24–25) on the same registered shell chart at both readings. For a uniform material patch let $A_i$ be physical area, proportional to $\sqrt{\det h_i}$ at fixed coordinate size. Let $\mu_i>0$ be its surface energy density *if* this is the historical density. Let $E_i$ denote its stored surface energy. Assume no unrecorded work, losses, creation, junction storage or bulk exchange. Equations (2.269–271), (32.50) and (32.65) give the directed balance. Equation (15.2) gives the sign for a fixed volume. Here conservation on changing cells is an explicit hypothesis. Count every transfer across a shared boundary once. No area law for a nonuniform patch follows by substituting its averages.
- QMO canonical lines 63620–63630 require independent calibration and typing of energy. The structural quantity with a containment volume there, the observer density in (6.87), the directional hidden density in (32.363), and the continuity in (32.193) come with different definitions. The Time Shell is a readout interface (§32.26). A material patch here is a historical realization to test.

Write $\alpha$ for the nonzero **area** exponent in (4.24), independent of the coupling in (4.26). With fixed reference data,

$$
 A_i=K_i\mu_i^{-\alpha},\quad E_i=A_i\mu_i=K_i\mu_i^{1-\alpha},\quad
 dE_i=(1-\alpha)A_i\,d\mu_i.
$$

$K_i$ abbreviates the fixed reference area times the corresponding reference density to power $\alpha$. All power laws can equivalently be taken in ratios. For $\alpha=1$, $E_i=K_i$ at every step. Nonzero **net** incoming energy would contradict that branch. For all other cases set

$$
 p=\frac{-\alpha}{1-\alpha},\quad b=1/p=1-1/\alpha,\qquad
 \frac{A_i^+}{A_i}=\left(\frac{E_i^+}{E_i}\right)^p.
$$

This holds for finite changes. It requires positive energies throughout.

## 2. Which identification with continuity survives?

Take the historically recovered simultaneous step in (N.7b–c), QMO lines 66199–66239, on a finite closed set. For symmetric affinity $a$ and the source coupling $\kappa$, let $T=I-\kappa L(a)$ where $(L(a)C)_i=\sum_j a_{ij}(C_i-C_j)$. The source averaging bound $0\le\kappa\sum_{j\ne i}a_{ij}\le1$ with nonnegative off-diagonal transfer makes $T$ doubly stochastic. It may change at each step. Application to (32.193–194) requires the same sites, the correct direction convention and an active permitted edge for each transfer. An activation, past affinity and metric weight are separate records. The signed transfer into $i$ from $j$ in (N.7b) contributes once. Do not insert both antisymmetric copies into the incoming-minus-outgoing convention.

**Density identification.** Suppose $K_i=K$ and $C$ is proportional to $\mu$. A genuine mixing row averages at least two unequal values with positive weights. The function $x^{1-\alpha}$ has second derivative $-\alpha(1-\alpha)x^{-1-\alpha}$. Row-wise strict Jensen at that row, followed by summing columns, increases $\sum E_i$ for $0<\alpha<1$ and decreases it for $\alpha<0$ or $\alpha>1$. This contradicts conservation. Permutations or mixing only equal entries evade that test. At $\alpha=1$ a density change can occur without changing stored energy.

**Why an extensive reading is special.** Assume a common continuous local conversion $E=f(C)$ on an interval. As a conditional comparison, suppose for every incoming pair $x,y$ the isolated symmetric mix with one fixed fraction $0<t<1$ preserves $f(x)+f(y)$. The two new values are $(1-t)x+ty$ and $tx+(1-t)y$. Iterating this functional identity multiplies the difference by $1-2t$ each time while fixing the sum. Continuity in the limit gives $f(x)+f(y)=2f((x+y)/2)$. Repeated bisection and continuity give an affine function. This proof uses availability of those pair comparisons. A single recorded trajectory cannot establish it. A common offset cancels from differences and requires an independent zero to fix.

**Energy identification.** For any such affine conversion, $E^+=TE$ since $T\mathbf 1=\mathbf 1$. Therefore

$$
 A_i^+= A_i\left[1+\kappa\sum_j a_{ij}\left(E_j/E_i-1\right)\right]^p.
$$

For equivalent patches, $\alpha<1$ makes $E$ increase with $\mu$, so this update sends energy down the incoming density gradient. For $\alpha>1$ it sends energy uphill. For $0<\alpha<1$, $p<0$, and strict convexity of $E^p$ implies that genuine mixing shrinks total area. For $\alpha<0$, $0<p<1$ and total area grows. These finite-step statements require no infinitesimal update. They do not prove convergence of an arbitrary switching schedule.

## 3. Tests from end states, with no new fit

For each closed event window, record the actual ratios $r_i=A_i^+/A_i$ and independent incoming energies, which need only share one scale. Conservation gives

$$
 F(z)=\sum_i E_i(r_i^z-1),\qquad F(b)=0.
$$

$F(0)=0$ is the zero-net-transfer degeneracy of the area inversion. If any area changes, $F''(z)=\sum_i E_i r_i^z(\log r_i)^2>0$, so at most one further root exists. A nonzero root requires area changes of both signs. If both signs occur the function tends to positive infinity at either end. A second root exists exactly when $\sum_i E_i\log r_i\ne0$ and its sign is opposite to that sum. Reject $b=1$ for finite $\alpha$. The same root must work on every independent window. This criterion tests consistency, without licensing a fitted replacement law. In the inverse-size smoothing branch $0<\alpha<1$, incoming-energy-weighted mean log area change must be positive even though the unweighted sum of area changes under equivalent-patch mixing is negative.

**Continuous comparison only.** In the spirit of the schema in (4.108–109), suppose a differentiable time parameter and an outgoing signed current $J_{ij}=-J_{ji}$ satisfy $\dot E_i=-\sum_j J_{ij}$. Differentiating the area relation and pairing endpoints yields

$$
 \frac{d}{dt}\sum_i A_i=-\frac{\alpha}{1-\alpha}
 \sum_{i<j}\frac{J_{ij}(\mu_i-\mu_j)}{\mu_i\mu_j}.
$$

This holds even with unequal fixed $K_i$. If each transfer is downhill and zero at equal density, the density maximum cannot increase and minimum cannot decrease for $\alpha<1$. The bounds reverse for $\alpha>1$. Edge turnover alone does not guarantee strict relaxation. A discrete step cannot use this derivative as a finite difference.

## 4. An observable second-order test of the angular model

Use only the angular metric $r^2d\Omega^2$ of the historical assistant's 1824 §F.2. Assume its angular area elements represent the matched shell cells above. Compare with a **fixed** uniform sphere of the same total energy and the same constitutive reference per solid angle. This comparison does not identify the throat's moving background radius with that reference or add a radial graph slope term. Write $q=r/r_{\rm ref}-1$, $\langle\cdot\rangle=\int_{S^2}(\cdot)\,d\Omega/(4\pi)$. Conservation now implies

$$
 \langle(1+q)^{2b}\rangle=1,\qquad
 \langle q\rangle=(1/\alpha-1/2)\langle q^2\rangle+O(\|q\|_\infty^3),\qquad
 \frac{A_{\rm tot}}{A_{\rm ref}}-1=\frac{2}{\alpha}\langle q^2\rangle+O(\|q\|_\infty^3).
$$

The first equation is exact. The others follow by binomial expansion at fixed $b\ne0$. For leading quadrupole $q_1(n)=n^TQn$, $Q$ symmetric trace-free, the isotropic fourth moment on the same sphere as the integral in (32.365) gives $\langle q_1^2\rangle=2\operatorname{tr}(Q^2)/15$. With only the in-plane entries $Q_{11}=-Q_{22}=u$, $Q_{12}=Q_{21}=v$, the leading total area excess is $8(u^2+v^2)/(15\alpha)$. Four equatorial samples do not determine a general $Q$ or higher harmonics.

On equivalent equal-solid-angle cells, let $e_i=E_i/\bar E-1$ with fixed mean energy. In the extensive branch $e^+=Te$ exactly. Since $q_i=(1+e_i)^{p/2}-1$, one obtains $q^+=Tq+O(\|q\|_\infty^2)$. The mixing rule for the **linear** radius contrast is independent of the shell exponent. If a supplied step acts as a scalar $\lambda$ on the leading shape pattern, its total area excess is multiplied by $\lambda^2$ to second order. On finite cells use the actual mean square. The continuum factor $2/15$ requires the full spherical average or a quadrature exact to degree four.

## 5. What the metric must reproduce

If a fixed tangent map $B_i$ pulls the readable metric back to this very patch $h_i=B_i^TgB_i$, the variation of (1.79) must satisfy

$$
 \tfrac12\operatorname{tr}\left(h_i^{-1}B_i^T\delta g B_i\right)=p\,\delta E_i/E_i.
$$

Use the full feedback response of (1.79) with an admitted drive. A varying tangent map contributes its own two product-rule terms. A pure transverse trace-free strain on this same screen has zero left side by (1.125–129). A nonzero energy change therefore needs another component or a change of the comparison map. An angular quadrupole of a scalar can coexist with zero local traceless shear. The historical angular metric is locally conformal. The type of MomentCorr in (32.366) supplies no automatic identification with this area test.

Run `python3 check_shell_inverse.py` with SymPy for algebraic checks. Strict Jensen, midpoint uniqueness and the domain conditions use the arguments above.

## 6. A discriminant for the interior-density reading

Genesis 0137 describes an interior. The surface calculation cannot establish the dimensionality of the energy measure. For comparison only, suppose the historical density variable refers instead to a uniform bulk density, and the whole bead stays a shape-similar sphere. Then $A=4\pi r^2$ and $V=4\pi r^3/3$ imply $V/V_0=(A/A_0)^{3/2}$. This is a test for similar whole beads. A local bump need not obey it.

Write $M$ for the measure carrying energy, $E=\mu M$. The tabulated values of $\gamma=d\log M/d\log A$ are determined by each comparison geometry.

| Hypothesis | $\gamma$ | $dE/d\mu$ at fixed reference data | $b=d\log E/d\log A$ |
|---|---:|---:|---:|
| Fixed measure | $0$ | $M$ | $-1/\alpha$ |
| Shell area | $1$ | $(1-\alpha)A$ | $1-1/\alpha$ |
| Similar whole sphere volume | $3/2$ | $(1-3\alpha/2)V$ | $3/2-1/\alpha$ |

Indeed $E/E_0=(\mu/\mu_0)^{1-\gamma\alpha}$. Energy and area data alone constrain $b=\gamma-1/\alpha$, leaving a degeneracy if neither the measure nor exponent is known. With independent density readings and changing area, test
$$
 \Delta\log E-\Delta\log\mu=\gamma\,\Delta\log A.
$$
This comparison needs no exponent fit. Density computed by dividing the measured energy by the hypothesized measure would make it circular. In the similar-volume branch the threshold for a reversal of the density response is $\alpha=2/3$, rather than the surface value $1$. This threshold is a consequence of the geometric hypothesis. The exponent remains undetermined.

## 7. A joint wave and shell test on four sites

Use the **alternative nonnegative** modal allocation $E'$ in the forward note, on its fixed unforced four-cycle. This comparison tests a different candidate for stored energy from §2. It makes no dissipative averaging assumption. Write the amplitude as $U\ne0$ to distinguish it from area. Let $K$ here be the common squared-speed-weighted edge strength from the modal recurrence, $0<K<1$. For either sense of travel,

$$
 H_{\ell,n}=U\cos\theta,\qquad \theta=\pm\pi\ell/2-\omega n,\qquad
 c=\cos\omega=1-K,\qquad 0<\omega<\pi/2.
$$

At the site, $d=H^+-H=-2U\sin(\omega/2)\sin(\omega/2-\theta)$. The two neighbors shift $\theta$ by opposite quarter turns. In the symmetric split the kinetic part is $K U^2\sin^2(\theta-\omega/2)$ and the edge contribution is $K c U^2/2$. The redistribution adds $K^2U^2\cos(2\theta-\omega)/2$. Thus

$$
 E'_{\ell,n}=\frac{K U^2}{2}\big[1+c-(-1)^\ell c\cos((2n+1)\omega)\big]>0.
$$

The mean outgoing current in the direction of increasing site label is $\pm KU^2\sin\omega/2$ by the modal calculation. Both senses have **identical complete site energy histories** for these initial phases. Even with every depth observed, this scalar history cannot recover the direction of travel. A phase or current witness can.

Suppose $E'$ is proportional to the entire stored energy on equivalent area patches. A background contribution independent of $E'$ would require its own accounting. Let $A_{\rm o}, A_{\rm e}$ be the areas of one odd and one even patch at the corresponding outgoing interval. Define
$$
 d_n=\frac{c}{1+c}\cos((2n+1)\omega),\qquad
 X_n=\log\frac{1+d_n}{1-d_n},\qquad Y_n=\log\frac{A_{\rm o}}{A_{\rm e}}.
$$
The finite-area law predicts $Y_n=pX_n$. A necessary test with no fitted coefficient is
$$
 Y_n X_m-Y_m X_n=0
$$
for every measured pair with an independent modal frequency. Also require zero area contrast at every zero of $X$, and a nonzero response when $X\ne0$. Only the underlying contrast $d_n$ has a pure doubled phase. The nonlinear area and its logarithmic contrast can have higher harmonics. These four sites form a ring, independent of the four orientation frames of the earlier ER test. The correspondence to physical shell energy still requires a source or independent measurement.
