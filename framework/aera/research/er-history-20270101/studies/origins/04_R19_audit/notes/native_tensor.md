# From ER weights to two measurable shear components

**Finding on M1 and audit 3.** r19 contains a tensor construction beyond the usual gravitational-wave calculation. A weighted directional moment produces a covariant symmetric tensor. The missing inference is that the allowed motions of the native gravitational system actually supply both traveling shear modes of this tensor at the same frequency and momentum. A concrete way to test that inference follows below.

## What can be recovered

Q denotes one-based lines in the current canonical QMO.

| Construction | What the mathematics establishes | Boundary |
|---|---|---|
| Native specialization, r19 pp. 69–70, 82–83, Eqs. (1.45), (1.81)–(1.83), Q 53610–53643, 53958–53978, 54279–54315 | The graph update acts on admitted modes. A constrained isometry preserves the gravitational norm. Corrections must preserve topology, chirality orbit, spectral branch, tensor admissibility and coupling. | The identity record tests a chosen sector. The TT condition is among its inputs. |
| Helicon evolution, Q 65339–65363, 65421–65477, 65543–65567, 65702–65717 | A supplied field packet yields a trajectory and a unique wake under stated regularity. Equal class transition totals give the genuine quotient intertwiner $T_U Q=Q T_H^Q$. | The wake does not feed back into the supplied fields on that branch. This quotient does not identify the historical Helicon operator with $L_{\rm ER}$. The source's Road relation can still admit several modes. |
| Angular reduction and rotations, Q 63962–63982, 64037–64048 and r19 pp. 63–64, 95, 113 | Half-turn symmetry removes odd harmonics. At fixed screen, an independent differentiable native rotation with generator $J$ and isometric readout $V$ intertwines for every angle iff $VJ=2U(\pi/4)V$ on the admitted invariant image. This follows by differentiating and then integrating the group law. | Weights 2 and 10 agree at $\pi/4$. A half-turn alone admits every even harmonic. The ordinary symmetrized Fourier gradient of one vector has identically zero TT projection by (1.20)–(1.21). |
| Late tensor mathematics, r19 pp. 3504–3508, 3512–3513 | (34.2468)–(34.2469) give $C_2=\sum L_e n_en_e^T$ and its trace-free part $S$. (34.2451)–(34.2459) give the orthogonal rank-two screen projector, the uniform average $\langle\\vert \mathsf T_s S\\vert ^2\rangle=2\\vert S\\vert ^2/5$, two silent projective axes for distinct eigenvalues and a unique maximizing middle eigenline. | Existence of support in some direction does not determine the direction of propagation. Several endpoint-to-edge laws give admissible nonnegative diagnostic weights. |
| Gauge and matter, Q 65481–65541, 66071–66085, 65177–65221 and r19 §2.199 p. 319 | The screened scalar on the specified compact three-sphere determines a static connection $k\theta$ with curvature $dk\wedge\theta+k(k-1)\theta\wedge\theta$. Frame changes conjugate closed-loop transport. Separately, Taylor expansion of the eight-field action at a constant stationary background with $K_*>0$ gives the physical quadratic matrix $K_*^{-1/2}M_* K_*^{-1/2}$ in canonically normalized fields. | A universal curvature-preserving linear scalarization of this SU(2) family would kill all commutators, hence vanish. A fixed-frame gauge change leaves physical geometry unchanged. The mass matrix still needs its couplings, source and background. These results supply neither a choice of Standard Model representations nor the gravitational gauge constraints. |

## A new differential test from the conditional metric reconstruction

Use the periodic scalar comparison of the repository's reverse audit §3 and the 31 December ER200 metric supplement §§1–3. Require a connected finite quotient, fixed positive support, displacements, time step $T$ and $c_A$. Count each directed bond and its reverse. Let $m$ be the cell size, $a=c_A^2/(2mT^2)$ and $r_e=d_e+y_j-y_i$ the corrected displacement of a bond from $i$ to $j$. The zero-mean corrector minimizes the cell energy. Then

$$
C=a\sum_e w_e r_e r_e^T,\qquad
\boxed{\delta C=a\sum_e \delta w_e\,r_e r_e^T}.
$$

**Proof.** For each wavevector $k$, $k^TCk$ minimizes $a\sum w_e(k\cdot d_e+\chi_j-\chi_i)^2$ with $\chi_i=k\cdot y_i$. Connectedness makes the mean-zero normal equations invertible, so the corrector varies smoothly on this support. Differentiation gives the weight term and a term $2a\sum w_e(k\cdot r_e)(\delta\chi_j-\delta\chi_i)$. The latter is zero by stationarity. Equality for all $k$ proves the matrix identity. For nonzero $r_e$ the original cone is itself a directional moment of the form (34.2468) with $L_e=aw_e\|r_e\|^2$ and $n_e=r_e/\|r_e\|$. This representation uses the periodic scalar assumptions, without identifying those weights with any specific memory prescription.

Use the calibrated reference frame with spatial metric $\gamma=I$ at the expansion point and let $n=N^2$. For unit propagation direction $s$ choose transverse orthonormal axes $u,v$. The metric variation in the supplement is a scalar multiple of $I$ minus $\delta C/n$. Its isotropic term drops from the screen shear. For real perturbations set $h_+=(\delta\gamma_{uu}-\delta\gamma_{vv})/2$ and $h_\times=\delta\gamma_{uv}$. Then

$$
\boxed{h_++i h_\times=-\frac{a}{2n}\sum_e\delta w_e\,[(u+i v)\cdot r_e]^2}.
$$

The basis convention of (1.130) sends $u+i v$ to $e^{-i\psi}(u+i v)$, producing exactly the double-angle law of (1.131). The density still fixes the scale under the metric hypothesis. Its independent first variation contributes no TT shear at fixed cone.

**Rank test.** For two allowed real directions of variation with complex responses $z_1,z_2$, both shear directions are available exactly when $\operatorname{Im}(\overline{z_1}z_2)\ne0$. If the two controls independently vary single unoriented bonds, this requires nonzero transverse projections whose azimuths differ by an angle outside $(\pi/2)\mathbb Z$. For complex wave amplitudes use the two rows $h_+,h_\times$ separately and test complex rank on the physical positive-frequency eigenspace. A simple scalar band has rank at most one there.

## A two-site test with a changing corrector

Take $m=2$, $c_A=T=1$, and one representative of each reverse pair from A to B with displacement $(0.1,0.2,0.3)+t$. Here $x,y,z$ are unit coordinate vectors. Use translations $\pm x,\pm y,\pm z,\pm(x+y),\pm(x-y)$ with respective per-bond weights $0.2,0.2,0.3,0.05,0.05$. The degree is $1.6$, inside the U3 margin. The minimizing difference cancels the weighted mean displacement, giving $r_e=t$ at baseline and $C=0.3 I$. Fix $\det\gamma=1$, so $n=(\det C)^{1/3}$ and $\gamma=nC^{-1}$. For propagation along $z$ take screen axes $x,y$.

| Tangent, with reverse weights changing equally | $h_+$ | $h_\times$ |
|---|---:|---:|
| Increase the $+x$ bond and decrease $+y$ at unit rates | $-5/3$ | $0$ |
| Increase $x+y$ and decrease $x-y$ at unit rates | $0$ | $-10/3$ |

The minimizing displacement changes on both paths. Recomputing it and the full metric on each side at step $10^{-6}$ gave a maximum absolute derivative error of $4.53\times10^{-11}$ in the supplied NumPy check. The metric varies nonlinearly, so the supplement's bound for **simultaneously affine** weights and metric does not apply. The example supplies two independent static controls. No native dynamical law has yet selected them as waves.

## Where to test the actual model

Keep the same History, controls and surviving original B witnesses required by ER200 §§10–12. The missing input to this test is an admissible map from those native changes to the actual ER strengths, displacements and clock. Q 66199–66239 proves that a one-endpoint chirality flip can send an affinity $a_{ij}$ to $1-a_{ij}$. It expressly distinguishes that affinity from metric-defining $W_{ij}$. For the fixed-displacement test, compose the authorized weight response with the boxed shear formula and compare to the actual Time-Shell derivative, including (1.334). With varying displacements, the cone derivative also contains $a\sum w_e(\delta d_e r_e^T+r_e\delta d_e^T)$, plus $(\delta a/a)C$ for a varying prefactor when $a>0$.

For the four amounts in the reverse audit §5, $z=(1,-1,-1,1)$ is invisible to endpoint incidence. If two admissible proposals are indistinguishable to the authorized reader yet give different required shear, that readout cannot reproduce both. Compare actual pairs on the discrete grid. On a differentiable family test the reader's kernel. If the two directions survive, verify the generator test on p. 113 and the dynamical constraint equations on the same family. This locates the remaining uncertainty before assigning any physical helicities.
