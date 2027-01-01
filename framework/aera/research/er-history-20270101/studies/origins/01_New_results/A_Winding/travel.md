# A conditional traveling tensor, and a limit on any local substitute

**Question.** Can the memory inverse in geometry.md, the actual Helicon orientation formulas and a quantized two-channel response refer to one mathematical object? Yes on a specified linear comparison sector. The following exhibits that sector, then shows why its physical origin cannot be inferred just from the availability of all three formulas.

## 1. Use the same cell throughout

Take the two ER99 bridge marks plus a unit mark on the internal directed bond $0\to1$ as a **control**, not a measured coordinate. Use the three-dimensional unit cone $C_0$ of geometry.md. In the orthonormal reference frame of the metric reconstruction set $k=t C_0^{-1/2}n$, $|n|=1$, with $t>0$. The physical direction in this frame is n. For the phased graph Laplacian with entries $-\exp(i k\cdot d_e)$ on the oriented edges and their conjugates on reversal, let $(\lambda_0(k),v_k)$ be its lowest eigenpair with $\|v_k\|=1$. The connected origin has one constant normalized eigenvector. Choose its continuation with positive mean near zero. Minimizing the first-order phase correction, as in the original reverse audit §3, gives

$$
 \lambda_0(k)=\frac{k^T C_0 k}{24}+O(|k|^4)
              =\frac{t^2}{24}+O(t^4).
$$

The isolated eigenvalue is analytic near zero and even by complex conjugation. The coefficient $1/24$ is the normalized site count. Neither the physical unit of a return nor the tick duration has been chosen.

Let $(A,B)$ be a normalized Hopf pair for n with the sign convention of the orientation note. For $n_3\ne-1$ take $A=\sqrt{(1+n_3)/2}$ and $B=(n_1-i n_2)/(2A)$, and at the south pole use $(0,1)$. Set

$$
 m=(B^2-A^2,\ i(B^2+A^2),\ 2AB),\quad
 E_+=\Re(mm^T)/\sqrt2,\quad E_\times=-\Im(mm^T)/\sqrt2.
$$

The two tensors form an orthonormal basis of the transverse trace-free plane. Rephasing the pair rotates this basis, leaving its two-dimensional projector unchanged. This algebra constructs the frame from a given direction and does not identify an actual ER99 pair with that direction.

## 2. A free solution with explicit input and output

Assume a local space of symmetric trace-free amplitudes and constrain each nonzero momentum to its transverse plane. Equivalently work on that plane directly in Fourier space. Assume the graph operator acts on every surviving component by the same scalar graph law. These are hypotheses about physical content. For either polarization the field in cell j, at site i, at step l is the real part of

$$
 (v_k)_i E_a(n) \exp[i k\cdot j-i l\omega(k)],\qquad
 \omega(k)=2\arcsin(c_A\sqrt{\lambda_0(k)}/2).
$$

Substitute into the recurrence. The spatial action multiplies by $\lambda_0(k)$ and the second temporal difference by $-4\sin^2(\omega/2)$. The constraint is preserved and both modes have the same pole, positive in the open U3 band. A real wave includes the conjugate mode. At long wavelength the induced speed per update in this chart is $c_A/\sqrt{24}$. The observed speed still requires the calibrated physical chart and clock. No twofold degeneracy of the scalar cell spectrum was assumed.

Use the normalized cell average $24^{-1/2}\sum_i$ as a **trial** readout on the field. Its overlap with $v_k$ tends to one at zero and is nonzero near it. At each cell feed the resulting tensor to the memory inverse in geometry.md. In the comparison where this cell is frozen and repeated, the linearized metric from the inverse cone returns precisely that tensor at fixed density. Both polarizations can be represented without altering the first-order wave equation about zero background wave, since $\delta L$ multiplies the vanishing background wave. If a nonzero background gradient is present that term must be restored.

This constructs a linear response target with an explicit memory input. It does **not** derive that input from History. It uses a frozen-cell constitutive comparison, not an exact homogenization of a strongly varying, time-dependent network. Nor is the averaging operation asserted to be the native $\Pi_T$. The graph eigenproblem in the test is exact, while the agreement of the metric is a first derivative. An admissible source law must reproduce the independently calculated input and readout on the same events.

The positive-frequency quantum kernel of C_Quantum/quantum_branch.md then has, for this one normalized mode, the trial cell-average weight

$$
 \frac{|\langle \mathbf1/\sqrt{24},v_k\rangle|^2}{2\sin\omega(k)}
 \left(E_+\otimes E_+ + E_\times\otimes E_\times\right).
$$

This is the result in unit impulse normalization. Physical matter coupling, the static constraint fields and nonlinear interactions are not determined by the free numerator. A fixed-direction finite occupation model can match the vacuum two-point function. If both site locality and a direction-dependent projector are required, factorization as two fixed on-site labels must be justified anew.

## 3. A global obstruction to treating two scalar labels as a local TT metric

In the two Hopf charts use B real positive, respectively A real positive. On their equatorial overlap the phase relating the pairs winds once. The induced tensor frame winds four times by the formula in B_Orientation/orientation.md. A real orthonormal two-frame defined over the entire direction sphere would unwind this transition by a change of frame on each disk. Each such change has winding zero on its boundary, a contradiction. Two everywhere independent continuous real columns would produce an orthonormal frame by Gram–Schmidt, so they too are excluded. This concerns global real polarizations over the directional sphere. It does not preclude local frames, their proper transition law, or a globally defined tensor projector.

A separate small-momentum test does not require global topology. Suppose a fixed set of unconstrained scalar amplitudes is mapped into a spatial metric by a translation-invariant, spatially analytic linear symbol. Assume each output is **already** transverse and trace-free for every nonzero small momentum, without applying an additional direction-dependent projection. This is the test for an instantaneous finite-stencil or exponentially decaying linear reader in one smooth chart. Use orthonormal momentum coordinates near zero. For each input column write its Taylor expansion in homogeneous symmetric matrices $H_d(k)$. Exact transversality to k and trace removal require

$$
 H_d(k)k=0,\qquad \operatorname{tr}H_d(k)=0
$$

separately at each degree. There are no such nonzero polynomial columns of degrees 0, 1 or 2. At degree 3 there are five independent columns. The proof is finite linear elimination. Write the entries as $(a,b,c\,; b,d,e\,; c,e,-a-d)$, take each independent entry times all monomials of degree d, and compare every coefficient in the three components of $H_d k$. The ranks are 5, 15, 30 and 45 out of 5, 15, 30 and 50. The replay builds these four matrices directly over the rationals. Thus every analytic column starts at order at least three. The same leading-order argument holds for an analytic transverse symbol whose linear term is an invertible momentum change.

For equal paired input and output vertices of this kind, a unit acoustic spectral weight of order $1/|k|$ becomes at most order $|k|^5$ as observed by the pair. This cannot yield a nonvanishing unit-normalized metric numerator in the long-wave limit. A fixed-direction normalization fitted at one k would conceal the loss. The argument does not apply to a metric before gauge reduction, a nonlocal TT projection, a momentum-dependent constrained input, curvature in place of the metric, or a reader involving a separate time symbol outside the stated hypothesis.

**Implication for the next thread.** The useful search is for an independently supplied constrained tensor or a pre-projection metric with its native equivalence relation. The QMO already distinguishes $\Pi_T P_{TT}$ from a general metric and restricts its inverse to a specified image (Q 63250–63260). The argument above explains why that distinction matters. Adding two scalar channels and then applying the desired TT response by hand would assume the missing transport and projection.

## 4. Reproduction and properly scoped stopping point

Run `python -B travel.py`. The Rayleigh comparison approaches the cone value along seven directions. All fourteen plus and cross tests agree with the centered metric derivative to within $5\times10^{-10}$ in the reference run. The code uses $10^{-5}$ for a numerical difference and three small momenta for convergence control. These are numerical probes, not physical parameters. It solves the spatial eigenproblem, tests the screen inversion and verifies the low-degree symbol ranks. It does not simulate an unrecorded interacting quantum theory.

To continue, exhibit a pair of *admitted* same-background perturbations that produces the necessary memory differences at the marked occurrence. Compute their native time sequence without reinitialization and independently apply the Time Shell projection. If these succeed, compare their stress response against the vacuum weight and the separate static GR control in the earlier reverse audit §6. Current data do not identify the witness construction above with that physical map.
