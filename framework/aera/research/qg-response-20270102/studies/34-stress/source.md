# Two independently controlled stresses from the r19 chromatic fields

**Result.** On an explicit fixed-background sector of the r19 matter action, two perturbations about the same six-component configuration produce pure plus and cross stresses. Their energy and energy flux variations vanish. A reader sensitive only to that scalar energy, even through its entire time history, cannot distinguish the two signed sources at first order. A stationary retarded response to these particular stresses is exactly invertible in time. No ER admission, native vacuum or self-consistent flat solution with matter is assumed.

## 1. Independent inputs

Use the [r19 scalar action (2.27–34)](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/framework/aera/r19/edition/chapters/0002-Gravity.md#L404-L476) on the Minkowski test sector explicitly used after (2.31), with the identity chromatic metric, zero potentials and $c=1$. Retain the existing phase kinetic coefficient $\beta$ and phase mixing $\gamma$ symbolically. The theory does not require all physical states to be in this test sector.

Choose a physical screen $x,y$, propagation axis $z$ and positive spatial wave numbers $K,p$. The three directions in this screen are

$$
n_0=(1,0),\qquad n_1=(-1/2,\sqrt3/2),\qquad n_2=(-1/2,-\sqrt3/2).
$$

These are the three equally spaced directions in the saved six-phase geometry up to reversal or relabeling. Their use as spatial directions is a probe choice. The saved phases alone do not supply a physical embedding. In the notation below $A>0$ is an incident field amplitude, independent of the adjacency gain.

Set $u(\theta)=(\cos\theta,\sin\theta)$, $\Phi=Kz-\Omega t$, $\Omega^2=K^2+4p^2$ and $\theta_j^\pm=p\,n_j\cdot(x,y)\pm\Phi/2$. Use three real pairs of the seven chromatic coordinates and set the seventh to zero. Take the separate phase field $\tau$ constant. Let the three real contrast amplitudes be

$$
d=d_+\,\frac{(2,-1,-1)}{\sqrt6}
   +d_\times\,\frac{(0,-1,1)}{\sqrt2}.
$$

For $j=0,1,2$, prescribe the matter configuration

$$
(\chi_{2j+1},\chi_{2j+2})=A u(\theta_j^+)+d_j u(\theta_j^-).
$$

The two basis vectors are orthonormal contrasts in the repeating mean-zero plane. Each component obeys $\Box\chi_a=0$ by the dispersion above. Since $\sum_jd_j=0$,

$$
|\chi|^2=3A^2+d_+^2+d_\times^2
$$

is constant over spacetime. The phase mixing current $\chi\cdot\partial^\mu\chi=\partial^\mu|\chi|^2/2$ therefore vanishes identically. Both (2.29) and (2.31) hold, including the otherwise nonzero coupling. Require the existing kinetic admissibility $\beta>\gamma^2|\chi|^2$. This is an exact solution of the scalar equations on the prescribed flat metric. It uses no numerical choice of coupling. The wave numbers and amplitudes are initial data, not adjustable gravitational response coefficients.

## 2. What the stress changes

Write $v^\pm_j=\partial\theta_j^\pm$ as spacetime covectors. In (2.28) the trace term vanishes since $\partial_\mu\chi\cdot\partial^\mu\chi=\Box|\chi|^2/2-\chi\cdot\Box\chi=0$. The pair contributes

$$
A^2 v_j^+\otimes v_j^++d_j^2 v_j^-\otimes v_j^-
+A d_j\cos\Phi\,(v_j^+\otimes v_j^-+v_j^-\otimes v_j^+).
$$

The symmetric cross product is $2p^2 n_j\otimes n_j-\partial\Phi\otimes\partial\Phi/2$ with $n_j$ extended by zero temporal and longitudinal components. The second term disappears on summing the contrasts. In the unit Frobenius basis $E_+=\operatorname{diag}(1,-1)/\sqrt2$ and $E_\times=(e_x e_y^T+e_y e_x^T)/\sqrt2$ on the screen, the exact odd part is

$$
\boxed{\frac{T(d)-T(-d)}2
=\sqrt3 A p^2\cos\Phi\,(d_+E_++d_\times E_\times).}
$$

Thus at $d=0$ there are two independent tangent inputs. Only transverse, traceless spatial stresses vary. Conservation follows because the tensor depends only on $z,t$ and has no temporal or longitudinal slots. This calculation determines the stress without using an Einstein equation. At finite $d$ other even contributions remain. In fact $T_{00}=\Omega^2(3A^2+|d|^2)/4$, so opposite signs of a contrast give identical scalar energy at every event and opposite stress differences. A deterministic coupling via this energy history alone, at common initial conditions, cannot recover the signed response. This exclusion does not cover a coupling sensitive to individual components, orientations, witnessed momentum transfer or independent Persistence data.

The nonzero background energy $3A^2\Omega^2/4$ prevents interpreting this as a vacuum Minkowski solution of the coupled system. The response below uses weak external probe matter and the incremental flat-space radiation equation over a common domain where background curvature and higher-order backreaction can be neglected. Equivalently, scaling all incident field amplitudes to small size makes the source quadratic and the linearized gravitational response of the same order. A physical calculation beyond that approximation must solve for the background, include induced stress variations, and keep the other sectors in [r19 (1.115)](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/framework/aera/r19/edition/chapters/0001-Graviton.md#L1183-L1198). The vacuum test uses the unforced gravitational system at the common background, with appropriate treatment of any incident matter and its fluctuations.

### A common zero-field reference

At $A=d=0$ the incident fields vanish. Their stress starts at quadratic order. The mixed derivative $\partial_A\partial_{d_a}T|_0=\sqrt3\,p^2\cos\Phi\, E_a$ for $a=+,\times$ isolates the cross term at that single reference and removes the separate background and probe self-stresses. If the metric responds only through stress and the reference solves the full equations, the corresponding mixed derivative of the metric tests its linear stress response because both first derivatives of the stress vanish. This is a polarized second variation of the matter data. It does not assume that all sources couple exclusively through stress in the native theory. The vanishing classical incident fields do not by themselves select a quantum vacuum.

## 3. Invert the response in one common clock

For spatial normalization only, one may use a periodic cell of volume $V$ with transverse reciprocal lattice generated by $pn_0,pn_1$ and axial length $4\pi/K$. All incident waves are periodic there. Use the unit mode $f=\sqrt{2/V}\cos Kz$. Its integral against $\cos\Phi$ is $\sqrt{V/2}\cos\Omega t$. The temporal amplitudes of the stress derivatives projected onto the two tensor modes therefore form $S\cos(\Omega t)I_2$, where

$$
S=\sqrt{3V/2}\,A p^2.
$$

The pointwise coefficient is $\sqrt3 A p^2$. For the mixed derivative about zero fields replace $S$ by $\partial_A S=\sqrt{3V/2}\,p^2$ and use the corresponding mixed metric derivative. Use the same mode convention on output. Assume spatial translation and reflection symmetry along $z$ so the sine mode does not contaminate the cosine response, or separate the two by standing-wave combinations. At the common zero-field reference one can average the two mixed derivatives with $K$ and $-K$ to synthesize a cosine standing source. This requires that the measured response factor through the same linear stress map. For a more general native map compare the two experiments separately before identifying their sum with a pure stress response. The periodic box fixes mode normalization only, with no global gravitational solution on a torus asserted.

Take the derivative matrix of measured metric mode amplitudes with respect to $(d_+,d_\times)$ and divide by $S$, calling the result $Y(t)$. Use matched initial data with zero incremental strain and velocity at $t=0$. These are initial-value tests. There is no impulsive switching of the chromatic fields in their equations. For a time-translation invariant retarded kernel $R$ with no omitted contact terms,

$$
Y(t)=\int_0^t R(t-s)\cos(\Omega s)\,ds,\qquad
\boxed{R(t)=Y'(t)+\Omega^2\int_0^t Y(s)\,ds.}
$$

To prove this, put the cosine on the $t-s$ argument by changing variables, differentiate once, and integrate the cosine once in the integral of $Y$. The two sine convolutions cancel. A single waveform per polarization then identifies the entire retarded matrix on the available time interval. If the native dynamics are not stationary, the unknown $R(t,s)$ cannot in general be recovered this way.

For the [linear Einstein equation (2.101)](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/framework/aera/r19/edition/chapters/0002-Gravity.md#L1308-L1338), the answer is

$$
Y_{\rm GR}(t)=16\pi G_N\frac{\cos(Kt)-\cos(\Omega t)}{\Omega^2-K^2}I_2,\qquad
R_{\rm GR}(t)=16\pi G_N\frac{\sin(Kt)}K I_2,\qquad t\ge0.
$$

The off-shell drive and free transient are distinct. Taking $\Omega=K$ in this family forces $p=0$ and makes the stress contrast vanish. One cannot claim resonant emission by keeping the source fixed in that limit. At fixed observation time the unnormalized incremental signal tends to zero.

An independent clock check is available **if** this calibrated matter background is physically present. At $d=0$ and fixed spatial position the unwrapped incident pair phase gives $\Delta t=-2\Delta\theta_j^+/\Omega$. This requires the measured spatial wave numbers in common units, the dispersion in those units and a continuous phase witness. Wrapped samples alone leave aliases. The clock signal disappears at $A=0$, so the mixed derivative at the vacuum reference requires a separate common clock or a justified limiting calibration. The clock cannot be chosen by fitting the measured graviton frequency. See [r19 (1.48)](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/framework/aera/r19/edition/chapters/0001-Graviton.md#L536-L546).

## 4. Where this enters the native calculation

The [finite momentum-transfer rule (2.84–87)](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/framework/aera/r19/edition/chapters/0002-Gravity.md#L1107-L1156) can distinguish these stresses by signed traction on transverse faces. Locally the normal $e_x$ alone gives $\delta T^{xx}$ and $\delta T^{yx}$, hence the two unit-basis coefficients by multiplying each by $\sqrt2$. Use the face measure and transport in the same frame. Net flux around a cell can vanish while these tractions remain distinct. Whether native History supplies these resolved data is open.

At a fixed independent metric with fixed gain $A_{\rm ER}$ and covectors $\Xi$, the Hilbert variation of the matter action gives the explicit incremental generalized force density in the full symmetric $W$ pairing,

$$
\left.\delta_d\frac{\delta S_m}{\delta W}\right|_g
=\frac{\sqrt{-g}}2 A_{\rm ER}\Xi^T(\delta_d T^{\mu\nu})\Xi.
$$

This is the stress contribution through the metric chain rule, with the metric held fixed during differentiation of the source. An invertible $\Xi$ and nonzero gain preserve the rank of these two inputs before restrictions on allowed bridge variations. For the actual metric response [r19 (2.16–19)](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/framework/aera/r19/edition/chapters/0002-Gravity.md#L252-L292), varying $\chi$ can also vary the explicit chromatic metric term. With the other channels fixed, invert $\delta g-\delta g^{(\chi)}$ to find the ER part. Include the actual ER action and extra explicit dependencies if present.

The [QMO fixed-point derivative](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L63261-L63272) acts on the variation of the matter-driven **continuity** input. Nothing in this test identifies that input with the generalized force by assumption. Apply the actual stress-to-continuity map, the feedback resolvent and the projected derivative on one admissible History, including all additional terms. This requires causal data. The [QMO integration scope](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L63305-L63319) excludes a guessed microscopic evaluator. The source construction above completes one represented input experiment and leaves this physical attachment open.

Run `python -I -B source_check.py` with SymPy for the symbolic identities.
